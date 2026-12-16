<!--
ARCHITECTURE.md
demo-etlplus-dbt

Copyright © 2026 Dagitali LLC. All rights reserved.

Component ownership, execution flow, and operating boundaries.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Architecture

- [System Context](#system-context)
- [Repository Architecture](#repository-architecture)
- [Execution Flow](#execution-flow)
- [Automation Architecture](#automation-architecture)
- [Trust Boundaries](#trust-boundaries)
- [Change Impact and Sources of Truth](#change-impact-and-sources-of-truth)

## System Context

This source-checkout application separates acquisition, validated storage, shared transformations
and orchestration.  The [scenario walkthrough] explains the concrete weather contract and interview
demonstration; this guide describes component ownership.

## Repository Architecture

| Layer | Owner | Responsibility |
| --- | --- | --- |
| Acquisition and validation | `src/travel_demo/` | Fetch or stage observations, validate contracts and capture immutable inputs |
| Persistence | `src/travel_demo/` | Replace raw partitions, append successful-load audits and coordinate local writers |
| Transformations | Pinned external dbt package | Own reusable SQL models and SQL tests |
| Warehouse configuration | `dbt/` | Select the local profile and pin shared SQL source |
| Execution | `src/travel_demo/pipeline.py` | Coordinate sequential acquisition, validated publication and dbt execution |
| Contributor automation | `Makefile`, `.make/`, `scripts/` | Explicit setup and reproducible validation |

The consumer owns Python ingestion and ETLPlus integration.  Shared SQL comes from the
[shared dbt setup]; generated package files are not editable consumer sources.  Public APIs are
acquisition adapters, not warehouse dependencies.  Fixtures provide an explicit offline input mode.
Adding a different source requires implementation and contract review; this separation does not
imply a configurable plugin interface.

## Execution Flow

Stage immutable inputs before opening the warehouse.  Validate the selected partition before
mutation, then hold a warehouse-scoped lock across raw replacement and dbt execution.  Raw data and
its successful-load audit commit together. dbt uses its own transaction, so a failed build requires
a retry for the same date.  [archive replay] documents portable manifests, raw-only recovery,
checksums and locking boundaries.

## Automation Architecture

Make provides explicit setup and read-only quality entry points.  CI verifies the locked checkout,
fixture pipeline and installed hooks.  Advisory auditing has separate network requirements.  The
[workflow map] owns the exact automation responsibilities; successful checks do not authorize
release operations.

## Trust Boundaries

DuckDB and advisory locks support cooperating local Linux/macOS writers.  Distributed execution,
network-filesystem guarantees and atomic reader publication across raw and dbt are outside the
contract.  This repository supports source-checkout execution rather than wheel resources or
production deployment.  Preserve these boundaries when reusing the architecture for another
analytics scenario; source-specific units, grain and metrics require their own validation.  The
[security policy] describes execution responsibilities, the [workflow map] owns automation
boundaries and the [release policy] owns delivery safeguards.

Use the [configuration reference] to distinguish supported settings from source changes.

## Change Impact and Sources of Truth

Use the [design guidance] for interface and compatibility constraints before changing ownership or
execution boundaries.

Review ingestion and storage contracts in `src/travel_demo/`, shared SQL selection in `dbt/` and
ETLPlus client/transform behavior in `src/travel_demo/pipeline.py`.  Use the
[documentation synchronization guide] to identify affected maintained guides and the
[testing guide] to select validation.  The [test layout] describes suite ownership.  Keep data
grain, units and source interpretation in the [scenario walkthrough] rather than duplicating them
here.

[workflow map]: CI-CD-WORKFLOWS.md
[documentation synchronization guide]: CONTRIBUTING.md#documentation-synchronization
[release policy]: CONTRIBUTING.md#release-policy
[design guidance]: DESIGN.md
[security policy]: SECURITY.md
[scenario walkthrough]: docs/ARCHITECTURE.md
[configuration reference]: docs/CONFIGURATION.md
[archive replay]: docs/REPLAY.md
[shared dbt setup]: docs/SHARED_DBT.md
[testing guide]: docs/TESTING.md
[test layout]: tests/README.md
