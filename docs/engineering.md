<!--
engineering.md
demo-etlplus-dbt/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Shared procedures and project-owned documentation boundaries.

Maintainer Notes
- Link shared sources directly; retain local commands, data contracts, and release evidence.
- Shared examples do not authorize repository or release operations.
-->

# Shared Engineering Guidance

Reusable procedures and blank templates live in the public Dagitali Engineering repository, as in
Popo.  Links target the shared `main` branch; contributors do not need a sibling clone.  The project
retains its executable contracts, commands and completed release records locally.

- [Shared Procedures](#shared-procedures)
- [Retained Local Authority](#retained-local-authority)
- [Updates and Recovery](#updates-and-recovery)
- [Validation](#validation)

## Shared Procedures

| Need | Shared Source | Local Contract |
| --- | --- | --- |
| Select tests and describe compatibility evidence | [Python testing] | [project testing guide] and [test layout] |
| Prepare and close out a release | [release playbook] | [release policy] and [release archive] |
| Draft a blank release record | [release notes template] | [release record requirements] and versioned records |

Use shared procedures as reusable guidance, then apply this project's actual environment, command,
interface and evidence boundaries.  Keep a single maintained procedure rather than copying general
instructions into every guide.  Shared references do not replace local source or tool metadata.

For the remaining planning and recovery boundaries:

| Need | Shared Source | Local Contract |
| --- | --- | --- |
| Orient a contributor | [development guidance] and [onboarding procedure] | Actual Python/dbt setup in [contributing] |
| Scope a coding-agent task | [agent workflow] and [task templates] | [agent instructions] |
| Review an interface | [interface checklist] and [change management] | [design guidance] and candidate scope |
| Diagnose CI or change required checks | [repository incident procedure] and [required-check transitions] | Exact workflow, failing revision and local routing |
| Review branch safeguards | [shared branch protection] | Project routing, actual hosted rules and explicit authority |
| Review release compatibility | [Python release guidance] | Source-checkout contract and [release policy] |
| Record a material technical claim | [evidence inventory template] | Dated, scoped local evidence and disclosure boundaries |
| Find reusable background | [learnings] and [references] | Current source and configuration remain authoritative |

Onboarding examples describe their owning repository; this application still requires its own locked
Python/dbt setup.  Evidence inventories are optional aids for material claims, not a new mandatory
gate for routine edits.  Shared files remain at their source with [license and notices]; this
project links them rather than copying their content or adopting their repository policy.

## Retained Local Authority

The [agent instructions] and [contributing] guide own repository behavior and explicit task
authorization.  Architecture, configuration, execution integration, source/data interpretation,
warehouse recovery and shared SQL selection remain beside their implementation.  Community-health
files, licensing, test discovery, Make commands and versioned evidence retain their local authority.

This project supports source-checkout execution.  Generic wheel/sdist examples do not add a package
artifact contract.  Shared release guidance does not choose GitFlow branches, require a PR, create
tags, publish a release, configure hosted rules or establish a support SLA.

The local release-record requirements preserve the existing section order and source-checkout
boundaries.  They complement the shared blank template; completed records stay in the
[release archive].  Do not rewrite historical outcomes when updating shared links.

## Updates and Recovery

Shared links follow a moving documentation branch.  Review changes against the owning project
contract before adopting them; an external guide cannot silently change application behavior or
integration authority.  Retain private operator evidence outside public documentation.

If a shared link is unavailable, report the missing source and retain the local contract.  Do not
invent upstream guidance or create competing copies merely to make a link check pass.

## Validation

Reference destinations follow the shared Engineering sources linked by the inspected local Popo
checkout.  They follow a moving branch.  This documentation pass checks local contracts and
reference conventions; it does not establish current external availability or repository visibility.

Run `make docs-check` for local destinations, anchors and heading conventions.  Separately review
external availability, reference labels and factual claims; local checks do not validate external
URLs or establish runtime, hosted CI or publication outcomes.

[agent instructions]: ../AGENTS.md
[contributing]: ../CONTRIBUTING.md
[release policy]: ../CONTRIBUTING.md#release-policy
[design guidance]: ../DESIGN.md
[test layout]: ../tests/README.md
[project testing guide]: TESTING.md
[license and notices]: https://github.com/Dagitali/engineering/blob/main/README.md#license
[references]: https://github.com/Dagitali/engineering/blob/main/REFERENCES.md
[development guidance]: https://github.com/Dagitali/engineering/blob/main/development/README.md
[agent workflow]: https://github.com/Dagitali/engineering/blob/main/development/agent-assisted-workflow.md
[onboarding procedure]: https://github.com/Dagitali/engineering/blob/main/development/onboarding.md
[shared branch protection]: https://github.com/Dagitali/engineering/blob/main/governance/branch-protection.md
[interface checklist]: https://github.com/Dagitali/engineering/blob/main/interfaces/evolution-checklist.md
[learnings]: https://github.com/Dagitali/engineering/blob/main/learnings/python-and-repository-tooling.md
[change management]: https://github.com/Dagitali/engineering/blob/main/playbooks/change-management.md
[release playbook]: https://github.com/Dagitali/engineering/blob/main/playbooks/release.md
[Python release guidance]: https://github.com/Dagitali/engineering/blob/main/releases/python-packages.md
[repository incident procedure]: https://github.com/Dagitali/engineering/blob/main/runbooks/repository-ci-incident.md
[required-check transitions]: https://github.com/Dagitali/engineering/blob/main/runbooks/update-required-checks.md
[task templates]: https://github.com/Dagitali/engineering/blob/main/templates/development-task.md
[evidence inventory template]: https://github.com/Dagitali/engineering/blob/main/templates/evidence-inventory.md
[release notes template]: https://github.com/Dagitali/engineering/blob/main/templates/releases/python-package.md
[Python testing]: https://github.com/Dagitali/engineering/blob/main/testing/python.md
[release archive]: releases/README.md
[release record requirements]: releases/TEMPLATE.md
