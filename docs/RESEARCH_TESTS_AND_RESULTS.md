# Noopedia — Research Tests and Recorded Results

## Purpose

For a concise account of development and experiment status, see [Project Status](PROJECT_STATUS.md). This registry retains study scopes, controls, result-recording requirements, and named evidence. Historical literature entries describe the status at their dated stage; the current experiment dispositions are in the table below.

Noopedia proposes that evidence-grounded knowledge can be stored independently of the exposition order of individual source texts and recomposed into different meaningful presentations. This is a **research claim to test**, not a demonstrated universal capability. This document is the **canonical, user-readable registry of research-test plans and observed outcomes**. Conclusions, including failed and inconclusive outcomes, must be recorded **here in `/docs/`** and supported by traceable run evidence.

## Evidence availability

| Material | Available to readers here | Not included here |
| --- | --- | --- |
| External scientific work | [Bibliography](RELATED_RESEARCH_AND_REFERENCES.md) with primary citations, versions and scoped access notes. | Publisher copies, redistribution rights, and uninspected datasets or code. A link does not confer rights. |
| Historical Noopedia experiments | [Research notes](research/README.md) with study IDs, methods, denominators, limitations, and names of underlying records. | Source captures, annotations, model requests and outputs, evaluation workbooks, and replay bundles. The WP6 independent re-audit totals are attributed to the archived acceptance summary; its original audit report was not located in the evidence available for this review. |
| AM001/AM002 | Study and case IDs, comparisons, negative findings, and dispositions below; the [comparative program](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md) explains the research questions. | Frozen runtime data, row-level evidence, verification and blind-review packets, and prototype implementation bundles. References marked *internal* identify the underlying records, not public downloads. |
| TS001 | [Plan and limits](research/ts001-planned-study.md), registered subtests and result contract below. | The full working protocol, fixture design and result template are internal. No run artifacts exist because TS001 has not been executed. |

The repository permits inspection of the documented methods, claims, and arithmetic. It is not a reproduction package. A historical independent review, checked digest, or replay of saved inputs is not a new independent replication of the research.

## AM001 and AM002 — scoped semantic studies

The MINI-04 final independent review and final pair map (24 November 2026, internal) supersede the preliminary `PARTIAL` account within that study's scope. The MINI-05 result archive (25 November 2026, internal) contains the report, link-expressivity and pair maps, reconciliation, edge audit, and counters. A prior archive check recorded a valid CRC and 319/319 matching listed SHA-256 digests; that is packaging evidence, not a new experiment or independent semantic adjudication. Neither archive is provided with this documentation.

| Study | Status and scope |
| --- | --- |
| AM001 | Frozen `AM001-PROTO-FINAL-1.0`, experimental baseline; not proof of the universal model. |
| MINI-01–03 | Scoped exploratory studies completed per supplied AM002 roadmap; original detailed results not re-audited in this update. |
| AUTOQA-01–03 | Scoped research closed; AUTOQA-02/03 `PARTIAL / NOT_READY` for autonomous semantic gating. AUTOQA-04 not planned for execution. |
| MINI-04 | `RESEARCH_DONE / COMPLETE_SCOPED`: 12 DEV contrast pairs / 24 cases, 58 historical local calls, independent review of all 24 cases in two substantive requests; 18/24 extracted inputs passed structural checks, 6 compositions blocked. No universal PASS, no human gold. |
| MINI-05 | `RESEARCH_DONE / COMPLETE_SCOPED`: 8 main + 3 transfer synthetic DEV pairs (22 cases); 60 local calls (22 E, 20 C1, 12 C2, 6 L), two-stage independent model review of all 22 cases; 12/22 extracted cases admitted to C2, 10 blocked (9 structural, 1 projection). Nine offline tests and saved-request replay reported successful. No human gold, formal gate or molecule experiment. |
| MINI-06 | `RESEARCH_DONE / COMPLETE_SCOPED`: six development cases, three input arms and two repetitions. Fixed membership did not improve target contextual completeness at a ceiling. See the measured denominators below. |
| REAL-TEXT DEV | Historical frozen R2: `R_BLOCKED / NOT_RUN`. Later independent review of an experimental projection: 45/45 fully represented obligations. Reconstruction still `NOT_RUN`. |
| AM002-EXP-02 | Isolated addressable-expression prototype: `RESEARCH_DONE / SCOPED_PROTOTYPE / ACCEPT_SCOPED`; not a change to the frozen result or canonical contract. |
| Formal validation/holdout | Not established by MINI or literature work; G1b paused in supplied evidence. |

