# Fundamentals freshness — 2026-11-15

**PASS — production read-only assessment of 2,452 incoming-eligible financial owners, plus 16 historical-only installed members.** Reference date is 2026-11-15 in Europe/Helsinki. 1,447 (59.01%) have an accepted original publication day no more than 45 days old; 552 have a later source quarter withheld by the latest UPDATE's whole-company HOLD. These populations overlap. Recent publication is not a guarantee of the latest expected issuer result. Accepted publication age exceeds 90 days for 778 owners (31.73%); BATRK and BELFB have no accepted canonical quarterly history. HUBG is the oldest eligible accepted result at 375 days. These coverage issues persist despite the current 2026-11-14 global watermark.

## Production identity and counting rules

Active generation: `snapshot_20261114T205220Z_refresh_fundamentals_2b3fb8c77f60_snapshot_update_7cec76fc_0b2c73fd`. Installed universe: `2113bb9da2e5d620a8aa4de67c53f208`. Financial selection fingerprint: `0ce28d11102a9f758fe611736d6878349e5fe3211c8cdda28f6f4992350a8790`. Watermark: `2026-11-14`. HEAD: `da8d5007ed744b9fb323586d9bbb0334b2192bbf`. One row per company uses the installed financial representative, including the 12 explicitly approved multi-security selections. The 16 historical-only installed members are excluded from the 2,452 denominator; the broader physical retention-only domain is not substituted for this set.

Latest means the accepted canonical row with the latest period_end, retaining its native fiscal identity unchanged (fiscal identity breaks equal-end ties). This is chronological financial freshness, not a change to the model's fiscal-sequence rules. The largest native fiscal label is recorded separately so a label-order inconsistency cannot hide a later accepted result. Ages use only canonical first_public_result_date and period_end, respectively; capture, UPDATE, BUILD and watermark dates are never age substitutes. Calendar days are reference date minus original day. Last-N-day counts use inclusive ages 0..N. Missing or invalid original date/period/financial row is D; a future original date is FUTURE, not A. Native model incompleteness is reported separately and does not impose a new canonical acceptance rule. SEC/PIT absence does not invalidate a supported Sharadar original day.

Queries pin the current immutable generation and use read-only/query-only SQLite. Latest-quarter and OLD comparison queries use company/fiscal keys. Source-lag checks read only held owners' sealed ARQ checkpoints/captures, verifying their manifest/index/checkpoint/body/capture hashes; no 982 MB decision-file decoding, provider-wide raw-payload scan, acquisition or model rerun was needed.

## Publication freshness distribution

A = 0–45 calendar days; B = 46–90; C = more than 90; D = no usable accepted dated canonical record. Future publication dates are shown separately. All shares use 2,452 eligible owners.

| Bucket | Eligible owners | Share of 2,452 |
| --- | --- | --- |
| A | 1447 | 59.01% |
| B | 225 | 9.18% |
| C | 778 | 31.73% |
| D | 2 | 0.08% |
| FUTURE | 0 | 0.00% |

Ages among 2,450 usable nonfuture dated accepted records: median 19.0 days; average 46.56; p75 95.00; p90 102.00. Percentiles use linear interpolation at (n−1)p. Fiscal-quarter-end age independently: median 46.0, average 82.79, p75 138.00, p90 138.00 days (n=2,450).

| Published within | Owners | Share of 2,452 |
| --- | --- | --- |
| 30 days | 1408 | 57.42% |
| 45 days | 1447 | 59.01% |
| 60 days | 1485 | 60.56% |
| 90 days | 1672 | 68.19% |

## Latest accepted fiscal quarters

| Fiscal identity | Owners | Share of 2,452 |
| --- | --- | --- |
| MISSING | 2 | 0.08% |
| 2027 Q2 | 153 | 6.24% |
| 2027 Q1 | 124 | 5.06% |
| 2026 Q4 | 89 | 3.63% |
| 2026 Q3 | 1397 | 56.97% |
| 2026 Q2 | 678 | 27.65% |
| 2026 Q1 | 5 | 0.20% |
| 2025 Q4 | 3 | 0.12% |
| 2025 Q3 | 1 | 0.04% |

