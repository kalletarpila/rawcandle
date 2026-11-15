# Phase 3E candidate review — 2026-11-15

**READY** for a separately authorized native publication. The coherent inactive candidate includes supported incoming changes and retained OLD financial data for local HOLDs. No demonstrated shared publication blocker or local-to-global HOLD escalation was found. This is a read-only audit, not an authorization or publication. Missing SEC timestamps remain missing; READY does not mean all financial periods have verified SEC/PIT timestamps.

## Authority and method

Starting and finishing HEAD: `da8d5007ed744b9fb323586d9bbb0334b2192bbf`.

| Binding | Verified identity |
| --- | --- |
| UPDATE | `20261114T205220Z_refresh_fundamentals_2b3fb8c77f60_snapshot_update_7cec76fc` |
| Validation | `local_0b2c73fd0d0448608b6428d51131936b` |
| Candidate B | `snapshot_20261114T205220Z_refresh_fundamentals_2b3fb8c77f60_snapshot_update_7cec76fc_0b2c73fd` — CANDIDATE_READY |
| Active OLD | `20261114T151806Z_refresh_fundamentals_cce2b9c73301_universe_reconciliation_b80ba048` |
| Installed universe | `2113bb9da2e5d620a8aa4de67c53f208`; approved 12 representative selections remain bound |
| Active watermark | `2026-10-28` |

Read the UPDATE's `RESUME1_OPERATOR_REPORT.md`, native receipt/build/result reports, accepted [SIMPLIFY-03](fundamentals_simplify03_validation_evidence_2026-11-14.md), [SIMPLIFY-02](fundamentals_simplify02_publication_rollback_2026-11-14.md), and immediate publication/date/locality kernels. Decoded the actual normalized decisions through `_read_decisions`, verified their receipt-bound SHA-256, and used SQLite `mode=ro` connections with `query_only=ON` for reconciliation. No acquisition, financial validation/build, resolver apply, publication/recovery entry point, writer lease or test suite was executed. No new large evidence copies were created.

B's final manifest equals the receipt and prepared manifest. Fresh SHA-256 checks match all three roles: provider `eecad9e234f06ca82eb622dad8c8182087906464f4bee103493680056e9fa5c2`, canonical `6b3100c43b1f1130efdd7e54b26150a4a18f5d251f45de9e9eb0b0d7cc0b5ad1`, analysis `1c14a2b0392bffd8e3e4884e0866ba4d72257d6f910833b40ad05571be3a8c04`. Native quick checks, canonical foreign keys/identity invariants and analysis package checks had passed at BUILD; identical verified bytes preserve those results. Fresh OLD role/pointer hashes match receipt authority. Code, financial review binding, universe and dependency identities still match. Original acquisition seal/header hashes and complete source-tree file identities match the previous verified acquisition; no re-download or reseal.

## What the 1,301 safe decisions count

The number counts **ticker-level replacement decisions**, one financial owner each: 1,301 distinct companies, disjoint from 706 held owners. All are labeled HISTORICAL_REVISION because native raw-payload value-revision classification can override a more specific new-quarter label. It is not a count of new quarters, individual revised financial values, or SEC-verified companies.

| Measurement | Actual result |
| --- | ---: |
| Declared affected company/fiscal-period keys | 1,766 |
| Native added ARQ/MRQ source keys | 2,446: ARQ 1,216; MRQ 1,230 |
| Native changed effective source keys | 570 |
| Native metadata-only source keys | 1,234 |
| Native removed source keys | 0 |
| Incoming complete source observations for safe owners | 97,254; both dimensions COMPLETE for all 1,301 owners |
| Latest fiscal quarter advanced | 1,214 owners |
| Canonical added quarters | 1,215 |
| Native canonical changed quarters | 47; includes 9 availability-date changes |
| Direct SQL: existing quarters with numeric financial changes | 44 |
| Direct SQL: any financial/date semantic change | 49 existing quarters |
| Existing canonical first-public dates preserved | 90,141; changed dates 0 |

The 47 versus 49 difference is explained, not hidden: the native impact projection omits parent_equity/parent_equity_usd. FIP (company 860), 2025 Q3 and 2026 Q2, changes those fields only. Direct SQL finds 44 numeric-change quarters including these two; financial/date union is 49. All occur within safe owners. Native impact was reproduced read-only and remains exactly 47.

