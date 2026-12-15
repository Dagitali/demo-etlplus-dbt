<!--
DESIGN.md
demo-etlplus-dbt

Copyright © 2026 Dagitali LLC. All rights reserved.

Design constraints, interface boundaries, and change safety.

Maintainer Notes
- Ground constraints in implementation and retained contributor policy.
- Link shared review procedures without inheriting unrelated package or platform promises.
-->

# Design

This guide records constraints evident in the current application and contributor policy.
[Architecture] describes component ownership and execution; this guide explains the boundaries to
preserve when changing or reusing those components.

- [Goals and Non-Goals](#goals-and-non-goals)
- [Public Interface](#public-interface)
- [Configuration Strategy](#configuration-strategy)
- [Testing and Change Safety](#testing-and-change-safety)
- [Decision Recording and Evolution](#decision-recording-and-evolution)

## Goals and Non-Goals

Keep acquisition, validation, local storage, shared transformations and orchestration separately
owned.  Provide deterministic fixture examples alongside explicit live acquisition, with incremental
partition replacement, append-only successful-load evidence and recoverable processing.  Shared SQL
has an immutable external owner; consumers retain ingestion and execution integration.

The application is a source-checkout reference implementation.  It does not establish a production
travel service, a flight-delay prediction, distributed storage or a configurable source-plugin
framework.  Source-specific units and risk interpretation remain in the operating guides.

## Public Interface

Review documented CLI commands, flags, defaults, errors, partition grain, archive manifests,
warehouse relations and configuration as compatibility surfaces.  Internal Python helpers and
generated dbt package files are implementation details rather than a promised extension API.  Use
the [interface checklist] to identify affected inputs, outputs and migration requirements.

Raw storage and dbt use separate transactions.  A successful raw commit followed by a failed build
requires recovery for the same partition; it is not atomic publication for readers.  Keep replay
provenance and cooperating-writer limits explicit when changing this boundary.

## Configuration Strategy

The [configuration reference] identifies existing CLI, environment, Make and adapter settings.
Runtime overrides select documented settings within the committed data and execution contracts.  Add
a new setting only with an implementation and compatibility review; do not imply a general
configuration mechanism or source adapter simply by documenting a variable.

Dependency installation and generated SQL acquisition are explicit setup operations.  Ordinary
validation uses the selected installed tools and verifies recorded hashes without synchronization.
Keep tool selection separate from application runtime configuration.

## Testing and Change Safety

Use temporary warehouses and synthetic fixtures for deterministic default tests.  Exercise the
observable boundary: invalid input, repeated loads, partition preservation, failures, replay and
writer coordination.  Keep live-source, advisory and installation network needs explicit.

Use the shared [testing guide] for general evidence selection and the [project testing guide] for
actual commands.  Source-checkout tests do not establish wheel/sdist support, live API availability,
all-platform compatibility or hosted repository enforcement.

## Decision Recording and Evolution

For a substantial change, record the requirement, affected owner, alternatives, compatibility
tradeoff, selected scope and evidence.  Keep current decisions distinct from superseded rationale
and version-specific history.  Reuse [learnings] for diagnosed patterns while retaining private
incident evidence in appropriate storage.

Preserve intentional differences between execution adapters.  A common contract does not require
identical framework wrappers or unsupported features.  Follow the [release policy] for candidate
classification and separately authorized integration, tagging and publication.

[Architecture]: ARCHITECTURE.md
[release policy]: CONTRIBUTING.md#release-policy
[configuration reference]: docs/CONFIGURATION.md
[project testing guide]: docs/TESTING.md
[interface checklist]: https://github.com/Dagitali/engineering/blob/main/interfaces/evolution-checklist.md
[learnings]: https://github.com/Dagitali/engineering/blob/main/learnings/python-and-repository-tooling.md
[testing guide]: https://github.com/Dagitali/engineering/blob/main/testing/python.md
