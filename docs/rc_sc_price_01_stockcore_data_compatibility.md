# RC-SC-PRICE-01: StockCore data compatibility

Study: 2026-11-01. StockCore HEAD `20d3cdcddf82fdfac29ae652219fd1725eea4b7b`.
Source was read only with SQLite URI `mode=ro`, query_only, explicit closure and
bounded snapshots. No staging payload was imported. See [current contract](rc_sc_price_01_current_provider_contract.md),
[plan](rc_sc_price_01_implementation_plan.md), [evidence](rc_sc_price_01_acceptance_evidence.md).

## Accepted Source representation

Actual Source: `/home/kalle/projects/stockcore/runtime/osakedata_ng.db`.
It is a projection-mode Store, application ID `0x53434f52`, schema/user_version 5,
currently **DELETE journal**, not WAL. RawCandle also uses DELETE journal.

| Contract | Current representation and use |
| --- | --- |
| Official identity | securities.security_id; company_id is distinct and nullable; payload contains market, eligibility, type and evidence |
| Ticker aliases/routes | dated `routes`, provider=yahoo, accepted flag, half-open valid_from/valid_to; no separate ticker_aliases table |
| Collection | memberships(scope=collection); not the RC scheduler's ticker selector |
| Accepted prices | source_observations(security_id,session,payload,quality_id,segment,receipt_id), joined source_quality through **source_accepted view** |
| Payload fields | Open, High, Low, Close, Adj Close, Volume, ticker, vintage |
| Publication head | source_heads revision/dependency/receipt_id; SourceDependency binds security, identity, calendar and source revision |
| Acceptance evidence | source_receipts status, intent, summary, created_at; source_coverage per session; source_changes pending invalidation |
| Unaccepted evidence | source_received and failed/held receipts; never price authority for the bridge |
| Actions | corporate_actions kind/status/current version/payload/reason/receipt_id; split ratio NEW_PER_OLD, dividends sourced cash/ex-date |
| Calendars | source_calendars plus settings calendar_binding:<id>; binding can preserve an earlier dependency hash after a qualified prospective extension |
| Other holds | source_quality_hold:<id>, held nondividend actions, route/eligibility changes, and daily schedule request.held operator exclusions |

Current canonical reader is **`stockcore.prices.PriceReader.read`**. It checks
calendar binding, current dependency tokens, dated resolver, action/unit holds,
ordinary/adjusted quality and required volume. Per-session statuses are AVAILABLE,
HELD or MISSING; values exist only for AVAILABLE. It retains absence positions,
UNKNOWN_PREFIX, qualified NO_PRICE_OBSERVATION/ACTION_ONLY evidence, receipt,
vintage and segment. Its envelope status can be HELD with some AVAILABLE sessions;
do not discard every ticker globally because of one absent session.

An unsuccessful later fetch does not erase healthy accepted observations. Conversely,
raw stored observations or a COMPLETE historical receipt alone do not override a
current dependency/action/route hold. A scalar maximum stored date is not a qualified
cutoff. Per-session reader results and current action/operator exclusions decide use.

PriceReader opens through Store.read, which internally opens a normal read/write
SQLite connection and then sets query_only. **That is insufficient for the explicit
runtime no-write-access requirement.** The disposable study subclass changes only
the connection open to URI mode=ro and retains canonical Store validation/reader
logic. A future RC-owned read-only facade must likewise fail closed on foreign IDs,
schema/mode drift and missing files, with no initialize/migrate/transaction methods.
Never instantiate StockCore services that initialize operation storage or acquisition.

## Ticker mapping and measured coverage

RC candidate aggregation exactly mirrors current service SQL. Counts observed at
`2026-11-01T14:06:58.418627+00:00`; reads are sequential per-ticker snapshots,
not one global cross-database snapshot. Recheck at implementation/activation.
These are all selected candidates, before the service's needs_update filter.
One USA candidate, BTC-USD, already has RC's 2026-11-01 maximum and would be
already_current; 4,621 candidates would reach the update branch on this date.

Minimal mapping: RC `usa` → StockCore `USA`, exact already-uppercase Yahoo ticker
→ dated `identity.resolve(ticker=..., as_of=...)`, one accepted security and route,
current active security/eligible interval. Recheck each returned session against the
same instrument. Use actual dated routes, never provider-association guesses,
related-symbol heuristics, punctuation substitutions or merger stitching. The resolver
normalizes case internally; the proposed bridge first requires a verified RC convention.
RC omxh has no supported Source market/calendar here; it must skip without Yahoo.
No new security master or ID allocation is needed.

| Scheduled selection | Unique accepted mapping | Missing ticker | Ineligible/closed route | Ambiguous | Unsupported market | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| usa | 4,201 | 127 | 196 | 0 | 0 | 4,524 |
| omxh | 0 | 0 | 0 | 0 | 98 | 98 |
| Total | 4,201 | 127 | 196 | 0 | 98 | 4,622 |

No unverified-case or inactive-instrument-only classifications occurred after dated
resolution. Missing examples: ABL, ABVE, AGH. Closed/ineligible examples: ACLX, ALUR,
APGE; these are not reclassified as absent aliases. Zero observed ambiguities is not
permission to choose a first match: synthetic ticker and ID resolver ambiguity checks pass.

Of 4,201 uniquely mapped tickers, canonical six-completed-session probes found
**4,169 with qualified adjusted-usable recent rows**, 24 with no recent available
rows, and 8 with some HELD sessions (AXG, ENLV, MSGS, NUWE, NXXT, OMEX, SCAG, WHLR).
The eight are withheld conservatively as whole requested scopes; they are not
automatically split into independent tradable segments.

