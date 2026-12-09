# Publication and CI Policy

## Quality Gates

`make check` runs lint/format validation, strict core typing, repository policy,
Markdown heading/link checks, shared-contract parity and unit/integration tests.
`make check-pre-push` then runs the actual fixture pipeline. Its recipe serializes
smoke after successful checks under both ordinary and parallel Make.

CI validates the lockfile with `uv sync --locked` during explicit setup. Later
quality commands use installed tools directly. Its dedicated Popo step is followed
by the remaining quality components; it does not repeat the full policy profile.
Bootstrap CI installs fresh default and alternate environments, verifies all-file
hooks and ordinary Git commits, and asserts metadata/lock bytes stay unchanged.
Dependency downloads and public Git access belong to setup/bootstrap; application
tests and fixture smoke require no live travel/weather API.

## Shared Contracts

Each clone verifies SQL, fixtures, shared validation tooling and Make includes against its committed manifest.
Independent manifests alone cannot prove synchronization across repositories.
Compare actual sibling clones before integrating shared changes:

```sh
.venv/bin/python -m travel_demo.parity --reference ../demo-airflow-dbt --reference ../demo-dagster-dbt --reference ../demo-etlplus-dbt
```

Intentional shared changes must update all implementations and manifests through
reviewed PRs. Do not regenerate hashes to suppress unexplained drift.

## Environments and Hooks

Default setup uses .venv. `make install VENV_DIR=/absolute/path/to/env` selects an
alternate managed environment; `make hooks` must use that same VENV_DIR. Hooks
record the installing interpreter's environment, export its VIRTUAL_ENV and put
its bin directory first on PATH. Moving the environment requires reinstallation.
Checks honor an active VIRTUAL_ENV. If overriding PYTHON with another command,
also set PYTHON_TOOL_BIN for native subprocesses such as dbt. This is explicit
because PYTHON can be a command prefix, not merely an executable pathname.

## Maintainer Checklist

- Review feature PRs into develop, then review release integration into main.
- Confirm license, current default-branch docs and relevant hosted CI results.
- Verify supported branch protections, required checks and review rules.
- Verify private vulnerability reporting and a monitored reporting contact.
- Review tracked content and history for unintended private material.
- Change visibility only after explicit approval; no Make target publishes.

The 2026-12-02 hosted audit recorded private-plan protection/reporting restrictions.
Recheck those settings at publication. Proposed settings remain reviewable in
`config/branch-protection.json`; the file does not establish hosted enforcement.
See SECURITY.md for the reporting boundary and VERIFICATION.md for dated evidence.

This is a source-checkout demo. Distribution publishing and automated deployment
are intentionally outside its quality/release contract.

## GitFlow Release Preparation

Start `release/0.1.5` from the reviewed develop baseline and open a release PR
into main. Keep release work limited to approved patch fixes, version metadata,
changelog entries and release evidence. The version-specific record is
[release 0.1.5](releases/v0.1.5.md).

Review and successful CI do not authorize merging, tagging, publication or a
visibility change. Each action requires explicit maintainer authorization.
After an authorized main integration, synchronize the approved release changes
back into develop through a reviewed PR. Do not finish the GitFlow release or
create a tag while the candidate is awaiting review.
