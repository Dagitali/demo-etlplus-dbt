<!--
ARCHITECTURE.md
demo-etlplus-dbt/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Scenario Architecture and Interview Walkthrough.

Maintainer Notes
- Verify claims against executable sources and preserve historical evidence.
- Keep reference definitions at the bottom, sorted by destination and label.
-->

# Scenario Architecture and Interview Walkthrough

See [architecture] for the reusable layer boundaries.

`NWS / synthetic fixture -> immutable content-addressed JSON -> validated raw.weather`
`-> dbt stg_weather -> incremental fct_weather_risk -> mart_airport_day`

Grain: station + UTC observation timestamp; source corrections replace that key.  Each execution
downloads one complete day for all three airports before changing data.  All raw replacements and a
successful-load audit record commit in one DuckDB transaction.  An append-only audit stores row
counts, mode and snapshot SHA256/path.  Failed loads leave the prior partition intact; partial
archives can remain for investigation.  Replays replace a partition, never append duplicate facts.
dbt removes the selected partition before incremental insert so disappeared observations do not
survive.  First dbt build processes all retained raw dates; later builds process the selected day.
The small daily aggregate is a view over all incremental facts. dbt has its own transaction; raw +
dbt are not one atomic publication.  On dbt failure rerun build for the same date.  Pre-hooks
execute in the dbt model transaction; integration tests verify correction/deletion.

Quality: unit/range/station/time contracts before load, PK uniqueness, explicit missing measures,
per-date airport coverage, mart grain and metric bounds, full raw/fact reconciliation.  No minimum
observation cadence is enforced: coverage is a presence check, not proof of 24-hour completeness.
Monitor observation counts and missingness before real decisions.  Use [archive replay] for the
public replay CLI, portable manifests and raw-only recovery.

- [Operational Boundaries](#operational-boundaries)
- [Five-Minute Interview Story](#five-minute-interview-story)
- [Current Dagitali Reuse](#current-dagitali-reuse)
- [Shared Transformations](#shared-transformations)

## Operational Boundaries

POSIX advisory locks serialize complete ingest/build operations across all cooperating local CLI and
orchestrator entry points.  The lock is warehouse-scoped, reentrant in one thread and released by
the kernel on process exit.  Set TRAVEL_LOCK_TIMEOUT to a finite nonnegative number of seconds
(default 30).  Linux/macOS local filesystems are supported; Windows, distributed workers without a
shared local filesystem, network lock semantics and non-cooperating writers are outside this demo's
contract.  Lock files remain in place to preserve inode identity.  Raw and dbt transactions are
still separate; dbt failure requires a retry, not an automatic claim of atomic publication.

The sequential workflow stages immutable snapshots before locked publication.  Explicit replay
restores captured inputs without another source request.  Separate warehouses have independent
locks, and CLI dbt builds use unique artifact paths.  ETLPlus handles bounded HTTP retries; this
application does not start a persistent scheduler.

## Five-Minute Interview Story

1. State the stakeholder question: which Northeast airports had elevated weather exposure?
2. Show `make demo`, the three mart rows and provenance.  Explain proxy vs actual delays.
3. Replay the date: stable fact count, additional audit row.
4. Run the two-day fixture backfill and demonstrate late correction tests.
5. Show ETLPlus client/retry configuration, dbt lineage and partition semantics.
6. Discuss single-writer local tradeoff and moving dbt SQL to an enterprise warehouse.

## Current Dagitali Reuse

See [integration] for current ETLPlus and Popo reuse decisions.  Use the [Make guide] for adopted
rule provenance and reviewed customizations, and [shared dbt setup] for external SQL ownership.
Current dependency selections belong in committed metadata; inspection revisions remain historical
context.  Each consumer verifies its fixture and data contracts in its own checkout.

## Shared Transformations

Models and SQL tests now come from the pinned [shared dbt setup].  The consumer owns its profile and
orchestration rather than editable SQL copies.

[Make guide]: ../.make/README.md
[architecture]: ../ARCHITECTURE.md
[integration]: INTEGRATION.md
[archive replay]: REPLAY.md
[shared dbt setup]: SHARED_DBT.md
