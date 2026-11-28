# Noopedia — Comparative research program for semantic decomposition and composition

**Status:** an evolving research program. Treat a named comparison as `NOT_RUN` unless the [results registry](RESEARCH_TESTS_AND_RESULTS.md) records execution for that exact scope. The fixed-membership MINI-06 pilot, real-text representation and reconstruction studies, and AUTONOMOUS R1–R11 are scoped evidence, not executions of the full comparison program. This program supplements the [research evidence registry](RESEARCH_TESTS_AND_RESULTS.md) and the [annotated bibliography](RELATED_RESEARCH_AND_REFERENCES.md). It does not authorize execution, a schema extension, a product release, or an autonomous verifier. The research question is whether independently addressable knowledge atoms and their dependencies preserve the meaning of sources well enough to support new presentations of knowledge.

**Current navigation.** [Standing research programme](#project-wide-research-agenda) · [meaning preservation](#preservation-route) · [literature workflow](RELATED_RESEARCH_AND_REFERENCES.md#living-register).

The [standing project-wide programme](#project-wide-research-agenda) extends the original semantic comparisons to inquiry, sources, changing perspectives, collaboration and discovery. Use the [route table](#routing-the-19-proposed-dossiers) to locate the responsible study.

## 1. Semantic content is contextual; the atom is not a text segmentation rule

A source sentence, a source assertion (SAS), its contextual interpretation (CIN), and a normalized proposition (SPP) are distinct. A single atomic representation may depend on several sentences, a definition, a table header, an earlier referent or a later disambiguation. Several atoms may share the same evidence, and several evidence spans may jointly support one atom. The design preserves the original wording, attribution and exact evidence for inspection where access is permitted. This repository does not include the underlying source captures.

Consider the sentence “The museum was opened in 2019” (Russian: *V 2019 godu muzei byl otkryt*). The Russian wording can denote an opening event or an open state. If the surrounding text says that visitors were admitted in 2018 and throughout 2019, the state interpretation is supported. If the text explicitly identifies the first official opening in 2019, the event interpretation is supported. Without sufficient context, do not choose one interpretation merely because it is grammatically plausible.

An occurrence in a year, a state observed in that year, and a state explicitly valid throughout the year must remain distinct. The date of a transition is not the same as the date of an observation, a validity interval, a report, or the creation of a source. A sequence of states may support an inferred change under stated identity and temporal assumptions, but does not identify the exact transition date or exclude intervening changes. A genuinely unresolved reading must be held or represented as a scoped alternative, not converted into an unconditional world proposition. This is a semantic requirement, not a demand for a particular new field.

## 2. Comparative directions and routing

The reference IDs in the table resolve to [Related research and references](RELATED_RESEARCH_AND_REFERENCES.md). A direction can be addressed by existing experiments and stored evidence; do not count a reference or a proposed fixture as an executed test.

| Direction | External references | Test question and comparison | Routing |
|---|---|---|---|
| CR-01 Context and ambiguity | LR04–LR06, LR09 | Sentence-only vs full-fragment input where useful; explicit evidence span for supplied context; correct resolution vs retained ambiguity vs unsupported disambiguation | MINI-05 M01/M07/T03; additional comparison only if existing evidence insufficient |
| CR-02 Logical scope and granularity | LR09–LR10, LR12–LR13, LR16, LR21, LR23, LR26, LR33 | Compare supported atomic/compound representations of nested negation, modalities, quantification and conditional scope; prohibit false promotion of a subexpression | MINI-04 evidence first; MINI-05 M08 for group scope; T04 was proposed but not executed; targeted follow-up if unresolved |
| CR-03 Document-level semantics and atom vectors (priority) | LR14–LR15, LR17–LR20, LR34 | UMR sentence/document graphs; shared participants and events, temporal/modal dependencies, report-to-content binding; endpoint and relation fidelity; full extraction vs links on fixed reference nodes | MINI-05 completed E/L evidence (L on six cases); reuse before any bounded UMR comparison |
| CR-04 Time and change | LR01, LR18–LR19, LR31 | Event occurrence, state validity, observation, report and partial order; known granularity vs unknown endpoints | MINI-05 M03/M06/M07/T02/T03; reuse MINI-04 |
| CR-05 Molecules and rhetorical structure | LR06, LR11, LR20, LR25–LR26 | Flat atoms vs atoms plus links vs molecules, on the same admitted atom set, evidence budget and composer; distinguish rhetorical association from factual relation | MINI-06 after MINI-05; reuse P5/P5R/P7c |
| CR-06 Reconstruction and coverage | LR07, LR22–LR24, LR27, LR30 | Compare independent reconstruction from reviewed vs extracted atoms, completeness, support, operator/role fidelity, ordering and purpose; no original text in composer | real-text DEV continuation; use P6/P7 and avoid duplicate replay |
| CR-07 Provenance and retrieval | LR08, LR25, LR28–LR29, LR32 | Source support vs world verification, per-atom vs shared evidence retrieval, provenance of context, no false independence or unsupported shared evidence | deferred unless a concrete bottleneck/failure is measured; distinct from TS001 |
| CR-08 Cross-language semantic invariance | LR13–LR17 | Independently reviewed RU/EN/FR paraphrases and minimally distinct controls; separate semantic representability, E/L/B, representational matching, and source-free realization | [AM002 AUTONOMOUS R10](RESEARCH_TESTS_AND_RESULTS.md#cr-08--am002-autonomous-r10) (`RESEARCH_DONE / SCOPED_MIXED_RESULT / ACCEPT_SCOPED`, owner, exact R10); further research not started. No claim that referenced corpora cover these three languages |
| CR-09 Normative and legal semantics | LR01–LR03, LR21, LR23, LR31–LR32 | Scope, exceptions, norm validity, authorities, interpretation, reparation, normative vs factual event and rule execution | separate LEGAL-01–04 proposal below |

### CR-03 priority: UMR and vectorization of knowledge atoms

UMR is a high-priority comparative research direction for Noopedia's typed directed atom vectors and document-level semantics. [Bonn et al. (2024)](https://aclanthology.org/2024.lrec-main.229/) distinguish local semantic graphs from a document graph carrying cross-sentence coreference, temporal and modal dependencies. [Chun and Xue (2024)](https://aclanthology.org/2024.textgraphs-1.3/) investigate obtaining these graphs separately. [Sun, Chun and Xue (2025), AnCast++](https://aclanthology.org/2025.findings-acl.1008/) evaluate sentence graphs and three document-level dependency families. These leads were initially identified from the published abstracts. S01–S03 below record subsequent reading and comparison. They are not reproduced results or proof of equivalent Noopedia constructs.

The comparison should first distinguish four layers: (1) semantic structures within atoms, (2) typed, directed links between precisely identified atoms/entities/events or addressable expression components where the current contract permits, (3) context-bounded molecules, and (4) optional numerical embeddings for discovery and retrieval. UMR directly motivates the graph-structural comparison, not a numerical embedding representation. Similarity scores alone must never establish a semantic edge, identity, support, causation or entailment.

| UMR-related question | Noopedia comparison to investigate |
|---|---|
| Entity and event coreference | Shared identity vs distinct referents; distinguish coreference, proposition equivalence and topical similarity. Reuse existing composite addresses and identity rules first. |
| Temporal dependencies | Event vs state vs observation/report time, relative order, unknown boundaries; distinguish asserted ordering from narrative order and inferred closure. |
| Modal dependencies | Which source or conceiver holds which degree of certainty about which proposition/event; distinguish attribution from factual assertion and confidence of the extractor. |
| Graph endpoints and direction | Check correct target, argument/role, polarity, scope, direction, provenance and valid inverse semantics. A generic context link does not prove precise attachment. |
| Graph extraction and assessment | Compare joint extraction (E) with fixed-node link extraction (L); separately measure node/content errors, edge errors and reconstruction. Use AnCast++ as a methodological reference, not a ready-made Noopedia validator. |
| Molecule formation | Investigate which verified edges require dependency closure and which only aid navigation; no automatic merge from coreference or similarity alone. |

First map actual UMR relation definitions and graph examples to the frozen Noopedia contract and existing V01–V23 candidates, marking `EXACT / PARTIAL / NOT_EQUIVALENT / UNVERIFIED / GAP_CANDIDATE` with evidence. A UMR node need not be a Noopedia atom, and a UMR edge need not be a Noopedia vector; use an explicit endpoint and scope crosswalk. Reuse MINI-04/05 and P5/P5R/P7c cases where sufficient. If a genuine gap remains, propose one small DEV comparison on identical semantic obligations and fixed nodes, with wrong endpoint, reversed relation, unsupported identity and false modality/chronology controls. Report each relation family and source support separately; do not infer new rules from graph transitivity without justified semantics and provenance. Route findings to MINI-06 only as input to planning. MINI-05 is closed; no changes or reruns without a separate authorization. No schema, catalog, implementation or embedding-index change is authorized.

### Research sequence and current dispositions

The research program follows the evidence-driven sequence below. Literature comparison is part of planning each substantial semantic question, not a separate exhaustive replication program. Dates in the literature-stage notes below describe their historical planning scope. This table distinguishes those plans from subsequent completed or blocked studies.

| Stage | Required research outcome before proceeding |
| --- | --- |
| MINI-04 — completed within scope | Retain the final map of representability, extraction and composition, including unresolved scope, observation-time and report-content attachment. Do not reopen completed experiments merely to compare literature. |
| MINI-05 — completed within scope | Retain 11 DEV pairs, 22 cases, 60 local calls and two-stage independent review. M05 report-content binding remains a scoped gap candidate; M07 locates different E/C1 errors in context-sensitive event/state/period representation. Use the [recorded results](RESEARCH_TESTS_AND_RESULTS.md) and edge audit for CR-03/04; no rerun. |
| UMR comparison / transition to MINI-06 | Document the mapping of UMR node/edge and document-level semantics to existing atom addresses and vector candidates, with separate evaluation of entity/event coreference, temporal relations, modal/attribution attachment and relation direction. Reuse evidence from MINI-05 and earlier structural pilots; propose an additional controlled test only for an evidenced residual question. This is a required planning deliverable, not an automatic new run or a schema decision. The scoped staged literature comparison (UMR structure and vectors, AnCast++, Claimify, MinIE, MATRES, LegalRuleML, synthesis) was completed; these analytical mappings are not runtime validation. |
| MINI-06 — fixed membership, completed within scope | Compare flat atoms, linked atoms, and the same linked graph with fixed grouping. The pilot observed no added contextual coverage at the ceiling. The [MINI-06 results](RESEARCH_TESTS_AND_RESULTS.md#mini-06--fixed-membership-versus-the-same-graph) do not establish equivalence, automatic discovery quality, or transfer. |
| Historical real-text DEV audit — R_BLOCKED / NOT_RUN | Frozen R2 (internal) on the two unchanged windows found gaps in typed diagnosis-result binding (RT01) and the operands of joint evidential support (RT02). It did not test a membership effect. The historical result stands. |
| AM002-EXP-02 — addressable expressions (accepted scoped prototype) | `PROPOSITION_REF`/`EXPRESSION_ONLY`, typed `COMPOUND AND` operands and existing V13 distinguish the M05, RT01 and RT02 targets. The prototype comparison retained all 45 obligations, with three candidate exact projections and one limited case. The accepted prototype is not a canonical migration. |
| Real-text DEV — C1 EXP-02/1 `RESEARCH_DONE / COMPLETE_SCOPED / ACCEPT_SCOPED` | Scoped readmission covers 45/45 obligations and seven primary context obligations. C differs from B only in presentation of fixed membership, in groups of two or three in two 24-record graphs. After two incomplete automated eligibility procedures, an explicitly authorized reconciliation of four disputed packets preserved three original independent blind reviews and led to two component adjudications before unblinding. C−B showed 14→14/14 primary CTX and 88→88/90 FULL_ALL at the observed ceiling, not equivalence. B−A showed 83→88/90 FULL_ALL (+5.56 percentage points; +3.33 with raw grades). Two technical repeats per case are not independent evidence. Frozen R2 remains blocked; a separate owner mandate permits only a scoped C2, not formal validation or broader transfer. |
| Real-text DEV — C2 AUTO R1 scoped negative result | All four frozen E/L trials produced raw artifacts; no graph passed B, and neither reconstruction nor source fidelity was measured. The scoped resolver remains usable on synthetic controls. Sectioned reporting preserves E grades, link applicability and missing links, technical blocks and reviewer uncertainty. Targeted provenance and role tests do not replace the baseline. Narrative goals and molecular retrieval are separately designed, without a new model series. |
| Conditional follow-ups | LIT-E multilingual invariance; LIT-F LEGAL-01–04; LIT-G retrieval only on a concrete measured question. Formal validation/holdout and TS001 retain independent gates. |

For each research question, record the literature and access level, current contract, available evidence, remaining distinction, proposed minimal comparison (if necessary), conclusion and its scope. The UMR comparison must be available before freezing a new molecular experiment; it must not change an already frozen MINI-05 or reopen its transfer cases. No new field, relation, test run, or deployment follows merely from the literature mapping. If the live status is newer than this planning snapshot, preserve it and apply the research principle to the next open question.

### AM002-LIT-01 — S00 literature preparation (2026-11-25)

S00 inventoried the documentary evidence and set priorities: UMR (LR14/LR15), document-level typed semantic vectors, and AnCast++ (LR34). Preparation was `PARTIAL`: the working plans, first-hand MINI archives, and frozen contracts were not re-audited at that stage. The AM002-LIT-01 working archive (internal) retains the baseline. Steps 01–08 were then unstarted; the later analytical results are recorded below. S00 conducted no experiment and did not change schemas, relations, or admission requirements.

## 3. LegalRuleML comparison (research candidate, not a schema crosswalk certified by code)

LegalRuleML 1.0 provides a legal-rule representation standard, including context targeted to expressions and rule parts, rule strength and priorities, time-dependent legal statuses, legal sources and alternatives. LR02 addresses conversion to a reasoning formalism; The historical LR03 annotation describes an LLM-based intermediate representation for building regulations; the journal method was not reverified in the publication metadata check. See the bibliography for evidence levels and version-specific limitations.

| LegalRuleML construction | Existing Noopedia design to examine first | Required contrast / caveat |
|---|---|---|
| Prescriptive vs constitutive vs factual statements | `CONDITIONAL`, `RELATION`, `ATTRIBUTE`, modality, provenance | Obligation to act is not occurrence; definition is not a command |
| Obligation, Permission, Prohibition, Right | Proposed `DEONTIC_REQUIRED`, `DEONTIC_ALLOWED`, `DEONTIC_FORBIDDEN`, bearer/roles and scoped clauses | Permission is not obligation; right may involve duties of another party. Do not equate all four with the same unary modality. |
| `Association`, `Context`, `toTarget`, `inScope` | Existing qualifier scope, addressable expressions, typed vectors, evidence | Swap the target while keeping values fixed; `REQUIRES_CONTEXT` does not certify content binding |
| `Alternatives` | SAS/CIN/SPP, interpretation alternatives, status and MPOV projection | Alternative readings of the same source differ from viewpoints of different authors; unresolved alternatives are not all established |
| `TemporalCharacteristic` | Temporal qualifiers and evidence | Effective period, applicability, repeal/suspension, event/report time are not interchangeable |
| `Override`, defeasible strength and defeaters | Conditional structure, qualified relationships, inference/support status | `QUALIFIES` alone is not an executable priority or defeater; identify an unambiguous rule or hold the result |
| `Reparation` and penalties | Conditional relations and source-scoped statements | Violation and consequence are distinct from the original obligation; do not infer a violation from the norm |
| `LegalSource`, authority, jurisdiction and roles | Source registry, SAS/CIN/SPP, scoped roles and source version references | Distinguish author, formalizer, issuer, interpreter, jurisdiction and valid version. Do not confuse provenance with authority. |

### Legal comparison sequence (NOT_RUN)

- **LEGAL-01 — literature and representability review:** inspect the official specification sections and normalized examples, especially deontic, temporal, alternatives, context and defeasible cases; record a construction-by-construction crosswalk against actual frozen AM001 and the proposed design. Mark unsupported or unverified mappings rather than adding a new field. Inspect the source-to-rule correspondence and licensing. Output: `LEGAL_CROSSWALK` and a small list of non-redundant counterexamples.
- **LEGAL-02 — controlled representation:** choose up to eight short examples, with explicit source spans and contrast variants that swap only scope, validity, bearer, priority, or context. Separate manually constructed representation from automatic extraction. Reuse the same general-purpose atoms and existing permissible qualifiers; no special legal schema by default. Output: expressivity matrix and negative controls.
- **LEGAL-03 — comparative LLM encoding:** on the same pinned legal inputs, compare direct LegalRuleML encoding, SIR-inspired intermediate encoding, and Noopedia atoms→LegalRuleML. Require the same semantic obligations and controlled model/input/budget settings, independently evaluate rule scope/roles/conditions and provenance, and report structural validity separately. Do not label the SIR-inspired comparator a reproduction of LR03 unless the method and settings actually match. Use held-out clauses only with prior authorization and a frozen protocol.
- **LEGAL-04 — round trip and interoperability:** test existing representation→LegalRuleML→representation and independently compare generated text to source obligations; quantify partial mappings and unmappable constructs. If investigating execution, choose a separately specified reasoning engine and explicit case facts; XML/RELAX NG validation is not execution, and execution is not legal advice. No real compliance decision is authorized by this proposal.

The legal domain is a high-value stress test of semantic fidelity, not a restriction of Noopedia's general-purpose knowledge model. The same results may inform a separate study of large language models in law, provided that the legal corpus, jurisdiction, versions and expert requirements are reported separately.

## 4. Shared methodology and decision gates

**R:** independently construct source-obligation representations using the frozen contract; classify `REPRESENTABLE`, `PARTIAL`, `AMBIGUOUS_CONTRACT`, `UNVERIFIED`, or `GAP_CANDIDATE` with a minimal counterexample. **E:** automatic extraction; measure completeness and support separately. **L:** on selected cases, hold nodes fixed and check typed link endpoints, role, direction, scope and evidence. **C1/C2:** independent composition from reference/extracted inputs without original source text, expected reconstruction, or hidden labels; check fidelity to the actual input. **D1/D2:** compare the result to the original, distinguishing exact text from semantic paraphrase. **J:** independent source-first review, then review of representation and outputs, without previous coordinator diagnoses.

For each case record first loss, downstream consequences, technical status and independent semantic verdict. `EXACT_MATCH` verifies text identity deterministically but does not prove atom/edge equivalence. Structural validation and source anchors are necessary but insufficient for semantic fidelity. Keep unknowns, blocking and unavailable outcomes separate from failures and successes. Report coverage and source support, attachment accuracy, unsupported additions, scope/role/time errors, coherence and cost separately, with denominators and case IDs. For contrast pairs require the distinguishing obligation to survive, not merely high average lexical similarity.

Start with the minimum non-redundant DEV cases and immutable baseline. Reuse existing evidence where adequate. Do not derive new permanent types from a single ambiguous sentence or an extractor/renderer failure. Follow the existing AM002 promotion requirement (at least three independent counterexamples across two domains where feasible; existing means tried first, isolated candidate, negative controls, comparative evidence and explicit approval). Neither MINI completion nor literature review authorizes P8/P9, formal validation/holdout, TS001, or product integration. G1b and any human/expert gates remain distinct. Model review is not a human reference judgment. Reserve human annotation for cases where it is needed to establish a reference or resolve a disagreement.

### 4.1 Permanent scientific research cycle

For every substantial new semantic or architectural research question, use this recurring process (including when preparing a new research series):

```text
Identify a semantic problem or reproducible counterexample
  → Study existing scientific approaches and available evidence
  → Compare with the current Noopedia contract and prior results
  → Reuse sufficient evidence or conduct a minimal controlled comparison
  → Record the scientific conclusion, including negative/uncertain findings
  → Refine the model only where evidence warrants it and approval exists
  → Reassess new questions as the research evolves
```

Record the problem, references and access level, mechanism, applicability, previous evidence, minimum distinguishing test, outcome and next decision. The literature review is a continuous input to scientific work, not a separate mandatory experiment for each citation. Compare before implementing; distinguish representability, extraction, linkage and composition defects. Preserve frozen baselines and maintain the existing single roadmap/registry. A reference, hypothesis or approved research priority is not evidence of execution or permission to alter the canonical model.

## 5. Expected research output

A source-grounded map of expressivity and failures; comparison cards per direction with reference, reproducible case, baseline, measure and limitations; a proposal to reuse, refine, reject or defer a mechanism; and a versioned evidence package. Publish observed findings in the existing thematic documentation and [research register](RESEARCH_TESTS_AND_RESULTS.md). Keep operational plans and restricted materials outside the public checkout. State what evidence is available and label hypotheses and unresolved claims as such.

## S01 — UMR structural comparison (2026-11-25, research update)

AM002-LIT-01 S01: `RESEARCH_DONE / COMPLETE_SCOPED` for source-grounded structural reading and analytical mapping; S00 remains `PARTIAL`. In the UMR-priority CR/LIT work, preserve endpoint type and address independently of relation label: referent, event, expression and assertion are not interchangeable. The graph can encode shared participants, temporal relations and commitment of a cognizer without implying equivalence or truth of claims. Compare LR14 and version-specific LR35–LR41; LR43/44 corpus files unavailable. S02 must examine vector mapping and direction, report-to-specific-content binding (existing MINI-05 M05 gap), explicit versus inferred edges, temporal attachment (T04B/M07), and molecule dependency closure; do not use graph similarity as proof. LR15 pipeline and LR34 evaluation remain future readings. See S01 report (internal) and preliminary crosswalk (internal).

S01 used summaries of the MINI studies rather than their primary records. It proposed a comparison conditional on checking the primary evidence, but did not run it or change the atom forms, vector catalog, frozen system, or acceptance rules.


## S02 — UMR vector comparison (CR-03/LIT-B, 2026-11-25)

`RESEARCH_DONE / COMPLETE_SCOPED` for the available literature and design mapping; primary experimental and frozen-contract verification remains `PARTIAL`. The extended crosswalk (internal) maps 38 mechanisms to precise endpoint planes, direction, scope, existing forms/roles and V01–V23, inverse and molecule policy. UMR's temporal `:depends-on` is not V11; entity/event coreference is not claim equivalence; modal source/target and report-to-specific-content binding require distinct semantics. The source determines the unit of meaning, which need not fit in a single sentence or inherit the source's order. Reuse the scoped documented MINI-05 M02–M04 results and M05/M07 failure localization rather than rerunning them; raw payload and P5/P5R/P7c reconciliation remain pending. No new V-ID, schema or test execution. The S02 report, molecule design notes, and conditional test proposal are internal.

The map informed the MINI-06 design but did not establish readiness to run. Exact expression, attribution, and time endpoints, grouping rules, reciprocal link integrity, and the comparison with AnCast++ still needed review at this stage. S02 ran no experiments and did not undergo independent review.


## S03 — AnCast++ methodological comparison (CR-03, CR-05 / LIT-B–C, 2026-11-25)

`RESEARCH_DONE / COMPLETE_SCOPED` for LR34 and analytical evaluation mapping. Distinguish R expressibility, E content and end-to-end relations, L on fixed addresses, B technical integrity, C1/C2 fidelity to input and D to source. In E establish node/identity/scope correspondence independently of preferred edge matches; include missing-endpoint obligations in end-to-end counts, and separately identify any conditional aligned-node subset. In L keep the reference nodes fixed. Count one logical vector, not its two half-links; separate direct from permitted derived relations, and graph agreement from source support/coverage. Report family denominators, case IDs, unresolved and blocked items, N/A empty denominators, and whole admissible reference readings. No new thresholds, aggregate gate or autonomous judge. EXACT_MATCH is restricted to D text identity.

The internal S03 report includes the evaluation method, a 22-mechanism map, and MINI-06 design notes. S01–03 informed planning but did not establish readiness: the review had not examined the primary MINI-05 E/L audits, the exact endpoint, grouping, and projection rules, or the original P5/P5R/P7c evidence. Reuse those studies where they already answer the question. To isolate the effect of grouping, hold the admitted atoms and links constant between the linked-atoms and molecule conditions.


## S04 — Claimify: contextual atomization (CR-01, CR-02, CR-06/07; 2026-11-25)
Report (internal) and proposed guide (internal) distinguish source-defined units from sentence segmentation, source-obligation coverage from output support, unresolved readings from missing parameters, and contextual references from independent assertions. M07 and T04B already establish the target problem in recorded scope; no duplicate test proposed. A late-context/partial-ambiguity residual is deferred until M01/T03 and earlier maps can be inspected. The literature comparison was completed within scope; appendix and primary evidence coverage were partial. S04 did not run the proposed comparisons or establish readiness for MINI-06.


## S05 — MinIE: logical scope and granularity (CR-02, CR-01/06/07; 2026-11-25)

S05 report (internal), operator and granularity proposal (internal), crosswalk (internal), candidate routing (internal). `RESEARCH_DONE / COMPLETE_SCOPED` for LR09/LR47 and analytical design comparison; primary/frozen evidence remains PARTIAL. MinIE's local-clause criterion is narrower than full-source fidelity: keep source-defined scope, obligations and evidence rather than optimize words or independently admit nested operands. Reuse MINI-04 T02/T04B/M08 and MINI-05 M05/M07 documented findings; group scope remains unresolved. No duplicate contrasts. The modality and negation comparison was deferred until the original maps can show a distinction not covered by earlier tests. S05 did not change the admission rules or establish readiness for MINI-06.


## S06 — MATRES: temporal semantics (CR-04; 2026-11-25)

`RESEARCH_DONE / COMPLETE_SCOPED` for LR19 and the analytical crosswalk; primary/frozen evidence remains PARTIAL. Distinguish comparison of event starts from entire interval precedence, anchorability from actuality, observation and reporting clocks from occurrence/validity, and temporal order from source sequence. Connect to CR-03 vector semantics, CR-05 evaluation, LIT-B/C document relations and grouping, and LIT-D reconstruction fidelity. V03 point-role semantics remain CONTRACT_AMBIGUITY until the exact frozen contract is inspected; no new V-ID or fields. Reuse MINI-04 T02/T04B/M08/state-transition and MINI-05 M02–M07 documented findings in their scope. Residual interval-bound, observation-target and scenario controls DEFER/NOT_RUN until primary maps establish uncovered distinctions; existing M05 gap not duplicated. S06 report (internal), 23-mechanism map (internal), temporal obligations (internal), routing (internal). S06 did not run an experiment, undergo independent review, or establish readiness for MINI-06.


## AM002-LIT-01 S07 — LR01 / CR-09 legal semantics (2026-11-25)

`RESEARCH_DONE / COMPLETE_SCOPED` for selected literature; standalone examples and primary evidence `PARTIAL`. S07 report (internal), semantic crosswalk (internal); legal research plan (internal). LR01 selected sections and Annex F published excerpts for five examples; LR02 abstract only; LR03 not read. Preserve norm vs actual occurrence, rule/operand addresses, authority, jurisdiction, validity, exceptions, priority and competing interpretations. Reuse documented MINI scope; M05 remains the previously recorded GAP_CANDIDATE. Conditional priority-swap contrast `DEFER / NOT_RUN` pending exact frozen contract and evidence deduplication. S07 is scoped planning input to the **existing** CR-09 LEGAL-01–04 sequence; does not start or close LEGAL-01. All LEGAL tasks, MINI-06, AUTOQA-04 and formal validation remain unexecuted by S07; no changed gates or canonical schema. This stage did not assess the operational plans.


## S08 — final scoped literature synthesis and next research (2026-11-25)
This dated update supersedes prior literature-progress snapshots only. AM002-LIT-01 literature: `RESEARCH_DONE / COMPLETE_SCOPED` (S01–07 and synthesis); S00 and primary-evidence/operational-plan reconciliation remain `PARTIAL`. See synthesis (internal), unified map of 57 analytical groups from 175 original mappings (internal), next research proposal (internal). CR-01/02/03/04/05/06/07/09 findings integrated; CR-08 future. CR-03/LIT-B is `READY_AS_SCOPED_PLANNING_INPUT`, not ready to freeze/run MINI-06. Priorities: (1) M05 specific report-content and operand/group binding, first audit saved projection; (2) time point roles and observation scope, clarify V03 before repeating cases; (3) controlled molecule comparison A atoms/B same atoms+links/C same B plus grouping, no original text in composer. Reuse MINI-04/05 and P5/P5R/P7c before any new case. Targeted LIT-C DisSim/WebNLG not yet read, plus other sources only as needed. Fixed atom/link/evidence sets and equivalent budgets are required for B/C; report coverage, closure, forbidden members, overlap, false merges, C/D and costs separately. The proposed sequence is not a record of tests run. S08 did not run AUTOQA-04, MINI-06, the legal studies, or TS001, and did not change the designs or acceptance rules. S07–08 did not review the working test plans or active task records.


## Real-text continuity through semantic planning

AM002-LIT-01 and targeted LIT-C supply distinctions and comparisons, not empirical confirmation. EXP-01 localized a typed report/operand gap; EXP-02 studied addressable expressions. MINI-06 isolated fixed membership, and real-text C1 added a separate controlled reconstruction baseline after representation readmission. The [R1–R7 results](RESEARCH_TESTS_AND_RESULTS.md#am002-autonomous-r1r7) then separate automatic E failures, deterministic compiler mapping versus meaning changes, valid linking and full-chain admission, and errors produced by the composer on an admissible graph.

The R7 comparison gives a bounded reason to take Sol + compact forward: both required RT01 directions survived, known FULL did not decline from original to compact for Sol, and exact knowledge costs fewer bytes and input tokens. It does not repair upstream attribution, prove model-only causality or select a production configuration. R8 tested graph-grounded planning against direct realization on three new, fixed DEV graphs and separate source/input judgments: direct 6/6 texts, planned 3/6. No observed paired increase in P1 FULL and no equivalence result. The owner accepted this scoped outcome; frozen P2 remained 2/9 usable. R9 recovered evidence addresses separately from grades (232/236 usable rows, six complete returned-claim anchor packets after independent adequacy review); original R8 is unchanged.

**Semantic universality.** Atomization targets units of knowledge, not words, sentences or grammar. Names, particular predicates, languages, locators and case IDs may be evidence or scoped interfaces, not universal rules. Evaluate preservation of argument roles and referents, negation, modality, attribution, scope and necessary directed dependencies. Paraphrase, translation and contrast controls are complementary; lexical, embedding and graph similarity do not license knowledge merge. RU/EN/FR versions of one construction are repeated expressions of one case, not independent evidence of universality.

**CR-08 R10 result.** Separate source attachment from a reading of raw roles, and separate both from strict admission. Explicit event order and outer/inner speaker bindings can survive changed expressions; relative temporal roles, nested-report admission and typed certainty remain partial. With reviewed pairs, 4/45 equivalent matches and 12/54 foil separations are determined, 83/99 unknown. Two fixed graphs retained their tested obligations across six EN/FR/RU outputs; that tests downstream realization, not transfer of automatic extraction. The owner accepted this exact scoped R10 result, without scientific or architecture promotion. No exact language or grammar pattern is a universal rule. An unknown comparison is not a false merge, false split, or proof of equivalence.

The owner accepted the exact R9 archive without changing historical R1–R9. R9 moves the question upstream from planning to selective retrieval. An index formed from existing typed relations is not a source assertion or a constituent a composer must receive whole. In the [R9 comparison](RESEARCH_TESTS_AND_RESULTS.md#am002-autonomous-r8r9), mandatory closure eliminated observed structural gaps, while membership expansion traded some relevant reference gains for losses under budget. With this fixed per-candidate recheck, D returned the same payloads as B; no downstream model comparison was admitted. The acceptance of a structurally stable policy is not proof of goal completeness, scientific truth, novel molecular discovery, or production readiness.

## CR-05/06 — targeted LIT-C supplement after AM002-EXP-01 (historical design stage)

The DisSim/WebNLG comparison is `RESEARCH_DONE / COMPLETE_SCOPED` for the targeted literature scope only (report (internal), protocol input (internal)). The available integration and EXP-01 review packages support reuse of MINI-04/05 and P5/P5R/P7c-E; their earlier archived statuses are not overwritten. At this design stage the pure grouping question remained unanswered: P7c presented 0 versus 5 PRECEDES edges, changed ordering, and did not isolate group-only gain. The narrow MINI-06 draft (internal) was `NOT_RUN` at that stage; distinguish that draft from the later scoped pilot above. No separate literature campaign was required for that draft. Hold actual transmitted atoms, roles, edges, trace, question and order equal in B/C; C adds only membership, without source or answer leakage; allow null and adverse effects. Separate structural membership, semantic obligations and textual realization. Exact report-content binding, nested operand scope, joint conditions and ambiguous time boundaries remain excluded from primary as per EXP-01 readiness. Remaining LIT-C readings only for specific blockers. No experimental approval, freeze or run. AM002 and formal gates unchanged.

<a id="project-wide-research-agenda"></a>
## Standing project-wide research programme

**Integration candidate, 28 November 2026.** This document owns scientific directions and their residual questions. The [bibliography](RELATED_RESEARCH_AND_REFERENCES.md#living-register) owns literature and reading decisions. The [results registry](RESEARCH_TESTS_AND_RESULTS.md) owns conclusions for exact studies and runs. Working briefs and evidence live under `research/`. Project priorities below are proposals. A dated owner mandate takes precedence for the work it names.

A **direction** can persist across many studies. A **task** has a bounded question and a stopping criterion. A **run** is an execution with pinned inputs, method, versions and observed outcomes. A protocol such as TS001 can exist before its first run. Extending WP6 or SCALE-1 does not reopen a completed run; a future execution identifies its own inputs and reports its result separately. No new experimental IDs are allocated here.

### Routing the 19 proposed dossiers

| Route | Object being maintained | Proposed priority | Recorded/proposed disposition |
| --- | --- | --- | --- |
| [CR-10](#route-cr-10) | Direction, proposed | P0 | NEW_PROPOSAL |
| [CR-01](#route-cr-01) | Direction | P0 | EXISTING_DIRECTION / RESIDUAL_PROPOSED |
| [CR-02](#route-cr-02) | Direction | P0 | EXISTING_DIRECTION / FORMAL_EXTENSION_PROPOSED |
| [CR-03](#route-cr-03) | Direction | P1 | EXISTING_PRIORITY / CONDITIONAL_RESIDUAL |
| [CR-04](#route-cr-04) | Direction | P1 | EXISTING_DIRECTION / PARTLY_ROUTED_TO_R12 |
| [CR-07](#route-cr-07) | Direction | P0 | EXISTING_DIRECTION / TARGETED_COMPARISON_PROPOSED |
| [CR-08](#route-cr-08) | Direction | P0 | ACCEPT_SCOPED_R10 / EXTENSION_PROPOSED |
| [AM002 AUTONOMOUS R12](#route-am002-autonomous-r12) | Authorized scoped investigation | P0 | RESEARCH / AUTHORIZED_SCOPED; RESULT_NOT_SUPPLIED |
| [CR-09](#route-cr-09) | Direction with existing LEGAL-01–04 tasks | P1 | EXISTING_LEGAL_01_TO_04 / RESIDUAL_PROPOSED |
| [CR-11](#route-cr-11) | Direction, proposed | P0 | NEW_PROPOSAL |
| [CR-05](#route-cr-05) | Direction | P2 | EXISTING_DIRECTION / NEW_CONTRAST_PROPOSED |
| [CR-06](#route-cr-06) | Direction | P1 | EXISTING_DIRECTION / RESIDUAL_PROPOSED |
| [TS001.07](#route-ts001-07) | Subtest of TS001 | P1 | EXISTING_SUBTEST / NOT_RUN |
| [TS001](#route-ts001) | Registered experimental protocol | P1 | EXISTING_PROTOCOL / NOT_RUN |
| [Stage 7 WP6](#route-stage-7-wp6) | Historical work package; residual replication task | P1 | EXISTING_LINE / INDEPENDENT_EXTENSION_PROPOSED |
| [Distributed volunteer processing §11](#route-distributed-volunteer-processing-11) | Existing section; residual study task | P2 | EXISTING_SECTION / NOT_RUN |
| [SCALE-1](#route-scale-1) | Historical run line; proposed extension | P2 | EXISTING_LINE / RESIDUAL_PROPOSED |
| [CR-12](#route-cr-12) | Direction, proposed | P3 | NEW_PROPOSAL |
| [CR-13](#route-cr-13) | Direction, proposed | P3 | NEW_PROPOSAL |

P0 concerns evidence without which a substantive scientific property cannot be claimed in the relevant domain. P1 affects architecture directly. P2 develops quality or efficiency. P3 is long-horizon or interdisciplinary. These labels do not rename historical P1/P2 evaluation stages.

### Sequence and the standing cycle

1. Frame the reader’s question and evidence conditions (CR-10, CR-01, CR-07). Record the distinction at risk, including an explicit negative or unresolved case.
2. Consult the [literature reading queue](RELATED_RESEARCH_AND_REFERENCES.md#reading-queue); map hypotheses, inputs and conclusions to a named Noopedia layer. Reuse a sufficient definition, published countermodel or existing run. Record which assumptions permit that reuse.
3. If a residual survives, choose the smallest comparison that changes one relevant factor. For scope/equivalence/revision this uses CR-02, CR-08 and CR-11. R12 proceeds only by its own approved protocol. Save assumptions and expected observations before examining results.
4. For extraction, linking, time and realization use CR-03/04/06/09 and report the first observable loss. For assembly use the existing TS001 subtests and their own gates. CR-05 needs informative headroom; identical inputs to a composer require no repeat comparison.
5. At the point where evidence is sufficient, record a scoped conclusion, counterexample, negative, inconclusive or blocked result; retain denominators, access limits and observed alternatives. Independently reported evidence, deterministic replay and fresh replication have different meanings. Record the next question or closure reason.
6. A proposed architectural change identifies a discriminating case, alternatives and the exact affected layer. Route decisions to [Documentation authority](DOCUMENTATION_STATUS_AND_DECISIONS.md#research-decisions). For inquiry, collective review, projection and scaling, match evidence budgets and distinguish technical from epistemic outcomes.

<a id="preservation-route"></a>
### Conditions for preservation of meaning · CR-02 and CR-08

CR-02 owns substitution and composition over explicitly bound expressions. CR-08 owns equivalence relative to a family of observable questions. CR-06 tests realization from a representation and CR-07 tests evidence witnesses. The [method note](research/meaning-preservation.md) defines what must be preserved, the assumptions and finite witnesses, the limits and the minimum residual tests. General reversibility is open. Independent ASTRA-R1/R2 results can enter this programme once published with their scope and version.

### Project-wide coverage and remaining gaps

| Question or application | Scientific owner and residual |
|---|---|
| Philosophical foundations, unity, continuity and commonality | CR-10 asks what a second investigator can check, reinterpret and challenge; CR-12 tests an inquiry benefit. |
| Representation theory, atomicity, decomposition and semantic scope | CR-01/02 distinguish context licensing, binding and assertability. CR-03 tests relation endpoints. |
| Composition, semantic identity and multilinguality | CR-02/08 test invariance and minimal distinctions; CR-06 and TS001 test reconstruction under a template. |
| Molecularization and alternative explanations | CR-05 compares fixed versus shuffled membership under equal budgets. Only after a useful signal compare discovered versus fixed membership on held-out groups. CR-11 separates simultaneous explanations from contradiction and supersession. |
| Sources, provenance, support and independent origins | CR-07 separates location, source support, warrant and dependence. TS001.01/.05 use this distinction. |
| MPOV and changing human understanding | TS001.07 owns a two-community, two-period control with compatible views, disagreement and retrospective sources. TS001.09 owns updates to outputs. |
| Multimodal evidence | CR-07 owns the test of jointly sufficient typed loci. CR-02 tests qualification by a legend or footnote; CR-13 tests what is exposed to a reader. The residual and its stop condition are specified below. |
| Space and time as properties of knowledge | CR-04 and R12 distinguish event/observation/validity roles. Under CR-13 vary a physical reference frame or map edition while fixing semantic identity; distinguish coordinate transformations, measurement uncertainty, time-valid location and relation asserted by a source. Geometric proximity alone licenses no domain relation. |
| Visual inquiry | CR-13 compares text and visual views over identical records, including misleading adjacency and apparent chronology. |
| Collective verification, distributed processing and scale | Volunteer §11 owns route dependence and contributor constraints; Stage 7 WP6 owns replay; SCALE-1 owns workload-specific update costs. Track source, assessor and execution dependence separately. |
| Automated scientific inquiry and discovery of new links | CR-12 separates retrieving premises, proposing and rejecting hypotheses, retrospective rediscovery and independent prospective confirmation. CR-10 supplies human inquiry questions. |

**Residual for multimodal sources.** Existing design accommodates non-text evidence conceptually. The unresolved test is whether the consumer can trace a claim to all components that license it: a data cell, the column unit, the series legend and the scoped footnote, or a timed sound and its attributed speaker. Compare the same data under unit/legend changes and under removal of a required locus. Store version and units for each selector. Use LR68, LR92 and LR93 for locator baselines; none by itself decides entailment. First reuse a manually authored table and chart. For audio/video, vary a timestamp origin or cropped segment and record source→derivative transforms before extending any result. Success requires exact anchors and a changed readout on the meaning-changing foil; an unresolved dependency must remain visible. Compare gains against the cost of a richer evidence bundle. A reproducible wrong binding can motivate an adapter; a failure to interpret the picture alone does not establish a new canonical field.

**Reading leads before commissioning additional tasks.** Three cross-cutting questions lack matched evidence. CR-08/10 should compare community vocabularies and chart what survives a change of ontology or translation, using a culture-specific term and a documented disputed alignment. CR-13 should identify accessibility studies before testing keyboard, nonvisual and color-independent access to the same evidence trail. CR-07/10 and SCALE-1 should look for longitudinal studies of collaborative vocabulary governance, then ask whether an old interpretation is recoverable after a term is split or retired. Each stays a reading lead until a discriminating observation and a corpus exist.

### Research questions and decision criteria

Each dossier below carries a problem, previous internal evidence, the transferable result, external reading, residual hypothesis, comparison, dependencies and the decision it could inform. An open empirical question remains open after literature reading. A formal question can close by a proof or countermodel within its declared fragment.

<a id="route-cr-10"></a>
#### CR-10 · From the common scientific apparatus to investigable reader tasks

| Dossier field | Scope |
| --- | --- |
| Problem and question | Aspiration to organize the unity, continuity and commonality of knowledge spans individual product features. Global confirmation has no defined observable. **Question.** Which operations let another investigator compare two observations, recover a superseded interpretation and challenge a conclusion across sources? |
| Field, objective and method class | Philosophy of science and research design. Connect the philosophical purpose to publicly criticizable research without redefining it as a retrieval score. Interdisciplinary study; hypothesis development. |
| Established Noopedia evidence | The philosophy document §§2–5 separates Vernadsky from the project’s engineering. §61 was checked in this audit. A4 tested selected single-source reconstruction only. |
| Existing knowledge and reuse | Use §61 as the historical basis and the three project principles as interpretive commitments. Existing single-source tests address only a component of inquiry. |
| External reading; prerequisites | V61; LR86; LR87; LR90. Primary text, project authorship, difference between availability and legal or practical access. |
| Open hypothesis | Each principle motivates at least one independently observable research task, though no finite panel verifies universal unity. |
| Smallest comparison | Compare two readers’ interpretations of an explicit task charter. Use one shared event, one revised interpretation and one unavailable source. Record which part of an answer a second investigator can contest from disclosed evidence. |
| Data and tools | Edited primary passages, two small historical source dossiers, a rights matrix and reader response forms. |
| Completion and negative outcome | A reader can reconstruct the evidence path, identify who could revise it and record a reasoned objection for each task. **Negative or unresolved:** If the same grade can follow with no access to provenance or prior interpretations, revise the operational definition. |
| Decision depending on evidence | Choose observable reader tasks for unity, continuity and commonality. Leave the philosophical ambition open even if a task succeeds. |
| Expected record | Task charter; worked counterexamples; list of philosophical commitments outside the measurable claim. |
| Dependencies and difficulty | None. Medium, historian and methodologist |
| Priority and disposition | P0 · NEW_PROPOSAL |

<a id="route-cr-01"></a>
#### CR-01 · Contextual atomicity and unresolved reference

| Dossier field | Scope |
| --- | --- |
| Problem and question | The same museum sentence supports a state or an event depending on context. Removing dispensable words may also remove the disambiguating span. **Question.** Where does the smallest independently inspectable evidence window end, and when must several readings survive? |
| Field, objective and method class | Discourse semantics. Allow reuse without inheriting sentence boundaries or inventing missing context. Real-text study; comparative theoretical study. |
| Established Noopedia evidence | MINI-04 T04B unresolved; MINI-05 M07 located extraction and reconstruction errors on different variants. S04 compared Claimify. |
| Existing knowledge and reuse | Use M07 and T04B to calibrate a difference between resolved and unresolved reference. Read the held context before choosing an additional passage. |
| External reading; prerequisites | LR04; LR05; LR64. SAS/CIN separation, discourse accessibility, independent source obligations. |
| Open hypothesis | Removing the unique disambiguator changes the set of licensed readings even where the surface sentence and anchor stay the same. |
| Smallest comparison | Annotators mark all supported readings before inspecting graphs. Ablate a remote antecedent, then restore it. Compare sentence, paragraph and minimally sufficient evidence; record first stage of loss. |
| Data and tools | Historical cases for calibration; held-back new excerpts with explicit and unresolved antecedents; bilingual source readers. |
| Completion and negative outcome | Correctly resolves the disambiguated case and retains the unresolved case, with retrievable support for each interpretation. **Negative or unresolved:** An asserted single reading survives removal of its only evidence, or the reference text itself cannot adjudicate; record as error or indeterminate respectively. |
| Decision depending on evidence | Determine when context or multiple readings must accompany a reusable atom in an output. |
| Expected record | Reading-set and context-span map; source disagreement log. |
| Dependencies and difficulty | None. Medium, expert annotation |
| Priority and disposition | P0 · EXISTING_DIRECTION / RESIDUAL_PROPOSED |

<a id="route-cr-02"></a>
#### CR-02 · Substitution, scope and addressability of embedded meanings

| Dossier field | Scope |
| --- | --- |
| Problem and question | An addressable proposition may be embedded in a conditional, quote or report. Substitution by equal-looking free text can assert or rebind it. **Question.** For which restricted constructors does replacement preserve every licensed reading under an enclosing operator? |
| Field, objective and method class | Formal and computational semantics. Define what an atom consumer may compare, refer to and publish. Formal mathematical study; comparative theoretical study. |
| Established Noopedia evidence | M05 C1 collision was traced in EXP-01. EXP-02 addressed a scoped binding and joint evidence in a sidecar. Frozen AM001 has five forms. |
| Existing knowledge and reuse | Reuse M05 and the finite quantifier countermodel; scope-blind substitution is already refuted. EXP-02 gives a limited typed alternative to compare. |
| External reading; prerequisites | LR63; LR64; LR66; LR86. Typed variables, scope, alpha-renaming, distinction between a name, an expression and truth of an assertion. |
| Open hypothesis | Within an explicitly finite fragment, typed substitution of a bound operand preserves a declared readout; untyped substitution can fail. |
| Smallest comparison | Specify syntax, binding environments and observation queries. First construct two interpretations of one flattened record. Evaluate manual typed alternatives, renamings and minimal wrong-target witnesses. Provide proof or countermodel for each constructor, including failure outside the fragment. |
| Data and tools | M05 report swaps, R11 target-class contrast, small manually enumerated interpretations, proof notes or finite checker. |
| Completion and negative outcome | A constructive preservation argument for the specified fragment plus distinct readings for every accepted negative pair. **Negative or unresolved:** One well-typed countermodel refutes the proposed law for that constructor. Reject the law or restrict its domain; do not infer that all five-form encodings fail. |
| Decision depending on evidence | Determine which constructors require an addressable operand, a tighter binding rule or a declared loss. |
| Expected record | Fragment semantics, assumptions, countermodels, ruled-out substitutions. |
| Dependencies and difficulty | CR-01 supplies ambiguous cases; formal work can start independently. High, formal semantics |
| Priority and disposition | P0 · EXISTING_DIRECTION / FORMAL_EXTENSION_PROPOSED |

<a id="route-cr-03"></a>
#### CR-03 · From document graphs to evidence-qualified typed endpoints

| Dossier field | Scope |
| --- | --- |
| Problem and question | Graph alignment can preserve a node while changing its holder, argument or evidential role. **Question.** Which UMR document links and reified statement mechanisms preserve a specified Noopedia consumer query in both directions? |
| Field, objective and method class | Document-level parsing and knowledge graphs. Retain typed links needed to combine atoms across sentences and sources. Project/tool study; architecture check. |
| Established Noopedia evidence | S01–S03 and S08 provide comparisons; MINI-05 has fixed-node controls; R11 scoped V13 consumer path. Inspect those records first. |
| Existing knowledge and reuse | UMR document-level distinctions, 57 consolidated S08 groups and fixed-node controls already supply alignment baselines. Reuse them before any parser work. |
| External reading; prerequisites | LR14; LR15; LR34–LR36; LR65; LR73; LR86. UMR document-level annotation and AnCast++ alignment; catalog roles; separation of links from embeddings. |
| Open hypothesis | At least one untested obligation (if any survives the reuse audit) distinguishes structural edge agreement from correct assertion role. |
| Smallest comparison | Select only an unmapped relation from the 57 synthesis groups or a documented incomplete mapping. Align fixed human nodes first; swap holder or direction while keeping edge counts. Check projected source meaning and eligibility for molecule closure separately. |
| Data and tools | Published UMR example with declared licence, crosswalk TSV, two manually annotated consumer queries, optional AnCast++ reference tool. |
| Completion and negative outcome | Explicit two-way witness, or documented loss, for every admitted endpoint; wrong-holder swap detectable after address renaming. **Negative or unresolved:** If inputs are already distinguished by existing labels, close by reuse. If the aligner masks a wrong endpoint, record its false match. |
| Decision depending on evidence | Choose the minimum endpoint readout and which verified dependencies are eligible for grouping. |
| Expected record | Versioned crosswalk delta and typed counterexample or reuse finding. |
| Dependencies and difficulty | CR-02 for nested endpoints; fixed-node review can begin now. Medium to high, alignment |
| Priority and disposition | P1 · EXISTING_PRIORITY / CONDITIONAL_RESIDUAL |

<a id="route-cr-04"></a>
#### CR-04 · Event order, temporal roles and the scope of causal assertions

| Dossier field | Scope |
| --- | --- |
| Problem and question | Start, end, observation and report can refer to different points; narrative order and causal direction can be inverted independently. **Question.** Which answers are forced by two partial temporal constraints, and what additional evidence is needed to report a causal mechanism? |
| Field, objective and method class | Temporal and causal semantics. Preserve underspecification while allowing specific questions to be answered. Formal comparison; real-text study. |
| Established Noopedia evidence | S06 used MATRES; EXP-01 analysed nine temporal obligations; R6 reversed causal roles; R11 investigated geometry. R12 H-P owns the partial-time test. |
| Existing knowledge and reuse | Reuse S06 and existing order/inversion cases, MATRES start-point semantics and R12 H-P’s original partial-time remit. |
| External reading; prerequisites | LR19; LR31; LR72; LR88. Partial orders, open interval endpoints, fact of a causal report versus intervention semantics. |
| Open hypothesis | Changing event order alone cannot support a new causal assertion; more than one interval arrangement can satisfy one observation. |
| Smallest comparison | Reuse MATRES start-point cases and the R12 partial-time readout. For the residual causal question compare a chronology, an attributed causal assertion, and an intervention with explicit assumptions. Apply the same cause-direction queries to all three. |
| Data and tools | Annotated temporal examples, source version and line anchors; manual diagrams or interval solver. |
| Completion and negative outcome | All supported order answers preserved, and unlicensed causal/interval answers withheld; cite the distinguishing premise. **Negative or unresolved:** Any false cause from order or invented endpoint is a counterexample. If query is underdetermined in all arms, keep the evidence and revise the question. |
| Decision depending on evidence | Determine when to expose an order, an attributed causal statement or an undecidable endpoint to a query. |
| Expected record | Entailment table by time role and report scope; list of delegated H-P questions. |
| Dependencies and difficulty | AM002 R12 for shared partial-time results. Medium, annotation and formal model |
| Priority and disposition | P1 · EXISTING_DIRECTION / PARTLY_ROUTED_TO_R12 |

<a id="route-cr-07"></a>
#### CR-07 · Evidence anchors, origin families and joint derivation

| Dossier field | Scope |
| --- | --- |
| Problem and question | Exact quotations, support for propositions and independence of evidence are different judgments. Copying can occur at claim level. **Question.** Can an output expose both the exact cited occurrence and the role of distinct versus shared origins under a specified query? |
| Field, objective and method class | Knowledge provenance and information retrieval. Allow criticism of the evidence chain and prevent false corroboration. Comparative theory; computational experiment. |
| Established Noopedia evidence | WP4/D12-F1 certified zero independent origins on nine documents, leaving status unknown. D15–D17 show why exact quotation can fail entailment. R9 tested retrieval closure. |
| Existing knowledge and reuse | Use documented provenance dependencies, WP4’s UNKNOWN finding, D15–D17 and semiring alternatives/joints; test the residual claim-specific lineage or non-text witness. |
| External reading; prerequisites | LR32; LR67; LR68; LR77; LR86; LR91. Positive relational queries, origin vs document identity, Unicode coordinate units and immutable versions. |
| Open hypothesis | Two mirrors of one report should add no independent origin, even when each has a valid anchor. Two observations supporting only a joint conclusion must remain jointly attributable. |
| Smallest comparison | Construct matched origin graphs with a documented common ancestor, distinct primary observations and an unresolved lineage. Keep identifiers fixed where possible and change only the dependency. Evaluate origin ruling and rationale retrieval separately. |
| Data and tools | Pinned texts with repeated multibyte quotes; prior D12 and R9 summaries; explicit dependency gold and access record. |
| Completion and negative outcome | No false independent promotion on copied/unknown controls, all origins and source offsets accessible for supported positives; report uncovered cases. **Negative or unresolved:** A refused origin judgment is not a dependency finding. False independence or false support triggers rejection of that rule. |
| Decision depending on evidence | Decide which provenance question a locator or lineage policy can answer and when independent corroboration must remain unresolved. |
| Expected record | Claim-origin and derivation crosswalk; per-query evidence matrix; adapter tests if needed. |
| Dependencies and difficulty | None for anchor tests; CR-02 for joint operands. High, provenance annotation |
| Priority and disposition | P0 · EXISTING_DIRECTION / TARGETED_COMPARISON_PROPOSED |

<a id="route-cr-08"></a>
#### CR-08 · Equivalence relative to an explicit family of questions

| Dossier field | Scope |
| --- | --- |
| Problem and question | Equivalent sentences can yield unrelated normalized keys; an unchanged key can also hide an altered operand. **Question.** Under which declared observations do EN/FR/RU paraphrases agree, and which minimal changes must distinguish them? |
| Field, objective and method class | Multilingual semantics. Test language independence without turning identity into a surface or embedding metric. Formal mathematical study; independent replication. |
| Established Noopedia evidence | R10 compiled 16/27 outputs; 4/45 equivalent pairs confirmed, 12/54 foils distinguished, 83/99 unknown. Fixed manual graphs gave a separate positive realization result. |
| Existing knowledge and reuse | R10 supplies scoped manual/automatic comparators and observed unknowns; signature equality is available only on defined readouts. |
| External reading; prerequisites | LR14; LR16; LR63; LR64; LR65. Predicate roles, equivalence relations, closed transfer vs formal HOLDOUT, separate readout from source attachment. |
| Open hypothesis | For a pinned query set, agreement of manual readings can survive serialization changes while a one-role mutation changes a query answer. |
| Smallest comparison | Specify observation function and allowed renamings, prove equality of signatures an equivalence relation on defined cases only. Have new bilingual readers assess one previously untested family with original/paraphrase/foil. Report abstentions, manual versus extracted graph, family-level outcomes. |
| Data and tools | R10 public inputs, independently prepared family and foil, typed comparator, bilingual judges. |
| Completion and negative outcome | Manual signatures coincide on true equivalents and distinguish predeclared foils without treating undefined as equal. Quantify automatic losses separately. **Negative or unresolved:** A role-changing pair that still collides refutes adequacy of the query suite. Lack of admission stays unknown. |
| Decision depending on evidence | Choose acceptable renamings and a limited comparison contract before any cross-language merge. |
| Expected record | Definition with scope, collision ledger, separate manual and automatic readouts. |
| Dependencies and difficulty | CR-02; reuse R10 before new material. High, bilingual review and proof |
| Priority and disposition | P0 · ACCEPT_SCOPED_R10 / EXTENSION_PROPOSED |

<a id="route-am002-autonomous-r12"></a>
#### AM002 AUTONOMOUS R12 · Normative targets and partially determined knowledge

| Dossier field | Scope |
| --- | --- |
| Problem and question | A joint evidential statement can be confused with permission or sufficiency for an action. A partly constrained object can still yield definite answers to some queries. **Question.** Do the mechanisms already available distinguish H-N, H-P and applicability when one condition remains partial? |
| Field, objective and method class | Deontic logic and partial information. Faithfully represent norms, actions, quantitative and temporal knowledge without a new default form. Architecture check; formal experiment. |
| Established Noopedia evidence | The owner accepted the supplied protocol after scoped R11. J04/J05 supplies a prior target-class error. The compact does not contain a terminal R12 result. |
| Existing knowledge and reuse | Use R11 closure and the accepted protocol directly; H-N, H-P and the joint control already have an owner. |
| External reading; prerequisites | LR01; LR19; LR31; LR66; LR70; LR88. Read the exact mandate and draft together, including custody, acceptance, permitted resources and stop conditions. |
| Open hypothesis | H-N and H-P are the two owner-authorized hypotheses; their joint control tests norm applicability with a partially determined condition. |
| Smallest comparison | Follow the accepted protocol: compare existing decompositions first, distinguish positive/paraphrase/foil and closed DEV, freeze before reveal. This audit proposes no substitute execution or evaluation criteria. |
| Data and tools | Original mandate and protocol; manual inputs, evidence-preserving readouts and independently held DEV per the mandate. |
| Completion and negative outcome | Use the mandate’s criterion separately for norm type/target, partial knowledge and joint control. Record success only on exact inputs and contract. **Negative or unresolved:** A surviving collision, wrong authority/target, or escalation from partial constraints to a definite action is localized. Technical STOP has its own disposition. |
| Decision depending on evidence | Follow the existing mandate. Any proposal to promote a canonical form or vector needs a separate evidenced decision. |
| Expected record | Mandated dossier of witnesses, negatives, transfer and independent review; separate architectural proposal only if justified. |
| Dependencies and difficulty | R11 owner closure already supplied. High, controlled transfer |
| Priority and disposition | P0 · RESEARCH / AUTHORIZED_SCOPED; RESULT_NOT_SUPPLIED |

<a id="route-cr-09"></a>
#### CR-09 · Scope-preserving interchange with rule languages

| Dossier field | Scope |
| --- | --- |
| Problem and question | Official rule examples cover authority, exceptions and context. A locally valid XML document can encode the wrong rule. **Question.** After R12, which source-defined obligations survive export to a named LegalRuleML version and back? |
| Field, objective and method class | Normative representation. Support future cross-domain interpretation without authorizing real-world norm execution. Study of specification and tool; comparative representation. |
| Established Noopedia evidence | S07 mapped 26 mechanisms and inspected Annex F excerpts. LEGAL-01–04 already define the work; standalone example access remains limited. |
| Existing knowledge and reuse | Reuse S07 and the OASIS annex comparisons; verify the exact standalone instance only for an unresolved claim about interchange. |
| External reading; prerequisites | LR01–LR03; LR52–LR57. Read norm versus fact, rule authority, applicability, exception priority, serialisation vs execution. |
| Open hypothesis | At least one mapping is direction-dependent when a qualifier targets an expression rather than a complete norm. |
| Smallest comparison | Use LEGAL-01 to recover and version official example files. Route residual manual controls to LEGAL-02; only send comparison of LLM encoders to LEGAL-03 and round trips to LEGAL-04 after their respective gates. Use the same gold obligations in both directions. |
| Data and tools | OASIS specification and pinned examples or explicit Annex F-only scope; preserved R12/EXP-02 readouts. |
| Completion and negative outcome | For each admitted construct, designate reversible, partial or unverified, with an exact before/after binding witness. **Negative or unresolved:** If the normalization file cannot be inspected or the mapping needs an extra assumption, report a source or contract gap. XML validity alone cannot pass. |
| Decision depending on evidence | Decide which conversions are reversible and which need a loss annotation or a narrower interchange profile. |
| Expected record | Amendment to existing LEGAL crosswalk and list of unresolved constructs. |
| Dependencies and difficulty | AM002 R12 before comparing its outcomes; literature access can proceed now. Medium for source work, high for two-way interchange |
| Priority and disposition | P1 · EXISTING_LEGAL_01_TO_04 / RESIDUAL_PROPOSED |

<a id="route-cr-11"></a>
#### CR-11 · Contradiction, evidence disagreement and revision of an accepted view

| Dossier field | Scope |
| --- | --- |
| Problem and question | A later account can refute a proposition, replace an earlier policy, reinterpret the same words, or simply concern a different time or group. **Question.** When can two attributed assertions jointly be true, and what may change when evidence against one appears? |
| Field, objective and method class | Argumentation, epistemic logic and belief revision. Preserve dissent and source history while supporting intelligible, revisable answers. Formal mathematical study; hypothesis development. |
| Established Noopedia evidence | The concept distinguishes support, world status and supersession; R11 exposed argument-target confusion. Existing source records and vectors provide candidate links. |
| Existing knowledge and reuse | Reuse argument admissibility and belief revision as alternative formal views. Historical attestations supply separate provenance. |
| External reading; prerequisites | LR69–LR71; LR76; LR85; LR88. Shared referents, time, scope and modality; attacks, evidence dependency, immutable edition history. |
| Open hypothesis | Testing joint satisfiability after aligning referents and time will remove some apparent contradictions; retracting a support edge need not erase the historical assertion. |
| Smallest comparison | Enumerate compatible perspectives, changed-world, conflicting same-scope readings, explicit correction and missing evidence. For each compare an argument-attack model, revision of one view, and an evidence-preserving ledger against the same questions. |
| Data and tools | Tiny admissible finite models, attributed evidence events, two timed corpus editions and manually registered truth conditions. |
| Completion and negative outcome | Explicit witness of coexistence or impossibility under stated premises; historical queries still resolve after withdrawal. **Negative or unresolved:** A genuine conflict is hidden by scope widening, or one side is deleted on input, or disagreement alone changes truth status. Keep both and locate the failing rule. |
| Decision depending on evidence | Choose which conflicts can be exposed, resolved within one view, or retained with competing explanations. |
| Expected record | Decision table, countermodels and revision impact on stakeholder queries. |
| Dependencies and difficulty | CR-02 and CR-07 for complex cases. High, logic and epistemology |
| Priority and disposition | P0 · NEW_PROPOSAL |

<a id="route-cr-05"></a>
#### CR-05 · Molecular membership beyond graph closure

| Dossier field | Scope |
| --- | --- |
| Problem and question | The same links may already deliver all required context. A membership overlay then has no remaining room to improve coverage. **Question.** With identical input facts, budget and composer, when does membership supply information beyond justified dependency closure? |
| Field, objective and method class | Context-dependent composition. Identify the circumstances under which grouping contributes to useful synthesis. Controlled computational experiment. |
| Established Noopedia evidence | MINI-06 primary B=C at 6/6 pooled slots. Real-text C1 B=C at 14/14 primary slots. R9 sometimes traded context for membership expansion and produced matched identical payloads. |
| Existing knowledge and reuse | MINI-06 and C1 already cover fixed membership at primary ceiling; R9 establishes the identical-payload case. |
| External reading; prerequisites | LR11; LR20; LR30; LR34; LR67. Predeclare query-specific obligations, distinguish fixed versus discovered membership and selected versus realized context. |
| Open hypothesis | Under a bounded budget with two plausible competing groups, correctly assigned membership can change selection and improve targeted coverage; erroneous membership can harm it. |
| Smallest comparison | Run deterministic selection first. Compare links-only vs same graph plus fixed membership vs shuffled membership on a non-ceiling case. Only compose if selected payloads differ; blind source-obligation scoring. Save counterbalancing seeds. |
| Data and tools | New competing-topic graph, equal byte/token budget, shared closure policy and composer. Distinguish cases from repeats. |
| Completion and negative outcome | Payload differs by the intended factor and supported coverage improves without new unsupported claims; report costs and regressions separately. **Negative or unresolved:** Identical payload, zero headroom, or missing comparisons make the effect uninformative. Worsening on the same observed slots is a negative effect. |
| Decision depending on evidence | Decide whether membership contributes at selection, at realization, or has no measurable effect in the stated setting. |
| Expected record | Selection and generation ledgers; headroom calculation; fixed-membership estimate distinct from discovery. |
| Dependencies and difficulty | CR-03 and CR-07; R9 reuse first. Medium to high, paired experiment |
| Priority and disposition | P2 · EXISTING_DIRECTION / NEW_CONTRAST_PROPOSED |

<a id="route-cr-06"></a>
#### CR-06 · Source obligations through retrieval, planning and realization

| Dossier field | Scope |
| --- | --- |
| Problem and question | A plan can drop an obligation before the writer sees it; a correct graph can also produce an inverted or ungrounded sentence. **Question.** Which first failed stage explains omissions or inventions when the reader asks for a different representation? |
| Field, objective and method class | Knowledge-to-text generation. Make assembly useful without inheriting source order or weakening source support. LLM experiment; real-text study. |
| Established Noopedia evidence | A4 selected claims were accounted for; D14 raw full recall 5/26; R6 reversed two causes; R8 planned 3/6 outputs vs direct 6/6. Early stops and missing outputs matter. |
| Existing knowledge and reuse | A4, D14 and R6–R10 expose distinct extraction, plan and writer errors. Reuse paired obligation grades and matched payloads. |
| External reading; prerequisites | LR07; LR23; LR30; LR60; LR78; LR84. Source-free composer input contract, pinned model and independent evidence-aware evaluator. |
| Open hypothesis | On some obligations a good manual graph is sufficient for correct realization even when an automatically extracted representation is not. |
| Smallest comparison | Reuse R6–R10 before new calls. Cross fixed/manual versus automatic representations with the same writer; compare direct vs plan only for a demonstrated planning failure. Blind assessors to arm, preserve unreachable stages. |
| Data and tools | New short text with attribution, direction and optional rhetoric; exact versions; independent obligation inventory; no original wording in writer input except explicitly documented roles. |
| Completion and negative outcome | Localizes first loss to a stage on each decidable obligation and records unsupported additions with a separate output denominator. **Negative or unresolved:** If the evaluator cannot see the distinguishing evidence, mark unknown. Failure from a bad extraction cannot be charged to the writer. |
| Decision depending on evidence | Select the first stage requiring change for a stated reader obligation. |
| Expected record | Paired transition ledger, source vs output denominators, documented unknowns and costs. |
| Dependencies and difficulty | CR-01/02; CR-03 only for linked inputs. High, inference and human reading |
| Priority and disposition | P1 · EXISTING_DIRECTION / RESIDUAL_PROPOSED |

<a id="route-ts001-07"></a>
#### TS001.07 · Perspectives across communities and changes in understanding

| Dossier field | Scope |
| --- | --- |
| Problem and question | Opposing views, compatible emphases and later changes of interpretation can be flattened into a single ranking. **Question.** Can a reader recover who held a view, when, and on what evidence while still recognizing facts shared by different perspectives? |
| Field, objective and method class | Intellectual history, MPOV and historiography. Fulfil the article-level MPOV and history-of-understanding requirement. Interdisciplinary real-text study. |
| Established Noopedia evidence | Source documents define four histories and identify compatible perspectives. No measured TS001.07 run. PerSphere supplies an external oppositional retrieval setup. |
| Existing knowledge and reuse | Four histories and PerSphere’s opposing claims give complementary controls. Two compatible views require their own evidence. |
| External reading; prerequisites | LR73–LR76; LR88; LR89. Source criticism, contemporaneous vs retrospective testimony, case boundaries, attribution of views to institutions. |
| Open hypothesis | Two simultaneous non-opposing projections and one later interpretive change can be rendered from a shared evidence pool without retrojecting the later view. |
| Smallest comparison | Prepare a 2-community × 2-period dossier with one common fact, one different emphasis and a later correction. Block later evidence in the as-of arm. Blind readers to template and check who/when/why. Keep distinct answers and adjudicator notes. |
| Data and tools | Licensed primary accounts or archived editions, dated sources, independent historian and source readers; common evidence budget. |
| Completion and negative outcome | Correct community/date attribution, common facts, contemporary uncertainty and later correction remain recoverable; score each separately. **Negative or unresolved:** An invented national consensus, anachronistic explanation, or omission of a supplied counterview is a failure. A source gap warrants a marked gap. |
| Decision depending on evidence | Choose attribution and as-of criteria for rendering situated interpretations in TS001. |
| Expected record | Paired articles, attribution/time matrices, disagreement log; report under the parent subtest. |
| Dependencies and difficulty | CR-07, CR-11; execute inside TS001. High, historical evidence and readers |
| Priority and disposition | P1 · EXISTING_SUBTEST / NOT_RUN |

<a id="route-ts001"></a>
#### TS001 · Unordered multi-source assembly across templates

| Dossier field | Scope |
| --- | --- |
| Problem and question | The single-source round trip and DEV manual graphs cannot answer whether a new multi-source account is faithful and useful. **Question.** Can the same unordered, versioned, cross-origin pool support different query-specific accounts without false reconciliation or invented links? |
| Field, objective and method class | Multi-source synthesis. Test the project’s central assembly claim in its registered experiment. LLM experiment; independent evaluation. |
| Established Noopedia evidence | Registered TS001.01–.10, all NOT_RUN. A4, MINI-06, C1 and R8/R9 provide calibration and controls only. |
| Existing knowledge and reuse | Retain ten subtests and the source-direct comparator. Use one-source studies as calibration. |
| External reading; prerequisites | LR30; LR60; LR67; LR75–LR78; LR91. Source rights and independent origins; frozen source obligations, admissible links and held candidates; two evaluators with disagreement process. |
| Open hypothesis | Changing source order alone should not alter the set of supported required propositions. Template changes may alter emphasis with provenance intact. |
| Smallest comparison | Retain all ten registered subtests. Randomize order and templates; compare with an evidence-budget-matched source-direct baseline; record leakage and analyze by independent topic/origin family. Record coverage, support and usefulness separately. |
| Data and tools | Existing protocol requirements; rights-cleared multi-source dossiers; closed assessment set, two outputs per required template and blind assessors; trace from every output claim. |
| Completion and negative outcome | Per-subtest disposition and denominators, source-direct comparison and reproducible update history meet the frozen criteria. **Negative or unresolved:** A single unsupported joint claim, false causal bridge or origin promotion is reported; unexecuted cells remain NOT_RUN. Do not infer equivalence from a zero difference. |
| Decision depending on evidence | Judge claimed benefits of cross-source assembly only if outcomes are reported for each subtest on its own denominator. |
| Expected record | Canonical registry update for all ten subtests, separate omissions/additions and independent review if executed. |
| Dependencies and difficulty | CR-07; source-independent cohort, reviewer availability and own TS001 gates. TS001.07 is nested, not a prerequisite. High, multi-source controlled study |
| Priority and disposition | P1 · EXISTING_PROTOCOL / NOT_RUN |

<a id="route-stage-7-wp6"></a>
#### Stage 7 WP6 · Reproduction across a fresh evidence boundary

| Dossier field | Scope |
| --- | --- |
| Problem and question | Replaying stored bytes, re-assessing an interpretation and collecting fresh data provide different kinds of confirmation. **Question.** Can an independent team recover eligible outputs and reach the same bounded semantic verdict under the stated data-access limits? |
| Field, objective and method class | Reproducibility and measurement. Make evidence inspectable by people outside the originating run. Independent replication. |
| Established Noopedia evidence | Public note reports 11/19 manifest members replayed and 16/68 upstream runs not independently repeated. No independent run in this audit. |
| Existing knowledge and reuse | Reuse its pinned replay procedure and distinguish 11/19 replayed from other dispositions. Obtain the exact package for a replication claim. |
| External reading; prerequisites | LR68; LR77; LR90. Out-of-band pins, data access conditions, separation of analyst and original evaluator, model version documentation. |
| Open hypothesis | Replay of accessible members can be deterministic while human disagreement or unavailable inputs still limit independent semantic replication. |
| Smallest comparison | Reuse the original WP6 packaging protocol and first report the denominator of obtainable members. Separately reassess a prespecified accessible case, and reserve fresh collection for a new approved cohort. |
| Data and tools | Pinned complete package when available; clean environment; independent researcher; blinded decision form. |
| Completion and negative outcome | Identify replayed bytes and decision provenance for every admitted item; separately report agreement on the prespecified source obligations. **Negative or unresolved:** Unavailable evidence, hash mismatch, or unblinded assessment blocks that component. A successful replay alone cannot close replication. |
| Decision depending on evidence | Decide whether a particular result is independently replayable, independently reassessed, or only hash-verified. |
| Expected record | Independent replay and assessment reports with access exceptions. |
| Dependencies and difficulty | Source package/custody and independent team. Medium, high if data unavailable |
| Priority and disposition | P1 · EXISTING_LINE / INDEPENDENT_EXTENSION_PROPOSED |

<a id="route-distributed-volunteer-processing-11"></a>
#### Distributed volunteer processing §11 · Independence and cost of collective checking

| Dossier field | Scope |
| --- | --- |
| Problem and question | Two donors or machines can use the same model, prompts and training, making agreement a poor measure of correctness. **Question.** How much does a second route improve detection of shared errors per unit of effort? |
| Field, objective and method class | Distributed processing and collective epistemology. Enable collective contribution with transparent evidence quality and access boundaries. Architecture check; computational experiment. |
| Established Noopedia evidence | Two proposed execution modes, one-key baseline and independent verification are documented; no deployed service established. AUTOQA-02/03 remained PARTIAL / NOT_READY. |
| Existing knowledge and reuse | Reuse BOINC validation as an execution analogy and AUTOQA false admissions/holds as calibration. No new AUTOQA round is implied. |
| External reading; prerequisites | LR74; LR79; LR90; LR91. Independence of source, annotator and executor as separate axes; rights eligibility, consent, model route version. |
| Open hypothesis | On deliberately shared model errors, separate donor identities alone improve correctness less than diverse review against independently justified source labels. |
| Smallest comparison | Use an offline simulation or consented trial on a reviewed panel. Cross same/different model families with source visibility; have humans assess high-agreement wrong cases. Stratify by difficulty; record false acceptance, false rejection, abstention and cost. |
| Data and tools | Non-sensitive authorized text, synthetic identity/retry records, disclosed model families, balanced positives and known hard negatives. |
| Completion and negative outcome | Independent verification detects shared wrong answers; report the numerator per origin/model family and marginal cost relative to the one-route baseline. **Negative or unresolved:** Correlated failures survive apparent unanimity, lineage is undisclosed, or evidence unavailable. Retain candidate/hold status in each case. |
| Decision depending on evidence | Determine when another route is worth its cost, and what evidence is needed to qualify a verifier. |
| Expected record | Dependence and cost matrix, qualification protocol and access-respecting replay description. |
| Dependencies and difficulty | CR-07 and independently reviewed labels; no AUTOQA-04 implied. High, evaluator recruitment |
| Priority and disposition | P2 · EXISTING_SECTION / NOT_RUN |

<a id="route-scale-1"></a>
#### SCALE-1 · Cost of evidence-preserving updates and queries

| Dossier field | Scope |
| --- | --- |
| Problem and question | Batch verification can reduce cost while moving the bottleneck to updates. Resource use may rise with dependency closure. **Question.** At what observed fan-out and revision rate do update costs dominate, while source support and historical outputs stay queryable? |
| Field, objective and method class | Performance and architectural validity. Determine whether continuity and collective reuse are operationally affordable. Computational experiment; architecture check. |
| Established Noopedia evidence | Internal research note reports a bounded 10.33× batching gain, 12-document canary and 63-document scale run. No universal throughput measure. |
| Existing knowledge and reuse | Reuse the 10.33× bounded batching result without extrapolation. Use a new revision/fan-out workload only to answer the residual question. |
| External reading; prerequisites | LR67; LR79; LR88. Pinned baseline state, replayable change stream, distinction between steady-state and invalidation costs. |
| Open hypothesis | An optimization that preserves output on a fixed corpus may still increase work on highly shared evidence after a correction. |
| Smallest comparison | Vary one source fan-out and one update frequency with identical canonical state and workload. Measure p50/p95 update time and work per affected output; compare recomputation and selective invalidation and inspect false invalidations. |
| Data and tools | Recorded workloads if accessible; synthetic non-sensitive revisions; pinned runtime and source graph; resource and correctness counters. |
| Completion and negative outcome | Reproduced preserved canonical outcomes and bounded measured update cost on the declared workload. Report curves and where the bottleneck moves. **Negative or unresolved:** Faster output with incorrect historical or current answers rejects the optimization. No original workload means an analogous test rather than replication. |
| Decision depending on evidence | Choose an invalidation policy only after both current and historical query answers survive the measured workload. |
| Expected record | Cost vs fan-out curves, semantic equivalence checks and declared limits. |
| Dependencies and difficulty | CR-07; use original SCALE-1 records for any replication claim. Medium, instrumented runs |
| Priority and disposition | P2 · EXISTING_LINE / RESIDUAL_PROPOSED |

<a id="route-cr-12"></a>
#### CR-12 · Discovery from organized knowledge and human inquiry

| Dossier field | Scope |
| --- | --- |
| Problem and question | Newly noticed edges may be common knowledge, copied from a later source or correlations with no evidential explanation. **Question.** Does evidence-linked organization help researchers propose and reject testable connections more effectively than searching the same material? |
| Field, objective and method class | Literature-based discovery and AI-assisted science. Directly tests the project’s scientific purpose beyond faithful description. Hypothesis development; interdisciplinary experiment. |
| Established Noopedia evidence | The philosophy sets the goal. Swanson supplies a precedent, ORKG a structured comparison and DiscoveryBench/ResearchBench external evaluators. No Noopedia discovery outcome is supplied. |
| Existing knowledge and reuse | Use Swanson and ORKG as precedents; separate premise retrieval, hypothesis formation and confirmation as in the registered discovery literature. |
| External reading; prerequisites | LR67; LR72; LR80–LR83; LR87. Temporal corpus freezing, field expertise, distinguishing prior art, falsifiability, inferential support, researcher time and leakage. |
| Open hypothesis | At fixed evidence and time, the organized view can improve retrieval of complementary premises or the quality of testable questions, even when it produces no newly confirmed fact. |
| Smallest comparison | First time-split retrospective rediscovery with matched keyword/document and structured baselines; hide target paper, citations and derivative sources. Blind judges score premises, alternative explanations, proposed disconfirming observations and time to evidence. A subsequent prospective track requires independent empirical confirmation. |
| Data and tools | Open non-sensitive corpus (e.g. history of astronomy or materials catalogues), dated versions, domain reviewers, incomplete or misleading bridges deliberately included. |
| Completion and negative outcome | Higher predeclared outcome on independent families with traceable premises; call retrospective recovery rediscovery. New empirical knowledge requires a separate prospective test. **Negative or unresolved:** Leakage, reviewer recognition, untestable claims or benefit confined to extra information invalidate the benefit claim. A plausible link without evidence stays a hypothesis. |
| Decision depending on evidence | Determine whether a future reader trial, or independent prospective test of a particular hypothesis, is justified. |
| Expected record | Ledger of candidate/rejected connections, blinded scoring and leakage audit; prospective protocol only if warranted. |
| Dependencies and difficulty | CR-10, CR-07; validated assembly for claims made about generated narratives. High, long horizon |
| Priority and disposition | P3 · NEW_PROPOSAL |

<a id="route-cr-13"></a>
#### CR-13 · Integrity of spatial, temporal and semantic projections

| Dossier field | Scope |
| --- | --- |
| Problem and question | Geometric proximity or a shared time axis can suggest a connection that the evidence never asserted. **Question.** Do users recover the same identity, uncertainty and historical provenance from a spatial view and from a linked text view? |
| Field, objective and method class | Information visualization and human interpretation. Make the common knowledge structure usable through different representations and queries. Interdisciplinary study; architecture check. |
| Established Noopedia evidence | Project philosophy §13 and the evolution-of-understanding guide §7 motivate visual views. The supplied corpus does not demonstrate a tested cross-view readout. |
| Existing knowledge and reuse | Use separate spatial, semantic and temporal projections and the source registry; preserve record identity across layout changes. |
| External reading; prerequisites | LR31; LR68; LR73; LR88. Difference between domain coordinates, layout positions and evidence links; accessibility and versioned views. |
| Open hypothesis | Explicit projection metadata will reduce false causal/identity readings relative to an unlabelled layout without changing stored assertions. |
| Smallest comparison | First compare two visual encodings on identical hand-curated atoms with coincident positions, disputed dates and crossed source versions. Ask blinded readers to locate the source and explain what the spatial proximity licenses. |
| Data and tools | A neutral mock view, text baseline, versioned sources and reader tasks; no product deployment required. |
| Completion and negative outcome | Source retrieval and scope remain correct across views, with fewer false semantic links on the matched controls. **Negative or unresolved:** If layout increases unsupported conclusions or missing data are unreadable, record the failed design. No effectiveness claim without readers. |
| Decision depending on evidence | Determine which coordinate metadata, uncertainty and evidence paths must be visible to avoid false interpretations. |
| Expected record | Projection-to-claim checklist, paired task outcomes and examples of misleading layouts. |
| Dependencies and difficulty | CR-10 and CR-07; historical controls from TS001.07 specification. Medium to high, reader study |
| Priority and disposition | P3 · NEW_PROPOSAL |

### Five unexecuted preparation tasks suitable for independent research chats

These five are recommended because each tests a distinction left open by the closest available study and can yield a usable control offline. Start with claim-specific origins. Its account of dependence supports collective verification and scientific inquiry. Multimodal evidence and the two-period perspective dossier can proceed independently. Run the inquiry protocol after the origin and historical cut-off rules are explicit. These are bounded residuals in the dossiers above. Each brief can be read with the standalone docs, public sources and local calculation. No brief starts a registered experiment. Priority of a direction and readiness of a small task answer different questions. Formal foundations are already under separate study in ASTRA-R1/R2; H-N/H-P belong to R12. These five target additional gaps without commissioning competing studies.

The full briefs are kept in `research/scientific-program/briefs/` inside the `NOOPEDIA_ASTRA_DOCS_02_UPDATED.zip` delivery archive; they are not included in the public repository.

| Brief (archive filename) | Tracked under | Boundary relative to previous work |
|---|---|---|
| Claim-specific source origins (`source-origins.md`) | CR-07, P0 | Dependence differs by claim within a partly copied source; extends the nine-document UNKNOWN finding. |
| Multimodal evidence (`multimodal-evidence.md`) | CR-07, with CR-02/13, P1 multimodal residual | Joint table/legend/footnote binding; neither a text-span replay nor a test of R12 quantitative inference. |
| Compatible perspectives across time (`perspectives-through-time.md`) | TS001.07, P1 | Prepare a dated historical dossier; no TS001 generation or acceptance. |
| Correlated collective judgments (`collective-verification.md`) | Volunteer §11, P2 | Two dependence models with the same marginal errors. No repetition of AUTOQA or deployment. |
| Discovery and disconfirmation control (`scientific-inquiry.md`) | CR-12 with CR-10, P3 | Build a time-split baseline with a plausible false bridge. No claim of a new discovery or measured human benefit. |

For new tasks check the current results and full-repository register first. If a later study already settles the exact distinction, link that result and stop. If a residual remains, attach it to the existing route and identify precisely what its future run would add.