There are 1,215 owners with canonical financial/date additions or changes. The remaining 86 safe decisions concern payload/provenance/history replacement without canonical financial/date changes, not lost incoming quarters. Among these 86, native source-history labels are 10 “No source-history action”, 47 “Carry forward retained history”, 29 “Retain outside source window”. ABOS (16) and AEYE (69), for example, retain financial counts while all 51 and 81 consumed nonretained provider origins respectively change. Provider origin/run/provenance comparison confirms replacement effects across **all 1,301** safe owners.

Physical provider observations increase 192,986 → 195,344. There are 90,377 new observation IDs and 88,019 removed IDs from replacement; 88 legacy versions are explicitly collapsed by native policy. On effective natural keys: 2,446 additions, 87,931 content-hash revisions, zero removals. Most raw revisions include provider ratios/market fields outside canonical financial values; they must not be confused with 570 normalized effective changes. OLD retains original observations and the acquisition bundle retains source evidence.

Material observed revisions warrant operator attention, without inventing a magnitude gate:

| Owner / fiscal period | Field | OLD → B | Evidence |
| --- | --- | --- | --- |
| FLR 871 / 2026 Q2 | revenue | 666,000,000 → 4,329,000,000 (+550%) | Selected ARQ observation `0667a37687376de6f329c3c40a5441b4f42bbf7f5ca6a9ead2e31797ae49ea95`; raw revenue matches; date 2026-08-07 preserved |
| ONTO 1648 / 2026 Q2 | total_debt | 0 → 1,471,731,000 | ARQ `5b437e4e46c6754fae1d541b1949c37adf8e44e74557eed5cb11343fd61d31c3`; raw debt matches; date 2026-08-06 preserved |
| FIP 860 / 2026 Q2 | parent_equity, parent_equity_usd | 21,324,000 → -329,776,000 | ARQ `dd282ad76717b63abbc68ba7da0552a267323497348423f7e4059c2c2a18c80f`; raw equity/equityusd and PARENT_EQUITY_ACCEPTED_ARQ_V1 provenance match |

These are source-bound accepted revisions, not independent confirmation of issuer economics. Size alone does not demonstrate a failed native gate. No new financial threshold or HOLD was imposed.

## The 706 HOLDs: units, overlap and OLD isolation

706 is a partition of one whole-incoming-history decision per ticker/financial owner: **706 distinct owners**, not a sum of every underlying issue. Every persisted queue item is OPEN. Baseline 171 and other review 535 partition the total; INM's acquisition quarantine overlaps baseline and is not a 707th case.

| Native category | Owners |
| --- | ---: |
| FROZEN_HISTORICAL_PROVIDER_CONFLICT | 434 |
| LOCAL_BASELINE_INTEGRITY_HOLD | 171 |
| TRUE_SOURCE_REMOVAL | 30 |
| SOURCE_HISTORY_REVIEW_REQUIRED | 20 |
| PROVIDER_ANOMALY_SUSPECTED | 16 |
| SOURCE_PAYLOAD_CAPTURE_UNVERIFIED | 12 |
| REVIEW_REQUIRED_FISCAL_IDENTITY_REVISION | 11 |
| SOURCE_PAYLOAD_KEY_REGRESSION | 6 |
| AMBIGUOUS_SOURCE_REMOVAL | 5 |
| ACCOUNTING_BOUNDARY_REVIEW_STALE | 1 |
| **Total** | **706** |

Queue first-seen history separates 638 existing items (171 baseline + 467 other reviews) from 68 first seen in this validation. There were 69 historical-provider conflict observation audit events, including an existing-item observation; audit event count is not new-HOLD count. “SEC publication date unresolved” is not an additional whole-company category here: it is the narrower authority exclusion described below and overlaps these sets.

Every listed category follows the same proved financial boundary: positive identity/locality → exclusion of the owner's entire incoming financial replacement → OLD provider/canonical carry-forward → safe peers continue. Baseline carry-forward preserves accepted but incomplete OLD provenance; it does not repair or certify it. The native proof covers all 706. Direct SQL finds zero held financial/date differences and zero effective provider content/identity differences; their 23,299 OLD canonical quarters remain. Including retention-only owners, native carry-forward covers 796 companies / 25,760 quarters.

## SEC authority: source scopes are not quarterly financial decisions

Acquisition scopes remain 1,793 = 1,678 COMPLETED + 115 SOURCE_UNRESOLVED, with no pending work. Source-to-owner mapping is:

