# Noopedia — Documentation Authority, Status, and Open Decisions

**Original reorganization snapshot:** 2026-11-16.  
**Project principles recorded on 2026-11-15–16:** articles should show the evolution of understanding; Noopedia's intellectual foundation and ambition derive from Vernadsky's common scientific apparatus and the noosphere; MPOV means situated projections of a shared subject, not primarily fringe or conspiracy content. Noopedia is both a concept and an evolving process for a new organization of human knowledge; it is not identical to the noosphere, and its future forms and effects remain open.  
**Evidence base of the November 16 reorganization:** the provided `noo_mdfile.zip` (106 Markdown files), `added_info.txt`, and an excerpt from the 2026-11-15 project discussion preserved in `docs_work/source_materials/`, **not** a review of the live source repository, databases, deployment, or current Git history.

> **2026-11-16 terminology normalization:** This edition uses **SAS** for the source-assertion role in the **SAS/CIN/SPP** model, including in archived research notes and illustrative record identifiers. The amendment is editorial: historical reports are not re-run, and it does not prove that corresponding runtime symbols, database columns, or frozen code contracts were renamed. Check actual source code and accepted database schemas before applying naming changes to a running system. The original SHA-256 hashes are preserved in `SOURCE_FILE_MAP.csv`; the packaged hashes reflect these explicit corrections.

## 1. How to read this package

The supplied archive combines multiple kinds of text that should not be granted the same authority:

| Kind | Location in this package | How it should be used |
| --- | --- | --- |
| Project purpose and philosophical intent | `docs/PROJECT_DESCRIPTION_AND_PHILOSOPHY.md` | The project's purpose and guiding question, independent of any particular implementation. |
| Short public project About and credit | `docs/ABOUT.md` | Public explanation of the research concept and historically accurate credit to Vernadsky as inspiration, Koriakin as idea author. |
| Vernadsky, the noosphere, and three foundational principles | `docs/VERNADSKY_NOOSPHERE_AND_SCIENTIFIC_APPARATUS.md` | Philosophical basis and open aspiration to be a common human scientific apparatus; not a prediction of inevitable effects. |
| MPOV — different projections of shared knowledge | `docs/MPOV_MULTIPLE_PERSPECTIVES.md` | Clarified conceptual meaning and validation targets, distinct from fringe claims and from historical development of understanding. |
| Semantic and assembly principles, translated into English | `docs/SEMANTIC_AND_EPISTEMIC_PRINCIPLES.md`, `docs/TEMPLATE_DRIVEN_RANKING_AND_MOLECULAR_ASSEMBLY.md` | Guiding invariants and verification targets; not an automatic migration instruction. |
| Article-level evolution of human understanding (2026-11-15 decision) | `docs/EVOLUTION_OF_UNDERSTANDING_IN_ARTICLES.md` | Guiding editorial/semantic requirement for article assembly; not a claim the current compiler meets it. |
| Proposed volunteer-distributed processing | `docs/DISTRIBUTED_VOLUNTEER_PROCESSING.md` | Research proposal only; neither a production authorization nor an accepted independent validation result. |
| Conceptual architecture map | `docs/KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md` | Navigation across models, not a frozen runtime contract. |
| Dated specification documents | `docs/reference/` | Primary text for that *version* of the specification, with original caveats intact. |
| Agent prompts, work plans, trials, audits, acceptance records, status notes | `docs_work/` | Historical evidence and task-specific documents, not automatically active instructions. |
| Live implementation and permissions | **Not supplied here** | Must be checked in the actual repository and against current project decisions before making operational claims. |

**Historical plans do not set the current milestone.** The 2026-10-22 operational README listed INT-04 S1 as next at the time; check newer work and decisions for the current plan. Similarly, plans and D12 audit prompts dated in November are not proof that the planned work was executed. A file containing the words *accepted*, *production*, or *current* reports a dated scope and must be read with its date and evidence.

## 2. Explicit distinctions preserved in this revision

