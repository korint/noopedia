# Noopedia — Documentation Authority, Status, and Open Decisions

The dates and decision identifiers refer to the original records. Historical mandates and sign-off records are cited for provenance and are not part of this edition. [Evidence availability](RESEARCH_TESTS_AND_RESULTS.md#evidence-availability).

The [atom specification](ATOM_SPECIFICATION.md) governs the examples in this edition. The decision record below distinguishes established principles from candidate syntax. For evidence, see [recorded results](RESEARCH_TESTS_AND_RESULTS.md); for the limits of the prototypes, see [project status](PROJECT_STATUS.md). A dated experiment retains its own vocabulary, inputs and acceptance criteria.

<a id="atom-specification-review"></a>

## Atom specification review · 12 December 2026

| Standing | Decision and boundary |
|---|---|
| Established principles | ARD-28–32 define atomic boundaries by meaning. An atom can hold several independently addressable observations. Equivalent knowledge can gain further documentary support; alternatives, contradictions and history remain recoverable. The five expression forms, fourteen conceptual layers and ten broad object templates have distinct functions. ARD-33 applies to the supervised RC1 experiment |
| Design direction for the working profile | One `v` per ATTRIBUTE, keyed `record` and `collection`, stable component addresses, explicit `order` when relevant, decimal strings, direct Boolean values, scoped assertions and documentary evidence. Retrieval should cover the question and its necessary dependencies |
| Resolved example | A separately issued conditional decision can be one atom. The later challenge can have its own atom. Neither requires `qual`. The [worked example](ATOM_WORKED_EXAMPLES.md#committee) distinguishes the two decisions and the evidence for the objection |
| Under consideration | Named `quantity`, `range`, `date`, `time` and `unknown`, the `exactness` modifier and the proposed `atom` handle for an entire root at one revision. Shared `by`, unnamed holders, argument-local conditions, review of imprecise citations and the projection rules are working readings |
| Local convention | `qual.on` groups the targets of one local claim. The decision example requires neither a general address for every clause nor broader ATTRIBUTE subjects or domain-specific operators |
| R2 language studies | [EXP-01–20](RESEARCH_TESTS_AND_RESULTS.md#r2-studies) exposed losses of scope, identity and support even when structural checks passed. The [EXP-09–20 replay](../research/NOOPEDIA-R2-EXP-09-20/README.md) tests particular readers. Checking their capabilities and comparing final text with the supported claims are review criteria, not new grammar, model prompts or production gates |
| Historical evidence | The 9 December input examples, RC1/R3, VG1 and the 11 December review have distinct contracts. Their evidence concerns their own versions. Earlier prompt drafts remain research artifacts |

The [verification record](RESEARCH_TESTS_AND_RESULTS.md#atom-language-review) distinguishes replayed results from new examples. The [open questions](ATOM_OPEN_QUESTIONS.md) distinguish the resolved decision example from the proposed spelling of the reference.

## Object classification, context and provenance

**Object types and domains · 9 December 2026, R5.** The [object-type catalog and Knowledge Tree proposal](OBJECT_TYPES_AND_KNOWLEDGE_TREE.md) explores membership as a relation to a knowledge-domain object with atoms of its own. Celsius is classified as `TECH / measurement_unit`. Other example assignments, including `LOGOS / knowledge_domain`, domain relations and navigation policies remain provisional. Domain assignment is optional. Recover the original 14-domain taxonomy before replacing or extending it. The proposal adds no layer, template, atom form or canonical schema.

**Classification and presentation · 9 December 2026.** Names, synonyms, symbols and classifications are knowledge. Each admitted knowledge object requires classification atoms for its broad template and specific type. The ten templates guide investigation, editing and default presentation without imposing separate storage schemas. `UNITS` is a derived selection of registered units; registration is separate from editing. [Current principles](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#atomic-object-identity-and-classification) · [input validator and unit references](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#atomic-input-and-typed-references) · [template/type profiles](reference/NOOPEDIA_2_TEMPLATE_SYSTEM_V2_UPDATED.md#templates-as-research-editor-and-display-profiles) · [review and isolated evidence](research/atomic-input-and-unit-objects-review-2026-12-09.md). The five forms remain the reference set; the candidate format and resolver are provisional, not canon or production.

**Organization of knowledge · 9 December 2026.** Atomization preserves the questions, dimensions and relationships of the ten templates and the fourteen layers, including the layers’ five distinct functions. This design does not claim to classify all human cognition. [Foundational principle](PROJECT_DESCRIPTION_AND_PHILOSOPHY.md#unity-without-loss-of-organization) · [templates](reference/NOOPEDIA_2_TEMPLATE_SYSTEM_V2_UPDATED.md) · [layers](reference/NOOPEDIA_2_LAYER_MODEL_V2_UPDATED.md). The mapping of ART to the original VIEW filters remains open.

**Research target · 8 December 2026.** Knowledge → Atomization → Accumulation → Retrieval → Reconstruction. The [foundational principle](PROJECT_DESCRIPTION_AND_PHILOSOPHY.md#knowledge-not-text) and [boundary rule](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#5-atomization-boundary-and-stopping-rule) allow a passage to yield no atoms. In “the leaf is green on both sides”, context must identify the leaf, specimen or class and establish the scope of the observation. A diary entry can supply the date without requiring a separate assertion about the date. Encyclopedic, scientific and technical descriptions are primary test material. Literary works can supply knowledge, but reproducing artistic expression is outside this target. Measure the compactness and semantic sufficiency of the inputs actually used for reconstruction, preserving provenance and competing accounts. Earlier studies retain their original definitions, denominators, scores and acceptance scope; linguistic coverage cannot be reinterpreted as knowledge preservation.

### Scope of experimental decisions

**EKE-04C-OFFLINE.** The study tested contextual bindings and found a limit on their applicability. It demonstrated neither general relation handling nor the formation of intrinsic molecules. The internal Stage B records distinguish acceptance of offline feasibility, a partial prospective study and its completed continuation. EKE-04 closed within that experimental scope.

**ARCH-02:** bounded content and witness evidence accepted (internal), excluding PD-03 unsafe directed annotation use and PD-04 unrestricted input handling. No production C1 adoption. The [molecule design](KNOWLEDGE_MOLECULES_AND_COMPOSITION_MODEL.md) distinguishes graph-intrinsic formation as an architectural hypothesis from template selection and presentation.

**Provenance and revision.** Sources, assertions tied to exact source versions, coexisting interpretations and contradictions, independent histories, collaborative correction and reconstruction from the same accumulated knowledge are [project requirements](PROJECT_DESCRIPTION_AND_PHILOSOPHY.md#5-people-technologies-and-the-work-of-interpretation). The [DOC/VER–SAS/CIN/SPP mapping](SOURCE_REGISTRY_AND_TEXT_SPAN_REFERENCES.md#first-class-sources-and-atomic-provenance) reuses existing roles; the [relationship crosswalk](ATOM_VECTOR_RELATION_CATALOG.md#conceptual-relationship-crosswalk) classifies candidates and research gaps without changing definitions. No implementation, canonical promotion or scientific regrading follows. RT-RECON-03 revision 2 (internal) separately received scoped DEV acceptance with no canonical adoption, full native import or TS001 run. The recommendation alone did not authorize a successor. [RT-RECON-04](RESEARCH_TESTS_AND_RESULTS.md#rt-recon-04) subsequently received separate, scoped acceptance for versioned readback and reconstruction. [TS001](research/ts001-planned-study.md#prospective-multi-source-and-version-coverage) is `NOT_RUN`. AM001 remains FROZEN, AM002 OPEN, RT-RECON-01/02 and EKE-03/04 closed in scope, and EKE-05 deferred.

## How to decide what a claim authorizes

| Layer | Authority |
| --- | --- |
| **Scientific model** | The [knowledge-first principle](PROJECT_DESCRIPTION_AND_PHILOSOPHY.md#knowledge-not-text) defines the research target; the [structural model](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md) describes the knowledge distinctions that must survive. AM001's five forms are an unchanged reference set, not a ceiling. Add or simplify a representation only when tests of the relevant meanings justify it. |
| **Implementation design** | The [lifecycle](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md) and detailed candidates describe possible interfaces. A storage choice or experiment-specific guard does not set the boundaries of the scientific model. |
| **Evidence** | The [results](RESEARCH_TESTS_AND_RESULTS.md) explain what was actually observed at each stage. A public account is not a release of the original evidence, and exact replay is not independent semantic replication. |
| **Adoption and release** | A test result alone does not authorize implementation, native issuance, changes to frozen contracts, or operational publication. |

## Historical AM002 decisions by study

Each decision applies to the stated experiment. The AM002 numbers below are unrelated to the R2 language study numbers.

**04 December 2026 — EXP‑33B / ARCH-REVIEW-01 / ARCH-01.** [EXP‑33B](RESEARCH_TESTS_AND_RESULTS.md#am002-exp33b) is accepted only in the scope reproduced by the scientific lead. ARCH-REVIEW-01 is closed as consultation. [ARCH-01](RESEARCH_TESTS_AND_RESULTS.md#am002-arch01) is scientifically accepted within the independently reproduced bounded scope, including negative findings. Experimental V1 and K2 are not approved standards. The separate [ARCH-01-R1](RESEARCH_TESTS_AND_RESULTS.md#am002-arch01-r1) decision accepts V1.1 only as a bounded experimental read contract. The index representation observation is not part of the frozen suite; canonical integer addresses and resource limits govern later experiments. The ARCH-02 handoff granted no execution authority; later separate authorization does not follow from acceptance of V1.1. Frozen results, AM001, the historical projector, production, and independent EXP‑34A conditions are unchanged.

**EXP-34A — final lead decision.** Exact decision and closeout register `VERIFY / RESEARCH_DONE / ACCEPT_SCOPED` for partial evidence from one valid AI reading and the independently replayed compact archive. Keep the five forms, DIRECT as the experimental baseline and dynamic molecules as a candidate abstraction. Do not adopt lexical SELECT or a mandatory persistence strategy; V1.1 remains a separately accepted, bounded read contract, not a validated composer. No independent semantic confirmation or matched model comparison; no new run or architecture change. AM002 OPEN.

**Consolidated AM002 position.** The [EXP-33/ARCH-01 synthesis](research/am002-exp33-arch01-consolidated-findings.md#architectural-position-and-requirements-for-what-follows) records existing commitments, accepted experimental contracts, non-adopted alternatives and unresolved properties separately. No historical wire, projector, fundamental form or production schema changes. The historical records distinguish execution status from the subsequent scientific assessment.

[EXP‑28](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#exp28-semantic-whole-atomization) received limited scientific acceptance after replay. In the two-document DEV comparison of B2 assignments, grouped formalization did not improve aggregate strict continuity (`NO_NET_STRICT_GAIN`). This does not authorize a native, storage, production or model rerun. EXP‑27 limited receipt (internal) records the scientific lead's exact claimed checks and their limits, without changing frozen EXP‑27 ratings or promoting a general LOCAL advantage.

[EXP‑19](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#exp19-handovers) is scoped DEV evidence: formal addressability, document-bound reading and realization are distinct; new partial readouts do not create native or publication standing. No stock or gate authority inferred.

**EXP‑18:** scoped experiment and STOP map (internal). Readable answer and a valid reference list are not evidence that typed meaning survived. Incremental reuse of a shared branch does not license current standing or a new storage architecture. EXP‑17 scientific lead scope and late negative diagnostics recorded separately, with historical scores untouched.
**EXP‑17:** [interfaces and boundaries](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#exp17-handovers); [exact DART trace](WORKED_KNOWLEDGE_EXAMPLE.md#actual-dart-exp17). Closed DEV LAB on archived readback. Live withdrawal, publication, advantage over typed query and working AUTO were not established. No new canonical schemas or changes to formal gates.
**EXP‑16:** [actually verified bounded DEV](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#exp16-handovers). Subject scope, extended target and document truth are separate. Limited keyless typed handoff and independent relation revocation in disposable PG do not establish natural AUTO issue, world truth or authorization to change frozen contracts. Late EXP‑15 diagnostics are separate; frozen results and release gates unchanged.
**EXP‑15:** [actually executable keyless route](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#exp15-handovers) and [operational trace](WORKED_KNOWLEDGE_EXAMPLE.md#actual-fomc-exp15). Separate evaluation only after seal; AUTO-to-native crosswalk is absent. Do not present authored PG lifecycle as automatic source admission.

**EXP‑14:** [one operational trace](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#exp14-handovers) in existing architecture, operation proof, authored speech controls and live readout reported separately. New original R2 lead attachment is separately registered; EXP‑13 frozen absence report remains valid for its time. No schema, deployment or release change.

**EXP‑13:** bounded evidence separately supports P1 wire/documentary gain, historical native qualifier refusal and an opt-in B REF reader. [Maintained architecture](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#architecture-start) and file registry distinguish archived provisions, DEV implementations, proposals and formal release. No status upgrade for the latter.

**EXP‑12‑R2:** bounded evidence (internal) establishes active-backend compatibility, not row adherence, new semantic forms or release. R2 negative strict AUTO result, prior EXP‑12 PARTIAL unchanged; no production promotion and no reassignment of formal decision authority.

**EXP‑12 DEV partial.** Evidence (internal) makes reference/state and dependency constraints inspectable; no real B/C readout after backend rejection. This does not amend the canonical atom/role contracts, treat authored REF as validation or authorize rollout. EXP‑11 later lead receipt is offline only.

**EXP‑11 documentation status.** A/B/C evidence (internal) supports a bounded research extension of EXP‑10, not a product schema or native AUTO acceptance. The suggested distinct states of membership and role-bound payload typing are open proposals. Archived receipts and program gates retain precedence.

**EXP‑10 documentation status.** DEV profile and evidence document a reproducible experimental interface, not production admission, ontological authority or independent semantic validation. Model readouts remain advisory. The scientific package keeps old results and bases immutable; open decisions and formal gates are not overridden.

## Provenance of the 16 November 2026 reorganization

The principles recorded on 15–16 November draw on Vernadsky’s common scientific apparatus and the noosphere. Articles should trace changes in understanding. Multiple perspectives (MPOV) are situated projections of a shared subject.

The historical source collection comprised `noo_mdfile.zip` (106 Markdown files), `added_info.txt` and an excerpt from the project discussion of 15 November. It did not document the live code, deployment or current repository history.

> **2026-11-16 terminology normalization:** This edition uses **SAS** for the source-assertion role in the **SAS/CIN/SPP** model, including in archived research notes and illustrative record identifiers. The amendment is editorial: historical reports are not re-run, and it does not prove that corresponding runtime symbols, database columns, or frozen code contracts were renamed. Check actual source code and accepted database schemas before applying naming changes to a running system. The original SHA-256 hashes are preserved in `SOURCE_FILE_MAP.csv`; the packaged hashes reflect these explicit corrections.

**ASTRA-R2 documentation integration, 30 November 2026.** The external review of pinned layer A and its replay package clarify mathematical assumptions and candidate semantic safeguards. This November study is distinct from the December R2 language series. It authorizes no implementation, new fields or V-IDs, two-constructor migration, molecule table or change to frozen AM001/AM002 contracts and acceptance gates. The [integration record](research/astra-r2-review.md) and [results register](RESEARCH_TESTS_AND_RESULTS.md#astra-r2-results) state exact scope. The 30 November integration recorded its own before-and-after hashes, separate from the historical `SOURCE_FILE_MAP.csv`.

## 1. How to read this package

The original archive combined design principles, proposed interfaces and historical evidence. Their roles differ:

| Kind | Source or location | How it should be used |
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
| Dated trials, audits and acceptance records | Internal research archive | Evidence about a particular study and version. The public edition summarizes selected findings. |
| Live implementation and permissions | **Not supplied here** | Must be checked in the actual repository and against current project decisions before making operational claims. |

The 22 October 2026 operational README listed INT-04 S1 as the next milestone. Like the November D12 audit prompts, it documents a plan, not execution. Interpret status labels against the dated version and its evidence.

## 2. Explicit distinctions preserved in this revision

**ARD-33 · 10 December 2026.** AUTO-RECON-01 received scoped acceptance. RC1 is restricted to supervised experiments. The result concerns the tested representation and prompts; it does not establish a general storage schema or qualify unattended interchange between models. See the [dated research entry](RESEARCH_TESTS_AND_RESULTS.md#auto-recon-01--r6-review-and-rc1-finalization).

CR‑02/08 closeout `7f0fb2cc`: both frozen studies are accepted in their scopes; the reported lab reproduction on saved views is separate from both the original local-runtime replay and the later diagnostic. No native join, architecture changes or new study is authorized. A missing evidence-derived output row is not a verdict on the declared query object. Research closure now requires updating directly affected central documentation for all outcomes and diagnostics (see AGENTS §5).

Decision `8f71c4b7` accepted the earlier wire observation and set a scientific priority for explicitly addressable roles. The typed follow-up did not accept a native join, storage change, identity system or general query contract. Keep observed native bindings/identity verdicts separate from the laboratory operation and from production claims.

The CR-02/CR-08 offline witness (internal) is research evidence about an archived consumer's input contract, not a new authority, schema, inference rule or accepted equivalence criterion. Its reference-level joint-binding contrast and wire-level collision are recorded separately from the native query, which is `NOT_MEASURED`.

1. **Research aim and implementation.** Noopedia asks whether a shared, revisable organization of knowledge can support new inquiry. An encyclopedia is one possible use; the atomization tools and interfaces are means of investigating that question.
2. **Unity, continuity, and commonality are the three foundational ideas.** Connected knowledge must retain source and perspective distinctions; revision history and human correction remain part of later inquiry; collective access and work remain central without overriding rights.
3. **Multiple perspectives (MPOV) are projections.** Views such as Soviet and American perspectives may have different emphases over the same subject. Meaningful differences need not be factual disputes, and projection does not rewrite provenance or factual status.
4. **Meaning, source support, and truth are separate.** A source can contain a statement faithfully while the statement itself is false or unverified.
5. **Knowledge extraction and expected-question derivation are separate.** A schema can suggest what to ask, not supply what is absent.
6. **Permanent atom ranking and context-specific ranking are different.** The project calls for ranking at assembly time according to context.
7. **Entity templates and output templates are different concepts.** Older V2 *Template System* documents specify entity-type fields and rules; the new assembly principle covers selection, grouping, ranking, and presentation. They need an explicit mapping, not an accidental same-name merge.
8. **A subject’s history, the history of understanding it, and the history of source/record revisions are different.** For supported and relevant cases, encyclopedia articles should describe historical interpretations and shifts of understanding, with attribution and temporal/epistemic controls. This is not fulfilled by MPOV alone or a revision timeline.
9. **Research directions and implemented UI are different.** Noo-View/Noo Atlas are part of the vision; specific integration features require code and run-time evidence.
10. **Admission and publication are different.** Traceable source content and an internal accepted proposition are not automatically independently established world knowledge or an approved public claim.

**Research priority · 7 December 2026.** Evaluate automatic intake separately from the capacity to represent, correct, retrieve and recompose knowledge. Authored and corrected content should retain evidence and history across presentations, independently of source or article order. Molecules are optional. Compare extraction precision and coverage, representation adequacy, local correctability, operational availability and reconstruction fidelity separately. AI-assisted review and deterministic simulations in DEV do not measure usability for human editors. This priority changes neither the frozen contracts nor the earlier results. See the [structural model](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#representation-and-converter) and [round-trip research rationale and subsequent issuance](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#round-trip-priority--original-rationale-and-subsequent-issuance).

CR‑05/06 Semantic Whole is one completed non-normative offline R11 lab comparison, not an architecture decision or a change to history. The ability to recompute the same order from comparable bounds does not replace the separately preserved record that the source itself stated the relation. A narrower event view need not expose either joint basis. Scoped acceptance `bc31de80` and separate post-freeze diagnostic are recorded outside the frozen result. No cross-source adjudication, general membership result, native composition, discovery, or H‑S/B is certified by this work.

The real-dossier reconciliation (internal) grounds distinction 8 in exact source windows: revisions of estimated change use attributed expression endpoints; Naidu's modeled orbital evolution uses scoped physical state endpoints. Existing forms suffice for the documented design-level candidate. No new vector, schema decision, native round trip or admission follows. Scientific review of the candidate and approval of a subsequent readout are separate gates.

**Exact-expression architecture — design recommendation, not contract adoption.** [Hybrid materialization](EXACT_SOURCE_EXPRESSIONS_AND_ASSEMBLY.md) prefers directly accessible short authorized values and batched references to large/shared bytes. Exact occurrence, retained representation, short guard, semantic interpretation, permission and output insertion are separate. Keep full existing evidence pins; optional HASH32 for local checks, HASH64 only for demonstrated aggregate false-match or prefilter cost. No new canonical flags/types, migration, runtime or production decisions. Actual codec, thresholds, media adapters and export/purge behavior await correctness and scale measurements and separate approval.

**Scoped design decision `4e01c2f1`.** Decision record (internal): `edaca1d5d18e41a4def8b535223bb26d13beb80e` accepted as a design proposal; D is preferred. Once authorized short expressions needed by a selection are materialized, their bytes or an in-package handle to the bytes must already be locally accessible to the consumer, with no per-expression lookup back to its source. This is a read-view requirement, not a prescribed storage field. No implementation or merge authority follows.

## 3. Issues requiring an authoritative decision or verification

- **Distributed contributor processing:** Noopedia@home is a proposed execution layer. The two equally valid contributor modes (server-side donated API capacity and Python workers run by volunteers), one-key reference baseline, double candidate executions, subsequent server-controlled independent verification, protocol negotiation, credential security, legal eligibility, and governance are not implemented or automatically approved by this documentation.
- **Philosophy and scope:** a possible contribution to the development of the noosphere is an aspiration, not a measured effect. Vernadsky’s ideas motivate the inquiry; the engineering methods are contemporary.
- **MPOV projection requirement:** national, cultural, or institutional perspectives need not be antagonistic or false. Verify perspective sourcing, provenance stability, and appropriate comparison behavior independently in the real system.
- **Evolution-of-understanding article requirement:** showing how understanding changed is a core planned article feature. The supplied archive does not demonstrate that the current article compiler implements intellectual-history coverage; verify in code and independent cases, reusing existing systems before proposing new persistent structures.
- **Natural-language semantic syntax (English case):** The program-like analogy is a research method for preserving meaning-bearing grammatical distinctions, not an ontology claiming that English is a programming language. Any new `phase`/`tense`/`change_of_state` contract requires real contrast-case evidence and separate schema approval; this documentation change is not a product modification. See `docs/ENGLISH_AS_SEMANTIC_SYNTAX_FOR_ATOMS.md`.
- **Product status:** evidence from a prototype, archived run or deterministic replay applies to its stated environment. Claims about a deployed system require observations of that system.
- **Terminology and schema:** align `SAS/CIN/SPP`, molecule, entity-template, and output-template usages against the actual accepted code and frozen contracts before implementing a new ranking interface.
- **Original “hard facts” phrasing:** some early project introductions contrast indisputable hard facts with narratives; newer semantic principles reject the inference that an apparently factual assertion, including a date or coordinate, is automatically beyond dispute. Use the stricter source-support/world-truth distinction in new prose, without rewriting the historical source.
- **Openness and access policy:** the philosophical preference for inspectable, widely reusable research and the earlier policy proposals regarding commercial APIs/structured access may not coincide. Do not silently treat either as a final deployed legal or governance policy.
- **Ingestion and licensing:** older source-policy decisions (including a Wikipedia-oriented strategy) are dated design positions. Actual source rights, service terms, attribution, redistribution obligations, and operation mode need current verification.
- **Implementation boundaries:** the preferred approach is to reuse the D11 article compiler and the existing semantic core. This is an intended candidate path, not evidence of deployed molecular ranking.

## 4. Precedence and maintenance

**Permanent definition-registration policy.** Before first use of any added, changed, deprecated or removed machine definition, register it in the appropriate authoritative catalog. This includes fundamental forms, fields, value/data types, predicates, signatures and roles, semantic/logical operators, address/reference types, relationships and vectors, formation and normalization rules, validation/admission, working states/transitions and diagnostic or refusal codes. Use the existing authoritative catalogs where possible; distinguish proposed, experimental, scoped-accepted experimental, canonical, deprecated and historical. Keep independent status dimensions and frozen predecessors. The [file index](FILE_INDEX.md#structural-and-semantic-definition-authorities) routes definitions; the closeout protocol (internal) requires a Stage A inventory and Stage B scope reconciliation even when the answer is no changes.

For future maintenance, use this order of reasoning:

1. Current project decisions and applicable legal and security requirements.
2. Verified repository contracts, existing code, tests, and live state (as applicable).
3. Accepted, scoped technical contracts and independent acceptance evidence for their exact versions.
4. Project principles and architecture documents as interpretive constraints, with their version labels.
5. Historical plans, research prompts, work reports, and experiments as context—not as current authorizations.

Preserve historical verdicts. Date new findings in the maintained overview or a separate evidence record, without duplicating the active task register.

## 5. Reorganization guarantee

The 16 November reorganization mapped each of the 106 Markdown files in `noo_mdfile.zip` to a single destination. [SOURCE_FILE_MAP.csv](SOURCE_FILE_MAP.csv) records the historical paths and hashes before and after editorial corrections. The Russian `added_info.txt` informed two English guides. The map describes that archive, including internal records; it is neither an inventory of public downloads nor a current checksum manifest. The reorganization changed no product code, databases, permissions or licenses.

## Comparative research and evidence boundary (2026-11-25)

The bibliography and comparative program identify relevant external methods and future comparisons. The supplied MINI-04 and MINI-05 final reviews support scoped experimental findings only. Context-sensitive event/state/period meaning, link endpoints, attribution binding, observation and group scope are research questions; no canonical field, form, relation or implementation was adopted. The R4 reconciliation compared the R3 roadmap and test matrix with two post-MINI-05 snapshots and the MINI-05 evidence archive. The literature plan prioritized UMR. MINI-06 was still prospective at that date; its [later results](RESEARCH_TESTS_AND_RESULTS.md#mini-06--fixed-membership-versus-the-same-graph) are recorded separately.

### Research-process decision (2026-11-25)

Continuous study of existing scientific work is an established project research principle. UMR is explicitly prioritized for the investigation of typed atom vectors and semantic links. The [comparative program](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md) records the method and research questions. This decision does not adopt a new schema, relation type, graph backend or numerical embedding, authorize new runs, or reopen frozen AM001/AM002 evidence.

## AM002 DEV evidence and architectural authority

**Disposition on 28 November 2026:** The R12 closeout record is `ACCEPT_SCOPED`; the separate R13 mandate covers only the completed first offline stage, now accepted in scope. The later R13-B mandate `c8454814` is separate and conditional; its preflight outcome is `PARTIAL / NOT_MEASURED`, with no closed-target freeze or new reading, now accepted in the delivered scope. R13-B-R1 had its own mandate `dcd9a718` and is now accepted as a partial delivery with `AUTHOR_INTAKE_STOP`. No prior evidence was amended and no corpus was admitted. The recorded decision rules out a full repeat or reopening the draft; any future minimal AND/OR B/W proposal requires confirmed separate channels before corpus preparation and a separate mandate, without increasing the budget. Stage 1 shows a gap between structural provenance and meaning-level grounds, not need for a new validator or an adoption decision. ASTRA-DOCS-02 proposals and earlier snapshot claims retain their historical scope; the supplement was considered but not integrated. No new independent reading, second stage, canonical or release change.

The [recorded R1–R7 outcomes](RESEARCH_TESTS_AND_RESULTS.md#am002-autonomous-r1r7) support keeping distinct stages and provenance: representation, extraction, deterministic compilation, semantic correction/supplementation, edge-local and whole-graph admission, and graph-grounded realization. EXP-02/1, the R4 compiler, R5 exact role subspan, R6 derived admission and R7 compact/Sol were used or accepted only in their exact research scopes. They do not change the five forms, V01–V23, proposed YAML, canonical schema, or production. The transition to planning is a research decision, not an architecture migration. The exact R8 and R9 archives were accepted in scope: R8 does not establish planning benefit, and the R9 evidence-anchor interface and selective retrieval controls do not replace the frozen R8 grades or authorize a production API. The exact R10 archive was accepted in scope. This records scientific disposition, not adoption: conceptual decomposition of six classes, strict native admission of two fixed C1 graphs, automatic E/L/B on distinct denominators, and partial multilingual match evidence. R9/R10 evidence isolates a V13 producer/consumer role incompatibility independent of the literal `ASSESSES_AS_LIKELY` test; it does not authorize removing the guard or changing the profiles. Relative time, nested attribution, focal epistemic force and joint sufficiency remain open. None of these rounds authorizes schema promotion, a new general-purpose semantic matching rule, or automatic knowledge merge. AM002 remains open; the R10 handoff did not authorize R11, which had a separate later mandate. See the working reconciliation for the evidence roles and exact artifact scope; the selected public checkout does not carry that working evidence.

The [isolated R11 study](RESEARCH_TESTS_AND_RESULTS.md#am002-autonomous-r11--typed-contract-transfer) reproduces both legacy role conflicts and demonstrates a reachable typed joint-branch contract, without adopting it. A closed DEV counterexample distinguishes **permission to classify on specified evidence** from holder belief and sufficiency for the physical state. Exact scoped linkage of that permission, local polarity, and temporal target remains an architectural question. This is a failure of the observed typed formulation and delivery, not a proof that the five forms cannot express the distinction by any composition. Preserve boundary membership/unit versus coordinate geometry, author/speaker/addressee versus content, and epistemic mode versus property degree. Scoped acceptance of the exact R11 archive (internal) closes the study, not the architectural question. No schema, canonical vector, gate or deployment decision follows without separate project approval.

**30 November 2026 · EXP‑04 (non-normative).** A1 comparison (internal) supports an exact-address sidecar in DEV without proving a native contract. Keep mode/polarity/scope together in readouts, preserve authoritative version and standing, and do not treat an opaque reference as a native typed traversal. At this stage, EXP‑03 had acceptance only for the original laboratory scope and EXP‑04 was at `VERIFY`. No change to canonical vocabulary, five forms, V-IDs, production or promotion gates.

**30 November 2026 · EXP‑05 (DEV).** Read-only adjacent native extension (internal) measured exact mapped role content/provenance and lifecycle refusal under frozen S3 gates in disposable PG only. By this stage, EXP‑04 had `ACCEPT_SCOPED` for the laboratory comparison and EXP‑05 was at `VERIFY`. The conditions for the RC3 model study were not yet met. No canonical or production change followed.

<a id="scientific-model-boundary--exp27-owner-clarification"></a>

## Scientific model boundary — EXP‑27 clarification

The EXP‑27 decision (internal) preserves historical AM001 reproducibility but removes any interpretation that five baseline forms cap the evolving research model. Research may examine additional forms, operators, relations and ways of organizing knowledge on demonstrated need. Diagnose missing expressibility separately from role/scope vocabulary, vector semantics, readout and prose composition. Neither a proposal nor a successful local test itself changes frozen contracts, native authority or a production schema.

## Authority at the 28 November 2026 documentation baseline

Three layers have different evidence. The project-wide model describes proposed uses and distinctions. AM001-PROTO-FINAL-1.0 freezes five forms in a particular experimental baseline. SAS/CIN/SPP describes source occurrence, interpretation and proposition; check the named prototype or INT-03 contract and version for any storage identity claim. The dated [source/citation specification](reference/ATOMIC_KNOWLEDGE_SOURCE_REGISTRY_AND_CITATION_GRAPH.md) records INT-03 S1/F1 0.2.0. The freeze record (internal) identifies the separate AM001 baseline. EXP-02 and the R11 laboratory consumer have their own authorities and scopes.

The R12 mandate (internal) governs its scoped work. No decision in the supplied records promotes addressable expressions, a conflict logic, a contributor trust policy or an inference rule for new scientific connections to project-wide authority. The 106-entry historical file map records an earlier reorganization.

### Post-RC3 continuity rule

[Scoped acceptance of RC2 and completion of offline RC3](RESEARCH_TESTS_AND_RESULTS.md#rc2-final-rc3-offline) do not authorize an architectural change. Preserve purpose/intent as an open modeling question, not a promoted type. The transfer record distinguished acceptance of the exact-expression design from integration. The transfer audit (internal) distinguishes research dispositions, later diagnostics, independent evidence and permissions.

**CR13-R1 · 29 November 2026.** The [offline evidence](RESEARCH_TESTS_AND_RESULTS.md#am002-cr13-r1) was recorded at `VERIFY`; independent semantic review had not run. A scoped constructive representation and contract-specific refusals leave the five forms, V01–V23, AM001 and EXP‑02/1 unchanged. Purpose payload carriage is not semantic admission; native bridge, RC3 model evaluation, TS001 and any change to implementation require their own decision.

<a id="research-decisions"></a>
**30 November Post-CR13 evidence boundary.** [CR13-R2 / CR‑02/08](RESEARCH_TESTS_AND_RESULTS.md#post-cr13-addressed-bindings) prepared separate offline reader packets without re-evaluating the 24/24 result or changing the contract. S3 supported top-level and lineage reads, but nested typed resolution was inaccessible. Independent reader handoff and any future RC3/model/contract experiment require separate approval. The RC3 supplement (internal) is prospective and distinct from the historical RC3 draft.

**AM002‑EXP‑03 scope, 30 November.** [Isolated addressed-role LAB](RESEARCH_TESTS_AND_RESULTS.md#am002-exp-03-carrier) shows that the measured obligations can use the existing five forms with typed reference links, scope, explicit qualifier polarity and nonpromoted alternatives. This is evidence for a narrow next bridge study, not approval to change canonical roles, architecture, S3 or published contracts. At that point, the RC3 model comparison was a proposal. The [later RC3 MODEL R1 results](RESEARCH_TESTS_AND_RESULTS.md#am002-rc3-model-r1) are descriptive. Neither that comparison nor the CR13‑R2 attestation changes the earlier dispositions.

<a id="scientific-proposals-that-may-require-an-owner-decision"></a>

## Open decisions on proposed studies

Registration in the [scientific programme](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#project-wide-research-agenda) preserves a question and a proposed priority. Each experiment requires separate approval before it can run. Adoption of a shared contract or public label requires a separately identifiable decision.

| Trigger | Decision options | Evidence needed |
|---|---|---|
| CR-02/08 proposes merging proposition identities across contexts or systems | Adopt a global key, a versioned matching policy, or reversible candidate links. Until compared, the latter two preserve access to both readings. | A paraphrase and minimally different foil, role binding, effects on old references and a consumer that benefits. [Atom model](ATOM_MODEL_COMPREHENSIVE_DESIGN.md) |
| CR-02/03 proposes a permanent embedded-expression address | Retain existing composition, isolate the scoped EXP-02 adapter, or migrate a versioned contract. | A distinguishing pair, the class of admissible decompositions, the first observable loss and transfer to a specified consumer. EXP-02 report (internal) |
| CR-07 proposes a persistent selector or span interchange | Pin bytes, pin a normalized character stream, or support a versioned adapter with explicit units. For multiple media, choose whether typed loci belong in an adapter or common contract. | Repeated quotations, normalization changes, lossless round-trip on old data and failures on a changed unit or selector. [Source design](SOURCE_REGISTRY_AND_TEXT_SPAN_REFERENCES.md) |
| CR-11 proposes inferring from conflict or selecting a current view | Preserve incompatible testimonies in parallel, derive positions by a named rule set, or add a contextual editorial assessment. Preserve the basis of the earlier result. | Same statements with changed holder, evidence, time or scope; record what conclusion must change. [Epistemic principles](SEMANTIC_AND_EPISTEMIC_PRINCIPLES.md) |
| Volunteer work is to move beyond offline fixtures | Choose central processing, consented local processing, or staged use of both. Specify visibility, rights, withdrawal and quotas. | Evidence of correlated error, who sees which material, what can be reproduced after withdrawal, and whose permission covers execution. [Volunteer processing](DISTRIBUTED_VOLUNTEER_PROCESSING.md) |
| CR-12 or automated review proposes a public result label | Publish a candidate with reasons, a scoped finding after independent review, or a narrowly delegated automatic admission. | For novelty, a dated prior-art search and independently tested consequence. For admission, disaggregated false acceptance, omission and abstention. [Scientific programme](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#project-wide-research-agenda) |

A dated decision is required to change the proposed order or project status of CR-10 through CR-13. A literature review or comparison supplies evidence for such a decision.

### ASTRA-R2 residual decisions — not adopted runtime changes

| Question | Current disposition | What would justify a decision |
|---|---|---|
| Universal atom granularity | Not established; require task-relative determinacy | Predeclared typed observations, discriminating pairs and executable decoder; external/held-out reader checks |
| Five profiles vs compact core | Keep the five in the frozen baseline; evolving research is open to justified alternatives, including new forms | Full declared typed fragment, independent round-trips, context, occurrence and source preservation, cost/extraction evidence |
| Joint CIN readings and grouped applications | Clarify semantic obligations; reuse existing structure first | Independent exchange showing whether existing fields and policies recover the required distinctions; minimal counterexample before extension |
| Durable molecule membership | Optional; no demonstrated semantic superiority in H4 | Equal-obligation comparisons on real data, selection invalidation and complete life-cycle costs |
| Media selectors | Versioned text contract unchanged; compound selector research candidate | Independent resolution and reading of original carriers and scale/legend controls |
| Automatic V inference | All V01–V23 and YAML unchanged | Explicit derived profile, semantics, provenance, countermodel tests and a separate approval decision |

The [proposed follow-up studies](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#astra-r2-follow-up) remain unassigned by this record.

### Editorial readability and test planning — 30 November 2026

The [introductory guide](START_HERE.md), [worked example](WORKED_KNOWLEDGE_EXAMPLE.md) and [ASTRA-R2 follow-up plan](research/astra-r2-followup-tests.md) are explanatory/planning additions. Proposed priorities and controls do not authorize execution or create run IDs. Use scoped source/representation/consumer/output evidence and an explicit residual before considering any architectural change. No historical dispositions, five forms, frozen contracts or V01–V23 are changed. The 30 November review records the verification limits of that archive.
