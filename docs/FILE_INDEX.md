# Noopedia — Documentation File Index

This is the full workspace index, including design candidates, research plans, and internal evidence. It is not the public file list. Start with the [Documentation Guide](README.md) for the core reading path and [Project Status](PROJECT_STATUS.md) for a concise account of current evidence.

Paths are relative to their location in the full project. A documentation-only distribution may omit the linked research evidence or working files. Check the named version in the project before drawing a conclusion from a missing local target.

**New reader guides:** [Start here](START_HERE.md), [worked knowledge example](WORKED_KNOWLEDGE_EXAMPLE.md), [ASTRA-R2 follow-up test proposals](research/astra-r2-followup-tests.md).

| File | Contents |
| --- | --- |
| [README.md](README.md) | Documentation entry point and recommended reading order. |
| [ABOUT.md](ABOUT.md) | Public description of Noopedia as an evolving research concept and the concise Authors credit. |
| [PROJECT_DESCRIPTION_AND_PHILOSOPHY.md](PROJECT_DESCRIPTION_AND_PHILOSOPHY.md) | **Complete single-file statement** of the project concept, central question, Vernadsky, principles, goals, and present research directions. |
| [VERNADSKY_NOOSPHERE_AND_SCIENTIFIC_APPARATUS.md](VERNADSKY_NOOSPHERE_AND_SCIENTIFIC_APPARATUS.md) | The common human scientific apparatus, three guiding principles, and the open noosphere hypothesis. |
| [MPOV_MULTIPLE_PERSPECTIVES.md](MPOV_MULTIPLE_PERSPECTIVES.md) | Different source-grounded perspectives on the same subject, including the USSR/US example. |
| [EVOLUTION_OF_UNDERSTANDING_IN_ARTICLES.md](EVOLUTION_OF_UNDERSTANDING_IN_ARTICLES.md) | History of changing human interpretations in articles, distinct from chronology and records history. |
| [SEMANTIC_AND_EPISTEMIC_PRINCIPLES.md](SEMANTIC_AND_EPISTEMIC_PRINCIPLES.md) | Fidelity to meaning, evidence, uncertainty, and justified interpretation. |
| [TEMPLATE_DRIVEN_RANKING_AND_MOLECULAR_ASSEMBLY.md](TEMPLATE_DRIVEN_RANKING_AND_MOLECULAR_ASSEMBLY.md) | Context-dependent selection, grouping, ranking, explainability, and coverage. |
| [KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md) | **Initial atom model**: independent meaning, logical anatomy, distinctions among SAS/CIN/SPP, semantic qualifiers, time, provenance, relationships, examples, and open validation questions. No new DB schema is asserted. |
| [ENGLISH_AS_SEMANTIC_SYNTAX_FOR_ATOMS.md](ENGLISH_AS_SEMANTIC_SYNTAX_FOR_ATOMS.md) | **Research analogy:** English as program-like semantic syntax, preserving time/phase/state changes, possession, anaphora, logical scope and provenance without confusing a natural language with a formal programming language or adopting a new schema. |
| [ATOM_TYPES_PROPERTIES_LINKS_AND_VECTORS.md](ATOM_TYPES_PROPERTIES_LINKS_AND_VECTORS.md) | **Proposed structural taxonomy**: five initial logical forms, 18 expression families, typed atom properties, predicate-role rules, evidence and proposition links, optional vectors/projections, identity limits, and NC01–NC12. Not an implemented runtime standard. |
| **[ATOM_MODEL_COMPREHENSIVE_DESIGN.md](ATOM_MODEL_COMPREHENSIVE_DESIGN.md)** | **Comprehensive design candidate**: five expression profiles, detailed candidate predicate seed, typed roles/values/operators, object-contained atoms with stable `(object_id,local_atom_id)` addresses, semantic comparison and update history, link/vector planes, non-binding BLOB storage sketch, Factory–SAS/CIN/SPP adapter, 36 control cases and review gates. Unapproved and unimplemented. |
| **[OBJECT_CONTAINED_ATOMS_AND_LINK_INTEGRITY.md](OBJECT_CONTAINED_ATOMS_AND_LINK_INTEGRITY.md)** | **Storage and lifecycle proposal:** compressed JSON BLOB per object; local atom IDs, composite addresses, reciprocal vector consistency, user edits, historical link repair, lookup and molecular traversal. |
| [ATOM_VECTOR_RELATIONS_PROPOSED.yaml](ATOM_VECTOR_RELATIONS_PROPOSED.yaml) | Machine-readable **candidate-only** forward/inverse vector registry for future tests and code review; not an approved runtime enum. |
| **[ATOM_VECTOR_RELATION_CATALOG.md](ATOM_VECTOR_RELATION_CATALOG.md)** | **Proposed relation vocabulary:** V01–V23 with forward and inverse names (`CAUSE_TO`/`CAUSED_BY`), semantic roles, evidence, status, boundary-aware molecule grouping and negative controls; test-driven evolution. |
| **[KNOWLEDGE_MOLECULES_AND_COMPOSITION_MODEL.md](KNOWLEDGE_MOLECULES_AND_COMPOSITION_MODEL.md)** | **Molecular design candidate**: context-bounded compositions, composition profiles, member roles, dependency closure, epistemic and evidence constraints, cross-object reciprocal links and optional reproducible molecule builds, nested molecules, presentation relationships, source/claim traceability, examples and 24 proposed negative controls. Not adopted or implemented. |
| [RESEARCH_TESTS_AND_RESULTS.md](RESEARCH_TESTS_AND_RESULTS.md) | **Canonical test/observations register**. Scoped AM001/AM002 findings, planned comparative research, TS001 with ten `NOT_RUN` subtests, and outcome-recording requirements. |
| [SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md](SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md) | **Comprehensive treatment** of original works and links, source/version/citation fidelity, atomization, meaningful order, templates, molecular grouping, narrative generation, licensing boundaries, and open research questions. |
| [TECHNICAL_FOUNDATIONS.md](TECHNICAL_FOUNDATIONS.md) | Shared semantic model, conceptual pipeline, verification, updates, presentations, and security. |
| [KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md) | Conceptual source-to-knowledge lifecycle and component relationships. |
| [DISTRIBUTED_VOLUNTEER_PROCESSING.md](DISTRIBUTED_VOLUNTEER_PROCESSING.md) | Proposed volunteer API funding and Python workers with independent checks. |
| [DOCUMENTATION_SCOPE.md](DOCUMENTATION_SCOPE.md) | Evidence boundaries and how to read research, design, and implementation claims. |
| **[SOURCE_REGISTRY_AND_TEXT_SPAN_REFERENCES.md](SOURCE_REGISTRY_AND_TEXT_SPAN_REFERENCES.md)** | **Source and reverse-link design candidate:** immutable numbered text and `[source_id, start, end]` byte spans from atoms, stored **document → object** reverse vectors (not to atoms), separate `MENTIONS` / `PROVIDES_EVIDENCE` roles, revision/repair rules and AM001 controls. |
| [FILE_INDEX.md](FILE_INDEX.md) | This guide. |