Nine explicit Source operator holds (ACVA, ATKR, BZH, FGNX, LU, MAMK, MIMI, NVNI,
PASW) overlap the 24 unavailable tickers. They must remain holds even when an older
accepted reader window would otherwise return good prices. Current daily schedule
is configured **23:45 Helsinki, enabled=0**; this is a read-only fact, not a readiness
gate for all accepted historical rows and not proof of systemd runtime state.

Further conservative screening compares six recently qualified sessions with RC's
stored OHLCV using the installed yfinance float formula, and reconciles processed
Source split dates/ratios against RC corrected splits:

| Mutually exclusive preliminary disposition | Tickers |
| --- | ---: |
| Candidate passing recent exact OHLCV and split screen | 3,236 |
| UNSAFE_TO_IMPORT: recent overlap mismatch | 931 |
| UNSAFE_TO_IMPORT: split reconciliation conflict | 2 |
| Source operator hold | 9 |
| Other recent Source gap/unavailable | 15 |
| Source HELD | 8 |
| Missing ticker | 127 |
| Ineligible route | 196 |
| Unsupported market | 98 |
| Total | 4,622 |

Thus **1,386 are already withheld by this screen**. The 3,236 are **candidates,
not certified safe imports**: whole-history compatibility is not established for
all of them. No matched ticker has a qualified recent session newer than its RC
maximum date at this observation. Do not confuse 4,201 identity matches, 4,169 recent
Source qualifications, 3,236 preliminary candidates and zero presently newer tickers.

Across matched recent overlap, 241 tickers have OHLC differences, 857 have volume
differences (overlapping sets). All 241 price cases also differ beyond a diagnostic
one-ppm screen; no tolerance was approved as an acceptance rule. PLRZ's corrected
RC split ratio differs from Source's 1/6, and SCLX's differs from Source's 1.606.
No rounding, ratio orientation guess or history rewrite was used to reconcile them.

## Actual cutoffs and availability

Source contains accepted observations for 4,288 securities, 7,614,464 rows, overall
dates 2018-01-01 through **2026-10-30**. These aggregate counts are inventory,
not all-market or consumer eligibility. For the 4,201 matches, stored latest dates:

| Stored latest date | Tickers |
| --- | ---: |
| 2026-10-16 | 10 |
| 2026-10-21 | 14 |
| 2026-10-23 | 1 |
| 2026-10-26 | 4 |
| 2026-10-28 | 3 |
| 2026-10-29 | 3 |
| 2026-10-30 | 4,166 |

Source six completed exchange sessions at this study end on 2026-10-30. USA
calendars cover through 2028/2030 in current shared definitions, with preserved
dependency hashes to 2026 definitions. BTC-USD instead has a CRYPTO_UTC_24_7
calendar in UTC, through 2030; its latest completed day is Oct 31 and is MISSING
in the recent reader scope (five prior available days through Oct 30). Market=USA
does not make crypto an equity or override its instrument calendar. Calendars supply holidays, early closes,
DST and completed-session clocks; Calendar.requested range end is **inclusive**.
Convert RC's exclusive end by subtracting one calendar day, intersect with completed
sessions, and return empty if the intersection is empty. Do not request an
uncompleted session or synthesize a weekday calendar. Preserve exchange-local date
labels; do not normalize daily sessions by taking UTC dates after arbitrary shifts.

## Price basis: compatible formula, unequal histories

StockCore yfinance transport **1.7.0** explicitly requests period=None, interval=1d,
auto_adjust=False, actions=True, repair=False, prepost=False, back_adjust=False,
keepna=True, rounding=False and the request timeout. Six fields originate in the
same returned frame vintage. Approved Source normalization permits missing Adj Close
→ same-row Close and missing Volume → 0, safe int64 truncation; provenance is often
UNKNOWN_UPSTREAM_NORMALIZATION. Equality or zero does not prove the original field
was present. These exceptions are accepted Source policy, not evidence of exact
parity with an independently captured RC response.

Returning ordinary OHLC would silently switch RawCandle's price basis. Deterministic
same-vintage compatibility uses:

```text
factor = float(Adj Close) / float(Close)
Open,High,Low = corresponding ordinary float * factor
Close = float(Adj Close)                 # direct substitution, not Close * factor
Volume = accepted provider volume       # no dividend or split multiplier
```

Require positive finite denominator/factor/outputs, qualified adjusted_usable and
volume units. Never reconstruct from dividend cash sums, never fill an invalid
factor with 1, never multiply by a split again. Current PriceReader's adjusted
calculation uses Decimal qualification/multiplication and returns Close*factor;
that can differ in the last bit from yfinance's float/direct-Close output. Use its
qualification semantics, then the exact RC-facing float operation on the **same
snapshot's six fields**. This does not authorize changing StockCore's Ordinary
technical default or pretending a production consumer is research.

`PriceReader(basis='DIVIDEND_ADJUSTED')` without research=True currently raises
**ADJUSTED_BASIS_REQUIRES_EXPLICIT_RESEARCH**. Research=True was used only for
the offline comparisons. A future production bridge needs an explicitly reviewed
RC-local compatibility reconstruction on qualified Ordinary + accepted six fields,
or a separately authorized owner reader extension. No owner policy bypass is approved.

Retained local Yahoo fixtures: 30 ordinary frames, **63,962 rows** reproduce installed
auto_adjust bit-for-bit for OHLC; volume is unchanged. Eleven separately captured
True validation windows share **183 rows**: none differs beyond rtol=atol=1e-6,
but exact equality is not universal. No fresh provider request was made. This verifies
the transform, not equivalence of StockCore's later capture or RC stored histories.

## Representative compatibility matrix

All Source comparisons use current accepted rows and the public canonical reader
with a read-only Store facade. No sample's action ratio was applied to its prices.

