<!--
SOURCES.md
demo-etlplus-dbt/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Source Selection and Contracts.

Maintainer Notes
- Verify claims against executable sources and preserve historical evidence.
- Keep reference definitions at the bottom, sorted by destination and label.
-->

# Source Selection and Contracts

Evaluated 2026-12-02.  Related demos share the NWS airport-weather contract.  No employee, expense,
itinerary or synthetic corporate records are included.  The committed test weather is deliberately
synthetic and marked `synthetic_fixture`.  Live rows are marked `nws_live`; replaying a date
replaces its provenance along with its rows.

| Source | Suitability | Decision |
| --- | --- | --- |
| [BTS reporting carrier on-time] | Real flight delays, monthly ZIP/CSV releases; not employee travel; delayed publication and larger downloads | Best future actual-delay enrichment, excluded from daily live demo |
| [FAA airport status] | Operational disruption context; official site does not by itself establish a supported historical REST contract | Do not scrape or treat as stable historical API |
| [OpenSky] | Aircraft states, not tickets/delay causes; OAuth client credentials recommended; anonymous live state probe succeeded on 2026-12-02, but credits/history vary | Excluded |
| [NWS API] | Public REST GeoJSON, no API key; ASOS airport stations | Selected: KBOS, KJFK, KEWR |
| [Aviation Weather Center] | Documented METAR REST alternative; limited history, rate/row limits | Future adapter, not implemented |

NWS endpoint: `/stations/{station}/observations?start=...&end=...&limit=500`.  UTC daily partitions
are half-open [00:00, next 00:00); follow `pagination.next`, cap at 20 pages, validate host and
detect cycles.  NWS documents seven days of observations: an arbitrary historical backfill may fail;
use retained raw snapshots or fixtures for interview replay.  Empty station/day fails before
replacing any warehouse rows.  NWS readings can be missing, delayed or corrected.  Nulls remain
null; no zero imputation.  Wind is validated as `wmoUnit:km_h-1`, visibility as `wmoUnit:m`.
ETLPlus retries transient HTTP/network failures up to four attempts with exponential jitter.
Requests have explicit 10-second connect and 45-second read timeouts; redirects are disabled.  Set
`NWS_USER_AGENT` to your application and contact information for sustained use.

Risk heuristic: wind >=40 km/h OR visibility <1600 m => elevated; otherwise any missing metric =>
unknown; otherwise normal.  These are transparent demo screening thresholds, not flight operating
minimums, a causal estimate, or a delay forecast.  Observation percentages are not time-weighted:
ASOS special reports can bias them.  UTC day is deliberate; local airport business dates would
require timezone modeling.


Access results for this repository are recorded in [verification history].  Sibling probe results
retain their own dates and scope; they are not new verification for this checkout.

- [Documentation Checked 2026-12-02](#documentation-checked-2026-12-02)

## Documentation Checked 2026-12-02

The [NWS service documentation][NWS API] explicitly limits station observations to seven days and
describes observation delays and temporary null values during quality control.  The
[AWC API documentation][Aviation Weather Center] provides METAR/TAF products with bounded requests
and retention.  The [OpenSky FAQ] states that aircraft tracking does not supply commercial
schedules, cancellations or delays.  Public flight movement is not a substitute for corporate
traveler/expense data.

[verification history]: VERIFICATION.md
[Aviation Weather Center]: https://aviationweather.gov/data/api/
[OpenSky FAQ]: https://dev.opensky-network.org/about/faq
[FAA airport status]: https://nasstatus.faa.gov/
[OpenSky]: https://openskynetwork.github.io/opensky-api/rest.html
[BTS reporting carrier on-time]: https://www.transtats.bts.gov/DL_SelectFields.aspx?QO_fu146_anzr=b0-gvzr&gnoyr_VQ=FGJ
[NWS API]: https://www.weather.gov/documentation/services-web-api
