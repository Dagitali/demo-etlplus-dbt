<!--
DEPENDENCIES.md
demo-etlplus-dbt/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Dependency Policy.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Dependency Policy

- [Reviewed Baseline](#reviewed-baseline)
  - [Release Tooling Decision](#release-tooling-decision)
- [Offline Source Checks](#offline-source-checks)
- [Advisory Audit](#advisory-audit)
- [Compatibility and Release Checks](#compatibility-and-release-checks)
- [Shared dbt Source](#shared-dbt-source)

## Reviewed Baseline

Treat `pyproject.toml` as canonical requirements and `uv.lock` as the selected dependency graph.
Review all locked groups, platform variants and source identities.  Read `.pre-commit-config.yaml`
for hook revisions, workflow YAML for action/tool pins and `.make/upstream.json` for copied-rule
provenance.  Keep exact selections in those owning files rather than duplicating a mutable version
list in contributor policy.

### Release Tooling Decision

For Git-sourced tooling, review the immutable commit and the behavior required by this consumer.  A
tag name, source hash or passing standalone check does not establish upstream approval or full
compatibility.  Intentional changes require reviewed metadata/lock updates and consumer validation.

The [historical tooling snapshot] preserves the earlier ETLPlus pin choices and review context.
Those dated statements do not select dependencies or establish current upstream status.

## Offline Source Checks

`make supply-chain` checks all locked dependency groups and platform variants.  Explicit Make setup
and CI also run this preflight before dependency installation.  Only the local project, the declared
immutable Popo Git revision, and hashed HTTPS artifacts from the canonical PyPI registry are
accepted.  Missing hashes, unapproved registries and unexpected Git/local sources fail.  This
validates recorded provenance; it does not independently attest publisher identity or prove an
artifact is safe. uv verifies artifact hashes during installation.

## Advisory Audit

The Dependency Audit workflow runs for dependency PRs, integration pushes, weekly schedules and
explicit manual dispatch.  It exports every locked registry version, including development/audit
tools and platform variants, without installing the application. pip-audit runs in its own locked
tool environment; findings and lookup errors fail the job.  JSON reports are retained for 14 days.

The local editable demo and Git-sourced Popo are excluded from registry advisory lookup because they
have no matching registry release record.  Source checks validate their origins separately.  This
exclusion is not a security clearance; Popo upgrades still require upstream review, source
provenance and consumer tests.  No advisory is ignored and no automatic repair is enabled.  Advisory
requests send package names and versions to the public service, not source files or credentials.
Routine fixture tests remain independent of advisory network access.

## Compatibility and Release Checks

Review actual APIs, data/CLI contracts and source changes against the complete candidate diff.
Expanding a version range or resolving a lock is not compatibility evidence.  Preserve meaningful
correction, replay and recovery assertions rather than weakening tests to accommodate a failure.

Run the complete quality gate, real fixture pipeline and fresh-clone bootstrap after dependency
changes.  Review current advisory outcomes separately from deterministic offline checks.  Use the
[release policy] for candidate-specific validation and authorization.

## Shared dbt Source

The shared SQL package has its own immutable Git selection and reviewed per-file hashes, recorded in
the consumer dbt metadata and package lock.  Explicit setup acquires the package; ordinary checks
reject metadata or installed-source drift without downloading or rewriting it.  Use the
[shared dbt setup] for ownership, exact source selection and the intentional update procedure.

[release policy]: ../CONTRIBUTING.md#release-policy
[shared dbt setup]: SHARED_DBT.md
[historical tooling snapshot]: VERIFICATION.md#tooling-policy-snapshot