| Case / window | Measured result | Import conclusion |
| --- | --- | --- |
| AMD, 2026-10-01–13, nondividend control | 9 qualified rows; 8 exact OHLC vs RC, one outside 1ppm; all 9 volumes differ | Formula compatible; stored parity UNSAFE_TO_IMPORT |
| AAPL dividend, 2024-08-01–20 | 14 qualified rows; no exact RC OHLC rows, max absolute difference 0.402047; volumes match | Same adjustment definition, different vintage/history; unsafe exact-history claim |
| NVDA 10:1, 2024-06-03–18 | 12 qualified rows, PROCESSED 2024-06-10 split; RC historical OHLC differs, volumes match | No double split; not exact RC historical parity |
| AAPL older 4:1, 2020-08-24–09-04 | 10 qualified rows; processed split; RC adjusted prices differ | No conversion to original unsplit units; withhold incompatible scope |
| WMT 3:1, 2024-02-20–03-05 | 11 qualified rows, processed split; historical OHLC differs | Same limitation as NVDA; cannot rewrite RC to agree |
| NFE reverse 1:50, 2026-09-10–18 | 6 qualified rows, one UNKNOWN prefix position; 5 common RC rows exactly match OHLCV | Use only qualified available interval; no claim about unknown prehistory |
| BTLN reverse 1:8, 2026-09-25–30 | 3 qualified bars; Sep 28 accepted NO_PRICE_OBSERVATION plus independent processed split; no common RC rows | Preserve absence; no invented action-day price or parity proof |
| QQQ/SPY ETFs, 2026-10-01–13 | Each 9 qualified rows; OHLC exact vs RC, all volumes differ | Price formula works; exact OHLCV import unsafe pending resolution |
| PLTR short prefix, 2020-09-28–10-05 | 4 qualified rows exact vs RC, 2 UNKNOWN_PREFIX positions | No prefix filling, listing-date invention or borrowed warm-up |
| VATE reverse-split diagnostic window, 2020-05-01–22 | Only 7 current accepted rows, exact vs RC; 9 UNKNOWN_PREFIX positions | Historical invalid-factor fixture is not current accepted authority |
| DEC old diagnostic, 2023-06-28–07-06 | 0 accepted bars, 6 MISSING positions | Skip; retained ordinary fixture cannot create accepted Source data |
| ALUR inactive, 2026-10-01–16 | 0 accepted bars in sample; current route closed Oct 17 | Current mapping skip; historical presence never reactivates it |
| AXG held, 2026-10-23–30 | 4 HELD + 2 MISSING, action/unit/eligibility reason | Skip scope, not raw stored-price fallback |
| ACA stale, 2026-10-23–30 | 6 MISSING, latest stored Oct 21 | No new qualified rows; no global freshness gate |
| LU operator-held, 2026-10-20–30 | 9 MISSING; explicit Source ADS/unit review hold | Skip even if an older slice might be numeric |
| PLRZ/SCLX current split inventories | Corrected RC events have different ratio values | UNSAFE_TO_IMPORT; do not insert/relabel/reprocess events |

The retained same-vintage fixtures include invalid zero/negative adjustment factors
(DEC/NFE/VATE) and the True keepna date-removal difference. Mathematical reproduction
of invalid outputs is **not** source eligibility; current accepted intervals can be
narrower after later Source qualification. Existing synthetic tests also cover zero
denominator/missing factor and invalid outputs. Do not infer all 30 retained tickers'
current production Source eligibility from those fixture checks.

## Corporate actions, revisions and bounded snapshots

Current inventory: 1,537 PROCESSED splits, 59 HELD splits; 73,232 RECORDED dividends,
386 HELD dividends. These are Source-wide action counts, not scheduled import counts.
PriceReader holds nondividend action boundaries; it does not blanket-hold Ordinary
prices for every dividend action hold. The bridge must still require adjusted_usable,
read applicable action evidence, respect operator holds and never fabricate dividends.
Identical processed split versions are no-ops for Source. Revised/new split evidence
requires full qualified Source replacement; failed replacement preserves accepted
data with holds. RawCandle's default destructive split callback is incompatible with
the requested no-history-rewrite bridge and must not be reached.

Source commits observations/actions/head/coverage/receipts atomically in its own
SQLite database. Derived analysis commits are separate and irrelevant to price
authority. A complete latest derived run is not required to read good Source prices.
Daily Source overlap catches only six sessions' revisions; older corrections require
owner repair. RawCandle insert-only writes cannot propagate either old dividend
factor changes or corrected existing bars. Whole-history equality was not tested
for all 3,236 candidates; do not certify it from six recent matching sessions.

DELETE journal means readers can delay writer commit. An isolated two-connection
probe confirmed SQLITE_BUSY on commit with an open reader and success immediately
after reader closure. No production write attempt was used. Metadata/reader probes
used 8,403 snapshots, maximum 2.033s including initial bounded identity/calendar
classification; overlap fetch snapshots max 0.000512s. These are observations,
not a latency SLA or proof of zero contention. A production facade should bound rows,
SQL time and busy timeout, fully materialize one ticker, close the Source connection,
then construct DataFrames, sleep, write RC and analyze. Do not use immutable=1 on
an active database, acquire Source writer locks or hold a job-wide snapshot. Concurrent
publication must expose either prior or next accepted snapshot, never staged rows.


## SC-RC-HANDOFF-04 — completed warning run and diagnostic correction

20 November 2026 invocation3e0c8d1ad5584d4dae6df7d87cabb4d2 completed
06:42:44–09:31:50 UTC, OK_WITH_WARNINGS (OMXH OK, USA OK_WITH_WARNINGS).
The existing CLI deliberately returns1 for this application result; no exit
policy or scheduler configuration is changed. USA checked4524, updated3992,
skipped291, failed241; bridge selected3985 StockCore and298 pre-existing Yahoo
fallbacks, reader failures0. The241 safety-withheld tickers surfaced the generic
PINNED_SOURCE_PUBLICATION_REQUIRED before reaching their established hold guard.
The publication context now raises that original guard first for already-held
objects. Pins, native Source acceptance lock and split/currency/identity/anchor
checks remain mandatory for publishing objects. No new fallback or write path.
A synthetic regression fails on the previous error and passes after; the existing
58 receiver/CLI tests also pass with the production inventory guard intact while
the scheduler is idle (59 cases including the new regression). No production
run, mail, provider request, price rewrite or database repair was triggered.