## Comparative research documents

| File | Contents |
| --- | --- |
| [RELATED_RESEARCH_AND_REFERENCES.md](RELATED_RESEARCH_AND_REFERENCES.md) | Annotated external bibliography; philosophical and prior internal research basis; source-access levels, relevance and limitations. |
| [COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md) | Permanent scientific research cycle, priority UMR comparison for atom vectorization and document-level links, contextual semantic interpretation, legal-domain stress tests and experimental boundaries. |

## Working companion in the full research archive (not part of the public `docs/` tree)

| File | Contents |
| --- | --- |
| [PROJECT_MAP.md](../research/AM002-LIT-01/PROJECT_MAP.md) | S00 architecture and evidence inventory; gaps in supplied materials. |
| [RUN_STATE.md](../research/AM002-LIT-01/RUN_STATE.md) | Staged literature progress, not a second experimental registry. |
| [SOURCE_INDEX.tsv](../research/AM002-LIT-01/SOURCE_INDEX.tsv) | Cumulative LR01–LR62 staged source index; S00 originally covered LR01–LR34. |
| [BASELINE_MANIFEST.json](../research/AM002-LIT-01/BASELINE_MANIFEST.json) | Exact initial input file hashes and scope. |
| [HANDOFF.md](../research/AM002-LIT-01/HANDOFF.md) | Concise continuity note and next manual task. |
| [S00 report](../research/AM002-LIT-01/steps/00_preparation/REPORT_RU.md) | Preparation report and remaining inputs. |

## S01 research results (full archive only)

| File | Contents |
| --- | --- |
| [S01 report](../research/AM002-LIT-01/steps/01_UMR_STRUCTURE/REPORT_RU.md) | UMR structure, official examples, museum ambiguity, node vs atom. |
| [S01 source notes](../research/AM002-LIT-01/steps/01_UMR_STRUCTURE/SOURCE_NOTES.md) | Version-specific references LR14, LR35–44 and actual access. |
| [S01 crosswalk](../research/AM002-LIT-01/steps/01_UMR_STRUCTURE/CROSSWALK.tsv) | Preliminary semantic mapping; not a runtime certificate. |
| [S01 vocabulary](../research/AM002-LIT-01/steps/01_UMR_STRUCTURE/UMR_CONCEPTS_AND_RELATIONS.tsv) | Working source-local UMR terms, endpoints and limitations. |
| [S01 candidate routing](../research/AM002-LIT-01/steps/01_UMR_STRUCTURE/TEST_CANDIDATES.md) | Reuse-first comparison planning, all new tests NOT_RUN. |

At the end of S01, the cumulative source index included LR01–LR44; the S00 map and baseline remain historical.


## S02 research results (full archive only)

| File | Contents |
| --- | --- |
| [S02 report](../research/AM002-LIT-01/steps/02_UMR_VECTORS/REPORT_RU.md) | CR-03/LIT-B, endpoint semantics, eight illustrative contrasts, evidence boundaries and readiness. |
| [S02 source notes](../research/AM002-LIT-01/steps/02_UMR_VECTORS/SOURCE_NOTES.md) | LR15 actual access, versions and verified figure/table locators; source discrepancies. |
| [S02 crosswalk](../research/AM002-LIT-01/steps/02_UMR_VECTORS/CROSSWALK.tsv) | 38 mechanisms, common 14 columns. |
| [S02 extended vector crosswalk](../research/AM002-LIT-01/steps/02_UMR_VECTORS/UMR_VECTOR_CROSSWALK.tsv) | Same 38 stable IDs, 21 columns including inverse, molecule policy and runtime check. |
| [S02 pipeline comparison](../research/AM002-LIT-01/steps/02_UMR_VECTORS/UMR_PIPELINE_COMPARISON_RU.md) | LR15 pipeline, E/L distinction, proposed research flow, unmeasured cost and S03 questions. |
| [S02 vector-to-molecule handoff](../research/AM002-LIT-01/steps/02_UMR_VECTORS/UMR_VECTOR_TO_MOLECULE_RU.md) | Existing grouping policies, closure and MINI-06 planning limitations. |
| [S02 candidate routing](../research/AM002-LIT-01/steps/02_UMR_VECTORS/TEST_CANDIDATES.md) | Reuse-first, one conditional bounded comparison, NOT_RUN. |

Cumulative SOURCE_INDEX retains LR01–LR44. The baseline and S00/S01 step reports are unchanged.


## S03 research results (full archive only)

| File | Contents |
| --- | --- |
| [S03 report](../research/AM002-LIT-01/steps/03_ANCAST/REPORT_RU.md) | LR34 formulas, corpus, limits, AM002 stages and six manual illustrative contrasts. |
| [S03 source notes](../research/AM002-LIT-01/steps/03_ANCAST/SOURCE_NOTES.md) | Actual access, version, figure/table locators and caveats; LR34/LR45. |
| [S03 crosswalk](../research/AM002-LIT-01/steps/03_ANCAST/CROSSWALK.tsv) | 22 analytical evaluation mechanisms, separate semantic and runtime status. |
| [S03 method](../research/AM002-LIT-01/steps/03_ANCAST/VECTOR_EVALUATION_METHOD_RU.md) | Separate L/E, logical edge/mirror, scope, evidence and denominator policy; NOT_RUN. |
| [S03 candidate routing](../research/AM002-LIT-01/steps/03_ANCAST/TEST_CANDIDATES.md) | Reuse-first, no new executed test. |
| [S01–S03 MINI-06 handoff](../research/AM002-LIT-01/steps/03_ANCAST/UMR_ANCAST_MINI06_HANDOFF_RU.md) | Main-branch planning input, not freeze/authorization. |

