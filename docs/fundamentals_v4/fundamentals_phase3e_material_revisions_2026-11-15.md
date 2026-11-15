# Phase 3E material revisions — FLR, ONTO and FIP

**PASS: FLR SUPPORTED; ONTO SUPPORTED; FIP SUPPORTED, including 2025 Q3.** Confidence is high for the four specified values: issuer financial statements independently corroborate the candidate and the existing field definitions. No company-local exclusion or replacement candidate is needed. The existing candidate may retain these revisions unchanged, subject to separately authorized native publication and its current authority/coordination checks.

This conclusion concerns the specified revenue, debt and parent-equity revisions only. It is not an independent issuer audit of every other financial value or a new SEC/PIT approval.

## Exact operation and evidence boundary

HEAD: `da8d5007ed744b9fb323586d9bbb0334b2192bbf`.

- UPDATE: `20261114T205220Z_refresh_fundamentals_2b3fb8c77f60_snapshot_update_7cec76fc`.
- Inactive B: `snapshot_20261114T205220Z_refresh_fundamentals_2b3fb8c77f60_snapshot_update_7cec76fc_0b2c73fd`; actual status CANDIDATE_READY.
- Active OLD: `20261114T151806Z_refresh_fundamentals_cce2b9c73301_universe_reconciliation_b80ba048`.
- Universe: `2113bb9da2e5d620a8aa4de67c53f208`; financial watermark `2026-10-28`.

Read the [candidate review](fundamentals_phase3e_candidate_review_2026-11-15.md), UPDATE `RESUME1_OPERATOR_REPORT.md`, normalized receipt-bound decisions, and targeted OLD/B provider/canonical rows using SQLite URI `mode=ro`, `query_only=ON`. Relevant mapping paths are `schema/contract.py`, `schema/parent_equity.py`, `phase12d.py`, and the existing financial-selection contract. No full candidate review, FETCH, VALIDATE, BUILD, resolver apply, publication, approval or repair was repeated.

Existing local SEC submissions bytes identified exact target 10-Q accessions and filing dates. Their hashes were checked. The UPDATE's captured SEC financial-document scope is 2026 Q3, not the requested Q2 statements; its captured 8-K primary documents were therefore insufficient for independent Q2 line-item verification. Read the four specific SEC 10-Qs externally, with official earnings releases as corroboration. No documents were added to the sealed production bundle and no bulk dataset or production acquisition was run.

## OLD, candidate and selected source

All amounts below are **USD**, unscaled whole dollars in the databases. Source reportperiod is 2026-06-30 for the three Q2 cases and 2025-09-30 for FIP Q3. ARQ and MRQ agree on the targeted new field values. `fxusd=1` corroborates equal parent_equity/equityusd amounts. Canonical mapping remains direct: revenue→revenue, debt→total_debt, equity/equityusd→parent_equity/parent_equity_usd; there is no new currency or scale conversion.

| Case | Identity: company / security / provider security / CIK | OLD → B and captured ARQ/MRQ | Preserved first-public/ARQ day |
| --- | --- | --- | --- |
| FLR 2026 Q2 revenue | 871 / 872 / 195961 / 0001124198 | 666,000,000 → 4,329,000,000 | 2026-08-07 |
| ONTO 2026 Q2 total_debt | 1648 / 1658 / 198934 / 0000704532 | 0 → 1,471,731,000 | 2026-08-06 |
| FIP 2026 Q2 parent_equity and parent_equity_usd | 860 / 861 / 638863 / 0001899883 | 21,324,000 → -329,776,000 | 2026-08-10 |
| FIP 2025 Q3, same two fields | Same FIP owner | 202,651,000 → 181,059,000 | 2025-10-31 |

These are the same fiscal identities in OLD and B, not quarter relabels. MRQ dates use reportperiod; they do not replace ARQ publication-date authority. Provider lastupdated advances to 2026-11-07 for FLR Q2, 2026-11-10 for ONTO Q2 and 2026-11-08 for FIP equity. OLD's stored provider payload already contains each OLD value: the discrepancy was not introduced by changing the current canonical mapping. OLD records lack the new complete capture envelope, so precise historical upstream extraction causes cannot be reconstructed merely from their stored values.

### Selected ARQ observation IDs and content hashes

The task's “observation hash” is the provider observation ID, distinct from the normalized content hash and HTTP response hash.