## SC-RC-BRIDGE-01 — 20 November 2026, bounded append qualification

Starting RawCandle2eab9e6b3dd4d3a4484cf026d7dcadfbe9586595;
StockCore4d759901f44f80cfa9e2e39a9a447687d79eb8a5. The normal completed
USA run checked4524, updated3992, skipped291 and withheld241. This task performs
no production update. Scheduler/service, Source identities, accepted histories,
fundamentals/forecasts, provider routes and dispatch receipts remain unchanged.

### Exact inventory and historical limits

Every failed ticker was extracted from the retained 20 November USA log, with
241 unique tickers, and mapped to a unique existing Source security ID. Closed
aliases are retained explicitly, not guessed as a currently accepted route.
A read-only `_snapshot` replay reproduced all original category/reason counts
exactly. Current Source and RC inputs were inspected after the completed run;
no later daily acquisition occurred. This is retrospective qualification against
retained local evidence, not a recovered per-ticker historical receipt archive.

| Original group and exact reason | Count | Final still-held reason count |
|---|---:|---:|
| Anchor: UNEXPLAINED_PRICE_OR_FACTOR_BOUNDARY |30|29|
| Anchor: MATERIAL_VOLUME_BOUNDARY |65|63|
| Anchor: INVALID_RC_ANCHOR |3|3|
| Action: SOURCE_ACTION_HELD |43|43|
| Action: RC_ONLY_SPLIT_IN_SOURCE_SCOPE |25|4|
| Action: NEW_REVISED_OR_CONFLICTING_SPLIT |13|13|
| Unit: UNEXPLAINED_NEW_ADJUSTMENT_FACTOR_STEP |47|48|
| Unit: UNEXPLAINED_PERSISTENT_VOLUME_SCALING |2|2|
| Unit: QUOTE_CURRENCY_CONFLICT_OR_UNPROVEN |2|2|
| Quality: SOURCE_OPERATOR_HOLD |9|9|
| Quality: SOURCE_OBSERVATIONS_MISSING |2|2|
| **Total original / final withheld** |**241**|**218**|

Original groups reconcile98 anchor +81 action +51 unit +11 quality. Final
withheld groups are95 +60 +52 +11. The additional factor hold is RUSHA: removing
its first historical-split obstruction still reveals a genuine append-range
factor change. Twenty-one cases pass the revised old-split gate, but only twenty
are ultimately eligible; do not count a passed intermediate gate as acceptance.

Compared only with the preceding available14 November USA log:185 of the241
also failed then;56 do not appear in its failure list. Its214 failures include29
not in today's failures. Earlier individual success/skip/selection receipts are
not retained, so56 is not a proven newly-introduced hold count and29 is not a
proven repaired count. Exact first occurrence and unchanged reason cannot be
certified from those logs. No broad older-log scan or invented success history.

Full241-case inventory is ignored StockCore Temp/reports/rc_bridge_01/
complete_inventory.json and .csv. Each row contains original/final reason,
security ID, exact RC ticker, Source dated-route evidence, both last accepted
session dates, available new native reader sessions, final bridge qualification,
Source dependency, explicit currency/type, every action date/type/ratio/status
relative to the anchor, RC processed-split records, factor steps, overlap
comparisons and previous failed/not-proven status. These are temporary evidence,
not a new production registry or committed provider dump. All241 cases have a
known local rejection reason; the record does not pretend an unresolved unit or
identity relationship is safe simply because its mechanism is unknown.

### Two narrow corrections

1. An anchor older than the six-session revision-proof window can use **two
   distinct preceding compatible RC/Source bars** instead of a recent Source
   revision receipt. Existing close continuity (0.1%), common-price-multiplier
   rejection, price/volume comparisons and persistent scale guards remain.
   Only REVISION_OUTSIDE_SIX_COMPLETED_SESSIONS selects this exception; corrupt,
   held, missing or mismatched recent Source revision proof does not qualify.
   This resolves BEAG/2704, CAPS/401 and HIO/4080 (14 new rows each).
   Their old anchors are2026-10-30, Source accepted through2026-11-19.
2. A **processed RC-only split strictly before the anchor** does not require
   reconstructing a missing ancient Source event when **all three overlap bars**
   (anchor and two peers) demonstrate compatible current adjusted prices and
   reported volumes. The Source split validator still rejects unprocessed,
   revised, conflicting and newly observed splits. Any RC-only event on/after
   the anchor remains HELD, as does an uncorrected RC event. No-new-session
   cases without continuity proof remain held. The existing bounded diagnostics
   count HISTORICAL_RC_SPLIT_WITH_COMPATIBLE_CURRENT_UNITS, with up to six dates
   in an example. No split event or historical price is changed.

The20 eligible historical-split cases are ALIT/106, BRCC/359, CPOP/2858,
HAO/3107, JBDI/3205, LEXX/1290, LGHL/3271, LILA/1302, LILAK/1303,
MNDR/3340, MOD/1459, NAMI/3367, OMH/3436, PPCB/1783, SVC/2116,
SXTC/3698, TRIB/3756, TSLS/4297, WHLR/2384 and YYAI/2451.
Their relevant historical events range2021–2026 and precede the anchor;
exact dates, ratios and RC corrected flags are in each inventory row. ALIT's
processed event is2026-06-30; LGHL has2026-05-04/06-08/07-09. ARTL, DKI, FTFT
and RETO lack the required full overlap agreement; they remain held. No ticker
exception is encoded. All new bars still pass canonical PriceReader, explicit
currency/unit qualification, identity/dated route, calendar, factor and action
checks. All Source pins and the acceptance lock are rechecked during publication;
RC anchors and processed splits must also match their preflight snapshot.

