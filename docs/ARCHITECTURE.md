# Architecture and Interview Walkthrough

`NWS / synthetic fixture -> immutable content-addressed JSON -> validated raw.weather`
`-> dbt stg_weather -> incremental fct_weather_risk -> mart_airport_day`

Grain: station + UTC observation timestamp; source corrections replace that key.
Each execution downloads one complete day for all three airports before changing data.
All raw replacements and a successful-load audit record commit in one DuckDB transaction.
An append-only audit stores row counts, mode and snapshot SHA256/path. Failed loads
leave the prior partition intact; partial archives can remain for investigation.
Replays replace a partition, never append duplicate facts. dbt removes the selected
partition before incremental insert so disappeared observations do not survive.
First dbt build processes all retained raw dates; later builds process the selected day.
The small daily aggregate is a view over all incremental facts. dbt has its own transaction;
raw + dbt are not one atomic publication. On dbt failure rerun build for the same date.
Pre-hooks execute in the dbt model transaction; integration tests verify correction/deletion.

Quality: unit/range/station/time contracts before load, PK uniqueness, explicit missing
measures, per-date airport coverage, mart grain and metric bounds, full raw/fact reconciliation.
No minimum observation cadence is enforced: coverage is a presence check, not proof of
24-hour completeness. Monitor observation counts and missingness before real decisions.
Raw archive replay loader is not implemented; archives are retained for forensic recovery.

## Operational Boundaries

Local warehouse uses one writer; serialize whole ingest+dbt runs. The ETLPlus CLI runs partitions sequentially. Neither a multi-user service nor
warehouse locking across arbitrary CLI invocations is provided. Production: separate
object storage, transactional warehouse, source SLAs, secrets management, structured
monitoring, schema evolution and atomic mart publication. Date ranges are bounded
at 31 days by CLI. Future dates and unavailable source history fail coverage.

## Five-Minute Interview Story

1. State the stakeholder question: which Northeast airports had elevated weather exposure?
2. Show `make demo`, the three mart rows and provenance. Explain proxy vs actual delays.
3. Replay the date: stable fact count, additional audit row.
4. Run the two-day fixture backfill and demonstrate late correction tests.
5. Show ETLPlus client/retry configuration, dbt lineage and partition semantics.
6. Discuss single-writer local tradeoff and moving dbt SQL to an enterprise warehouse.


See [integration](INTEGRATION.md) for current ETLPlus and Popo reuse decisions.

## Shared Transformations

Models and SQL tests now come from the pinned [shared package](SHARED_DBT.md).
The consumer owns its profile and orchestration rather than editable SQL copies.