SOURCE_INDEX includes LR01–LR45. S00–S02 reports and initial baseline preserved.


## S04 research results (full archive only)

| File | Contents |
|---|---|
| [Report](../research/AM002-LIT-01/steps/04_CLAIMIFY/REPORT_RU.md) | Claimify, metrics, manual contrasts and evidence boundaries |
| [Source notes](../research/AM002-LIT-01/steps/04_CLAIMIFY/SOURCE_NOTES.md) | LR05 access, locators and limitations |
| [Crosswalk](../research/AM002-LIT-01/steps/04_CLAIMIFY/CROSSWALK.tsv) | 20 analytical mechanisms |
| [Guide](../research/AM002-LIT-01/steps/04_CLAIMIFY/CONTEXTUAL_ATOMIZATION_GUIDE_PROPOSAL_RU.md) | Context sufficiency and ambiguity handling proposal |
| [Candidate routing](../research/AM002-LIT-01/steps/04_CLAIMIFY/TEST_CANDIDATES.md) | Reuse first; no new test authorized |


## S05 research results (full archive only)

| File | Contents |
|---|---|
| [S05 report](../research/AM002-LIT-01/steps/05_MINIE/REPORT_RU.md) | MinIE modes, measures, scope limits and seven manual contrasts |
| [source notes](../research/AM002-LIT-01/steps/05_MINIE/SOURCE_NOTES.md) | LR09 and LR46–48 access and locators |
| [crosswalk](../research/AM002-LIT-01/steps/05_MINIE/CROSSWALK.tsv) | 20 analytical mechanisms |
| [operator and granularity proposal](../research/AM002-LIT-01/steps/05_MINIE/ATOM_GRANULARITY_AND_OPERATOR_MAP_RU.md) | Semantic minimality, when not to split, operator map |
| [candidate routing](../research/AM002-LIT-01/steps/05_MINIE/TEST_CANDIDATES.md) | Reuse-first routing; no new authorized test |


## S06 research results (full archive only)

| File | Contents |
|---|---|
| [S06 report](../research/AM002-LIT-01/steps/06_MATRES/REPORT_RU.md) | MATRES methods, measures, five topics and limitations |
| [source notes](../research/AM002-LIT-01/steps/06_MATRES/SOURCE_NOTES.md) | LR19, LR36, LR49–51 access and source locators |
| [crosswalk](../research/AM002-LIT-01/steps/06_MATRES/CROSSWALK.tsv) | 23 analytical mechanisms |
| [temporal obligations map](../research/AM002-LIT-01/steps/06_MATRES/TEMPORAL_CROSSWALK_RU.md) | Time targets, point roles, intervals, uncertainty and assembly |
| [candidate routing](../research/AM002-LIT-01/steps/06_MATRES/TEST_CANDIDATES.md) | Reuse and deferred negative controls; no authorization |


## S07 research results (full archive only)

| File | Contents |
|---|---|
| [S07 report](../research/AM002-LIT-01/steps/07_LEGALRULEML/REPORT_RU.md) | LegalRuleML scope, five official excerpts, controlled illustrative rules |
| [Source notes](../research/AM002-LIT-01/steps/07_LEGALRULEML/SOURCE_NOTES.md) | LR01/LR02/LR52–57 access, locators and limitations |
| [Crosswalk](../research/AM002-LIT-01/steps/07_LEGALRULEML/CROSSWALK.tsv) | 26 semantic mechanisms |
| [Universal semantics crosswalk](../research/AM002-LIT-01/steps/07_LEGALRULEML/LEGALRULEML_NOOPEDIA_CROSSWALK_RU.md) | Norms, conditions, targets, provenance, legal-specific limits |
| [Legal research handoff](../research/AM002-LIT-01/steps/07_LEGALRULEML/LEGAL_RESEARCH_HANDOFF_RU.md) | CR-09 future LEGAL-01–04, not started |
| [Candidate routing](../research/AM002-LIT-01/steps/07_LEGALRULEML/TEST_CANDIDATES.md) | Reuse first, conditional deferred priority contrast |


## S08 synthesis (full research archive only)

| File | Contents |
|---|---|
| [SYNTHESIS_RU.md](../research/AM002-LIT-01/synthesis/SYNTHESIS_RU.md) | Six approaches, seven stages, scoped evidence |
| [UNIFIED_SEMANTIC_CROSSWALK.tsv](../research/AM002-LIT-01/synthesis/UNIFIED_SEMANTIC_CROSSWALK.tsv) | 57 groups, all 175 source mappings traceable |
| [UMR_VECTOR_TO_MOLECULE_RU.md](../research/AM002-LIT-01/synthesis/UMR_VECTOR_TO_MOLECULE_RU.md) | Exact endpoint/scope and grouping policies |
| [ARCHITECTURE_RECOMMENDATIONS_RU.md](../research/AM002-LIT-01/synthesis/ARCHITECTURE_RECOMMENDATIONS_RU.md) | Research decisions and falsifiers |
| [NEXT_RESEARCH_PLAN_RU.md](../research/AM002-LIT-01/synthesis/NEXT_RESEARCH_PLAN_RU.md) | Three priorities, A/B/C and later sequence |
| [CANDIDATE_TESTS.tsv](../research/AM002-LIT-01/synthesis/CANDIDATE_TESTS.tsv) | Conditional reuse-first planning routes, NOT_RUN |
| [LEGAL_RESEARCH_HANDOFF_RU.md](../research/AM002-LIT-01/synthesis/LEGAL_RESEARCH_HANDOFF_RU.md) | Independent legal research input |
| [SOURCE_RECHECK_RU.md](../research/AM002-LIT-01/synthesis/SOURCE_RECHECK_RU.md) | Primary-source recheck and optional reviewer card |
| [DOCS_UPDATE_SUMMARY_RU.md](../research/AM002-LIT-01/synthesis/DOCS_UPDATE_SUMMARY_RU.md) | Changes and immutable boundaries |
| [FINAL_REPORT_RU.md](../research/AM002-LIT-01/synthesis/FINAL_REPORT_RU.md) | Final scoped status and blockers |