### Why the other groups remain blocked

Anchor95 still lack required economic/unit continuity or contain an invalid
RC anchor; none are rewritten. A historical difference alone can now be
non-blocking where the bounded positive evidence suffices. The record is not a
claim that every unexplained difference is a proven unit conversion.

Source-action43 have explicit unresolved non-dividend action evidence, including
splits before and on/after anchors; an old date does not prove compatible basis.
Thirteen demonstrate explicit Source/RC split disagreement rather than mere
absence of an old event. Current Source action uncertainty is never waived by
the old-RC-only exception. Remaining action4 lack independent overlap proof.

Every one of the original47 adjustment-factor cases has at least one material
factor change **after** its anchor (three also contain a historical step). These
are not exclusively old dividend restrictions. Preserve the independently
recorded-positive-dividend requirement and reject unexplained new factor steps.
Two cases show persistent volume scaling. ^GSPC/4387 and ^VIX/4388 have UNKNOWN
currency and no retained qualifying cached-history currency reference. They are
indices, not an ADR conversion problem; USA membership does not prove monetary
currency or a qualified index-point unit contract. No USD/FX/sharefactor is
invented and no stale RC metadata is overwritten.

Quality9 are explicit owner/operator exclusions, including identity/action
quarantine; retained prices do not cancel that authority. DEC/657 and SHEL/3614
have no accepted Source observations for the bridge. They need owning Source
qualification, not missing-session fabrication or Yahoo fallback on a safety hold.

### Safety, performance and qualification

**23 securities /305 genuinely new Source sessions qualify offline;218 remain
HELD. Zero have been updated by this task.** Economic safety of the other218 is
not proven; all have a reproduced blocking condition. Historical first occurrence
remains uncertain for56 and earlier successful publication cannot be inferred
for the29 no-longer-listed failures. The next normal run must re-evaluate fresh
Source/RC dependencies;23 is an estimate against this retained snapshot, not a
forced target or promised next-run count.

Essential gates retained: identity, route authority, independent currency/units,
current Source dependency, valid new OHLCV/coverage, unresolved actions,
post-anchor split/factor changes, persistent scaling, exclusive acceptance lock,
append-only writer and current RC anchor/split pin. Overstrict rules narrowed:
mandatory recent revision provenance for an old compatible anchor and global
presence of an irrelevant processed historical RC split in Source. No full-history
reconciliation, Source shadow copy, metadata approval engine, new provider,
background job, database, index or timeout is introduced.

The corrections reuse the existing latest-three RC bars and Source overlap,
with **no additional SQL queries or database opens**. Read-only241 replay16.2s
including inventory preparation; maximum measured decision0.140s on warm local
reads, below the existing2-second read deadline. Initial diagnostic scripts that
shared one deadline over all241 cases timed out; per-security budgets were then
restored, matching the real boundary. No production timeout was increased.

Before/after regressions fail on the original old-anchor and old-split gates and
pass after. Existing tests retain positive/negative split, unit, currency, identity,
Source-pin, stale RC anchor, revision corruption, dividend, no-new-data, rollback /
interrupted publication and idempotence expectations. Synthetic publication adds
only new unique dates and checks byte-identical old database rows; rejected
publication preserves database bytes. Production inventory guard checks the
entire protected databases before/after. No guard disabled and no live writer
was active during tests. The focused scheduler/bridge/publication group passes
202 cases, exit0, inventory guard PASS (39.48s). A diagnostics-only addition was
then checked with96 related cases, exit0, guard PASS (34.99s); full suite NO.
Command: /usr/bin/python3 -B -m pytest -q -p no:cacheprovider, PYTHONPATH to the
two repositories, PYTHONDONTWRITEBYTECODE=1, --basetemp under StockCore Temp/tests;
targets test_price11_revisions.py, test_stockcore_price_provider.py,
test_stock_update_scheduler_cli.py, test_stock_update_service_ticker_ohlcv_execution.py
and test_stock_update_scheduler_runner.py. No StockCore source code changed.

Providers/reruns/new RC requests/production price mutations/schedule changes:0.
Historical Source/RC data and handoff receipts were inspected read-only. Existing
unrelated worktree changes are preserved. Push:NO. The guarded bridge is ready
for the next ordinary run; unresolved instruments remain isolated.


## SC-RC-YAHOO-FALLBACK-01 — bounded nonpublishing pilot, 20 November 2026

Starting RawCandle 859d35b42c5546bf93666911af7e37d03b7ea07b and
StockCore 6aa798a227eb78d34fccafeec188e48ce6660904. **No maintained source or
acceptance code changed. No permanent HELD fallback was enabled.** Existing
acquisition helpers already expose a nonpublishing seam, so no new Yahoo reader,
validation layer or production API was needed. Only this report/backlog changes.

### Exact path and limits

ScheduledPriceFactory sends only proven missing/ineligible Source identities to
the existing app stock_factory. A mapped SourceHold returns StockCoreTicker with
its original hold and never selects Yahoo. This pilot bypassed that selection
only in an ignored diagnostic script; production selection remains unchanged.
The executed factory is the real RawCandleApp._build_stock_update_service_adapters
stock_factory, not a reimplementation. The app was allocated without initializing
UI/database/application services. services.stock_update_service
fetch_history_for_date_ranges and convert_histories_to_ohlcv_rows were called
unchanged; no execute/publication callback was invoked.

