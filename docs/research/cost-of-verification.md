# What Verification Actually Costs: Ledger Growth, Batching, and the Update-Path Wall

**Study IDs:** INT-05 (defect D8), INT-06 (limited production canary), SCALE-1 (editorial scale run)
**Execution status:** COMPLETED
**Result:** `INT05_PILOT_ACCEPTED_WITH_LIMITATIONS` → `INT06_LIMITED_PRODUCTION_ACCEPTED_WITH_LIMITATIONS` → `SCALE1_ACCEPTED_WITH_LIMITATIONS` (final, 2026-10-24)
**Scope:** single host; 12-document canary (INT-06) and 63-document scale run (SCALE-1) over one frozen permitted corpus; documented local model setup

## Question

In the historical commit path measured here, each commit was verified against the full canonical ledger. The operational question is the price: how fast does verification cost grow as the ledger grows, where is the real bottleneck at scale, and what is the smallest change that reduces cost **without** weakening the verification itself?

## Method

INT-05 (36 new documents, 2026-10-23/24) measured the baseline: ingest at ~51 docs/hour, per-review verification latency 230–300 s, and the defect register recorded the dominant cost (D8): each commit re-validates the full ledger, so cost is O(n) per commit and **O(n²) over a run**.

INT-06 (12-document canary, 2026-10-24) profiled the accepted commit path on a 40-document workload: per-commit wall time grew from 3.8 s at 888 ledger records to 38.3 s at 1,707 records, with ~97% of the time in the full-ledger replay plus two projection rebuilds. The chosen lever was a **bounded batch-ingest driver**: it builds exactly the rows the accepted coordinator would build and commits a bounded group of *new* documents in one accepted commit per checkpoint. Every commit is still the frozen, fully verifying commit — receipts stay hash-chained, the CAS is unchanged; only the commit count drops.

SCALE-1 (2026-10-24) ran 63 new documents end-to-end with the batched path, a production-signed publication log, and an operator review CLI, and measured where the time went.

## Observations

- **Batching (INT-06):** on the same 12-document workload, 24 commits / 276.855 s → **2 commits / 26.79 s = 10.33×**, with the canonical record sets **identical** (1,803 = 1,803) and both states `CURRENT_VERIFIED`. The speedup is a pure commit-count effect on new-document ingestion; changed-source updates deliberately stay per-commit through the accepted coordinator.
- **Scale (SCALE-1):** 63 documents in 445.8 s of ingest = **508.7 docs/hour** batched; 454 held units reviewed in **18.4 min** via the CLI (2.4 s/unit by an AI operator; the INT-06 human baseline was ~0.58 units/min, and the report says so plainly); admitted-set support precision 95/96 = 0.9896; **0 substantiated false admissions** in the reported checks; no P0/P1 incidents.
- **Where the time went:** 118 of ~127 work-phase minutes were changed-source updates (10 updates, 82–1,071 s each). Ingestion stopped being the constraint; the update path became it.
- **Quality held under the change:** the batching comparison and the scale run both kept the accepted verification semantics; the scale run's publication log verified with a production signing key, and the archived evidence reports replayability of both published versions with the retained inputs. That replay package is not available here.

## What failed or remained unresolved

- Batching covers **new-document ingestion only**. The changed-source update path keeps the accepted per-commit cost, now measured at scale (up to ~18 min for one update in the scale run). It is an accepted cost bounded by corpus size, not a solved one.
- The "18.4 min review" figure is an AI operator on a CLI surface; a human operator's minutes-per-document will be higher. The report states this explicitly.
- All numbers are single-host, one corpus, one documented model setup. The 10.33× is a measured ratio on a 12-document workload, **not** a scaling law; do not extrapolate it to unlimited corpus growth, and do not read SCALE-1 as a throughput guarantee.

## What this establishes — and what it does not

Established: the O(n²)-per-run verification cost is real and measurable; a bounded batch of new documents through the *unchanged* accepted commit cuts it by 10.33× on the measured workload with byte-identical canonical state; and at 63 documents the bottleneck has moved from ingestion to the update path and to review-volume ergonomics.

Not established: that the system scales indefinitely, that the update path is acceptable at large corpus size, or that the measured operator times apply to human operators. This is a cost characterization of a documented setup, not a performance certification.

## Next experiment

Two candidate levers, in order of evidence: (1) batch the changed-source update path the same way, with a before/after on a fixed 10-update workload and an identity check of the canonical record sets (prerequisite: the update workload frozen as a fixture); (2) only if new profiling shows a new bottleneck, optimize the full-ledger replay itself (prerequisite: a fresh profile at a larger ledger size — the current profile is 40 documents / 1,707 records). No lever should be built speculatively before its profile exists.

## Evidence and reproducibility

Primary reports: the INT-05 defect register (D8), the INT-06 limited-production report with its profiling JSON and batch-comparison JSON (every number above is in these files), and the SCALE-1 final report with its metrics JSON and incident register. All are in the project's internal evidence archive and not published here. The run was a single-host study with a documented local model; timings are wall-clock on that host and will not reproduce elsewhere. Exact reproduction commands are recorded in the internal reports; from this page alone, reproduction is not possible.