MINI-04 findings: beginning/continuation collapse was localized to extraction for T02; T04B was genuinely ambiguous without context, and exact text reconstruction did not establish preservation of both readings; M08 separate report and event dates did not establish precise report-content binding. Operator scope and observation-time interpretation remain unverified in general. `STATE_CHANGES_TO` retained the transition in a limited example. No new permanent form, field or link was justified. Independent categorical agreement is not an accuracy measure. Preserve all raw results and caveats.

### MINI-05 — document-level semantics and typed links (2026-11-25)

- **Context and temporal meaning (M07):** the identical opening sentence denotes an existing state in A (the full 2019 operating period is supplied separately) and the first official opening event in B, with year-level precision. A extraction converted state into event and overextended 2020; C1 B attached “first official” to the museum instead of the opening. Visitor access in 2021 does not date a reopening. The two failure locations must not be conflated. C1 A retained the target distinction but broadened visitor access to general operation.
- **Link endpoints and types (M02–M04):** M04 preserved cause versus sequence and the intended pump; M03A fixed-node L preserved explicit order despite reversed exposition; M03B wrongly proposed a part-of relation from a shared entity. M02 distinguishes identity of events from identity of descriptions; absent identity edges do not encode explicit nonidentity.
- **Attribution binding (M05/M06/T01):** two assignments of propositions to reports by the same speaker produced byte-identical C1 requests. The tested contract did not establish typed proposition-to-specific-report binding; separate dates and generic context links do not establish it. This is a scoped `GAP_CANDIDATE`, not proof of impossibility or justification for a new canonical relation. Different-speaker attribution was representable in a limited T01 reference case. A successful C2 on short textual clauses is not proof of typed binding.
- **Remaining limits:** observation-act attachment, progressive aspect, unresolved ambiguity, group antecedent scope and general extraction reliability are not established (T02/T03/M08). Molecule construction was not tested. The independent review used two staged requests to `gpt-5.5-2026-04-23`, first source-only and then representations and outputs, without coordinator labels; it is not strictly blinded or human gold. Technical blocks are not semantic failures of unexecuted compositions; disagreement between categorical labels and explanations is recorded in the reconciliation. No new field, atom form or canonical link was adopted. `NEXT=NONE` for MINI-05; MINI-06 requires separate authorization.

### MINI-06 — fixed membership versus the same graph

The primary comparison isolated fixed grouping: A received flat atoms, B the same atoms plus explicit links, and C the same linked graph plus fixed molecule membership. Six development cases were tested across three arms and two repetitions (36 generated outputs). Four paired primary repetitions from two cases gave B and C **6/6 full contextual obligations in each pair**. The observed difference was zero with B at ceiling. The reported `[0,0]` bounds vary permitted `UNKNOWN` dispositions, not statistical uncertainty. Across active slots B and C both had 36/36 `FULL` in the first evaluation. The secondary B−A contrast was **34→36/36**, coming from two repetitions of a single case, not independent evidence from two cases. Source-fidelity and naturalness were separate outcomes: only 34/36 outputs received the second evaluation; the two missing C outputs for that case were technically blocked, not semantic failures or zero scores. An initial blinding-selection defect was corrected before unblinding without rerunning model generation or the two evaluation passes. These results do not establish equivalence, performance on larger graphs, or the quality of automatic molecule discovery. Primary records: MINI-06 execution, scientific conclusion, paired comparison, and independent review (internal).

### Real-text representation audit and addressable-expression prototype

The frozen AM001 R2 audit for REAL-TEXT DEV compared two unchanged full source windows against 45 source-defined obligations and seven primary context obligations. The projection audit classified **41 exact, one limited, and three gap-candidate obligations**. Two gaps concerned binding the `offline(SCE)` proposition to the conclusion of the exact diagnosis; the other concerned addressing the two independently represented observations that together support a probabilistic statement. Neither whole window passed representation admission. Generation arms A/B/C, parity and comparative evaluation did not run. This is **`R_BLOCKED / NOT_RUN`**, not a negative grouping result or proof of general inexpressibility.