Actual interpreter /usr/bin/python3, yfinance 0.2.66. history receives exactly
start/end, with effective library defaults interval=1d, auto_adjust=True,
actions=True, back_adjust/repair/prepost/keepna/rounding=False, timeout=10s,
raise_errors=False. Dates use existing plan_ticker_update: last RC date+1 through
host-local today+1 exclusive, with no overlapping price request. All 30 ranges
fit one normal chunk. No application retry or parallel worker. Existing service
pauses 0.1s after a history range, 0.25s after a successful small ticker and the
normal 500-ticker batch rule were reused; no larger batch was reached.

The normal downstream split reader fetch_splits_for_ticker(stock) was also used
unchanged. Its .splits property necessarily requests max-history in this library.
Instrumentation forwarded the exact existing PriceHistory.history calls and kept
only recent overlap/new rows from the returned frames. It neither added an
extra overlap/metadata call nor changed arguments/results. Cookies/timezone/ISIN
caches were redirected through the existing public yfinance cache-location API
to ignored StockCore Temp/cache; no credentials or pilot price dumps are committed.

**30 selected, 30 price fetch attempts, 30 successful price responses, 30 split
reads, 60 observed PriceHistory calls. Underlying HTTP counts UNKNOWN.** All 30
returned valid numeric newer OHLCV after existing normalization. Total 287 rows;
286 belong to completed dates and ^VIX additionally returns 20 November before
its daily completion. Requests ran 14:48:33–14:48:55 Helsinki time. No provider
exception/warning or application retry was observed. Two preflight script errors
(directory guard and Windows 7-digit fractional timestamp parsing) occurred
before live requests; the temporary marker prevents repeating a completed pilot.
A post-capture inventory formatting error was repaired offline from the retained
30 results, without a second request. Final inventory comparisons pass.

### Selection and per-security results

Only the 218 still-held records were considered; none of the 23 previously
qualified cases was sampled as unresolved. Target 12/8/6/4 became **14 anchor,
8 action, 6 unit, 2 quality**: quality candidates ACVA/ATKR have explicit merger
routing review and were NOT_TESTED, not replaced with guessed Yahoo identities.
Two additional anchor cases retain a 30-security live sample. All 30 have exact
active dated Yahoo routes to their existing Source security IDs and existing RC
USA tickers. The screened cases are separate from the 30 classified pilot rows.

A=YAHOO_FALLBACK_READY for this observed append, B=YAHOO_DATA_AVAILABLE_BUT_NOT_SAFE,
D=IDENTITY_OR_UNIT_UNRESOLVED. C=YAHOO_INCOMPLETE_OR_INVALID, E=NO_NEW_SESSIONS,
F=NOT_TESTED all have 0 among the selected 30; screened ACVA/ATKR are separately F.
Source dates below are the latest stored accepted observations. ADGM/AIIO/CISS
currently read HELD; all other displayed Source dates read AVAILABLE through the
native reader, while DEC/SHEL have no accepted observations. AVAILABLE does not
clear the independent bridge identity/action/unit/anchor guard.

| Ticker / Source ID | Original = retained final hold | RC last | Source last | Yahoo start (end 21 Nov exclusive) | New rows | Decision |
|---|---|---|---|---|---:|---|
| ACP/3903 | UNEXPLAINED_PRICE_OR_FACTOR_BOUNDARY |Oct30|Nov19|Oct31|14|A|
| BCAT/3937 | UNEXPLAINED_PRICE_OR_FACTOR_BOUNDARY |Nov12|Nov19|Nov13|5|A|
| EOD/4025 | UNEXPLAINED_PRICE_OR_FACTOR_BOUNDARY |Oct30|Nov19|Oct31|14|A|
| NXP/4194 | UNEXPLAINED_PRICE_OR_FACTOR_BOUNDARY |Nov13|Nov19|Nov14|4|A|
| NTCL/3407 | UNEXPLAINED_PRICE_OR_FACTOR_BOUNDARY |Nov12|Nov19|Nov13|5|B|
| SCNI/1975 | UNEXPLAINED_PRICE_OR_FACTOR_BOUNDARY |Nov13|Nov18|Nov14|4|B|
| AMDL/3915 | MATERIAL_VOLUME_BOUNDARY |Oct30|Nov18|Oct31|14|A|
| AEHR/60 | MATERIAL_VOLUME_BOUNDARY |Nov12|Nov19|Nov13|5|A|
| BCX/3938 | MATERIAL_VOLUME_BOUNDARY |Nov13|Nov19|Nov14|4|A|
| WTI/2412 | MATERIAL_VOLUME_BOUNDARY |Nov13|Nov19|Nov14|4|A|
| CCOR/3981 | INVALID_RC_ANCHOR |Oct30|Nov19|Oct31|14|A|
| EIC/4020 | INVALID_RC_ANCHOR |Oct30|Nov19|Oct31|14|A|
| AMZU/3918 | MATERIAL_VOLUME_BOUNDARY |Nov11|Nov18|Nov12|6|A|
| IEP/1105 | MATERIAL_VOLUME_BOUNDARY |Nov13|Nov19|Nov14|4|A|
| ADGM/2576 | SOURCE_ACTION_HELD |Nov6|Nov6 HELD|Nov7|9|B|
| AIIO/2597 | SOURCE_ACTION_HELD |Nov5|Nov5 HELD|Nov6|10|B|
| CISS/2832 | SOURCE_ACTION_HELD |Nov6|Nov6 HELD|Nov7|9|B|
| ARTL/203 | RC_ONLY_SPLIT_IN_SOURCE_SCOPE |Oct30|Nov18|Oct31|14|A|
| RETO/3546 | RC_ONLY_SPLIT_IN_SOURCE_SCOPE |Oct30|Nov18|Oct31|14|B|
| INM/1137 | NEW_REVISED_OR_CONFLICTING_SPLIT |Nov3|Nov18|Nov4|12|B|
| SCCO/1970 | NEW_REVISED_OR_CONFLICTING_SPLIT |Oct30|Nov19|Oct31|14|B|
| SOXX/4274 | NEW_REVISED_OR_CONFLICTING_SPLIT |Nov4|Nov19|Nov5|11|B|
| AIPI/3909 | UNEXPLAINED_NEW_ADJUSTMENT_FACTOR_STEP |Nov13|Nov18|Nov14|4|B|
| APAM/2630 | UNEXPLAINED_NEW_ADJUSTMENT_FACTOR_STEP |Nov13|Nov18|Nov14|4|B|
| ENVX/775 | UNEXPLAINED_PERSISTENT_VOLUME_SCALING |Oct30|Nov18|Oct31|14|D|
| NVO/3418 | UNEXPLAINED_PERSISTENT_VOLUME_SCALING |Oct30|Nov19|Oct31|14|D|
| ^GSPC/4387 | QUOTE_CURRENCY_CONFLICT_OR_UNPROVEN |Oct30|Nov19|Oct31|14|D|
| ^VIX/4388 | QUOTE_CURRENCY_CONFLICT_OR_UNPROVEN |Oct30|Nov19|Oct31|15|D|
| DEC/657 | SOURCE_OBSERVATIONS_MISSING |Nov6|none|Nov7|9|A|
| SHEL/3614 | SOURCE_OBSERVATIONS_MISSING |Nov6|none|Nov7|9|A|

