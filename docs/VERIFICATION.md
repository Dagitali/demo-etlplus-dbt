<!--
VERIFICATION.md
demo-etlplus-dbt/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Maintained project guidance and reference navigation.

Maintainer Notes
- Verify claims against executable sources and preserve historical evidence.
- Keep reference definitions at the bottom, sorted by destination and label.
-->

# Verification History

These dated execution snapshots retain their original evidence and limits.  Use the [testing guide]
for current commands; historical test counts and hosted observations do not establish current state.

- [Release 0.2.2 Validation — 2026-12-16](#release-022-validation--2026-12-16)
- [Release 0.2.1 Validation — 2026-12-15](#release-021-validation--2026-12-15)
- [Release 0.2.0 Validation — 2026-12-15](#release-020-validation--2026-12-15)
- [Tooling Policy Snapshot](#tooling-policy-snapshot)
- [Shared dbt Git Package Verification](#shared-dbt-git-package-verification)
- [Historical Execution Snapshots](#historical-execution-snapshots)
- [Tests](#tests)
- [Comparison with Existing Demos](#comparison-with-existing-demos)
- [Current API Access](#current-api-access)
- [Resolved Versions](#resolved-versions)
- [Artifacts and Limitations](#artifacts-and-limitations)
- [Subsequent Hosted Verification](#subsequent-hosted-verification)
- [Public-Readiness PR Validation — 2026-12-02](#public-readiness-pr-validation--2026-12-02)
- [Popo Make Architecture Validation — 2026-12-02](#popo-make-architecture-validation--2026-12-02)
- [Validation Consistency Pass — 2026-12-03](#validation-consistency-pass--2026-12-03)
- [CI and Dependency Repair — 2026-12-09](#ci-and-dependency-repair--2026-12-09)
- [Shared dbt, Locking and Replay — 2026-12-09](#shared-dbt-locking-and-replay--2026-12-09)

## Release 0.2.2 Validation — 2026-12-16

Preparation starts from `develop` baseline `51f6b62` on `release/0.2.2`.  Scope is the merged PR #19
setup-uv action update, its reviewed dependency-workflow checksum and matching 0.2.2 consumer
metadata.  Shared SQL remains independently pinned to demo-dbt-travel 0.1.5.

Validation used macOS, Python 3.13, ETLPlus 1.28.31, dbt-core 1.12.8, dbt-duckdb 1.11.1, DuckDB
2.0.1 and Popo 0.24.8.  Inspection confirmed that the third-party lock graph is unchanged; only the
editable consumer version moved from 0.2.1 to 0.2.2.

- `make check-pre-push`: passed the offline quality gate and all 115 Python tests.
- Fixture smoke: passed three actual ETLPlus/dbt builds across two UTC dates and a repeat load; each
  build passed three models and 13 SQL tests, leaving 24 facts and six airport-day rows.
- All-file pre-commit: passed.  Additional inspection verified all three consumer version fields,
  Title Case and sorted references in tracked/new Markdown, and every reviewed file checksum.
- Dependency audit: all 127 locked registry pins passed source validation and the current advisory
  query using isolated, locked pip-audit 2.10.1 with `--no-deps --disable-pip --strict`.  No known
  vulnerabilities were found.  Git dependencies use separate immutable-pin/source checks; this
  time-bound registry audit does not establish an absence of all security risks.
- Fresh-clone bootstrap: passed anonymous access to the exact Popo pin, locked installation, all 115
  tests, all-file hooks and ordinary hook-protected commits in default and alternate environments.
  Commit subprocesses used the OS-default PATH; metadata, locks and shared SQL pins remained
  unchanged.  The snapshot included the new patch release document.

Bootstrap used disposable snapshot commits; nothing was staged or committed in the source
repository.  Subsequent evidence-only edits received focused documentation, parity and hook
validation.  Earlier records remain historical.  Local checks do not establish live API
availability, hosted CI results, repository protections, tagging or publication.

## Release 0.2.1 Validation — 2026-12-15

Preparation starts from `develop` baseline `78e362e` on `release/0.2.1`.  The patch incorporates the
reviewed release-index checksum fix and aligns the consumer version at 0.2.1.  Shared SQL remains
independently pinned to demo-dbt-travel 0.1.5; runtime code and dependency selections are unchanged.

Validation used macOS, Python 3.13, ETLPlus 1.28.31, dbt-core 1.12.8, dbt-duckdb 1.11.1, DuckDB
2.0.1 and Popo 0.24.8.  The third-party lock graph is byte-equivalent after excluding the editable
consumer entry; only its version changed from 0.2.0 to 0.2.1.

- `make check-pre-push`: passed the offline quality gate and all 115 Python tests.
- Fixture smoke: passed three actual ETLPlus/dbt builds over two UTC dates and a repeat load; each
  build passed three models and 13 SQL tests, leaving 24 facts and six airport-day rows.
- `make docs-check guardrails parity`: passed.  Additional inspection covered Title Case and sorted
  reference definitions in both tracked documents and the new patch release record, all reviewed
  file hashes, and agreement between Python/lock/dbt consumer versions.
- Dependency audit: all 127 locked registry pins passed source validation and the current advisory
  query with isolated, locked pip-audit 2.10.1 using `--no-deps --disable-pip --strict`.  No known
  vulnerabilities were found.  Immutable Git dependency checks are separate from registry auditing;
  this result is time-bound and does not establish an absence of all security risks.
- Fresh-clone bootstrap: passed anonymous access to the exact Popo pin, locked installation, all 115
  tests, all-file hooks and ordinary hook-protected Git commits in default and alternate
  environments.  Commit subprocesses used the OS-default PATH; metadata, locks and shared SQL pins
  remained unchanged.  The disposable snapshot included the new patch release record.
- All-file pre-commit: passed.  Subsequent evidence-only edits received focused documentation and
  hook validation; application source and dependency selections were unchanged.

Bootstrap used temporary snapshot commits; the source repository was not staged or committed.  No
live API, hosted CI, tag, publication or repository setting was verified or changed by these local
checks.  Older release evidence remains historical.

## Release 0.2.0 Validation — 2026-12-15

Release preparation uses the reviewed `develop` baseline `1798cce` on `release/0.2.0`.  Python
distribution metadata, the local `uv.lock` project entry and `dbt/dbt_project.yml` agree on 0.2.0;
the shared SQL package remains independently pinned to demo-dbt-travel 0.1.5.

Validation ran on macOS with Python 3.13, ETLPlus 1.28.31, dbt-core 1.12.8, dbt-duckdb 1.11.1,
DuckDB 2.0.1 and Popo 0.24.8.  Runtime code, dependencies and immutable shared SQL selection were
unchanged during release-document preparation.

- `make check-pre-push`: passed the offline lock/source/package, Ruff, strict core typing,
  repository-policy, Markdown, shared-contract and test gates; all 115 Python tests passed.
- Fixture smoke: three actual ETLPlus/dbt builds across two UTC dates and a repeat load; each build
  passed three models and 13 SQL tests, with 24 final fact rows and six airport-day rows.
- All-file pre-commit: passed.  Release version consistency, sorted reference definitions and all
  reviewed file hashes were checked separately.
- Dependency audit: exported all 127 locked registry pins after source validation, installed
  pip-audit 2.10.1 in an isolated locked audit environment and queried current advisories with
  `--no-deps --disable-pip --strict`.  No known vulnerabilities were found.  Git dependencies use
  separate immutable-pin/source checks; this registry audit does not cover every possible risk.
- Fresh-clone bootstrap: passed anonymous access to the exact Popo pin, locked installation, the
  115-test quality gate, all-file hooks and ordinary hook-protected Git commits in both the default
  and alternate environments.  Commit subprocesses used the OS-default PATH, and metadata, Python
  lock and shared-package pin files remained unchanged.

Bootstrap used a disposable release-preparation snapshot without staging or committing in the source
repository.  Subsequent prose/evidence edits received focused documentation and hook validation;
runtime code and dependency selections were unchanged.  No live weather API, hosted CI, GitHub
protection setting, tag or publication was verified or changed by these local checks.  Earlier
evidence remains historical and is not assigned to this release.

## Tooling Policy Snapshot

The following policy text was preserved from the pre-alignment guide on December 15, 2026.  It is a
documentation snapshot, not a new dependency audit or upstream-status check.

Popo uses the verified v0.24.6 commit `969c013ec74effc3313a8e5bb08cb29e24bfc653`, rather than an
unreleased review revision. markdown-it-py requires >=4.3.0,<5.  Runtime and development packages,
including the isolated pip-audit 2.10.1 tool group, resolve through uv.lock.  Registry artifacts
carry SHA-256 hashes.  The pre-commit-hooks v6.0.0 revision is pinned to its full commit; CI pins
remote actions and uv 0.13.13 explicitly.

## Shared dbt Git Package Verification

On 2026-12-11, all three consumers passed their offline quality gates and actual fixture smoke
pipelines against public demo-dbt-travel v0.1.5 at commit
`e8aaaa1b13e1b6f54c65e890a96c2577401cd3a2`.

| Feature Stage | Airflow Tests | Dagster Tests | ETLPlus Tests |
| --- | --- | --- | --- |
| Shared Package Integration | 84 | 84 | 90 |
| Writer Locking | 88 | 88 | 94 |
| Archive Replay | 106 | 106 | 112 |

Anonymous Git installation succeeded with credentials disabled.  The extraction stage also passed
default and alternate clean-clone environments, full gates, all-file hooks, ordinary commits and
metadata/lock immutability checks.  All consumers use identical package declarations, locks and
reviewed source hashes.  Regressions cover pin/lock drift, altered source, symlinks, unexpected
macros, ignore files, incremental corrections/deletions, writer locking and replay.

These are local execution results.  Hosted CI and dependency audit results belong to each feature PR
and must be reviewed separately before integration or release.  Earlier snapshots below describe
their execution date, including the old bundle transport; current setup and ownership are in
[shared dbt setup].


## Historical Execution Snapshots

This file contains dated execution snapshots.  Earlier test counts and branch references are
historical; use [publication policy] for current commands and review routing.


Executed on macOS Apple Silicon with Python 3.13.15.  Runtime uses the published ETLPlus
distribution from PyPI, not the local source checkout.  `uv sync --frozen` passed against the
committed-to-disk `uv.lock`.

## Tests

- pytest: **11 passed**, including actual dbt builds and incremental SQL correction/ deletion
  reconciliation, raw partition preservation, nulls/units/deduplication, real installed ETLPlus
  retry transport, pagination host restrictions and GeoJSON media.
- Ruff: all checks passed.
- Popo Python policy: PASS through the sibling Popo package using Python 3.13.
- `make smoke`: two dates plus replay, 24 facts and six airport-day rows; three dbt builds each
  passed three models plus 13 data tests (16 nodes per build).
- `make backfill`: both documented fixture dates completed with 16 passing nodes each.
- Live ETLPlus ingestion and dbt build: **244 observations for 2026-12-01** across
  KBOS, KJFK and KEWR; all three dbt models and 13 data tests passed.

## Comparison with Existing Demos

The dbt SQL, source/model YAML, singular tests, synthetic weather fixture and
late-correction/deletion integration test match both existing demos byte-for-byte.  The six two-day
synthetic airport mart rows match both existing DuckDB warehouses exactly.  Ingestion differs
deliberately: ETLPlus client + transform replace the requests-only client.  Metadata such as load
timestamps and audit counts is not claimed to match across executions.  Existing sibling
repositories were read only.

## Current API Access

Direct HTTP probes on 2026-12-02:

| Source | Result | Verification boundary |
| --- | --- | --- |
| NWS KBOS observations | HTTP 200 | GeoJSON features; full three-station day also ingested via ETLPlus |
| Aviation Weather Center METAR | HTTP 200 | KBOS JSON observation returned |
| OpenSky bounded states query | HTTP 200 | Anonymous Northeast aircraft states; historical/authenticated access not tested |
| BTS September 2026 reporting-carrier ZIP | HTTP HEAD 200 | Header access only; ZIP not downloaded or parsed |
| FAA NAS status website | Official page evaluated | JavaScript application; no supported historical REST ingestion implemented |

No alternative provider is silently used as a fallback.  Source evaluation and links are in
SOURCES.md.  First live attempt exposed ETLPlus's handling of NWS's `application/geo+json`; the
explicit adapter and regression test resolved it.

## Resolved Versions

- etlplus: 1.28.31
- dbt-core: 1.12.8
- dbt-duckdb: 1.11.1
- duckdb: 1.5.6
- requests: 2.34.2
- pytest: 9.2.0
- ruff: 0.17.6

## Artifacts and Limitations

- `data/travel.duckdb`: synthetic two-day demonstration (24 observations).
- `data/live.duckdb`: live NWS partition for 2026-12-01 (244 observations).
- `data/raw/`: content-addressed original extracted feature snapshots.
- `raw.ingestion_runs`: successful load audit, hashes, source mode and row counts.
- Ignored logs: `test.log`, `lint.log`, `popo-check.log`, `smoke.log`, `backfill.log`,
  `live-ingest.log`, `live-build.log`, `frozen-install.log`, `install.log`.

NWS documents seven days of observation retention, so historical live backfills are limited.  Null
measures remain explicit and airport presence does not guarantee complete temporal coverage.  The
risk metric is weather exposure, not actual flight delay, a prediction, or employee spending.  No
corporate data is fabricated; weather fixtures alone are synthetic.  DuckDB requires serialized
writers.  Raw + dbt are separate transactions: recover a failed dbt stage by rerunning the same
date's build.  Raw snapshot replay is not implemented.  ETLPlus is a toolkit and this demo's runner
is sequential; Airflow/Dagster scheduling remains in the sibling repositories.  The original local
run preceded hosted CI; subsequent CI evidence is below.  No persistent service was started.
Subsequently prepared for publication as a private Dagitali GitHub repository.

## Subsequent Hosted Verification

The initial GitHub Actions run passed after private repository publication.  Historical local test
evidence above describes the original implementation.  See the repository Actions tab for current
branch results.

## Public-Readiness PR Validation — 2026-12-02

The three stacked review passes add MIT/public docs, local guardrails/contracts, and CI/parity
enforcement.  Final local `uv run make check-pre-push` passed: 14 pytest tests, strict typing of
ingestion and parity modules, Ruff lint and format checks, the configured Popo profile and actual
fixture pipeline smoke.  The smoke passed three dbt models and 13 data tests.  All-file pre-commit
hooks and explicit comparisons against both sibling checkouts passed before push.  These results do
not claim that hosted branch-protection rules were configured.  Review the PR Actions checks for
hosted results; repositories remain private.

## Popo Make Architecture Validation — 2026-12-02

The root now follows Popo's variables/include/project-target layout.  Reusable rules live in
`.make/common.mk`, `.make/python.mk` and `.make/policy.mk`.  Each phony target has its own adjacent
PHONY declaration and help description.  Common/policy files are unchanged copies; Python exposes
three root-configurable commands for frozen uv setup, dependency checking and PATH-safe hook
installation.  Pinned source/adopted hashes and the adaptation are in `.make/upstream.json`.

A fresh clone passed `make install`, the quality gate with 42 tests, and an ordinary commit through
installed hooks.  The actual fixture pipeline passed; Dagster was explicitly checked without uv run
after aligning subprocess PATH with the managed environment.  Focused Make tests cover help
discovery, default read-only checks, date overrides, setup lock usage, rejected unsafe environments,
adjacent PHONY declarations and failure propagation.  Shared Make includes and manifests match
across all three demos.  Local upstream checks also verified the source bytes against Popo's
recorded Git revision.  CI validates local provenance offline.

## Validation Consistency Pass — 2026-12-03

The candidate passed 59 tests and its real fixture/dbt smoke pipeline.  Fresh-clone bootstrap passed
the full gate in both default and alternate virtual environments, all-file hooks and ordinary
hook-protected commits.  It asserted that uv.lock and pyproject.toml remained unchanged.  Anonymous
Git access verified the exact declared Popo commit rather than assuming a release tag.

Regressions prove stale locks fail without rewrites, parallel Make waits for checks and suppresses
smoke after failure, and hook paths follow the installing environment.  CommonMark tests cover
linked/reference/Setext headings, emphasis, fences, metadata and genuinely lowercase text.
Installed Popo checks accept the valid linked-heading anchor and still reject a nonexistent one.

The Title Case defect was in the demos.  A separate linked-heading anchor defect was also reproduced
and fixed in Popo PR #16.  This candidate pins its exact unreleased commit; approve that upstream
fix before integrating the dependent consumer PRs.  Popo source quality (3,386 tests), distribution
checks (2 tests), focused wheel/sdist console/module checks (20 tests) and lowest-dependency
Markdown checks (126 tests) passed locally.  The unrelated full platform E2E suite was not
completed; no such result is claimed.  See current PR checks for hosted evidence.

Shared SQL/fixtures/Make includes and the corrected validation tooling match across all three
candidates.  No application data source, visibility, repository rules, package publication or PR
integration was changed by this pass.

## CI and Dependency Repair — 2026-12-09

The develop CI failure was reproduced with DuckDB 2.0.1: relation fetchone raises AttributeError,
while connection execute/fetch returns the expected row.  Updated all affected replay/recovery
assertions and the ETLPlus smoke queries to use the connection API, preserving the same assertions
and the current DuckDB lock.

`make check-pre-push` passed 71 tests, lint/format, strict core typing, Popo v0.24.6 policy,
Markdown checks, parity and the actual fixture pipeline smoke.  The source/hash policy rejects
unapproved registries, unexpected local/Git sources, mutable Popo revisions and missing artifact
hashes.  Its regression suite includes legitimate hashed artifacts and alternate tampering cases.
Two additional setup cases prove preflight permits legitimate installation and rejects an unapproved
source before invoking the installer.

pip-audit 2.10.1 found no known vulnerabilities in the before or after registry inventories.  The
final inventory contains 127 unique locked registry versions, including tools and platform variants.
This is an advisory-service snapshot, not proof of absence of vulnerabilities.  Git Popo is checked
as an immutable source separately; no registry advisory clearance is claimed for it.

Fresh-clone/bootstrap and hosted results belong to the associated feature PR; this local record
alone does not establish those results.  The dedicated audit workflow fails on advisory findings or
lookup errors and retains JSON evidence.  No visibility, rule, tag, deployment or release
publication was changed.

## Shared dbt, Locking and Replay — 2026-12-09

The feature sequence follows the pending 0.1.6 documentation PR.  Local `make check-pre-push` passed
101 tests, strict core types, NumPy source policy, lint/format, headings, package integrity, parity
and the actual fixture pipeline.  The fact relation is explicitly verified to remain an incremental
table after package extraction.  Synthetic outputs retain 24 facts and six airport-day rows across
two dates; correction/deletion tests retain their existing assertions.

New regressions cover package commit/digest/path/link tampering, process/thread/ fork exclusion,
timeout and crash release, complete CLI operation ordering, portable replay, missing/corrupt
archives, legacy audits and raw-only recovery.  Real dbt replay preserves another date and completes
the same 13 SQL tests.  No source HTTP client is used during replay.  Locking supports cooperating
local Linux/macOS processes, not distributed or non-cooperating writers.  Checksums verify bytes,
not external authorship of a supplied manifest.

Fresh-clone and hosted results are recorded in the feature PRs.  All changes remain candidates for
review into develop; no merge, tag or publication follows from these local results.  The shared
bundle pins its exact review commit; review the upstream shared-package PR before its consumers.

[publication policy]: PUBLICATION.md
[shared dbt setup]: SHARED_DBT.md
[testing guide]: TESTING.md
