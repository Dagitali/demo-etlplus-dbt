<!--
README.md
demo-etlplus-dbt/.make

Copyright © 2026 Dagitali LLC. All rights reserved.

Make Include Architecture.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Make Include Architecture

The root Makefile declares project variables and demo-specific targets, then includes `common.mk`,
`python.mk` and `policy.mk`, following Popo.

- `common.mk`: discovery/help and configured check, lint and format aggregation.
- `python.mk`: interpreter selection, explicit environment setup and Python tools.
- `policy.mk`: repository policy and Markdown link targets.

Every phony target has its own adjacent `.PHONY` declaration.  `make` defaults to `check`;
`make help` lists targets and their descriptions.  Ordinary checks use an active environment or the
existing managed `.venv`, without uv sync.  The selected environment is also placed first on
subprocess PATH, so native dbt execution cannot accidentally select a global adapter installation.
Only explicit setup (`make install`, `make dev`, `make setup`) installs locked packages.  The copied
environment guard refuses to replace incompatible paths.  `make venv` creates/reuses the environment
without installing project packages.  Use `make show-venv` to inspect interpreter selection and
overridable settings.

- [Source and Adaptations](#source-and-adaptations)

## Source and Adaptations

Source: [Popo Makefile] and its `.make` modules at revision
`8723b2a1d32aee380e1f378ce2629e0c2a3f0c1e`.  `common.mk` and `policy.mk` are byte-identical copies.
`python.mk` exposes three command overrides for setup, dependency checking and hook installation;
default commands retain Popo's behavior.  Root overrides select uv.lock installation and the demo's
PATH-safe hook installer.  All three demos use identical include files and provenance.

`upstream.json` records source/adopted hashes and the implementation review of the adaptation.  It
does not substitute for human PR approval.  Popo validates these bytes offline; no check downloads
or silently synchronizes Make fragments.  For an intentional update, review the upstream diff and
update the manifest, customization review and tests together.  No packaging/publishing targets are
selected because these demos support source-checkout execution.

[Popo Makefile]: https://github.com/Dagitali/popo/blob/8723b2a1d32aee380e1f378ce2629e0c2a3f0c1e/Makefile
