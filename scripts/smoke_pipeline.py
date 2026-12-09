"""Offline end-to-end ETLPlus/dbt run with a warehouse state assertion."""

import duckdb

from travel_demo.pipeline import dbt, ingest, warehouse

for day in ('2026-11-28', '2026-11-29', '2026-11-29'):
    ingest(day, fixture=True)
    dbt('build', day)
with duckdb.connect(str(warehouse()), read_only=True) as con:
    assert (
        con.execute('select count(*) from analytics.fct_weather_risk').fetchone()[0]
        == 24
    )
    assert (
        con.execute('select count(*) from analytics.mart_airport_day').fetchone()[0]
        == 6
    )
print('ETLPlus/dbt smoke passed: two UTC dates, replay, 24 facts, 6 airport-day rows')