1. **Philosophical goal and technical mechanisms are separate.** Noopedia is a *concept and an evolving process for a new organization of human knowledge*, not an encyclopedia or fixed technical artifact. It is not identical to the noosphere, although it aspires to contribute to its further evolution. The guiding question asks how its shared, evolving structure can itself support new inquiry. The aim is a common human scientific apparatus, grounded in Vernadsky's ideas; an encyclopedia and today's atomization and interface technologies are possible outputs or means, not the essence or fixed limits of the project.
2. **Unity, continuity, and commonality are the three foundational ideas.** Connected knowledge must retain source and perspective distinctions; revision history and human correction remain part of later inquiry; collective access and work remain central without overriding rights.
3. **MPOV is a projection, not conspiracy content.** Views such as Soviet and American perspectives may have different emphases over the same subject. Meaningful differences need not be factual disputes, and projection does not rewrite provenance or factual status.
4. **Meaning, source support, and truth are separate.** A source can contain a statement faithfully while the statement itself is false or unverified.
5. **Knowledge extraction and expected-question derivation are separate.** A schema can suggest what to ask, not supply what is absent.
6. **Permanent atom ranking and context-specific ranking are different.** The project calls for ranking at assembly time according to context.
7. **Entity templates and output templates are different concepts.** Older V2 *Template System* documents specify entity-type fields and rules; the new assembly principle covers selection, grouping, ranking, and presentation. They need an explicit mapping, not an accidental same-name merge.
8. **A subject’s history, the history of understanding it, and the history of source/record revisions are different.** For supported and relevant cases, encyclopedia articles should describe historical interpretations and shifts of understanding, with attribution and temporal/epistemic controls. This is not fulfilled by MPOV alone or a revision timeline.
9. **Research directions and implemented UI are different.** Noo-View/Noo Atlas are part of the vision; specific integration features require code and run-time evidence.
10. **Admission and publication are different.** Traceable source content and an internal accepted proposition are not automatically independently established world knowledge or an approved public claim.

## 3. Issues requiring an authoritative decision or verification

- **Distributed contributor processing:** Noopedia@home is a proposed execution layer. The two equally valid contributor modes (server-side donated API capacity and Python workers run by volunteers), one-key reference baseline, double candidate executions, subsequent server-controlled independent verification, protocol negotiation, credential security, legal eligibility, and governance are not implemented or automatically approved by this documentation.
- **Philosophy and scope:** this revision states an ambitious project goal and the possibility of influencing the noosphere's development. It does not establish that impact, predetermine future technical architecture, or attribute modern engineering methods to Vernadsky.
- **MPOV projection requirement:** national, cultural, or institutional perspectives need not be antagonistic or false. Verify perspective sourcing, provenance stability, and appropriate comparison behavior independently in the real system.
- **Evolution-of-understanding article requirement:** showing how understanding changed is a core planned article feature. The supplied archive does not demonstrate that the current article compiler implements intellectual-history coverage; verify in code and independent cases, reusing existing systems before proposing new persistent structures.
- **Natural-language semantic syntax (English case):** The program-like analogy is a research method for preserving meaning-bearing grammatical distinctions, not an ontology claiming that English is a programming language. Any new `phase`/`tense`/`change_of_state` contract requires real contrast-case evidence and separate schema approval; this documentation change is not a product modification. See `docs/ENGLISH_AS_SEMANTIC_SYNTAX_FOR_ATOMS.md`.
- **Current product status:** the original snapshot described evidence available at that date. Later sections record research through R11 and the R12 mandate. Live deployment still requires separate evidence. Avoid inferring a new product readiness state.
- **Terminology and schema:** align `SAS/CIN/SPP`, molecule, entity-template, and output-template usages against the actual accepted code and frozen contracts before implementing a new ranking interface.
- **Original “hard facts” phrasing:** some early project introductions contrast indisputable hard facts with narratives; newer semantic principles reject the inference that an apparently factual assertion, including a date or coordinate, is automatically beyond dispute. Use the stricter source-support/world-truth distinction in new prose, without rewriting the historical source.
- **Openness and access policy:** the philosophical preference for inspectable, widely reusable research and the earlier policy proposals regarding commercial APIs/structured access may not coincide. Do not silently treat either as a final deployed legal or governance policy.
- **Ingestion and licensing:** older source-policy decisions (including a Wikipedia-oriented strategy) are dated design positions. Actual source rights, service terms, attribution, redistribution obligations, and operation mode need current verification.
- **Implementation boundaries:** the preferred approach is to reuse the D11 article compiler and the existing semantic core. This is an intended candidate path, not evidence of deployed molecular ranking.
- **Agent operation:** the `AGENTS.md` and `TASKS.md` in this source archive are **snapshots** and must not overwrite a newer live repository agent policy or active task register.

## 4. Precedence and maintenance

For future maintenance, use this order of reasoning:

