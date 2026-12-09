"""Recover a failed dbt stage using the already committed raw partition."""

import subprocess
import sys

import duckdb
import pytest

from travel_demo import pipeline as p


def test_failed_build_recovers_without_duplicate_facts(tmp_path, monkeypatch):
    monkeypatch.setenv('TRAVEL_WAREHOUSE', str(tmp_path / 'recovery.duckdb'))
    original = p.dbt

    def fail(*args, **kwargs):
        raise subprocess.CalledProcessError(1, 'dbt')

    monkeypatch.setattr(p, 'dbt', fail)
    monkeypatch.setattr(
        sys, 'argv', ['travel-demo', 'run', '--date', '2026-11-29', '--fixture']
    )
    with pytest.raises(subprocess.CalledProcessError):
        p.main()
    with duckdb.connect(str(p.warehouse())) as con:
        assert con.execute('select count(*) from raw.weather').fetchone()[0] == 12
        assert con.execute('select count(*) from raw.ingestion_runs').fetchone()[0] == 1
    monkeypatch.setattr(p, 'dbt', original)
    monkeypatch.setattr(sys, 'argv', ['travel-demo', 'build', '--date', '2026-11-29'])
    p.main()
    p.main()
    with duckdb.connect(str(p.warehouse())) as con:
        assert (
            con.execute('select count(*) from analytics.fct_weather_risk').fetchone()[0]
            == 12
        )
        assert con.execute('select count(*) from raw.ingestion_runs').fetchone()[0] == 1