| Case | Verified observation ID | Provider content hash |
| --- | --- | --- |
| FLR Q2 | `0667a37687376de6f329c3c40a5441b4f42bbf7f5ca6a9ead2e31797ae49ea95` | `731e49ce10ae487922b44b67a1e5a33a4bb9dd088f59604d7d63d712e9734c01` |
| ONTO Q2 | `5b437e4e46c6754fae1d541b1949c37adf8e44e74557eed5cb11343fd61d31c3` | `27fc40c41d50780b9bdf13ff0ff00901f80d725230d5f7566df0b00f01f5c0bb` |
| FIP Q2 | `dd282ad76717b63abbc68ba7da0552a267323497348423f7e4059c2c2a18c80f` | `d9ed655888e0f06c4db0d0148bf9a9489609f56db51c2bd96cccffa060c443d1` |
| FIP Q3 2025 | `f03db5c1e19c511898e0649df68543d8777e871ab7861e20c13375e021eef964` | `fc82b101799ab86c109b305b5a55cca9c9b3aca8b6fba913b342815a8ec6fcc2` |

**FIP transcription discrepancy:** the task supplies a 62-character ID ending `...4059c2c18c80f`. The verified 64-character ID ends `...4059c2c2a18c80f` and agrees with the earlier report, provider record and field provenance. This is a missing `2a` in the task text, not evidence of candidate corruption.

The immutable source is `fetch_7cec76fc51ef49d795c209637ef45b14`. Its seal binds manifest SHA-256 `044f7e8ac7a6f9b7d7f83a33a5f5f07ff3bdbcd38aa8d258e911c71cd0d6ed34`. Verified sealed plan/index hashes, six selected checkpoint hashes, body/capture hashes and sizes, and exact captured raw payload equality with B provider payloads. Each checkpoint remains COMPLETE_VERIFIED:

| Slot | Owner/dimension | Original response SHA-256 |
| --- | --- | --- |
| 001444 | FLR ARQ | `84f6e9f334b47fe34428476e97a45c5f90b1d477e4905ef18bf51a21087c6407` |
| 001445 | FLR MRQ | `1c135ffec6fffa8e1c34d44bdb464a0a4b35b3073e57d304b648b1c8e2efd80b` |
| 002680 | ONTO ARQ | `8b36223be90ff14a7fb1bc7f73199ed29c014dac5a533c14d80999ef51f73221` |
| 002681 | ONTO MRQ | `879a08fc00ea406c08359e3b2d658c09945febf96efdeeaba4a653e626727a90` |
| 001428 | FIP ARQ, both periods | `5a006f8f11c9c9e06932ac6b81257d6d6b59b0f28762e667dbb04fc42cbcfae1` |
| 001429 | FIP MRQ, both periods | `88c7a65ff717e7456a98b16379d654c5091f602fa27363e61282b07dd6e6f367` |

ARQ acquisitions occurred 2026-11-14 at 21:11:14.295821Z (FLR), 21:27:03.821082Z (ONTO), 21:11:02.620764Z (FIP). This proves capture provenance; the following issuer checks independently establish economic support.

## FLR 2026 Q2 — SUPPORTED

**Verified issuer evidence:** Fluor's 10-Q, accession 0001124198-26-000071, filed 2026-08-07, statement of operations p.3: revenue **4,329 million USD** for the three months ended 2026-06-30; six-month revenue is **7,991 million**. Thus 4,329,000,000 is standalone quarterly revenue, not YTD. The original quarter filing already supports it; no later issuer restatement, acquisition, scale change or fiscal relabel is needed to establish this value. The official same-day earnings release corroborates approximately $4.3 billion. [SEC 10-Q](https://www.sec.gov/Archives/edgar/data/1124198/000112419826000071/flr-20260630.htm), [issuer release](https://investor.fluor.com/news/news-details/2026/Fluor-Reports-Second-Quarter-2026-Results/default.aspx).

**Interpretation:** the +550% is a correction relative to stored provider OLD, not evidence of 550% business growth. No issuer support for 666 million as consolidated Q2 revenue was found. The exact upstream cause of that OLD figure remains unproven; do not assert a specific double-subtraction algorithm without evidence. Native VALIDATE detected an ARQ Q2 effective revision and admitted it, not a HOLD. High confidence; material revenue/base-margin impact; B may retain the revision. Next action: no exclusion.

## ONTO 2026 Q2 — SUPPORTED

**Verified issuer evidence:** Onto's 10-Q, accession 0001193125-26-338401, filed 2026-08-06, June 30 balance sheet and Note 7: 2031 senior convertible notes were issued on **2026-05-21**. Principal **$1,500,000,000** less unamortized issuance costs **$28,269,000** equals carrying debt **$1,471,731,000**. Total liabilities are **$1,776,384,000**, a different amount. The notes have no regular coupon but remain contractual convertible debt, with effective interest accounting. [SEC 10-Q, balance sheet and Note 7](https://www.sec.gov/Archives/edgar/data/704532/000119312526338401/onto-20260630.htm).

