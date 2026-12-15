<!--
SECURITY.md
demo-etlplus-dbt

Copyright © 2026 Dagitali LLC. All rights reserved.

Private reporting guidance and application execution responsibilities.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Security Policy

- [Reporting a Vulnerability](#reporting-a-vulnerability)
- [What to Include](#what-to-include)
- [Security Model](#security-model)
- [Consumer Responsibilities](#consumer-responsibilities)
- [Maintenance and Disclosure](#maintenance-and-disclosure)

## Reporting a Vulnerability

Do not publish exploit details, credentials, personal data or confidential incident evidence in an
issue or pull request.  Use [Report a vulnerability] when private reporting is enabled for this
repository.  If the form is unavailable, request a private channel from a maintainer before sharing
sensitive details.  A public profile is not a private inbox; no reporting email is implied.

This document does not establish that hosted reporting is enabled or that notifications reach a
maintainer.  Repository administrators must verify the [reporting configuration] and their account
notification preferences.

## What to Include

Provide the affected version or revision, impact, minimal sanitized reproduction, relevant
configuration and any known mitigation.  Describe the execution environment and whether inputs were
synthetic or acquired from a live source.  Inspect logs and attachments before sharing them through
the agreed private channel.

## Security Model

This source-checkout application executes Python, ETLPlus client/transform code and an external dbt
package, and writes local warehouse and archive files.  The [architecture] explains component
ownership and recovery boundaries.  Only explicit live-source operations require travel/weather API
access; dependency setup and advisory checks have separate network requirements.

Pinned dependency origins, artifact hashes, immutable dbt source selection and advisory checks
provide evidence rather than a security certification.  Read-only quality checks do not provide an
execution sandbox.  See the [workflow map] for automation responsibilities.

## Consumer Responsibilities

Users own execution isolation, dependency installation, warehouse permissions, input trust and
redaction of diagnostics.  Use separate paths for synthetic and live data and avoid credentials or
personal records in fixtures and archives.  Static checks and fixture success do not replace an
application security review or verify hosted repository settings.

## Maintenance and Disclosure

Coordinate publication of sensitive findings with maintainers.  This educational project has no
production security SLA, response deadline, backport window or supported-security-release matrix.
See the [support guide] for the support boundary and the [release policy] for delivery safeguards.

[architecture]: ARCHITECTURE.md
[workflow map]: CI-CD-WORKFLOWS.md
[release policy]: CONTRIBUTING.md#release-policy
[support guide]: SUPPORT.md
[reporting configuration]: https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository
[Report a vulnerability]: https://github.com/Dagitali/demo-etlplus-dbt/security/advisories/new
