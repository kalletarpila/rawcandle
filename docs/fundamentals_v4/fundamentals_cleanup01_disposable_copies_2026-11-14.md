# FUND-V4-CLEANUP-01 — obsolete large disposable copies

Verdict: **PASS for the explicitly verified large-copy retirement; smaller fixture trees retained.**
Operator authorization was the CLEANUP-01 attachment. No source changes, Git commit, push, financial publication, acquisition, scheduler changes, production DML, VACUUM or compaction were performed. Sharadar/SEC HTTP calls: 0.

## Bounded scope and guards

Read the accepted SIMPLIFY-02, SIMPLIFY-02B and FIX1 reports. Inventoried only the three named repository task roots and the eleven existing `/tmp/rawcandle_simplify02*` roots. Exact canonical paths, device/inode/UID, regular-file sizes/blocks, links, ownership markers and native journals are recorded in the ignored inventory. No broad repository content scan or recursive directory deletion was used.

The two actual-source exercises have valid Phase 2 owner markers, COMPLETED/PASSED receipts and RECOVERED journals with OLD_GENERATION_VERIFIED. Their large files are independent task-owned copies, not production generations. Current production journal, generation manifests and native production-backup JSON metadata were checked (50 control files); none refers to these task roots. Existing production reference files remained present after cleanup. Historical copied-test journals retain references to the retired files, but are terminal historical proof, not current production recovery obligations.

Host-visible process checks were used because sandbox process visibility alone was insufficient. `lsof +D` and same-user process arguments were checked for all 14 roots and again before every unlink of the affected roots; no active consumers were found. Paths, UID 1000, root device/inode, owner identity, terminal recovery state and file identity were checked again before every deletion. Parent traversal rejected symlinks/device boundaries; an open parent directory and final inode check anchored each unlink. Selected files had exactly one hardlink. No symlink was followed or removed.

## Exact inventory and disposition

All inventoried roots were canonical directories on device **2096**, owned by UID **1000**. Byte counts below cover regular files; directory metadata and symlink blocks are excluded. All roots remain in place.

| Exact root | Inode | Before logical bytes | Before allocated bytes | Remaining logical bytes | Disposition |
|---|---:|---:|---:|---:|---|
| `/home/kalle/projects/rawcandle/temp/fundamentals_simplify02` | 279305 | 174,282 | 212,992 | 174,282 | All compact audit files retained |
| `/home/kalle/projects/rawcandle/temp/fundamentals_simplify02b` | 380401 | 18,016,623,533 | 18,016,694,272 | 884,738,989 | Large copies deleted; approval/queue/audit retained |
| `/home/kalle/projects/rawcandle/temp/fundamentals_simplify02b_fix1` | 381154 | 3,586,765,761 | 3,587,411,968 | 926,286,785 | Large copies deleted; compact taxonomy, queue and fixtures retained |
| `/tmp/rawcandle_simplify02` | 279317 | 224,771,141 | 227,508,224 | 224,771,141 | Small mixed fault fixtures; hardlink guard prevents root retirement |
| `/tmp/rawcandle_simplify02_acceptance` | 293771 | 507,584,010 | 518,987,776 | 507,584,010 | Small mixed fault fixtures; hardlink guard prevents root retirement |
| `/tmp/rawcandle_simplify02_debug` | 285614 | 11,556,329 | 11,710,464 | 11,556,329 | Small fixture/development copies retained; not an actual-source qualification owner selected for retirement |
| `/tmp/rawcandle_simplify02_debug2` | 286607 | 28,289,317 | 28,614,656 | 28,289,317 | Small fixture/development copies retained; not an actual-source qualification owner selected for retirement |
| `/tmp/rawcandle_simplify02_debugC` | 288637 | 5,908,164 | 5,963,776 | 5,908,164 | Small fault/recovery fixture; no complete retirement proof established |
| `/tmp/rawcandle_simplify02_debugLegacy` | 290091 | 3,491,441 | 3,522,560 | 3,491,441 | Small fixture/development copies retained; not an actual-source qualification owner selected for retirement |
| `/tmp/rawcandle_simplify02_final` | 283573 | 490,973,331 | 500,375,552 | 490,973,331 | Small mixed fault fixtures; hardlink guard prevents root retirement |
| `/tmp/rawcandle_simplify02_qualified` | 291423 | 507,585,238 | 519,004,160 | 507,585,238 | Small mixed fault fixtures; hardlink guard prevents root retirement |
| `/tmp/rawcandle_simplify02_supplement` | 296517 | 9,725,153 | 9,846,784 | 9,725,153 | Small fixture/development copies retained; not an actual-source qualification owner selected for retirement |
| `/tmp/rawcandle_simplify02_verified` | 315290 | 522,293,479 | 533,880,832 | 522,293,479 | Small mixed fault fixtures; hardlink guard prevents root retirement |
| `/tmp/rawcandle_simplify02b_focused` | 380435 | 60,132,597 | 60,846,080 | 60,132,597 | Small fault/recovery fixture; no complete retirement proof established |