Exact scopes, both inventory reason fields, source/RC data and rationale for each
selection are retained under StockCore Temp/reports/rc_yahoo_fallback_01/
selection.json, live-results.json, comparison.json and classification.json/.csv.
These are ignored operational evidence, not maintained provider fixtures.

### Existing publication versus safety

The real converter discards incomplete OHLC rows and casts numeric OHLC/Volume;
it does not comprehensively validate positive/finite/order/currency/units or
completed-session eligibility. The real writer inserts missing dates only, with
existing-date and unique-index protection. All 30 fetched results satisfy these
normal immediate input conditions and have newer rows. This does not mean30
complete safe workflows: it writes prices **before** downstream split sync.

Eight would insert missing split records as uncorrected, then the existing
_maybe_backfill_splits_for_ticker would delete all RC prices since 2018 before
refetching/recomputing: ADGM Nov9 ratio 1/30, AIIO Nov6 ratio 1/25, CISS Nov9
ratio1/5, RETO Nov2 ratio 1/8, INM Nov5 ratio 1/10, SCCO Nov3 ratio 1.01,
SOXX Nov5 ratio 3 and SCNI Nov19 ratio 1/4. None were published or synced here.
No existing uncorrected RC split or revised ratio on an already stored split date
was observed in this sample. Split fetch failures would normally become warnings;
a successful price response alone cannot certify split safety.

**A 15 / 134 new rows**: only observed current append readiness under the existing
Yahoo rules, with known identity/currency, no new/pending split and no demonstrated
new-range action/unit contradiction. RC/Yahoo/Source overlap was compared explicitly.
Historical High/Low revisions or varying old volume differences are not forced
through the stronger Source bridge reconciliation contract. BCAT/IEP's dividend
basis differences are corroborated by RECORDED Source cash events. ARTL's old
processed split is also in Yahoo and does not require backfill. CCOR/EIC's old
invalid High/Low bars are not repaired or certified; their positive closes/peers
show unchanged quote scale and the new valid rows can append without rewriting
those bars. DEC/SHEL lack accepted Source prices, not dated identity: cached
max-history provides overlap; SHEL's 13 November dividend explains the historical
adjusted-basis difference. Their old failed Source dividend captures predate the
RC anchor and are not silently marked resolved. No Source acceptance is changed.

**B 11**: the eight destructive split cases, NTCL's approximately 10x OHLC/inverse
volume boundary, and AIPI/APAM's HELD append-range Source dividend/factor evidence.
The latter have Yahoo cash events, but those observations are not permission to
clear Source uncertainty automatically. **D 4**: ENVX/NVO's coherent old-volume
multipliers remain unproven unit relationships (NVO is ADR); ^GSPC/^VIX have no
qualified quote/index-point currency/unit contract. No USD or FX inference from
USA classification. ^VIX also exposes the current direct path's lack of a
completed-session filter. All 287 new rows satisfy diagnostic numeric checks;
that extra observation does not alter the real publisher's acceptance rules.

### Safeguards, tests and recommendation

The pilot held existing StockCore scheduler/operation/acquisition locks and the
normal RC stock_update_operation_lock. Source active marker was IDLE, systemd
MainPID 0 (service retained its previous failed state), no second stock scheduler process; next normal host run 21 Nov 04:45 EET.
No overlapping scheduled acquisition, parallel workers or unrestricted retries.
The original production SQLite guard was enabled and strengthened to cover the
StockCore stores. RC main/WAL/SHM inventory passes unchanged; StockCore source,
forecast and NG main-file hashes match before/after, with DELETE journal mode
and no sidecars. No price/identity/Source-ledger/fundamental/forecast write,
Source acquisition, scheduler rerun, timer/configuration change or report mailing.
The normal publication and backfill callbacks were never called, even with undo.

Existing focused tests: 122 PASS, exit 0, production inventory guard PASS (35.83s),
full suite NO. Modules: stock_update_service_history_fetch,
stock_update_service_history_conversion, stock_update_service_ticker_ohlcv_execution,
stockcore_price_provider, price11_revisions, stock_update_scheduler_cli. Test command
uses /usr/bin/python3 -B -m pytest, -p no:cacheprovider, PYTHONDONTWRITEBYTECODE=1
and --basetemp inside StockCore Temp/tests. Pilot classification checks reconcile
30 outcomes, 30 newer-data inputs, A15/B11/D4, zero A with destructive backfill or
unresolved current Source action, and retain the excluded identity-review cases.
No maintained classifier framework or source change was introduced.

