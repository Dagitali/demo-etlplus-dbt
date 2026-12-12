# Demo ETLPlus dbt

Models and SQL tests come from public `demo-dbt-travel` v0.1.5 through a
commit-pinned Git package. `make install` downloads it explicitly; no sibling
clone or GitHub token is required. See [shared dbt setup](docs/SHARED_DBT.md).

Northeast airport weather exposure analytics for Boston (KBOS), JFK (KJFK), and
Newark (KEWR). ETLPlus performs HTTP extraction/retries and record projection;
Python validates and transactionally replaces a daily DuckDB partition; dbt builds
and tests the analytics. Same source scenario, fixtures, SQL and output schema as
`demo-airflow-dbt` and `demo-dagster-dbt`. No corporate records or actual delay claims.

## Quick Start

Install [uv](https://docs.astral.sh/uv/) and run from this repository root:

```sh
make install
make demo
make test
make lint
make smoke
make backfill
# Internet required, previous complete UTC day:
make live
```

Python 3.13; `uv.lock` locks the complete dependency graph, including published
ETLPlus 1.28.31. No dependency on a local ETLPlus checkout. Source-checkout execution
is supported; dbt and fixtures are repository assets, not wheel resources.

Default fixture dates: 2026-11-28 and 2026-11-29. The committed weather fixture is
synthetic and explicitly marked `synthetic_fixture`. Live NWS data is marked
`nws_live`; live mode never silently falls back to fixtures. No API key required.
Set `NWS_USER_AGENT` to your application/contact for sustained usage.

```sh
uv run --no-sync travel-demo run --date 2026-11-29 --fixture
uv run --no-sync travel-demo backfill --date 2026-11-28 --end 2026-11-29 --fixture
uv run --no-sync travel-demo build --date 2026-11-29  # recover a failed dbt step
TRAVEL_WAREHOUSE="$PWD/data/live.duckdb" uv run --no-sync travel-demo run
uv run --no-sync python -c "import duckdb; print(duckdb.connect('data/travel.duckdb').sql('select * from analytics.mart_airport_day order by observation_date, station'))"
```

Serialize complete ingestion/build runs: DuckDB is a local single-writer warehouse.
Replaying a day replaces its rows and provenance; use separate live/fixture warehouse
paths to avoid replacing one with the other. Audits append while fact counts stay stable.
The CLI accepts at most 31 days per backfill; live NWS observations retain only recent
history (documented seven days), so older dates require fixtures or another source.

## Comparison

| Demo | Execution | Shared contract |
| --- | --- | --- |
| demo-airflow-dbt | Airflow TaskFlow DAG with retries and daily intervals | NWS -> raw.weather -> three dbt models |
| demo-dagster-dbt | Partitioned assets, native dbt events/checks | Same SQL and weather risk definition |
| demo-etlplus-dbt | ETLPlus EndpointClient + transform, sequential CLI | Same schema, fixtures and output grain |

ETLPlus is an integration toolkit here, not a persistent scheduler. The existing
Airflow and Dagster repositories demonstrate scheduler/asset features. This third
repository intentionally does not install those orchestrators. `make smoke` runs
actual ETLPlus transformations, dbt builds/tests, a backfill and an idempotent replay.

## Documentation and Standards

- [Architecture and interview walkthrough](docs/ARCHITECTURE.md)
- [Source evaluation and measurement semantics](docs/SOURCES.md)
- [Local verification](docs/VERIFICATION.md)
- [ETLPlus integration and Dagitali reuse](docs/INTEGRATION.md)

Popo consumer policy is in `pyproject.toml`; optional local check:
`make self-check`.
GitHub Actions runs locked install, lint, pytest and the offline smoke pipeline.
Repository: https://github.com/Dagitali/demo-etlplus-dbt.
No persistent service or cloud deployment.

## Contributing and License

See [contributing](CONTRIBUTING.md), [security](SECURITY.md),
[changelog](CHANGELOG.md) and the [MIT license](LICENSE).

## Quality and Shared Contracts

Run `make check-pre-push` for the complete offline gate.
See [publication and parity policy](docs/PUBLICATION.md).

## Example Data Flow

```mermaid
flowchart LR
    A[NWS or Synthetic Fixture] --> B[Validated UTC Partition]
    B --> C[DuckDB Raw Weather]
    C --> D[dbt Observation Risk]
    D --> E[Airport-Day Mart]
```

The fixture produces 4 observations per airport/day: 2 elevated, 1 unknown and
1 normal. The elevated observation percentage is 50%; it is not a flight-delay
rate. `make demo` demonstrates one day and `make backfill` demonstrates two.

See [dependency policy and advisory checks](docs/DEPENDENCIES.md).

See [release records](docs/releases/README.md) for historical preparation and
current candidate scope. Candidate records do not authorize publication.

See [shared dbt ownership and setup](docs/SHARED_DBT.md).

See [offline archive replay and writer locking](docs/REPLAY.md).
