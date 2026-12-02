# ETLPlus and Dagitali integration

Inspected local ETLPlus at [Dagitali/ETLPlus](https://github.com/Dagitali/ETLPlus), HEAD
41a99fc7bf5bbdaccafba0bf8a196bacca524ef7, including its API client and ops transforms.
The checkout has unrelated working changes; it was read only. Runtime uses published
`etlplus==1.28.31`, not that mutable checkout. Tests verify the installed public APIs.

`session()` returns `etlplus.api.EndpointClient`. ETLPlus owns the session lifecycle,
HTTP transport and HTTP/network retries (four attempts, exponential jitter). NWS's
absolute `pagination.next` links are followed by a 20-page bounded adapter so host,
HTTPS, loop detection, explicit timeouts and partial-load refusal stay visible.
Each call uses `EndpointClient.get`, not a bypass through requests. Disabling redirects
prevents an unexpected redirect from becoming an unvalidated pagination target.
`normalize()` invokes `etlplus.ops.transform.transform` to select properties before
applying station/time/unit/range contracts; live and fixture paths both exercise it.
The retained JSON snapshot contains the original extracted features, not the projection.

Python owns domain validation and transactional partition replacement. dbt owns
weather-risk classification, incremental fact correction/deletion handling, and mart
aggregation. We do not pretend ETLPlus supplies a persistent scheduler or that it
owns the SQL tests. The broad ETLPlus dependency set is accepted to demonstrate its
published integration surface; uv.lock captures its database/format dependencies.

Reviewed sibling `demo-airflow-dbt`, `demo-dagster-dbt`, shared `.make`, and Popo
revision 8723b2a1d32aee380e1f378ce2629e0c2a3f0c1e. Adopted source layout, canonical
pyproject metadata, Python 3.13, Ruff single quotes, pytest, Make entry points, pinned
CI actions and explicit Popo Python policy. Shared make fragments were not copied
wholesale. dbt models/tests and fixtures are copied verbatim to keep output comparison
honest. Existing sibling repositories are unchanged. Comparison smoke uses the same
fixture inputs; source live counts can change with upstream corrections.

Interview sequence: run `make demo`, query the mart, show the ETLPlus adapter, replay
a date, show late-correction/deletion tests, run `make backfill`, then contrast a
sequential toolkit with Airflow's task scheduler and Dagster's asset/partition graph.

## Published-version media compatibility

The first live smoke found that ETLPlus 1.28.31 decodes `application/json` but returns
NWS `application/geo+json` as `{content, content_type}`. The NWS adapter explicitly
JSON-decodes that media subtype, then validates the FeatureCollection. A regression
test exercises the real installed ETLPlus client with NWS's content type. No upstream
checkout or package was patched. ETLPlus remains responsible for HTTP and retry logic.
