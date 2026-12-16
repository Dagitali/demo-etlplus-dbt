<!--
CHANGELOG.md
demo-etlplus-dbt

Copyright © 2026 Dagitali LLC. All rights reserved.

Maintained project guidance and reference navigation.

Maintainer Notes
- Verify claims against executable sources and preserve historical evidence.
- Keep reference definitions at the bottom, sorted by destination and label.
-->

# Changelog

Use the [reading guide] to interpret release records, preparation history and evidence boundaries.

- [Unreleased](#unreleased)
- [\[0.2.2\] - 2026-12-16](#022---2026-12-16)
- [\[0.2.1\] - 2026-12-15](#021---2026-12-15)
- [\[0.2.0\] - 2026-12-15](#020---2026-12-15)
- [\[0.1.6\] - 2026-12-09](#016---2026-12-09)
- [\[0.1.5\] - 2026-12-09](#015---2026-12-09)
  - [Fixed](#fixed)
  - [Dependency and CI Hardening](#dependency-and-ci-hardening)
  - [Release Preparation](#release-preparation)
- [0.1.4 and Earlier](#014-and-earlier)

## Unreleased

No changes recorded.

## [0.2.2] - 2026-12-16

- Update the immutable astral-sh/setup-uv action pin from 10.4.0 to 10.4.2 in CI and dependency
  auditing, including the corrected dependency-workflow contract checksum from PR #19.
- Align Python distribution metadata, the local lock entry and the dbt consumer wrapper at 0.2.2.
- Record patch-specific upgrades, rollback and validation; retain application behavior, Python
  dependency selections and the independently versioned demo-dbt-travel 0.1.5 package.

## [0.2.1] - 2026-12-15

- Correct the recorded release-index checksum after Markdown line wrapping, restoring the shared
  contract parity gate without weakening byte-integrity checks.
- Align Python distribution metadata, the local lock entry and the dbt consumer wrapper at 0.2.1.
- Add patch-specific upgrade, rollback and validation records; retain runtime behavior, dependency
  selections and the independently versioned demo-dbt-travel 0.1.5 package.

## [0.2.0] - 2026-12-15

- Add checksum-verified, source-preserving offline replay and legacy audit export.
- Expose stage/replay CLI commands, raw-only recovery and portable manifests.
- Serialize cooperating local warehouse writers with bounded waits.
- Stage immutable snapshots and publish raw/dbt under one reentrant writer lock.
- Consume the shared dbt package at a reviewed commit with verified source bytes.
- Source public demo-dbt-travel v0.1.5 through a commit-pinned Git dependency.
- Verify dependency locks and installed SQL hashes offline without mutation.
- Keep setup explicit and CI independent of sibling credentials/clones.
- Adopt the immutable Popo v0.24.8 revision for GitHub-compatible heading separators, with installed
  checker regressions that accept valid double-hyphen fragments and reject missing anchors.
- Capture Python and uv tool paths in installed Git hooks; verify ordinary minimal-PATH commits in
  fresh default/alternate environments, quoted paths and missing-uv setup failures.
- Generalize documentation structure and canonical contributor/release guidance using Popo-style
  reference links, shared Engineering navigation and project-owned operating contracts.
- Add configuration, design, support, workflow and testing guides; correct stale replay and
  scheduler-specific wording while preserving historical release evidence.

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

This entry describes a prepared candidate, not an existing tag or publication.  See
[release preparation].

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

[release notes archive]: docs/releases/README.md
[reading guide]: docs/releases/README.md#reading-the-records
[release preparation]: docs/releases/v0.1.5.md
