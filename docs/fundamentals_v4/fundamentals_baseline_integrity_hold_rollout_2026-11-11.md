# Fundamentals baseline-integrity hold rollout — 2026-11-11

**STOP: shared Full Workflow progress serialization defect. Fresh Preview passed; live Test was interrupted at Preview binding; Production was not entered. No implementation commit or push.**

## Availability decision and strict boundaries

This task explicitly changes publication availability for this personal research system. An isolated historical provider-provenance defect may remain unresolved while independent safe companies publish. Its count does not make the defect global. A verified, active immutable canonical generation supplies carry-forward authority for the already accepted financial state; it does not supply authority to accept incoming evidence.

`LOCAL_BASELINE_INTEGRITY_HOLD` excludes the entire ticker from provider replacement. It preserves provider observations, financial values, fiscal identities, publication/source dates, parent equity, and provenance semantics. Missing references remain missing. No provider observations are reconstructed. Physical row identifiers may change during the normal full canonical rebuild; semantic authority fingerprints exclude only those identifiers and write timestamps. Derived TTM and analysis are rebuilt from the preserved financials.

The implementation requires unique company/security/provider mappings, a verified active generation and matching role hashes, valid canonical financial rows, deterministic disjoint safe/held sets, and no shared failure. Unsafe journal/recovery state, invalid canonical state, identity collisions, cross-company provenance, shared source/schema failures, or any failure to preserve held economics remain blocking. New source capture and acceptance requirements, existing approval eligibility, historical freeze, WFRD accounting-boundary rules, and P/B ownership policy remain strict.

## Fresh starting state

Source HEAD was `a9e314f2`; recovery fix `9ed344e397fde8912eba5b0ebf38f285e7d4751d` was already committed and retained. The reviewed global/local and preserved-history implementation was reapplied from the existing patch with SHA-256 `e6d1f1c280e966f836d6febc162195d2d0c35ccbd83385a2b9f6134a309fc75d`, then reconciled with generic isolation and baseline carry-forward.

Latest starting scheduler receipt: `stock_update_scheduler_summary_20261111T044713Z.json`. Latest starting workflow: `20261111T072655Z_refresh_fundamentals_d00eb7239fed_full_workflow_d07cf1a4`; Preview child `20261111T072655Z_refresh_fundamentals_8d7ad5f72900`. That deployed workflow stopped at Preview: 1,170 safe changes, 406 local holds and 19 globals; Test and Production had not run. Its review population was 425. The incoming evaluation additionally contained 61 no-change and 1,222 outside-universe cases.

Starting immutable generation: `current_rebuild_2a684ef130c6a540de4adc560ab171ad`. Watermark: `2026-10-28`. The completed controlled-rebuild journal had passed postflight and required no recovery. Starting queue: 406 unresolved, six resolved, 1,273 audit entries. P/B queue: ten published, three superseded, none unresolved. WFRD accounting boundary remained approved.

The seven protected starting files (provider, canonical, analysis, manifest, journal, review queue and scheduler config) were hashed with sizes before changes and checked unchanged after qualification and the actual UI/CSV check. Fresh live preflight repeats those checks under native scheduler and production locks and verifies the UI operation lock before the native workflow owns it. Runtime manifests, generated databases, journals, queue files, scheduler config, evidence and unrelated OHLCV files are excluded from the source commit.

## Population and locality

The previous investigation's 17 missing-observation cases were only the current-review subset. A full canonical rebuild also touches companies outside source discovery. The new read-only scan of the complete active canonical domain identifies 171 degraded baseline tickers, all with known mappings; WFRD is absent from this population. Those outside discovery or pending review are explicitly included in reevaluation, rather than silently rebuilding their lineage.

The prelive diagnostic replay partitions the existing incoming evidence into 1,170 effective safe changes, 408 ordinary local holds, 171 baseline-integrity local holds, and zero globals. This is diagnostic evidence, not live authorization; the fresh native Preview is authoritative for execution.

Locality proof binds the incoming review evidence, exact identity, active generation evidence, accepted baseline authority, and exclusion/healthy-peer guard. Generic isolation supports novel review shapes without a ticker/reason allowlist. Explicit shared failures and cross-ticker identities are checked before locality. Safe-only paths also validate generation and recovery state. Provenance defects discovered in otherwise safe or no-change cases promote the whole ticker to review. A pending degraded hold remains pending while its accepted baseline is still degraded, even if an incoming response improves.

## Native implementation