AM002-EXP-02 subsequently explored `PROPOSITION_REF` and `EXPRESSION_ONLY` in a separate sidecar profile. It tested exact report–content roles, scoped diagnostic operands, and a joint evidence group pointing to the two original observations while preserving the group's support relation. The local output records seven main positive round-trips and 31 negative controls. For the two full windows, the 41 prior exact projections remained intact; the three gaps became candidate exact projections under the experimental profile, while the one limitation remained. The prototype was independently reviewed and accepted for this scoped architecture, code and deterministic result, not as an independent full-window semantic judgment or canonical change.

A separate REAL-TEXT DEV semantic review then checked the experimental projection against the unchanged source windows and criteria: **23/23 in RT01 and 22/22 in RT02** were rated fully represented. The review resolved the earlier limited response-scope case without inferring a precise trigger the source did not establish. This conclusion is about the exact projected inputs to a possible experiment. It does not establish the quality of generated text, a grouping benefit, or readiness to run; the reconstruction experiment remains `NOT_RUN`. No canonical or frozen-profile migration follows. Primary records: the historical R2 audit, the AM002-EXP-02 experiment and compatibility reports, and the separate REAL-TEXT DEV independent semantic review (internal).

## Comparative literature and research directions

The [annotated bibliography](RELATED_RESEARCH_AND_REFERENCES.md) covers atomic claim extraction, decontextualization, semantic parsing and discourse, time and scope, formal legal knowledge, provenance and reconstruction. The [comparative research program](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md) specifies CR-01–09 and a separate LEGAL-01–04 proposal. All new comparisons are `NOT_RUN`; reuse existing evidence before scheduling new cases. The live AM002 roadmap remains the execution authority and must be reconciled rather than replaced. Neither literature review nor completion of MINI-04/05 implies that TS001 or formal gates have run.

The permanent scientific research cycle is problem → literature → architectural comparison → minimal controlled comparison (or reuse of adequate evidence) → scientific conclusion → justified model evolution. UMR is an explicit priority for atom vectorization and document-level semantic relations; LR14/LR15/LR34 guide the CR-03 comparison and separate assessment of node and edge fidelity. See the [comparative program](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md). These are adopted research priorities; new comparisons remain `NOT_RUN`.

### Research roadmap at 25 November 2026 (historical)

This is the state before the staged literature synthesis and MINI-06 execution. The current dispositions are listed above.