No `/tmp` root was deleted. The largest individual file in those roots is 4,468,736 bytes. Their intentionally linked installer-refusal fixtures and simulated failed/stale-C recovery states were not treated as genuine production recovery obligations, nor were they silently declared fully retired. They remain available for fault reproduction. This task selected the proven, obsolete large actual-source copies; it did not dismantle the smaller mixed fixture environments.

## Files deleted

Exactly **13 regular files**, no directories. Names and pre-deletion inode/size/block metadata are preserved in `temp/fundamentals_cleanup01/removed.json`:

| Exact path | Logical bytes | Allocated bytes |
|---|---:|---:|
| `/home/kalle/projects/rawcandle/temp/fundamentals_simplify02b/market-stage/market.db` | 15,212,544 | 15,216,640 |
| `/home/kalle/projects/rawcandle/temp/fundamentals_simplify02b/isolated/generation-project/data/osakedata.db` | 15,212,544 | 15,212,544 |
| `/home/kalle/projects/rawcandle/temp/fundamentals_simplify02b/isolated/generation-project/data/fundamentals_generations/current_rebuild_2a684ef130c6a540de4adc560ab171ad/fundamentals_provider.db` | 968,331,264 | 968,335,360 |
| `/home/kalle/projects/rawcandle/temp/fundamentals_simplify02b/isolated/generation-project/data/fundamentals_generations/current_rebuild_2a684ef130c6a540de4adc560ab171ad/fundamentals_v4.db` | 749,371,392 | 749,375,488 |
| `/home/kalle/projects/rawcandle/temp/fundamentals_simplify02b/isolated/generation-project/data/fundamentals_generations/current_rebuild_2a684ef130c6a540de4adc560ab171ad/fundamentals_analysis.db` | 912,351,232 | 912,355,328 |
| `/home/kalle/projects/rawcandle/temp/fundamentals_simplify02b/isolated/generation-project/data/analysis.db` | 14,471,372,800 | 14,471,372,800 |
| `/home/kalle/projects/rawcandle/temp/fundamentals_simplify02b/isolated/generation-project/data/analysis.db-wal` | 0 | 0 |
| `/home/kalle/projects/rawcandle/temp/fundamentals_simplify02b/isolated/generation-project/data/analysis.db-shm` | 32,768 | 32,768 |
| `/home/kalle/projects/rawcandle/temp/fundamentals_simplify02b_fix1/market-stage/market.db` | 15,212,544 | 15,216,640 |
| `/home/kalle/projects/rawcandle/temp/fundamentals_simplify02b_fix1/isolated/generation-project/data/osakedata.db` | 15,212,544 | 15,212,544 |
| `/home/kalle/projects/rawcandle/temp/fundamentals_simplify02b_fix1/isolated/generation-project/data/fundamentals_generations/current_rebuild_2a684ef130c6a540de4adc560ab171ad/fundamentals_provider.db` | 968,331,264 | 968,335,360 |
| `/home/kalle/projects/rawcandle/temp/fundamentals_simplify02b_fix1/isolated/generation-project/data/fundamentals_generations/current_rebuild_2a684ef130c6a540de4adc560ab171ad/fundamentals_v4.db` | 749,371,392 | 749,375,488 |
| `/home/kalle/projects/rawcandle/temp/fundamentals_simplify02b_fix1/isolated/generation-project/data/fundamentals_generations/current_rebuild_2a684ef130c6a540de4adc560ab171ad/fundamentals_analysis.db` | 912,351,232 | 912,355,328 |

This is the old 14.47 GB full taxonomy copy, six isolated financial OLD role copies, four compact market copies and the old taxonomy copy's empty WAL/normal SHM. The taxonomy WAL was zero bytes and SHM 32,768 bytes; no nonempty WAL or ambiguous source state was deleted. These sidecars belonged only to the retired disposable copy. Production taxonomy and its sidecars were untouched.

