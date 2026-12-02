# Noopedia — Documentation Authority, Status, and Open Decisions

## How to decide what a claim authorizes

| Layer | Authority |
| --- | --- |
| **Scientific model** | The [structural model](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md) describes the distinctions that must survive. AM001's five forms are an unchanged reference set, not a ceiling. Add or simplify a representation only when tests of the relevant meanings justify it. |
| **Implementation design** | The [lifecycle](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md) and detailed candidates describe possible interfaces. A storage choice or experiment-specific guard does not set the boundaries of the scientific model. |
| **Evidence** | The [results](RESEARCH_TESTS_AND_RESULTS.md) explain what was actually observed at each stage. A public account is not a release of the original evidence, and exact replay is not independent semantic replication. |
| **Adoption and release** | A test result alone does not authorize implementation, native issuance, changes to frozen contracts, or operational publication. |

**EXP‑28:** limited scientific acceptance after replay of the retained evidence. `NO_NET_STRICT_GAIN` remains the finding for the two documents: grouped formalization did not improve aggregate strict continuity. AM002 remains open; this editorial update neither regrades the evidence nor starts another experiment.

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

CR‑02/08 closeout `7f0fb2cc` (workspace: `research/AM002-REAL-TEXT-DEV/CR02_CR08_COMPOSITION_DOCUMENTATION_AUDIT_RU.md`): both frozen studies are accepted in their scopes; the reported lab reproduction on saved views is separate from both the original local-runtime replay and the later diagnostic. No native join, architecture changes or new study is authorized. A missing evidence-derived output row is not a verdict on the declared query object. Research closure now requires updating directly affected central documentation for all outcomes and diagnostics (see AGENTS §5 (workspace: `AGENTS.md`)).

Decision `8f71c4b7` (workspace: `research/AM002-REAL-TEXT-DEV/cr02-cr08-typed-composition-mandate/OWNER_MANDATE_RU.md`) accepted the earlier wire observation and set a scientific priority for explicitly addressable roles. The typed follow-up (workspace: `docs_work/tests/AM002/RUN_STATE.md#cr02-cr08-typed-composition`) did not accept a native join, storage change, identity system or general query contract. Keep observed native bindings/identity verdicts separate from the laboratory operation and from production claims.

The CR-02/CR-08 offline witness (workspace: `docs_work/tests/AM002/RUN_STATE.md#cr02-cr08-composition`) is research evidence about an archived consumer's input contract, not a new authority, schema, inference rule or accepted equivalence criterion. Its reference-level joint-binding contrast and wire-level collision are recorded separately from the native query, which is `NOT_MEASURED`.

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

CR‑05/06 Semantic Whole (workspace: `research/AM002-REAL-TEXT-DEV/cr05-cr06-semantic-whole/RESULT_EN.md`) is one completed non-normative offline R11 lab comparison, not an architecture decision or a change to history. The ability to recompute the same order from comparable bounds does not replace the separately preserved record that the source itself stated the relation. A narrower event view need not expose either joint basis. The acceptance record `bc31de80` and separate post-freeze diagnostic (workspace: `research/AM002-REAL-TEXT-DEV/CR05_CR06_SEMANTIC_WHOLE_OWNER_CLOSURE_RU.md`) are recorded outside the frozen result. No cross-source adjudication, general membership result, native composition, discovery, or H‑S/B is certified by this work.

The real-dossier reconciliation (workspace: `docs_work/tests/AM002/RUN_STATE.md#real-cross-source-reconciliation`) grounds distinction 8 in exact source windows: revisions of estimated change use attributed expression endpoints; Naidu's modeled orbital evolution uses scoped physical state endpoints. Existing forms suffice for the documented design-level candidate. No new vector, schema decision, native round trip or admission follows. Scientific review of the candidate and approval of a subsequent readout are separate gates.

**Exact-expression architecture — design recommendation, not contract adoption.** [Hybrid materialization](EXACT_SOURCE_EXPRESSIONS_AND_ASSEMBLY.md) prefers directly accessible short authorized values and batched references to large/shared bytes. Exact occurrence, retained representation, short guard, semantic interpretation, permission and output insertion are separate. Keep full existing evidence pins; optional HASH32 for local checks, HASH64 only for demonstrated aggregate false-match or prefilter cost. No new canonical flags/types, migration, runtime or production decisions. Actual codec, thresholds, media adapters and export/purge behavior await correctness and scale measurements and separate approval.

