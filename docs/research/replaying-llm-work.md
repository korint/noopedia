# Replaying LLM Work Without Calling the Model

**Study IDs:** Stage 7 WP6 (semantic entailment round trip) and V4 replay/attestation closure
**Execution status:** COMPLETED; attestation status `IMPLEMENTED_PENDING_INDEPENDENT_REAUDIT`, then independently audited and accepted with the caveat below
**Result:** portable zero-live-call replay of 11 of 19 manifest members; tamper detection verified; 16 of 68 upstream test runs **not** independently re-run
**Scope:** one frozen evaluation ledger (666 LLM log rows / 645 unique keys) and a 19-member output manifest

## Question

Most LLM research output is a black box: you can inspect the final artifacts, but you cannot re-execute the reasoning that produced them. WP6 asked whether a study whose verdicts come from a local LLM can still be *verified* by an independent party who has no model access at all — by replaying the study from its logged inputs and checking that every computed artifact comes back byte-identical.

## Method

WP6's evaluation produced a full ledger: every model-facing request and response, 666 rows keyed by 645 unique request hashes (21 rows beyond one per key, spread across nine repeated keys). The V4 closure (2026-10-16) then fixed three verification-integrity defects found in the replay tooling itself:

- **V4a — package completeness.** The audit package shipped 16 of 19 manifest members; the validator only checked staged files, so the extracted package failed its own manifest. Fix: the package ships all 19 members by exact path and the *extracted* package is verified against the *frozen* manifest; any gap fails the build.
- **V4b — tamper erased by replay.** The verifier replayed over the canonical directory *before* authenticating it, so an appended-byte tamper was detected and then silently healed by the rewrite. Fix: authenticate the manifest and members against an **out-of-band pin** (a digest supplied from outside the package, never recomputed from untrusted bytes) read-only *before* any replay; replays run in isolated scratch directories. A tampered verification now exits 1 and the bytes persist.
- **V4c — overstated replay scope.** The flow was described as a "full zero-inference replay of all calculations" while many decisions were stored and hash-checked, not re-executed. Fix: an explicit per-member matrix with three labels — `REPLAYED_BYTE_IDENTICAL`, `HASH_VERIFIED_ONLY`, `EXTERNAL_TRUSTED_INPUT` — and declared duplicate/unused keys.

## Observations

- **Portable verify** (independent reviewer, no upstream access, no model): authenticates against the pin, consumes **492** of 645 unique ledger keys, replays **11 of 19** members byte-identically (metrics, per-case verdicts, controlled/heldout sets, red-team cases, the Experiment R series), and hash-verifies the 6 real-corpus members that need the pinned upstream to re-execute. **Zero live model calls.**
- **Full verify** (on the original server, pinned upstream available): consumes **636** keys and genuinely replays **17 of 19** members byte-identically; the 9 archival keys consumed by nothing are declared, not hidden.
- **Tamper probes (actual exit codes):** append bytes to a metrics file → exit 1 before any canonical mutation; remove a member → 1; substitute a consistent-looking member → 1; mutate a replayed series → 1; duplicate a manifest key → 1; path traversal → 1; truncated ledger → 1. Authentic verify → 0.
- **Test suites (study's own runs):** 30/30 V4 closure (20 targeted + 10 adversarial mutations), 23/23 base WP6, 68/68 earlier corrective tests — 121 total.
- **Independent re-verification, as reported in the archived acceptance summary:** the portable audit re-ran the closure and base suites and **52 of 68** earlier corrective tests. **16 of those 68 were not independently re-run** because they require upstream pins/data unavailable on the audit host. Those 16 stand as reported by the study, not as independently repeated. 32 human-review units remained unadjudicated at acceptance.

## What failed or remained unresolved

- The 16 un-replayed upstream runs are the study's honest boundary: they were passed in the study's own regression run, but no independent party re-executed them. If the pinned inputs are not recovered, they cannot be — and no claim of independent repetition should be made.
- Full real-corpus replay requires the pinned upstream on the original server; a portable reviewer necessarily gets `HASH_VERIFIED_ONLY` labels for those 6 members.
- Temperature 0 reduces but does not eliminate variance, so fresh-inference determinism is not promised; the claim is replay determinism from the logged ledger.

## What this establishes — and what it does not

Established: LLM-produced research output can carry a verifiable attestation that an independent party can check with zero model access — authenticate before replay, byte-compare what is replayed, and label honestly what is only hash-verified; and tampering is detected, never healed.

Not established: independent verification of the 16 un-replayed runs, or that the underlying semantic verdicts are *correct* — replay attests to the integrity and reproducibility of the recorded computation, not to the truth of the judgments.

## Next experiment

Recover the 16 inaccessible cases only if their pinned inputs and relevant artifacts become available, then re-run them under the same attest pipeline. Until then they stay labeled "reported, not independently repeated". No new experiment is required for the already-accepted portable scope.

## Evidence and reproducibility

Primary reports: the V4 attestation report, the attestation matrix JSON (all key counts and mode labels above), the before/after probe traces for V4a–V4c, and the out-of-band manifest pin. The independent audit's 52/68 figure is recorded in the project's archived acceptance summary (the audit's original report file is not present in the available tree). All files are in the project's internal evidence archive and not published here; the 19 manifest members include the full LLM ledger, which is not reproduced on this page. The recorded portable replay required the internal package and independently supplied pin, but no model access. Neither the package nor the pin is provided here, so the repository does not reproduce the attestation.
