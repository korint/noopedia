# Measuring Semantic Completeness, One Frozen Paragraph at a Time

**Study IDs:** D14, D15, D16, D17
**Execution status:** COMPLETED (all four studies)
**Result:** PARTIAL (D14); PASS_SCOPED (D15, D16); research vertical slice implemented (D17)
**Scope:** one frozen source paragraph with 26 pinned gold obligations; 13 previously held claims; 9 negative controls; 82 synthetic relation cases; 16 claim units in one source document

## Question

When Noopedia breaks a source paragraph into knowledge atoms (with distinct roles for source assertion, contextual interpretation, and normalized proposition) and then reconstructs an article from those atoms, how much of the paragraph's meaning actually survives? This matters because the whole atom-based approach only works if decomposition is not silently lossy.

## Method

D14 froze a single paragraph (a version-pinned revision of a public Wikipedia article, recorded by hash) and pinned 26 gold obligations against it — each an independently losable semantic requirement, explicitly **not** an independent witness. "Core" recall counts whether the atom carries the requirement; "full" recall additionally requires the qualifiers (type, context, scope) to be present on the atom itself, without inferred joins. D14 compared the raw extraction before gates, the model-supported local set, and the historical semantic set from the same paragraph. The primary denominator is 26 source-defined obligations; a conservative 25-obligation sensitivity drops one ambiguous unit and does not change the raw numerators (19/25 core, 5/25 full).

D15 addressed the 13 claims that the extraction gate had held in review: for each, the exact source span and bounded evidence context were restored so an entailment judge could evaluate the claim against real text. This was measured with exactly two live calls to the documented local 27B model (a vLLM deployment of `qwen3.8-27b`, thinking disabled); no new extraction was performed.

D16 added one deterministic guard, placed before the judge, for explicit citizenship statements. D17 wired the same material through a single read-only offline chain (source → atoms → article) and replayed the saved verdicts.

## Observations

- D14, raw extraction: **19/26 core (73.1%)**, **5/26 full (19.2%)**. Model-supported local set: 6/26 core, 5/26 full. Historical semantic revisions: 4/26 core, 2/26 full. Five obligations are `FULL` in the raw representation; that is an extraction-layer measure, not five independently verified claims in a final article.
- D15: all **13/13** previously held claims became judge-supported once the real evidence context was restored (9/9 jury members, 4/4 selected architects); 0 remained held. On 9 measured negative controls the model held 8 correctly and produced **1 false positive** (see [quotes versus entailment](quotes-versus-entailment.md)). 70 offline tests passed.
- D16: on the same 9 saved controls the historical judge false positive remains 1/9 (preserved as history), while the **final gate false admission is 0/9** — the two problematic controls are now held deterministically before any judge call. 13/13 explicit positive citizenship sentences still pass; 82 synthetic cases (13 positive, 69 held negatives) all behaved as pinned; 171 offline tests (70 baseline + 101 new) passed with 0 skips.
- D17: 16 source-scoped claim units built from 5 exact source spans in 1 document, 17 article clauses with exact traces, 0 unsupported clauses within the captured plan, the 9-control gate 0/9 with the citizenship control held, 0 violations. Independently established sources in the slice: **0**; origin independence: **UNKNOWN** (see [source independence](source-independence.md)).

## What failed or remained unresolved

- Full semantic completeness was **not** reached. Before any gate, the frozen raw comparison contains **5 `FULL`, 14 `CORE_ONLY`, 5 `EVIDENCE_OR_NAME_ONLY`, and 2 `NOT_EXTRACTED`**. Thus **7/26** lack even a retained core and **21/26** lack full semantic retention; those are not the same loss. D15–D17 improve evidence context, gate behavior, and traceability without rerunning the extractor or changing D14's raw recall. One named referent remains absent from the saved extraction.
- The 26 gold obligations are operator-pinned wording against one frozen paragraph; they are not an independent human gold corpus, and the result does not transfer to other paragraphs.
- D16's guard covers an explicitly bounded English citizenship grammar (asserted positive forms, literal name/country labels). It is not a general English or legal parser; other relation classes remain judge-dependent.
- "Model-supported local" is a candidate status, not native admission; D15–D17 ran on an isolated development copy. Bounded wording checks certify wording integrity, not semantic truth.

## What this establishes — and what it does not

Established, for this one frozen paragraph: a stage-by-stage measurement of where semantic content is lost; that restoring the evidence context fixes exactly the measured held set (13/13); that a cheap deterministic pre-screen closes the measured citizenship class without weakening the other screens; and that a read-only offline source→atoms→article chain works end-to-end on it.

Not established: general semantic completeness for other text, production safety, cross-source independence, or any whole-corpus recall. The honest summary is: on one paragraph, the raw layer keeps roughly three quarters of core obligations and one fifth of full obligations, and the later stages improve gating safety, not raw recall.

## Next experiment

Freeze a small human-annotated gold corpus v1 — two or three independent source paragraphs with explicit provenance and annotated obligations — and run the same D14/D15/D16/D17 protocol on it. Pass criterion: full-recall numbers per paragraph with named denominators, and the 9-control negative set extended with new relation classes. Prerequisite: the annotation itself, which is currently the missing input.

## Evidence and reproducibility

Primary reports: the D14 results JSON and case file, the D15 engineering report and recovery results, the D16 safety results and engineering report, and the D17 pipeline results and integration report, all retained in the project's internal evidence archive (internal-only captures; the source paragraph text is not published here). For the raw-retention figures, the 26 comparison row IDs were matched to the hash-pinned, source-first obligation inventory, and the four status counts were recomputed from those rows. This checks the frozen measurement, not a fresh semantic annotation or model run. The evaluation used the documented local model setup only; results are not generalizable to other models. Because the raw captures, prompts, and full gold table are not publicly released, a public reader can check the reported arithmetic, but cannot reproduce the annotation, extraction or judgments from this repository.
