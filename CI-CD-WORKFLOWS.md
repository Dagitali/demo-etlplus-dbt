<!--
CI-CD-WORKFLOWS.md
demo-etlplus-dbt

Copyright © 2026 Dagitali LLC. All rights reserved.

Workflow roles, triggers, validation layers, and publication boundaries.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# CI/CD Workflow Map

The workflow YAML and Make recipes are authoritative for automation.  This map explains their roles;
it does not establish hosted branch protections or authorize publication.

- [Workflow Overview](#workflow-overview)
- [CI](#ci)
- [Security Checks](#security-checks)
- [Disposable Installation Test](#disposable-installation-test)
- [How the Workflows Interact](#how-the-workflows-interact)
- [Required Checks and Local Validation](#required-checks-and-local-validation)
- [Release Boundary](#release-boundary)

## Workflow Overview

| Workflow | Trigger | Responsibility |
| --- | --- | --- |
| [CI] | Push and pull request | Locked setup, policy/quality checks, real fixture pipeline and fresh-clone hook bootstrap |
| [Dependency Audit] | Dependency-related PRs, integration pushes, weekly schedule and manual dispatch | Audit locked registry versions in an isolated tool environment and retain reports |

## CI

The `local-pipeline` job runs on Ubuntu with Python 3.13.  It validates dependency sources before
locked installation, explicitly installs the verified shared dbt package, then runs repository
policy, remaining quality/contract checks, tests and the real fixture pipeline.

The smoke executes ETLPlus projections and three dbt builds across two synthetic dates and a replay,
then asserts the final fact and airport-day row counts.  It exercises the sequential workflow
without live weather API access.  Setup requires dependency downloads and public Git access.

Remote actions are pinned to full commit SHAs.  Checkout disables persisted credentials, and the CI
workflow grants read access to repository contents.  Exact steps and permissions remain in the YAML.

## Security Checks

[Dependency Audit] exports all locked registry versions after source validation and installs the
locked auditor in an isolated environment.  Advisory queries send package names and versions to the
public service; findings and lookup errors fail the job.  The workflow attempts to retain its JSON
report even on failure, with a 14-day retention period.  A failure before report creation may leave
no artifact.  It performs no automatic dependency repairs.

See [dependency policy] for registry exclusions and verification boundaries.  The audit uses its own
path filters, integration-branch triggers, weekly schedule and manual dispatch; it does not run for
every documentation-only PR.

## Disposable Installation Test

The independent `bootstrap` job invokes `scripts/check_bootstrap.py`.  It exercises fresh-clone
setup with default and alternate environments, all-file hooks and ordinary Git commits.  Commit
subprocesses inherit only the OS default PATH, verifying the captured Python and uv directories.
Metadata and lock bytes must remain unchanged.

This validates source-checkout installation and installed-hook behavior.  Wheel-resource execution
and published-package installation remain outside this project's contract.

## How the Workflows Interact

The two CI jobs report independently, and Dependency Audit has a separate trigger set.  A successful
pipeline does not substitute for bootstrap or an advisory result; absence of an audit on a PR is not
an audit pass.  Record each result against the revision and environment it actually checked.

Use the [workflow YAML][CI] for exact execution order and the [branch-protection guide] for hosted
requirements.  Follow the [required-check runbook] when coordinating changed result names and hosted
rules.  Workflow definitions alone do not establish that GitHub enforces their results.

## Required Checks and Local Validation

The [contributing guide] provides the common entry points.  `make check-pre-push` orders the
complete offline gate before the fixture pipeline, including with parallel Make.  CI separates
policy from the remaining checks to avoid repeating the full profile.  Consult the [testing guide]
when selecting a focused local check or recording evidence.  A successful workflow is evidence for
its revision; review the candidate's current results.  The [branch-protection guide] describes
routing and the need to inspect actual hosted rules before integration.

## Release Boundary

These workflows validate source checkouts.  They do not publish distributions, deploy services,
create tags or change repository visibility.  The [release policy] owns GitFlow routing and the
maintainer checklist.  Hosted required checks and security-reporting settings must be verified
separately before each release.

[CI]: .github/workflows/ci.yml
[Dependency Audit]: .github/workflows/dependencies.yml
[contributing guide]: CONTRIBUTING.md
[branch-protection guide]: CONTRIBUTING.md#protected-branches-and-pr-routing
[release policy]: CONTRIBUTING.md#release-policy
[dependency policy]: docs/DEPENDENCIES.md
[testing guide]: docs/TESTING.md
[required-check runbook]: https://github.com/Dagitali/engineering/blob/main/runbooks/update-required-checks.md
