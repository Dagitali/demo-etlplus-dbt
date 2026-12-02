# Contributing

Use Python 3.13 and uv. This is a source-checkout demo, not a supported wheel.
Run `uv sync --frozen`, `make lint`, and `make test` from the repository root.
Use synthetic fixtures for offline work; live API access is an explicit opt-in.
Never commit warehouse files, raw responses, credentials, environments, or logs.

## Branches and Review

Create verb-oriented `feature/...` branches from `develop` and open pull requests
back to `develop`. Release integration into `main` requires maintainer review.
For stacked changes, target the preceding feature branch until it merges, then
retarget the dependent PR to `develop`. Use Conventional Commit subjects.
No merge, visibility change, tag, release, or deployment is implicit in a PR.

## Python and Documentation

Use single quotes, 88-character Python lines and NumPy-style public docstrings
with 79-character documentation lines. Describe parameters, return values,
exceptions, UTC dates, units and side effects. Keep runtime metadata in
`pyproject.toml`. Keep README commands synchronized with Make and CI.
Shared contracts must match the sibling demos; orchestration details may differ.
Record user-visible changes in CHANGELOG.md and verification with dated evidence.

## Data Interpretation

The weather risk metric is a transparent exposure heuristic, not actual delays,
a prediction or corporate expense data. Fixtures are explicitly synthetic weather.
Preserve nulls, unit validation, atomic raw partition replacement and dbt tests.
See [architecture](docs/ARCHITECTURE.md) and [sources](docs/SOURCES.md).

## Local Guardrails

Run `uv sync --frozen`, then `uv run pre-commit install` to opt into hooks.
`uv run make check` runs lint, format, strict core typing, Popo and offline tests.
`make format` intentionally rewrites Python; checks never intentionally rewrite it.
`uv run make guardrails` uses pinned Popo from the local virtual environment, not a sibling
checkout. Core ingestion contracts are enforced with NumPy documentation checks.
Framework wrappers and test helpers remain outside strict core typing and are
validated through integration/smoke tests. Popo's static checks do not prove prose
accuracy or replace runtime tests. Pre-push checks require no live APIs.

Run policy Make targets through `uv run make ...`, or activate `.venv` first.
This exposes the pinned Popo CLI consistently, including on macOS Make 3.81.

Use Title Case for all Markdown section and subsection headings, preserving
acronyms, product names and inline code identifiers. Code-block comments are not
headings. Keep local links and heading anchors valid after documentation edits.
