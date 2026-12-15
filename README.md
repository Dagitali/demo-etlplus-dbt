<!--
README.md
demo-etlplus-dbt

Copyright © 2026 Dagitali LLC. All rights reserved.

Project overview, local execution, and documentation entry points.

Maintainer Notes
- Verify claims against executable sources and preserve historical evidence.
- Keep reference definitions at the bottom, sorted by destination and label.
-->

# Demo ETLPlus dbt

Models and SQL tests come from the public `demo-dbt-travel` repository through a commit-pinned Git
package.  `make install` explicitly acquires the reviewed SQL; no sibling checkout or GitHub token
is required.  See [shared dbt setup].

This local Northeast airport-weather exposure demo combines Python, ETLPlus, dbt and DuckDB.
ETLPlus owns HTTP transport/retries and record projection; Python validates daily UTC partitions and
publishes them to the warehouse.  No employee, expense or actual flight-delay records are used.

- [Requirements](#requirements)
- [Installation](#installation)
- [Quickstart](#quickstart)
- [Configuration](#configuration)
- [Execution](#execution)
- [Incremental Processing and Recovery](#incremental-processing-and-recovery)
- [Comparison](#comparison)
- [Architecture](#architecture)
- [Development](#development)
- [License](#license)
- [Contributing](#contributing)
- [Documentation](#documentation)
  - [User Documentation](#user-documentation)
  - [Community Health](#community-health)
  - [Maintainer Docs](#maintainer-docs)

## Requirements

Use [uv] and Python 3.13 from this repository root.  The supported execution layout is a source
checkout: dbt and fixtures are repository assets, not wheel resources.  Published ETLPlus is
selected by committed metadata and `uv.lock`, not a sibling source checkout.

## Installation

```sh
make install
make hooks
```

Hooks are optional.  Run `make hooks` from a shell with uv on PATH to capture both the selected
Python environment and uv executable directory.  Generated hooks then work without shell activation
or an inherited uv search path.  Rerun setup after dependency changes and reinstall hooks after
moving the clone, environment or uv installation.  See the [contributing guide].


<a id="quick-start"></a>

## Quickstart

```sh
make demo
make test
make lint
make smoke
make backfill
# Live previous complete UTC day; requires internet:
make live
```

Fixtures for 2026-11-28 and 2026-11-29 are explicitly labeled `synthetic_fixture`.  Live
observations are labeled `nws_live`; live mode fails when acquisition fails and never silently
selects fixtures.  No weather API key is required.  Use the [source evaluation] for provider access
and retention limits.

```sh
uv run --no-sync python -c "import duckdb; print(duckdb.connect('data/travel.duckdb').sql('select * from analytics.mart_airport_day order by observation_date, station'))"
```

## Configuration

Use the [Configuration reference] for paths, environment settings and command flags.  Prefer
absolute `TRAVEL_WAREHOUSE` paths when comparing fixture and live data.  Set `NWS_USER_AGENT` to an
appropriate application/contact identifier for sustained use.  Source units remain in the
[source evaluation].

## Execution

ETLPlus is an integration toolkit here.  The sequential CLI uses its published `EndpointClient` and
transform API, followed by validated local persistence and dbt.  No persistent scheduler or cloud
service is started.  See [ETLPlus integration] for ownership, retries, pagination and GeoJSON
handling.

`make smoke` runs actual ETLPlus projections and three dbt builds: two fixture dates followed by an
idempotent replay.  It asserts 24 fact rows and six airport-day rows.  It does not verify live HTTP
access.  The installed-client media/retry contracts are covered separately by tests.

## Incremental Processing and Recovery

```sh
uv run --no-sync travel-demo run --date 2026-11-29 --fixture
uv run --no-sync travel-demo run --date 2026-11-29 --fixture  # idempotent replay
uv run --no-sync travel-demo backfill --date 2026-11-28 --end 2026-11-29 --fixture
uv run --no-sync travel-demo build --date 2026-11-29         # recover failed dbt step
TRAVEL_WAREHOUSE="$PWD/data/live.duckdb" uv run --no-sync travel-demo run
```

Cooperating local writers use a warehouse-scoped lock.  Replaying a date replaces its rows and
provenance; use separate warehouses for synthetic and live comparisons.  Successful-load audits
append while fact counts remain stable.  CLI backfills accept at most 31 days, and live acquisition
is limited by provider retention.  Use [archive replay] for portable captured inputs and recovery.

## Comparison

| Demo | Execution | Shared Contract |
| --- | --- | --- |
| demo-airflow-dbt | TaskFlow DAG with retries and daily intervals | NWS to raw weather to three dbt models |
| demo-dagster-dbt | Partitioned assets with native dbt events | Same shared SQL, fixture contracts and risk interpretation |
| demo-etlplus-dbt | ETLPlus client/transform with a sequential CLI | Same schema and output grain |

Shared contracts preserve comparable outputs; framework wrappers and installed dependency graphs
remain intentionally different.  This project does not install Airflow or Dagster.

## Architecture

```mermaid
flowchart LR
    A[NWS or Synthetic Fixture] --> B[Validated UTC Partition]
    B --> C[DuckDB Raw Weather]
    C --> D[dbt Observation Risk]
    D --> E[Airport-Day Mart]
```

The fixture produces four observations per airport/day: two elevated, one unknown and one normal.
The elevated observation percentage is 50%; it is not a flight-delay rate.  See [Architecture] for
component ownership, [Design] for compatibility constraints and the [scenario walkthrough] for
units, grain and interpretation.

## Development

Use [Python support] and the [automation settings reference] before selecting an environment.  Run
`make check-pre-push` for the complete offline gate followed by the real fixture pipeline.  The
[Workflow map], [test layout] and [contributing guide] define validation responsibilities.  Fixture
success does not establish live API availability or hosted enforcement.

## License

This project uses the [MIT License].

## Contributing

Follow the [contributing guide], [support guide] and [security policy] for development and
reporting.  Use [Branch protection] for integration routing and the [Release checklist] for
candidate review.  Automated contributors follow the [agent instructions].

## Documentation

### User Documentation

- [Documentation index]: Maintained guides, scope and documentation validation.
- [Configuration reference]: Environment settings, command flags and path rules.
- [Architecture] and [Design]: Component ownership, interfaces and compatibility tradeoffs.
- [ETLPlus integration]: Published client/transform behavior and media compatibility.
- [scenario walkthrough]: Data grain, units and interpretation.
- [source evaluation]: Provider access, retention and source limitations.
- [shared dbt setup]: External SQL ownership, installation and verification.
- [archive replay]: Recovery from retained inputs.
- [References]: Shared background and canonical tooling sources.

### Community Health

- [Contributing guide]: Development workflow, quality gates, and review expectations.
- [Security policy]: Sensitive reporting and validation limits.
- [Support guide]: Supported surfaces, maintenance boundaries, and reproducible reports.

Keep credentials, private records and vulnerability details out of public reports.  This project's
support and security policies define the applicable reporting channels.

### Maintainer Docs

Shared engineering procedures and blank templates live in Dagitali Engineering; see the
[engineering guidance] for shared sources and retained local authority.

- [Developer onboarding]: Shared orientation; apply this project's setup in the
  [contributing guide].
- [Test layout]: Test discovery, fixtures and artifact boundaries.
- [Testing guide]: Reusable testing procedures; use the [project testing guide] for local commands.
- [Agent instructions]: Repository rules for automated contributors.
- [Workflow map]: CI responsibilities, triggers and publication boundaries.
- [Learnings]: Shared tooling diagnosis and recovery guidance.
- [Branch protection]: Integration routing and hosted-setting boundaries.
- [Changelog]: Version-specific change history.
- [Release archive]: Scope, upgrades and evidence for each recorded version.
- [Release policy]: Candidate validation and GitFlow routing.
- [Release checklist]: Preparation and separately authorized delivery operations.
- [Release playbook]: Reusable release evidence and closeout guidance.

Current package pins belong in committed metadata rather than copied setup policy.

[Python support]: #requirements
[agent instructions]: AGENTS.md
[Architecture]: ARCHITECTURE.md
[changelog]: CHANGELOG.md
[Workflow map]: CI-CD-WORKFLOWS.md
[contributing guide]: CONTRIBUTING.md
[Branch protection]: CONTRIBUTING.md#protected-branches-and-pr-routing
[release policy]: CONTRIBUTING.md#release-policy
[Release checklist]: CONTRIBUTING.md#release-preparation
[Design]: DESIGN.md
[MIT License]: LICENSE
[security policy]: SECURITY.md
[support guide]: SUPPORT.md
[scenario walkthrough]: docs/ARCHITECTURE.md
[Configuration reference]: docs/CONFIGURATION.md
[automation settings reference]: docs/CONFIGURATION.md#automation-settings
[ETLPlus integration]: docs/INTEGRATION.md
[Documentation index]: docs/README.md
[archive replay]: docs/REPLAY.md
[shared dbt setup]: docs/SHARED_DBT.md
[source evaluation]: docs/SOURCES.md
[project testing guide]: docs/TESTING.md
[engineering guidance]: docs/engineering.md
[release archive]: docs/releases/README.md
[uv]: https://docs.astral.sh/uv/
[References]: https://github.com/Dagitali/engineering/blob/main/REFERENCES.md
[Developer onboarding]: https://github.com/Dagitali/engineering/blob/main/development/onboarding.md
[Learnings]: https://github.com/Dagitali/engineering/blob/main/learnings/python-and-repository-tooling.md
[Release playbook]: https://github.com/Dagitali/engineering/blob/main/playbooks/release.md
[Testing guide]: https://github.com/Dagitali/engineering/blob/main/testing/python.md
[test layout]: tests/README.md
