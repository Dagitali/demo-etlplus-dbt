<!--
TEMPLATE.md
demo-etlplus-dbt/docs/releases

Copyright © 2026 Dagitali LLC. All rights reserved.

Release Record Template.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Release Record Template

Use the shared [release notes template] to draft a record.  This page retains the project's release
section requirements and source-checkout boundaries.  Adapt the shared template's artifact fields to
the actual supported contract; do not imply that wheel or source distributions were built.

Create `vMAJOR.MINOR.PATCH.md` only for an agreed candidate.  Follow the [release policy] and
[evidence boundaries]; prepared prose does not create a tag or publication.

- [Highlights](#highlights)
- [Change Scope](#change-scope)
- [Compatibility and Configuration](#compatibility-and-configuration)
  - [Breaking Changes](#breaking-changes)
  - [Deprecations](#deprecations)
- [Support Boundary](#support-boundary)
- [Validation](#validation)
- [Deployment and Rollback](#deployment-and-rollback)
- [Known Limitations and Follow-Up](#known-limitations-and-follow-up)

## Highlights

Identify this project's candidate version, status and verified event date/timezone.  State the
user-visible result without inferring tagging or publication from metadata or successful checks.

## Change Scope

Tie scope to the reviewed diff and changelog.  Distinguish consumer code, shared SQL, dependency,
configuration and documentation effects.

## Compatibility and Configuration

Describe CLI behavior, partition/schema contracts, shared package selection and environment effects.
Keep distribution metadata separate from file-format and independently versioned SQL identifiers.

### Breaking Changes

Record confirmed interface or data migration requirements and supporting evidence.

### Deprecations

Identify affected commands or settings and their replacements, or state the limits of the record.

## Support Boundary

Preserve source-checkout and local writer/filesystem boundaries unless a separately reviewed change
expands them.  Shared package or tool support promises do not automatically apply to this consumer.

## Validation

Use the [testing guide] for this project's gates.  Record exact local/hosted outcomes and pending
work; generic package-artifact fields may be inapplicable to the source-checkout contract.

## Deployment and Rollback

Follow [release operations] and the current [release policy], keeping historical outcomes separate
from present routing and authorization.

Describe explicit setup, generated SQL, warehouses, raw archives and schema compatibility.  Raw and
dbt transactions have separate recovery boundaries.  Integration, GitFlow finishing, tagging and
publication remain separately authorized.

## Known Limitations and Follow-Up

Retain release-specific evidence gaps and next verification steps.  Do not transfer an earlier
candidate's test or advisory results to a new revision.

[release policy]: ../../CONTRIBUTING.md#release-policy
[testing guide]: ../TESTING.md
[evidence boundaries]: README.md#evidence-boundaries
[release operations]: README.md#release-operations
[release notes template]: https://github.com/Dagitali/engineering/blob/main/templates/releases/python-package.md
