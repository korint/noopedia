# Noopedia — Knowledge Lifecycle and Architecture

<a id="architecture-start"></a>

## Start here: follow one piece of knowledge

**This is an architecture map, not the definition of knowledge or an inventory of running services.** Start with the [logical model](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md) for what must survive; read the [worked example](WORKED_KNOWLEDGE_EXAMPLE.md) for a trace. Implementations and experiment-specific wire formats are replaceable. The frozen AM001 reference remains unchanged.

Start with an **exact source version and passage**, not a model statement. Ask what that source states (**SAS**), what it means in context (**CIN**), and under what policy it is comparable (**SPP**). Follow an admitted occurrence to an evidence-bound result: full, partial, or withheld. On reuse, check that the source, authority and every required dependency are still current. This page is the maintained map and handover protocol, **not** a live service inventory or a replacement for the frozen machine contracts.

## 1. A reusable knowledge substrate

[Worked example: measurement, interpretation, composition and withdrawal](WORKED_KNOWLEDGE_EXAMPLE.md). The example is logical, not a claim about a live implementation.

This is a **proposed architecture in service of a wider philosophical mission**, not the definition of Noopedia. The project aims to develop a common human scientific apparatus, inspired by Vernadsky's account of scientific thought and the noosphere. **Unity, continuity, and commonality of knowledge** are the foundational principles; SAS/CIN/SPP and later mechanisms can evolve. See [Vernadsky and the Noosphere](VERNADSKY_NOOSPHERE_AND_SCIENTIFIC_APPARATUS.md).

Noopedia's intended unit of reuse is evidence-grounded meaning, not the document page. A source may mention many subjects and may establish different claims with different time, scope, modality, and attribution. The same accepted knowledge may contribute to an article, timeline, comparative review, Noo-View graph, or Noo Atlas display without reclassifying that claim as a new independent source.

```text
SOURCE       exact permitted version → passage(s), provenance and rights
MEANING      source assertion → contextual reading → comparable proposition when warranted
             candidate meanings → atoms, typed roles and supported links
COMPOSITION  question + eligible graph → purpose-specific wholes + actual input
EXPRESSION   new article or other view → check fidelity and input support
PUBLICATION  separate decision; a valid candidate or fluent draft is not approval
```

Arrows locate questions to check, not mandatory storage or model steps. An author may supply a typed reference directly from the source; AUTO may separate the preliminary meaning analysis (B1) from formalization (B2). A later writer sees only its actual input, not everything reachable in a database or everything stated in the original. A usable citation does not make an interpretation correct, a linked graph does not guarantee that all meaning reached the writer, and a correct sentence alone does not demonstrate continuity.

These are **conceptual separations**, not necessarily process, microservice, table, or queue boundaries. The exact implementation must be checked against source code and authoritative frozen contracts.

