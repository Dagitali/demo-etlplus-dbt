<!--
INTEGRATION.md
demo-etlplus-dbt/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Maintained project guidance and reference navigation.

Maintainer Notes
- Verify claims against executable sources and preserve historical evidence.
- Keep reference definitions at the bottom, sorted by destination and label.
-->

# ETLPlus and Dagitali Integration

Inspected local ETLPlus at [Dagitali/ETLPlus], HEAD 41a99fc7bf5bbdaccafba0bf8a196bacca524ef7,
including its API client and ops transforms.  Runtime uses the published ETLPlus distribution
selected in `pyproject.toml` and `uv.lock`, not the inspected development checkout.  Tests verify
the installed public APIs.

`session()` returns `etlplus.api.EndpointClient`.  ETLPlus owns the session lifecycle, HTTP
transport and HTTP/network retries (four attempts, exponential jitter).  NWS's absolute
`pagination.next` links are followed by a 20-page bounded adapter so host, HTTPS, loop detection,
explicit timeouts and partial-load refusal stay visible.  Each call uses `EndpointClient.get`, not a
bypass through requests.  Disabling redirects prevents an unexpected redirect from becoming an
unvalidated pagination target.  `normalize()` invokes `etlplus.ops.transform.transform` to select
properties before applying station/time/unit/range contracts; live and fixture paths both exercise
it.  The retained JSON snapshot contains the original extracted features, not the projection.

Python owns domain validation and transactional partition replacement. dbt owns weather-risk
classification, incremental fact correction/deletion handling, and mart aggregation.  We do not
pretend ETLPlus supplies a persistent scheduler or that it owns the SQL tests.  The broad ETLPlus
dependency set is accepted to demonstrate its published integration surface; uv.lock captures its
database/format dependencies.

- [Current Shared Tooling](#current-shared-tooling)
- [Published-Version Media Compatibility](#published-version-media-compatibility)

## Current Shared Tooling

Popo is installed at the immutable commit declared in `pyproject.toml`; run `make self-check` rather
than invoking a sibling checkout.  Shared Make fragments are adopted under `.make`, with pinned
provenance and reviewed adaptations in `.make/upstream.json`.  See the [Make guide].  Shared SQL has
an independent owner; consumers retain ingestion, profiles and execution.  Fixtures and data
contracts are verified in each checkout.  Inspection revisions above are historical context, not
runtime dependency pins.

Interview sequence: run `make demo`, query the mart, show the ETLPlus adapter, replay a date, show
late-correction/deletion tests, run `make backfill`, then contrast a sequential toolkit with
Airflow's task scheduler and Dagster's asset/partition graph.

## Published-Version Media Compatibility

The first live smoke found that ETLPlus 1.28.31 decodes `application/json` but returns NWS
`application/geo+json` as `{content, content_type}`.  The NWS adapter explicitly JSON-decodes that
media subtype, then validates the FeatureCollection.  A regression test exercises the real installed
ETLPlus client with NWS's content type.  No upstream checkout or package was patched.  ETLPlus
remains responsible for HTTP and retry logic.

[Make guide]: ../.make/README.md
[Dagitali/ETLPlus]: https://github.com/Dagitali/ETLPlus
