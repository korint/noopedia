# Noopedia — Knowledge Molecules and the Composition Model

**Status:** DETAILED DESIGN CANDIDATE — **NOT APPROVED, NOT IMPLEMENTED, NOT EMPIRICALLY VALIDATED**.\
**Scope:** conceptual semantics; molecular assembly; atom, object, event, source, and presentation relationships; reproducibility; possible storage; validation requirements.\
**Terminology:** `SAS` means *source assertion* in the documentation; historical code may still say `ASS`/`ass`.\
**Physical storage and links:** [Object-Contained Atoms and Link Integrity](OBJECT_CONTAINED_ATOMS_AND_LINK_INTEGRITY.md) · [Atom Vector Relation Catalog](ATOM_VECTOR_RELATION_CATALOG.md).\
**Related documents:** [Comprehensive Atom Model](ATOM_MODEL_COMPREHENSIVE_DESIGN.md), [Knowledge Atoms](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md), [Template-Driven Ranking and Molecular Assembly](TEMPLATE_DRIVEN_RANKING_AND_MOLECULAR_ASSEMBLY.md), [Sources, Atomization, and Narrative Assembly](SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md), [Semantic and Epistemic Principles](SEMANTIC_AND_EPISTEMIC_PRINCIPLES.md).

> **Proposed definition.** A **knowledge molecule** is a coherent, context-bounded composition of atomic propositions or expressions, together with the relationships, constraints, selection rationale, and source/evidence dependencies necessary to understand that composition for a specified purpose. A molecule organizes knowledge; it does not automatically create a new fact, confer truth on its members, or prescribe a permanent narrative order.

This proposal is intentionally expansive. It aims to make the molecular layer *thinkable and reviewable* before implementing it. Some structures may ultimately be removed. It respects the atom model's distinction between **the meaning of a claim** and **how knowledge is selected, composed, interpreted, and displayed**.

## 1. The problem a molecule solves

An isolated atom can be unambiguous yet insufficient for an explanation. Knowing that a bridge was built in a particular year, that a material was selected, or that a newspaper criticized the bridge does not by itself explain its construction or its changing public reception. An article requires a relevant *composition* of claims, constraints, events, explanations, evidence, and sometimes opposing perspectives.

It would be a mistake to fix a universal reading order or importance score on the atoms. The same composite-addressed, object-contained atoms can be recombined into engineering, chronological, educational, scientific, geographic, or history-of-understanding presentations. Molecules make the **intermediate semantic organization** explicit, before a text writer or visual renderer chooses a surface form.

A molecule may help the system to:

- maintain a local subject and coherent scope while drawing on multiple source documents;
- include prerequisites, crucial qualifiers, and contrary evidence alongside selected claims;
- distinguish a mere topical cluster from a supported explanation, argument, or temporal structure;
- expose missing evidence, conflicting interpretations, alternative perspectives, and unresolved questions;
- create multiple output compositions from reusable knowledge while retaining exact source trails;
- compare the planned meaning of an explanation against the assertions in its generated output.

**A molecule is not a paragraph, a source excerpt, a fact-triple, a permanent section in one encyclopedia article, or a miniature source document.** A paragraph may express several molecules, and a single molecule may need several paragraphs, a timeline, a diagram, or no prose at all.

**R2 distinction.** A semantic whole requires preservation of the answer-relevant joint meaning and dependencies; a durable molecule is one way of making a composition reusable, not a necessary storage primitive or a universal partition of knowledge. Dynamic typed queries and closure may produce the same semantic answer without persistent membership. Different sufficient grounds may yield different valid minimal assemblies. [ASTRA-R2 integration](research/astra-r2-review.md).

## 2. Ontological boundaries: what a molecule is *not*

| Thing | What it means | Relationship to a molecule |
|---|---|---|
| **Atom** | A meaning-preserving proposition/expression contained in an object BLOB, addressed by `(object_id,local_atom_id)` | Molecules reference composite addresses without changing atom meaning |
| **Object/entity** | Referent (person, place, event, artefact, idea) | May anchor one or many molecules; a molecule is not an entity by default |
| **Event** | A world event, or a reference to a described possible/reported event | It can have its own entity/event identity and many describing atoms; its description may form a molecule |
| **Compound expression** | One proposition with logical scope, such as `IF P THEN Q` | Cannot be replaced by a cluster of P and Q that asserts both as true |
| **Original source** | Authored material, in a particular version and composition | Source sequence and original expression remain intact and linked; molecule does not reconstruct source verbatim |
| **SAS / CIN / SPP** | Source anchor, interpretation, normalized proposition in the examined semantic core | They provide meanings and attestations; no pre-existing molecule record is implied |
| **Molecule** | Task-oriented coherent assembly with member roles, relations, constraints, selection policy, and provenance | Intermediate knowledge organization, possibly reused |
| **Output template** | General policy for audience, purpose, coverage, ordering, style and format | Can request molecules, compare them and arrange them for an output |
| **Rendered presentation** | Article, chronology, Noo-View graph, Noo Atlas layer, report | A rendering *uses* molecule snapshots; it is not their identity |
| **Evidence or argument** | Source support, or premise/conclusion structure subject to distinct standards | Molecules may contain it, but grouping alone is not entailment |

**Do not replace an event with a molecule.** For example, construction of a bridge is a distinct historical event, not whatever bundle of claims a particular article happens to gather about it. A molecule can organize the event's construction phases, participants, technology, criticism, and sources without assuming all these features are parts of a single proposition.

**Do not replace an atomic condition with a molecule.** `If ice forms, traffic may be restricted` must preserve the scope of the implication. Storing two unconditional atoms and grouping them as a molecule would incorrectly assert that ice formed and traffic was restricted.

## 3. A minimal mathematical and operational definition

**Review decision sequence:** distinguish a semantic whole (answer obligations and justified joint dependencies) from a materialized record. Compare strong dynamic and persistent strategies on equal actual inputs. If inputs are identical or coverage is at ceiling, do not attribute any narrative difference to membership alone. Test future qualifying insertions as well as removal of known members. See [T8–T9](research/astra-r2-followup-tests.md).

For design purposes, represent a *built molecule snapshot* as:

`M = (A, E, R, Γ, Q, P, V)`

- **`A` — members:** references to atoms or, optionally, to previously built molecule snapshots; each has a *role in this composition*.
- **`E` — typed connections:** referenced canonical claim-to-claim relationships, evidence or argument dependencies, plus separate *presentation-only* links.
- **`R` — semantic relations and obligations:** conditions that determine how members may be interpreted together (e.g., premise required, conflicting readings shown, event-phase order retained).
- **`Γ` — context/scope:** principal subject, question, time and spatial scope, perspective, audience, epistemic and rights policies.
- **`Q` — assembly policy:** retrieval, eligibility, grouping, diversity, coverage, and ranking rules and their versions.
- **`P` — provenance and decisions:** source-version/SAS/CIN/SPP paths, why members and links were admitted/held/excluded, human edits and checks.
- **`V` — snapshot and version identity:** inputs, link/evidence/assessment state, recipe and build fingerprint.

