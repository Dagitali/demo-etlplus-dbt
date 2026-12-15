<!--
SHARED_DBT.md
demo-etlplus-dbt/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Shared dbt Package.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Shared dbt Package

- [Ownership and Installation](#ownership-and-installation)
- [Offline Verification](#offline-verification)
- [Reviewed Updates](#reviewed-updates)
- [Stable Contracts](#stable-contracts)

## Ownership and Installation

Models and SQL tests are owned by the public [demo-dbt-travel] repository.  Each consumer keeps
ingestion, profiles, orchestration and warehouse settings.  Consumer and shared-package versions are
independent; committed package metadata records the reviewed combination.

`dbt/packages.yml` pins v0.1.5 to immutable Git commit `e8aaaa1b13e1b6f54c65e890a96c2577401cd3a2`.
Commit `dbt/package-lock.yml`; never replace the revision with a branch name.  `make install`
installs the locked Python environment and runs `make dbt-deps`.  This explicit setup downloads the
Git package without a sibling clone or token.  The generated `dbt/dbt_packages/` directory remains
ignored.  Do not edit it.  No archive, GitHub Release asset or local source bundle is required.

## Offline Verification

`config/dbt-package.json` records the reviewed repository, revision, version, lockfile SHA-256 and
source-file SHA-256 hashes from that Git tree.  The preflight checks dependency metadata before
`dbt deps`; the final check verifies installed models, SQL tests, project metadata and license
bytes.  Added, removed, changed or linked package source files fail verification.  Other upstream
contributor files are not executed or installed as Python dependencies by this integration.

`make dbt-package-check` performs the same verification without network access or writes.  Ordinary
checks and hooks never install packages or rewrite locks.  The reviewed hashes detect drift; they
are not a publisher identity attestation.

## Reviewed Updates

Review the upstream commit and SQL diff first.  Update the Git revision in `dbt/packages.yml` and
`config/dbt-package.json` together, then explicitly run the selected environment's
`dbt deps --project-dir dbt`.  Review the generated lockfile and refresh its SHA-256 and the
upstream source-file hashes in the pin.  Refresh the affected `config/shared-contract.json` hashes
and run the complete gate, fixture smoke and bootstrap checks across all three consumers.  These
intentional update steps are separate from ordinary read-only verification.

Existing `dbt/vendor/` and linked `dbt/dbt_packages/` directories from the former bundle integration
are generated leftovers.  Check for manual edits and archive them if needed before removing only
those directories and running `make install`.  Preserve warehouses, raw archives and environment
files; avoid broad Git cleanup.

## Stable Contracts

The analytics schema and `stg_weather`, `fct_weather_risk` and `mart_airport_day` relations retain
their columns, grain and fixture results.  Consumers must not override the shared fact model's
incremental materialization.  The shared package owns all reusable SQL; consumers have no local
model or test copies and do not depend on a sibling checkout path.

[demo-dbt-travel]: https://github.com/Dagitali/demo-dbt-travel
