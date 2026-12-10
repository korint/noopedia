# Measuring Semantic Completeness, One Frozen Paragraph at a Time

**Read next:** the [frozen paragraph](#question) shows how stage-by-stage coverage is measured; [later AM002 comparisons](#coverage-is-a-stage-specific-measure) show why high upstream coverage does not measure atomic or article fidelity.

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

<a id="coverage-is-a-stage-specific-measure"></a>

## Coverage is a stage-specific measure

[EXP-34A](../RESEARCH_TESTS_AND_RESULTS.md#am002-exp34a) uses both a source-relative and a fully represented substrate-relative denominator, retaining unrated scheduled slots. On the rated Sol subset, the 124/127 DIRECT STRICT result cannot stand in for all scheduled requirements (152 source-relative; 143 FULL substrate per arm), an independent semantic result, or a general quality measure. Keep documentary coverage, organization, technical availability, and warrant separate. A truncated output has no semantic score; a mapped gap is evidence about the permitted packet, not necessarily a failure of semantic closure or realization.

[EXP‑32](../RESEARCH_TESTS_AND_RESULTS.md#am002-exp32) restored typed readout paths in exact FULL material (145 → 150 of 150) without measuring additional source knowledge. Neither admitted records nor coverage selectors are independently enumerated source obligations; no historical source-first, author inventory, or prose scores are replaced.

[EXP-24–28](../RESEARCH_TESTS_AND_RESULTS.md#am002-exp24-exp28) use different sources and do not rescore D14–D17. In EXP-24, B1 identified **53/54** source obligations in full. The formal B1→B2 readout was **30 preserved, 14 partial, 9 lost, 1 distorted**. With the same B1 in EXP-25, a better strict packet count (**17→20/54**) did not raise strict article retention (**15→15/54**). The authored **33/33** in EXP-26 is a separate documentary-availability measure, not automatic recall; the source basis for X and Y is the same, but the carrier was authored independently of B1.

For each obligation, record source coverage, the first loss during formalization or projection, actual packet availability, and article realization separately. EXP-28 shows why: source-only `FULL` judgments rose **20→23/28** while strict packet retention stayed **20→20/28** and strict article retention stayed **18→18/28**. Correct phrasing that cannot be grounded in the packet does not repair the missing stage. Keep the per-source changes visible; equal totals are not equivalent behavior.

## Related coverage distinction (CR‑02/08; not a D14–D17 result)

The reported post-freeze diagnostic (internal) concerns one lab join, not semantic recall. It separates the target query population, the subset with available evidence at this interface, and the subset with determinate answers. When completeness was removed, a scoped no-match became `UNKNOWN_COVERAGE`; removing the only evidence record for one target also removed that target from enumeration. A projected positive-only table can be narrower still. Measure answer/coverage semantics against a declared domain, not only returned rows; treat missing, unknown, determinate no-match and inaccessible as distinct. These reported observations neither modify the original typed controls nor change any D14–D17 denominator.

## A sufficient alternative is not an omitted mandatory dependency (CR‑05/06)

In the R11 lab Semantic Whole fixture (internal), an explicitly bound comparison or comparable end/start coordinates sufficed for an order answer. The latter did not preserve the explicitly stated comparison as a source record. Removing a required start coordinate **without** an intact alternative left coverage insufficient; different unbridged scales made the profile comparison unavailable. The pair remained in the fixed population and connected throughout. Report the denominators separately (pair 7 requested / 7 evidenced / 5 determinate orders, independent narrow event obligation 7/7/7). This is a check of the represented grounds, not independent H‑S/B, a D14–D17 extension, or semantic completeness for every question.

The accepted closeout (internal) records a separate report of an inconsistency refusal for an explicit relation incompatible with unchanged bounds. Do not count that diagnostic as another completeness control: missing a needed premise, an intact sufficient alternative, and contradictory claims require different treatment. A pinned snapshot fixes the assessed scope and evidence versions; an event-only task view cannot stand in for joint-query completeness.

## Reconciliation of an actual source dossier (not a transfer result)

The A/B/I reconciliation (internal) distinguishes 10 draft source loci from 32 reader units and 29 relation analyses. One grouped draft estimate may cover several reader units; conversely, an exact quote can contain meaning that the typed draft omitted. Thomas's reported estimate sequence is a Q-relevant omission; the velocity/context figures do not enlarge the mandatory denominator. Nine candidate task obligations preserve roles, scopes and lineage, not just quantities. Those counts are not extraction recall. After separate scoped acceptance, [RC1](../RESEARCH_TESTS_AND_RESULTS.md#real-cross-source-composition-rc1) used the nine OIDs as fixed requirements: requested / fully grounded / jointly satisfied 9/9/9 on full LAB, 9/5/5 with missing roles, 9/7/7 without the necessary source relation. Unchanged quantities and a fixed denominator did not imply completeness; removal of the non-evidential R20 did not change any obligation. No full runtime or independently annotated population estimate. [RC2](../RESEARCH_TESTS_AND_RESULTS.md#real-cross-source-composition-rc2) separates completeness of the packet (39/39 stored envelopes) and coverage of a generated article (nine fixed OIDs, A 6 FULL in each P1, B 9 then 8 in separate contexts of the same model). Presence and explicit joint coverage differ: the same stored D03 role can be left implicit at realization; assess W and source grounds separately from P2.

A registered quantity or verbatim payload is not by itself a complete answer: [exact-expression assembly](../EXACT_SOURCE_EXPRESSIONS_AND_ASSEMBLY.md) checks correct bytes, named occurrence and any jointly necessary context (e.g. cell plus legend) separately. Unsupported duplication of an exact quote cannot repair a missing normalization, meaning, or warrant. No new completeness result.

## Carrier completeness does not entail coverage in the realized answer

[RC2’s final check](../RESEARCH_TESTS_AND_RESULTS.md#rc2-final-rc3-offline) fixes the target population at nine obligations. Eight new P1 readings yield A 24/36 and B 35/36 FULL; with Sol 36/54 vs 52/54. These denominators are repeated readings of one pair, not new coverage samples. For Q01 some FULL rationales supply the missing nested attribution from the source. D03 context/telescopes and named method-lineage endpoints are visible in B yet can disappear in prose; omitting catalog number can be harmless for a uniquely identified local pair, and non-Q physical metrics need not be verbalized. Keep self-contained answer witnesses, source evidence, available carrier knowledge and relevance separate. The D01 purpose witness shows the reverse: source-supported article wording does not establish that it was explicit in B.

RC3 offline demonstrates canonical and visible structural parity for two compact views plus exact resolution via a sidecar, not measured LLM coverage. A matched model test should count omissions, additions, scope and uncertainties separately, requiring an article witness for FULL and separate P2 checking the actual presented view.

## Scope closure for aims and intended outcomes (CR13-R1)

[Scoped offline evidence](../RESEARCH_TESTS_AND_RESULTS.md#am002-cr13-r1): a reader needs the distinct action, holder and addressed outcome under the correct operator and evidence binding, not just all the components appearing somewhere. In an exact historical chain, the goal was lost in manual lowering while the evidence locator remained; for new authorial controls, an opaque schema-valid payload could contain an invalid binding. No completion or independent source coverage claim follows from a locator, generic payload parity or an authored D-only readout.

**CR‑07 minimal AND/OR (not run).** The new DEV design (internal) separates source support from sufficiency of the presented chain, maintains one source item per unchanged candidate and requires independent readings of both surfaces. A valid endpoint and quote may bind the wrong role; a complete alternative is not a missing mandatory part, and a warranted partial claim need not be promoted. Closed preparation blocked on the channel preflight (internal); no new completeness score.

**Subsequent DEV results.** EXP‑06 (internal) explicitly separates sufficient full alternatives, indispensable joint members, licensed partial knowledge and unknown/conflict. This executes stipulated rules, not a general test that the rule is right. A one-model Qwen pilot (internal) read separate B/W inputs but shared a one-way `only when` design flaw in the positive AND case. Raw verdict repeatability does not diagnose such fixture defects. Formal MIN‑R1 remains not measured.

**Local pilot R2:** source/warrant separation (internal) retained correct reasons for a missing AND prerequisite and both sufficient OR alternatives on single-case inputs. Both W readings recognized the competing north/east possibilities but used `INSUFFICIENT` for an object-level ambiguous candidate. Neither pooled label accuracy nor same-model agreement replaces a scoped comparison of grounds or independent review.

**EXP‑07:** separate documentary answers and four evidence axes (internal). A present ambiguous source and absent evidence can equally fail to license a specific candidate, but only the first has two compatible readings. An exact categorical negative and a signed conflict are not either of those. The raw positive-only composer supported the conflict's positive branch; the scoped four-axis control did not license a categorical answer. This is a negative design control, not a new canonical field or a rescore of the R2 W ambiguity case.

**EXP‑08:** signed documentary guard (internal) makes possible negative evidence distinct from a positive possibility, categorical refutation and missing evidence. Scope, occurrence and origin eligibility are checked before admissibility; a withdrawal is not negative evidence. Opposite categorical signs in the same scope can block a full result even when a positive-only branch is complete. These are finite authored controls, not a universal rule for truth or a regrade of previous labels.

**EXP‑09:** guarded assembly and separate first losses (internal). A complete set of values is not necessarily a complete answer: all 12 bare values were extracted in both lanes, but incorrect typed ports and undercited relation witnesses left 1/6 and 2/6 complete results. Validate source match and sufficiency before final conclusion, and preserve independently supported partials. Same-model second read added no discrimination in this set; do not score agreement as support.

## Next experiment

Freeze a small human-annotated gold corpus v1 — two or three independent source paragraphs with explicit provenance and annotated obligations — and run the same D14/D15/D16/D17 protocol on it. Pass criterion: full-recall numbers per paragraph with named denominators, and the 9-control negative set extended with new relation classes. Prerequisite: the annotation itself, which is currently the missing input.

**Post-R1 addressed-boundary result.** [CR‑02/08](../RESEARCH_TESTS_AND_RESULTS.md#post-cr13-addressed-bindings) narrows the ambiguity: native anchored read supports exact top-level SPP/SAS provenance, not a typed dereference of a nested target. Claim completeness depends on the instance/role/value relationship jointly, not the individual completeness of addresses, literals or lineage. An address string may persist with no target. Separate SOURCE and GRAPH views are prepared for independent readers; completeness for those readers is untested.

[CR13-R2 retrospective reconciliation](../RESEARCH_TESTS_AND_RESULTS.md#cr13-r2-reconciliation) observes that a carrier can answer the controlled scope question and still omit a separate explicit denial of dependence. Likewise, preserving a focal action and achieved result does not preserve the preceding focal recollection. Do not score missing context as missing focal knowledge or treat a source-chosen agent as certain just because its role path is deterministic. No canonical change is licensed.

**AM002‑EXP‑03 local witness.** [The typed lab comparison](../RESEARCH_TESTS_AND_RESULTS.md#am002-exp-03-carrier) preserves addressed epistemic alternatives without making them source claims; explicit negative dependence is distinguishable from an unavailable answer. Structural and ledger integrity do not establish source completeness or choice of the right alternative. The existing fundamental forms suffice in these tested signatures.

**EXP‑04 source coverage clarification.** N03/R01 addenda (internal) distinguish preserved scoped answers from unrepresented information. A planned conditional target can survive while independent explicit nondependence is absent; a tentative schedule can survive while ongoing preparation is not asserted. An exact source anchor is not in itself a coverage result.

**EXP‑05 joint availability.** The 22 scoped comparisons (internal) establish same-snapshot payload and evidence for tested native role paths. They do not establish complete source coverage, validity of all authored qualifiers or independent judgement. Explicit historical availability does not license present delivery after withdrawal.

**RC3 MODEL R1 consumer boundary.** Reconciled P1/P2 witnesses (internal) distinguish completeness of the transport projection from correctness of a source field (D02-K12) and realization of correctly available joint fields (Q04). A numerically recoverable UTF‑8 span is not a resolvable literal line citation and neither alone proves evidence support. Do not compare different P2 inventory denominators as completeness scores.

## Evidence and reproducibility

Primary reports: the D14 results JSON and case file, the D15 engineering report and recovery results, the D16 safety results and engineering report, and the D17 pipeline results and integration report, all retained in the project's internal evidence archive (internal-only captures; the source paragraph text is not published here). For the raw-retention figures, the 26 comparison row IDs were matched to the hash-pinned, source-first obligation inventory, and the four status counts were recomputed from those rows. This checks the frozen measurement, not a fresh semantic annotation or model run. The evaluation used the documented local model setup only; results are not generalizable to other models. Because the raw captures, prompts, and full gold table are not publicly released, a public reader can check the reported arithmetic, but cannot reproduce the annotation, extraction or judgments from this repository.

## ASTRA-R2: joint answer signatures and nontrivial omissions

Completeness of local labels, numbers or graph nodes does not prove completeness of the required joint answers. R2 supplies finite collisions for participant tuples and correlated CIN alternatives, and a prepared 22-cell published-table comparison where exchanging two subgroup values reverses a reported sign without changing the multiset. Declare obligations and permissible omissions before decoding; check joint role, time, quantity and evidence binding, source support and realization separately. An unknown source answer differs from an unavailable measurement. See [determinacy](meaning-preservation.md#astra-r2-determinacy) and [external results](../RESEARCH_TESTS_AND_RESULTS.md#astra-r2-results). No change to prior completeness denominators.

## Historical measurement examples — EXP-10–14

The links in this section identify internal evidence, not public downloads.

**EXP‑14.** Comparison (internal) holds extraction and key constant and changes only the opt-in projection/consumer profile. Separate parse losses, first raw/strict/warrant/native loss and actual issuance; this is native accessibility of previously admitted knowledge, not a new measure of extraction completeness.

**EXP‑13.** Measurements (internal) distinguish 24 sent, 20 parsed, emitted raw rows, 17 key obligations plus one origin challenge, matched paired subsets, and 15 repeated exact native value issues across cells. Neither well-formed rows nor separate REF completeness measure end-to-end AUTO coverage on unseen texts.

**EXP‑12‑R2.** Measurements (internal) separate 24/24 valid transport/parse, object inventory, 51 paired contract refusals, and native issued answers. Comparative semantic binding success remained zero; 3 full/3 partial native are authored REF only. Report extra C effort without claiming greater semantic fidelity.

**EXP‑12.** Partial trial (internal) distinguishes missing model readouts from emitted wrong object/target/role, schema shape from backend acceptance, and structurally read relationships from licensed full documentary answers. 11 scalar/6 relation obligations fixed before POST; 3 full/3 partial are authored REF, not model scores.

**EXP‑11.** First losses (internal) show why numeric tokens and correct class codes alone are not coverage: all twelve model windows were shape-valid, none admitted after an unresolved local reference, and no TYPED relation had a typed peer. Report authored REF completions separately. The six new windows are not rescoring frozen paragraphs, AM001 or TS001.

**EXP‑10 · documentary sufficiency.** Per-candidate evidence (internal) shows that nominal support and a covered joint basis can diverge in both directions. Count omissions separately from false rejection and error detection. For a licensed partial answer, retain reasons for each withheld role. These open-DEV contrasts do not rescore the frozen paragraph or its completeness measures.
