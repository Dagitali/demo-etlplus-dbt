<!--
CONTRIBUTING.md
demo-etlplus-dbt

Copyright © 2026 Dagitali LLC. All rights reserved.

Development conventions, validation, and documentation responsibilities.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Contributing Guidelines

Use Python 3.13 and uv.  This is a source-checkout demo, not a supported wheel.  Run `make install`,
`make lint`, and `make test` from the repository root.  Use synthetic fixtures for offline work;
live API access is an explicit opt-in.  Never commit warehouse files, raw responses, credentials,
environments, or logs.

- [Ways to Contribute](#ways-to-contribute)
- [Development Workflow](#development-workflow)
  - [Development Setup](#development-setup)
  - [Make Architecture](#make-architecture)
  - [Locked Validation and Alternate Environments](#locked-validation-and-alternate-environments)
- [Protected Branches and PR Routing](#protected-branches-and-pr-routing)
- [Public API and Type Checking](#public-api-and-type-checking)
  - [Data Interpretation](#data-interpretation)
- [Local Quality Gates](#local-quality-gates)
  - [GitHub Automation](#github-automation)
  - [Shared Contracts](#shared-contracts)
  - [Dependency Updates and Audit](#dependency-updates-and-audit)
- [Testing](#testing)
  - [Release Preparation](#release-preparation)
  - [Release Policy](#release-policy)
  - [Recovery Notes](#recovery-notes)
- [Documentation](#documentation)
  - [Documentation Style](#documentation-style)
  - [Documentation Synchronization](#documentation-synchronization)
- [Community Standards](#community-standards)

## Ways to Contribute

Report reproducible problems, improve documentation or propose focused changes to documented
behavior.  Use the [support guide] for reports and the [security policy] for sensitive findings.
Automated contributors follow the [agent instructions].

## Development Workflow

Make changes on the maintainer-designated short-lived branch, keep the diff focused and run the
checks appropriate to the edited boundary.  Use the [branch-protection guide] for routing and
authorization rules.

### Development Setup

Use the shared [onboarding procedure] for orientation, then follow the actual Python/dbt setup
below.  Prerequisites stated for the documentation repository do not replace this application's
requirements.

Run `make install` followed by `make hooks` from a shell with `uv` on PATH.  The installer captures
the selected environment's tool directory and the discovered `uv` directory in both generated hooks.
GUI Git commits then work without shell activation or an inherited `uv` search path.  Installation
fails before replacing hooks if `uv` is unavailable.  Reinstall hooks after moving the clone,
selected environment or `uv` executable.  Generated hooks live under Git metadata and are not
committed.

Bootstrap verification exercises ordinary Git commits with a minimal GUI-style PATH in both default
and alternate environments.  Unit tests cover quoted tool paths and missing-`uv` setup errors.

Use `make test-unit` for isolated contracts/CLI tests and `make test-integration` for local
database/dbt integration.  `make check-pre-push` adds the actual fixture pipeline.  Runtime tests
need no live API; installing dependencies needs network access.  `make docs-check` enforces headings
outside fenced examples.

### Make Architecture

The root Makefile follows Popo's variable/include/project-target layout.  Shared rules live under
[Make guide].  Put `.PHONY: name` directly above each phony target, add a `##` help description, and
use overridable command/path variables.  Keep project orchestration in the root and generic rules in
includes.  `make` runs the ordinary quality gate; `make help` lists targets.  `make lint` checks
both Ruff lint and formatting, as in Popo.  Setup/hook installation are explicit.  Use
`make install` for the validated locked environment and `make hooks` for the PATH-safe installer.
`uv run --no-sync make ...` is available if an explicit wrapper is needed.

### Locked Validation and Alternate Environments

Dependency installation is explicit and uses `uv sync --locked`.  A stale lockfile is an error;
update it only with an intentional `uv lock`, then review the diff.  Do not fix CI by allowing
validation commands to rewrite uv.lock.

For an alternate environment, pass the same VENV_DIR to `make install` and `make hooks`.  The
installer records its actual interpreter environment, not an assumed .venv path.  Hooks run Make
directly, without implicit uv synchronization.  CI bootstrap exercises both default and alternate
environments with no activated shell.  Use `make show-venv` to inspect selection.  PYTHON overrides
should be paired with PYTHON_TOOL_BIN when native subprocess executables live elsewhere.

`make lock-check` verifies current metadata offline without changing uv.lock.  It is included in the
normal gate and local commit checks.

## Protected Branches and PR Routing

Use [shared branch protection] for general review considerations.  This section and actual hosted
rules own the project's branches, checks and authorized integration route.

Start verb-oriented `feature/...` or `bugfix/...` branches from `develop`; never implement changes
on a long-running integration branch.  Follow maintainer instructions for review and integration.
When a PR is requested, target `develop`; stacked work may target the preceding feature branch until
it merges.  Do not create a PR or release branch merely because release preparation is discussed.
Use Conventional Commit subjects.  Integration, tagging, publication and deployment each require
explicit authorization.  See the [release policy] for the GitFlow release boundary.

`config/branch-protection.json` declares intended policy.  Inspect hosted rules before integration;
a checked-in file does not prove enforcement or establish an exception for a local GitFlow finish.
Follow the authorized workflow and report a conflict instead of changing settings implicitly.

## Public API and Type Checking

Review the [design guidance] for interface, data and configuration boundaries alongside typing.

Use single quotes, 88-character Python lines and NumPy-style public docstrings with 79-character
documentation lines.  Describe parameters, return values, exceptions, UTC dates, units and side
effects.  Keep runtime metadata in `pyproject.toml`.  Keep README commands synchronized with Make
and CI.  Shared contracts must match the sibling demos; orchestration details may differ.  Record
user-visible changes in the [changelog] and verification with dated evidence.

### Data Interpretation

Keep source units, data grain and metric interpretation in the [scenario walkthrough] and
[source evaluation].  Preserve null handling, unit validation, partition replacement and dbt tests
when adapting the application to another source.  Documentation changes do not establish a new
prediction, operational-delay or confidential-data contract.

## Local Quality Gates

Run `make install`, then `make hooks` to opt into hooks.  `make check` runs lint, format, strict
core typing, Popo and offline tests.  `make format` intentionally rewrites Python; checks never
intentionally rewrite it.  `make self-check` uses pinned Popo from the local virtual environment,
not a sibling checkout.  Core ingestion contracts are enforced with NumPy documentation checks.
Framework wrappers and test helpers remain outside strict core typing and are validated through
integration/smoke tests.  Popo's static checks do not prove prose accuracy or replace runtime tests.
Pre-push checks require no live APIs.

Ordinary checks use the selected environment directly; avoid plain `uv run` in validation commands
because it can sync dependencies.  Use `make self-check` for standalone policy checks.  Installed
hooks export their selected tool environment.

Use Title Case for all Markdown section and subsection headings, preserving acronyms, product names
and inline code identifiers.  Code-block comments are not headings.  Keep local links and heading
anchors valid after documentation edits.

### GitHub Automation

The [CI workflow] declares executable jobs.  Use [required-check transitions] when planning a
context or trigger change; the shared procedure does not authorize a hosted settings update.

`make check` runs lint/format validation, strict core typing, repository policy, Markdown
heading/link checks, shared-contract parity and unit/integration tests.  `make check-pre-push` then
runs the actual fixture pipeline.  Its recipe serializes smoke after successful checks under both
ordinary and parallel Make.

CI validates the lockfile with `uv sync --locked` during explicit setup.  Later quality commands use
installed tools directly.  Its dedicated Popo step is followed by the remaining quality components;
it does not repeat the full policy profile.  Bootstrap CI installs fresh default and alternate
environments, verifies all-file hooks and ordinary Git commits, and asserts metadata/lock bytes stay
unchanged.  Dependency downloads and public Git access belong to setup/bootstrap; application tests
and fixture smoke require no live travel/weather API.

### Shared Contracts

Each clone verifies SQL, fixtures, shared validation tooling and Make includes against its committed
manifest.  Independent manifests alone cannot prove synchronization across repositories.  Compare
actual sibling clones before integrating shared changes:

```sh
REFERENCE_PROJECT=/absolute/path/to/reviewed-reference
.venv/bin/python -m travel_demo.parity --reference "$REFERENCE_PROJECT"
```

Intentional shared changes must update the affected implementations and manifests through the
maintainer-authorized review process.  Do not regenerate hashes to suppress unexplained drift.

### Dependency Updates and Audit

Run `make supply-chain` to validate locked origins and artifact hashes offline.  Dependency updates
must pass the full gate and real fixture smoke; expanding a major-version range alone does not
establish API compatibility.  The connection execute/fetch API supports the current DuckDB 2 lock
and the declared 1.x range.  See [dependency policy] for advisory checks and exclusions.

## Testing

Use the [test layout] for discovery, fixtures and suite boundaries, and the [testing guide] for gate
selection and recording results.  Default tests are deterministic and use local temporary data;
setup, advisory checks and live-source operations have distinct network requirements.

### Release Preparation

Use [Python release guidance] for compatibility review, applying only the supported source-checkout
contract.  Generic artifact examples do not require or establish wheel/sdist publication here.

Use the shared blank template with the project's [release record requirements].  Preserve the local
section order, source-checkout support and actual evidence boundaries.

Create `release/MAJOR.MINOR.PATCH` from the reviewed `develop` baseline only after the maintainer
explicitly authorizes a release candidate.  Preparing documentation or fixing a bug does not imply
that authorization.  Keep release-branch changes limited to approved fixes, version consistency,
final changelog/release notes and evidence.  Features and routine fixes belong on their own branches
into `develop`.  Use the [release archive] and [release notes template] for candidate-specific
scope.

Prepare versioned notes in final release form, with an explicit date, upgrade instructions and
operating boundaries.  This editorial convention does not create a Git tag, GitHub release or
deployed artifact.  Run the full gate, fixture smoke, fresh-clone bootstrap and current dependency
audit against the release revision.

### Release Policy

Review and successful CI do not authorize integration, tagging, publication or a visibility change.
Follow the maintainer-authorized GitFlow path: use release PRs when requested, or the configured
local GitFlow finish workflow when explicitly authorized.  Local finishing integrates the reviewed
release into `main` and `develop` and creates its annotated tag; inspect those results before
pushing.  GitHub publication remains a separate action.  Never run finish commands while candidate
review or release authorization is pending.

- Review feature and bugfix changes into `develop` before authorizing release integration.
- Confirm license, current default-branch docs and relevant hosted CI results.
- Verify supported branch protections, required checks and review rules.
- Verify private vulnerability reporting and maintainer notification delivery.
- Review tracked content and history for unintended private material.
- Change visibility only after explicit approval; no Make target publishes.

Treat `config/branch-protection.json` as a policy declaration, not proof of live enforcement.
Before integration, inspect the actual branch rules, required checks, review requirements and
administrator bypass behavior.  Confirm that the authorized GitFlow workflow is supported rather
than inferring it from a configuration file or an earlier settings snapshot.

Use the [security policy] for private reporting and notification responsibilities, and
[verification history] for dated observations.  Past results describe their revision and time; they
do not establish the current hosted configuration.

This is a source-checkout demo.  Distribution publishing and automated deployment are intentionally
outside its quality/release contract.

### Recovery Notes

Use the [repository incident procedure] to identify the exact failing revision, job and first
meaningful error.  [learnings] records reusable symptom/cause/verification patterns; local commands
and candidate evidence remain in this repository.

For environment or generated-package drift, inspect the selected environment with `make show-venv`
and rerun explicit setup before validation.  Retain warehouses and raw archives.  Use the
[archive replay] guide for supported data recovery and the [release archive] for version-specific
rollback effects; a code rollback does not establish warehouse compatibility.  Do not move
historical tags or weaken checks to suppress an unexplained mismatch.

## Documentation

### Documentation Style

Use the [engineering guidance] map for shared procedures and templates.  Retain local commands,
contracts and evidence rather than importing another project's runtime or release promises.

Use a file-overview HTML comment naming the file, project/path, purpose and maintainer notes.  Keep
issue-template YAML frontmatter first.  Use a contents list for guides with subsections and Title
Case at every heading level, preserving product names, acronyms and code identifiers.  Use
reference-style links for document paths and URLs; keep fragment-only contents links inline.  Keep
reference-link definitions together at the bottom of each document.  Sort them lexicographically by
destination URL or path exactly as written (case-sensitive), then by label as a tie-breaker.
Preserve destination casing, fragments and encoding.  For equivalent guides, reuse the reference
labels from the corresponding Popo document, including their capitalization; keep scenario-specific
labels when no equivalent exists.  Do not duplicate definitions that differ only by label case.
Prefer generic procedures with explicit configurable inputs; keep scenario-specific units, fixtures
and interpretation in the scenario guides.  Do not copy Popo’s package-publication, platform-support
or governance promises into this demo.  Use the [documentation index] to find the canonical guide
for a task.

### Documentation Synchronization

| Claim | Source of Truth | Guides to Review |
| --- | --- | --- |
| Python support, dependencies and version | `pyproject.toml`, `uv.lock` | [README], [dependency policy] and [release archive] |
| Runtime settings and CLI flags | `src/travel_demo/`, `dbt/profiles.yml` | [configuration reference] and [README] |
| Commands, environments and hooks | `Makefile`, `.make/`, hook installer | This guide, [testing guide] and [Make guide] |
| Acquisition, partitions, locks and replay | `src/travel_demo/`, tests | [architecture], [scenario walkthrough], [source evaluation] and [archive replay] |
| Shared SQL ownership and immutable source | `dbt/packages.yml`, dbt lock and `config/dbt-package.json` | [shared dbt setup] and [release archive] |
| CI triggers, permissions and checks | `.github/workflows/`, bootstrap script | [workflow map], [release policy] and [dependency policy] |
| Release scope and evidence | Reviewed diff, metadata, tags and dated execution records | [changelog] and [release archive] |
| Hosted protections and reporting | Live settings and maintainer-confirmed contact | [security policy] and [readiness guide] |

Search references when behavior changes and update the smallest set of maintained guides.  Link to
canonical explanations instead of copying procedures into release records or agent instructions.
Preserve historical evidence and distinguish it from current claims.  Workflow files describe
intended automation, not proof of hosted configuration.  Documentation work does not authorize
changes to implementation, permissions, publication or repository settings.  Run `make docs-check`
and review accuracy, external links and private content separately.  Use the [support guide] for
reporting boundaries and the [MIT License] for license terms.

## Community Standards

Keep reports reproducible and respectful.  Follow the [support guide] and [security policy] for
public/private reporting boundaries.  The [MIT License] states the repository's license terms; this
guide does not introduce a production support SLA.

[branch-protection guide]: #protected-branches-and-pr-routing
[release policy]: #release-policy
[CI workflow]: .github/workflows/ci.yml
[Make guide]: .make/README.md
[agent instructions]: AGENTS.md
[architecture]: ARCHITECTURE.md
[changelog]: CHANGELOG.md
[workflow map]: CI-CD-WORKFLOWS.md
[design guidance]: DESIGN.md
[MIT License]: LICENSE
[README]: README.md
[security policy]: SECURITY.md
[support guide]: SUPPORT.md
[scenario walkthrough]: docs/ARCHITECTURE.md
[configuration reference]: docs/CONFIGURATION.md
[dependency policy]: docs/DEPENDENCIES.md
[readiness guide]: docs/READINESS.md
[documentation index]: docs/README.md
[archive replay]: docs/REPLAY.md
[shared dbt setup]: docs/SHARED_DBT.md
[source evaluation]: docs/SOURCES.md
[testing guide]: docs/TESTING.md
[verification history]: docs/VERIFICATION.md
[engineering guidance]: docs/engineering.md
[release archive]: docs/releases/README.md
[release record requirements]: docs/releases/TEMPLATE.md
[onboarding procedure]: https://github.com/Dagitali/engineering/blob/main/development/onboarding.md
[shared branch protection]: https://github.com/Dagitali/engineering/blob/main/governance/branch-protection.md
[learnings]: https://github.com/Dagitali/engineering/blob/main/learnings/python-and-repository-tooling.md
[Python release guidance]: https://github.com/Dagitali/engineering/blob/main/releases/python-packages.md
[repository incident procedure]: https://github.com/Dagitali/engineering/blob/main/runbooks/repository-ci-incident.md
[required-check transitions]: https://github.com/Dagitali/engineering/blob/main/runbooks/update-required-checks.md
[release notes template]: https://github.com/Dagitali/engineering/blob/main/templates/releases/python-package.md
[test layout]: tests/README.md