Exact fiscal 2026 Q3: 1,397 (56.97%). Fiscal 2026 Q2 or earlier: 687 (28.02%). Other fiscal labels: 368, including missing records. These are fiscal identities, not assertions about calendar-Q3 filing deadlines.

## Refresh versus retained OLD and HOLD isolation

- LATEST_REFRESH_SAFE_OWNER: 1,301; A/B/C/D/FUTURE = 1299/0/2/0/0.
- RETAINED_OLD_HOLD: 706; A/B/C/D/FUTURE = 58/112/536/0/0.
- RETAINED_OLD_OUTSIDE_REFRESH_SCOPE: 445; A/B/C/D/FUTURE = 90/113/240/2/0.

Actual latest-quarter origin (semantic comparison to retained predecessor, ignoring generated row IDs/timestamps): NEW_QUARTER_LATEST_REFRESH 1,215, NO_ACCEPTED_RECORD 2, RETAINED_OLD_LATEST_QUARTER 1,235. Owner-level safe replacement does not imply its latest quarter was newly added; payload-only/history updates can retain the same latest result.

706 eligible owners have an OPEN financial review. 552 meet LATEST_OBSERVED_HELD: a complete sealed ARQ history contains a later period_end than production, and that owner belongs to the latest UPDATE's held partition. This is positive evidence of excluded later source data, not an inferred reporting calendar. 705 complete held ARQ captures were inspected; INM's acquisition quarantine supplies no accepted incoming-history observation. Missing evidence never means no newer issuer result exists. Discovery is a change/lastupdated scope, not a complete issuer release calendar.

| Observed-later HOLD owners by publication bucket | Count |
| --- | --- |
| A | 2 |
| B | 26 |
| C | 524 |
| D | 0 |
| FUTURE | 0 |

Source-lag reasons (denominator 552, not additional HOLDs):

| Native HOLD reason | Later observed quarter held |
| --- | ---: |
| AMBIGUOUS_SOURCE_REMOVAL | 5 |
| FROZEN_HISTORICAL_PROVIDER_CONFLICT | 429 |
| LOCAL_BASELINE_INTEGRITY_HOLD | 26 |
| PROVIDER_ANOMALY_SUSPECTED | 14 |
| REVIEW_REQUIRED_FISCAL_IDENTITY_REVISION | 11 |
| SOURCE_HISTORY_REVIEW_REQUIRED | 19 |
| SOURCE_PAYLOAD_CAPTURE_UNVERIFIED | 12 |
| SOURCE_PAYLOAD_KEY_REGRESSION | 6 |
| TRUE_SOURCE_REMOVAL | 30 |

Of the 706 OPEN-HOLD owners, publication-age buckets are A 58, B 112, C 536. Among the 552 proved later-held cases, only 2 are A and 26 B; 524 are C. The remaining 154 HOLD owners comprise 153 with no later period in a complete captured ARQ history and INM without a complete eligible incoming capture. This does not prove that no newer issuer filing exists. A captured later provider quarter is observed source evidence, not an independent issuer-filing verification.

Representative later-held examples:

