# Distinct Source IDs Are Not Independent Origins

**Study IDs:** Stage 7 WP4 (source independence and provenance families); D12-F1 (quote-and-independence lab case)
**Execution status:** COMPLETED
**Result:** real corpus: 0 independently certified origins, 0 families, 0 confirmed dependence edges; independence UNKNOWN; two working hypotheses falsified
**Scope:** WP4: 9 frozen documents, 427 supports, 473 comparison scopes. D12-F1: 3 frozen source documents, 44 logical atoms

## Question

An encyclopedia that claims a fact is "confirmed by multiple sources" must first answer a question most pipelines skip: did those sources actually originate independently, or are they three copies of one press release? Noopedia's working rule is strict: a verbatim quote proves a source said something; it does not prove the claim is admitted, and distinct source identifiers do not prove independent origins.

## Method

WP4 (2026-10-13/14) is a deterministic provenance framework — no network access, no LLM — that builds two graphs over a frozen corpus: a tentative document-lineage graph (platform co-membership, explicitly labeled as not claim authority) and a claim-scoped authority graph where each scope gets one of ten states, from `INDEPENDENTLY_ORIGINATED_VERIFIED` down to `DEPENDENCY_UNKNOWN`. Certification requires VALID, DIRECT evidence for the specific scope; suspicion is a separate, non-confirming tier; and unknown is a legitimate terminal state.

The real corpus was 9 documents, including four "news" items about the same spacecraft program. D12-F1 (2026-11-07) was a small, targeted case run on 3 frozen source documents (all the same platform) asking two explicit questions: does a valid exact quote imply the claim is admitted, and do three distinct source IDs imply three independent origin families?

## Observations

- **WP4 real corpus:** 9 documents, 427 supports, 473 comparison scopes. Result: **0 confirmed edges, 0 families, 0 certified independent origins**. State distribution: 471 scopes `DEPENDENCY_UNKNOWN`, 2 `SUSPECTED_SHARED_UPSTREAM`. 571 candidate corroboration pairs were explicitly **withheld** rather than counted as confirmation. The reason the corpus certifies nothing is visible in the material itself: all four news documents are self-published press releases from the same two organizations, and the encyclopedia article paraphrases that material without exact shared quotes. The framework's correct behavior on a provenance-sparse corpus is to refuse.
- **WP4 adversarial validation:** 53 synthetic fixtures with pinned expected states (including red-team fixtures for self-provenance, shared-origin keys, and mixed certification), 432 tests passing, and a 1,000-document benchmark completing in ~0.36 s. A coincidental text-shingle collision in the benchmark surfaced as SUSPECTED and was correctly **not** promoted to confirmed.
- **D12-F1:** both hypotheses **falsified**. (1) A counterexample atom with a byte-exact quote remained held (quote integrity exact, claim not admitted). (2) The three distinct source documents shared **one** observed platform grouping, not one independently certified origin. Independence remained `UNKNOWN`, with zero additional independence credit.

## What failed or remained unresolved

- The headline number is a null result, and it must be read precisely: **zero certified origins is not proof that the sources are dependent.** Their mutual independence remains UNKNOWN; the corpus simply provides no valid, direct evidence either way.
- No real case in the available tree demonstrates a *certified* independent origin. The certification machinery is proven by synthetic fixtures, not by a real-world positive.
- Provenance records inside the corpus (e.g., an article citing its own publisher) are treated as within-source credit, never as lineage; authenticating genuinely external provenance records would require attestation the framework does not have.

## What this establishes — and what it does not

Established: distinct source IDs and exact quotes demonstrably do not create independence credit; the refusal machinery is deterministic, adversarially tested, and cheap at scale; and on this corpus the honest answer to "how many independent origins?" is "unknown, and we will not count corroborations until that changes".

Not established: that any real corpus's sources are dependent, that no independently originated corroboration exists anywhere, or that the framework's thresholds (set as contract constants, not learned) are optimal.

## Next experiment

Define a source-independence certification procedure that consumes externally pinned provenance (for example, an out-of-band manifest recording each document's acquisition path and upstream), then run it on at least one real case with documented provenance. Pass criterion: the first real `INDEPENDENTLY_ORIGINATED_VERIFIED` scope, or an explicit `DEPENDENCY_UNKNOWN` with the missing evidence named. Until such a case exists, no Noopedia output may claim independently corroborated knowledge from multiple sources.

## Evidence and reproducibility

Primary reports: the WP4 final research report, its run summary JSON (the numbers above), the provenance contract, and the WP4 readiness decision; for D12-F1, the lab case JSON with its full observation record. All are retained in the project's internal evidence archive and are not published here; the D12-F1 case is marked summary-safe for public use, which is the level of detail this article uses. The underlying source captures are internal-only. The provenance analysis itself was deterministic (no model, no network). Replaying it requires the frozen inputs and the implementation; the public note does not provide either. Timings are historical measurements, not deterministic outputs.