This is a **logical model**, not a mandate to create seven columns or a new table. The essence is that molecule membership and link interpretation can be reconstructed from durable atom/source records and a documented assembly decision.

### 3.1 Minimum invariant

For a molecule to count as a **coherent composition**, it needs (a) an explicit question, anchor or task; (b) at least one meaning-preserving member; (c) a justified relationship between its member(s) and its task; and (d) enough source/semantic context to avoid false implications.

Two is **not** a mandatory minimum number of atoms: a one-atom composition with an essential qualifier or targeted question can be useful. Conversely, fifty atoms with no justified selection rule, internal roles or meaningful scope are **not** a coherent molecule merely because they share a keyword. Cardinality alone must not determine validity.

### 3.2 Coherence is not truth

A molecule can be coherently organized around a **false historical theory**, a disputed interpretation, or a question. Coherence says its parts serve a common purpose without being misrepresented. Epistemic eligibility and actual warrant are assessed separately. A coherent presentation of an attributed false belief must not silently become an asserted world fact.

**Exact-expression closure (proposal).** A joint claim can require multiple typed loci (e.g. cell AND legend), or an alternative sufficient basis. Keep the logical dependencies and occurrence identities independently of the selected rendered payload. Bulk-resolve permitted short values and attachments for the selected view; no inferred membership or duplication of every quote in a molecule. [Exact expression assembly](EXACT_SOURCE_EXPRESSIONS_AND_ASSEMBLY.md) separates selection, required reproduction and rights.

## 4. Three operational modes of molecule existence

These are **operational modes**, not necessarily new storage kinds or a hard taxonomy.

| Mode | Definition | Identity and lifecycle | Examples |
|---|---|---|---|
| **Ephemeral / contextual** | Generated for a single query or view | Build fingerprint/temporary ID; can be dropped or regenerated | Focused answer, map viewport, reading plan |
| **Reusable / curated** | A coherent structure or recipe worth naming and revisiting | Optional stable recipe identifier; versioned definition and reproducible builds, without mandatory SQL rows | Construction-history group, reusable concept explanation |
| **Argumentative / structured** | Composition where dependencies, premises, inferences, or alternatives are indispensable | Explicit link graph, proof/derivation metadata and stricter validation | Causal explanation, hypothesis review, changing scholarly views |

A reusable molecule does not need a permanent **membership list**. A durable *recipe* can retrieve changing eligible atoms over time. Alternatively, a published snapshot can freeze its exact membership for reproducibility. These serve different needs and must not be confused.

## 5. Suggested composition profiles (not primitive atom types)

Rather than creating fifteen database tables, use a small set of **composition profiles** controlling expected member roles and checks. Profiles overlap: a history-of-understanding molecule can also be chronological and comparative.

| Profile | Organizing question | Typical members/relations | Special safeguard |
|---|---|---|---|
| `DESCRIPTION` | What is this object or phenomenon? | Attributes, classifications, relations | Distinguish actual, historical and reported states |
| `EVENT_CONTEXT` | What happened and who was involved? | Event referent, participants, phases, places, sources | Do not invent actors/roles; separate event time from report time |
| `TEMPORAL_DEVELOPMENT` | How did the subject change? | Time-qualified states, transitions, before/after | Chronology alone is not causality |
| `EXPLANATION` | How or why did this occur? | Explananda, premises, mechanisms, constraints | Causality/entailment requires support, not topical proximity |
| `ARGUMENT_AND_EVIDENCE` | What supports, challenges or limits a thesis? | Thesis, premises, objections, evidence | Source quotation does not entail thesis; show dependence |
| `COMPARISON` | How do two or more cases compare? | Parallel attributes, explicit comparison axes | Normalize units and context; report incomparable values |
| `EVOLUTION_OF_UNDERSTANDING` | How did human interpretations change? | Time-situated attributed beliefs, critiques, later views | Do not project present conclusions onto past authors |
| `PERSPECTIVE` | How is this topic framed by a particular community/institution? | Shared claims plus attributed/selective emphases | MPOV is a lens, not permission to fabricate or equalize evidence |
| `SPATIAL_CONTEXT` | Where do phenomena or relations occur? | Spatial referents, locations, chronology | Explicit coordinate systems and evidence; no geospatial fabrication |
| `QUESTION_AND_GAP` | What is known, disputed or still missing? | Known claims, hypotheses, unresolved slots, questions | A missing value is not a negative fact |
| `PROCEDURE_OR_METHOD` | What are the steps and dependencies? | Preconditions, steps, warnings, outcomes | Preserve normative vs descriptive and conditional scope |

These profiles are **examples of assembly policy**. A source type such as `BIO` or `CHRONOS` remains an *entity template*, not a molecule profile. Similarly, a `CAUSES` predicate is not a license to create an `EXPLANATION` molecule without warranted causal evidence.

## 6. Molecular properties — a candidate field inventory

The following groups are proposed logical fields, not asserted production columns. Avoid adding a field to the atom itself when it varies by task or presentation.

| Group | Candidate fields | What they mean |
|---|---|---|
| Identity | `molecule_id?`, `definition_id?`, `revision_id?`, `build_id`, `build_fingerprint` | Optional reusable name, versioned recipe and immutable build identity |
| Purpose | `profile`, `question`, `goal`, `audience`, `output_intent` | Why the composition exists |
| Scope | `anchor_entities[]`, `focus_atom_ids[]`, `time_scope`, `spatial_scope`, `locale`, `perspective` | Domain of relevance and interpretation |
| Members | `member_refs[]`, `member_role`, `inclusion_reason`, `source_policy` | Which atoms/groups are included and why |
| Links | `edge_refs[]`, `local_link_roles[]`, `link_provenance`, `link_confidence` | Canonical and assembly-local relationships, kept distinct |
| Obligations | `required_premises[]`, `must_show_qualifiers[]`, `conflict_sets[]`, `ordering_constraints[]` | Conditions that make the composition meaningful and safe |
| Coverage | `coverage_axes[]`, `expected_questions[]`, `known_gaps[]`, `redundancy_groups[]` | What the molecule covers and omits |
| Epistemics | `eligible_claim_states[]`, `member_warrant_snapshots`, `uncertainty_policy`, `independence_limits` | What can be presented as fact, report, hypothesis or open question |
| Provenance | `source_version_refs`, `sas_refs`, `cin_refs`, `spp_refs`, `support_refs`, `build_manifest` | How each constituent and relation traces to evidence |
| Ranking | `member_relevance`, `group_priority`, `editorial_rationale` | Context-specific scores, never canonical atom rank |
| Lifecycle | `created_from`, `recipe_version`, `input_snapshot`, `assessment_snapshot`, `review_status`, `supersedes_build?` | Reproducibility and change tracking |
| Presentation | `render_hints`, `narrative_plan?`, `view_layout?`, `citation_map?` | Optional derived plans and bindings, not truth conditions |
| Access | `rights_policy`, `visibility`, `attribution_requirements` | What may be stored, reused or publicly shown |