- `baseline_carry_forward.py` discovers absent/stale historical pointers, verifies immutable generation authority, validates canonical rows, snapshots held financial/provenance rows, and restores those rows only into the inactive rebuild candidate.
- `review_locality.py` proves whole-ticker isolation, binds durable evidence and partitions safe, ordinary-held, baseline-held and global cases. It independently compares held provider/canonical authority and verifies exact provider replacement sets.
- Native Preview, copy Test, fresh Production revalidation and Production use the same partition semantics. Test and Production restore held canonical state during the normal full rebuild, before derived calculations. Production verifies held authority both before and after enrichment, before publication.
- Journal scope binds the safe replacement set, each hold population, globals, partition fingerprint and Preview/Test IDs. Existing immutable-generation activation, rollback and startup recovery remain in force.
- Baseline holds persist through the existing review-context mechanism with reason, generation, authority fingerprint, missing/stale references and separate-repair guidance. They remain unresolved, visible and ineligible for financial approval.
- Preserved-history presentation hides only pure passive conflicts. Mixed/actionable rows and baseline holds remain visible. Hidden evidence can be loaded explicitly. The dedicated CSV route uses a read-only service and sends an attachment with `no-store` and `nosniff` headers. No new database schema or persistence store is added.

## Targeted qualification

The selected successful final batches contain 589 distinct passing test cases (overlapping batches are not summed as unique cases):

| Batch | Passed | Failures/errors |
| --- | ---: | ---: |
| Native Preview / copy Test / Production / Full Workflow | 144 | 0 |
| WFRD accounting boundary and P/B parity | 175 | 0 |
| P/B ownership publication and operational presentation | 83 | 0 |
| Baseline semantics, historical freeze, source payload, locality and UI/CSV | 140 | 0 |
| Baseline, native production parity, recovery and generations | 67 | 0 |
| Final stale-pointer, safe-only recovery, frozen-lineage and outside-discovery edges | 4 | 0 |

A focused minimal recovery qualification also passed. The full repository suite was not run. Development fixture failures were corrected and the affected modules rerun to passing receipts; they are retained in temporary evidence rather than represented as final gates. The product's explicit cross-ticker source-failure marker was corrected before final qualification so generic locality cannot mask a foreign source response.

## Disposable acceptance

| Scenario | Result |
| --- | --- |
| A: safe peer plus one degraded baseline | Native publication passes; held economics/provider remain exact |
| B: safe peer plus multiple degraded baselines | Native publication with 17 holds passes; 100-hold partition stress passes |
| C: ordinary and baseline holds together | Native safe publication passes; both hold kinds remain excluded |
| D: invalid canonical / immutable manifest | Stops globally |
| E: shared schema, identity, overlap and cross-source defects | Stops globally |
| F: failure after publication boundary | Native rollback proves complete OLD state |
| G: interrupted publication and retry | Native recovery restores OLD and requires fresh retry |
| H: P/B after financial publication | Consumes active published financial generation; combined fixture has no eligible auto candidates; separate native P/B publication test publishes its eligible case |
| I: UI / preserved evidence / CSV | Pure hidden, mixed and baseline visible, N/M and read-only CSV pass |

The disposable repair fixture separately repairs its accepted baseline through reviewed fixture setup and then exercises ordinary reevaluation; the runtime implementation does not repair provenance.

## Actual UI before the live run

The existing local UI process was restarted with its original command under native operation/production/scheduler locks while the journal was completed and healthy. HTTP root returned 200. The actual `/fundamentals/admin/preserved-history.csv` route returned `text/csv`, attachment, `no-store` and `nosniff`. Fresh N=392, M=392; CSV rows=392. All seven protected runtime files remained unchanged by this verification.

The restarted UI subsequently retained approximately 38 GiB of read-only view data. During live Preview, while the external native workflow owned the kernel locks and the publication journal was still completed/healthy, the UI server was suspended to free that memory. Its original command was saved for restart after a healthy terminal workflow state. The financial workflow runs in a different process and continued under its original locks. Its guarded restart and the limits of post-STOP candidate acceptance are recorded below.

## Live execution and post-publication verification

One native Full Workflow was started at 2026-11-11T12:21:46Z under native scheduler/production locks. Parent: `20261111T122146Z_refresh_fundamentals_d00eb7239fed_full_workflow_20956a43`. Fresh Preview: `20261111T122146Z_refresh_fundamentals_8d7ad5f72900`, completed at 13:24:22Z. Its native `future_test_authorized` was true.

