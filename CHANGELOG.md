# Changelog

## Unreleased

- Restore DuckDB 2 compatibility in replay/recovery assertions and smoke checks
  through connection execution rather than the removed relation fetchone API.
- Adopt released Popo v0.24.6, require its parser baseline, and pin hook/uv tooling.
- Check locked dependency origins/hashes and audit all registry versions in an
  isolated, locked CI environment with retained reports.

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
