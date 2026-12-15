<!--
SUPPORT.md
demo-etlplus-dbt

Copyright © 2026 Dagitali LLC. All rights reserved.

Help channels, supported interfaces, and maintenance expectations.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Support

- [Support Boundary](#support-boundary)
  - [Supported Surface](#supported-surface)
  - [Supported Versions](#supported-versions)
- [Where to Get Help](#where-to-get-help)
- [What to Include](#what-to-include)
- [Maintenance Expectations](#maintenance-expectations)

## Support Boundary

### Supported Surface

The supported execution layout is a source checkout with the documented CLI, Make targets and
orchestrator entry points.  Internal Python modules and generated dependency files are not a stable
extension API.  See the [README], [configuration reference] and [documentation index] for usage,
settings and operating limits.

### Supported Versions

`pyproject.toml` declares Python and dependency requirements; `uv.lock` records the selected
versions.  The [release archive] preserves version-specific scope.  A passing local check does not
establish compatibility with every platform or promise maintenance of older releases.

## Where to Get Help

- Start with the [README], [documentation index] and shared [learnings].
- Review the [release archive] for version-specific changes and compatibility notes.
- Use the [issue forms] for reproducible bugs, concrete feature requests or documentation
  corrections.
- Follow the [security policy] for sensitive vulnerabilities; request a private channel before
  sharing confidential evidence.

After pulling dependency changes, run `make install` before validation: Git does not install
generated dependencies.  The [testing guide] explains gate selection.  Shared troubleshooting
patterns supplement this project's commands and contracts; they do not replace them.

## What to Include

Provide the version or revision, operating system, Python version, selected environment, exact
command, expected behavior and redacted error.  Prefer committed synthetic fixtures and a temporary
warehouse.  Distinguish local results from hosted CI and live-source availability.  Attach no
warehouse files, raw live responses, credentials, personal information or confidential records.

## Maintenance Expectations

This educational project has no production support SLA.  Documentation does not promise a response
deadline, backport window or stable-release support period.  Review compatibility changes before
updating a pinned revision.  The [release policy] distinguishes validation, integration, tagging and
optional publication; each remains a separately authorized operation.

[release policy]: CONTRIBUTING.md#release-policy
[README]: README.md
[security policy]: SECURITY.md
[configuration reference]: docs/CONFIGURATION.md
[documentation index]: docs/README.md
[testing guide]: docs/TESTING.md
[release archive]: docs/releases/README.md
[issue forms]: https://github.com/Dagitali/demo-etlplus-dbt/issues/new/choose
[learnings]: https://github.com/Dagitali/engineering/blob/main/learnings/python-and-repository-tooling.md