| Ticker / company | Accepted fiscal / end | Observed fiscal / end | Accepted publication age | HOLD reason |
| --- | --- | --- | --- | --- |
| BCTX / 293 | 2026 Q3 / 2026-04-30 | 2026 Q4 / 2026-07-31 | 159 | FROZEN_HISTORICAL_PROVIDER_CONFLICT |
| FDX / 847 | 2026 Q4 / 2026-05-31 | 2027 Q1 / 2026-09-30 | 118 | TRUE_SOURCE_REMOVAL |
| RRC / 1921 | 2026 Q2 / 2026-06-30 | 2026 Q3 / 2026-09-30 | 117 | TRUE_SOURCE_REMOVAL |
| GEV / 940 | 2026 Q2 / 2026-06-30 | 2026 Q3 / 2026-09-30 | 116 | FROZEN_HISTORICAL_PROVIDER_CONFLICT |
| NVCR / 1590 | 2026 Q2 / 2026-06-30 | 2026 Q3 / 2026-09-30 | 115 | FROZEN_HISTORICAL_PROVIDER_CONFLICT |
| OTIS / 1671 | 2026 Q2 / 2026-06-30 | 2026 Q3 / 2026-09-30 | 115 | FROZEN_HISTORICAL_PROVIDER_CONFLICT |
| SMMT / 2030 | 2026 Q2 / 2026-06-30 | 2026 Q3 / 2026-09-30 | 115 | PROVIDER_ANOMALY_SUSPECTED |
| AEHR / 60 | 2026 Q4 / 2026-05-29 | 2027 Q1 / 2026-09-25 | 111 | TRUE_SOURCE_REMOVAL |
| CORZ / 537 | 2026 Q2 / 2026-06-30 | 2026 Q3 / 2026-09-30 | 110 | FROZEN_HISTORICAL_PROVIDER_CONFLICT |
| LXFR / 1351 | 2026 Q2 / 2026-06-28 | 2026 Q3 / 2026-09-27 | 110 | FROZEN_HISTORICAL_PROVIDER_CONFLICT |
| OSK / 1665 | 2026 Q2 / 2026-06-30 | 2026 Q3 / 2026-09-30 | 110 | REVIEW_REQUIRED_FISCAL_IDENTITY_REVISION |
| SON / 2051 | 2026 Q2 / 2026-06-28 | 2026 Q3 / 2026-09-27 | 110 | FROZEN_HISTORICAL_PROVIDER_CONFLICT |
| AKR / 95 | 2026 Q2 / 2026-06-30 | 2026 Q3 / 2026-09-30 | 109 | FROZEN_HISTORICAL_PROVIDER_CONFLICT |
| ARM / 2462 | 2027 Q1 / 2026-06-30 | 2027 Q2 / 2026-09-30 | 109 | SOURCE_PAYLOAD_KEY_REGRESSION |
| AUR / 235 | 2026 Q2 / 2026-06-30 | 2026 Q3 / 2026-09-30 | 109 | FROZEN_HISTORICAL_PROVIDER_CONFLICT |

## SEC/PIT and completeness

| Latest accepted-quarter authority | Owners | Share of 2,452 |
| --- | --- | --- |
| AMBIGUOUS | 64 | 2.61% |
| NOT_FOUND | 192 | 7.83% |
| NO_QUARTER | 2 | 0.08% |
| UNRESOLVED | 49 | 2.00% |
| VERIFIED | 2145 | 87.48% |

Quarter-level presence of existing native TTM core fields (revenue, ebit, free_cashflow, cash, total_debt, shares_outstanding): 2,442 complete, 10 incomplete/no record. Zero and negative numbers count as present. This is a descriptive input-completeness check, not a new acceptance gate. Stored native four-quarter TTM readiness is independently: TTM_DATA_INSUFFICIENT 9, TTM_MISSING_FCF 3, TTM_MISSING_REVENUE 6, TTM_READY 2,432, UNAVAILABLE 2. A dated canonical quarter may be accepted while some downstream fields/windows are insufficient. CSV lists missing core fields and native blockers.

Latest SEC/PIT VERIFIED: 2,145; nonverified/unavailable/no-quarter: 307. A usable original Sharadar publication date is not a VERIFIED SEC result timestamp, and a NULL SEC timestamp does not automatically make canonical data missing or stale.

## Fiscal-calendar exceptions

513 latest fiscal labels differ from the calendar year/quarter of period_end. 448 latest ends are not calendar-quarter-end days (including noncalendar and 52/53-week patterns). These flags overlap. Native fiscal-calendar bootstrap labels and period dates are retained in the CSV; no expected issuer deadline is invented.