### 6.1 Member roles

A member should not be a bare foreign key alone. Proposed nonexclusive contextual roles include:

- `FOCUS` — the central claim or explanandum;
- `BACKGROUND` — relevant setting or history;
- `DEFINITION` — meaning of a term, entity or measure;
- `PREMISE` — assumption/argument premise, with justification state;
- `EVIDENCE_REFERENCE` — source-backed material offered as evidence, not necessarily independent proof;
- `QUALIFIER` — necessary condition, modal restriction, comparison limit or caveat;
- `CONTRAST` — a differing but not necessarily contradictory perspective;
- `COUNTERCLAIM` — a claimed incompatibility, scoped to shared truth conditions;
- `EXPLANATORY_STEP` — a justified step in a mechanism or explanation;
- `ILLUSTRATION` — example that helps comprehension;
- `CONCLUSION_CANDIDATE` — proposed outcome or inference, requiring separate validation;
- `OPEN_QUESTION` — an unresolved issue, not a factual assertion.

Roles describe **use within this molecule**, not the permanent type of the atom. The same atom can be `FOCUS` in one molecule and `BACKGROUND` in another. Role membership does not increase epistemic warrant.

### 6.2 Membership can overlap

An atom may belong to any number of molecules and multiple object contexts. No exclusive partition of human knowledge is required. A molecule may include the same proposition through different *interpretive roles*, but output writers should avoid counting those roles as multiple independent facts.

### 6.3 Eligibility and inclusion are different

An atom may be relevant but ineligible for unqualified factual publication. Store `eligible_for_requested_mode`, `included_as`, and `why`. A research-oriented view may expose held or contested claims with explicit status; an encyclopedia view may exclude or attribute them. No assignment of a high relevance score overrides source and epistemic restrictions.

## 7. Molecular links: three independent layers

### 7.1 World/domain relations

A proposition such as `construction_event USED_MATERIAL steel` or `event_B CAUSED event_C` is an **atom-level claim** (subject to source evidence). The molecule references it as a member or link backed by a member atom. It must not create new world facts merely by drawing arrows.

### 7.2 Semantic, evidential and argumentative relationships

These are relationships **between claims**, e.g., `CONTRADICTS`, `REQUIRES_PREMISE`, `SUPPORTS_ARGUMENT`, `DERIVED_FROM`, `QUALIFIES`, `WORLD_STATE_TRANSITION`, or the existing S1 `CONTRADICTION` / `TEMPORAL_UPDATE`. Where a link purports to establish a logical or causal relation, it needs its own proof, source or validation record. `SUPPORTS_ARGUMENT` is not necessarily `ENTAILS`.

An explanation often requires **hyperedges**, not just one binary edge: a conclusion may depend on *premises A, B, and C together*, plus a rule or assumption. Represent the grouped premises and inference method rather than recording three individual links that falsely imply each premise suffices.

### 7.3 Presentation-only relations

`GROUPS_WITH`, `ILLUSTRATES`, `IS_BACKGROUND_FOR`, `DISPLAY_BEFORE`, `CONTRAST_IN_THIS_VIEW`, and `SHOW_ON_MAP` are **local to the assembly or rendering policy**. They do not entail that the grouped claims are causally or logically linked in the world.

For each edge, record `edge_class`, `kind`, endpoint types/IDs, direction, scope, provenance/rationale, `validation_status`, and whether it is **canonical**, **reviewed derived**, or **editorial/display-only**. The UI must not make a display-only link appear to be a supported assertion.

## 8. Boundary, closure and the problem of a 'complete' molecule

**Scoped research result (non-normative, CR‑05/06).** On a fixed pair of R11 lab event frames (workspace: `research/AM002-REAL-TEXT-DEV/cr05-cr06-semantic-whole/RESULT_EN.md`), exact `LEFT/RIGHT/BEARER` roles preserved a joint source record without a molecule object. Comparable end/start coordinates were an alternative sufficient basis for **the order only**, not for whether the source explicitly stated it. Omit the right start without the explicit alternative and the order is underdetermined even though both events are still connected by a shared actor. An optional topical event leaves both bases and the order unchanged. Closure for a selected joint claim is not identical to closure for a separate event-entry view; the latter does not promise the relation. The graph carried the relation but not its exact source path, which remained separately in the packet.

**What the result does not choose (non-normative).** The accepted scope (workspace: `research/AM002-REAL-TEXT-DEV/CR05_CR06_SEMANTIC_WHOLE_OWNER_CLOSURE_RU.md#owner-acceptance`) separates five things: a semantic whole is the jointly meaningful content and its required dependencies; physical storage concerns persistence and addresses; a composition recipe fixes inputs and rules for reproducing an assembly; a pinned snapshot fixes a result for given versions and scope; a dynamic task view selects what a particular consumer can use. Finding existing roles sufficient for one question is not evidence against persistent molecule structures in other settings.

**Limit and working hypothesis.** Distinguish graph connectivity, theme, required dependencies, jointly represented meaning, derived knowledge, membership and task view. For this Q, the existing roles, source scope, status and basis were sufficient; adding membership was not needed. This does not prove that the same shape is sufficient for other tasks, that members can be discovered, or that a task-minimal support set defines the universal boundary of a molecule. The CR‑02/08 audit (workspace: `research/AM002-REAL-TEXT-DEV/CR02_CR08_COMPOSITION_DOCUMENTATION_AUDIT_RU.md`) is a separate result about a role join. A still-open hypothesis is that some other task requires grouping beyond its available typed dependencies; that must be distinguished from a mere selection or access benefit. No normative model change follows.

**Cross-source evidence (non-normative).** One S1/F1 lab fixture (workspace: `research/AM002-REAL-TEXT-DEV/cross-source-prep/RESULT_EN.md`) exposes separate source versions, reports and basis paths for a joint answer with complementary, repeated and incompatible content. A derived report about disagreement carries both premises and its comparison scope; it neither overwrites the attestations nor becomes a world claim. No membership was needed for that pinned case; not a claim about real-source molecule discovery, persistent structures, or native composition.

