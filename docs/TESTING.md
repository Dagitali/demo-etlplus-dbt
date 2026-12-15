<!--
TESTING.md
demo-etlplus-dbt/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Testing and Verification.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Testing and Verification

Use explicit setup before validation.  Commands run from the repository root with the selected
locked environment.  See [contributing guide] for hook installation and alternate environments;
ordinary checks do not synchronize dependencies or install the shared dbt package.

- [Validation Layers](#validation-layers)
- [Recording Evidence](#recording-evidence)
- [Verification Boundaries](#verification-boundaries)

## Validation Layers

| Command | Purpose |
| --- | --- |
| `make install` | Install locked Python dependencies and verified shared SQL; requires network access |
| `make docs-check` | Check local Markdown links, anchors and Title Case headings |
| `make test-unit` | Exercise isolated contracts, CLI and guardrail behavior |
| `make test-integration` | Exercise actual local database/dbt ingestion and recovery |
| `make check` | Run the offline lock, source, package, style, type, policy, docs, parity and test gates |
| `make check-pre-push` | Complete the quality gate before executing the actual fixture pipeline |

Fixture validation requires no live travel/weather API.  The [workflow map] explains
fresh-clone/bootstrap and network-dependent advisory checks.  Read `make help` and the Make recipes
for current target composition.  Use `make docs-check` for focused documentation feedback; complete
the normal commit and pre-push hooks before requesting integration review.

## Recording Evidence

Record the date, exact revision, environment, commands, outcomes and material limitations.
Distinguish local execution from hosted runs and link to the relevant PR or workflow evidence.  Use
the [release notes template] for a release-specific record and preserve [verification history].
Avoid putting mutable current status into generic procedures.  Test counts, advisory results and
hosted settings are observations of a revision and time, not permanent guarantees.  Never transfer
current test results to historical tags.

## Verification Boundaries

Markdown checks validate local links and heading conventions, not prose accuracy or external URL
availability.  Hashes detect recorded-byte drift, not publisher identity.  Independent consumer
manifests do not prove cross-repository parity; compare reviewed reference checkouts as described in
[shared contracts].  Fixture success does not verify live API availability, production readiness or
hosted branch protections.

[workflow map]: ../CI-CD-WORKFLOWS.md
[contributing guide]: ../CONTRIBUTING.md
[shared contracts]: ../CONTRIBUTING.md#shared-contracts
[verification history]: VERIFICATION.md
[release notes template]: https://github.com/Dagitali/engineering/blob/main/templates/releases/python-package.md