## LIT-C targeted supplement — integrated working evidence

[Integration report](../research/AM002-MINI-06/LIT_C_INTEGRATION_REPORT_RU.md) · [LR source index](../research/AM002-LIT-01/SOURCE_INDEX.tsv) · [MINI-06 draft and case matrix](../research/AM002-MINI-06/MINI06_PROTOCOL_RU.md), `DRAFT / NOT_RUN`.

| File | Contents |
|---|---|
| [REPORT_RU.md](../research/AM002-LIT-01/lit_c/REPORT_RU.md) | DisSim/WebNLG scientific comparison, source-local counterexamples, existing evidence |
| [SOURCE_NOTES.md](../research/AM002-LIT-01/lit_c/SOURCE_NOTES.md) | LR11/LR30/LR58–62 access and source limitations |
| [CROSSWALK.tsv](../research/AM002-LIT-01/lit_c/CROSSWALK.tsv) | 20 analytical mappings; not an execution ledger |
| [MINI06_PROTOCOL_INPUT_RU.md](../research/AM002-LIT-01/lit_c/MINI06_PROTOCOL_INPUT_RU.md) | Restricted group-only comparison and evaluation requirements |
| [TEST_CANDIDATES.md](../research/AM002-LIT-01/lit_c/TEST_CANDIDATES.md) | Reuse-first routing, no new test series |
| [HANDOFF.md](../research/AM002-LIT-01/lit_c/HANDOFF.md) | Current handoff for protocol design |
| [DOCS_MERGE_RU.md](../research/AM002-LIT-01/lit_c/DOCS_MERGE_RU.md) | Safe merge into newer live docs; do not replace live plans |

## Workspace evidence locations for the published research and designs

The public documents describe these records by name without suggesting that their artifacts are in the public checkout. This workspace-only index preserves the exact paths, as cited, for readers who already have access. An available file is not by itself verified experimental evidence.

### Related Research And References

Source document: [RELATED_RESEARCH_AND_REFERENCES.md](RELATED_RESEARCH_AND_REFERENCES.md).

- source index: [`SOURCE_INDEX.tsv`](../research/AM002-LIT-01/SOURCE_INDEX.tsv)
- S01 source notes: [`SOURCE_NOTES.md`](../research/AM002-LIT-01/steps/01_UMR_STRUCTURE/SOURCE_NOTES.md)
- report: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/01_UMR_STRUCTURE/REPORT_RU.md)
- cumulative source index: [`SOURCE_INDEX.tsv`](../research/AM002-LIT-01/SOURCE_INDEX.tsv)
- source notes: [`SOURCE_NOTES.md`](../research/AM002-LIT-01/steps/02_UMR_VECTORS/SOURCE_NOTES.md)
- pipeline comparison: [`UMR_PIPELINE_COMPARISON_RU.md`](../research/AM002-LIT-01/steps/02_UMR_VECTORS/UMR_PIPELINE_COMPARISON_RU.md)
- Source notes: [`SOURCE_NOTES.md`](../research/AM002-LIT-01/steps/03_ANCAST/SOURCE_NOTES.md)
- report: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/03_ANCAST/REPORT_RU.md)
- evaluation method: [`VECTOR_EVALUATION_METHOD_RU.md`](../research/AM002-LIT-01/steps/03_ANCAST/VECTOR_EVALUATION_METHOD_RU.md)
- source notes: [`SOURCE_NOTES.md`](../research/AM002-LIT-01/steps/04_CLAIMIFY/SOURCE_NOTES.md)
- Report: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/04_CLAIMIFY/REPORT_RU.md)
- S05 report: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/05_MINIE/REPORT_RU.md)
- operator and granularity proposal: [`ATOM_GRANULARITY_AND_OPERATOR_MAP_RU.md`](../research/AM002-LIT-01/steps/05_MINIE/ATOM_GRANULARITY_AND_OPERATOR_MAP_RU.md)
- source notes: [`SOURCE_NOTES.md`](../research/AM002-LIT-01/steps/05_MINIE/SOURCE_NOTES.md)
- Report: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/06_MATRES/REPORT_RU.md)
- source access and locators: [`SOURCE_NOTES.md`](../research/AM002-LIT-01/steps/06_MATRES/SOURCE_NOTES.md)
- temporal crosswalk: [`TEMPORAL_CROSSWALK_RU.md`](../research/AM002-LIT-01/steps/06_MATRES/TEMPORAL_CROSSWALK_RU.md)
- Source notes: [`SOURCE_NOTES.md`](../research/AM002-LIT-01/steps/07_LEGALRULEML/SOURCE_NOTES.md)
- S07 report: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/07_LEGALRULEML/REPORT_RU.md)
- S08 synthesis: [`SYNTHESIS_RU.md`](../research/AM002-LIT-01/synthesis/SYNTHESIS_RU.md)
- exact recheck locators: [`SOURCE_RECHECK_RU.md`](../research/AM002-LIT-01/synthesis/SOURCE_RECHECK_RU.md)
- report: [`REPORT_RU.md`](../research/AM002-LIT-01/lit_c/REPORT_RU.md)
- access ledger: [`SOURCE_NOTES.md`](../research/AM002-LIT-01/lit_c/SOURCE_NOTES.md)

### Comparative Semantic Research Program

Source document: [COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md).

