<!--
README.md
demo-etlplus-dbt/tests

Copyright © 2026 Dagitali LLC. All rights reserved.

Test layout, selection, fixtures, and validation boundaries.

Maintainer Notes
- Keep paths and commands aligned with pytest, Make, and the workflow map.
- Keep default tests independent of live APIs and credentials.
-->

# Tests Overview

The [test configuration] selects unit and integration suites by directory.  See the [testing guide]
for quality-gate composition and recording evidence.

- [Current Layout](#current-layout)
- [Discovery and Selection](#discovery-and-selection)
- [Dependency Prerequisites](#dependency-prerequisites)
- [Shared Fixtures](#shared-fixtures)
- [Suite Design](#suite-design)
- [Common Commands](#common-commands)

## Current Layout

| Path | Purpose |
| --- | --- |
| `tests/unit/` | Isolated ingestion, CLI, archive, locking, Make, policy and dependency contracts |
| `tests/integration/` | Real local database/dbt builds, recovery and archive replay |
| `tests/fixtures/` | Explicit synthetic inputs shared by local tests and demonstrations |

## Discovery and Selection

Pytest discovers `tests/unit` and `tests/integration` using importlib mode with strict configuration
and marker validation.  Select directories or nodes through pytest, or use the Make targets below.
The current layout does not define additional meta or end-to-end suite directories.

## Dependency Prerequisites

Run `make install` from the repository root to install locked Python tools and the verified external
dbt package.  Select the same environment throughout setup and validation.  See the
[contributing guide] for alternate environments and hooks; ordinary checks must not install tools.

## Shared Fixtures

Committed fixture observations are synthetic.  Tests use temporary warehouse and archive paths; do
not write test outputs over a user's database or mix live responses with synthetic fixtures.  Live
service availability is outside the default test contract.

## Suite Design

ETLPlus-specific tests exercise the installed client, transport retries, record projection and NWS
GeoJSON media handling.  The fixture smoke executes the sequential Python/ETLPlus/dbt workflow.

Keep each test focused on an observable contract: validation failures, idempotency, partition
preservation, locking, recovery or tool behavior.  Unit tests isolate external processes where
appropriate; integration tests exercise the actual installed local database and dbt tooling.
Fixture smoke exercises the orchestrator separately from default pytest discovery.

## Common Commands

Run from the repository root with the selected locked environment:

| Command | Purpose |
| --- | --- |
| `make test-unit` | Unit contracts |
| `make test-integration` | Local database/dbt integration |
| `make test` | Default unit and integration discovery |
| `make check` | Offline quality gate including default tests |
| `make check-pre-push` | Quality gate followed by the real fixture pipeline |

Use the [testing guide] to distinguish local outcomes, bootstrap checks, advisory lookups and hosted
CI.  A passing fixture test does not establish live-source, cross-platform or production readiness.

[contributing guide]: ../CONTRIBUTING.md
[testing guide]: ../docs/TESTING.md
[test configuration]: ../pyproject.toml
