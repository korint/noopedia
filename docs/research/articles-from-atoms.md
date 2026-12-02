# From Atoms Back to an Article: One-Source Round-Trips, Measured

**Study IDs:** A4 line — roundtrip harness v0 (2026-10-09), semantic-integrity and compiler repair, fidelity final-validation patch (2026-10-10)
**Execution status:** COMPLETED
**Result:** PASS_SCOPED (fidelity, excerpt-level); selected claim inventories from two reference articles round-tripped; 50/50 blinded FAITHFUL judgments on the reviewed sample
**Scope:** 3 documents: selected inventories from 2 reference articles (biography, technical) + 1 bounded 45-claim sample; excerpt-level reference inventory, not full-document coverage

## Question

Noopedia's core promise is that knowledge can be stored as atoms independent of the exposition order of the source text, then recompiled into a new article. The A4 line tested the narrowest version of that promise: take a frozen extracted article, decompose it into an atomic knowledge store, and compile a **new** article from the atoms — with a writer that never sees the original text — then audit whether meaning survived.

## Method

The harness (v0) imported frozen extraction output into an isolated atomic store, built a topic view, and compiled the article twice: with a deterministic reference compiler and with a constrained local 27B LLM writer (documented vLLM deployment, up to two workers, no external calls; the v0 writer exceeded its suggested call cap). A blinded semantic audit compared generated sentences against their source claims.

Two follow-up studies repaired what v0's audit found. The semantic-integrity study audited every wrapper record's polarity, reconciled the physical → semantic → logical representation layers (0 records lost, 0 unsafe merges), made the compiler fail loudly instead of silently omitting, and ran a fresh blinded review. The final-validation patch closed two residual defects: an evaluator false negative (a quoted phrase in the source suppressing a *different*, invented hedge in the generated text) and a silently reduced frozen review sample (22 pre-declared slots reduced to 18 by a re-selection bug).

## Observations

- **Primary article (biography):** 1,319 knowledge items imported with full disposition; **565/565** selected claims rendered into the new cited article; 0 unknown citations, 0 uncited sentences; source→knowledge 14/14 and source→article 14/14 on the pre-declared reference inventory (excerpt-level).
- **Secondary article (technical):** v0's writer failed on two large sections (a degeneration loop, a truncation), covering 151/326 selected claims with 175 explicitly omitted — the loss was attributed to compilation, not extraction (source→knowledge was 15/15). After repair: **320/320** in the revised selected set were generated and referenced. The denominator changed; this is not 320 recoveries out of the original 326.
- **Third document:** bounded 45-claim generative sample with 975 omissions explicitly disclosed; its semantic audit was not run (budget) and is labeled as such.
- **Blinded fidelity review (post-repair):** 50 generated sentences sampled (25 per article) — **50/50 FAITHFUL**; a 10-case control sample was 10/10 (5 faithful controls, 5 adversarial distortions correctly caught). v0's audit had found 2 real polarity inversions, which the repair eliminated.
- **Final validation:** the quoted-hedge defect was demonstrated on a counterexample, patched at occurrence level, and screened against all 1,805 logical obligations of the three merged articles with **0 rows changed** (the defect was latent in this corpus). The review sample was restored to 24 verdicts (22 accounted, 2 supplementary), 7/7 new blinded verdicts FAITHFUL, 19/19 regression tests passing.

## What failed or remained unresolved

- v0 was not clean: 2 polarity inversions, large-section writer degeneracy/truncation, 38 mechanical polarity flags, and a 70-vs-60 call-budget exception. All are documented with root causes.
- The semantic reviewer is the same class of local LLM as the writer — assistive evidence, **not** independent ground truth. No population-wide fidelity percentage is claimed; rows outside the reviewed sample remain UNASSESSED by contract.
- Coverage is excerpt-level (pre-declared lead + selected paragraphs), never full-document.
- This is a **one-source** round trip: every claim in each article traces to that article's own source. It says nothing about assembling a coherent narrative from *different* sources.

## What this establishes — and what it does not

Established, for two reference articles: the decompose → store → recompile chain is executable end-to-end with complete claim accounting; citation integrity is mechanically enforceable (0 violations); and the known writer failure modes (polarity, truncation) have identified root causes with validated repairs, measured by blinded sample.

Not established: full-population semantic fidelity, cross-source narrative assembly, or production readiness. In particular, this is **not** the TS001 experiment — multi-source, multi-template assembly with order-independence and blind baseline comparison — which remains `NOT_RUN` (see [TS001 planned study](ts001-planned-study.md)). The two are different experiments and must not be conflated.

## RC2 external readers and RC3 offline views

[Scoped RC2 acceptance and RC3 comparison](../RESEARCH_TESTS_AND_RESULTS.md#rc2-final-rc3-offline) concern two fixed Russian articles on one task. Independent-looking labels do not certify blind contexts; P1 may import omitted source detail and P2 must see only the actual composer packet. A preserved carrier can lose nested attribution or qualify a method more loosely in prose; a source-stated goal can reappear despite its verified omission at lowering. Do not score these as one preservation rate. The compact offline views reduce inputs, but LLM reading and article fidelity remain untested; compare full vs named vs columns at fixed semantics and citation rules, without historical rerating or new generation until authorized.

## Later AM002 comparisons: availability does not guarantee realization

These are separate studies, not new A4 scores. EXP-26 used human-authored packets for the same frozen NTSB and Census source selections examined by the earlier automatic pipeline. Both displays made **33/33** reviewed meanings available before writing, but strict article retention was **27→28/33** from DIRECT to RESOLVED. Exposing roles did not prevent distortion or unsupported additions. EXP-27 kept all 33 meanings available and moved **27→29/33** by writing local fragments and stitching them without rewriting. Only Census gained; both local articles were mixed, and the NTSB article repeated more material.

EXP-28 grouped **formalization** rather than writing. A single whole-article task per document and arm received the actual packet. Strict packet retention was **20→20/28** and strict article retention **18→18/28**, with opposite Census and USDA effects. Source-correct prose outside a full packet was not credited as continuity. No full reconstruction, native execution or storage/materialization advantage followed, and changed call counts and context preclude a general grouping claim. See the [canonical comparison and evidence limits](../RESEARCH_TESTS_AND_RESULTS.md#am002-exp24-exp28).

## Next experiment

Run the smallest cross-source step first: take the frozen atom pool of one of these documents and test order sensitivity and template sensitivity (multiple shuffle seeds, two or three templates) with a blind evaluator — i.e., the first subtests of TS001. Pass criterion: factual content stable across seeds with only composition varying, and distinct valid outputs per template. Prerequisite: the TS001 protocol's input manifest and a frozen human-labeled gold for the sample.

## Evidence and reproducibility

Primary reports: the harness v0 final implementation audit, the semantic-integrity study audit (with its blinded review results), and the final-validation patch report. All are retained in the project's internal evidence archive; the source documents and generated articles are internal captures and are not published here. The local 27B model was used for writing and review exactly as documented; results do not generalize to other models. Deterministic stages are byte-reproducible from the frozen inputs; the LLM stages are reproducible only with the archived call ledger. From this page alone, reproduction is not possible.