The [logical atom model](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md) defines semantic distinctions to preserve, not mandatory storage tables. Evidence from several sources can support complementary or conflicting claims in one view. Keep their attributions and time scopes distinct; resolve identity or claim dependence only with evidence, not by matching labels or values. The reserved [TS001](PROJECT_STATUS.md#ts001-cross-source-knowledge-to-narrative-assembly) study of unsequenced multi-source composition has **not run**. Scoped demonstrations are not that test.

## 2. Information that must not be collapsed

| Distinction | Why it matters |
| --- | --- |
| Source expression vs. semantic content | Identical words can convey different meanings in different contexts; one meaning may have different linguistic expressions. |
| Source composition vs. semantic dependency vs. output order | Preserve original sequence and meaningful temporal/logical/narrative constraints without making a source's exposition order the permanent order of reusable knowledge. |
| Source identity/link vs. authenticated version and evidence | A URL or a reported citation is not proof that a specific original version or passage was inspected; retain verified anchors and access limitations. |
| Assertion (SAS) vs. interpretation (CIN) vs. proposition (SPP) | Contextual resolution and normalization must not erase what was actually written. |
| Source support vs. world truth | A perfectly cited statement may still be false, mistaken, or contested. |
| Claim vs. quotation vs. hypothesis vs. prescription | The type of speech act, modality, stance, conditions, and operator scope change its interpretation. |
| Identity vs. content equivalence | Two references to an entity do not establish that two claims have the same meaning. |
| Source repetition vs. independent corroboration | Multiple reprints or derivatives can reflect the same origin rather than independent evidence. |
| Knowledge vs. question | An expected value absent from the evidence is a question, not a stored zero-valued fact. |
| Eligibility vs. contextual priority | Knowledge admissible in a representation need not be important in that particular representation. |
| Atom rank vs. molecule importance vs. presentation order | These are context-dependent operations with different meanings and constraints. |
| Perspective projection (MPOV) vs. competing truth claims | Different institutional, cultural, or historical views may emphasize different aspects of the same subject without disagreeing on verified facts. A lens changes presentation, not underlying evidence or canonical claim meaning. |
| Subject history vs. history of understanding vs. source/record history | An event chronology or change log cannot substitute for how attributed interpretations of a subject changed across periods. |
| Research experiment vs. production capability | A successful fixture is not proof of full-product readiness. |

## 3. Evidence, time, and revisions

The intended source trail links an output back through selected propositions and original assertions to a specific source version, evidence passage, and capture. Revisions, invalidation, and history must be handled without silently replacing older evidence or attributing new information to the old source.

A source can reliably support that **a person made a statement** without supporting that **the statement is true**. Derived articles and presentation views do not acquire independent-source status merely by repeating a proposition. This constraint is essential for both publication and scoring.

The **history of understanding** is distinct from source revision and canonical-record history: it represents attributed, time-situated beliefs, explanations, disagreements, and changes in interpretation. Time of a view, time of the event it concerns, publication/capture time, and Noopedia revision time can differ and must not silently be collapsed.

The [exact expression lifecycle](EXACT_SOURCE_EXPRESSIONS_AND_ASSEMBLY.md) separates original/version, retained copy, extraction/OCR, normalization, interpretation and operational formalization. A corrected extraction is a new pinned derivative, not world change or evidence that the publisher revised the source. Update or withdrawal invalidates dependent views and allowed uses rather than rewriting old coordinates. Historical hashes can remain if permitted; physical purge includes copies/caches and is not an assertion that earlier exported copies have disappeared.

**Addressed consumer boundary (EXP‑04, research only).** The A1 bridge distinguishes an exact immutable expression pin from an authoritative live-standing epoch. On revision, unavailability or withdrawal, fail closed; never retarget a stale expression to a successor based on lexical match. A future native contract should reuse S3 anchored reads, certified scope/role and INT‑04 dependency invalidation, not treat lineage as semantic proof. The lab epoch is not a native runtime gate.

**Native follow-up EXP‑05 (non-normative).** Disposable PostgreSQL evidence distinguishes a valid as-of precommit snapshot from an obsolete next read: an already-established REPEATABLE READ can complete coherently after a commit; a new transaction must pass current anchor/standing and eligibility. Native invalidation closure reaches the selected output binding but does not retract distributed bytes. Historical reads are conscious audit, do not republish, and still respect current evidence availability. Shipped INSPECT remains unchanged.

**Post-EXP‑05 consumer proposal, not a deployed contract.** Scoped composition prerequisites: versioned role/content and identity license; jointly required vs alternative evidence sets; polarity, scope and documentary status; separate coherent read snapshot and present authority; revoke, invalidate and no stale re-publication. Disclosed static lead observation: a successful older `dependence(history=…)` could return historical seq with current digest in the adjunct, unlike `path`. No native execution or changed 22-case result. A semantic result label must not be used as a read mode or reuse grant.

**EXP‑06 observation, not a changed contract.** Native result and control: constituent paths at a verified fixed S3 head can yield a scoped composed answer with exact support; query-wide atomicity across authority/rights changes was not measured. Native `history+dependence` in the unchanged adjunct did return an old seq with current digest; `reuse()` refused and evidence denial persisted in history. Registered selection/obligation/output binding is included in withdrawal impact before any new output, not authorization to re-publish. Keep proof snapshot, current authority and epistemic status separate.

**EXP‑06 ATOMIC‑R1 (separate DEV evidence).** One-transaction read receipt maintained the same PostgreSQL snapshot across four roles when a verified withdrawal commit occurred after role 1. A second, fresh current-authority check denied the old receipt; the surviving branch needed fresh composition. Availability withdrawal made both branches unknown. Separate read/current hand-off observed, not a proof of atomic external publication or physical CAS/ACL races.

**EXP‑07 (DEV evidence, not a normative or deployment change).** Real source → E → native distinguished a folded quotation in raw extraction from rejection by exact-anchor lowering, and a valid but mislabeled non-target occurrence from the final resolved answer. Admitted carriers and SPP provenance do not prove source fidelity or scientific truth. One receipt reuse kept current authority and document-content checks; withdrawing one actual supporting SPP invalidated current reuse. The signed conflict control shows why positive-only assembly is not a consumer issue-time gate.

**EXP‑08 (research boundary, no contract change).** Separate byte, episode and issue checks preserve two disjoint proofs with native SAS anchors instead of treating formatted text as one quote. A directly addressed `AND` with a separate episode certificate passed a bounded consumer where native `SPEECH→COMPOUND` still returned `ROLE_RANGE`. Reuse requires the current verified authority and policy; revoking the operator witness revoked full composition. The old `history+dependence` inconsistent pair is reproducible and refused by an isolated pair check, not repaired upstream.

**EXP‑09 (DEV candidate, not canon).** Experimental native contract resolves one licensed statement-to-AND `content` edge with exact native address, same-version provenance, ordered ports and current authority; other `ROLE_RANGE` checks are unchanged. A well-typed current edge and exact quote do not establish claim value/sign or documentary warrant. Separate append-only historical patch returned a coherent old pair and audit-only standing without granting reuse. No deployment approval.

## 4. Topic-independent disassembly

A source's apparent main topic is not a filter that licenses dropping other independently supported content. Atomization must find semantic roles and relations expressed by verbs, clauses, conditions, modifiers, and attribution while avoiding spurious facts. Genre profiles may change interpretation needs, but the shared semantic foundation remains the default.

The research exploration of knowledge gaps can derive applicable questions from object or relation types. Those questions belong in a **separate query or presentation layer**, not in the canonical store as fictitious answered atoms. Absence is explicitly scoped to the checked materials.

## 5. Template-based assembly

The selection template defines purpose, audience, output type, coverage requirements, relevant semantic relations, and ordering policy. Automatic assembly may combine grouping, relevance ranking, molecule-level weighting, and presentation planning iteratively. The result must be auditable against its template version and original knowledge scope.

**The source's exposition order is not an intrinsic order of the knowledge atoms.** Original wording and composition remain linked to source versions; chronology, causality, logical prerequisites and narrative-disclosure relationships remain meaningful constraints when supported. The plan chooses a new order for the audience, whereas exact originals and citations remain independently inspectable under source rights and access policies. See [Original Sources, Atomization, and Narrative Assembly](SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md).

A template **cannot** justify inventing evidence, erasing contradictions, or strengthening claims. A brief summary may be shorter, but it must not become misleadingly certain. A higher priority score is **not** an epistemic confidence score.

**Encyclopedia-article coverage includes the evolution of human understanding of the subject** when relevant and supported: material historical interpretations, their attribution, coexistence, revision, and evidential context should be selected and assembled alongside an account of the subject itself. Do not substitute record history for intellectual history or fill evidence gaps with invented transitions. See [Evolution of Understanding in Encyclopedic Articles](EVOLUTION_OF_UNDERSTANDING_IN_ARTICLES.md).

**Important terminology caveat:** older Noopedia 2.0 documents use “template” for *entity-type schema contracts*. The assembly principles also use “template” for *contextual output/assembly policy*. They should not be conflated. This document uses **entity template** for the former and **output/assembly template** for the latter; actual naming and APIs remain an implementation decision.

**ASTRA-R2 lifecycle clarification.** Check the declared observations at each actual consumer boundary: source interpretation, representation, projected input, semantic selection and rendered answer. A valid join or a repeated atom ID is not a guarantee of preserved joint roles or evidence. Track per-instance support under withdrawal, the exact version and interpretation of nested occurrences, and selection predicates as well as cached members when invalidating a composition. A historical snapshot records membership; a historical recipe requires the query, policy and data slice. These are evaluation and candidate design safeguards, not evidence that the current implementation meets them. See [R2 review](research/astra-r2-review.md) and [observation determinacy](research/meaning-preservation.md#astra-r2-determinacy).

## 6. Visual projections

**Noo-View** proposes relationship-driven semantic, temporal, and other knowledge visualizations, with citations and status retained in the interface. **Noo Atlas** provides a geographic/planetary direction for spatial display where the required place identity and coordinate/source evidence exists. Neither visualization should substitute for proof or make unsourced relations appear verified.

**MPOV** is likewise a perspective-specific projection over shared, evidence-linked knowledge. Different institutional or cultural lenses (for example USSR and US) may change focus or interpretation without inventing parallel factual stores or implying fringe views. See [MPOV — Multiple Perspectives on Shared Knowledge](MPOV_MULTIPLE_PERSPECTIVES.md).

Multiple views are different renderings and selections over shared knowledge, not multiple independent bodies of evidence.

## 7. Controlled automation and engineering boundaries

LLMs can propose extraction, interpretation, grouping, ranking, or prose. Deterministic controls can check such things as exact evidence addresses, declared types and dependency closure. They do not decide entailment, correct attribution, independent sources, or public authority by themselves. Check each separately. Reuse an existing mechanism where it adequately preserves the meaning and standing; do not turn an adapter's restrictions into scientific requirements.

This document does not propose a new durable atom rank, new `record_kind`, separate article engine, source-specific atomization platform, or a second graph store. Any such change requires evidence of the deficiency in the current architecture and independent tests of both quality and future maintenance cost.

The [AM002 DEV evidence](RESEARCH_TESTS_AND_RESULTS.md#am002-autonomous-r1r7) illustrates why structural admission and semantic assessment must remain independent. A compiler may translate transport to native fields exactly; selecting a modal reading or supplying a holder is not such a translation. Keep the original proposal ledger and a distinct derived graph after edge admission; evaluate the latter both against source meaning and as the input to assembly. The scoped R4–R7 research profiles do not supersede this proposed architecture or authorize production.

<a id="architecture-research-boundaries"></a>

### Where the recent experiments intervened

| Study | What was varied | What the comparison can show |
| --- | --- | --- |
| EXP‑26 | A directly presented versus a deterministically resolved view of the same complete, source-authored typed reference | Whether the presentation supported article realization. The two inputs covered 33/33 documentary obligations; neither produced a complete reconstruction. |
| EXP‑27 | One full article versus separately written fragments from purpose-specific, graph-grounded wholes of that same authored reference, then conservative copy-only assembly | Whether local realization and assembly preserve meaning at different boundaries; retention rose in one case, and the assembled articles were less coherent. |
| EXP‑28 | One global versus four grouped B2 tasks per document with the same full source and preliminary analysis; one identical C procedure per arm afterward | Whether scoped formalization delivers more meaning, before changing any writing procedure. No net strict gain; no natural emitted cross-group reference in this sample. |

B2 task grouping is not by itself a validated semantic link, and C fragment grouping does not define a fundamental atom form. None of these comparisons is a storage/materialization benchmark. The [research results](RESEARCH_TESTS_AND_RESULTS.md) give the denominators and scope; the [worked example](WORKED_KNOWLEDGE_EXAMPLE.md) follows the actual source-to-prose seam.

<a id="8-technical-foundations-and-source-material"></a>

## 10. Technical foundations and source material

- [Technical Foundations](TECHNICAL_FOUNDATIONS.md) — the proposed processing contracts and their evidence boundaries, without historical milestone labels.
- [Documentation Scope](DOCUMENTATION_SCOPE.md) — how to distinguish concept, design, experiments, and verified implementation.
