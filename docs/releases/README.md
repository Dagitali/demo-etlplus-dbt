<!--
README.md
demo-etlplus-dbt/docs/releases

Copyright © 2026 Dagitali LLC. All rights reserved.

Release-aligned scope, provenance and review guidance.

Maintainer Notes
- Preserve tag provenance and revision-specific evidence limits.
- Keep references at the bottom, sorted by destination and then label.
-->

# Release Notes Archive

Use the [changelog] for concise history, the [release policy] for review/delivery routing, and the
[release notes template] and local [release record requirements] for new version records.  A
versioned document alone does not establish publication or deployment.

- [0.2 Series](#02-series)
- [0.1 Series](#01-series)
- [Reading the Records](#reading-the-records)
  - [Evidence Boundaries](#evidence-boundaries)
  - [Release Operations](#release-operations)
- [Maintaining the Archive](#maintaining-the-archive)

## 0.2 Series

- [v0.2.2] — 2026-12-16: Pinned setup-uv action maintenance, dependency-workflow integrity and
  aligned patch metadata with upgrade and validation guidance.

- [v0.2.1] — 2026-12-15: Release-index checksum correction and aligned patch metadata, with upgrade,
  recovery and validation guidance.

- [v0.2.0] — 2026-12-15: Shared dbt ownership, serialized writers, verified archive replay, GUI-safe
  hooks and reusable documentation/guardrails.

## 0.1 Series

- [v0.1.6] — documentation/tooling preparation record.
- [v0.1.5] — prepared 2026-12-09: compatibility and dependency hardening.

## Reading the Records

### Evidence Boundaries

Older documents retain their original preparation narratives, review instructions and evidence
limits.  A document or dated changelog entry does not establish an existing tag, successful hosted
check or publication.  Current validation must not be assigned to an older record.

### Release Operations

Use the [release policy] for this project's authorization and routing, and the shared
[release playbook] for general preparation and closeout.  A record does not authorize a release
branch, PR, merge, tag or publication.  Preserve historical tags and record outcomes separately.

## Maintaining the Archive

1. Draft an agreed candidate using the shared [release notes template] and local
   [release record requirements]; reconcile scope with metadata and the changelog.
2. Use the project's main sections in order: Highlights, Change Scope, Compatibility and
   Configuration, Support Boundary, Validation, Deployment and Rollback, and Known Limitations and
   Follow-Up.  Include Breaking Changes and Deprecations under Compatibility and Configuration;
   retain useful version-specific subsections and keep the contents list aligned.  Record actual
   upgrade/recovery boundaries, completed checks and pending work.
3. Add the record here newest first with a verified date and explicit status; do not invent
   evidence.
4. Preserve historical facts.  Correct factual errors with provenance rather than silently importing
   current behavior into old records.  Retain useful original sections and preparation outcomes when
   maintaining historical records.
5. Run `make docs-check parity` and complete the separate gates in the [release policy].

No workflow automatically publishes these records.  Keep any separately authorized published notes
consistent with the reviewed record.  Changes after a prepared candidate belong in `Unreleased`
until the next candidate scope is agreed.

[changelog]: ../../CHANGELOG.md
[release policy]: ../../CONTRIBUTING.md#release-policy
[release record requirements]: TEMPLATE.md
[release playbook]: https://github.com/Dagitali/engineering/blob/main/playbooks/release.md
[release notes template]: https://github.com/Dagitali/engineering/blob/main/templates/releases/python-package.md
[v0.1.5]: v0.1.5.md
[v0.1.6]: v0.1.6.md
[v0.2.0]: v0.2.0.md
[v0.2.1]: v0.2.1.md
[v0.2.2]: v0.2.2.md