The actual fresh partition matched the diagnostic counts: **1,170 safe replacements, 408 ordinary local holds, 171 baseline-integrity holds, zero financial-data globals**. Partition fingerprint: `369650513cc7daea88598567de9de5f0d7b1586691b5e10dd6eb9acb8170a8d7`. Before native Test, a read-only audit bound exact OLD provider/canonical authority fingerprints for all 579 held tickers and saved the exact disjoint safe set. Test child `20261111T133156Z_refresh_fundamentals_fa765ab81d91_test` entered Preview binding; it did not complete qualification. Production was not entered.

### Positive shared runtime defect and operator STOP

`refresh_operational_decision` copies complete held-item structures, including nested review/change evidence, into `held_items`. `full_workflow.stage_decision` attaches that decision to the parent result. Every forwarded child progress event calls `full_workflow.emit`, which synchronously calls `persist()` before forwarding the callback. `persist()` redacts and serializes the entire parent twice: `workflow_result.json` and `result.json`.

Each actual parent file was **1,048,639,647 bytes**, so each forwarded event rewrote **2,097,279,294 bytes**. The first Test Preview-binding event carried timestamp 13:31:56Z; its callback was observed at 13:34:45.076873Z, approximately **169 seconds later**. This is a shared reporting-path amplification defect affecting progression of the whole safe/held workflow, independently of ticker financial locality. It also affects forwarded Test/Production stage and background heartbeat events.

A progress-count estimate made during diagnosis was corrected: native Test revalidation does **not** forward an event for each source ticker. No claim of thousands of Test callbacks, multi-day duration, or an actual native assertion failure is made. The observed multi-gigabyte synchronous write per forwarded event and measured callback latency are the evidence for STOP.

The user explicitly required STOP for a true shared defect. An operator stop was requested during Test Preview binding, before Production. SIGINT was followed by SIGTERM when the process remained active in the heavy reporting path. Process exit was verified. There was no second live attempt, intentional production crash, fabricated native completion result, or publication-boundary crossing. The last native progress files remain historical interrupted-run evidence; the separate operator-stop receipt records why execution ended.

### OLD-state and collateral verification

Read-only verification after process exit proved that the original provider, canonical and analysis files remained **byte-for-byte identical** to the fresh baseline. Therefore all safe and held financial/provider authority, source/publication dates, analysis state and accepted parent-equity/provenance semantics remained unchanged. The active manifest and publication journal were also byte-identical. No generation was activated and no financial provider replacement occurred.

Active generation remains `current_rebuild_2a684ef130c6a540de4adc560ab171ad`; watermark remains `2026-10-28`. Journal remains `COMPLETED`, postflight `PASSED`, recovery `NOT_REQUIRED`. All three native kernel lock families could be acquired after exit. No production recovery was necessary or invoked. The existing completed OLD journal is valid; no NEW completed journal exists for this stopped attempt.

Legitimate native Preview queue updates were retained. All 579 held tickers remain open, including all 171 baseline-integrity cases. The resulting queue has 579 OPEN and two RESOLVED rows, with 1,632 provider-review audit entries. This is not a claim that prior queue bookkeeping was reverted. The WFRD approved accounting-boundary record remained exact, and the unchanged role hashes prove its accepted financial state unchanged. Incoming held financial publication count is zero; safe-peer publication count is also zero.

Scheduler configuration is unchanged. The price and separate taxonomy/analysis database hashes match the read-only Preview checkpoint. OHLCV and StockCore source work were excluded. Runtime changes are limited to native run artifacts/lock receipts and legitimate review queue evidence, plus UI process lifecycle maintenance. Provider payload acceptance/completeness rules and approval authority were not changed by execution.

### Qualification and deployment status

The targeted 589 distinct passing cases and disposable A–I results qualify the candidate's functional contracts. They did not expose the live-scale parent-progress serialization amplification. Thus the complete rollout acceptance gate is **not passed**. Fresh live Test, fresh Production, safe-peer publication, post-publication P/B continuation and NEW-journal acceptance remain unexecuted/unproven for this rollout. Existing disposable P/B and rollback/crash-recovery qualifications remain valid as tests, not claims of live publication.

The unqualified candidate source/tests are preserved with hashes and a replayable patch in temporary evidence, then removed from the active scheduler checkout. The committed recovery fix remains untouched. No task implementation commit is created because the required live acceptance gates did not all pass. The separate reporting-path fix and any new live attempt require a subsequent task/authorization; this task does not silently start another workflow.

## Fresh UI projection after operator STOP and restored deployment