| Ticker | Fiscal label | Period end | Native typical fiscal-year start |
| --- | --- | --- | --- |
| A | 2026 Q3 | 2026-07-31 | 1. marraskuuta |
| AAP | 2026 Q3 | 2026-10-10 | Sunnuntai vuodenvaihteen tienoilla |
| AAPL | 2026 Q4 | 2026-09-26 | Sunnuntai lähellä syyskuun loppua |
| ABAT | 2026 Q4 | 2026-06-30 | 1. heinäkuuta |
| ABM | 2026 Q3 | 2026-07-31 | 1. marraskuuta |
| ACI | 2027 Q2 | 2026-09-12 | Sunnuntai lähellä helmikuun loppua |
| ACM | 2026 Q3 | 2026-06-30 | 1. lokakuuta |
| ACN | 2026 Q4 | 2026-08-31 | 1. syyskuuta |
| ADBE | 2026 Q3 | 2026-08-28 | Lauantai lähellä joulukuun alkua |
| ADI | 2026 Q3 | 2026-08-01 | Sunnuntai lähellä marraskuun alkua |
| ADNT | 2026 Q3 | 2026-06-30 | 1. lokakuuta |
| ADP | 2027 Q1 | 2026-09-30 | 1. heinäkuuta |
| ADSK | 2027 Q2 | 2026-07-31 | 1. helmikuuta |
| AEHR | 2026 Q4 | 2026-05-29 | Vaihtelee; havaitut alut 30.5.–1.6. |
| AEMD | 2027 Q1 | 2026-06-30 | 1. huhtikuuta |
| AEO | 2027 Q2 | 2026-08-01 | Sunnuntai lähellä helmikuun alkua |
| AGX | 2027 Q2 | 2026-07-31 | 1. helmikuuta |
| AGYS | 2027 Q2 | 2026-09-30 | 1. huhtikuuta |
| AI | 2027 Q1 | 2026-07-31 | 1. toukokuuta |
| VAI | 2027 Q1 | 2026-06-30 | 1. huhtikuuta |

**One fiscal-order/chronological-order exception: LFCR (company 1285).** Its largest stored fiscal identity is 2027 Q4, period_end 2026-06-30, original publication 2026-08-05 (102 days old). A later accepted period already exists: 2027 Q1, period_end 2026-09-30, original publication 2026-11-04 (11 days old). This report uses the later period, A; blindly sorting fiscal labels would use C. Both identities and native TTM_DATA_INSUFFICIENT status remain unchanged. This is a company-local fiscal-identity/ordering issue for separate review, not a future publication date, a repaired label, or a new global HOLD. CSV records both chronological latest and native fiscal-maximum identity.

## Thirty stalest eligible accepted results

