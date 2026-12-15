<!--
REPLAY.md
demo-etlplus-dbt/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Archive Replay and Writer Locking.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Archive Replay and Writer Locking

- [Capture and Replay](#capture-and-replay)
- [Validation and Provenance](#validation-and-provenance)
- [Local Writer Coordination](#local-writer-coordination)

## Capture and Replay

`travel-demo stage --date 2026-11-29 --fixture` captures synthetic observations without opening
DuckDB.  It prints the manifest path.  `make stage` offers the same fixture capture;
`make replay REPLAY_MANIFEST=/absolute/path` runs a build.  Replay a selected capture:

```sh
.venv/bin/travel-demo replay --manifest /absolute/path/to/capture.json
.venv/bin/travel-demo replay --manifest /absolute/path/to/capture.json --raw-only
.venv/bin/travel-demo replay --date 2026-11-29
```

Manifest replay works in a different warehouse or checkout.  Copy the manifest and all station
snapshot files together; relative basenames are portable.  Date replay uses the latest successful
audit in the selected local warehouse.  It can export legacy 0.1.x audit snapshots, including their
old absolute paths, provided the original hashed files remain under data/raw/DATE in this checkout.
Use explicit manifest replay when moving to another warehouse.

## Validation and Provenance

Before mutation, validate the manifest version, source mode, one snapshot per expected station, safe
content-addressed paths, SHA-256 bytes and the complete station/date/unit/range contracts.  No
network client is opened during replay.  Missing/corrupt snapshots, path escapes, invalid coverage
and bad measurements leave prior raw rows and successful audits intact.  Original synthetic/live
mode is preserved; the new audit row records replayed=true and the selected manifest.  Checksums
detect corruption, not publisher identity or maliciously rewritten metadata; replay only archives
from trusted ingestion runs.

Replays replace the complete selected partition and append a successful-load audit.  Other dates
remain intact.  A dbt failure leaves committed raw data for recovery; rerun replay or build for that
date.  Raw-only intentionally skips dbt.

## Local Writer Coordination

CLI run/backfill/build/ingest and scheduler publications cooperate through a warehouse-scoped POSIX
lock.  Publication holds it through raw replacement and dbt execution.  TRAVEL_LOCK_TIMEOUT selects
a finite nonnegative wait in seconds; the default is 30.  Lock files are persistent and must not be
removed while writers may be waiting.  Process exit releases the kernel lock automatically.
Linux/macOS local filesystems are supported.  Readers, external non-cooperating writers, distributed
execution and network-filesystem guarantees are outside the lock contract.  Raw/dbt remain separate
transactions, not an atomic reader snapshot.  Scheduler integrations stage immutable captures before
locked publication.
