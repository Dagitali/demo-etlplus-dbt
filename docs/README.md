<!--
README.md
demo-etlplus-dbt/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Navigation for maintained user, contributor, and release documentation.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Documentation

Start with the [Project overview], then choose the guide for your task.  Current procedures describe
this checkout; [verification history] and [release archive] preserve evidence for specific
revisions.

- [Document Scope](#document-scope)
- [Start Here](#start-here)
- [Validate Documentation](#validate-documentation)
- [Guides](#guides)
- [Topic Indexes](#topic-indexes)
  - [Shared Procedures](#shared-procedures)
- [Related Repository Documents](#related-repository-documents)

## Document Scope

Reusable procedures and blank templates are linked through [engineering guidance].  This checkout
retains application-specific contracts, contributor commands and release evidence.

Root Markdown provides project-wide entry points; this directory contains operating guides and
versioned evidence.  Keep reusable procedures separate from scenario-specific units, fixtures and
metrics.  The [Agent instructions] and [Contributing] describe contributor obligations.

## Start Here

Use the [Project overview] for installation and execution, the [architecture] for component
ownership and the [release archive] with the [Changelog] for version-specific changes.  Choose the
guide for your task below.

## Validate Documentation

Run `make docs-check` after editing Markdown.  It checks local destinations, anchors and heading
capitalization; review prose accuracy, external references and confidential content separately.
Follow [Documentation synchronization] when commands or contracts change.

## Guides

| Task | Guide |
| --- | --- |
| Install and run a fixture | [Quick Start] |
| Select paths, environment settings and command flags | [Configuration reference] |
| Understand component ownership | [architecture] |
| Explain the airport-weather scenario | [scenario walkthrough] |
| Understand the published ETLPlus client, transforms and GeoJSON handling | [ETLPlus integration] |
| Interpret units and data limitations | [source evaluation] |
| Install or update shared SQL | [shared dbt setup] |
| Capture inputs, replay or recover | [archive replay] |

## Topic Indexes

| Task | Guide |
| --- | --- |
| Set up hooks, style and environment selection | [Development setup] and [Contributing] |
| Understand test discovery and fixtures | [Tests overview] |
| Review reusable test design | [Testing guide] |
| Coordinate release steps | [Release playbook] |
| Choose validation and record evidence | [project testing guide] |
| Review dependency origins and advisories | [dependency policy] |
| Review CI responsibilities | [workflow map] |
| Review integration routing and hosted rule boundaries | [Branch protection] |
| Prepare release and publication review | [release policy] |
| Check remaining public-readiness work | [readiness guide] |
| Find help or report an issue | [support guide] |
| Report a sensitive vulnerability | [security policy] |

### Shared Procedures

Use these shared sources with the local contributor requirements and commands:

| Task | Guide |
| --- | --- |
| Orient contributors | [Development documentation], [Developer onboarding] and [Contributing] |
| Scope work for a human or coding agent | [agent workflow] and [task templates] |
| Review an interface or compatibility change | [Interface evolution] and [Change management] |
| Diagnose a repository/CI failure | [Incident response] |
| Plan a required-check transition | [Update required checks] |
| Support a material technical claim | [Evidence inventory template] |
| Understand reusable design constraints | [Design guidance] |

## Related Repository Documents

Keep one maintained explanation for each procedure and link to it from entry points.  The
[Documentation synchronization] section identifies the executable sources to check when behavior
changes.  Historical records retain their original scope and evidence limits; they are not an
installation guide or a live hosted-settings audit.

[Agent instructions]: ../AGENTS.md
[architecture]: ../ARCHITECTURE.md
[Changelog]: ../CHANGELOG.md
[workflow map]: ../CI-CD-WORKFLOWS.md
[Contributing]: ../CONTRIBUTING.md
[Development setup]: ../CONTRIBUTING.md#development-setup
[Documentation synchronization]: ../CONTRIBUTING.md#documentation-synchronization
[Branch protection]: ../CONTRIBUTING.md#protected-branches-and-pr-routing
[release policy]: ../CONTRIBUTING.md#release-policy
[Design guidance]: ../DESIGN.md
[Project overview]: ../README.md
[Quick Start]: ../README.md#quick-start
[security policy]: ../SECURITY.md
[support guide]: ../SUPPORT.md
[Tests overview]: ../tests/README.md
[scenario walkthrough]: ARCHITECTURE.md
[Configuration reference]: CONFIGURATION.md
[dependency policy]: DEPENDENCIES.md
[ETLPlus integration]: INTEGRATION.md
[readiness guide]: READINESS.md
[archive replay]: REPLAY.md
[shared dbt setup]: SHARED_DBT.md
[source evaluation]: SOURCES.md
[project testing guide]: TESTING.md
[verification history]: VERIFICATION.md
[engineering guidance]: engineering.md
[Development documentation]: https://github.com/Dagitali/engineering/blob/main/development/README.md
[agent workflow]: https://github.com/Dagitali/engineering/blob/main/development/agent-assisted-workflow.md
[Developer onboarding]: https://github.com/Dagitali/engineering/blob/main/development/onboarding.md
[Interface evolution]: https://github.com/Dagitali/engineering/blob/main/interfaces/evolution-checklist.md
[Change management]: https://github.com/Dagitali/engineering/blob/main/playbooks/change-management.md
[Release playbook]: https://github.com/Dagitali/engineering/blob/main/playbooks/release.md
[Incident response]: https://github.com/Dagitali/engineering/blob/main/runbooks/repository-ci-incident.md
[Update required checks]: https://github.com/Dagitali/engineering/blob/main/runbooks/update-required-checks.md
[task templates]: https://github.com/Dagitali/engineering/blob/main/templates/development-task.md
[Evidence inventory template]: https://github.com/Dagitali/engineering/blob/main/templates/evidence-inventory.md
[Testing guide]: https://github.com/Dagitali/engineering/blob/main/testing/python.md
[release archive]: releases/README.md