1. Current project decisions and applicable legal and security requirements.
2. Verified repository contracts, existing code, tests, and live state (as applicable).
3. Accepted, scoped technical contracts and independent acceptance evidence for their exact versions.
4. Project principles and architecture documents as interpretive constraints, with their version labels.
5. Historical plans, research prompts, work reports, and experiments as context—not as current authorizations.

Do not modify historical acceptance verdicts to keep a new narrative tidy. Record new findings in a new dated artifact or a genuinely maintained overview. Avoid duplicating live task registries in the documentation.

## 5. Reorganization guarantee

The original reorganization recorded every file from `noo_mdfile.zip` once in `docs/reference/` or `docs_work/`. No original file has been silently omitted. A small number of existing Markdown hyperlinks may be repaired to follow relocated targets; the original and resulting hashes and exact mapping are recorded in [SOURCE_FILE_MAP.csv](SOURCE_FILE_MAP.csv). The original Russian `added_info.txt` is retained separately under `docs_work/source_materials/` and translated into two English guiding documents under `docs/`.

The archive does not modify product code, databases, operational status, task authorization, or source-license permissions.

## Comparative research and evidence boundary (2026-11-25)

The bibliography and comparative program identify relevant external methods and future comparisons. The supplied MINI-04 and MINI-05 final reviews support scoped experimental findings only. Context-sensitive event/state/period meaning, link endpoints, attribution binding, observation and group scope are research questions; no canonical field, form, relation or implementation was adopted. The R4 package reconciles the R3 `docs_work/tests/AM002/TEST_ROADMAP.md` and `TEST_MATRIX.md` with both supplied post-MINI-05 snapshots and the MINI-05 evidence archive. `ROADMAP_MERGE_RU.md` specifies selective reconciliation with live files, not a blind replacement. The permanent research cycle, AM002-LIT-01 staged literature plan and priority UMR crosswalk remain planning requirements; MINI-06 had not started in the supplied evidence at that dated stage. Historical hashes in SOURCE_FILE_MAP.csv refer to the original documentation reorganization and are not a current-file integrity manifest; do not overwrite those records. The delivery change manifest records this update separately.

### Research-process decision (2026-11-25)

Continuous study of existing scientific work is an established project research principle. UMR is explicitly prioritized for the investigation of typed atom vectors and semantic links. The [comparative program](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md) records the method and research questions. This decision does not adopt a new schema, relation type, graph backend or numerical embedding, authorize new runs, or reopen frozen AM001/AM002 evidence.

## AM002 DEV evidence and architectural authority