**Interpretation:** B's debtc=0 plus debtnc=1,471,731,000 matches recognized note debt. It is not total liabilities, a lease-liability substitution, a YTD flow or a thousands/dollars error. OLD zero does not represent June 30 recognized debt; the comparative pre-issuance balance had none. The accepted native field maps provider debt directly, so preserve net carrying value rather than silently substituting face value. This is a provider correction to previously reported issuer debt, not debt newly issued in November. Native VALIDATE detected both ARQ/MRQ Q2 changes and admitted them. High confidence; material leverage/valuation impact; B may retain the revision. Next action: no exclusion.

## FIP equity — SUPPORTED in both periods

**2026 Q2 verified evidence:** 10-Q accession 0001899883-26-000036, filed 2026-08-10, balance sheet pp.5–6, USD thousands: parent stockholders' equity **(329,776)**, NCI equity **(188,947)**, total equity **(518,723)** at June 30. Components reconcile: 1,182 + 553,590 − 754,009 − 130,539 = −329,776. The OLD **21,324** is explicitly the **2025-12-31 comparative parent-equity** value, not June 30 equity. Redeemable preferred interests are presented separately, not folded into ordinary parent equity. [SEC Q2 10-Q](https://www.sec.gov/Archives/edgar/data/1899883/000189988326000036/fip-20260630.htm).

**2025 Q3 additional verified evidence:** 10-Q accession 0001899883-25-000054, filed 2025-10-31, balance sheet pp.5–6: September 30 parent equity **181,059**, NCI **(160,986)**, total equity **20,073**, all USD thousands. Components: 1,163 + 674,797 − 438,640 − 56,261 = 181,059. OLD **202,651** is the **2024-12-31 comparative parent-equity** figure. [SEC Q3 2025 10-Q](https://www.sec.gov/Archives/edgar/data/1899883/000189988325000054/fip-20250930.htm).

**Interpretation:** both revisions correct stale comparative-period parent values to the stated balance-sheet date. The negative sign is issuer-supported; parent equity must not be replaced with consolidated total equity or a value including NCI. Native mapping remains DIRECT equity/equityusd under PARENT_EQUITY_ACCEPTED_ARQ_V1. There is no evidence of an issuer restatement needed to justify these values; both were present in original period filings. ARQ and MRQ corroborate equity, although other MRQ restatement fields are outside this targeted audit.

Native VALIDATE admitted FIP as HISTORICAL_REVISION, with its effective-key detail highlighting an MRQ 2025 Q3 income change; parent-equity-only ARQ changes are absent from that normalized effective-change list and the legacy canonical impact counter. They are, however, preserved in raw captures and exact parent-equity provenance. This reporting limitation does not invalidate these independently supported values. High confidence; material book-equity/P/B significance, including sign change; no ownership/P/B continuation is authorized. B may retain both equity revisions. Next action: no exclusion or manual repair.

## Publication isolation and remaining action

No tested revision is UNSUPPORTED or INCONCLUSIVE. **Companies requiring local exclusion: none. Candidate publishable unchanged: YES for these material revisions under the existing publication contract.** Keep all 1,301 admitted owners and 706 local HOLD owners; no rebuild or new validation is required by these findings. This audit supplies no publication grant.

The existing owner-local exclusion and exact OLD carry-forward mechanisms remain the appropriate boundary if contradictory evidence is found later. Such a separate correction must create and verify one coherent native candidate; it must not patch B or activate per-company generations. Nothing found here requires invoking that path or withholding the unrelated 1,298 peers.

Active generation, watermark, queue/decisions, source bundle, scheduler configuration and candidate remain unchanged. Fundamentals automatic refresh remains HOLD; normal nightly jobs were not changed or stopped. Existing INM quarantine, baseline/review rules, 12 representative choices, companion semantics, historical KRSA/PSQL/QVCG retention, original dates and unresolved SEC/PIT restrictions remain as accepted. The unresolved 115 company scopes / 134 quarterly timestamp cases are not new global prerequisites.

**Remaining blockers from this investigation: none.** Future publication still requires separate exact-candidate operator authorization and the existing fresh source-age, OLD/universe/code/review/dependency, integrity, journal and writer/window checks. Ownership remains disabled by this UPDATE's ownership_intent=False and scheduler HOLD remains in force.

**One recommended next action:** obtain separate authorization for native publication of the existing exact B, with ownership disabled and no re-FETCH/VALIDATE/BUILD. No source changes, approval/finalization, candidate edits, publication, activation, watermark move, commit or push were performed. Only this report was written.
