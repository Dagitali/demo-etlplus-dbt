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
- [Required Checks and Local Validation](#required-checks-and-local-validation)
- [Release Boundary](#release-boundary)

## Workflow Overview

| Workflow | Trigger | Responsibility |
| --- | --- | --- |
| [CI] | Push and pull request | Locked setup, policy/quality checks, real fixture pipeline and fresh-clone hook bootstrap |
| [Dependency Audit] | Dependency-related PRs, integration pushes, weekly schedule and manual dispatch | Audit locked registry versions in an isolated tool environment and retain reports |

Bootstrap exercises default and alternate environments, all-file hooks and ordinary Git commits, and
checks that metadata and lockfiles remain unchanged.  Setup requires dependency network access;
fixture tests and smoke do not require a live travel/weather API.  The advisory service is a
separate network dependency.  See [dependency policy] for exclusions and failure behavior, and
inspect workflow YAML for exact filters, permissions and retention.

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