| SEC acquisition outcome | Safe owner | Held owner | Other, no incoming decision | Total |
| --- | ---: | ---: | ---: | ---: |
| COMPLETED | 1,179 | 497 | 2 | 1,678 |
| SOURCE_UNRESOLVED | 43 | 70 | 2 | 115 |

Quarter enrichment is 1,247 = 1,215 new + 32 existing retries. Results: VERIFIED 1,113; AMBIGUOUS 51; NOT_FOUND 58; UNRESOLVED 25. The 134 nonverified cases span 132 owners: 102 new quarters (48 ambiguous, 39 not found, 15 unresolved) and 32 retries. Of all 134, 110 belong to safe owners, 20 to held owners and 4 to other owners. The four other retries are BMRA 343 / 2027 Q1, GGG 943 / 2026 Q3, NEE 1524 / 2026 Q3 and TXN 2233 / 2026 Q3. This retry enrichment does not grant incoming financial replacement authority.

Among the 102 unresolved new quarters, 39 map to SOURCE_UNRESOLVED acquisition scopes; the other 63 map to completed scopes whose documents did not resolve unique quarterly authority. Thus neither completed acquisition nor the 115 count predicts quarterly authority.

**Two different contracts must stay distinct.** `publication_dates.py` binds canonical financial values and day-level availability to a valid selected ARQ observation; it disqualifies an invalid winning publication-date observation as a whole. `result_publication.py:pit_result_side` additionally requires VERIFIED SEC/result authority and a timestamp for a PRE_RESULT/POST_RESULT claim. The accepted Phase 2 contract explicitly retains unresolved/PARTIAL SEC treatment; it does not require every SEC timestamp before canonical financial publication. Candidate RV evidence explicitly uses CURRENTLY_REVISED_NOT_PIT semantics.

Direct provenance queries bind **all 1,215** new quarters to their selected same-company ARQ observation, valid date ≥ period end, and matching canonical availability/first-public day: zero unsupported dates. Existing 90,141 first-public dates are unchanged. Across candidate authority rows, zero nonverified rows have an accepted timestamp or selected evidence; zero VERIFIED rows have missing/mismatched selected timestamp/evidence identity. Consequently the 102 new nonverified quarters are present as supported Sharadar financial records, but their **SEC/PIT authority remains held at period level**, NULL. They are not 102 whole-company financial HOLDs, and the 1,301 count must not be advertised as universal SEC/PIT verification.

Positive example: AAOI 4 / 2026 Q3 is added with revenue 269,875,000, Sharadar day 2026-11-05 and VERIFIED SEC timestamp 2026-11-05T21:10:28Z. Negative authority examples: ABBV 10 / 2026 Q3 is AMBIGUOUS, AES 66 / 2026 Q3 NOT_FOUND, ALKS 108 / 2026 Q3 UNRESOLVED; no accepted SEC timestamp is supplied. `pit_result_side` returns no classification for such authority. No mandatory native date gate was bypassed, and no unsupported accepted publication date was found. Requiring every SEC case to be VERIFIED before publishing safe peers would introduce a new global rule.

## Actual content examples and preservation

| Owner | OLD → B | Incoming exclusion / positive inclusion |
| --- | --- | --- |
| INM 1133, security 1137 | 25 canonical quarters unchanged; ARQ 28 / MRQ 29 physical observations unchanged | Both rejected acquisition slots carry no financial/deletion authority; baseline also retained |
| AA 2 | 42 quarters unchanged, latest 2026 Q2 | Incoming ARQ 2026-10-29 / reportperiod 2026-09-30 and MRQ 2026-09-30 are not admitted; 2026 Q3 absent |
| ABAT 9 | 40 quarters unchanged, latest 2026 Q4; ARQ 42 / MRQ 41 unchanged | Baseline HOLD; existing ambiguous SEC authority stays NULL |
| SUPN 2104, security 2114 | 41 quarters unchanged, latest 2026 Q2; 41/41 provider rows unchanged | Ambiguous removal does not delete history or admit incoming history |
| AAOI 4 | 41 → 42 quarters | Supported 2026 Q3 included despite unrelated HOLDs |
| KRSA 627, security 2558 | 32 → 32 quarters | Historical retention, no refresh admission |
| PSQL 2546, security 2559 | 2 → 2 quarters | Historical retention, no refresh admission |
| QVCG 2547, security 2560 | 40 → 40 quarters | Historical retention, no refresh admission |

