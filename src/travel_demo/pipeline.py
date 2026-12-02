"""Bounded NWS extraction, validated partition replacement and dbt execution."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlparse

import duckdb
import requests
from etlplus.api import EndpointClient
from etlplus.ops.transform import transform

ROOT = Path(__file__).resolve().parents[2]
STATIONS = ('KBOS', 'KJFK', 'KEWR')


def warehouse() -> Path:
    path = Path(os.environ.get('TRAVEL_WAREHOUSE', str(ROOT / 'data/travel.duckdb'))).resolve()
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def day_bounds(day: str) -> tuple[datetime, datetime]:
    start = datetime.combine(date.fromisoformat(day), datetime.min.time(), timezone.utc)
    return start, start + timedelta(days=1)


def session() -> EndpointClient:
    """ETLPlus owns the HTTP session and retries; no parallel requests retry stack."""
    return EndpointClient(
        base_url='https://api.weather.gov',
        endpoints={},
        session_factory=requests.Session,
        retry={'max_attempts': 4, 'backoff': 1, 'retry_on': [429, 500, 502, 503, 504]},
        retry_network_errors=True,
    )


def fetch(day: str, station: str, client: EndpointClient) -> list[dict]:
    start, end = day_bounds(day)
    url = f'https://api.weather.gov/stations/{station}/observations'
    params = {'start': start.isoformat(), 'end': end.isoformat(), 'limit': 500}
    records, seen = [], set()
    for _ in range(20):
        if (
            url in seen
            or urlparse(url).netloc != 'api.weather.gov'
            or urlparse(url).scheme != 'https'
        ):
            raise ValueError('Unsafe or cyclic NWS pagination')
        seen.add(url)
        payload = client.get(
            url,
            params=params,
            timeout=(10, 45),
            allow_redirects=False,
            headers={
                'User-Agent': os.environ.get(
                    'NWS_USER_AGENT',
                    'Dagitali-etlplus-travel-demo/0.1 (local educational analytics)',
                ),
                'Accept': 'application/geo+json',
            },
        )
        # ETLPlus 1.28.31 parses application/json but returns +json media as content.
        # NWS uses application/geo+json: decode only that explicit JSON subtype.
        if (
            isinstance(payload, dict)
            and payload.get('content_type', '').split(';')[0].strip() == 'application/geo+json'
            and isinstance(payload.get('content'), str)
        ):
            payload = json.loads(payload['content'])
        if not isinstance(payload, dict) or not isinstance(payload.get('features'), list):
            raise ValueError('Invalid NWS FeatureCollection')
        records.extend(payload['features'])
        url = payload.get('pagination', {}).get('next')
        if not url:
            return records
        params = None
    raise ValueError('NWS pagination exceeded 20 pages; refusing partial load')


def normalize(features: list[dict], day: str, station: str) -> list[tuple]:
    start, end = day_bounds(day)
    rows = {}
    # Exercise ETLPlus's public transform surface for fixture and live paths alike.
    projected = transform(features, {'select': ['properties']})
    if not isinstance(projected, list):
        raise ValueError('ETLPlus projection must produce records')
    for feature in projected:
        p = feature['properties']
        observed = datetime.fromisoformat(p['timestamp'].replace('Z', '+00:00'))
        if observed.tzinfo is None:
            raise ValueError('Timestamp must include timezone')
        if not start <= observed < end:
            continue  # NWS end can be inclusive; partition is half-open UTC.
        if p['station'].rstrip('/').split('/')[-1] != station:
            raise ValueError('Unexpected station')
        values = []
        for field, unit, maximum in [
            ('windSpeed', 'wmoUnit:km_h-1', 500),
            ('visibility', 'wmoUnit:m', 200000),
        ]:
            measure = p.get(field, {})
            value = measure.get('value')
            if value is not None:
                if measure.get('unitCode') != unit or not 0 <= value <= maximum:
                    raise ValueError(f'Invalid {field} unit or range')
                value = float(value)
            values.append(value)
        key = f'{station}:{observed.astimezone(timezone.utc).isoformat()}'
        rows[key] = (key, station, observed, date.fromisoformat(day), *values)
    if not rows:
        raise ValueError(f'No observations for {station} on {day}; partition preserved')
    return list(rows.values())


def ingest(day: str, fixture: bool = False) -> dict:
    day_bounds(day)
    rows, snapshots = [], []
    fixture_data = (
        json.loads((ROOT / 'tests/fixtures/weather.json').read_text()) if fixture else None
    )
    with session() as client:
        for station in STATIONS:
            features = fixture_data[station] if fixture else fetch(day, station, client)
            rows.extend(normalize(features, day, station))
            content = json.dumps(features, sort_keys=True).encode()
            digest = hashlib.sha256(content).hexdigest()
            archive = ROOT / 'data/raw' / day / f'{station}-{digest}.json'
            archive.parent.mkdir(parents=True, exist_ok=True)
            archive.write_bytes(content)
            snapshots.append({'station': station, 'sha256': digest, 'path': str(archive)})
    mode = 'synthetic_fixture' if fixture else 'nws_live'
    # One writer only. All stations validate before replacing the day, in one transaction.
    with duckdb.connect(str(warehouse())) as con:
        con.execute('CREATE SCHEMA IF NOT EXISTS raw')
        con.execute("""CREATE TABLE IF NOT EXISTS raw.weather (
            observation_id VARCHAR PRIMARY KEY, station VARCHAR, observed_at TIMESTAMPTZ,
            observation_date DATE, wind_kmh DOUBLE, visibility_m DOUBLE,
            source_mode VARCHAR, loaded_at TIMESTAMPTZ)""")
        con.execute("""CREATE TABLE IF NOT EXISTS raw.ingestion_runs (
            partition_date DATE, completed_at TIMESTAMPTZ, row_count INTEGER,
            source_mode VARCHAR, snapshots JSON)""")
        con.execute('BEGIN TRANSACTION')
        try:
            con.execute('DELETE FROM raw.weather WHERE observation_date = ?', [day])
            now = datetime.now(timezone.utc)
            con.executemany(
                'INSERT INTO raw.weather VALUES (?, ?, ?, ?, ?, ?, ?, ?)',
                [(*row, mode, now) for row in rows],
            )
            con.execute(
                'INSERT INTO raw.ingestion_runs VALUES (?, ?, ?, ?, ?)',
                [day, now, len(rows), mode, json.dumps(snapshots)],
            )
            con.execute('COMMIT')
        except Exception:
            con.execute('ROLLBACK')
            raise
    result = {'day': day, 'rows': len(rows), 'source_mode': mode}
    print(json.dumps(result))
    return result


def dbt(command: str, day: str) -> None:
    day_bounds(day)  # Validate before embedding date in dbt vars / SQL hooks.
    env = {
        **os.environ,
        'TRAVEL_WAREHOUSE': str(warehouse()),
        'DBT_SEND_ANONYMOUS_USAGE_STATS': 'false',
    }
    subprocess.run(
        [
            str(Path(sys.executable).with_name('dbt')),
            command,
            '--project-dir',
            str(ROOT / 'dbt'),
            '--profiles-dir',
            str(ROOT / 'dbt'),
            '--vars',
            json.dumps({'partition_date': day}),
        ],
        cwd=ROOT,
        env=env,
        check=True,
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('command', choices=['ingest', 'build', 'run', 'backfill', 'parse'])
    parser.add_argument(
        '--date', default=(datetime.now(timezone.utc).date() - timedelta(days=1)).isoformat()
    )
    parser.add_argument('--end', help='Inclusive end for backfill')
    parser.add_argument(
        '--fixture', action='store_true', help='Synthetic weather, 2026-11-28/29 only'
    )
    args = parser.parse_args()
    start = date.fromisoformat(args.date)
    end = date.fromisoformat(args.end or args.date)
    if end < start or (end - start).days > 30:
        parser.error('Backfill must span 1–31 days')
    if args.command == 'parse':
        dbt('parse', args.date)
        return
    for offset in range((end - start).days + 1 if args.command == 'backfill' else 1):
        day = (start + timedelta(days=offset)).isoformat()
        if args.command in ('ingest', 'run', 'backfill'):
            ingest(day, args.fixture)
        if args.command in ('build', 'run', 'backfill'):
            dbt('build', day)


if __name__ == '__main__':
    main()
