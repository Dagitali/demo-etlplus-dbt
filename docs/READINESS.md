<!--
READINESS.md
demo-etlplus-dbt/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Release readiness and current-verification boundaries.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Release Readiness

Use this checklist with the candidate's current revision and maintainer instructions.  Detailed
procedures belong in the [contributing guide], [workflow map] and [testing guide]; dated results
belong in [verification history] or the candidate record.

- [Current Validation Contract](#current-validation-contract)
- [Review and Publication](#review-and-publication)
- [Hosted Settings to Confirm](#hosted-settings-to-confirm)
- [Reviewed Tooling Baseline](#reviewed-tooling-baseline)

## Current Validation Contract

Select explicit setup and read-only checks through the [local quality gates].  Validate the
candidate's lock, source/package hashes, style, typing, documentation, shared contracts and default
tests.  Run the real fixture pipeline and bootstrap checks when required by the [release policy].
Review current advisory results separately from deterministic offline checks.

Local success identifies a tested checkout and environment.  It does not establish live API
availability, hosted CI success, complete platform support or publication.

## Review and Publication

Follow the maintainer-designated branch and the [branch-protection guide].  When a PR is requested,
use its authorized target; do not create a PR or release branch merely because documentation is
being prepared.  Apply the [release policy] for separately authorized integration, finishing,
tagging and publication.  Shared procedures in [engineering guidance] do not grant that authority.

## Hosted Settings to Confirm

Inspect actual branch rules, required checks, review requirements and administrator behavior before
integration.  Confirm private reporting availability and maintainer notification responsibilities
through the [security policy].  A committed proposal or historical settings snapshot does not prove
current enforcement.

Use [verification history] for dated observations, preserving their revision and time.  Report
conflicts with the authorized workflow; do not change hosted settings as part of documentation work.

## Reviewed Tooling Baseline

Use committed metadata and the [dependency policy] for immutable tool selection, source/hash checks,
advisory exclusions and compatibility requirements.  Inspect `.make/upstream.json` for copied-rule
provenance.  Version labels, shared examples and standalone checks do not replace the candidate's
own integration evidence.

[workflow map]: ../CI-CD-WORKFLOWS.md
[contributing guide]: ../CONTRIBUTING.md
[local quality gates]: ../CONTRIBUTING.md#local-quality-gates
[branch-protection guide]: ../CONTRIBUTING.md#protected-branches-and-pr-routing
[release policy]: ../CONTRIBUTING.md#release-policy
[security policy]: ../SECURITY.md
[dependency policy]: DEPENDENCIES.md
[testing guide]: TESTING.md
[verification history]: VERIFICATION.md
[engineering guidance]: engineering.md