Before archiving the candidate, a fresh read-only projection of the actual durable queue and completed live Preview produced **N=559, M=559, CSV rows=559**. This intentionally differs from the prelive 392/392 population. The current population includes 349 pure passive preserved-history cases and 210 mixed/actionable preserved-history cases. Native candidate page controls hid all 349 pure rows, retained their explicit evidence access, and displayed all 171 baseline-integrity holds; none gained financial approval eligibility. The current-queue CSV endpoint was exercised in process with the actual read-only service, returning the exact 559 unique projected ticker rows and attachment/no-store/nosniff headers. Protected runtime hashes were unchanged by these reads.

This was **not** a post-publication HTTP/browser acceptance: no publication occurred, and the UI server was suspended at that point. The earlier actual host HTTP CSV check was the prelive 392-row download. No browser screenshot was taken. Qualification of mixed-row visibility is also covered by the dedicated native UI tests; the fresh CSV classifies 210 current rows as requiring operator action.

After STOP, all 23 task-owned source/test files were preserved in `temp/fundamentals_baseline_integrity_hold_20261111/unqualified_source/` with their qualified hashes. The complete replayable patch is `temp/fundamentals_baseline_integrity_hold_20261111/implementation.patch`, SHA-256 **`d96975901b5dd818faaa4f52612b7300ff83d9d0f8664a745bc6a64286ede5cf`**. Its reapplication check passed after restoration. Seventeen tracked files were restored to HEAD and six task-created files were removed from the active checkout after archiving; no unrelated worktree file was restored or removed.

The active scheduler checkout is back at **`a9e314f2dad990101e7b830f9530db9eede9b5cb`**. The recovery fix `9ed344e3` remains committed and unchanged. The UI was restarted with its original command under native locks after exact active-role verification and completed-journal checks; its HTTP root returned 200. A final actual request to the former CSV URL returned `text/html; charset=utf-8`, confirming that the new CSV route is not deployed in the restored checkout. The restored runtime therefore retains the previously committed review/UI policy; the candidate's generic baseline-hold behavior, pure-row hiding and CSV route are **not deployed**. Current candidate projection metrics must not be represented as newly deployed UI behavior.

No implementation commit was created. The new STOP report is intentionally left reviewable in the worktree because the required rollout acceptance did not pass. Runtime journal/manifest/generations/DBs, queue/config, temporary patch/evidence/backups, OHLCV, StockCore and unrelated worktree contents remain excluded. No push was performed.

## Separate provenance-repair backlog

Baseline holds deliberately retain incomplete historical lineage. Repair requires a separate evidence-bound review; this rollout provides neither reconstructed provider observations nor automatic resolution or broader approval authority. Availability of independent safe peers does not assert that the held lineage has been repaired.

Temporary machine-readable evidence is under `temp/fundamentals_baseline_integrity_hold_20261111/` and is not included in the source commit. This report records the durable conclusions and native identifiers. No push is authorized.

## Starting degraded-baseline inventory (171)

ABAT, ABM, ACI, ACN, ADBE, AEO, AI, AIR, ALMU, ALZN, AMST, ANAB, ANGO, APLD, APOG, ASO, ASX, AVAV, AVGO, AYTU,
AZZ, BB, BBW, BKE, BNED, BRZE, BTDR, BYRN, CAG, CAL, CALM, CAPS, CASY, CBRL, CCL, CDT, CELU, CHWY, CLF, CMC,
CMTL, CNM, CNXC, COO, COST, CPB, CPRT, CRMT, CTAS, CTNT, CURV, DAL, DBI, DCI, DDS, DELL, DLTH, DPZ, DRI, DXLG,
EBF, EFX, FAST, FDS, FEIM, FIZZ, FLWS, FNGR, FOXX, FRGT, FUL, GCO, GIII, GIS, GITS, GME, GOSS, GPC, GPMT,
GPRO, GUTS, GWRE, HAIN, HELE, HOVR, IBEX, IDT, INM, IPDN, IRDM, IRM, JAGX, JILL, KBH, KFY, KITT, KMX, KR,
LAKE, LEN, LEVI, LITS, LNAI, LOVE, LPTH, LW, M, MCFT, MIND, MKC, MLKN, MMM, MSCI, MTN, MU, NAMS, NB, NEOG,
NEUP, NFE, NFLX, NKE, NRIX, NTNX, NXXT, OCC, ORCL, PANW, PAYX, PEGA, PENG, PEP, PLAB, PLAY, PLCE, PRGS, REBN,
RENT, REVB, RGP, RH, RPM, RZLT, SCHL, SEGG, SFIX, SGLY, SHPH, SIG, SKIN, SMXT, SNX, STZ, TGL, THO, TLRY, TRUG,
UAL, UNFI, UPXI, URBN, URI, USAU, VNCE, VRA, WHLR, WOR, WS, XTIA, YYAI, ZUMZ
