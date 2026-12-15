<!--
README.md
demo-etlplus-dbt/docs/releases

Copyright © 2026 Dagitali LLC. All rights reserved.

Maintained project guidance and reference navigation.

Maintainer Notes
- Verify claims against executable sources and preserve historical evidence.
- Keep reference definitions at the bottom, sorted by destination and label.
-->

# Release Notes Archive

Use the [changelog] for concise history, the [release policy] for routing and the shared
[release notes template] with local [release record requirements] for new records.

- [0.2 Series](#02-series)
- [0.1 Series](#01-series)
- [Reading the Records](#reading-the-records)
  - [Evidence Boundaries](#evidence-boundaries)
  - [Release Operations](#release-operations)
- [Maintaining the Archive](#maintaining-the-archive)

## 0.2 Series

- [v0.2.0] — prepared candidate: shared dbt ownership, writer locking and archive replay.

## 0.1 Series

- [v0.1.6] — documentation/tooling preparation record.
- [v0.1.5] — prepared 2026-12-09: compatibility and dependency hardening.

## Reading the Records

### Evidence Boundaries

These documents retain their original preparation narratives, review instructions and evidence
limits.  A document or dated changelog entry does not establish an existing tag, successful hosted
check or publication.  Current validation must not be assigned to an older record.

### Release Operations

Use the [release policy] for this project's commands, routing and authorization.  The shared
[release playbook] provides reusable preparation and closeout guidance.  Preserve historical tags;
record integration, tagging and publication as separate operations with their actual evidence.

## Maintaining the Archive

1. Draft an agreed candidate using the shared [release notes template] and local
   [release record requirements].  Reconcile metadata, scope, compatibility and upgrade/recovery
   steps.
2. Use the template's section order for new records.  Preserve useful original sections and outcomes
   when maintaining historical preparation records.
3. Index records newest first with explicit dates/status where verified; do not infer publication.
4. Run `make docs-check parity` and the separately required release gates.

[changelog]: ../../CHANGELOG.md
[release policy]: ../../CONTRIBUTING.md#release-policy
[release record requirements]: TEMPLATE.md
[release playbook]: https://github.com/Dagitali/engineering/blob/main/playbooks/release.md
[release notes template]: https://github.com/Dagitali/engineering/blob/main/templates/releases/python-package.md
[v0.1.5]: v0.1.5.md
[v0.1.6]: v0.1.6.md
[v0.2.0]: v0.2.0.md