**Recommendation C: narrower pilot, not permanent automatic HELD fallback.**
The most defensible next subset is SOURCE_OBSERVATIONS_MISSING (DEC/SHEL), with
fresh identity/currency/action and non-destructive split conditions. Do not yet
extend all MATERIAL_VOLUME_BOUNDARY or UNEXPLAINED_PRICE_OR_FACTOR_BOUNDARY cases
from this purposive 30-case sample to the 218 population. Split/action, persistent
units, unknown currency and explicit identity/operator quarantines must remain
excluded. The reader/normalizer needs no change; the current publisher/split
ordering and destructive backfill mean a generic permanent HELD fallback cannot
be justified merely by the 30 successful fetches. No recommendation was implemented.

Result:15/30 potentially safely appendable in this observed snapshot; 0 actual
updates. Existing Yahoo acquisition was reused unchanged, and no permanent
fallback is enabled. Further production publication requires its own scoped
qualification. Commit maintained analysis only; no pilot price dump/cache/log/DB.
Push: NO.


## SC-RC-YAHOO-FALLBACK-02 — automatic HELD fallback, 20 November 2026

This explicit user decision supersedes the previous pilot's recommendation to
keep automatic HELD fallback disabled. Starting HEADs: RawCandle
0fb70e883fcd7f456d0a8cf97f882fce70d1bc49, StockCore
35ec19ed373911e82833dbea1b5ddad864c1f98e. StockCore source/configuration is unchanged.

The installed normal handoff uses --stockcore-prices and scheduled_adapters.
ScheduledPriceFactory still attempts Source first on every USA update. Qualified
Source retains its guarded append path. A proven missing/unsupported Source route
retains the old direct Yahoo path. A SourceHold / STOCKCORE_WITHHELD now returns
that same existing yahoo_factory(ticker), after closing the Source snapshot.
No wrapper/downloader, currency conversion, ticker whitelist, provider preference
or alternative writer was introduced. Unrecognized reader/schema/programming
exceptions still propagate. Existing ambiguous/unqualified identity routes,
operator quarantines, explicit Source unit quarantine, conflicting known quote
currency and RC market identity conflict remain withheld. Unknown Source quote
currency, historical price/volume compatibility, action/split parity and missing
Source observations alone are not Yahoo acceptance prerequisites.

Because the result is the real Yahoo object and no longer remains in selected
Source callbacks, the native sync_splits and maybe_backfill_splits callbacks run
unchanged for either Yahoo route. Returning to qualified Source on a later call
restores the Source callbacks automatically. OMXH and the independent legacy
missing-row recovery option are unchanged. Existing range selection, yfinance
defaults, normalization, pacing and ordinary Yahoo publication are shared.
The eight pilot split cases are not excluded for needing a full-history refresh;
all 30 pilot cases can attempt Yahoo subject to current genuine identity/unit
conflicts. BEAG/CAPS/HIO were already qualified by BRIDGE-01 and are not claimed
as remaining HELD cases merely because their names are reused in synthetic tests.

A concrete shared split-refresh defect was corrected: deletion previously
committed before acquisition, and a failed refresh could be returned as False
and then counted as an ordinary successful daily update. refetch_prices_from_yahoo
now acquires/converts first, then replaces this ticker's prices from 2018 in one
SQLite transaction. A response missing previously stored dates or incomplete
OHLC cannot erase accepted history. A SQL error or interruption rolls back the
delete and replacements. These checks apply to every full split refresh, including
the existing backfill utility, and are not HELD-specific acceptance rules.
Main's split callback propagates refresh/analysis failures as errors and leaves
split records uncorrected until successful existing divergence recomputation.
When replacement did not commit, the service also removes only this attempt's
newly inserted daily dates, avoiding a mixed split basis after failure. When
replacement committed but analysis fails, the complete replacement stays and
split flags remain pending; the ticker is failed, not reported as completed.
Price and analysis commits remain separate; no cross-database atomicity is claimed.

Existing scheduler summaries include withheld_yahoo_attempted, updated,
split_refreshed, no_new, failed and rows (prefixed price_bridge.withheld_yahoo_).
PRICE_ROUTE entries preserve the original Source reason, terminal outcome,
daily insert count, historical replacement count and actual error. A successful
DataFrame alone is never terminal success. Original Source receipts stay unchanged.
The underlying existing split reader still logs errors and returns an empty list;
this legacy limitation and provider-vintage differences are not reconciled here.
Full-history coverage checks preserve known stored dates; they do not prove that
Yahoo contains every exchange session since 2018.

Validation: 366 tests PASS, exit 0 (56.69 s), protected production SQLite inventory
unchanged. The focused group covers bridge routing and Source revision guards,
Yahoo fetch/conversion/SQLite writes, ticker/downstream/batch/service contracts,
main adapters and scheduler CLI/runner. New real SQLite tests compare both Yahoo
routes across 13 representative symbols, including all eight retained pilot split
ratios with synthetic price frames; they exercise actual split sync, replacement,
flags/idempotence, incomplete/empty/exception responses, publication failure,
interruption rollback, unrelated ticker preservation and writer-lock exclusion.
The hostile PRICE-11 qualification tests continue to exercise Source acceptance
separately; production routing tests verify the new Yahoo decision. Full suite: NO.
No provider requests or production price writes were hidden in tests.

Part H separately authorizes ONE current-HELD-only production execution after this
implementation commit. The ignored scoped invocation selects from current bridge
results, uses execute_stock_update_batch and actual app adapters under the existing
Source/scheduler locks, and performs no full scheduler or OMXH run. It records
per-ticker results under StockCore Temp/reports/rc_yahoo_fallback_02. A durable
SQLite price backup is retained in StockCore runtime/backups for this operation;
no backup/receipt/provider data belongs in Git. Runtime outcomes must be read from
the actual receipt, not inferred from the synthetic tests or the older 218 list.
Schedules, systemd units, identities and StockCore accepted data remain unchanged.
Push: NO.
