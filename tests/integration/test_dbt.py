"""Execute actual SQL, then prove incremental corrections and deletions reconcile."""

import duckdb

from travel_demo import pipeline as p


def test_dbt_replay_corrections_and_backfill(tmp_path, monkeypatch):
    monkeypatch.setenv('TRAVEL_WAREHOUSE', str(tmp_path / 'travel.duckdb'))
    p.ingest('2026-11-28', True)
    p.dbt('build', '2026-11-28')
    p.ingest('2026-11-29', True)
    p.dbt('build', '2026-11-29')
    with duckdb.connect(str(p.warehouse())) as con:
        assert con.execute(
            "select count(*) from duckdb_tables() where table_name='fct_weather_risk'"
        ).fetchone() == (1,)
        assert (
            con.execute('select count(*) from analytics.fct_weather_risk').fetchone()[0]
            == 24
        )
        assert (
            con.execute(
                'select elevated_observations from analytics.mart_airport_day limit 1'
            ).fetchone()[0]
            == 2
        )
        con.execute(
            "delete from raw.weather where station='KBOS' and "
            "observation_date='2026-11-29' and wind_kmh=45"
        )
        con.execute(
            "update raw.weather set wind_kmh=60 where station='KJFK' and "
            "observation_date='2026-11-29' and wind_kmh=12"
        )
    p.dbt('build', '2026-11-29')
    p.dbt('build', '2026-11-29')
    with duckdb.connect(str(p.warehouse())) as con:
        assert (
            con.execute('select count(*) from analytics.fct_weather_risk').fetchone()[0]
            == 23
        )
        assert (
            con.execute(
                'select elevated_observations from analytics.mart_airport_day '
                "where station='KJFK' and observation_date='2026-11-29'"
            ).fetchone()[0]
            == 3
        )