| Ticker / company | Fiscal quarter | Quarter end / age | Original publication / age | HOLD reason | Latest observed held |
| --- | --- | --- | --- | --- | --- |
| HUBG / 1070 | 2025 Q3 | 2025-09-30 / 411 | 2025-11-05 / 375 | — | False |
| XPRO / 2427 | 2026 Q1 | 2026-03-31 / 229 | 2026-05-05 / 194 | — | False |
| AIV / 92 | 2026 Q1 | 2026-03-31 / 229 | 2026-05-11 / 188 | — | False |
| BTCT / 372 | 2025 Q4 | 2025-12-31 / 319 | 2026-05-11 / 188 | — | False |
| BRTX / 363 | 2026 Q1 | 2026-03-31 / 229 | 2026-05-14 / 185 | — | False |
| FRGT / 892 | 2025 Q4 | 2025-12-31 / 319 | 2026-05-14 / 185 | LOCAL_BASELINE_INTEGRITY_HOLD | False |
| AREC / 193 | 2025 Q4 | 2025-12-31 / 319 | 2026-05-20 / 179 | — | False |
| BCTX / 293 | 2026 Q3 | 2026-04-30 / 199 | 2026-06-09 / 159 | FROZEN_HISTORICAL_PROVIDER_CONFLICT | True |
| SLP / 2022 | 2026 Q3 | 2026-05-31 / 168 | 2026-07-09 / 129 | — | False |
| LEXX / 1284 | 2026 Q3 | 2026-05-31 / 168 | 2026-07-13 / 125 | — | False |
| FDX / 847 | 2026 Q4 | 2026-05-31 / 168 | 2026-07-20 / 118 | TRUE_SOURCE_REMOVAL | True |
| RRC / 1921 | 2026 Q2 | 2026-06-30 / 138 | 2026-07-21 / 117 | TRUE_SOURCE_REMOVAL | True |
| FOR / 882 | 2026 Q3 | 2026-06-30 / 138 | 2026-07-22 / 116 | — | False |
| GEV / 940 | 2026 Q2 | 2026-06-30 / 138 | 2026-07-22 / 116 | FROZEN_HISTORICAL_PROVIDER_CONFLICT | True |
| DHI / 669 | 2026 Q3 | 2026-06-30 / 138 | 2026-07-23 / 115 | — | False |
| HZO / 1084 | 2026 Q3 | 2026-06-30 / 138 | 2026-07-23 / 115 | — | False |
| NVCR / 1590 | 2026 Q2 | 2026-06-30 / 138 | 2026-07-23 / 115 | FROZEN_HISTORICAL_PROVIDER_CONFLICT | True |
| OTIS / 1671 | 2026 Q2 | 2026-06-30 / 138 | 2026-07-23 / 115 | FROZEN_HISTORICAL_PROVIDER_CONFLICT | True |
| SMMT / 2030 | 2026 Q2 | 2026-06-30 / 138 | 2026-07-23 / 115 | PROVIDER_ANOMALY_SUSPECTED | True |
| AEHR / 60 | 2026 Q4 | 2026-05-29 / 170 | 2026-07-27 / 111 | TRUE_SOURCE_REMOVAL | True |
| SANM / 1952 | 2026 Q3 | 2026-06-27 / 141 | 2026-07-27 / 111 | — | False |
| CORZ / 537 | 2026 Q2 | 2026-06-30 / 138 | 2026-07-28 / 110 | FROZEN_HISTORICAL_PROVIDER_CONFLICT | True |
| LXFR / 1351 | 2026 Q2 | 2026-06-28 / 140 | 2026-07-28 / 110 | FROZEN_HISTORICAL_PROVIDER_CONFLICT | True |
| OSK / 1665 | 2026 Q2 | 2026-06-30 / 138 | 2026-07-28 / 110 | REVIEW_REQUIRED_FISCAL_IDENTITY_REVISION | True |
| QRVO / 1833 | 2027 Q1 | 2026-06-27 / 141 | 2026-07-28 / 110 | — | False |
| SON / 2051 | 2026 Q2 | 2026-06-28 / 140 | 2026-07-28 / 110 | FROZEN_HISTORICAL_PROVIDER_CONFLICT | True |
| AKR / 95 | 2026 Q2 | 2026-06-30 / 138 | 2026-07-29 / 109 | FROZEN_HISTORICAL_PROVIDER_CONFLICT | True |
| ARM / 2462 | 2027 Q1 | 2026-06-30 / 138 | 2026-07-29 / 109 | SOURCE_PAYLOAD_KEY_REGRESSION | True |
| ASH / 208 | 2026 Q3 | 2026-06-30 / 138 | 2026-07-29 / 109 | — | False |
| AUR / 235 | 2026 Q2 | 2026-06-30 / 138 | 2026-07-29 / 109 | FROZEN_HISTORICAL_PROVIDER_CONFLICT | True |

## Thirty most recently published eligible accepted results