- Scoped R2: [`REPORT_RU.md`](../research/AM002-REAL-TEXT-DEV/REPORT_RU.md)
- Research result: [`REPORT_RU.md`](../research/AM002-EXP-02/REPORT_RU.md) (historical worktree locator: `../../../branch/AM002-EXP-02/research/AM002-EXP-02/REPORT_RU.md`)
- AM002-LIT-01 working archive: [`HANDOFF.md`](../research/AM002-LIT-01/HANDOFF.md)
- S01 report: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/01_UMR_STRUCTURE/REPORT_RU.md)
- preliminary crosswalk: [`CROSSWALK.tsv`](../research/AM002-LIT-01/steps/01_UMR_STRUCTURE/CROSSWALK.tsv)
- Handoff: [`HANDOFF.md`](../research/AM002-LIT-01/HANDOFF.md)
- extended crosswalk: [`UMR_VECTOR_CROSSWALK.tsv`](../research/AM002-LIT-01/steps/02_UMR_VECTORS/UMR_VECTOR_CROSSWALK.tsv)
- S02 report: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/02_UMR_VECTORS/REPORT_RU.md)
- molecule handoff: [`UMR_VECTOR_TO_MOLECULE_RU.md`](../research/AM002-LIT-01/steps/02_UMR_VECTORS/UMR_VECTOR_TO_MOLECULE_RU.md)
- conditional candidate: [`TEST_CANDIDATES.md`](../research/AM002-LIT-01/steps/02_UMR_VECTORS/TEST_CANDIDATES.md)
- S03 report: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/03_ANCAST/REPORT_RU.md)
- method: [`VECTOR_EVALUATION_METHOD_RU.md`](../research/AM002-LIT-01/steps/03_ANCAST/VECTOR_EVALUATION_METHOD_RU.md)
- 22-mechanism map: [`CROSSWALK.tsv`](../research/AM002-LIT-01/steps/03_ANCAST/CROSSWALK.tsv)
- MINI-06 handoff for the main branch: [`UMR_ANCAST_MINI06_HANDOFF_RU.md`](../research/AM002-LIT-01/steps/03_ANCAST/UMR_ANCAST_MINI06_HANDOFF_RU.md)
- Report: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/04_CLAIMIFY/REPORT_RU.md)
- proposed guide: [`CONTEXTUAL_ATOMIZATION_GUIDE_PROPOSAL_RU.md`](../research/AM002-LIT-01/steps/04_CLAIMIFY/CONTEXTUAL_ATOMIZATION_GUIDE_PROPOSAL_RU.md)
- S05 report: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/05_MINIE/REPORT_RU.md)
- operator and granularity proposal: [`ATOM_GRANULARITY_AND_OPERATOR_MAP_RU.md`](../research/AM002-LIT-01/steps/05_MINIE/ATOM_GRANULARITY_AND_OPERATOR_MAP_RU.md)
- crosswalk: [`CROSSWALK.tsv`](../research/AM002-LIT-01/steps/05_MINIE/CROSSWALK.tsv)
- candidate routing: [`TEST_CANDIDATES.md`](../research/AM002-LIT-01/steps/05_MINIE/TEST_CANDIDATES.md)
- S06 report: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/06_MATRES/REPORT_RU.md)
- 23-mechanism map: [`CROSSWALK.tsv`](../research/AM002-LIT-01/steps/06_MATRES/CROSSWALK.tsv)
- temporal obligations: [`TEMPORAL_CROSSWALK_RU.md`](../research/AM002-LIT-01/steps/06_MATRES/TEMPORAL_CROSSWALK_RU.md)
- routing: [`TEST_CANDIDATES.md`](../research/AM002-LIT-01/steps/06_MATRES/TEST_CANDIDATES.md)
- S07 report: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/07_LEGALRULEML/REPORT_RU.md)
- semantic crosswalk: [`LEGALRULEML_NOOPEDIA_CROSSWALK_RU.md`](../research/AM002-LIT-01/steps/07_LEGALRULEML/LEGALRULEML_NOOPEDIA_CROSSWALK_RU.md)
- legal research handoff: [`LEGAL_RESEARCH_HANDOFF_RU.md`](../research/AM002-LIT-01/steps/07_LEGALRULEML/LEGAL_RESEARCH_HANDOFF_RU.md)
- synthesis: [`SYNTHESIS_RU.md`](../research/AM002-LIT-01/synthesis/SYNTHESIS_RU.md)
- unified map of 57 analytical groups from 175 original mappings: [`UNIFIED_SEMANTIC_CROSSWALK.tsv`](../research/AM002-LIT-01/synthesis/UNIFIED_SEMANTIC_CROSSWALK.tsv)
- next research proposal: [`NEXT_RESEARCH_PLAN_RU.md`](../research/AM002-LIT-01/synthesis/NEXT_RESEARCH_PLAN_RU.md)
- candidate routing: [`CANDIDATE_TESTS.tsv`](../research/AM002-LIT-01/synthesis/CANDIDATE_TESTS.tsv)
- legal handoff: [`LEGAL_RESEARCH_HANDOFF_RU.md`](../research/AM002-LIT-01/synthesis/LEGAL_RESEARCH_HANDOFF_RU.md)
- report: [`REPORT_RU.md`](../research/AM002-LIT-01/lit_c/REPORT_RU.md)
- protocol input: [`MINI06_PROTOCOL_INPUT_RU.md`](../research/AM002-LIT-01/lit_c/MINI06_PROTOCOL_INPUT_RU.md)
- narrow MINI-06 draft: [`MINI06_PROTOCOL_RU.md`](../research/AM002-MINI-06/MINI06_PROTOCOL_RU.md)

### Research Tests And Results