## Retained evidence and replay limits

Preserved all accepted reports; exact committed source/test versions (implementation `160fcf30a99a32bfbf3d480187d24db497eeca89`, readiness `64c61771bee96261635779bac6074b373c8d6dee`, FIX1 `92b94e3318e1bda04e067b6cbfe579c8c3d570cf`); JUnit/XML and network ledgers; native result/selection records; exact B manifests/role hashes and A rollback verification; ownership markers; before/after receipts; and `temp/fundamentals_simplify02b/activation_plan.json`. The small FIX1 taxonomy copy is also retained. Both 882,114,560-byte review-queue copies and their sidecars are deliberately preserved as approval/review snapshots, independently of whether a report mentions their paths. No review or approval evidence was removed.

Necessary SIMPLIFY-02C assessment evidence remains: approved twelve representative choices, reviewed selection/universe fingerprints, recorded code/configuration/queue authority, current production A, exact-candidate confirmation contract, completed publication/postflight proof and native recovery/OLD-hash proof. The descriptive activation plan is not an authorization or a ready-made production candidate; future use must freshly check authority and build/confirm its own B. No new test receipt requirement was introduced.

**Exact historical disposable replay is no longer possible from the two retained owned-copy directories.** Their active-pointer and terminal historical journal files reference deleted copied OLD role files, and the old full taxonomy and market copies are gone. Do not invoke recovery or reuse these incomplete environments. Their receipts remain evidence of completed past executions, not claims that those deleted copies are still executable. A future rerun must create a fresh owned environment from the correct sources and current code, using compact taxonomy. Historical reports and receipts were not rewritten. Production recovery references were not affected.

Original Phase 3D UPDATE/FETCH/SEC evidence, all production financial generations (including current and previous immutable generations), native backups, live journal and review queue are outside the 13-file deletion set and remain untouched. Compact evidence hashes are recorded for 15,992 retained files. All 24,860 retained regular files matched their inventory metadata in postflight.

## Storage measurements

| Measurement | Bytes |
|---|---:|
| Logical bytes deleted | 19,792,363,520 |
| Allocated blocks released by deleted files | 19,792,396,288 |
| Free space at protected baseline | 526,070,517,760 |
| Free space immediately before unlinking | 526,058,807,296 |
| Free space immediately after unlinking | 545,851,187,200 |
| Immediate observed free-space increase | 19,792,379,904 |
| Free space after evidence/postflight | 545,847,230,464 |
| Net free-space increase from protected baseline to postflight | 19,776,712,704 |
| Remaining logical bytes across candidate roots | 4,183,510,256 |

Allocated-file reclamation is measured using `st_blocks * 512`, with unique links and no active handles. Filesystem free-space deltas differ slightly because audit inventories, hashes, scripts and results were written during cleanup and unrelated filesystem activity is possible. No timing or storage optimization benefit beyond these observed deletions is claimed.

The only remaining files larger than 10 MB in the examined roots are the two preserved review-queue snapshots (882,114,560 bytes each). Remaining original SIMPLIFY-02B bytes: 884,738,989; FIX1: 926,286,785. Other retained files are smaller synthetic fixtures and compact proof. Their exact per-root sizes and largest files are in `remaining_summary.json`.

## Production postflight

**PASS:** 89 protected file metadata records and control/current-role/live-queue SHA-256 values matched; all existing production reference files remained present. Active generation is `current_rebuild_2a684ef130c6a540de4adc560ab171ad`, installed universe `3b8121b74c852f08575fa1e2b70004e6`, watermark `2026-10-28`. Native HOLD check is true. Scheduler configuration and publication journal hashes are unchanged. No production financial DB, review queue, approval, active pointer, watermark or scheduler write occurred. No production rollback reference was broken.

No new financial tests were run: this was a guarded file cleanup and postflight, not a code change. Historical 153-case, 14-case and FIX1 58-case acceptance evidence remains available; those counts are not presented as new test runs. Git HEAD remains `92b94e3318e1bda04e067b6cbfe579c8c3d570cf`. This report and ignored cleanup evidence are uncommitted.

Detailed ignored evidence: `temp/fundamentals_cleanup01/` — `inventory.json`, `before.json`, `plan.json`, `process_checks.json`, `removed.json`, `deletion_result.json`, `retained_evidence_hashes.json`, `remaining_summary.json`, `postflight.json`.
