"""Build actual shared models after replay without source network access."""

from pathlib import Path

import duckdb

from travel_demo import archive
from travel_demo import pipeline as p


def test_replay_builds_models_and_preserves_another_date(tmp_path, monkeypatch):
    path = tmp_path / 'replay.duckdb'
    monkeypatch.setenv('TRAVEL_WAREHOUSE', str(path))
    capture = archive.capture
    monkeypatch.setattr(
        archive, 'capture', lambda root, *args: capture(tmp_path, *args)
    )
    p.ingest('2026-11-28', True)
    result = p.ingest('2026-11-29', True)
    manifest = Path(result['manifest'])
    p.dbt('build', '2026-11-29')
    with duckdb.connect(str(path)) as con:
        con.execute("delete from raw.weather where observation_date='2026-11-29'")

    def forbidden(*args, **kwargs):
        raise AssertionError('Offline replay attempted transport')

    monkeypatch.setattr(p, 'session', forbidden)
    p.publish(manifest, replayed=True)
    with duckdb.connect(str(path)) as con:
        assert con.execute(
            'select count(*) from analytics.fct_weather_risk'
        ).fetchone() == (24,)
        assert con.execute(
            'select count(*) from analytics.mart_airport_day'
        ).fetchone() == (6,)
        assert con.execute(
            'select count(*) from raw.ingestion_runs where replayed'
        ).fetchone() == (1,)
