"""Validate NWS partitions, replace raw data and execute dbt."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from urllib.parse import urlparse
from uuid import uuid4

import duckdb
import requests
from etlplus.api import EndpointClient
from etlplus.ops.transform import transform

from travel_demo import archive
from travel_demo.contracts import (
    Feature,
    LoadResult,
    Measurement,
    next_page,
    parse_features,
)
from travel_demo.locking import writer_lock

ROOT = Path(__file__).resolve().parents[2]
STATIONS = ('KBOS', 'KJFK', 'KEWR')
WeatherRow = tuple[str, str, datetime, date, float | None, float | None]


def warehouse() -> Path:
    """Resolve the local warehouse and create its parent directory.

    Returns
    -------
    Path
        Absolute DuckDB path.

    Raises
    ------
    OSError
        If the parent directory cannot be created.
    """
    path = Path(
        os.environ.get('TRAVEL_WAREHOUSE', str(ROOT / 'data/travel.duckdb'))
    ).resolve()
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def day_bounds(day: str) -> tuple[datetime, datetime]:
    """Compute a half-open UTC day interval.

    Parameters
    ----------
    day : str
        Calendar partition in ISO YYYY-MM-DD format.

    Returns
    -------
    tuple[datetime, datetime]
        Inclusive midnight start and exclusive next midnight.

    Raises
    ------
    ValueError
        If the date is invalid.
    """
    start = datetime.combine(date.fromisoformat(day), datetime.min.time(), UTC)
    return start, start + timedelta(days=1)


def session() -> EndpointClient:
    """Create the context-managed HTTP client with bounded retries.

    Returns
    -------
    EndpointClient
        Client used by fetch; close it after the ingestion operation.
    """
    return EndpointClient(
        base_url='https://api.weather.gov',
        endpoints={},
        session_factory=requests.Session,
        retry={'max_attempts': 4, 'backoff': 1, 'retry_on': [429, 500, 502, 503, 504]},
        retry_network_errors=True,
    )


def fetch(day: str, station: str, client: EndpointClient) -> list[Feature]:
    """Fetch every page for one airport and UTC date.

    Parameters
    ----------
    day : str
        ISO calendar partition.
    station : str
        Expected ICAO airport station identifier.
    client : EndpointClient
        Configured client; caller owns its lifecycle.

    Returns
    -------
    list[Feature]
        Original NWS features, including observations at the end boundary.

    Raises
    ------
    ValueError
        If pagination is unsafe, cyclic, excessive or malformed.
    etlplus.api.ApiRequestError
        If HTTP requests fail after configured retries.
    """
    start, end = day_bounds(day)
    url = f'https://api.weather.gov/stations/{station}/observations'
    params: dict[str, str | int] | None = {
        'start': start.isoformat(),
        'end': end.isoformat(),
        'limit': 500,
    }
    records: list[Feature] = []
    seen: set[str] = set()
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
            and payload.get('content_type', '').split(';')[0].strip()
            == 'application/geo+json'
            and isinstance(payload.get('content'), str)
        ):
            payload = json.loads(payload['content'])
        if not isinstance(payload, dict) or not isinstance(
            payload.get('features'), list
        ):
            raise ValueError('Invalid NWS FeatureCollection')
        if not isinstance(payload, dict):
            raise ValueError('Invalid NWS FeatureCollection')
        records.extend(parse_features(payload.get('features')))
        following = next_page(payload)
        if not following:
            return records
        url = following
        params = None
    raise ValueError('NWS pagination exceeded 20 pages; refusing partial load')


def normalize(features: list[Feature], day: str, station: str) -> list[WeatherRow]:
    """Project and validate station observations without imputing nulls.

    Parameters
    ----------
    features : list[Feature]
        NWS features or explicitly synthetic weather records.
    day : str
        ISO date defining the half-open UTC interval.
    station : str
        Expected ICAO identifier for every selected observation.

    Returns
    -------
    list[WeatherRow]
        Deduplicated identifier, station, timestamp, date, km/h and meters.

    Raises
    ------
    ValueError
        If units, ranges, timestamps, station or partition coverage fail.
    """
    start, end = day_bounds(day)
    rows: dict[str, WeatherRow] = {}
    # Exercise ETLPlus's public transform surface for fixture and live paths alike.
    projected = transform(json.loads(json.dumps(features)), {'select': ['properties']})
    if not isinstance(projected, list):
        raise ValueError('ETLPlus projection must produce records')
    for feature in parse_features(projected):
        p = feature['properties']
        observed = datetime.fromisoformat(p['timestamp'].replace('Z', '+00:00'))
        if observed.tzinfo is None:
            raise ValueError('Timestamp must include timezone')
        if not start <= observed < end:
            continue  # NWS end can be inclusive; partition is half-open UTC.
        if p['station'].rstrip('/').split('/')[-1] != station:
            raise ValueError('Unexpected station')
        values: list[float | None] = []
        for field, unit, maximum in [
            ('windSpeed', 'wmoUnit:km_h-1', 500),
            ('visibility', 'wmoUnit:m', 200000),
        ]:
            measure: Measurement = (
                p.get('windSpeed', Measurement(value=None))
                if field == 'windSpeed'
                else p.get('visibility', Measurement(value=None))
            )
            value = measure.get('value')
            if value is not None:
                if measure.get('unitCode') != unit or not 0 <= value <= maximum:
                    raise ValueError(f'Invalid {field} unit or range')
                value = float(value)
            values.append(value)
        key = f'{station}:{observed.astimezone(UTC).isoformat()}'
        rows[key] = (
            key,
            station,
            observed,
            date.fromisoformat(day),
            values[0],
            values[1],
        )
    if not rows:
        raise ValueError(f'No observations for {station} on {day}; partition preserved')
    return list(rows.values())


def stage(day: str, fixture: bool = False) -> Path:
    """Capture validated station snapshots without opening the warehouse.

    Parameters
    ----------
    day : str
        ISO UTC partition to capture.
    fixture : bool, optional
        Select explicitly synthetic source observations.

    Returns
    -------
    Path
        Portable immutable capture manifest.

    Raises
    ------
    ValueError, OSError
        If source validation or snapshot persistence fails.

    Notes
    -----
    Transport failures propagate. No warehouse relation or audit is changed.
    """
    day_bounds(day)
    fixture_data = (
        json.loads((ROOT / 'tests/fixtures/weather.json').read_text())
        if fixture
        else None
    )
    records = {}
    with session() as client:
        for station in STATIONS:
            features = (
                parse_features(fixture_data[station])
                if fixture_data is not None
                else fetch(day, station, client)
            )
            normalize(features, day, station)
            records[station] = features
    return archive.capture(
        ROOT, day, 'synthetic_fixture' if fixture else 'nws_live', records
    )


def restore(manifest: Path, *, replayed: bool = False) -> LoadResult:
    """Validate and load one captured partition under the writer lock.

    Parameters
    ----------
    manifest : Path
        Capture manifest with original source mode and station checksums.
    replayed : bool, optional
        Mark an explicit archive replay in the append-only audit.

    Returns
    -------
    LoadResult
        Loaded partition provenance and capture path.

    Raises
    ------
    ValueError, OSError, TimeoutError, duckdb.Error
        If validation, locking or transactional loading fails.
    """
    with writer_lock(warehouse()):
        day, mode, records, snapshots = archive.read(manifest)
        day_bounds(day)
        rows = [
            row
            for station in STATIONS
            for row in normalize(records[station], day, station)
        ]
        with duckdb.connect(str(warehouse())) as con:
            con.execute('CREATE SCHEMA IF NOT EXISTS raw')
            con.execute("""CREATE TABLE IF NOT EXISTS raw.weather (
                observation_id VARCHAR PRIMARY KEY, station VARCHAR,
                observed_at TIMESTAMPTZ, observation_date DATE,
                wind_kmh DOUBLE, visibility_m DOUBLE,
                source_mode VARCHAR, loaded_at TIMESTAMPTZ)""")
            con.execute("""CREATE TABLE IF NOT EXISTS raw.ingestion_runs (
                partition_date DATE, completed_at TIMESTAMPTZ, row_count INTEGER,
                source_mode VARCHAR, snapshots JSON)""")
            con.execute(
                'ALTER TABLE raw.ingestion_runs '
                'ADD COLUMN IF NOT EXISTS manifest VARCHAR'
            )
            con.execute(
                'ALTER TABLE raw.ingestion_runs '
                'ADD COLUMN IF NOT EXISTS replayed BOOLEAN DEFAULT false'
            )
            con.execute('BEGIN TRANSACTION')
            try:
                con.execute('DELETE FROM raw.weather WHERE observation_date = ?', [day])
                now = datetime.now(UTC)
                con.executemany(
                    'INSERT INTO raw.weather VALUES (?, ?, ?, ?, ?, ?, ?, ?)',
                    [(*row, mode, now) for row in rows],
                )
                con.execute(
                    """INSERT INTO raw.ingestion_runs
                    (partition_date, completed_at, row_count, source_mode,
                     snapshots, manifest, replayed)
                    VALUES (?, ?, ?, ?, ?, ?, ?)""",
                    [
                        day,
                        now,
                        len(rows),
                        mode,
                        json.dumps(snapshots),
                        str(manifest.resolve()),
                        replayed,
                    ],
                )
                con.execute('COMMIT')
            except Exception:
                con.execute('ROLLBACK')
                raise
        result: LoadResult = {
            'day': day,
            'rows': len(rows),
            'source_mode': mode,
            'manifest': str(manifest.resolve()),
            'replayed': replayed,
        }
        print(json.dumps(result))
        return result


def ingest(day: str, fixture: bool = False) -> LoadResult:
    """Capture and transactionally replace one partition under the writer lock.

    Parameters
    ----------
    day : str
        ISO UTC partition date.
    fixture : bool, optional
        Use synthetic weather instead of live HTTP when true.

    Returns
    -------
    LoadResult
        Partition, count, original source mode and replayable manifest.

    Raises
    ------
    ValueError, OSError, TimeoutError, duckdb.Error
        If capture, validation, locking or storage fails.
    """
    with writer_lock(warehouse()):
        return restore(stage(day, fixture))


def publish(manifest: Path, *, replayed: bool = False) -> LoadResult:
    """Hold the writer lock across captured raw replacement and dbt build.

    Parameters
    ----------
    manifest : Path
        Previously validated capture, revalidated before any database mutation.
    replayed : bool, optional
        Mark an explicit archive replay while preserving original source mode.

    Returns
    -------
    LoadResult
        Source-preserving load metadata after the model build succeeds.

    Raises
    ------
    ValueError, OSError, TimeoutError, duckdb.Error
        If capture validation, locking or storage fails.
    subprocess.CalledProcessError
        If dbt fails after the raw transaction commits.
    """
    with writer_lock(warehouse()):
        result = restore(manifest, replayed=replayed)
        dbt('build', result['day'])
        return result


def dbt(command: str, day: str) -> None:
    """Run dbt against the selected warehouse and partition.

    Parameters
    ----------
    command : str
        dbt subcommand such as build or parse.
    day : str
        ISO UTC partition passed as a dbt variable.

    Raises
    ------
    ValueError
        If the date is invalid.
    subprocess.CalledProcessError
        If dbt exits unsuccessfully.
    OSError
        If the executable cannot be started.
    """
    with writer_lock(warehouse()):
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
                *(
                    ['--target-path', str(ROOT / 'dbt/target/runs' / uuid4().hex)]
                    if command != 'parse'
                    else []
                ),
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


def recorded_capture(day: str) -> Path:
    """Export the latest successful local audit, including legacy archives.

    Parameters
    ----------
    day : str
        ISO UTC partition selecting the latest successful raw audit.

    Returns
    -------
    Path
        Validated portable manifest using the existing station snapshot files.

    Raises
    ------
    ValueError, OSError, TimeoutError, duckdb.Error
        If the audit, source files, provenance or checksums are unavailable.
    """
    day_bounds(day)
    with writer_lock(warehouse()):
        with duckdb.connect(str(warehouse()), read_only=True) as con:
            row = con.execute(
                'select source_mode, snapshots from raw.ingestion_runs '
                'where partition_date = ? '
                'order by completed_at desc, rowid desc limit 1',
                [day],
            ).fetchone()
        if row is None:
            raise ValueError('No successful archived ingestion for this date')
        entries = json.loads(row[1])
        if not isinstance(entries, list) or any(
            not isinstance(item, dict) for item in entries
        ):
            raise ValueError('Invalid archived audit metadata')
        snapshots = [
            {
                'station': item['station'],
                'sha256': item['sha256'],
                'path': Path(item['path']).name,
            }
            for item in entries
        ]
        manifest = ROOT / 'data/raw' / day / f'capture-legacy-{uuid4().hex}.json'
        manifest.write_text(
            json.dumps(
                {
                    'version': 1,
                    'day': day,
                    'source_mode': row[0],
                    'snapshots': snapshots,
                }
            )
        )
        archive.read(manifest)
        return manifest.resolve()


def main() -> None:
    """Execute the sequential command-line ingestion and dbt workflow.

    Raises
    ------
    SystemExit
        If arguments are invalid or command-line help is requested.
    ValueError, OSError, TimeoutError, duckdb.Error
        If ingestion fails; see ingest for its side-effect contract.
    subprocess.CalledProcessError
        If dbt fails. A build for the same date can recover after correction.
    """
    parser = argparse.ArgumentParser()
    parser.add_argument(
        'command',
        choices=['ingest', 'build', 'run', 'backfill', 'parse', 'stage', 'replay'],
    )
    parser.add_argument('--date', default=None)
    parser.add_argument('--end', help='Inclusive end for backfill')
    parser.add_argument(
        '--fixture', action='store_true', help='Synthetic weather, 2026-11-28/29 only'
    )
    parser.add_argument(
        '--manifest', type=Path, help='Portable capture manifest for replay'
    )
    parser.add_argument(
        '--raw-only', action='store_true', help='Replay raw data without building dbt'
    )
    args = parser.parse_args()
    if args.command == 'replay':
        if args.fixture or args.end or bool(args.manifest) == bool(args.date):
            parser.error('Replay needs --manifest or --date, without --fixture/--end')
        if args.date:
            try:
                date.fromisoformat(args.date)
            except ValueError:
                parser.error('Replay date must use YYYY-MM-DD')
        with writer_lock(warehouse()):
            manifest = args.manifest or recorded_capture(args.date)
            if args.raw_only:
                restore(manifest, replayed=True)
            else:
                publish(manifest, replayed=True)
        return
    if args.manifest or args.raw_only:
        parser.error('--manifest and --raw-only apply only to replay')
    try:
        start = date.fromisoformat(
            args.date or (datetime.now(UTC).date() - timedelta(days=1)).isoformat()
        )
        end = date.fromisoformat(args.end or start.isoformat())
    except ValueError:
        parser.error('Dates must use valid YYYY-MM-DD calendar values')
    if args.end and args.command != 'backfill':
        parser.error('--end is only supported for backfill')
    if end < start or (end - start).days > 30:
        parser.error('Backfill must span 1–31 days')
    args.date = start.isoformat()
    if args.command == 'stage':
        print(json.dumps({'manifest': str(stage(args.date, args.fixture))}))
        return
    if args.command == 'parse':
        dbt('parse', args.date)
        return
    with writer_lock(warehouse()):
        for offset in range(
            (end - start).days + 1 if args.command == 'backfill' else 1
        ):
            day = (start + timedelta(days=offset)).isoformat()
            if args.command in ('ingest', 'run', 'backfill'):
                ingest(day, args.fixture)
            if args.command in ('build', 'run', 'backfill'):
                dbt('build', day)


if __name__ == '__main__':
    main()