[AM002‑EXP‑05 native DEV experiment](RESEARCH_TESTS_AND_RESULTS.md#am002-exp-05-native) · review delivery (workspace: `research/AM002-EXP-05/DELIVERY_RU.md`).

[AM002 RC3 MODEL R1 — exact M/W and diagnostics](RESEARCH_TESTS_AND_RESULTS.md#am002-rc3-model-r1) · six-review reconciliation and disclosed ZIP (workspace: `research/AM002-EXP-05/rc3/runs/20261130-owner-usd1-r1/reconciliation/DELIVERY_RU.md`) · original blind inputs and operator transport review (workspace: `research/AM002-EXP-05/rc3/runs/20261130-owner-usd1-r1/DELIVERY_RU.md`) · earlier gate STOP (workspace: `research/AM002-EXP-05/rc3/ADMISSION_RU.md`).

[AM002‑EXP‑04 addressed bridge](RESEARCH_TESTS_AND_RESULTS.md#am002-exp-04-bridge) · RU/EN and review ZIP (workspace: `research/AM002-EXP-04/DELIVERY_RU.md`) · RC3 locked protocol, not dispatched (workspace: `research/AM002-EXP-04/RC3_MODEL_PROTOCOL_RU.md`).

[AM002‑EXP‑03 semantic carrier LAB](RESEARCH_TESTS_AND_RESULTS.md#am002-exp-03-carrier) · disclosed review, exact input and code replay (workspace: `research/AM002-EXP-03/DELIVERY_RU.md`) · RC3 MODEL preparation only (workspace: `research/AM002-EXP-03/RC3_MODEL_PLAN_RU.md`).

[CR13‑R2 reader-trace reconciliation](RESEARCH_TESTS_AND_RESULTS.md#cr13-r2-reconciliation) · disclosed review, four original responses and verified replay (workspace: `research/AM002-REAL-TEXT-DEV/post-cr13-continuation/r2-reconciliation/DELIVERY_RU.md`). Not for future blind readers.

[Post‑CR13: sealed reader packages and addressed binding](RESEARCH_TESTS_AND_RESULTS.md#post-cr13-addressed-bindings) · delivery, exact replay and reconciliation (workspace: `research/AM002-REAL-TEXT-DEV/post-cr13-continuation/DELIVERY_RU.md`). The disclosed REVIEW is not a reader packet.

Source document: [RESEARCH_TESTS_AND_RESULTS.md](RESEARCH_TESTS_AND_RESULTS.md).

- MINI-04 final report: [`MINI04_FINAL_REPORT_RU.md`](../docs_work/tests/AM002/results/mini04/independent_review/MINI04_FINAL_REPORT_RU.md)
- MINI-04 final pair map: [`FINAL_PAIR_MAP_RU.md`](../docs_work/tests/AM002/results/mini04/independent_review/FINAL_PAIR_MAP_RU.md)
- MINI-05 results and maps: [`mini05/`](../docs_work/tests/AM002/results/mini05/)

- project map and evidence inventory: [`PROJECT_MAP.md`](../research/AM002-LIT-01/PROJECT_MAP.md)
- source notes: [`SOURCE_NOTES.md`](../research/AM002-LIT-01/steps/01_UMR_STRUCTURE/SOURCE_NOTES.md)
- Report: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/01_UMR_STRUCTURE/REPORT_RU.md)
- candidate routing: [`TEST_CANDIDATES.md`](../research/AM002-LIT-01/steps/01_UMR_STRUCTURE/TEST_CANDIDATES.md)
- Report: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/02_UMR_VECTORS/REPORT_RU.md)
- 38-mechanism crosswalk: [`UMR_VECTOR_CROSSWALK.tsv`](../research/AM002-LIT-01/steps/02_UMR_VECTORS/UMR_VECTOR_CROSSWALK.tsv)
- pipeline comparison: [`UMR_PIPELINE_COMPARISON_RU.md`](../research/AM002-LIT-01/steps/02_UMR_VECTORS/UMR_PIPELINE_COMPARISON_RU.md)
- molecule handoff: [`UMR_VECTOR_TO_MOLECULE_RU.md`](../research/AM002-LIT-01/steps/02_UMR_VECTORS/UMR_VECTOR_TO_MOLECULE_RU.md)
- Report: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/03_ANCAST/REPORT_RU.md)
- method: [`VECTOR_EVALUATION_METHOD_RU.md`](../research/AM002-LIT-01/steps/03_ANCAST/VECTOR_EVALUATION_METHOD_RU.md)
- handoff: [`UMR_ANCAST_MINI06_HANDOFF_RU.md`](../research/AM002-LIT-01/steps/03_ANCAST/UMR_ANCAST_MINI06_HANDOFF_RU.md)
- Report: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/04_CLAIMIFY/REPORT_RU.md)
- crosswalk: [`CROSSWALK.tsv`](../research/AM002-LIT-01/steps/04_CLAIMIFY/CROSSWALK.tsv)
- routing: [`TEST_CANDIDATES.md`](../research/AM002-LIT-01/steps/04_CLAIMIFY/TEST_CANDIDATES.md)
- S05 report: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/05_MINIE/REPORT_RU.md)
- operator and granularity proposal: [`ATOM_GRANULARITY_AND_OPERATOR_MAP_RU.md`](../research/AM002-LIT-01/steps/05_MINIE/ATOM_GRANULARITY_AND_OPERATOR_MAP_RU.md)
- crosswalk: [`CROSSWALK.tsv`](../research/AM002-LIT-01/steps/05_MINIE/CROSSWALK.tsv)
- candidate routing: [`TEST_CANDIDATES.md`](../research/AM002-LIT-01/steps/05_MINIE/TEST_CANDIDATES.md)
- S06 report: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/06_MATRES/REPORT_RU.md)
- temporal map: [`TEMPORAL_CROSSWALK_RU.md`](../research/AM002-LIT-01/steps/06_MATRES/TEMPORAL_CROSSWALK_RU.md)
- candidate routing: [`TEST_CANDIDATES.md`](../research/AM002-LIT-01/steps/06_MATRES/TEST_CANDIDATES.md)
- Report: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/07_LEGALRULEML/REPORT_RU.md)
- candidate routing: [`TEST_CANDIDATES.md`](../research/AM002-LIT-01/steps/07_LEGALRULEML/TEST_CANDIDATES.md)
- Final report: [`FINAL_REPORT_RU.md`](../research/AM002-LIT-01/synthesis/FINAL_REPORT_RU.md)
- synthesis: [`SYNTHESIS_RU.md`](../research/AM002-LIT-01/synthesis/SYNTHESIS_RU.md)
- UMR-to-molecule map: [`UMR_VECTOR_TO_MOLECULE_RU.md`](../research/AM002-LIT-01/synthesis/UMR_VECTOR_TO_MOLECULE_RU.md)
- future research: [`NEXT_RESEARCH_PLAN_RU.md`](../research/AM002-LIT-01/synthesis/NEXT_RESEARCH_PLAN_RU.md)
- merge and preservation checks: [`LIT_C_INTEGRATION_REPORT_RU.md`](../research/AM002-MINI-06/LIT_C_INTEGRATION_REPORT_RU.md)
- MINI-06 protocol: [`MINI06_PROTOCOL_RU.md`](../research/AM002-MINI-06/MINI06_PROTOCOL_RU.md)
- Report: [`REPORT_RU.md`](../research/AM002-LIT-01/lit_c/REPORT_RU.md)
- protocol input: [`MINI06_PROTOCOL_INPUT_RU.md`](../research/AM002-LIT-01/lit_c/MINI06_PROTOCOL_INPUT_RU.md)
- EXP-01: [`REPORT_RU.md`](../research/AM002-EXP-01/REPORT_RU.md)

