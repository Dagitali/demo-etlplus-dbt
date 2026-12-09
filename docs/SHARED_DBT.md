# Shared dbt Package

## Ownership and Installation

Models and SQL tests are owned by the private demo-travel-dbt repository.
The revision and source archive SHA-256 are in config/dbt-package.json. The
committed source bundle is generated from that immutable Git tree; it contains
LICENSE, dbt_project.yml, models and SQL tests. Consumers keep profiles and orchestration.
`make install` verifies and installs it, then resolves the local dbt dependency.
`make dbt-package-check` compares installed bytes without installing or syncing.
No adjacent clone or cross-repository credential is required by CI.

## Reviewed Updates

Approve the upstream shared-package PR before integrating its consumers. Export
only the documented package paths from the approved commit, update the revision
and digest together, run dbt-deps, then review package-lock.yml and all consumer
migration/smoke tests. Never hand-edit vendor or dbt_packages. Local source
bundles avoid granting private CI broader credentials; Git package transport can
be adopted separately once authentication is intentionally configured.

## Stable Contracts

The analytics schema and stg_weather, fct_weather_risk and mart_airport_day
relations retain their columns, grain and fixture results. Dagster source keys
are provided by its translator. dbt manifest unique IDs acquire the shared
package namespace; generated manifests must be rebuilt during explicit parse.