The [recorded R1–R7 outcomes](RESEARCH_TESTS_AND_RESULTS.md#am002-autonomous-r1r7) support keeping distinct stages and provenance: representation, extraction, deterministic compilation, semantic correction/supplementation, edge-local and whole-graph admission, and graph-grounded realization. EXP-02/1, the R4 compiler, R5 exact role subspan, R6 derived admission and R7 compact/Sol were used or accepted only in their exact research scopes. They do not change the five forms, V01–V23, proposed YAML, canonical schema, or production. The transition to planning is a research decision, not an architecture migration. The exact R8 and R9 archives were accepted in scope: R8 does not establish planning benefit, and the R9 evidence-anchor interface and selective retrieval controls do not replace the frozen R8 grades or authorize a production API. The owner accepted the [exact R10 archive in scope](../research/AM002-REAL-TEXT-DEV/AM002_R10_OWNER_CLOSURE_RU.md). This records scientific disposition, not adoption: conceptual decomposition of six classes, strict native admission of two fixed C1 graphs, automatic E/L/B on distinct denominators, and partial multilingual match evidence. R9/R10 evidence isolates a V13 producer/consumer role incompatibility independent of the literal `ASSESSES_AS_LIKELY` test; it does not authorize removing the guard or changing the profiles. Relative time, nested attribution, focal epistemic force and joint sufficiency remain open. None of these rounds authorizes schema promotion, a new general-purpose semantic matching rule, or automatic knowledge merge. AM002 remains open; the R10 handoff did not authorize R11, which had a separate later mandate. See the [working reconciliation](../docs_work/tests/AM002/AM002_R1_R7_DOCUMENTATION_RECONCILIATION_RU.md) for the evidence roles and exact artifact scope; the selected public checkout does not carry that working evidence.

The [isolated R11 study](RESEARCH_TESTS_AND_RESULTS.md#am002-autonomous-r11--typed-contract-transfer) reproduces both legacy role conflicts and demonstrates a reachable typed joint-branch contract, without adopting it. A closed DEV counterexample distinguishes **permission to classify on specified evidence** from holder belief and sufficiency for the physical state. Exact scoped linkage of that permission, local polarity, and temporal target remains an architectural question. This is a failure of the observed typed formulation and delivery, not a proof that the five forms cannot express the distinction by any composition. Preserve boundary membership/unit versus coordinate geometry, author/speaker/addressee versus content, and epistemic mode versus property degree. The [owner’s scoped acceptance of the exact R11 archive](../research/AM002-REAL-TEXT-DEV/AM002_R11_OWNER_CLOSURE_RU.md) closes the study, not the architectural question. No schema, canonical vector, gate or deployment decision follows without new owner authorization.

## Authority at the 28 November 2026 documentation baseline

Three layers have different evidence. The project-wide model describes proposed uses and distinctions. AM001-PROTO-FINAL-1.0 freezes five forms in a particular experimental baseline. SAS/CIN/SPP describes source occurrence, interpretation and proposition; check the named prototype or INT-03 contract and version for any storage identity claim. The dated [source/citation specification](reference/ATOMIC_KNOWLEDGE_SOURCE_REGISTRY_AND_CITATION_GRAPH.md) records INT-03 S1/F1 0.2.0. The [freeze record](../docs_work/tests/AM001/FREEZE_RECORD.md) identifies the separate AM001 baseline. EXP-02 and the R11 laboratory consumer have their own authorities and scopes.

The [R12 mandate](../research/AM002-REAL-TEXT-DEV/r12-mandate/OWNER_MANDATE_RU.md) governs its scoped work. No decision in the supplied records promotes addressable expressions, a conflict logic, a contributor trust policy or an inference rule for new scientific connections to project-wide authority. The 106-entry historical file map records an earlier reorganization.

<a id="research-decisions"></a>
## Scientific proposals that may require an owner decision

Registration in the [scientific programme](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#project-wide-research-agenda) preserves a question and a proposed priority. A later owner mandate can authorize a named experiment. Adoption of a shared contract or public label requires a separately identifiable decision.

| Trigger | Choices for the owner | Evidence to bring to that decision |
|---|---|---|
| CR-02/08 proposes merging proposition identities across contexts or systems | Adopt a global key, a versioned matching policy, or reversible candidate links. Until compared, the latter two preserve access to both readings. | A paraphrase and minimally different foil, role binding, effects on old references and a consumer that benefits. [Atom model](ATOM_MODEL_COMPREHENSIVE_DESIGN.md) |
| CR-02/03 proposes a permanent embedded-expression address | Retain existing composition, isolate the scoped EXP-02 adapter, or migrate a versioned contract. | A distinguishing pair, the class of admissible decompositions, the first observable loss and transfer to a specified consumer. [EXP-02 report](../research/AM002-EXP-02/REPORT_RU.md) |
| CR-07 proposes a persistent selector or span interchange | Pin bytes, pin a normalized character stream, or support a versioned adapter with explicit units. For multiple media, choose whether typed loci belong in an adapter or common contract. | Repeated quotations, normalization changes, lossless round-trip on old data and failures on a changed unit or selector. [Source design](SOURCE_REGISTRY_AND_TEXT_SPAN_REFERENCES.md) |
| CR-11 proposes inferring from conflict or selecting a current view | Preserve incompatible testimonies in parallel, derive positions by a named rule set, or add a contextual editorial assessment. Preserve the basis of the earlier result. | Same statements with changed holder, evidence, time or scope; record what conclusion must change. [Epistemic principles](SEMANTIC_AND_EPISTEMIC_PRINCIPLES.md) |
| Volunteer work is to move beyond offline fixtures | Choose central processing, consented local processing, or staged use of both. Specify visibility, rights, withdrawal and quotas. | Evidence of correlated error, who sees which material, what can be reproduced after withdrawal, and whose permission covers execution. [Volunteer processing](DISTRIBUTED_VOLUNTEER_PROCESSING.md) |
| CR-12 or automated review proposes a public result label | Publish a candidate with reasons, a scoped finding after independent review, or a narrowly delegated automatic admission. | For novelty, a dated prior-art search and independently tested consequence. For admission, disaggregated false acceptance, omission and abstention. [Scientific programme](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#project-wide-research-agenda) |

Changes to the proposed ordering and the project status of CR-10 through CR-13 belong in dated decisions. A reading note, comparative dossier or chat brief by itself carries no such authorization.
