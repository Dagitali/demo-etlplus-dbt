# Contributing

Use Python 3.13 and uv. This is a source-checkout demo, not a supported wheel.
Run `uv sync --locked`, `make lint`, and `make test` from the repository root.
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

Run `uv sync --locked`, then `make hooks` to opt into hooks.
`make check` runs lint, format, strict core typing, Popo and offline tests.
`make format` intentionally rewrites Python; checks never intentionally rewrite it.
`make self-check` uses pinned Popo from the local virtual environment, not a sibling
checkout. Core ingestion contracts are enforced with NumPy documentation checks.
Framework wrappers and test helpers remain outside strict core typing and are
validated through integration/smoke tests. Popo's static checks do not prove prose
accuracy or replace runtime tests. Pre-push checks require no live APIs.

Ordinary checks use the selected environment directly; avoid plain `uv run` in
validation commands because it can sync dependencies. Use `make self-check` for
standalone policy checks. Installed hooks export their selected tool environment.

Use Title Case for all Markdown section and subsection headings, preserving
acronyms, product names and inline code identifiers. Code-block comments are not
headings. Keep local links and heading anchors valid after documentation edits.

## Fresh-Clone and Hook Validation

Run `uv sync --locked` followed by `make hooks`. The installer adds the clone's
locked tool directory to each generated hook's PATH. Ordinary Git commits then
work without activating the virtual environment. Reinstall hooks if you move
the clone. The generated files live under Git metadata and are not committed.

Use `make test-unit` for isolated contracts/CLI tests and `make test-integration`
for local database/dbt integration. `make check-pre-push` adds the actual
fixture pipeline. Runtime tests need no live API; installing dependencies needs
network access. `make docs-check` enforces headings outside fenced examples.

## Make Architecture

The root Makefile follows Popo's variable/include/project-target layout. Shared
rules live under [.make](.make/README.md). Put `.PHONY: name` directly above
each phony target, add a `##` help description, and use overridable command/path
variables. Keep project orchestration in the root and generic rules in includes.
`make` runs the ordinary quality gate; `make help` lists targets. `make lint`
checks both Ruff lint and formatting, as in Popo. Setup/hook installation are
explicit. Use `make install` for the validated locked environment and `make hooks` for the
PATH-safe installer. `uv run --no-sync make ...` is available if an explicit wrapper is needed.

## Locked Validation and Alternate Environments

Dependency installation is explicit and uses `uv sync --locked`. A stale lockfile
is an error; update it only with an intentional `uv lock`, then review the diff.
Do not fix CI by allowing validation commands to rewrite uv.lock.

For an alternate environment, pass the same VENV_DIR to `make install` and
`make hooks`. The installer records its actual interpreter environment, not an
assumed .venv path. Hooks run Make directly, without implicit uv synchronization.
CI bootstrap exercises both default and alternate environments with no activated
shell. Use `make show-venv` to inspect selection. PYTHON overrides should be paired
with PYTHON_TOOL_BIN when native subprocess executables live elsewhere.

`make lock-check` verifies current metadata offline without changing uv.lock.
It is included in the normal gate and local commit checks.

## Dependency Updates and Audit

Run `make supply-chain` to validate locked origins and artifact hashes offline.
Dependency updates must pass the full gate and real fixture smoke; expanding a
major-version range alone does not establish API compatibility. The connection
execute/fetch API supports the current DuckDB 2 lock and the declared 1.x range.
See [dependency policy](docs/DEPENDENCIES.md) for advisory checks and exclusions.