**Scoped design decision `4e01c2f1`.** Decision record (workspace: `docs_work/technical_specifications/EXACT_SOURCE_EXPRESSIONS_OWNER_CLOSURE_RU.md`): `edaca1d5d18e41a4def8b535223bb26d13beb80e` accepted as a design proposal; D is preferred. Once authorized short expressions needed by a selection are materialized, their bytes or an in-package handle to the bytes must already be locally accessible to the consumer, with no per-expression lookup back to its source. This is a read-view requirement, not a prescribed storage field. No implementation or merge authority follows.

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

**Current-status qualification, 28 November 2026:** The R12 closeout record (workspace: `research/AM002-REAL-TEXT-DEV/AM002_R12_OWNER_CLOSURE_RU.md`) is `ACCEPT_SCOPED`; the separate R13 mandate (workspace: `research/AM002-REAL-TEXT-DEV/r13-mandate/OWNER_MANDATE_AND_ADDENDUM_RU.md`) covers only the completed first offline stage (workspace: `docs_work/tests/AM002/RUN_STATE.md#r13-offline`), now accepted in scope (workspace: `research/AM002-REAL-TEXT-DEV/AM002_R13_OWNER_CLOSURE_RU.md`). The later R13-B mandate `c8454814` (workspace: `research/AM002-REAL-TEXT-DEV/r13-b-mandate/README.md`) is separate and conditional; its preflight outcome (workspace: `docs_work/tests/AM002/RUN_STATE.md#r13-b-preflight`) is `PARTIAL / NOT_MEASURED`, with no closed-target freeze or new reading, now accepted in the delivered scope (workspace: `research/AM002-REAL-TEXT-DEV/AM002_R13_B_OWNER_CLOSURE_RU.md`). R13-B-R1 (workspace: `docs_work/tests/AM002/RUN_STATE.md#r13-b-r1-stop`) had its own mandate `dcd9a718` and is now accepted as a partial delivery (workspace: `research/AM002-REAL-TEXT-DEV/AM002_R13_B_R1_OWNER_CLOSURE_RU.md`) with `AUTHOR_INTAKE_STOP`. No prior evidence was amended and no corpus was admitted. The recorded decision rules out a full repeat or reopening the draft; any future minimal AND/OR B/W proposal requires confirmed separate channels before corpus preparation and a separate mandate, without increasing the budget. Stage 1 shows a gap between structural provenance and meaning-level grounds, not need for a new validator or an adoption decision. ASTRA-DOCS-02 proposals and earlier snapshot claims retain their historical scope; the supplement was considered but not integrated. No new independent reading, second stage, canonical or release change.

