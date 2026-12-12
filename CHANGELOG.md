# Changelog

## Unreleased

No additional changes recorded.

## [0.2.0] - 2026-12-09

- Add checksum-verified, source-preserving offline replay and legacy audit export.
- Expose stage/replay CLI commands, raw-only recovery and portable manifests.
- Serialize warehouse operations across CLI and schedulers with bounded waits.
- Stage immutable snapshots and publish raw/dbt under one reentrant writer lock.
- Consume the shared dbt package at a reviewed commit with verified source bytes.
- Source public demo-dbt-travel v0.1.5 through a commit-pinned Git dependency.
- Verify dependency locks and installed SQL hashes offline without mutation.
- Keep setup explicit and CI independent of sibling credentials/clones.
- Move Dagster-specific source mappings into its own integration layer.

## [0.1.6] - 2026-12-09

- Correct stale Make adoption and Popo invocation guidance.
- Distinguish historical integration inspections from current dependency pins.
- Keep all data models, CLI behavior and source semantics unchanged.

## [0.1.5] - 2026-12-09

### Fixed

- Restore DuckDB 2.0.1 compatibility in replay, correction and recovery tests
  using connection execute/fetch instead of the removed relation fetchone API.
- Apply the same correction to the ETLPlus fixture smoke runner.

### Dependency and CI Hardening

- Adopt the verified Popo v0.24.6 commit and require markdown-it-py >=4.3.0,<5.
- Pin the pre-commit hook revision and CI uv version explicitly.
- Validate dependency origins and artifact hashes before installation and in
  ordinary quality gates, with negative and legitimate-control regressions.
- Audit every locked registry version in an isolated, locked tool environment;
  retain advisory reports and fail on findings or lookup errors.
- Keep shared policy, tests and dependency documentation aligned across demos.

### Release Preparation

- Align Python distribution metadata, the local project lock entry and dbt
  project metadata at 0.1.5; previous tagged metadata still reported 0.1.0/1.0.0.
- Add a review-only release record and the GitFlow release integration procedure.
- Preserve CLI commands, warehouse/data contracts, models and risk interpretation.

This entry describes a prepared candidate, not an existing tag or publication.
See [release preparation](docs/releases/v0.1.5.md).

## 0.1.4 and Earlier

These notes were already present in the v0.1.4 tag. They are retained as the
historical baseline and are not newly introduced by 0.1.5.

- Reject stale locks and keep validation commands free of environment syncing.
- Serialize checks before smoke, honor alternate hook environments, and parse
  Markdown headings without interpreting link destinations as title text.

- Align Make architecture, target help and per-target PHONY declarations with Popo.

- Validate source shapes, CLI failures, ordinary Git hooks and heading case.
- Separate unit/integration tests and record public-release blockers.

- Standardize Markdown headings on Title Case across repository documentation.

- Add an MIT license and public contributor/security documentation.
- Document GitFlow review routing and source-checkout support boundaries.
- Refresh hosted CI evidence without changing historical local test records.
- Add pinned local guardrails and typed NumPy ingestion contracts.
- Enforce offline CI, dependency updates and shared contract drift checks.
