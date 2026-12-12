# Dependency Policy

## Reviewed Baseline

Popo uses the verified v0.24.6 commit
`969c013ec74effc3313a8e5bb08cb29e24bfc653`, rather than an unreleased review
revision. markdown-it-py requires >=4.3.0,<5. Runtime and development packages,
including the isolated pip-audit 2.10.1 tool group, resolve through uv.lock.
Registry artifacts carry SHA-256 hashes. The pre-commit-hooks v6.0.0 revision
is pinned to its full commit; CI pins remote actions and uv 0.13.13 explicitly.

## Offline Source Checks

`make supply-chain` checks all locked dependency groups and platform variants.
Explicit Make setup and CI also run this preflight before dependency installation.
Only the local project, the declared immutable Popo Git revision, and hashed
HTTPS artifacts from the canonical PyPI registry are accepted. Missing hashes,
unapproved registries and unexpected Git/local sources fail. This validates
recorded provenance; it does not independently attest publisher identity or
prove an artifact is safe. uv verifies artifact hashes during installation.

## Advisory Audit

The Dependency Audit workflow runs for dependency PRs, integration pushes,
weekly schedules and explicit manual dispatch. It exports every locked registry
version, including development/audit tools and platform variants, without
installing the application. pip-audit runs in its own locked tool environment;
findings and lookup errors fail the job. JSON reports are retained for 14 days.

The local editable demo and Git-sourced Popo are excluded from registry advisory
lookup because they have no matching registry release record. Source checks
validate their origins separately. This exclusion is not a security clearance;
Popo upgrades still require upstream review, source provenance and consumer tests.
No advisory is ignored and no automatic repair is enabled. Advisory requests send
package names and versions to the public service, not source files or credentials.
Routine fixture tests remain independent of advisory network access.

## Compatibility and Release Checks

DuckDB 2 removed fetchone from relations. Tests and smoke queries now use the
connection execute/fetch API, preserving the same row-count, replay, correction
and recovery assertions. Do not downgrade the lock or weaken tests to hide an
incompatible upgrade. Run `make check-pre-push` and fresh-clone bootstrap after
dependency changes; review lock diffs and current audit results before release.

## Shared dbt Source

The shared SQL package is a separate immutable Git dependency on public
demo-dbt-travel v0.1.5. The committed dbt lockfile and reviewed per-file SHA-256
hashes are verified offline. Explicit setup resolves the Git package; ordinary
checks reject metadata or installed-source drift without fetching or writing.
See [shared dbt setup](SHARED_DBT.md) for the intentional update procedure.
