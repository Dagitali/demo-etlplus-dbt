<!--
PUBLICATION.md
demo-etlplus-dbt/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Quality gates, GitFlow authorization, and publication safeguards.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Publication and CI Policy

This navigation page preserves the publication guide's existing entry points.  The maintained
[release policy] and [release preparation] now live in the contributing guide, following Popo's
organization.  Current workflow files and Make recipes remain authoritative for automation.

- [Quality Gates](#quality-gates)
- [Shared Contracts](#shared-contracts)
- [Environments and Hooks](#environments-and-hooks)
- [Maintainer Checklist](#maintainer-checklist)
- [GitFlow Release Preparation](#gitflow-release-preparation)

## Quality Gates

Use the [local quality gates] for command contracts, the [workflow map] for hosted automation and
the [testing guide] for selecting checks and recording evidence.

## Shared Contracts

Use the [shared contracts] procedure to compare reviewed checkouts and maintain intentional shared
changes.  Independent manifests do not establish cross-repository synchronization; do not regenerate
hashes to conceal unexplained drift.

## Environments and Hooks

Follow the [development setup] and [environment and hook instructions].  Setup and hook installation
are explicit; validation uses the selected installed tools without implicit synchronization.

## Maintainer Checklist

Follow the [release policy] for integration, hosted-setting verification, disclosure and publication
boundaries.  Documentation and checked-in configuration do not establish live enforcement.

## GitFlow Release Preparation

Follow the [release preparation] procedure only after the maintainer authorizes a candidate.  The
[release policy] keeps integration, finishing, tagging and publication separately authorized.
Preparing documentation does not authorize a release branch or PR.

[workflow map]: ../CI-CD-WORKFLOWS.md
[development setup]: ../CONTRIBUTING.md#development-setup
[local quality gates]: ../CONTRIBUTING.md#local-quality-gates
[environment and hook instructions]: ../CONTRIBUTING.md#locked-validation-and-alternate-environments
[release policy]: ../CONTRIBUTING.md#release-policy
[release preparation]: ../CONTRIBUTING.md#release-preparation
[shared contracts]: ../CONTRIBUTING.md#shared-contracts
[testing guide]: TESTING.md