Canonical rows reconcile 90,141 → 91,356: +1,215, zero removed, zero first-public-day changes, no financial/date differences outside safe owners. The 540 other physical company identities outside the 2,007 decision owners must not be mislabeled NO_CHANGE validations: native NO_CHANGE decisions are zero; those identities have no incoming replacement decision. Candidate retains 2,547 company identities and 2,560 security identities.

The hash-bound native analysis-retention proof preserves 103 companies and 2,426 rows in each of five historical result/endpoint tables. Bounded SQL confirms KRSA/PSQL/QVCG respectively retain 32/2/40 rows in each of diagnostic, delta, lifecycle, score and valuation tables. The main analysis package was built exactly once and passed coherence checks. Current derived peer/valuation outputs may legitimately recompute from carried OLD fundamentals and updated peers; whole-company incoming HOLD does not freeze every downstream market/peer-derived result.

All 12 financial representative choices and companion retention proofs remain bound. For example, company 969 owns GOOG security 972 and GOOGL security 973; company 886 owns FOX 887 and FOXA 888. Selection authorizes one financial owner and keeps companion identities; it does not copy one security's price/shares/P/B authority to another. Exact identity mapping and native companion row fingerprints are preserved. No ownership/P/B continuation was run or authorized by this audit; previous native BUILD's review-observation creation is not an ownership publication.

## Publication path and current conditions

Read-only trace: `refresh_update.validate_snapshot` creates disjoint safe/held/global partitions; `build_candidate` applies only safe histories and verifies held/retained/companion preservation. `_publish_candidate` requires CANDIDATE_READY, nonempty safe and **zero global decisions**, not zero local HOLDs or zero SEC ambiguities. It rechecks receipt/source/code/OLD/review/dependency authority, verifies exact B role bytes, requires `SnapshotEnvironment.publication_authority`, and retains immutable OLD through `_verified_backups(...retain_old=True)`.

`publication_journal.activate_prepared_generation` records intent and calls `generations.activate_generation` with the expected OLD ID. One atomic/fsynced manifest replacement selects all three financial roles. Native postflight rechecks financial lineage, held/history/companion preservation and analysis coherence; failure recovery uses retained OLD and refuses unrelated generation drift. No per-company activation architecture is involved. `_finalize_reviews` matches existing approved evidence after a verified commit; it does not approve open items. `SnapshotWorkflow._ownership` returns DISABLED for this request's ownership_intent=False despite the global ownership default being true.

At operational check 2026-11-15T08:49:53Z (10:49 Helsinki), request age was 11.96 hours within the original 168-hour contract. Market/taxonomy identities and financial queue/code bindings matched. Journal was COMPLETED, no recovery obligation. Scheduler status was not running; automatic Fundamentals remains HOLD (`fundamentals_refresh_preview_enabled=false`), route SNAPSHOT_V1, run time 04:30 Europe/Helsinki. No audit writer lease was acquired, so future publication must perform its ordinary live lock/window check. Candidate occupies 2,781,873,694 logical bytes including manifest; retained active OLD and recovery generation remain in place. About 500 GiB free disk; no optimization or cleanup.

There is no current publication grant. The existing request still has publication_intent=False and ownership_intent=False; audit READY does not change either. A future separately authorized native call must confirm this exact UPDATE/B/receipt and current OLD/universe, create the native exact grant, recheck source age/integrity and all authority/coordination gates, and retain ownership_intent=False. Ordinary missing future operator authorization is not a demonstrated financial safety failure or reason to resolve all local cases first.

**Shared publication blockers: none demonstrated. Local HOLD isolation: PASS. Safe peer inclusion: PASS. Accepted OLD preservation: PASS. Unexpected deletions/differences: none demonstrated.** The native impact summary's omission of two FIP parent-equity-only changes is a reporting limitation, explicitly reconciled above, not role corruption or a lost change. No correction is required to publish under the accepted financial/date contract.

Smallest next action: review the highlighted material source-bound revisions, then obtain separate exact-candidate publication authorization and use the existing native publish path with ownership disabled and scheduler HOLD preserved. Do not rerun acquisition/VALIDATE/BUILD or require clearing the 706/115/134 local backlogs.

Only this Markdown report was written. Candidate/active/source/review/scheduler data and product source were not changed. No publication, watermark movement, approval/finalization, commit or push.