MINI-05 (document-level links and contextual interpretation) is completed within scope. The planned progression is its evidence reconciliation with UMR and AnCast++ through the separate AM002-LIT-01 literature program → MINI-06 (molecular discovery, not started) → real-text DEV reconstruction. Literature-stage execution/results are not established by this package. Study UMR (LR14/LR15) and AnCast++ (LR34) as a priority for typed semantic vectors, not as a substitute for the atom model or a numerical embedding requirement. Before preparing MINI-06, map the relevant relation families to the existing contract and reuse available MINI-05/P5/P5R/P7c evidence. Only a demonstrated untested distinction can justify a separate, bounded comparison. The planning deliverable does not imply new executed tests. See the [research sequence](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#research-sequence-and-current-dispositions). Multilingual and legal comparisons remain separate candidates; formal evaluation gates and TS001 are unchanged.

### AM002-LIT-01 S00 — documentation preparation (2026-11-25)

This preparation stage used documentation only. It did not inspect the MINI-04/05 or R1 primary packages available to earlier reviewers; the reported findings and earlier verification scopes were not independently repeated at S00. S00 prepared a project map and evidence inventory (internal) in the full research archive. Preparation status: `PARTIAL` (working plans and primary materials absent); subsequent literature stages `NOT_STARTED`; all new experimental work and independent review `NOT_RUN`. UMR/AnCast++ remain the priority, and MINI-06 remains unstarted in available evidence. This is a preparation record, not a new measured result, test registry or gate decision.

## TS001 — Cross-Source Knowledge-to-Narrative Assembly

**Design prerequisite:** The [Comprehensive Atom Model — Design Candidate](ATOM_MODEL_COMPREHENSIVE_DESIGN.md) proposes atom forms and constraints for review. It is not a TS001 result and does not change the status `NOT_RUN`.

**Question:** Can Noopedia generate coherent, substantively accurate, traceable texts from unordered, differently sourced knowledge atoms, without reconstructing an original article, hiding contradictions, or introducing unsupported meaning?

**Scope:** Initial controlled study of atom-based multi-source assembly for encyclopedia descriptions, historical narratives, and histories of understanding. It tests the [knowledge-atom conceptual model](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md) and the [original-sources / narrative-assembly principles](SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md); it does not automatically establish production readiness.

**Current status: `NOT_RUN`** — a protocol and result-recording contract have been prepared, but no TS001 trial results are represented by this documentation package.

| Subtest | Short name | Primary question | Result |
| --- | --- | --- | --- |
| **TS001.01** | Corpus and input integrity | Are source versions, atom candidates, semantic gold and source independence recorded and verifiable? | `NOT_RUN` |
| **TS001.02** | Order independence | Does shuffling atoms change factual content or only acceptable composition? | `NOT_RUN` |
| **TS001.03** | Template sensitivity | Can the same atom pool yield distinct, valid narrative forms and coverage choices? | `NOT_RUN` |
| **TS001.04** | Cross-source assembly | Can a synthesis use relevant claims from different sources without relying on a pre-existing article? | `NOT_RUN` |
| **TS001.05** | Provenance and citation | Are generated claims actually supported by exact, independently inspectable source evidence? | `NOT_RUN` |
| **TS001.06** | Semantic-constraint preservation | Are negation, modality, time, causality, attribution, conditions and referents preserved? | `NOT_RUN` |
| **TS001.07** | MPOV and changing understanding | Can different perspectives and historical changes be represented without flattening disagreements? | `NOT_RUN` |
| **TS001.08** | Blind comparison | How does atom-based writing compare with a source-direct baseline under independent evaluation? | `NOT_RUN` |
| **TS001.09** | Updates and reproducibility | Does a changed source affect the right outputs without losing earlier evidence and conclusions? | `NOT_RUN` |
| **TS001.10** | Negative and adversarial controls | Does the system reject misleading combinations, missing evidence and false causal or temporal connections? | `NOT_RUN` |

### What counts as a result

For each execution, report **both** claim-level correctness and narrative usefulness, not a single opaque score. At minimum record:

1. Source/corpus manifest, license and access conditions, source/version identifiers, origin families, input atom inventory, unresolved/held candidates and a frozen review set.
2. Execution manifest: code commit if available, models, prompts and parameters, templates, shuffle seeds, exact input hashes, environment and cost/latency when measurable.
3. Atom-level source-support and coverage denominators; generated factual claims with claim→atom→SAS/CIN/SPP→source version/evidence trace, including unsupported claims.
4. Fidelity errors (referent swaps, polarity, modality, condition, time, causation, attribution), omissions, contradictions and citation failures.
5. At least two separately assessed outputs for each required template, blinded evaluators, disagreements and adjudication records, and comparison with the declared baseline.
6. Result for **each** TS001 subtest: `PASS_SCOPED`, `PARTIAL`, `FAIL`, `INCONCLUSIVE`, or `NOT_RUN`; separately state the global disposition and what remains untested.

The test program requires documented case selection, controls, review instructions, acceptance criteria, and a traceable result record for each run. A defined protocol is **not a test result**.

### Mandatory publication and revision rule

**Every concluded TS001 run, including a failed, partial, or inconclusive run, must be recorded in the published documentation:**

1. **`docs/RESEARCH_TESTS_AND_RESULTS.md` (this file):** set the global status, populate every subtest's result, summarize measured denominators, failure modes, limitations and evidence links; record exact run IDs and the assessed source/code/model scope.
2. **`docs/SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md`:** update the TS001 evidence section with what the run establishes or fails to establish about unordered, cross-source narrative assembly. Do not describe a hypothesis as proven.
3. **`docs/KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md`:** record any demonstrated implications for logical atom structure or unresolved representation gaps. Do not turn a small pilot into an unreviewed permanent-schema change.
4. **`docs/TECHNICAL_FOUNDATIONS.md`:** update the tested implementation boundary and constraints, if the run actually tested them.
5. **Evidence retention:** retain complete test inputs, independently reviewed outputs, negative controls, and exact run manifests so the published summary can be audited.

The summary must distinguish **source fidelity, source support, epistemic warrant, narrative coherence and product readiness**. A passing presentation test cannot automatically authorize world-fact verification, schema modification or production release. Do not delete negative controls or replace the baseline after viewing results without documenting an explicitly new run.

### Result summary — pending experiment

| Measure | Observed | Interpretation |
| --- | --- | --- |
| Tested real source cohorts | Not run | No real corpus evaluated under TS001. |
| Evaluated generated outputs | Not run | No blinded comparison measured. |
| Claim-level source support | Not measured | Cannot infer factual accuracy. |
| Evidence/citation integrity | Not measured | Cannot infer traceability in generation. |
| Semantic constraint violations | Not measured | Cannot infer safe reconstruction. |
| Essential content coverage | Not measured | Cannot infer completeness. |
| Independent narrative-quality scores | Not measured | Cannot infer coherence. |
| Global TS001 conclusion | **`NOT_RUN`** | Protocol prepared; empirical conclusion pending. |

See also [documentation evidence boundaries](DOCUMENTATION_SCOPE.md): implementation status, experimental success and philosophical ambition are distinct categories.

## AM002-LIT-01 S01 — literature analysis (2026-11-25)

`RESEARCH_DONE / COMPLETE_SCOPED` (literature only). LR14 and official companion materials studied as recorded in source notes (internal); six published/guideline examples and a separate illustrative museum analysis distinguish node, assertion, event identity, temporal attachment and cognizer commitment. The report and proposed comparisons are internal. S01 did not have the corpus files or the primary MINI records. No new model requests, human gold, independent review, benchmark or experiment (`NOT_RUN`); MINI-04/05 and AUTOQA historical statuses/results unchanged. No change to schema, frozen AM001, vector inventory or gates. S02 had not started at that point.


## AM002-LIT-01 S02 — comparison of UMR relations (2026-11-25)

`RESEARCH_DONE / COMPLETE_SCOPED` for LR15 reading and CR-03/LIT-B design comparison; frozen runtime/primary evidence `PARTIAL`. The internal report includes a 38-mechanism comparison, a pipeline comparison, and notes on molecule design. LR15 reported results are external parsing metrics, not Noopedia measurements. MINI-05 M02–M04 scoped findings are reused for planning; M05 specific report/content binding and M07 E/C1 failure locations retained, no new adjudication. No new experiments or independent review (`NOT_RUN`), no human gold, no change to frozen AM001/MINI records/gates. No molecule experiment. MINI-06 had not started at this stage. The comparison informed its design but did not establish readiness to run.


## AM002-LIT-01 S03 — AnCast++ literature and evaluation proposal (2026-11-25)

`RESEARCH_DONE / COMPLETE_SCOPED` (LR34 FULL_TEXT, analytical method); primary Noopedia evidence and frozen-contract completeness PARTIAL. The report, evaluation method, and design notes are internal. Six manual ILLUSTRATIVE_DEV contrasts are definitions, not new model runs or human gold. The reported external parser scores are not Noopedia measurements. Preserve MINI-04/05 closed scope and E/L/C/B/D counts; no recomputed scores from incomplete evidence. New experiments and independent review NOT_RUN; no AUTOQA-04, new gate or MINI-06 execution. The comparison informed planning but was not sufficient to start MINI-06.


## AM002-LIT-01 S04 — contextual atomization literature (2026-11-25)
`RESEARCH_DONE / COMPLETE_SCOPED` for selected LR05 reading and design comparison; primary evidence and exhaustive appendix reading PARTIAL. Report (internal), crosswalk (internal), routing (internal). M07 A extraction and B reference reconstruction errors remain distinct; T04B unresolved readings not certified by EXACT_MATCH. No new calls, human gold, independent review or tests (`NOT_RUN`). No changes to AM001, MINI-04/05, AUTOQA or gates.


## AM002-LIT-01 S05 — MinIE (literature-only, 2026-11-25)

`RESEARCH_DONE / COMPLETE_SCOPED` for LR09/LR47 reading and design mapping. The S05 report, proposal on operators and granularity, design comparison, and proposed tests are internal. External scores are not Noopedia measurements; 7 manual ILLUSTRATIVE_DEV contrasts are not experimental cases or human gold. Primary MINI and frozen contract unavailable; historical summaries retained without new adjudication. T02 onset/continuation collapse is an E issue, not proof of universal R failure. M05 remains the existing scoped gap candidate. No new experimental calls, independent review, schema/field/V-ID, gate or historical result changes. All proposed comparisons remained `NOT_RUN`.


## S06 — AM002-LIT-01 temporal semantics (literature only, 2026-11-25)

LR19 MATRES main text and LR49 appendices support the distinction between start-point ordering and full intervals, and between anchorability and actual occurrence. S06 report (internal) records five illustrative topics, source locators and limits; the internal temporal comparison and proposed tests distinguish design analysis from empirical support. Existing MINI-04/05 summaries are reused for T02/T04B/M08, state transition, M02/M03/M04/M05/M06/M07; no original payloads reviewed or metrics recalculated. V03 endpoint-role ambiguity and remaining interval/observation/scenario contrasts are research questions, not new verified failures. No new tests or independent review (NOT_RUN); frozen runtime UNVERIFIED. Historical results/statuses/gates unchanged. No AUTOQA-04 or MINI-06 run.


## AM002-LIT-01 S07 — literature record (2026-11-25)

Scoped review of LR01 LegalRuleML and LR02 abstract, not an experimental run or legal verification. `RESEARCH_DONE / COMPLETE_SCOPED`; standalone XML and primary/frozen evidence `PARTIAL`. 26 analytical mappings; five official examples reviewed as published Annex F excerpts. The report and proposed tests are internal. Existing M05 binding gap and M08 group-scope limits retained; no new conclusion about frozen expressivity. One conditional priority contrast deferred pending reuse audit. All new experiments and independent review `NOT_RUN`. Historical MINI-04/05 and AUTOQA records, G1a/G1b and LEGAL-01–04 unchanged; no new form or vector.


## AM002-LIT-01 — S08 synthesis (2026-11-25, literature record)
`RESEARCH_DONE / COMPLETE_SCOPED` for the literature synthesis; primary experiment/runtime/working-plan verification `PARTIAL`. Final report (internal), synthesis (internal), UMR-to-molecule map (internal), future research (internal). All seven analytical reports and 175 mappings retained; 57 consolidated groups, not experimental outcomes. Existing M05 scoped GAP_CANDIDATE, M07 A:E/B:C1 and T02 E loss retained, no new adjudication. V03 endpoint/point-role and group/operand interpretation unresolved. MINI-04/05 closed scoped; AUTOQA-02/03 autonomy NOT_READY; G1a frozen, G1b paused. MINI-06 ready only for scoped planning, not freeze/run. No new model calls, human gold, experiment, independent review or recomputation; no changed AM001, V01–V23, YAML or gates. Not AM002 completion. Historical claims of earlier archive checks refer to earlier editors, not S08 raw verification.


## LIT-C — targeted literature supplement (2026-11-26)

**Integration at the literature stage (historical):** merge and preservation checks (internal). At the time of integration, the follow-up MINI-06 protocol (internal) was `DRAFT / NOT_RUN`, for design review only. The later completed run is recorded in the MINI-06 results above. No change to the status of AM002 or any historical run; design review (if completed) is not evaluation of new model outputs.

`RESEARCH_DONE / COMPLETE_SCOPED` for DisSim/WebNLG reading and comparison; broader LIT-C sources remain unread. No new experiment, independent review or runtime verification. Report (internal); protocol input (internal); EXP-01 (internal). Existing evidence reused: P5R synthetic weak/held and state controls, MINI-04/05 scoped failures, P7c-E distinct discourse errors and absence of independently scored semantic gains. At this stage MINI-06 was `COMPARE_PROPOSED / NOT_RUN`, ready for restricted protocol design only; the later scoped pilot is reported above. No changes to historical results, AM001, AM002 overall state, AUTOQA or gates.