### Atom Model Comprehensive Design

Source document: [ATOM_MODEL_COMPREHENSIVE_DESIGN.md](ATOM_MODEL_COMPREHENSIVE_DESIGN.md).

- S02 pipeline comparison: [`UMR_PIPELINE_COMPARISON_RU.md`](../research/AM002-LIT-01/steps/02_UMR_VECTORS/UMR_PIPELINE_COMPARISON_RU.md)
- S04 guide: [`CONTEXTUAL_ATOMIZATION_GUIDE_PROPOSAL_RU.md`](../research/AM002-LIT-01/steps/04_CLAIMIFY/CONTEXTUAL_ATOMIZATION_GUIDE_PROPOSAL_RU.md)
- operator and granularity proposal: [`ATOM_GRANULARITY_AND_OPERATOR_MAP_RU.md`](../research/AM002-LIT-01/steps/05_MINIE/ATOM_GRANULARITY_AND_OPERATOR_MAP_RU.md)
- S05 report: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/05_MINIE/REPORT_RU.md)
- S06 temporal crosswalk: [`TEMPORAL_CROSSWALK_RU.md`](../research/AM002-LIT-01/steps/06_MATRES/TEMPORAL_CROSSWALK_RU.md)
- S07 report: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/07_LEGALRULEML/REPORT_RU.md)
- semantic crosswalk: [`LEGALRULEML_NOOPEDIA_CROSSWALK_RU.md`](../research/AM002-LIT-01/steps/07_LEGALRULEML/LEGALRULEML_NOOPEDIA_CROSSWALK_RU.md)
- recommendations and falsifiers: [`ARCHITECTURE_RECOMMENDATIONS_RU.md`](../research/AM002-LIT-01/synthesis/ARCHITECTURE_RECOMMENDATIONS_RU.md)

### Exact source expressions and assembly

- [EXACT_SOURCE_EXPRESSIONS_AND_ASSEMBLY.md](EXACT_SOURCE_EXPRESSIONS_AND_ASSEMBLY.md) — proposal: split literal/semantic/occurrence roles, hybrid read view, 4/8-byte verification guards, versioned selectors and deterministic insertion. Audited prototype boundaries and future gates are included; no new contract or production result.

### Atom Types Properties Links And Vectors

Source document: [ATOM_TYPES_PROPERTIES_LINKS_AND_VECTORS.md](ATOM_TYPES_PROPERTIES_LINKS_AND_VECTORS.md).

- Historical code paths cited by R1: `factory/factory/registry.py`, `factory/factory/gate.py`, `factory/factory/v54_contracts.py`, `integration/int03_s1_f1/prototype/schema.sql`, `integration/int03_s1_f1/prototype/store.py`, and `integration/int04_s1/delta.py`. These are historical locators, not evidence of current deployment.

- S01 report and limitations: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/01_UMR_STRUCTURE/REPORT_RU.md)
- operator and granularity proposal: [`ATOM_GRANULARITY_AND_OPERATOR_MAP_RU.md`](../research/AM002-LIT-01/steps/05_MINIE/ATOM_GRANULARITY_AND_OPERATOR_MAP_RU.md)
- crosswalk: [`CROSSWALK.tsv`](../research/AM002-LIT-01/steps/05_MINIE/CROSSWALK.tsv)
- Unified crosswalk: [`UNIFIED_SEMANTIC_CROSSWALK.tsv`](../research/AM002-LIT-01/synthesis/UNIFIED_SEMANTIC_CROSSWALK.tsv)

### Atom Vector Relation Catalog

Source document: [ATOM_VECTOR_RELATION_CATALOG.md](ATOM_VECTOR_RELATION_CATALOG.md).

- preliminary crosswalk: [`CROSSWALK.tsv`](../research/AM002-LIT-01/steps/01_UMR_STRUCTURE/CROSSWALK.tsv)
- UMR vector crosswalk: [`UMR_VECTOR_CROSSWALK.tsv`](../research/AM002-LIT-01/steps/02_UMR_VECTORS/UMR_VECTOR_CROSSWALK.tsv)
- S02 report: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/02_UMR_VECTORS/REPORT_RU.md)
- molecule handoff: [`UMR_VECTOR_TO_MOLECULE_RU.md`](../research/AM002-LIT-01/steps/02_UMR_VECTORS/UMR_VECTOR_TO_MOLECULE_RU.md)
- S03 evaluation proposal: [`VECTOR_EVALUATION_METHOD_RU.md`](../research/AM002-LIT-01/steps/03_ANCAST/VECTOR_EVALUATION_METHOD_RU.md)
- Analysis and proposed residual controls: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/06_MATRES/REPORT_RU.md)
- crosswalk: [`CROSSWALK.tsv`](../research/AM002-LIT-01/steps/06_MATRES/CROSSWALK.tsv)
- S07 report: [`REPORT_RU.md`](../research/AM002-LIT-01/steps/07_LEGALRULEML/REPORT_RU.md)
- semantic crosswalk: [`LEGALRULEML_NOOPEDIA_CROSSWALK_RU.md`](../research/AM002-LIT-01/steps/07_LEGALRULEML/LEGALRULEML_NOOPEDIA_CROSSWALK_RU.md)
- UMR-to-molecule map: [`UMR_VECTOR_TO_MOLECULE_RU.md`](../research/AM002-LIT-01/synthesis/UMR_VECTOR_TO_MOLECULE_RU.md)
- LIT-C crosswalk: [`CROSSWALK.tsv`](../research/AM002-LIT-01/lit_c/CROSSWALK.tsv)

### English As Semantic Syntax For Atoms

Source document: [ENGLISH_AS_SEMANTIC_SYNTAX_FOR_ATOMS.md](ENGLISH_AS_SEMANTIC_SYNTAX_FOR_ATOMS.md).