| Ticker / company | Fiscal quarter | Quarter end / age | Original publication / age | HOLD reason | Latest observed held |
| --- | --- | --- | --- | --- | --- |
| ALLR / 112 | 2026 Q3 | 2026-09-30 / 46 | 2026-11-13 / 2 | — | False |
| AUUD / 238 | 2026 Q3 | 2026-09-30 / 46 | 2026-11-13 / 2 | — | False |
| CING / 471 | 2026 Q3 | 2026-09-30 / 46 | 2026-11-13 / 2 | — | False |
| ELAB / 752 | 2026 Q3 | 2026-09-30 / 46 | 2026-11-13 / 2 | — | False |
| EPC / 780 | 2026 Q4 | 2026-09-30 / 46 | 2026-11-13 / 2 | — | False |
| FGI / 855 | 2026 Q3 | 2026-09-30 / 46 | 2026-11-13 / 2 | — | False |
| JBIO / 1184 | 2026 Q3 | 2026-09-30 / 46 | 2026-11-13 / 2 | — | False |
| MTVA / 1490 | 2026 Q3 | 2026-09-30 / 46 | 2026-11-13 / 2 | — | False |
| PPCB / 1773 | 2027 Q1 | 2026-09-30 / 46 | 2026-11-13 / 2 | — | False |
| SKYE / 2010 | 2026 Q3 | 2026-09-30 / 46 | 2026-11-13 / 2 | — | False |
| TRS / 2209 | 2026 Q3 | 2026-09-30 / 46 | 2026-11-13 / 2 | — | False |
| ABSI / 18 | 2026 Q3 | 2026-09-30 / 46 | 2026-11-12 / 3 | — | False |
| ALT / 118 | 2026 Q3 | 2026-09-30 / 46 | 2026-11-12 / 3 | — | False |
| AMPG / 140 | 2026 Q3 | 2026-09-30 / 46 | 2026-11-12 / 3 | — | False |
| ARWR / 206 | 2026 Q4 | 2026-09-30 / 46 | 2026-11-12 / 3 | — | False |
| ATRO / 232 | 2026 Q3 | 2026-10-03 / 43 | 2026-11-12 / 3 | — | False |
| AXTI / 263 | 2026 Q3 | 2026-09-30 / 46 | 2026-11-12 / 3 | — | False |
| BCDA / 289 | 2026 Q3 | 2026-09-30 / 46 | 2026-11-12 / 3 | — | False |
| CDXS / 434 | 2026 Q3 | 2026-09-30 / 46 | 2026-11-12 / 3 | — | False |
| CRDF / 558 | 2026 Q3 | 2026-09-30 / 46 | 2026-11-12 / 3 | — | False |
| CRMD / 566 | 2026 Q3 | 2026-09-30 / 46 | 2026-11-12 / 3 | — | False |
| DMAC / 687 | 2026 Q3 | 2026-09-30 / 46 | 2026-11-12 / 3 | — | False |
| ELDN / 754 | 2026 Q3 | 2026-09-30 / 46 | 2026-11-12 / 3 | — | False |
| ENS / 769 | 2027 Q2 | 2026-10-04 / 42 | 2026-11-12 / 3 | — | False |
| ERAS / 789 | 2026 Q3 | 2026-09-30 / 46 | 2026-11-12 / 3 | — | False |
| EYE / 830 | 2026 Q3 | 2026-10-03 / 43 | 2026-11-12 / 3 | — | False |
| FC / 839 | 2026 Q4 | 2026-08-31 / 76 | 2026-11-12 / 3 | — | False |
| FDMT / 845 | 2026 Q3 | 2026-09-30 / 46 | 2026-11-12 / 3 | — | False |
| FLO / 870 | 2026 Q3 | 2026-10-10 / 36 | 2026-11-12 / 3 | — | False |
| FOSL / 884 | 2026 Q3 | 2026-10-03 / 43 | 2026-11-12 / 3 | — | False |

## Missing or anomalous records

D: 2 owners; future original publication dates: 0. BATRK (274/security 274) and BELFB (303/security 303) are eligible ACTIVE_SINGLE_SECURITY owners, have no OPEN financial HOLD, and were outside the latest UPDATE evaluation/change-discovery scope. They are genuine canonical coverage gaps, not counted as retained accepted results or assumed up to date.

| Ticker / company | Fiscal label | Reason | HOLD |
| --- | --- | --- | --- |
| BATRK / 274 | None None | NO_ACCEPTED_CANONICAL_QUARTER |  |
| BELFB / 303 | None None | NO_ACCEPTED_CANONICAL_QUARTER |  |

## Historical-only installed members — separate denominator 16

