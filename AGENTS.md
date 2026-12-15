<!--
AGENTS.md
demo-etlplus-dbt

Copyright © 2026 Dagitali LLC. All rights reserved.

Agent Instructions.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Agent Instructions

These instructions apply to automated coding agents working in this repository.  User instructions
take precedence.  Use the [contributing guide] for shared development procedures.

- [Repository Boundaries](#repository-boundaries)
- [Agent Operating Model](#agent-operating-model)
- [Repository Map](#repository-map)
- [Development Policy](#development-policy)
- [Documentation Obligations](#documentation-obligations)
- [Validation Commands](#validation-commands)
- [Git and Automation](#git-and-automation)
- [Release Readiness](#release-readiness)
- [Validation and Completion](#validation-and-completion)
- [Completion Report](#completion-report)

## Repository Boundaries

Treat `pyproject.toml` as canonical package and tool metadata.  Preserve the `src/` layout, offline
fixtures and source-checkout execution contract.  Keep ingestion, storage, shared transformations
and orchestration separate.  Use the [architecture] and [workflow map] to identify ownership.

## Agent Operating Model

Use the shared [agent workflow] and [task templates] to turn discussion into bounded work.  Apply
this repository's contracts and commands rather than another project's prerequisites.

Inspect Git status and applicable instructions before editing.  Preserve unrelated changes, staged
work and user-owned files.  Verify commands against Make and automation against workflow sources.
Do not stage, commit or push implicitly.  Keep generated environments, warehouses, logs and
downloaded packages out of source edits.

## Repository Map

- `src/travel_demo/` owns ingestion, validated persistence, locks, replay and the common CLI.
- `src/travel_demo/pipeline.py` owns the sequential ETLPlus workflow; `scripts/` contains bootstrap
  and fixture smoke entry points.
- `dbt/` owns consumer configuration and the immutable shared SQL pin, not generated package source.
- `tests/unit/` and `tests/integration/` own deterministic contract and local pipeline validation.
- `Makefile`, `.make/` and `.github/workflows/` own contributor and hosted automation.
- Root Markdown provides entry points; `docs/` contains detailed operating guides and records.

## Development Policy

Follow the [contributing guide] for Python style, NumPy docstrings and core typing.  Keep tests
independent of live services.  Do not weaken policies to conceal failures.  Keep shared SQL,
fixtures and data contracts comparable across demos while preserving orchestration differences.

Mirror Popo's root-variable/include/project-target Make layout.  Keep reusable rules under `.make`
and place `.PHONY` immediately above each phony target.  Keep checks read-only, setup explicit and
copied-file provenance reviewable.

## Documentation Obligations

Use the [documentation synchronization guide] to identify sources of truth and affected guides.
Prefer canonical links to duplicate procedures.  Keep reusable guidance independent of one data
scenario; preserve source-specific units and interpretation in the operating guides.

Use Title Case for headings while preserving product names, acronyms and code identifiers.  Use
bottom-of-document reference definitions sorted by destination then label, reusing equivalent Popo
labels.  Documentation work does not authorize implementation, permission or hosted-setting changes.

## Validation Commands

| Change | Focused Validation |
| --- | --- |
| Markdown | `make docs-check guardrails parity` |
| Python contracts or CLI | `make lint typecheck test-unit` |
| Storage, dbt or recovery | `make test-integration` |
| Hook installation or bootstrap | Regression tests and fresh-clone default/alternate validation |
| Candidate release | Full gate, fixture smoke, bootstrap and advisory checks in the [release policy] |

Use the selected locked environment.  Checks must not synchronize dependencies implicitly.  A local
pass does not establish live API availability or hosted CI success.  See the [testing guide] for
test selection and evidence boundaries, and the [test layout] for discovery and fixture ownership.

## Git and Automation

Use the [branch-protection guide] for this project's routing and hosted-setting boundaries.

Implement changes on a short-lived feature or bugfix branch, never directly on `main` or `develop`.
Follow the maintainer's requested branch and review workflow.  When a PR is requested, target
`develop` unless directed otherwise.  Do not create PRs or release branches merely because release
preparation is discussed.  Never merge, tag, publish, change visibility or alter repository rules
without explicit authorization.

## Release Readiness

Apply the shared [release playbook] through this project's release policy and explicit task
authority.

Use the [release policy] for candidate scope, version consistency, evidence and separately
authorized GitFlow operations.  Preserve historical tags and distinguish prepared notes from actual
release or publication outcomes.

## Validation and Completion

Run checks appropriate to the edited boundary and inspect the final diff.  Keep shared hashes
aligned with deliberate file changes; do not refresh them to hide unexplained drift.  Report
unfinished checks and actual blockers without treating them as permission to weaken validation.

## Completion Report

Use [learnings] for reusable diagnosis patterns; keep private evidence out of public guidance.

State what changed, where, the commands and outcomes, remaining limitations, and whether changes are
staged, committed or pushed.  Distinguish local evidence from hosted results.

[architecture]: ARCHITECTURE.md
[workflow map]: CI-CD-WORKFLOWS.md
[contributing guide]: CONTRIBUTING.md
[documentation synchronization guide]: CONTRIBUTING.md#documentation-synchronization
[branch-protection guide]: CONTRIBUTING.md#protected-branches-and-pr-routing
[release policy]: CONTRIBUTING.md#release-policy
[testing guide]: docs/TESTING.md
[agent workflow]: https://github.com/Dagitali/engineering/blob/main/development/agent-assisted-workflow.md
[learnings]: https://github.com/Dagitali/engineering/blob/main/learnings/python-and-repository-tooling.md
[release playbook]: https://github.com/Dagitali/engineering/blob/main/playbooks/release.md
[task templates]: https://github.com/Dagitali/engineering/blob/main/templates/development-task.md
[test layout]: tests/README.md