- operator and granularity proposal: [`ATOM_GRANULARITY_AND_OPERATOR_MAP_RU.md`](../research/AM002-LIT-01/steps/05_MINIE/ATOM_GRANULARITY_AND_OPERATOR_MAP_RU.md)

### Knowledge Molecules And Composition Model

Source document: [KNOWLEDGE_MOLECULES_AND_COMPOSITION_MODEL.md](KNOWLEDGE_MOLECULES_AND_COMPOSITION_MODEL.md).

- UMR-to-molecule handoff: [`UMR_VECTOR_TO_MOLECULE_RU.md`](../research/AM002-LIT-01/steps/02_UMR_VECTORS/UMR_VECTOR_TO_MOLECULE_RU.md)
- S01–03 handoff: [`UMR_ANCAST_MINI06_HANDOFF_RU.md`](../research/AM002-LIT-01/steps/03_ANCAST/UMR_ANCAST_MINI06_HANDOFF_RU.md)
- MATRES comparison: [`TEMPORAL_CROSSWALK_RU.md`](../research/AM002-LIT-01/steps/06_MATRES/TEMPORAL_CROSSWALK_RU.md)
- UMR vector-to-molecule map: [`UMR_VECTOR_TO_MOLECULE_RU.md`](../research/AM002-LIT-01/synthesis/UMR_VECTOR_TO_MOLECULE_RU.md)
- MINI-06 A/B/C comparison: [`NEXT_RESEARCH_PLAN_RU.md`](../research/AM002-LIT-01/synthesis/NEXT_RESEARCH_PLAN_RU.md)
- study: [`REPORT_RU.md`](../research/AM002-LIT-01/lit_c/REPORT_RU.md)
- protocol input: [`MINI06_PROTOCOL_INPUT_RU.md`](../research/AM002-LIT-01/lit_c/MINI06_PROTOCOL_INPUT_RU.md)

### Object Contained Atoms And Link Integrity

Source document: [OBJECT_CONTAINED_ATOMS_AND_LINK_INTEGRITY.md](OBJECT_CONTAINED_ATOMS_AND_LINK_INTEGRITY.md).

- S02 crosswalk: [`UMR_VECTOR_CROSSWALK.tsv`](../research/AM002-LIT-01/steps/02_UMR_VECTORS/UMR_VECTOR_CROSSWALK.tsv)
- S08 recommendations: [`ARCHITECTURE_RECOMMENDATIONS_RU.md`](../research/AM002-LIT-01/synthesis/ARCHITECTURE_RECOMMENDATIONS_RU.md)
- grouping map: [`UMR_VECTOR_TO_MOLECULE_RU.md`](../research/AM002-LIT-01/synthesis/UMR_VECTOR_TO_MOLECULE_RU.md)

## Permanent research materials

Post-RC3 scientific and Coordinator continuity (workspace: `research/AM002-REAL-TEXT-DEV/post-rc3-handoff/START_HERE_RU.md`) — role-specific entry points, exact received originals, programme and diagnostic reconciliations in the working archive; see current research state (workspace: `docs_work/tests/AM002/RUN_STATE.md#handoff-reconciliation`).

[AM002 RC2 final reconciliation and RC3 offline comparison](RESEARCH_TESTS_AND_RESULTS.md#rc2-final-rc3-offline) · method, preservation limits and repro entry point (workspace: `research/AM002-REAL-TEXT-DEV/rc2-final-reconciliation-rc3-offline/START_HERE.md`) in the full archive.

[AM002-CR13-R1](RESEARCH_TESTS_AND_RESULTS.md#am002-cr13-r1) · source-to-consumer trace, preregistration, matrix and replay (workspace: `research/AM002-REAL-TEXT-DEV/cr13-goal-intention-r1/EVIDENCE_INDEX_RU.md`). Separate offline mandate; no new architecture or public artifact.

| Material | Where it is maintained |
|---|---|
| Scientific directions, open questions, priorities and run boundaries | [Comparative programme](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#project-wide-research-agenda) |
| Publication status, transfer limits and reading order | [Literature register](RELATED_RESEARCH_AND_REFERENCES.md#living-register) and [reading queue](RELATED_RESEARCH_AND_REFERENCES.md#reading-queue) |
| Definitions and minimum tests for meaning preservation | [CR-02 and CR-08 methodology](research/meaning-preservation.md) |
| Independent research chat briefs | [Five tasks and their project routes](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#five-unexecuted-preparation-tasks-suitable-for-independent-research-chats) |
| Offline calculations and recorded counts | In the `NOOPEDIA_ASTRA_DOCS_02_UPDATED.zip` delivery archive under `research/scientific-program/methods/`: `finite_scope_witness.py`, `archival_checks.py` and `archival_checks.json` (not included in the public repository). |
| Authority for changes to shared contracts | [Open choices and decision conditions](DOCUMENTATION_STATUS_AND_DECISIONS.md#research-decisions) |

## ASTRA-R2 documentation integration (30 November 2026)

| File | Contents |
|---|---|
| [research/astra-r2-review.md](research/astra-r2-review.md) | Scoped scientific integration, evidence and replay boundaries; canonical reading path. |
| [research/meaning-preservation.md#astra-r2-determinacy](research/meaning-preservation.md#astra-r2-determinacy) | Formal observation determinacy and counterexamples, including updates. |
| [RESEARCH_TESTS_AND_RESULTS.md#astra-r2-results](RESEARCH_TESTS_AND_RESULTS.md#astra-r2-results) | All reported experimental scopes and numerical results. |
| [ATOM_VECTOR_RELATION_CATALOG.md#astra-r2-vector-readings](ATOM_VECTOR_RELATION_CATALOG.md#astra-r2-vector-readings) | Reassessment of all 23 relations; YAML unchanged. |
| [COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#astra-r2-follow-up) | Six existing research routes and decision conditions; proposed only. |
| Private original R2 companion (workspace: `research/ASTRA-R2/README_RU.md`) | Original Russian report, literature, data, code, results and source hashes; not generally part of a public checkout. |
| Integration log (RU) (workspace: `ASTRA_R2_INTEGRATION_RU.md`) | Changed files, input pins, validation and disposition. |

The historical `SOURCE_FILE_MAP.csv` documents earlier reorganization. The current delivery's separate change manifest and SHA-256 list identify this update.