| Ticker / company / security | Latest fiscal | Quarter end / age days | Original date / age days | Bucket | SEC/PIT | Native TTM |
| --- | --- | --- | --- | --- | --- | --- |
| ALUR / 121 / 121 | 2025 Q3 | 2025-09-30 / 411 | 2025-11-17 / 363 | C | VERIFIED | UNAVAILABLE |
| AREB / 192 / 192 | 2025 Q4 | 2025-12-31 / 319 | 2026-03-31 / 229 | C | NOT_FOUND | UNAVAILABLE |
| AVB / 242 / 242 | 2026 Q2 | 2026-06-30 / 138 | 2026-07-30 / 108 | C | VERIFIED | UNAVAILABLE |
| BSLK / 366 / 366 | 2025 Q3 | 2025-09-30 / 411 | 2025-11-12 / 368 | C | UNAVAILABLE | UNAVAILABLE |
| CERO / 444 / 445 | 2025 Q2 | 2025-06-30 / 503 | 2025-08-22 / 450 | C | NOT_FOUND | UNAVAILABLE |
| LBRDA / 1270 / 1274 | 2026 Q2 | 2026-06-30 / 138 | 2026-07-29 / 109 | C | NOT_FOUND | UNAVAILABLE |
| LEG / 1279 / 1285 | 2026 Q2 | 2026-06-30 / 138 | 2026-08-06 / 101 | C | VERIFIED | UNAVAILABLE |
| LYRA / 1357 / 1365 | 2025 Q3 | 2025-09-30 / 411 | 2025-11-12 / 368 | C | UNAVAILABLE | UNAVAILABLE |
| MAPS / 1369 / 1377 | 2025 Q4 | 2025-12-31 / 319 | 2026-03-12 / 248 | C | AMBIGUOUS | UNAVAILABLE |
| MSPR / 1479 / 1488 | 2025 Q3 | 2025-09-30 / 411 | 2025-11-19 / 361 | C | UNAVAILABLE | UNAVAILABLE |
| NOTE / 1558 / 1567 | 2025 Q4 | 2025-12-31 / 319 | 2026-03-24 / 236 | C | VERIFIED | UNAVAILABLE |
| PTIX / 1814 / 1824 | 2025 Q3 | 2025-09-30 / 411 | 2025-11-26 / 354 | C | NOT_FOUND | UNAVAILABLE |
| RMAX / 1896 / 1906 | 2026 Q2 | 2026-06-30 / 138 | 2026-08-06 / 101 | C | VERIFIED | UNAVAILABLE |
| SSKN / 2081 / 2091 | 2025 Q3 | 2025-09-30 / 411 | 2025-11-14 / 366 | C | UNAVAILABLE | UNAVAILABLE |
| TALK / 2124 / 2134 | 2026 Q2 | 2026-06-30 / 138 | 2026-08-06 / 101 | C | NOT_FOUND | UNAVAILABLE |
| VSTD / 2336 / 2347 | 2025 Q2 | 2025-06-30 / 503 | 2025-08-20 / 452 | C | UNAVAILABLE | UNAVAILABLE |

Historical-only buckets: A 0/16 (0.00%), B 0/16 (0.00%), C 16/16 (100.00%), D 0/16 (0.00%), FUTURE 0/16 (0.00%). Publication-age median 301.0 and mean 269.69 days among 16 dated nonfuture records. Retention-only does not authorize incoming refresh.

## Interpretation and safety

Top coverage risks are the 552 proved later-held source quarters, 778 accepted publication dates older than 90 days, 2 missing/invalid dated canonical records, and incomplete model inputs. Of C, 536 owners are retained under HOLD, 240 were outside the latest Refresh scope, and 2 were safe-owner replacements without a recent latest result. The stale unheld tail includes HUBG (375 days), XPRO (194), AIV and BTCT (188), and BRTX (185); a current global watermark and absence of a HOLD do not establish issuer-level freshness. They overlap and are not a summed defect count. OPEN HOLD alone is not proof of staleness; fiscal-calendar differences alone are not proof of lateness. Review the named company-local cases and available evidence separately. No global publication HOLD or new acceptance threshold is recommended.

The eligible CSV contains one row per installed financial owner (2,452 rows), with orthogonal freshness, source-lag, HOLD, fiscal-calendar, core-input and SEC/PIT fields. Production, review queue, scheduler, original sources and financial authority were read only. No UPDATE/FETCH/SEC network/VALIDATE/BUILD/PUBLISH, review action, model/schema change, scheduler change, full test suite, commit or push. Fundamentals automatic refresh remains HOLD.