The real-dossier reconciliation (workspace: `docs_work/tests/AM002/RUN_STATE.md#real-cross-source-reconciliation`) separates exact source windows, two manual interpretations and nine task OIDs. An initial estimate pair and an account of subsequent modeled evolution can be split or grouped if their roles and common grounds remain bound; an estimate revision over proposition addresses is not a physical transition over state endpoints. Conceptual expressibility of that reconciliation was not a runtime test. In the [separate RC1 experiment](RESEARCH_TESTS_AND_RESULTS.md#real-cross-source-composition-rc1), existing S1/F1 envelopes retained typed joint endpoint references, but the INT‑04 lineage-only artifact did not expose them. The LAB grouping from the same read-only store succeeds with support links and fails without an essential link despite unchanged member quantities. Distinguish stored knowledge, an address-only recipe, and a semantic task view. No new membership, renderer, product storage or molecule discovery are inferred.

In [RC2](RESEARCH_TESTS_AND_RESULTS.md#real-cross-source-composition-rc2) the fixed knowledge view carries one grouped set of typed units and separate grounds to a direct composer. A coherent narrative can come from a quote-free package; article prose is neither the original stored molecule nor a guarantee of closure or source entailment. The D03 telescope role is visible but not explicit in one judged realization. Exclude source windows only when typed roles and required supporting addresses remain available; do not use longer output or more unit references as a coverage proxy.

A molecule is **complete relative to a question and policy**, not complete in an absolute sense. No finite cluster can contain every relevant aspect of a complex subject.

A useful composition can record:

- **anchors:** the principal entity, topic, event, claim, or question;
- **scope:** time, geographic region, population, scientific discipline, perspective and detail level;
- **coverage expectations:** what dimensions are required (for an engineering summary: materials, design, dates, key mechanisms; for an intellectual history: attributed views, periods, disagreements);
- **dependency closure:** required premises, referenced pronouns/referents, modal scope, antecedents, context outside a quote, necessary units, and temporal anchors;
- **boundary decisions:** what was excluded and why, including privacy, rights, ambiguity, repetition and irrelevance;
- **known gaps:** where expected information cannot be grounded.

**Semantic dependency closure is mandatory for selected claims.** It is not legitimate to include a conclusion but omit an essential condition or counterqualification solely because of length. When closure cannot be established, the molecule must mark the claim held/partial or omit it from assertive output.

Completeness may be assessed along axes such as `topic_coverage`, `dependency_closure`, `perspective_coverage`, `source_coverage`, and `uncertainty_visibility`. Do **not** collapse these axes into one unexplained confidence score, or equate number of atom members with quality.

In the [RC2 final / RC3 offline record](RESEARCH_TESTS_AND_RESULTS.md#rc2-final-rc3-offline), B’s fixed membership retained the requisite source roles, but some prose lost named attribution/method ends. An omitted role cannot be restored by mentioning the same entity in a different relation. Compact named and dictionary views retain typed memberships and supports after deterministic local decoding, not by hiding them in audit. The saved equal-marginals contrast remained distinct; no discovery, new molecule type, or verified model join follows.

**ASTRA-R2 H3/H4.** Preserve joint inputs within each derivation and alternatives between derivations; flat “any edge” or “all edges” traversal cannot generally answer support survival. A selected composition needs its declared mandatory roles, a sufficient alternative when allowed, and appropriate attribution and provenance. Compare the whole typed observation rather than graph overlap. In 48 synthetic tasks (12 stories × four questions), direct recursive SQL, typed mandatory closure, named snapshots and versioned recipes all returned the exact required member set; budgeted untyped BFS returned 0/48. The result is not evidence that persistence has a semantic advantage, nor that human-readable narratives are equivalent. Benchmark direct and materialized variants under equal obligations and versions; compare relevance, omitted grounds, extra nodes and dependency closure. [ASTRA-R2 integration](research/astra-r2-review.md).

## 9. Four different orders that must not be conflated

1. **Source composition order** — the author's original wording, chapter/paragraph and disclosure sequence; belongs to the source version.
2. **World chronology** — when events or states happened; belongs to time-qualified content and event relationships.
3. **Logical or explanatory dependency** — what requires a premise or condition; belongs to expressions, claim links and inference structures.
4. **Molecule presentation order** — the order chosen for this audience, question and output format; a derived decision.

A molecule may preserve several partial orders, or none, rather than a single mandatory `position`. Presentation order can vary without changing world chronology or argumentative dependencies. If the user asks for the author's original narrative, source order is the object of study and must be available without reconstructing the original from atoms.

## 10. Reusable, object-local and cross-object molecules

**Physical architecture:** each object stores one compressed JSON BLOB with its properties, local atoms and vectors. Every atom is addressed by `(object_id INT,local_atom_id INT)`; the molecule references these addresses, not duplicated atom payloads or a global `BIGINT` atom table. Refer to [Object-Contained Atoms and Link Integrity](OBJECT_CONTAINED_ATOMS_AND_LINK_INTEGRITY.md).

- A natural cluster can form **inside one object's BLOB** from its typed local vectors.
- A cross-object molecule follows **reciprocal typed vectors** into other object BLOBs without changing atom addresses or source links.
- A molecule can be computed **before** any article request, using link type, direction, grouping role, scope and graph boundaries. A subsequent template may select and order molecules.
- The same atom may participate in several molecules; membership does **not** move atoms between objects or add evidence for a claim.
- Weak topical links and mere shared entity names do not automatically produce molecule membership; otherwise much of the human knowledge graph would collapse into one huge component.

### 10.1 Identity is optional and separate from the atoms

By default, a molecule is an **ephemeral computed subgraph**. Its reproducible build manifest records composite atom addresses, the relevant object revisions, counted-once logical vector references (`edge_ref`), source/assessment states and assembly policy. A durable named recipe may later receive a stable local or global reference if reuse warrants it; no global `molecule_id BIGINT`, `object_molecule` or physical molecule table is required now.

If the source atoms change, the build changes. A stable recipe does not imply identical members over time. A logical vector stored as forward and reverse half-links is counted **once**, not treated as two grounds for assembly.

### 10.2 Evidence, closure and state

A candidate molecule must preserve essential qualifiers, conditions, antecedent groups, temporal scope, attribution and evidence dependencies. If a required component is missing or an inverse vector has not yet been reconciled, the affected link/member is `UNRESOLVED`, and the molecule should be held or explicitly partial for assertions depending on it.

The [Atom Vector Relation Catalog](ATOM_VECTOR_RELATION_CATALOG.md) defines candidate typed links including `CAUSE_TO`/`CAUSED_BY`, `QUALIFIES`/`QUALIFIED_BY`, `REQUIRES_CONTEXT`/`CONTEXT_FOR`, `PRECEDES`/`FOLLOWS` and `CONTRADICTS`. Causality is **not** inferred merely from chronology. Contradictory or differently attributed claims may be grouped for comparison but not merged as one fact.

### 10.3 Nested molecules and updates

A large molecule may reference smaller built subgraphs, but recursive membership must not introduce containment cycles. Cross-object knowledge references may be cyclic as graph navigation; that is different from containment. Cached build results can become stale when referenced object revisions or evidence decisions change **or when the selection predicate admits a newly eligible record**. Track both member and query dependencies; rebuild or mark outdated when the declared result changes. History of deleted/changed atoms preserves resolvable addresses when permitted; automatic vector repair must not invent links where the history is ambiguous.

**Snapshot and recipe maintenance (R2, H4).** A pinned snapshot reproduces past membership; a recipe reproduces a decision only with the same query, policy and data slice. A live recipe can recompute against new data. Invalidation must track selection predicates/dependency domains as well as prior member IDs: inserting a newly eligible record can alter a query without touching any old member. R2's calibration edit invalidated 2/48 old answers; their targeted rebuild restored all answers. Warm read latency favored snapshots on the small test, but maintenance, storage and full-cycle cost must be measured before choosing persistence. [ASTRA-R2 integration](research/astra-r2-review.md).

## 11. Molecular ranking and selection

Separate at least four judgments:

1. **Eligibility:** may this claim be used in the requested mode at all, with what attribution and restrictions?
2. **Relevance:** how useful is this atom to the question in the present context?
3. **Structural necessity:** is it a premise, counterargument, qualifier or contextual dependency that must accompany another item?
4. **Presentation significance:** where does this molecule belong relative to other molecules in a chosen explanation?

A proposed selection function might combine relevance, coverage of required axes, novelty, redundancy penalty, link/dependency closure and template budget. It must first apply hard semantic/rights/evidence constraints. Relevance scoring is a **candidate heuristic**, not a scientifically validated truth model.

Useful ranking decisions include `why_included`, `why_omitted`, `covered_axis`, `would_omit_required_context`, `alternative_candidate`, and `conflicting_claim_set`. A molecule's importance can change between outputs without changing its members or underlying atom identities.

## 12. Formation pipeline — executable logic, but not existing implementation

```text
Query / topic / research question / view template
                 |
                 v
Resolve anchors, perspective, time range, policy, rights
                 |
                 v
Retrieve candidate atoms + relevant links + source evidence
                 |
                 v
Normalize roles, qualify status, retain ambiguities / held items
                 |
                 v
Build candidate semantic graph and explicit dependency obligations
                 |
                 v
Group by anchor / question / event / argument / temporal phases
                 |
                 v
Check dependency closure, conflicts, coverage, overlap, provenance
                 |
                 v
Select and rank coherent molecules; revise group boundaries if needed
                 |
                 v
Freeze molecule build manifest and explainable inclusion decisions
                 |
                 v
Build presentation plan (separate from semantic identity)
                 |
                 v
Render article, comparison, chronology, graph, map or question list
                 |
                 v
Verify each output claim against atoms, scope and original sources
```

This is a candidate target process. It does not claim the Factory, S1 or D11 compiler currently implements these stages. A future implementation should first reuse existing selection/compilation paths and add a read-only grouping/planning layer; introducing new durable SQL tables requires demonstrated need.

### 12.1 Iteration is acceptable

Grouping, selection, coverage and ranking may iterate. It is legitimate to discover a needed premise and expand a group. It is not legitimate to silently add an unsupported causal statement or adjust an atom's meaning in order to make the story flow better.

### 12.2 Selection result is auditable even without deterministic prose

A model may phrase an article differently on two runs. If the same assembly inputs are used, the **decision on which claims are included, on what grounds, and with which dependencies and limitations** must remain inspectable, even if natural-language surface output is not byte-identical.

## 13. Worked synthetic example: one corpus, two molecules

**All names, dates, facts, source identifiers and IDs in this section are illustrative synthetic test data, not claims about a real bridge.**

A fictional structure, the *Beacon Bridge*, has the following source-grounded candidate atoms:

| Atom ID | Atomic content (simplified) | Additional semantic restriction |
|---|---|---|
| `A101` | Construction of Beacon Bridge began in 1901 | Event time; source S1 |
| `A102` | Construction was completed in 1903 | Event time; source S2 |
| `A103` | A steel truss was used in the bridge | Technical description; source S3 |
| `A104` | In 1902, the City Council described the project as expensive | **Attributed report**; time of view 1902; source S4 |
| `A105` | In 1905, the regional engineers' society described the bridge as useful | **Attributed report**; time of view 1905; source S5 |
| `A106` | A 1904 engineering note explained the selected truss design | Attribution and source; *not* itself proof that the design was optimal |
| `A107` | A later report disputed the cost estimate used by the Council | Reported dispute; do not invent the actual cost |

### 13.1 Molecule A: engineering/construction description

**Question:** How was the bridge constructed?\
**Profile:** `EVENT_CONTEXT + DESCRIPTION`.\
**Focus:** construction event reference and engineering attributes.\
**Members:** `A101 FOCUS`, `A102 FOCUS`, `A103 EXPLANATORY_STEP`, `A106 BACKGROUND`.\
**Dependencies:** chronological start before completion; technical note attributed and not automatically adopted as objective proof.\
**Excluded (with rationale):** `A104`, `A105`, `A107` may be secondary to a short technical summary; a long history should include them where coverage policy requires.\
**Possible output:** a concise chronology or technical overview, with each claim backed by the relevant source version.

### 13.2 Molecule B: evolution of public and professional understanding

**Question:** How did views of the bridge change over time?\
**Profile:** `EVOLUTION_OF_UNDERSTANDING + COMPARISON`.\
**Members:** `A104 FOCUS`, `A105 CONTRAST`, `A107 COUNTERCLAIM`, `A101 BACKGROUND`, `A102 BACKGROUND`.\
**Constraints:** distinguish City Council from engineering society; distinguish dates of expression from bridge history; the later report may contest a *cost estimate*, not the existence of the bridge.\
**Possible output:** an attributed account of criticism, a contrasting favorable assessment, and a contested estimate—**without** declaring that all public opinion changed or that the bridge was proven cost-effective.

Both molecules reference the same composite-addressed atoms (shown as `A101`/`A102` shorthand in the synthetic example). A molecule does not own them; there is no need for a separate global atom ID. A *third* molecule comparing two bridges could reuse `A103` with other evidence and a different comparison axis.

### 13.3 Why a flat set is not enough

A flat list of all seven atoms does not say which constitute an engineering explanation, which report historical opinions, which are prerequisites, or which should be omitted for a focused question. The molecule adds *justified member roles, dependencies, boundaries and coverage*. It does **not** add unlicensed world facts.

## 14. Special cases and difficult boundaries

### 14.1 Conflicting and time-varying claims

A molecule can contain mutually inconsistent claims to **describe a dispute**. It must preserve each claim's source, time, attribution, validity scope and warrant. Conflict is not automatically resolved by atom count, newest publication, model confidence or number of repeated sources. A world transition is not automatically a contradiction.

### 14.2 One event and many source accounts

Do not collapse all reports of an event into one molecule with implied common verification. Distinguish the event referent, reported claims, competing identity interpretations, origin dependence, and actual world warrant. Event-centric and source-comparison molecules can use the *same* atoms under different membership policies.

### 14.3 Hypotheses, predictions and normative text

A molecule may explain what is *proposed*, *predicted*, *required*, *imagined* or *prescribed*. A conditional plan does not assert the planned action occurred. A forecast is not upgraded to a completed event merely because its predicted time is in the past. Attribution and modalities must remain scoped inside composed expressions.

### 14.4 Mathematics, scientific inference and proof

A proof or scientific explanation must represent premise groups, assumptions, transformation rules and proof status; merely displaying several related atoms is not an inference. Derived conclusions, if treated as atoms, need explicit derivation links and review. An incorrect but historically influential proof can be represented as an *attributed historical argument*, distinct from a valid proof.

### 14.5 Literary and narrative source structures

Molecules may organize plot events, narrative voices, themes or character relations for *analysis*. They do not encode the full literary work; word choice, rhythm, narrative disclosure and authorial composition remain properties of the original source. Do not claim that the source can be restored verbatim from knowledge atoms or molecular outlines.

### 14.6 Questions and missing values

A question can be part of a molecule without representing an asserted fact. Track expected but missing values separately from negative propositions. An apparent gap may reflect the selected template, unavailable source material or genuine uncertainty; report that distinction instead of hallucinating a completion.

### 14.7 Multiple languages and viewpoints

Localization changes the wording and sometimes retrieval preferences; it does not change canonical atom semantics. MPOV may change question, salience and attributed interpretation but cannot create separate incompatible world facts by presentation fiat. An ideological/historical lens must not be equated with conspiracy theories or automatically treated as a dispute about basic verified facts.

### 14.8 Spatial, temporal and semantic vectors

Molecular spatial extents, timelines and embeddings are **derived indexes/projections**, not factual claims. A molecule-specific embedding may assist retrieval, but a centroid of atom embeddings is not guaranteed to preserve negation, scope, time, causality or attribution. A geographic bounding box may summarize member locations, but cannot claim that a world event happened at every point in that box. Layout positions in Noo-View are presentation coordinates, not semantic identity.

### 14.9 Original texts, links, source rights and citation integrity

A molecule links each use of an atom to its eligible SAS/CIN/SPP and source version/evidence span, or records why such a link is unavailable. Output claim bindings need the **actual supporting context**, not only a convenient adjacent quotation. Source URLs may move; preserve stable identifiers, version/capture information and allowed archival links. Do not reproduce copyrighted originals in full without permission. Molecular paraphrases are newly authored representations, not claims that the source text has been recreated.

## 15. Optional build manifests (no separate molecule table required)

The safest first implementation is **read-only molecule discovery** from existing object BLOBs, selected local/cross-object vectors and eligible source paths. Persist a build manifest or view cache only when useful. An example of the **logical output** (not a deployed schema):

```yaml
molecule_build:
  build_ref: "example-local-build"
  anchor: {object_id: 500, focus: "construction history"}
  input_object_revisions:
    - {object_id: 500, revision: 12}
    - {object_id: 503, revision: 7}
  members:
    - {atom: [500, 4], role: FOCUS}
    - {atom: [500, 9], role: FOCUS}
    - {atom: [503, 2], role: BACKGROUND}
  links:
    - {edge_ref: [500, 4, 2], kind: PRECEDES, status: candidate}
  unresolved: []
  policy: object-vector-assembly-candidate
  assessment: PROPOSED_NOT_VERIFIED
```

A molecule build is not an admitted SPP and must not be treated as a new world fact. A newly inferred world-facing claim must enter the ordinary source/interpretation/verification process separately. No persistent `molecule_member`, `molecule_link`, `object_molecule` or global ID table is required by this design.

---

## 16. Compatibility with Factory, SAS/CIN/SPP, and TS001

The reported R1 audit distinguishes three implementation lines: Factory extraction, S1/INT source-to-proposition core, and S4 output roundtrip. No complete Factory→S1 semantic adapter or durable molecule table was shown. These are **implementation limits**, not reasons to abandon the conceptual layer.

The intended boundary is:

```text
Original source/version
  -> SAS source occurrence/evidence
  -> CIN interpretation/qualifiers
  -> SPP candidate / support and assessment (separate identity layer)
  -> accepted object-contained atom (object_id,local_atom_id)
  -> typed reciprocal vectors between atom addresses
  -> [read-only molecular assembly / optional derived cache]
  -> article, map, timeline, MPOV, Noo-View
  -> output-claim binding -> original source-version evidence
```

**No step grants extra truth to an atom solely because it appears in a molecule.** The molecule may be composed from admitted factual candidates, attributed claims, hypotheses or held/disputed assertions according to the declared publication mode. Mixing categories without clear display labels is a validation failure.

This design **does not require** rerunning V5.4-C's rejected `semantic envelope`, inventing a new Factory claim container, modifying the S1 frozen contract, or adding a permanent atom importance score.

TS001 remains **NOT_RUN**. The proposed molecule model provides *testable definitions* for future assembly experiments; it is not itself evidence that Noopedia can reliably form complete, fluent and faithful cross-source narratives.

## 17. Validation requirements and negative design controls

These are **proposed controls, not executed tests**. Prefix `MC` distinguishes them from existing `NC01–NC12` and from TS001 subtests.

| ID | Control | Failure to prevent |
|---|---|---|
| `MC01` | Same atom in two molecules | Duplicate world fact or divergent atom semantics |
| `MC02` | Same members with different purposes | Incorrect deduplication by sorted atom IDs |
| `MC03` | One source assertion with conditional scope | Antecedent and consequent presented as two established facts |
| `MC04` | One construction event described in many claims | Molecule mistaken for event/entity identity |
| `MC05` | Contradictory claims in one topic | Contradiction hidden or falsely resolved by majority count |
| `MC06` | Temporal sequence versus causality | `PRECEDES` shown as `CAUSES` |
| `MC07` | Attributed historical opinion | Opinion upgraded to objective current-world fact |
| `MC08` | Essential premise outside quoted span | Traceable quote accepted as full entailment |
| `MC09` | Same source copied by two publications | False independent corroboration |
| `MC10` | Numeric measurements with distinct precision | Approximate and exact quantities silently merged |
| `MC11` | Missing required contextual dependency | Summary drops material qualifier or scope |
| `MC12` | Contextual display link | An editorial arrow published as causal world relation |
| `MC13` | Changes in evidence/assessment | Cached molecule remains falsely current |
| `MC14` | Authored source narrative order | Generated ordering treated as verbatim original |
| `MC15` | Missing expected value | Empty slot becomes a fabricated assertion |
| `MC16` | MPOV projection over shared atoms | Different emphasis creates duplicate 'truths' |
| `MC17` | Nested molecules | Recursive containment loop or duplicated evidence |
| `MC18` | Rights-limited original | Unlicensed full-text replication in molecule output |
| `MC19` | Historical belief about now-refuted theory | Belief erased or promoted, rather than historically attributed |
| `MC20` | Novel cross-source connection | Semantic similarity presented as verified discovery |
| `MC21` | Stable reusable definition and changing inputs | Old build overwritten, audit lineage lost |
| `MC22` | Molecule from one atom | Rejected solely by arbitrary cardinality threshold |
| `MC23` | Random unrelated atoms sharing entity name | Treated as coherent solely by keyword overlap |
| `MC24` | Premises A and B jointly needed for C | Binary edges imply A alone or B alone entails C |

**Future evaluation dimensions:** semantic fidelity, dependency closure, topical coverage, provenance/claim traceability, conflict and attribution visibility, compositional coherence, reproducibility, cross-template diversity, presentation correctness, and computational cost. Metrics should remain separate where they measure different failure modes.

## 18. Proposed development order and acceptance review

### Phase 0 — architectural review only

- Confirm atom vs molecule vs event vs conditional/compound expression boundaries.
- Approve or simplify molecule modes and composition profiles without inventing unnecessary ontology.
- Check member roles, link classes, scope, provenance requirements and negative examples against R1 and current code.
- Decide which parts can be read-only views of existing records.

### Phase 1 — minimal non-invasive prototype (future)

- Take preselected verified atom IDs plus source/evidence paths; produce a machine-readable molecular build manifest without writing durable records.
- Inspect group membership and closure decisions independently of prose generation.
- Preserve all original atom semantics and source links.

### Phase 2 — experiments only after model review (future)

- Use TS001's existing registered subtests to check order independence, cross-source grouping, comparison to source-based writing and independent evaluation.
- Add molecule-specific negative controls when the source corpus exposes failures.
- Document `FAIL`, `PARTIAL`, `INCONCLUSIVE` and `PASS_SCOPED` as rigorously as success.

### Phase 3 — optional persistence when useful

- Consider stable reusable molecule IDs, versioned recipes and build caches only when measured reuse, latency, explainability or revision needs justify them.
- Reuse current Noopedia selection/compilation infrastructure where possible; do not create a second independent fact store.

**A design may be reviewed and documented before any tests are run. It must never be described as a validated implementation solely because its schema looks complete.**

## 19. Open questions explicitly left for human approval

1. Is a molecule primarily a question-bound assembly, an independently navigable knowledge structure, or both at different lifecycle stages?
2. Which composition profiles add value as explicit policy vs. being derived automatically from templates?
3. Should reusable recipes be user-authored, machine-generated, curated, or all three with authorship and audit history?
4. When does a discovered semantic group justify a durable named recipe, instead of a reproducible ephemeral build?
5. What is the minimal set of reviewed semantic link kinds before argumentative/causal molecules can be public?
6. Can condition and logical scope be preserved using existing SPP/CIN constructs without new mandatory tables?
7. What minimum provenance is acceptable for a molecule that depicts only a **reported historical belief**?
8. Which coverage questions must be shown explicitly to avoid misleading completeness?
9. Should large assemblies be nested by explicit submolecule IDs or synthesized as a flat graph plus named partitions?
10. How can cross-perspective output reuse one corpus without accidentally shifting time, reference or epistemic status?
11. Which identity/normalization policy for molecule builds will be stable enough for public citations?
12. Which parts of a molecule manifest must be retained when the output is withdrawn or corrected?

## 20. Glossary

- **Atom:** independently referable semantic content; identity is not determined by article position.
- **Molecule:** purpose-bounded meaningful composition of atom references, roles, links, constraints and assembly rationale.
- **Definition / recipe:** reusable intent and grouping policy for constructing a molecule.
- **Build / snapshot:** exact, immutable membership and dependency state used in one assembly.
- **Composition profile:** expected grouping and checking pattern; not an atom type or database table.
- **Membership role:** how an atom functions within this molecule; not part of the atom's canonical semantics.
- **Dependency closure:** the minimal context needed to avoid misrepresenting selected claims.
- **Object–molecule association:** navigation relevance, not proof of a fact.
- **Source/evidence trail:** path through versioned source and SAS/CIN/SPP/support records to what is actually stated and justified.
- **Presentation:** narrative, map, timeline, graph or other view assembled from molecular builds.
- **MPOV:** perspective-dependent selection and interpretation display over shared knowledge, without automatic changes to canonical fact semantics.

---

**Evidence boundary:** The design is a reasoned extension of the existing Noopedia documentation and the supplied R1 reconstruction reports. This document does not certify a running molecular assembler or prove successful narrative synthesis. The current registered TS001 experiment remains **NOT_RUN**.

## Comparative research on molecular formation and composition

DisSim's contextual hierarchy, UMR's document-level graphs, DnDScore's distinction between the target claim and contextual information, SegmentFact's shared evidence and WebNLG's generation tasks motivate comparison on identical content. Compare flat atoms, the same atoms with links, and the same atom/link graph plus grouping, with equivalent accessible evidence and composer budgets. Report unsupported merges, lost dependencies, redundant evidence retrieval and reconstruction fidelity separately. A discourse relation is not automatically a world relation; a molecule may overlap another without creating new facts. See [CR-05/06](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md). Reuse P5/P5R, P7c and completed MINI-05 evidence before opening MINI-06. MINI-05 did not test molecules. Shared participants, temporal adjacency, general context or apparently identical events are not sufficient evidence to merge atoms; the M05 report-content ambiguity must not be hidden by grouping. A UMR crosswalk incorporating these findings precedes the next task freeze. This section is a planned comparison, not a completed molecule experiment.

UMR is a priority input to the study of document-level dependencies used in molecular discovery. Compare which correctly supported atom vectors are needed for dependency closure, which express identity or chronology only, and which are merely navigational. Test grouping on the same admitted graph; do not confuse improved link extraction with a benefit of grouping. See [CR-03/05](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md).


## Research note — S02 vector eligibility and molecule closure

The internal study of UMR and molecules uses the existing grouping roles in §8 and the catalog. Mandatory closure follows the semantic dependency roles (for V08, selecting the qualified claim requires its material qualifier through the inverse; for V09/10/11/16, the dependent/rule/derived claim requires its context, antecedent, premise group or derivation input). Structural links permit bounded selection only under accepted semantics and compatible scope. Contrast preserves separately attributed positions. Weak/none links and shared referents are not automatic membership or transitive expansion. A necessary external dependency may be resolved without expanding all neighboring claims; otherwise hold or omit the affected assertion. Preserve exact report-content and grouped-condition scope, and never promote expression-only operands to independent facts. A molecule is question-bound and its exposition need not inherit source order. This is a planning input for MINI-06, not evidence of molecule construction; raw MINI-05 and P5/P5R/P7c plus frozen contract and S03 metric review remain necessary before freezing that experiment. No experiment or new grouping rule was adopted.


## Research note — S03 conditions for a fair future molecular comparison

AnCast++'s closed relation graph is not a Noopedia molecule. Compare flat atoms, linked atoms and molecules; hold the admitted atoms, accepted logical edges, evidence budget, question and composer/configuration constant in linked-vs-molecules. Measure required membership, material dependency closure (including complete premise groups), admissible boundaries/overlap, contrast preservation, unsupported promotion, source traceability and reconstruction separately. A connected component or high graph score cannot certify semantic grouping. Allow several reviewed equivalent boundaries for the same question; do not combine incompatible source readings. Preserve qualifiers and exact report-content binding, and treat weak/none links as retrieval signals only. The internal S01–03 design notes did not report a grouping experiment. At that stage, finalizing the MINI-06 protocol still required the primary MINI/P5 evidence and the exact frozen contract. No change to grouping policy or gates.


## S06 research note — temporal composition (2026-11-25)

MATRES comparison (internal) motivates preserving source-supported temporal partial orders and separate contextual domains. A structural temporal edge may help order a molecule but does not force grouping, causality or event identity. Required context includes the temporal anchor, precise target, conditional/attributed scope and evidence when their omission changes meaning. Keep unknown boundaries and conflicting sources visible; do not interpolate state transitions from sparse observations. An assembly may choose a linear presentation compatible with known relations, but that choice is not new evidence for an order between incomparable events. Future temporal views (including Noo-View) could distinguish event-point localization ranges, validity intervals, observation/report acts and version history. This is a semantic visualization proposal only; no UI implementation, new schema, automatic closure or experiment authorized.


## S08 research synthesis — controlled molecular comparison (non-normative)
Molecules are purpose-scoped, possibly overlapping views over supported atoms and typed relations, not connected components or new truths. Preserve required operands, context and evidence; bounded structural selection, separate contrast branches and weak/none retrieval. Missing exact report or temporal/conditional scope is not repaired by grouping. UMR vector-to-molecule map (internal) and MINI-06 A/B/C comparison (internal) specify a candidate evaluation: A atoms, B same atoms+links, C same B atoms+links+grouping. B/C identical evidence and comparable budget, source-blind composer; record closure, wrong merges, legitimate overlap, coverage and reconstruction separately. Reuse P5/P5R/P7c first. At the time of this synthesis no molecule experiment had run in the review and MINI-06 had not been admitted. The later scoped results are linked below; this paragraph is not the current run status.


## Research note — LIT-C: task-local grouping versus narrative realization

The later [MINI-06 results](RESEARCH_TESTS_AND_RESULTS.md#mini-06--fixed-membership-versus-the-same-graph) compare fixed membership against the same graph. Both conditions scored 6/6 full contextual slots pooled across the four primary pairs, with the linked baseline already at ceiling. This does not validate automatic membership discovery, establish equivalence, or establish an effect on richer graphs. The later [real-text C1 study](RESEARCH_TESTS_AND_RESULTS.md#real-text-dev-c1) likewise found C−B zero at a ceiling. R4's separately curated retrieval comparison shows a small scoped membership addition to typed closure under byte caps; it does not identify a universal gain or contradict the reconstruction observations. R5 authored controls also show that whole-group packaging can displace an off-group target. In [R9](RESEARCH_TESTS_AND_RESULTS.md#am002-autonomous-r8r9), graph connectivity was used only to construct a candidate index, not to define a semantic molecule. Matched reference retention under a byte cap was mixed: seeking neighbors found some required references and displaced others; the candidate-level recheck removed all additions on the three fixed DEV goals. Whole-bundle transmission separately changed context cost and included an irrelevant obligation in one case at two caps. This does not change the definition of molecules, measure narrative fidelity, or justify automatic bundle inclusion. The [R10 profile audit](RESEARCH_TESTS_AND_RESULTS.md#cr-08--am002-autonomous-r10) further distinguishes group membership from an addressable joint ground: the preserved V13 producer and retrieval consumer disagree on conclusion ownership and operand role. Widening retrieval or relaxing a literal predicate check would not prove a compatible or semantically warranted joint-support path. The design discussion below concerns what a future test must separate.

Three distinct levels are compared: **semantic graph** (atoms, roles, properties, relationships and source support), **molecular organization** (grouping, necessary context, structural membership, contrast and overlap), and **narrative organization** (presentation order, paragraphs, grammar, language and style). A change at the second or third level must not silently alter knowledge at the first. In particular, grouping cannot restore operator scope or aggregate quantities already lost in atomization.

DisSim (LR11/LR58/LR59) suggests separating focal and accompanying context, but nuclearity is not a permanent knowledge rank. A member may be focal in one molecule and contextual in another; obligatory semantic dependencies cannot be dropped merely by changing focus. A shared entity or textual list is not a sufficient structural join. WebNLG (LR30/LR60) separates aggregation, segmentation and referring expressions; a valid alternate surface realization need not alter membership or world-facing predicates. A molecule is not a discourse tree, sentence partition or additional fact. The proposed MINI-06 pure group-only primary comparison fixes actual A/B/C atom payload and order; B/C have identical edges and evidence, C adds only group metadata derived from common input. No copied atoms, hidden new facts, additional retrieval or ordering intervention. P5R sandbox controls and P7c-E errata are reusable within scope, not evidence of grouping efficacy. See study (internal), protocol input (internal). These are non-normative hypotheses; no new policy or runtime promotion.