The [recorded R1–R7 outcomes](RESEARCH_TESTS_AND_RESULTS.md#am002-autonomous-r1r7) support keeping distinct stages and provenance: representation, extraction, deterministic compilation, semantic correction/supplementation, edge-local and whole-graph admission, and graph-grounded realization. EXP-02/1, the R4 compiler, R5 exact role subspan, R6 derived admission and R7 compact/Sol were used or accepted only in their exact research scopes. They do not change the five forms, V01–V23, proposed YAML, canonical schema, or production. The transition to planning is a research decision, not an architecture migration. The exact R8 and R9 archives were accepted in scope: R8 does not establish planning benefit, and the R9 evidence-anchor interface and selective retrieval controls do not replace the frozen R8 grades or authorize a production API. The exact R10 archive was accepted in scope. This records scientific disposition, not adoption: conceptual decomposition of six classes, strict native admission of two fixed C1 graphs, automatic E/L/B on distinct denominators, and partial multilingual match evidence. R9/R10 evidence isolates a V13 producer/consumer role incompatibility independent of the literal `ASSESSES_AS_LIKELY` test; it does not authorize removing the guard or changing the profiles. Relative time, nested attribution, focal epistemic force and joint sufficiency remain open. None of these rounds authorizes schema promotion, a new general-purpose semantic matching rule, or automatic knowledge merge. AM002 remains open; the R10 handoff did not authorize R11, which had a separate later mandate. See the working reconciliation for the evidence roles and exact artifact scope; the selected public checkout does not carry that working evidence.

The [isolated R11 study](RESEARCH_TESTS_AND_RESULTS.md#am002-autonomous-r11--typed-contract-transfer) reproduces both legacy role conflicts and demonstrates a reachable typed joint-branch contract, without adopting it. A closed DEV counterexample distinguishes **permission to classify on specified evidence** from holder belief and sufficiency for the physical state. Exact scoped linkage of that permission, local polarity, and temporal target remains an architectural question. This is a failure of the observed typed formulation and delivery, not a proof that the five forms cannot express the distinction by any composition. Preserve boundary membership/unit versus coordinate geometry, author/speaker/addressee versus content, and epistemic mode versus property degree. Scoped acceptance of the exact R11 archive closes the study, not the architectural question. No schema, canonical vector, gate or deployment decision follows without separate project approval.

**30 November 2026 · EXP‑04 (non-normative).** A1 comparison (workspace: `research/AM002-EXP-04/ARCHITECTURE_RU.md`) supports an exact-address sidecar in DEV without proving a native contract. Keep mode/polarity/scope together in readouts, preserve authoritative version and standing, and do not treat an opaque reference as a native typed traversal. EXP‑03 is accepted only within its original lab scope; EXP‑04 remains VERIFY. No change to canonical vocabulary, five forms, V-IDs, production or promotion gates.

**30 November 2026 · EXP‑05 (DEV).** Read-only adjacent native extension (workspace: `research/AM002-EXP-05/ARCHITECTURE_RU.md`) measured exact mapped role content/provenance and lifecycle refusal under frozen S3 gates in disposable PG only. EXP‑04 ACCEPT_SCOPED for LAB, EXP‑05 VERIFY; RC3 authorization conditional gates still blocked. No canonical contract/production change, no universal form conclusion.

## Authority at the 28 November 2026 documentation baseline

Three layers have different evidence. The project-wide model describes proposed uses and distinctions. AM001-PROTO-FINAL-1.0 freezes five forms in a particular experimental baseline. SAS/CIN/SPP describes source occurrence, interpretation and proposition; check the named prototype or INT-03 contract and version for any storage identity claim. The dated [source/citation specification](reference/ATOMIC_KNOWLEDGE_SOURCE_REGISTRY_AND_CITATION_GRAPH.md) records INT-03 S1/F1 0.2.0. The freeze record identifies the separate AM001 baseline. EXP-02 and the R11 laboratory consumer have their own authorities and scopes.

The R12 mandate governs its scoped work. No decision in the supplied records promotes addressable expressions, a conflict logic, a contributor trust policy or an inference rule for new scientific connections to project-wide authority. The 106-entry historical file map records an earlier reorganization.

### Post-RC3 continuity rule

[Scoped acceptance of RC2 and completion of offline RC3](RESEARCH_TESTS_AND_RESULTS.md#rc2-final-rc3-offline) do not authorize an architectural change. Preserve purpose/intent as an open modeling question, not a promoted type. The working tree carries later research than public `main`; the exact-expression docs branch is an accepted design, not an integration. The transfer audit (workspace: `docs_work/tests/AM002/RUN_STATE.md#handoff-reconciliation`) distinguishes research dispositions, later diagnostics, independent evidence and permissions. Each handoff uses a dated checksum-bound copy of the existing records, not a second canonical programme or a new authorization.

**Separate later CR13-R1 mandate.** The [offline evidence](RESEARCH_TESTS_AND_RESULTS.md#am002-cr13-r1) is recorded at `VERIFY` pending independent semantic review, not architecture authority. A scoped constructive representation and contract-specific refusals leave the five forms, V01–V23, AM001 and EXP‑02/1 unchanged. Purpose payload carriage is not semantic admission; native bridge, RC3 model evaluation, TS001 and any change to implementation require their own decision.

<a id="research-decisions"></a>
**30 November Post-CR13 evidence boundary.** [CR13-R2 / CR‑02/08](RESEARCH_TESTS_AND_RESULTS.md#post-cr13-addressed-bindings) is a separate offline result and reader-prep delivery, not a re-evaluation of the 24/24 or a contract change. Existing S3 top-level/lineage reads were exercised; nested typed resolution was inaccessible. Independent reader handoff and any future RC3/model/contract experiment require separate approval. The RC3 supplement (workspace: `research/AM002-REAL-TEXT-DEV/post-cr13-continuation/RC3_PROTOCOL_ADDENDUM_RU.md`) is prospective and distinct from the historical RC3 draft.

**AM002‑EXP‑03 scope, 30 November.** [Isolated addressed-role LAB](RESEARCH_TESTS_AND_RESULTS.md#am002-exp-03-carrier) shows that the measured obligations can use the existing five forms with typed reference links, scope, explicit qualifier polarity and nonpromoted alternatives. This is evidence for a narrow next bridge study, not approval to change canonical roles, architecture, S3 or published contracts. RC3 is still a proposed experiment requiring exact requests, transfer eligibility and a separate budget/launch decision. The CR13‑R2 attestation supplements the record; no historical status was upgraded.

<a id="scientific-proposals-that-may-require-an-owner-decision"></a>

## Open decisions on proposed studies

Registration in the [scientific programme](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#project-wide-research-agenda) preserves a question and a proposed priority. Each experiment requires separate approval before it can run. Adoption of a shared contract or public label requires a separately identifiable decision.

| Trigger | Decision options | Evidence needed |
|---|---|---|
| CR-02/08 proposes merging proposition identities across contexts or systems | Adopt a global key, a versioned matching policy, or reversible candidate links. Until compared, the latter two preserve access to both readings. | A paraphrase and minimally different foil, role binding, effects on old references and a consumer that benefits. [Atom model](ATOM_MODEL_COMPREHENSIVE_DESIGN.md) |
| CR-02/03 proposes a permanent embedded-expression address | Retain existing composition, isolate the scoped EXP-02 adapter, or migrate a versioned contract. | A distinguishing pair, the class of admissible decompositions, the first observable loss and transfer to a specified consumer. EXP-02 report |
| CR-07 proposes a persistent selector or span interchange | Pin bytes, pin a normalized character stream, or support a versioned adapter with explicit units. For multiple media, choose whether typed loci belong in an adapter or common contract. | Repeated quotations, normalization changes, lossless round-trip on old data and failures on a changed unit or selector. [Source design](SOURCE_REGISTRY_AND_TEXT_SPAN_REFERENCES.md) |
| CR-11 proposes inferring from conflict or selecting a current view | Preserve incompatible testimonies in parallel, derive positions by a named rule set, or add a contextual editorial assessment. Preserve the basis of the earlier result. | Same statements with changed holder, evidence, time or scope; record what conclusion must change. [Epistemic principles](SEMANTIC_AND_EPISTEMIC_PRINCIPLES.md) |
| Volunteer work is to move beyond offline fixtures | Choose central processing, consented local processing, or staged use of both. Specify visibility, rights, withdrawal and quotas. | Evidence of correlated error, who sees which material, what can be reproduced after withdrawal, and whose permission covers execution. [Volunteer processing](DISTRIBUTED_VOLUNTEER_PROCESSING.md) |
| CR-12 or automated review proposes a public result label | Publish a candidate with reasons, a scoped finding after independent review, or a narrowly delegated automatic admission. | For novelty, a dated prior-art search and independently tested consequence. For admission, disaggregated false acceptance, omission and abstention. [Scientific programme](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#project-wide-research-agenda) |

Changes to the proposed ordering and the project status of CR-10 through CR-13 belong in dated decisions. A reading note, comparative dossier or chat brief by itself carries no such authorization.

### ASTRA-R2 residual decisions — not adopted runtime changes

| Question | Current disposition | What would justify a decision |
|---|---|---|
| Universal atom granularity | Not established; require task-relative determinacy | Predeclared typed observations, discriminating pairs and executable decoder; external/held-out reader checks |
| Five profiles vs compact core | Keep five; alternative encodings research only | Full declared typed fragment, independent round-trips, context, occurrence and source preservation, cost/extraction evidence |
| Joint CIN readings and grouped applications | Clarify semantic obligations; reuse existing structure first | Independent exchange showing whether existing fields and policies recover the required distinctions; minimal counterexample before extension |
| Durable molecule membership | Optional; no demonstrated semantic superiority in H4 | Equal-obligation comparisons on real data, selection invalidation and complete life-cycle costs |
| Media selectors | Versioned text contract unchanged; compound selector research candidate | Independent resolution and reading of original carriers and scale/legend controls |
| Automatic V inference | All V01–V23 and YAML unchanged | Explicit derived profile, semantics, provenance, countermodel tests and a separate approval decision |

No new run is mandated by this editorial package. See [research routing](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#astra-r2-follow-up).

### Editorial readability and test planning — 30 November 2026

The [introductory guide](START_HERE.md), [worked example](WORKED_KNOWLEDGE_EXAMPLE.md) and [ASTRA-R2 follow-up plan](research/astra-r2-followup-tests.md) are explanatory/planning additions. Proposed priorities and controls do not authorize execution or create run IDs. Use scoped source/representation/consumer/output evidence and an explicit residual before considering any architectural change. No historical dispositions, five forms, frozen contracts or V01–V23 are changed. See the documentation audit (workspace: `DOCUMENTATION_REVIEW_RU.md`) for what could not be verified from this ZIP.
