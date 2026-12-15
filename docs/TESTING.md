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
- [Guardrail Scope](#guardrail-scope)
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

## Guardrail Scope

`make guardrails` runs the eight-check Popo profile declared in `pyproject.toml`.  The same profile
is selected by `make self-check`; inspect the configuration rather than assuming that every
available Popo check runs.  The configured checks cover:

| Check | Configured Responsibility |
| --- | --- |
| `check-docs` | Local Markdown destinations and anchors |
| `check-required-files` | Required repository files |
| `check-python-source` | Annotations, file overviews and declaration/parameter/return/raises documentation in selected Python paths |
| `check-python-policy` | Python policy configuration |
| `check-github-actions-pins` | Immutable remote action references |
| `check-guardrail-parity` | Local/CI guardrail wiring |
| `check-repository-safety` | Configured repository and workflow safety rules |
| `check-upstream-manifests` | Pinned copied-file provenance and recorded bytes |

Python source inspection follows the configured include list; it does not establish coverage of all
Python files.  Ruff, core type checking, dependency verification and runtime tests are separate
checks.  `make parity` checks reviewed shared data/tooling contracts and recorded hashes; the
profile's guardrail-wiring check does not replace it.

`make docs-check` combines Popo link/anchor validation with the project's Title Case checker.
Reference-label reuse, bottom-of-file placement and destination/label ordering remain review
obligations; a passing check does not establish those conventions.  See the documentation style
rules in the [contributing guide] and the parser limits in the [documentation index].

The repository-policy hook always runs `make guardrails`.  The separate Python hook runs the lock,
supply-chain, shared-package, lint and documentation checks declared in `.pre-commit-config.yaml`;
its display name does not describe its complete scope.  The pre-push hook runs
`make check-pre-push`, including tests and fixture smoke.  Installed hooks capture the selected
Python and uv paths, but do not install missing dependencies.  Framework-specific exceptions from
another demo are not requirements for this consumer.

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
[documentation index]: README.md
[verification history]: VERIFICATION.md
[release notes template]: https://github.com/Dagitali/engineering/blob/main/templates/releases/python-package.md
