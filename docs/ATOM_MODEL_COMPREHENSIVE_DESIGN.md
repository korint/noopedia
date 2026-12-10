# Noopedia — Comprehensive Atom, Predicate, Link, Identity, and Vector Model

**Current design boundary — 9 December 2026.** The project decisions in the [structural model](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#atomic-object-identity-and-classification) take precedence over older proposed property containers and type-specific storage in this comprehensive candidate. All object knowledge (including names and mandatory template/type classifications) is atomic. The new [isolated candidate profile](research/atomic-input-and-unit-objects-review-2026-12-09.md) is deliberately smaller than this comprehensive proposal; do not implement every registry field, mandatory metadata slot or proposed union member simply because it appears below. No frozen contract has been rewritten. The following tables are research alternatives, not an adopted wire.

**Scope of this design candidate.** Apply the [knowledge-first principle](PROJECT_DESCRIPTION_AND_PHILOSOPHY.md#knowledge-not-text) and the [boundary rule](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#5-atomization-boundary-and-stopping-rule). Extract knowledge from context; neither the number of source phrases nor their meaningfulness is an atom quota. The field and form inventories below are design candidates, not a requirement to fill, repeat or transmit every field. Prefer the least complex semantically sufficient representation: avoid a predicate that restates a complete assertion already expressed in its roles and values, duplicate labels, unused wrappers, and repeated technical or research metadata in the reconstruction payload. Keep required scope, provenance, source versions and evidence links. No canonical schema change or removal of historical fields follows from this clarification.

**Status:** Detailed design candidate, not an approved or implemented integrated contract. It separates the meaning Noopedia aims to preserve from proposed ways of encoding, addressing, reviewing, and using it.

Start with [the semantic unit](#11-what-exactly-is-atomic), [the baseline forms](#2-five-logical-forms-the-am001-baseline), and [a worked example](#12-fully-worked-synthetic-examples). For implementation questions, see [typed predicates](#4-predicate-registry-extensible-typed-and-reviewable), [links and vectors](#9-vectors-projections-coordinates-and-retrieval), and the [object storage proposal](#11-physical-storage-proposal-object-blobs-not-atom-rows). The sketches and inventories are review material, not mandatory fields or new admission rules.

## 0. Executive decisions — what this proposal resolves

These choices are scoped to this candidate. First ask what changes the meaning or its warrant; only then ask where to encode it and whether the intended consumer can recover it. The [owner-approved atomic principle](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#joint-parameters-and-independent-measurements) is distinct from this design candidate: an atom is a unit of knowledge, not an indivisible record or an arbitrary linguistic expression. A RELATION can carry a jointly qualified parameter envelope; exact uses of roles, quantities, magnitudes, units and qualifiers can be addressed without adding an assertion. Split when distinct assertion or observation warrants it, not to give every scalar an ID.

**Design priority:** a good automatic converter is essential, but the enduring representation must be judged by what a knowledgeable contributor can express, correct, preserve and subsequently recover, not only by what today's extractor happens to emit. The same versioned atomic structure must accept faithful authored or corrected knowledge, preserve it through actual storage and reader contracts, and expose it for different templates without requiring article-specific organization. If a candidate can be corrected with the existing forms, do not redesign the model merely to avoid that particular extraction error. If a faithful construction cannot be expressed or read back, isolate the precise structural or implementation limitation. This is a target, not a claim that the proposed schema is complete. See [representation and converter](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#representation-and-converter).

| ID | Question | Chosen design | Implementation status |
|---|---|---|---|
| D01 | How many kinds of atoms? | Three **elementary claim forms** (`ATTRIBUTE`, `RELATION`, `EVENT`) plus two **composed expression forms** (`CONDITIONAL`, `COMPOUND`). These five are the baseline expression profiles, not five database tables or an upper bound on the research model. | Baseline; sufficiency open |
| D02 | Is an `unmapped_claim` an atom kind? | No. It is a preservation/normalization state; retain its source meaning and evidence for later structural recovery. | Factory bucket exists; promotion proposed |
| D03 | How many predicates? | A **versioned, extensible registry** with an initial seed vocabulary; no claim that a finite predicate list can exhaust human knowledge. Unknown predicates are preserved as unresolved surface forms. | Proposed |
| D04 | How are argument roles handled? | Predicates declare role names, permitted value kinds, direction, arity, inverse policies, and multiplicity. Preserve n-ary roles. | Proposed |
| D05 | How does atom identity work? | One stable **`(object_id INT, local_atom_id INT)`** address, plus a separate semantic identity/evidence path. Local IDs cannot be reused after deletion or correction. | Proposed |
| D06 | How do object-specific atoms work? | The object owns a compressed JSON BLOB containing properties, atoms, and vectors. No independent SQL row for each atom or mandatory `object_atom` table. Other objects may link to the atom by its composite address. | Proposed storage model; exact schema not verified |
| D07 | How are Factory and SAS/CIN/SPP joined? | A **loss-aware, staged adapter** keeps source and semantic identity distinct, then places accepted candidate content into an object BLOB under a stable local address. Reject/hold on semantic loss. | No existing integrated adapter found by R1 |
| D08 | How are negation, conditions, time, attribution, quantities handled? | Explicit, scope-bearing typed operators/values with fail-closed semantic validation; unknown or ambiguous information remains unknown. | Proposed; currently only partially represented |
| D09 | What are links? | Separate **domain predicates**, **typed atom vectors** (oriented relations, with declared converse policy, scope, status and history), **source/evidence paths**, **object references**, and **presentation-only links**. | Object-BLOB vector design proposed; S1 subset found by R1 |
| D10 | What are vectors? | Semantic vectors are typed relations. Keep them distinct from coordinates, embeddings, layout vectors, and perspective projections. None establishes identity or truth by itself. | Mostly proposed |
| D11 | What replaces a fact? | Corrections and updates require explicit reason, reference scope, applicable time, and predicate cardinality policy; otherwise preserve both statements. | Proposed safeguards beyond INT-04 policy |
| D12 | What to do before TS001? | Approve the *conceptual semantics* and review examples/negative controls; **do not treat this design as a passed test or force new production schemas yet**. | Review pending |

### 0.1 Evidence and scope

**EKE-03 evidence, not design ratification.** The joint EKE-03A decision and completed EKE-03B comparison (internal) support A1 as the preferred experimental successor with compact joint parameters, not B's additional materialized port layer or a product migration. The existing five forms remain a revisable frozen baseline. A compact representation can have addressable dependent values without making them independent assertions; shared labels and storage proximity do not confer equivalent meanings, composition membership or transferable warrant. The observed BASE and A1 admission losses warrant explicit versioned tests, not silent weakening of either historical reader or adoption of this proposed storage model.

**Post-CR13 DEV boundary:** an admitted typed SPP/SAS support path in S3 can be inspected natively; a role-shaped value in `semantic.qualifiers` is not a typed edge to an action instance. It may be carried even when dangling. Distinguish addresses for source-scoped propositions, inferred event identity, structural admissibility and availability of the joint semantic binding. No schema or canonical vocabulary change follows.

The supplied *Atom Model Reconstruction R1* consists of `01_IMPLEMENTATION_MAP.md`, `02_ATOM_PROPERTIES_INVENTORY.md`, `03_V54C_COMPARISON.md`, `04_INITIAL_ATOM_TYPOLOGY.md`, `05_NEGATIVE_CONTROLS.md`, and `06_GAPS_AND_RECOMMENDATIONS.md`. R1 reports 49 passing selected offline Factory tests and reconstructs three **separate** implementation lines: Factory V5.x, S1/INT-03/INT-04, and S4 roundtrip. Those offline passes are not validation of this proposed model or its integration.

R1 finds three Factory containers (`template_data`, `graph_edges`, `unmapped_claims`); durable S1 source assertion, interpretation, and proposition records (SAS, CIN, SPP); and two implemented `proposition_relation` kinds (`TEMPORAL_UPDATE`, `CONTRADICTION`). It does **not** find a shared closed predicate dictionary or a lossless Factory→S1 adapter. An experimental V5.4-C semantic envelope was **not** adopted in V5.5: in the reported single-corpus, three-replicate comparison, B preserved 78.9% of inventoried propositions and C 71.6%, with other regressions for C. This argues against demanding the old envelope verbatim as a production output contract.

**Source of implementation claims:** R1's reports and the code/artifact paths cited by their author. R1 is an internal historical evidence packet, not an inventory of current production. Its reports, code snapshots, and the aggregate results above are not reproducible from this document. All SQL, type catalogs, validators, and examples below are explicitly proposed. A later scoped expression-reference prototype evaluated a subset of expression references; it did not validate the integrated atom design or change the frozen contract.

---

## 1. Ontological levels: do not confuse them

| Level | Definition | Example | Identity policy |
|---|---|---|---|
| **Original source** | Book, file, page, manuscript, audio, etc. | A particular edition of a book | Source + immutable version |
| **Source assertion (SAS)** | Exact occurrence of source content, anchored to a source version | Text at byte offsets 143–186 | Source version + span/digest |
| **Contextual interpretation (CIN)** | One interpretation of one or more SAS spans, with context and policy | “The author attributes claim P to A” | Separate interpretation record and version |
| **Logical expression** | Structured meaning, which may be an elementary or composite claim | `IF P THEN Q` | Expression semantics + normalization policy |
| **Normalized proposition (SPP)** | Durable shared semantic content used by the S1 core | `Paris located_in France`, with scope | Canonical proposition identity policy |
| **Object-contained atom** | Meaning-preserving assertion or expression inside an object's BLOB | `(object_id, local_atom_id) = (100, 7)` | Stable composite address + semantics/revision |
| **Entity/object** | A referent described by claims | Eiffel Tower, Paris, construction event | Entity resolution and type system |
| **Object reference / remote atom vector** | Topic or semantic access across object boundaries | Object 200 references atom `(100, 7)` | Typed composite address; reverse half-link where atom↔atom |
| **Atom/proposition link** | A typed relationship between claims | Claim P contradicts claim Q | Typed relation with provenance and status |
| **Molecule** | Contextual grouping of claims for comprehension | “Design and construction” cluster | Assembly policy and context; not intrinsic atom identity |
| **Presentation** | Generated article, history, graph, map, view | A Noopedia page | Template, version, evidence bindings |
| **Vector/projection** | Retrieval or visual representation derived from the above | Embedding of one proposition | Method/version/context, never a truth identifier |

No statement is *true* merely because it has a local atom address, a stable hash, two equal LLM outputs, two different API keys, an indexed embedding, or two source identifiers. A source can reliably contain a false assertion. The distinction between **semantic fidelity**, **source support**, **independence**, and **world warrant** must remain explicit.

### 1.1 What exactly is atomic?

**Measured profile boundary:** [AM002 EXP-29](RESEARCH_TESTS_AND_RESULTS.md#am002-exp29) kept all 33 authored documentary obligations on two frozen sources while removing repeated wrappers and local display IDs from the model-facing format. That demonstrates lossless local encoding for those inputs, not better automatic extraction or a minimum primitive count. Keep required scope/role bindings and source witnesses; do not adopt the narrower DEV decoder as a universal atom schema.

An atom is a reusable semantic unit; a record is one way of representing it. There is no established unique partition or fixed number of atoms per sentence, article, or payload. Establish which distinctions a consumer must recover, including joint roles, scope, multiplicity and source warrant where material. Then minimize duplicated meaning, not the number of records at any cost.

**Practical stopping test.** In two purchases, all buyers, goods and prices can survive extraction while their assignments to each purchase are lost. Preserve the joint expression or a recoverable event/role binding. Check equivalent rewordings and contrast them with a minimal change in a role or qualifier, using the actual consumer-visible data. If a split makes the required answers indistinguishable, it is not sufficient. A shared explicit reference can avoid copying content only if the binding remains recoverable.

For instance, “Some researchers believe the tower was originally intended to be temporary” is not faithfully converted into the unconditional world claim “the tower was originally intended to be temporary.” The belief/report relation and the attributed content must remain joined by scope. A textual conditional may be a **single source assertion** even if its logical representation references multiple component expressions.

### 1.2 Expressions versus facts versus mentions

Use at least these independent axes:

- `expression_kind`: elementary, conditional, compound;
- `assertion_role`: source-asserted, reported, quoted, hypothetical, antecedent-only, consequent-only, derived candidate, question/unknown;
- `epistemic_assessment`: separately evaluated entailment, provenance, independence, admission, and warrant;
- `presentation_status`: selected/excluded/withheld for a particular output.

A hypothetical expression **may be stored** for faithful meaning without becoming an admitted world fact. One clause of a reported conditional must not inherit the status of the entire conditional.

---

<a id="2-five-logical-forms-adopted-for-the-design-candidate"></a>

## 2. Five logical forms: the AM001 baseline

**DEV observation:** [EXP‑32](RESEARCH_TESTS_AND_RESULTS.md#am002-exp32) did not need a sixth form for a closed typed expression cut or a typed-role alias. A dependent child at one bound occurrence is an address/storage distinction, not a new logical form or a documentary assertion. This does not establish adequacy for explicit lexical environments or arbitrary constructs.

AM001 froze these five reference forms for reproducibility. They are the starting hypothesis, not a mandatory number for the scientific model. An implementation encoding may use different machinery without changing the meanings represented. The criteria for [changing the vocabulary](#26-why-these-five-not-1520-separate-atom-types) apply to additions and simplifications alike.

### 2.1 `ATTRIBUTE` — property, value, classification, or state

**Core:** `subject: ENTITY_REF`, `predicate: PREDICATE_REF`, `value: TYPED_VALUE`, plus scoped qualifiers. Examples: height, temperature, alternative names, color, legal status, a temporally bounded state, membership class. A state with duration need not be a new event. A measurement is a property accompanied by source/method/time/precision, not merely a bare number.

**Do not assume single-valuedness.** One person has many occupations, one book has multiple translations, one city has changing populations, and two measurements may disagree without being duplicates or logical contradictions. The [city population example](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#worked-conceptual-example-city-population) shows several applicable records in one atom. Independently address the records where their meaning permits it; do not make a separate logical root merely because another value or source occurs.

### 2.2 `RELATION` — directed or symmetric semantic relation

**Core:** typed predicate with `arguments[]` and roles; two or more participants where warranted. Each argument is a stable referent or explicitly unresolved mention. Typical relations: `located_in`, `part_of`, `member_of`, `authored`, `connects`, `influenced`, `is_parent_of`. A two-endpoint graph edge is one possible projection; **not all n-ary meaning can be reduced to a binary edge**.

A relationship between two entities that are secondary to a document's principal subject **must remain first-class information**. Its source relevance is unrelated to its representability.

### 2.3 `EVENT` — occurrence with optional event referent

**Core:** event type, participant roles, event identity (if resolvable), temporal/spatial bindings, conditions, phases, reported outcomes and evidence. This form describes a specified event, not a mere asserted connection between two names. Its occurrence and any outcome are separate commitments; apply negation to the expression it qualifies. See [Epistemic scope](SEMANTIC_AND_EPISTEMIC_PRINCIPLES.md#5-preservation-of-history-and-uncertainty). Events and processes can be stored as entity-like referents plus proposition links; **a dedicated `EVENT` SQL table is not required by choosing this logical form**.

Examples: construction, appointment, launch, meeting, discovery, migration, publication, announcement. Treat “A said B will happen” as an announcement event + a reported/hypothetical expression for B; do **not** assert B occurred.

`EVENT` can be optional in an eventual implementation if equivalent semantics are preserved via `RELATION` with event reification. Keeping it as a distinct **logical profile** makes multi-party, temporal, and causal controls easier to define and inspect.

### 2.4 `CONDITIONAL` — an assertion about a dependency

**Core:** antecedent expression, consequent expression, conditional kind, logical scope, validity and attribution. A conditional itself can be asserted as a proposition. Its subexpressions are **not automatically asserted**. Separate logical implication, causal mechanism, legal obligation, prediction, and operating rule. The shape `if A then B` alone does not prove that A or B happened and does not automatically denote causation.

Examples: “If temperature falls below zero, the valve closes” and “If a permit is issued, construction may begin” have different causal/normative force. Use a typed `conditional_force`: `MATERIAL_LOGICAL`, `EMPIRICAL_GENERALIZATION`, `CAUSAL_RULE`, `NORMATIVE_RULE`, `PROCEDURAL_RULE`, `PREDICTION`, `UNKNOWN` — each requires its own evidence and inference policy.

### 2.5 `COMPOUND` — explicit logical composition

**Core:** ordered expression tree / DAG with operators `AND`, `OR_INCLUSIVE`, `OR_EXCLUSIVE`, `NOT`, and explicit quantifier scope. Composition does **not** mean its components are admitted facts. Preserve exact negation scope: `NOT (A AND B)` differs from `(NOT A) AND B`.

Composite expressions may reference elementary *expression nodes* that have no independently admitted atom ID. The storage layer must support this without minting false world claims.

### 2.6 Why these five, not 15–20 separate atom types?

Three elementary and two composed profiles offer a common vocabulary for the tested cases. Classifications, measurements, beliefs and similar categories may instead call for a predicate, value kind, operator, scoped claim-about-claim, or evidence state. Do not duplicate those semantics as new top-level forms by default.

Change the model only on a distinguishing case. To add a form, show why available predicates, typed roles, scoping, exact operand references or relations cannot preserve the required contrast. To combine or simplify forms, show that the simpler construction preserves the same contrasts, recoverable roles and warrant without smuggling the removed distinction into an unnamed convention. A transport refusal, missing predicate, or prose omission is not proof of a representational gap. Either change is separate from the frozen AM001 reference.

**ASTRA-R2 design evidence (scoped).** A5 (five profiles), B2 (typed `Pred` and `Op`) and C1 (typed leaves plus binary application) agree on 2,304 evaluations of 72 finite expressions in 32 valuations; both encodings lift back to A5 on 72/72. The test retains a separate occurrence table (root, role path, occurrence role, source), and resolves 336 occurrences. The conditional force, event token, operator arity, argument roles, binding and assertion/mention status are indispensable to this result. A profile tag or injective signature is needed for exact profile restoration when different profiles normalize to the same core. An equivalent representation may deliberately forget editorial profile if no observation demands it. These are comparison languages in a reconstructed fragment of project layer A, **not** project layers A/B/C or a migration choice. The result supports comparison within that fragment; it neither requires five runtime tags nor warrants replacing the baseline across the whole model. Extraction quality, cost and transfer remain open.

### 2.7 Handling important cases without extra primitive types

| Content | Selected representation | Key safeguard |
|---|---|---|
| Existence | `ATTRIBUTE`/typed existential expression or entity claim | Do not infer existence from mere mention |
| Naming, alternative spelling | `ATTRIBUTE` + language/script/name status | Do not treat homonyms as identical entities |
| Taxonomic class | `ATTRIBUTE` `instance_of` or `RELATION` `subclass_of` | Type hierarchy is not synonymy |
| Measurement | `ATTRIBUTE` + `QUANTITY` | Units, basis, approximate/range preserved |
| Process | `EVENT` with duration/phase roles | Distinguish process from result |
| Change | Two scoped propositions + event/change or temporal link | New value need not delete old |
| Comparison | `RELATION`/`ATTRIBUTE` + comparator + comparison basis | “larger” requires what metric and reference |
| Cause | Supported causal predicate/assertion about event refs | Never infer from “before” or correlation |
| Historical belief | Source claim/report attributed to actor; content expression scoped | Belief is not truth of believed proposition |
| Norm/prescription | Attribute or conditional with deontic modality | “Must do” does not mean “did” |
| Question/unknown | Inquiry/gap record referring to expression slots | `UNKNOWN` is not `FALSE` |
| Quotation | SAS with quote and attribution; optionally claim about speech | No automatic world entailment |
| Derivation | Ordinary proposition + explicit premises/method/derivation | Computation does not confer source support |
| Supported knowledge about a fictional work or its world, when in scope | Existing form + explicit context of the work | Do not atomize literary narration by default or promote fiction to real-world fact |
| Geographic/planetary observation | Typed geometry + body/CRS/epoch | No default Earth assumptions |

---

## 3. Object-contained atoms and globally resolvable composite addresses

The object-storage candidate supersedes an earlier design sketch for global atom rows. In this candidate, compressed JSON stores object properties and local atom records together; a composite address locates a record without defining a proposition identity. See [physical storage details](#11-physical-storage-proposal-object-blobs-not-atom-rows).

### 3.1 Address and storage

See [logical and physical addressing](OBJECT_CONTAINED_ATOMS_AND_LINK_INTEGRITY.md#logical-and-physical-addressing) for how experimental `article_id`/`atom_id` and occurrence anchors relate to `(object_id, local_atom_id)`. A versioned role-use reference resolves semantic context; it is not the storage locator, entity identity or proof of a semantic match.

A stable atom address is `(object_id INT, local_atom_id INT)`. The first part identifies the object's BLOB; the second selects an atom within its decoded JSON. IDs are never reused, including after archival, correction and object merges. The object storing an atom need not be the subject of its claim.

A reference to `object_id=200` inside the payload is **not** a duplicate of the referenced object's atoms. For an atom-to-atom relation, both endpoint atoms may hold **reciprocal typed vectors** that resolve to each other's composite addresses. The two halves form one logical edge, not two independent facts or pieces of evidence.

### 3.2 Shared knowledge without a global atom table

A claim about the Eiffel Tower remains stored in the Tower object's payload; a molecule about the Champ de Mars may traverse a cross-object vector to that atom without copying it into the Champ de Mars object's payload. One atom can be used in multiple generated views or molecules without adopting a shared global SQL record identity.

Globally **resolvable** means reachable by composite address, not globally **stored**. Source support, CIN/SPP identity, and semantic equivalence can be compared across objects without creating an independent, immutable atom catalogue. If two objects contain semantically equivalent claims, do not merge or rewrite them automatically: preserve their original locations, references, and source links until reviewed.

### 3.3 Correctness, history and link integrity

A local ID may not silently change its truth-conditional meaning. A material correction should create a new local ID or use an explicitly versioned semantic revision, leaving historic links resolvable. Multi-user writes compare the **object revision** so a whole-BLOB rewrite cannot overwrite another user's edits unnoticed.

Treat the ability to correct an automatic proposal as part of the design, not as an exceptional re-extraction procedure. An editor should be able to address the affected semantic unit or exact constituent, inspect its original evidence and prior interpretation, correct a binding/value/operator, add a missing assertion or dependency, or retain an unresolved alternative. Distinguish correction of a source interpretation from correction by a new source or contributor; do not manufacture a SAS for a contributor's inference. Check that the actual readback of the new version preserves both the intended correction and all unaffected valid meanings. An edited graph remains distinct from the original AUTO evidence.

For stored cross-object links in this candidate, paired entries use the relation's declared forward and converse readings (e.g., `CAUSE_TO` ↔ `CAUSED_BY`). These are two traversal records for one relation, with shared grounding, not two asserted facts. Their recovery uses a durable link-operation history and automatic consistency checks. If one half is missing, reconcile from verified history; **never invent** a repaired relation where the history is absent or ambiguous. Whole-object transactional updates are beneficial when supported, but recovery and revision checking must cover partial writes.

### 3.4 Costs and optional indexes

Do not put a `BIGINT` and a 32-byte digest into every atom/vector by default. Composite integer addresses are enough for routing; source/content checksums may be useful for particular artifacts. A compact versioned relation codebook avoids long strings in the BLOB wire format if measurements justify it. Optional derived inbound-vector indexes and caches may improve search without becoming a second authoritative atom store.

### 3.5 Link catalog and automatic molecules

See the [link record policy](#87-link-record-policy) for the distinction between an edge and its grounding. Type and direction must be checked before grouping; a weak topical link must not merge the entire graph into one molecule. Molecules may be discovered across BLOB boundaries without copying their member atoms or imposing permanent narrative order.

---

## 4. Predicate registry: extensible, typed, and reviewable

A predicate defines the claim or relation and its permissible typed roles. The declaration, not a verb or surface label, fixes who does what to whom or which expression fills an operand. This registry is a proposal; a missing predicate is not proof of a missing fundamental form.

### 4.1 Registry entry contract

Each canonical predicate is defined by a **versioned declaration**, not by its spelling. Required declaration fields:

| Field | Meaning / policy |
|---|---|
| `predicate_id` | Stable namespaced ID; never repurpose an existing ID for a different meaning |
| `definition` | Natural-language meaning and boundaries; positive and negative examples |
| `form_allowlist` | `ATTRIBUTE`, `RELATION`, `EVENT`, and/or valid expression-node profiles |
| `roles[]` | Role name; entity/value kind; mandatory/optional; min/max occurrences; whether repeats are allowed |
| `direction` | Defined semantic subject-to-object/role direction; not inferred from word order |
| `inverse_policy` | `NONE`, `DERIVED_INVERSE`, or explicitly reviewed separate inverse predicate |
| `symmetry` | Whether argument reversal preserves meaning; default **false** |
| `transitivity` | Whether composition can be inferred; default **false**; **never** apply to `located_in`/`part_of` across heterogeneous senses without review |
| `cardinality` | `MULTIVALUED`, `FUNCTIONAL_IN_DECLARED_SCOPE`, `EXCLUSIVE_WITHIN_SCOPE`, or `UNKNOWN` |
| `time_policy` | Required kind/binding target for valid-time, event-time, observation-time, etc. |
| `quantity_policy` | Unit dimension, allowed units, precision, uncertainty, or inapplicability |
| `scope_requirements` | Language, jurisdiction, group, reference frame, method, observer, source family, etc. as applicable |
| `negation_policy` | What counts as a negative claim and which scope can be negated |
| `normalization_aliases` | Reviewed alternate surface names; never raw substring matching |
| `conflation_warnings` | Nearby but **non-equivalent** relations: `before` vs `caused`, `authored` vs `translated`, `located_in` vs `based_in` |
| `review_status` | `CANDIDATE`, `REVIEWED`, `DEPRECATED`, `REJECTED`, with recorded rationale |
| `registry_policy_version` | A change to semantics requires a new policy or deprecation mapping |

Predicates are **open to extension**. Extraction may use unknown surface predicates, but an unknown predicate remains `UNRESOLVED_PREDICATE` until its role signature and meaning can be mapped safely. Unknown does not mean discarded or automatically mapped to `other`. More specific predicates may coexist with general ones; no automatic promotion from `associated_with` to `caused` or from `participated_in` to `led`.

### 4.2 Shared role vocabulary

The following is a **candidate role dictionary**, not a mandatory one-role-per-atom rule:

| Family | Candidate roles | Note |
|---|---|---|
| Attribution | `speaker`, `author`, `believer`, `reporter`, `quoted_actor`, `interpreter` | Actor must be resolved or flagged unresolved |
| Attribute | `bearer`, `attribute_value`, `measurement_subject`, `measurement_value` | Distinguish object from measured quantity |
| Spatial | `located_entity`, `container`, `origin`, `destination`, `coordinate_frame` | `origin`/`destination` cannot be swapped |
| Action | `agent`, `patient`, `theme`, `recipient`, `beneficiary`, `instrument` | Missing agency ≠ passive subject as agent |
| Event | `event`, `participant`, `role`, `trigger`, `outcome`, `location` | Participants may be multivalued |
| Temporal | `earlier_event`, `later_event`, `start`, `end`, `applicable_to` | Temporal order is not causal order |
| Comparative | `left`, `right`, `metric`, `reference_group`, `comparison_time` | Basis and direction essential |
| Logic | `antecedent`, `consequent`, `premise`, `conclusion`, `operand` | Expression references need not be admitted facts |
| Bibliographic | `work`, `creator`, `publisher`, `edition`, `translation` | Roles must distinguish literary creation and translation |
| Scientific | `observed_phenomenon`, `observer`, `method`, `instrument`, `sample`, `estimate` | Observed result is not automatically an established explanation |

Repeated `agent` roles or asymmetric transfers are permissible where a predicate declares them. A single `subject/object` pair is a convenient **view**, not the universal foundation for all roles.

### 4.3 Suggested predicate seed vocabulary

**This is a starting reference dictionary, not an exhaustive ontology and not a deployed registry.** Each name below is a candidate canonical ID. `E` = entity reference; `EV` = event reference; `P` = proposition/expression reference; `T` = typed time; `Q` = quantity; `TXT` = language-tagged text. `M` = potentially multivalued; `F*` = potentially functional **only with a defined time, method, jurisdiction, or other scope**; `U` = unknown cardinality until reviewed. These compact roles are unpacked in individual registry declarations during implementation.

| Predicate ID | Direction and minimal roles | Multiplicity | Interpretation / warning |
|---|---|---|---|
| `core.instance_of` | instance(E) → class(E) | M | Distinguish from `subclass_of` |
| `core.subclass_of` | narrower_class(E) → broader_class(E) | M | Class hierarchy, not synonymy |
| `core.has_name` | bearer(E) → name(TXT) | M | Requires language and name-kind |
| `core.official_name` | bearer(E) → name(TXT) | F* | Jurisdiction/language/time scopes |
| `core.alternate_name` | bearer(E) → name(TXT) | M | Alias does not prove entity identity |
| `core.identifier_in_scheme` | entity(E) → identifier(TXT), scheme(E/TXT) | M | Scheme is mandatory for identity resolution |
| `core.has_status` | bearer(E) → status(E/TXT) | M | Status depends on authority/time |
| `core.has_component` | whole(E) → component(E) | M | Must declare physical/conceptual sense |
| `core.part_of` | part(E) → whole(E) | M | Not automatically transitive across senses |
| `core.belongs_to_collection` | item(E) → collection(E) | M | Not same as physical part-of |
| `core.has_function` | artifact(E) → function(E/TXT) | M | Intended function vs actual use |
| `core.uses` | actor_or_system(E) → tool_or_resource(E) | M | Actor/used roles fixed |
| `geo.located_in` | entity(E) → place(E) | M | Physical containment, time/body qualified |
| `geo.adjacent_to` | region(E) ↔ region(E) | M | Symmetric only where defined |
| `geo.overlaps` | region(E) ↔ region(E) | M | Topological relation, not “near” |
| `geo.connects` | connector(E) → endpoint(E) | M | Multiple endpoints; event roles if needed |
| `geo.has_geometry` | entity(E) → geometry(typed) | M | CRS/body/datum/epoch mandatory as needed |
| `geo.has_position` | entity(E) → coordinate(typed) | M | Observation epoch, accuracy, system |
| `geo.distance_to` | origin(E) → destination(E), distance(Q) | M | Require frame and distance method |
| `measure.has_height` | entity(E) → height(Q) | M | Measurement basis, date, precision |
| `measure.has_length` | entity(E) → length(Q) | M | What segment/dimension was measured? |
| `measure.has_mass` | entity(E) → mass(Q) | M | Distinguish mass from weight |
| `measure.has_area` | entity(E) → area(Q) | M | Area definition/geometry |
| `measure.has_volume` | entity(E) → volume(Q) | M | Basis and units |
| `measure.has_temperature` | sample(E) → temperature(Q) | M | Measurement date, conditions |
| `measure.has_population` | region(E) → population(Q) | F* | Census date/method/popu. definition |
| `measure.has_count` | collection(E) → count(Q) | M | What was counted, under what rule? |
| `measure.has_duration` | event(EV) → duration(Q) | M | Duration may be inferred, mark derivation |
| `measure.has_capacity` | entity(E) → capacity(Q) | M | Capacity of what and under what conditions? |
| `measure.has_estimate` | subject(E) → estimate(Q) | M | Estimate differs from observation |
| `time.starts_at` | event(EV) → start(T) | F* | Calendar, zone, precision |
| `time.ends_at` | event(EV) → end(T) | F* | Open intervals allowed |
| `time.precedes` | earlier(EV) → later(EV) | M | Asymmetric; no causality implied |
| `time.overlaps` | interval/event(EV) ↔ interval/event(EV) | M | Symmetric under same temporal frame |
| `time.during` | event(EV) → enclosing_interval(T/EV) | M | Must distinguish time binding target |
| `time.contemporaneous_with` | event(EV) ↔ event(EV) | M | Resolution/threshold policy needed |
| `human.born_on` | person(E) → date(T) | F* | Unknown precision and conflicts allowed |
| `human.died_on` | person(E) → date(T) | F* | Absence is not evidence of being alive |
| `human.born_at` | person(E) → place(E) | F* | Source accuracy/scopes |
| `human.parent_of` | parent(E) → child(E) | M | Biological/social/legal type qualifier |
| `human.member_of` | member(E) → organization(E) | M | Validity interval |
| `human.employed_by` | employee(E) → employer(E) | M | Role/date, not exclusive |
| `human.held_role` | person(E) → role(E/TXT), institution(E) | M | Role scoped to organization and time |
| `organization.founded_by` | organization(E) → founder(E) | M | Multiple founders, alternate sources |
| `organization.founded_on` | organization(E) → date(T) | F* | Different definitions of founding |
| `organization.based_in` | organization(E) → place(E) | M | Not equivalent to located-in generally |
| `organization.controls` | controller(E) → controlled(E) | M | Jurisdiction/time/legal meaning |
| `organization.owns` | holding organization(E) → asset or organization held(E) | M | Equity stakes, dates, legal context |
| `works.authored_by` | work(E) → author(E) | M | Not equal to translated/published |
| `works.composed_by` | musical_work(E) → composer(E) | M | Do not auto-merge with authored-by |
| `works.edited_by` | edition(E) → editor(E) | M | Edition identity matters |
| `works.translated_by` | translation(E) → translator(E) | M | Translation is a distinct work/edition |
| `works.published_by` | edition(E) → publisher(E) | M | Publisher and place/time scoped |
| `works.derived_from` | derivative_work(E) → earlier_work(E) | M | Not automatically identical content |
| `event.occurs_at` | occurrence(EV) → place(E) | M | Event vs observation location |
| `event.has_participant` | occurrence(EV) → participant(E), role(TXT) | M | Participant role typed separately |
| `event.has_agent` | occurrence(EV) → agent(E) | M | Do not infer from grammatical passive |
| `event.has_patient` | occurrence(EV) → affected(E) | M | Agent/patient may be uncertain |
| `event.has_result` | occurrence(EV) → resulting_event/state(EV/P) | M | Result need not equal cause |
| `event.causes` | cause(EV) → effect(EV) | M | Must be source-supported; no `precedes` promotion |
| `event.enables` | enabling(EV/P) → enabled(EV/P) | M | Necessary/sufficient force qualified |
| `event.prevents` | preventing(EV/P) → blocked(EV/P) | M | May be a reported counterfactual |
| `event.correlates_with` | item(EV/P) ↔ item(EV/P) | M | Explicitly not causation |
| `event.precondition_of` | condition(P) → occurrence(EV) | M | Separate from occurrence of condition |
| `event.produces` | event(EV) → product(E) | M | Product identity independently resolved |
| `event.transforms` | event(EV) → input(E), output(E) | M | Multi-role relation, direction mandatory |
| `event.replaces` | new_event/state(EV/P) → old_event/state(EV/P) | M | Not automatically evidence supersession |
| `epistemic.asserted_by` | content(P) → actor(E) | M | A report is not independent confirmation |
| `epistemic.believed_by` | content(P) → believer(E) | M | Scope attribution/time to belief |
| `epistemic.reported_by` | content(P) → reporter(E) | M | Not an assertion that P is true |
| `epistemic.disputed_by` | content(P) → actor(E) | M | Distinct from proved contradiction |
| `epistemic.predicted_by` | content(P) → predictor(E) | M | Prediction ≠ event occurrence |
| `epistemic.hypothesized_by` | content(P) → proposer(E) | M | Proposal remains hypothesis |
| `science.observed_by` | observation(EV) → observer(E) | M | Observation event, not explanation |
| `science.measured_by` | measurement(EV) → measurer(E) | M | Use Q as an observed value with method |
| `science.used_method` | investigation(EV) → method(E) | M | Methods must have provenance |
| `science.used_instrument` | observation(EV) → instrument(E) | M | Measuring instrument not cause of result |
| `science.tests_hypothesis` | experiment(EV) → hypothesis(P) | M | Positive test result not automatic truth |

Some registry candidates are **aliases only after review**. For example, `authored` and `authored_by` may be related by direction, but `authored` and `composed_by` are not automatically equivalent; `included_in` and `excluded_from` can be opposite in meaning. `NOT` is a scoped logical operator, **not** a string prefix to attach to any predicate.

### 4.4 Worked predicate declaration (proposed YAML)

```yaml
predicate_id: works.authored_by
status: CANDIDATE
registry_policy_version: atom-predicate-review-1
form_allowlist: [RELATION]
definition: A work has a creator credited as its author.
roles:
  - {name: work, kind: ENTITY_REF, entity_type: WORK, min: 1, max: 1}
  - {name: author, kind: ENTITY_REF, entity_type: PERSON_OR_ORGANIZATION, min: 1, max: many}
direction: work_to_author
inverse_policy: DERIVED_INVERSE
symmetry: false
transitivity: false
cardinality: MULTIVALUED
time_policy: OPTIONAL_VALID_TIME
aliases_under_review: [written_by, authored]
not_equivalent_to: [works.translated_by, works.published_by, works.edited_by]
negative_control: "Translator of a book is not automatically its author."
```

Actual code must define `many` and the validation enums explicitly; this snippet is a **readable registry design**, not an accepted JSON Schema.

### 4.5 Aliases, inverses, and semantic transformations

- **Alias:** lexical forms can map to one predicate only when their argument roles, direction and scope agree. Record the evidence and reviewer/policy of every alias.
- **Inverse:** if `A — works.authored_by → B`, a display may derive `B — authored → A`; this is a projection of the **same assertion**, not another independently sourced atom.
- **Symmetric:** only explicitly symmetric relations (e.g., certain topology relations) may reverse arguments losslessly.
- **Transitive:** permitted only for a carefully scoped reviewed relation; property interests, correlation, adjacency, employment, and causation are not safely transitive by default.
- **Subproperty:** a more specific predicate may imply a general one only under a declared, tested implication policy. A generic predicate never implies a more specific one.
- **Predicate family:** canonical names are extensible across domains and languages; no English vocabulary is exhaustive or privileged as an ontological claim.

---

## 5. Typed values and literal properties

**Exact source expression (design proposal).** A literal can be the atom's content, one representation of it, or its evidence. These different uses do not by themselves require another form. Use `TEXT`, a governed `STRUCTURED_VALUE`, or an existing representation/BLOB according to type. Semantic `QUANTITY`, its reported surface and a verified byte slice are separate. Preserve the source version/selector and use binding even if a permitted short value is immediately available in the atom view. Store a large or reused payload by reference and materialize selected payloads in batches. An optional short guard is not an identity or proof.

### 5.1 Canonical value discriminated union

| Kind | Required semantics | Frequent pitfalls |
|---|---|---|
| `ENTITY_REF` | Entity ID, resolution and identity policy | Homonyms, unresolved pronouns, entity merges |
| `EVENT_REF` | Stable event ID if actually identifiable | Treating mention of an event as proof it happened |
| `PROPOSITION_REF` | Reference to expression/proposition, plus assertion role | Subclaim unintentionally admitted as true |
| `TEXT` | Text, BCP 47 language tag, script where necessary | Loss of original language or quote fidelity |
| `BOOLEAN` | Boolean with explicit source context | Confusing absent with false |
| `INTEGER` / `DECIMAL` | Exact numeric representation or bounded form | Float rounding / invented significant digits |
| `QUANTITY` | Value + dimension + unit + precision/approximation + method | “340 m” confused with “approximately 340 m” |
| `RANGE` | Lower/upper, inclusive flags, bound units and confidence/basis | Upper limit silently replaced by exact point |
| `DATE_TIME` | Calendar/precision/timezone, uncertainty | Month-only dates falsely assigned to a day |
| `INTERVAL` | Start/end, inclusivity, time system | Reversed endpoints, open end treated as infinity claim |
| `GEO_POINT` | Lat/lon or other axes, datum, body, CRS, epoch, accuracy | Treating Mars coordinates as Earth coordinates |
| `GEO_GEOMETRY` | Geometry type, CRS/body, coordinate order, validity | Self-crossing, wrong longitude convention |
| `CATEGORY_REF` | Controlled category ID and classifier policy | Unjustified category certainty |
| `COLLECTION` | Element type and explicit quantifier/set meaning | Assuming “some” = “all” |
| `STRUCTURED_VALUE` | Typed schema profile, expression tree where needed | Unconstrained opaque JSON becoming canonical truth |
| `UNKNOWN` / `UNRESOLVED` | Missing/ambiguous status and reason | Confusing unknown, unavailable, false, and null |

Use decimal/rational-compatible formats for exact science and measurement; avoid binary floating-point as the only canonical representation for values requiring exactness. A geographic or astrophysical coordinate without a coordinate reference system, celestial body (when not Earth), and needed epoch is incomplete.

**Current experimental evidence:** the candidate profile uses `{"value":"0","type":"approximate","unit":"celsius"}` after typed reference resolution; `type` here qualifies the magnitude, not the object. Preserve exact decimal arithmetic, reported precision, and source spelling separately. Stable unit references denote ordinary knowledge objects with atomic names, definitions and quantity-use claims, not mandatory hardcoded scientific definitions. Distinguish temperature points from differences. Unit-object applicability requires an explicit quantity binding, not a guessed property-name convention. [Input boundary](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#atomic-input-and-typed-references); [tested limitations](research/atomic-input-and-unit-objects-review-2026-12-09.md).

### 5.2 `QUANTITY` contract

A quantity contains at least `magnitude` or `range`, `unit`, `dimension`, `precision_kind` (`EXACT`, `APPROXIMATE`, `ROUNDED`, `INTERVAL`, `ESTIMATE`, `UNKNOWN`), and optional `uncertainty`, `confidence_interval`, `measurement_method`, `observation_time`, and `surface_text`. Conversion may create a **derived representation**, not silently rewrite the source quote.

```yaml
kind: QUANTITY
magnitude: "330"
unit: m
dimension: length
precision_kind: APPROXIMATE
uncertainty: null
surface_text: "about 330 metres"
observed_at: null
method_ref: null
```

This is not equivalent to an **exact** length of 330 m. Two sources with 330.0 m and approximately 330 m may describe compatible measurements but must not be identified as byte-equal semantic claims without an explicit tolerance and estimation policy.

### 5.3 `TIME` contract: at least four clocks

Distinguish:

1. **Source time:** when the document or version was authored, observed, published or captured.
2. **Statement time:** when someone said, wrote, believed, predicted or interpreted something.
3. **Valid time:** when the underlying state or relation is asserted to hold.
4. **Event time:** when the described occurrence took place.

Optionally record **transaction/knowledge-base time** (when Noopedia ingested, corrected or admitted the record). This is not a fifth historical claim about the world.

Each binding must specify a `target` (whole proposition, event, participant, property, attribution, measurement), precision, calendar/scale, interval inclusivity and unknown status. A single undifferentiated `time` string is insufficient for all historical propositions.

### 5.4 Attribution and perspective

A sentence “The Soviet delegation considered the measure necessary” is a sourced assertion **about the delegation's view**, not necessarily an assertion that the measure was necessary. Record whose view it is, what the view was, its historical date, and the source context. MPOV is a **selection/projection over attributed and contextualized knowledge**, not a mechanism for redefining universal truth and not synonymous with fringe or conspiracy claims.

The same underlying historical event can have different attributed interpretations. Distinct interpretations can both be preserved; if they conflict about an objective fact, record that dispute and the evidence rather than merging perspectives into an artificial consensus.

### 5.5 Questions, absence and open world

`NOT_MENTIONED`, `UNKNOWN`, `AMBIGUOUS`, `NOT_APPLICABLE`, `REDACTED`, `NOT_VERIFIED`, `FALSE` and `NEGATED_BY_SOURCE` must never be collapsed. Noopedia uses an **open-world assumption** for ordinary knowledge representation: absence of a recorded claim does not prove its negation. A question can reference a missing predicate/role in an inquiry object, without minting a fact of the form “answer = null.”

### 5.6 Language-aware semantic operators: English as program-like source syntax

English natural-language grammar can be examined **analogously to programming-language syntax**: its constructions carry operators over a statement (conditional, negation, quantification, aspect, event phase, possession, anaphora, time and attribution). This is a useful **source-analysis model**, **not** a claim that English is literally a programming language or that any natural-language sentence has one context-free, deterministic parse. Preserve the immutable original, source language, unresolved interpretations and exact UTF-8 byte anchors separately from normalized atoms. The same principle must accommodate languages other than English.

For a contrast such as `Mary's blouse was getting wet` versus `Mary's blouse got wet`, a flat `is_wet` attribute loses process versus state transition; for `the wind started blowing` versus `the wind was blowing`, onset differs from continuation. In `If strong wind begins, the bridge will close`, the strong-wind restriction and conditional/predicted force cannot be promoted into actual occurrences. A contextual `her` requires evidence-backed referent resolution, while adjacency alone does not license a causal vector.

**Property-policy proposal (unapproved):** represent language-specific surface cues as interpretation metadata; preserve meaning-changing distinctions using the baseline forms, predicate roles, semantic qualifiers, scoped logical operators, temporal bindings and grounded relations where possible. Only if an actual minimal-pair test demonstrates a semantic gap should candidate `phase`, `tense_form`, `aspect_surface` or `change_of_state` properties be specified separately for review. No new sixth atom form, production enum, schema migration or acceptance decision follows from this note. See the internal *Natural Language as Semantic Syntax — English Example* note for proposed checks and the correctly scoped analogy-as-atom example.

---
## 6. Identity, equivalence, multiplicity, corrections and history

**Research cross-reference (non-normative).** The two scoped CR‑02/08 stages distinguish record/proposition address, a participant's identity in an explicit role, local binding, role export, and assertion status. Internal provenance or an equal address string does not license a referent join. A fixed lab operation succeeded given graph-pinned license and preserved tuples on a specific S2 view; native join remains `NOT_MEASURED`. This does not amend the canonical model below.

### 6.1 Separate at least six identities

1. **`source_version_id`** identifies exact content of a source version; a URL alone is insufficient.
2. **`sas_id`** identifies a captured source assertion occurrence (the existing S1 code calls it `ass_id`).
3. **`cin_id`** identifies a contextual interpretation and interpretation policy.
4. **`normalized_proposition_id` / `SPP`** identifies canonical proposition content under a declared normalization policy.
5. **`(object_id INT, local_atom_id INT)`** is the stable address of a particular semantic atom stored in the object's compressed JSON BLOB.
6. **`object_id`** identifies the object container; its atoms, properties and vectors are stored together, while remote objects may refer to local atom addresses.

Additional distinct identities may exist for event referents, compound expression nodes, derived molecules, predicate IDs and evidence families. **Do not equate** an object ID, a local atom ID or an SPP semantic identity merely because all are integer- or text-addressable.

### 6.2 Physical address versus semantic equivalence

Define separate concepts:

- **Physical locator:** `(object_id, local_atom_id)` in the BLOB. Stable, local to the object, non-reusable, and independent of semantic equality with claims elsewhere.
- **Canonical semantic comparison:** typed, policy-versioned interpretation used for finding **candidates** of equivalence across objects/SAS/CIN/SPP. It may optionally use a digest, but should compare full semantics before accepting equivalence.
- **Attestation identity:** source occurrence, interpretation, normalized SPP and specific support decisions, each separate from the physical locator.

A 256-bit digest is **not required inside every atom or vector**. If used, store it in a bounded cache, integrity record or source/version registry where justified. The canonical semantic comparison must retain form, roles, referents, negation scope, modality, attribution, conditions, time, quantities and other truth-conditional qualifications. It normally excludes page position, sentence order, UI layout, embedding, or an individual execution's API key.

Equal semantic interpretation does not authorize deleting one object's atom or moving it to another BLOB. An unreviewed equivalence is a **candidate relation**, not global identity; history and local addresses remain stable.

### 6.3 Why the existing INT-04 `semantic_key` is insufficient for unreviewed equivalence or replacement

R1 reports that the historical INT-04 update logic uses:

```text
semantic_key = canonical(subject, predicate, modality, polarity)
content_key  = canonical(subject, predicate, object, time,
                         modality, polarity, qualifiers)
```

This was a frozen **update matching rule** (`SEPARATE_PROPOSITION_V1`), not proof that any object or time change supersedes a statement. The proposed design **retains it as historical compatibility behavior** but does **not** generalize it into universal atom identity or global deduplication. In particular, the proposal's exact canonical identity must include object/value, role structure, and truth-relevant conditions. An existing SPP string ID can map to an object-local `(object_id,atom_id)` address through a reviewed compatibility crosswalk without rewriting the frozen S1 contract.

### 6.4 Multiplicity and functional predicates

Use four cardinality policies:

- `MULTIVALUED`: several different objects/values may be true in the same declared scope;
- `FUNCTIONAL_IN_SCOPE`: at most one value **for a precisely specified time, method, basis, jurisdiction, or other scope**;
- `EXCLUSIVE_IN_SCOPE`: a closed, reviewed set of mutually exclusive categories under an explicit classification policy;
- `UNKNOWN`: default for unreviewed predicates; **never assume functional**.

Examples:

| Situation | Required behavior |
|---|---|
| A person authored Book A; later another source says the person authored Book B | **Two atoms**, no supersession |
| The tower's height was reported differently in 1900 and 2026 | Two scope-specific atoms; link as historical measurements, not automatic contradiction |
| Two sources give different heights for the same time and method | Keep both, mark possible conflict; check rounding/precision |
| An organization has two simultaneous offices | Multivalued unless “sole legal registered seat” is the registered predicate and scope |
| Source version corrects a typographical date | Preserve historical SAS/CIN/SPP and add a specific correction/evidence-history link |
| Source asserts “was not the author” | Separate negated proposition; cannot overwrite the positive one by fingerprint |
| A claim is false according to newer evidence | Preserve the claim's existence and historical support; update world-warrant assessment and link to counterevidence |

**Multiplicity and attestation after decomposition (R2).** A normalized proposition, its event instance, an assertion act and an independent evidential origin are distinct. Roles from two event tokens may share identical local values while their valid joint tuples differ; retain a common instance key or an equivalent n-ary structure. Count event instances, assertions, distinct origins or proofs only after choosing the unit. Do not equate joined row count with event count. A source union and current event count cannot recover the distribution of support after a source is withdrawn. Retain support-to-instance bindings when that update is an admissible observation; losing all support changes evidential eligibility, not the world's past.

### 6.5 Different meanings of “update”

Do not overload `TEMPORAL_UPDATE` in new semantics. Distinguish:

- `SOURCE_VERSION_REVISES`: the author/publisher changed its document;
- `INTERPRETATION_CORRECTS`: a prior extraction or normalization was wrong;
- `WORLD_STATE_TRANSITION`: the world changed (old and new facts may both be true at their valid times);
- `MEASUREMENT_REPLACED` / `MORE_PRECISE_MEASUREMENT`: measurements differ in method/accuracy;
- `EPISTEMIC_ASSESSMENT_CHANGED`: confidence, admission, or independent corroboration changed;
- `PREDICATE_MIGRATION`: registry interpretation or canonicalization policy was revised;
- `SAME_MEANING_REVIEWED`: two representations were demonstrated equivalent under a specified policy;
- `CONTRADICTION`: conflict on truth conditions, possibly restricted to a particular context.

Existing `TEMPORAL_UPDATE` and `CONTRADICTION` remain recorded as **historically implemented S1 kinds**. New finer-grained labels are **candidate logical relationships**, not existing SQL enums. Migration must retain the original label and rationale, never rewrite evidence silently.

### 6.6 Source and fact changes must be reversible

A normalized atom's semantic payload is immutable. A correction creates another atom or a new policy-qualified interpretation and links the previous identity. A decision (e.g., review → admitted) can change in a separate, append-only assessment log without changing the proposition. The current best knowledge view is computed from these records and policy, not by deleting dissenting or superseded sources.

### 6.7 Two levels of “same”

- **Exact semantic equality** under a policy is eligible for deduplication and shared `atom_id`.
- **Equivalent or compatible enough for a task** is a contextual relation, not automatically deduplication. For example, “about 330 m” and “330 m” may both be useful in a short article, but they are **not identical claims**.

Use `equivalence_confidence`, human/policy rationale and original payloads for proposed synonymy, but do not let an embedding similarity score assign `SAME_MEANING_REVIEWED` automatically.

---

## 7. Semantic operators and minimum machine checks

### 7.1 Polarity and negation scope

Canonical `polarity`: `POSITIVE`, `NEGATIVE`, `UNSPECIFIED`. If the source negates only a component, represent a scoped `NOT` node around that component instead of negating the entire statement. Treat the old V5.4-C values (`affirmed`, `negated`) and S1 `pos` as **input encodings** whose mapping must be checked; do not change historical source data to match a display enum.

**Minimum validation:** field value must be a defined enum; negation target/path exists; if source text and predicate lexical naming imply opposite polarities, hold for review; a negative claim may never normalize into the positive version; `NOT (A AND B)` and `(NOT A) AND B` produce different semantic fingerprints. A valid enum alone **does not** prove that the LLM read the source correctly.

### 7.2 Modality (truth commitment versus language surface)

Preserve a typed core `ASSERTED`, `POSSIBLE`, `NECESSARY`, `PROBABLE`, `ALLEGED`, `REPORTED`, `HYPOTHETICAL`, `DEONTIC_REQUIRED`, `DEONTIC_ALLOWED`, `DEONTIC_FORBIDDEN`, `PREDICTED`, `UNKNOWN`, with `surface_text`, agent where relevant and scope. These are **candidates to review**, not universal truth degrees or an ontology of epistemology. Do not collapse `may`, `might`, and statistical probability into one numeric confidence. Do not use `conditional` modality as a substitute for a structured antecedent/consequent.

**Minimum validation:** enum known or unresolved, source surface preserved, modality scope path exists, modal claim not silently upgraded to factual assertion, source/LLM confidence kept on separate axes. If the existing pipeline hardcodes `asserted` when the source clearly says `may`, block promotion rather than hide the mismatch.

### 7.3 Attribution and claim-about-claim

An attributed belief/report is a proposition **about a person's or source's speech/thought**, whose content refers to another expression. Two forms may coexist:

```text
E1: P = “The artifact existed in 1600.”  [EXPRESSION_ONLY; not asserted as a world fact]
A1: researcher R — BELIEVES → P, at date T, supported by source S
```

Alternatively a supported `EVENT` can represent the researcher's publication/report. Canonicalization must not drop R, T, the reporting mode, or the nested content role.

**Minimum validation:** attributed actor or explicitly unresolved actor, mode, content pointer, time and source anchoring; attribution scope must not be emptied; nested content does not automatically inherit admission or warrant from the attribution. **A source's narrator is not necessarily the speaker of every quotation.**

**Context-qualified substitution (R2, H1).** Same referent, same proposition in a declared comparison, same designation available to an agent, and permission to substitute in a quotation or attitude are different judgments. For indirect reports distinguish referential (de re) from designation-sensitive (de dicto) readings when material; preserve `UNKNOWN` rather than inferring the agent's awareness from the observer's knowledge. A literal quotation is not a freely replaceable paraphrase. Multiple ambiguous CIN decisions may be correlated: store/recover their joint admissible readings or constraints, not a Cartesian product of local candidates. No new CIN field or form follows.

### 7.4 Conditions, rules and quantifiers

`CONDITIONAL` requires antecedent and consequent expression nodes, nonempty and distinguished. It must also record conditional force and scope. A rule of law, logical implication, statistical regularity and causal rule are different even when phrased “if...then”.

`COMPOUND` and quantified claims use an explicit operator tree with bound variables, domain/restriction and scope. `SOME X` is not `ALL X`; `NOT ALL X` is not `ALL NOT X`; an unspecified quantifier must remain unspecified. Existential import must not be silently introduced for an uncertain or fictional class.

**Minimum validation:** nonempty antecedent/consequent, acyclic expression graph, valid operand references and roles, quantifier binding, stable scope, no admission propagation from conditional or disjunction to child components.

**Binding and occurrence interpretation (R2, H2).** The proposed semantic contract must distinguish the binder, its body and the dependent occurrences, and keep capture-free substitution. A root address plus typed role path is sufficient for an occurrence in a pinned expression version in the tested fragment; editing requires validated remapping or explicit failure. Evaluation of a reused node depends on the lexical environment, and on world, version, context and policy where they affect the answer; a node-only cache is not generally sound. Do not turn a nested proposition into an asserted root. R2's finite oracle found 296 capture errors and 584 node-only cache errors in 1,568 cases; environment-aware readings were exact on that domain. No requirement for a new global persistent occurrence ID follows.

### 7.5 Temporal fidelity

**Minimum validation:** each date/time has a target (`validity_of`, `event_occurrence`, `statement_time`, `source_publication`, `observation_time`), calendar/precision if known, interval start/end ordering, timezone/epoch when relevant, and explicit `UNKNOWN` if missing. Time-binding resolution must not assign a date attached to one subject to a different subject. Time of assertion is **not** time of the asserted event.

A source that identifies who held property in 1980 does not establish who held it at any other time. Source versions and database transaction timestamps do not supply valid time by default.

### 7.6 Quantities, measurements and comparisons

**Minimum validation:** numeric parse with units/dimension when supplied, no invented precision, permitted unit conversions only within compatible dimensions, boundary inclusivity, uncertainty/approximation preserved, correct comparator direction and reference metric. `UNPARSED_NUMBER` or unparsed scientific expressions, preserve the source surface and hold normalization rather than guess.

A comparison needs two targets, a metric, a comparator (`LESS_THAN`, `GREATER_THAN`, `EQUAL_WITHIN_TOLERANCE`, etc.), and a basis/time if relevant. Reversing direction changes the relation.

### 7.7 Referential integrity and roles

**Minimum validation:** every resolved entity/event/expression reference exists; types match the predicate's role signature; required roles are present; cardinality holds; agents and patients are not silently reversed; ambiguous pronouns remain unresolved; relations between two secondary entities are not attached to the article's main subject by fallback. Where the predicate alone does not determine the function, distinguish functions such as examiner, examined object and instrument. A plausible type, name or co-mention does not fix a role or transfer a shared qualification. Preserve each quantity and operand with its participant, property, context, unit and quantitative status. Check unit applicability where the kind is established; absence of a kind leaves applicability unchecked, not verified.

### 7.8 Evidence, rights and source traceability

**Compact source locator and reverse document-vector design candidate:** store textual citations in an object atom as `evidence: [[source_id INT, start INT, end INT], ...]`. The `source_id` is a globally numbered **immutable canonical text representation**, not a mutable article URL or a logical document whose text can be edited. Offsets are zero-based **UTF-8 byte positions**, start-inclusive/end-exclusive, measured against that frozen text; an updated source is assigned a new `source_id`. Resolve each `source_id` to its logical `document_id`; the **document stores reverse vectors to distinct related `object_id` values**, not to individual atoms. `MENTIONS` and `PROVIDES_EVIDENCE` must be distinguished, and their reverse links maintained or repaired after revisions. Full source/version metadata, checksums, original mappings, permissions and SAS/CIN/SPP support status remain in the source registry/attestation chain.

**Minimum validation:** the referenced source version exists, the text/byte span is exact and digest-verified under its encoding/normalization policy, the claim's contextual support is reviewed, and publishing the evidence respects rights. A quote occurring in a source does **not** prove it entails a broader claim.

### 7.9 Validation tiers and stop/go behavior

| Tier | Question | Failure route |
|---|---|---|
| V0 Structural | Valid record structure? | `REJECT_OR_REPAIR_STRUCTURE` |
| V1 References | Referents and typed argument roles valid? | `UNRESOLVED_REFERENT_OR_ROLE` |
| V2 Semantic fidelity | Polarity, modal, temporal, quantity, scope, attribution preserved? | `REVIEW_REQUIRED`, preserve source |
| V3 Normalization | Safe predicate mapping and equivalence? | `UNRESOLVED_PREDICATE`, no auto-merge |
| V4 Source support | Does source context entail this reading? | `NOT_ESTABLISHED` / `REVIEW` |
| V5 Admission | Eligible for this knowledge operation? | `WITHHELD` / `BLOCKED_STRUCTURAL` |
| V6 World warrant | Adequate evidence as knowledge of the world? | Separate, independent assessment |
| V7 Presentation | Faithful, usable, appropriately qualified output? | Exclude/qualify with reason |

These are **proposed responsibilities**, not claims of existing validators or a demand for seven LLM calls. Hard mismatches cause a hold; no automatic repair may invent a missing actor, measurement, source or condition.

---

## 8. Link systems: six noninterchangeable networks

### 8.1 Domain/entity relations

`located_in`, `authored_by`, `parent_of`, `causes`, `precedes` etc. are world-facing **propositional claims**. A graph edge can display a claim; drawing an edge does not make a fact. Every derived graph edge must resolve back to semantic meaning and evidence.

### 8.2 Atom–atom and proposition–proposition links

| Candidate kind | Meaning and caveat |
|---|---|
| `CONTRADICTS` | Conflict within defined shared scope; not merely different wording |
| `SUPPORTS_ARGUMENT` | P is offered as a premise/evidence for Q; not automatic logical entailment |
| `ENTAILS` | Reviewed or proven implication under stated logic and assumptions |
| `REQUIRES_PREMISE` | Interpreting Q depends on P, including context outside cited span |
| `QUALIFIES` | P restricts, limits or contextualizes Q |
| `EXPLAINS` | P is part of an explanation of Q, with justification |
| `DERIVED_FROM` | Q computed from premises, method/version recorded |
| `SAME_MEANING_REVIEWED` | Proven equivalence under a declared policy |
| `POSSIBLE_EQUIVALENT` | Search candidate, *not* dedup |
| `INTERPRETATION_OF` | One interpretation of source/text/claim |
| `WORLD_STATE_TRANSITION` | Earlier and later world states, with time/mechanism |
| `SOURCE_VERSION_REVISES` | New source version changes a source statement |
| `INTERPRETATION_CORRECTS` | A former reading is repaired |
| `BROADER_THAN` / `NARROWER_THAN` | Semantic generality under a reviewed rule |
| `COREFERS_TO` | Reviewed referent identity, not lexical similarity |
| `CONTEXTUAL_RELATED` | Topical connection only; no factual entailment |

Only `TEMPORAL_UPDATE` and `CONTRADICTION` are reported by R1 as implemented `proposition_relation` kinds in the examined S1 path. Other kinds above are **proposed**. A causal link between real-world events must itself be a supported proposition or a projection of one; bare link metadata cannot be promoted to evidence.

### 8.3 Source/evidence links

`DOC → VER → SEG/representation → SAS → CIN → SPP`, with a separate support/stance decision, and origin/dependence axes. These are attestation records, not causal/spatial relations. Two supports from copied articles need not be two independent confirmations.

### 8.4 Object–atom relevance links

The object BLOB contains its own atoms; references to other objects or atoms are explicit typed arguments or vectors. A derived index/view may record why a remote atom is relevant to a page, but it is not an authoritative `object_atom` table or separate world evidence.

### 8.5 Molecule and narrative links

`GROUPS_WITH`, `IS_BACKGROUND_FOR`, `PRESENTED_BEFORE`, `ILLUSTRATES`, `CONTRASTED_WITH` may be computed **inside one template-based assembly**. They do not impose permanent global exposition order. Original source sequence is stored as an attribute of the *source's composition*, not of the normalized knowledge atom.

### 8.6 Reference, navigation and identity links

Source URI, archive URL, external identifier, entity redirect, reviewed alias and cross-system identity mapping are distinct. In particular:

- a URL is not an immutable source version;
- a quote anchor does not guarantee entailment;
- an alias does not prove two entities identical;
- nearby embeddings do not prove proposition equivalence;
- atoms mentioning the same entity do not automatically contradict or support each other.

### 8.7 Link record policy

A candidate link requires typed endpoint kinds and IDs, `kind`, semantic direction, source or derived rationale, scope/time, status, provenance, review history and supersession policy. For n-ary derivations, store the *set of premises* separately rather than pretending one binary link contains the full proof.

---
**Grouped grounds and activity provenance (R2, H3).** A flat set of premise edges is not a complete inference contract. Keep each application and its jointly required input roles, alternative sufficient applications, resulting expression, declared theory/scope and, if asserting historical derivation, the actual method/run and its inputs. Multiple paths through one origin are not independent witnesses. For finite positive acyclic ground rules, grouped applications, provenance-polynomial Boolean evaluation and minimal sufficient sets agree under withdrawal in the R2 experiment; the minimal sets cannot recover proof multiplicity or a particular historical method. Nonmonotonic challenges and incompatible assumptions require a separate acceptance policy. A missing log is unknown, not proof that no method was used. Reuse typed structure if independently recoverable; no V-ID or storage migration follows.

## 9. Vectors, projections, coordinates and retrieval

Here **semantic vector** means a typed relation with explicit endpoint roles and orientation, even if its type is symmetric. A converse is used only as specified by the relation type or as a traversal view, never as independent warrant. Keep this meaning separate from numeric and presentation uses of *vector*.

| Family | Required metadata | Uses | Must not be used for |
|---|---|---|---|
| Spatial coordinate or physical vector | CRS, body, datum, epoch, units and axes | Noo Atlas positions, distances, directions | Establishing truth or semantic identity |
| Temporal coordinate/interval | Calendar/time scale, event or validity role, precision | Timeline, historical changes | Inferring causality from precedence |
| Semantic vector (typed edge) | Relation type, exact endpoints, roles, orientation, scope and grounding | Graph traversal, explanation | Geometric motion or embedding identity |
| Semantic embedding | Model, revision, dimension, input normalization, locale | Similarity search, candidate discovery | Automatic identity, entailment, truth |
| Graph/layout vector | Layout algorithm and viewport/frame | Noo-View graph, radial and sphere layouts | A durable characteristic of knowledge |
| MPOV projection | Viewpoint policy, selection and attribution | Different Soviet/US/historical/cultural projections | Turning perspectives into competing unqualified facts |
| Evidence/status feature vector | Named independent decisions/axes | Review prioritization and audit displays | One authoritative universal truth score |
| Change representation | Difference between two scoped claims | Historical comparison, revision review | Unqualified supersession |

### 9.1 Embeddings are optional derived indexes

If desired, persist derived embeddings separately, keyed by `(object_id, local_atom_id, embedding_model_id, model_revision, input_policy, input_hash, locale)`, including dimension, creation time and rebuild state. The choice of an ANN index/extension belongs to implementation, not atom semantics. Changing embedding models must not change object-local atom addresses. A near-perfect embedding similarity is a **candidate** for inspection, not permission to merge a negated or attributed statement with an affirmative fact.

### 9.2 Geographic and planetary frames

A `GEO_POINT`/`GEO_GEOMETRY` is potentially **content**, not merely a view. Distinguish Earth and other planetary bodies, East/West longitude, planetocentric/planetographic latitude, epoch, ellipsoid/datum, coordinate conventions and observation accuracy. Browser/Android atlas projection coordinates are secondary render products and must carry their transformation settings.

### 9.3 MPOV and visual layouts

Perspective changes *selection, explanation and display*. It does not mutate an atom's content or silently assign equal credibility to every view. A presentation should record its source snapshot, perspective policy, template and included/held atom IDs; evidence-dependent disagreement remains visible.

---

## 10. Factory → SAS/CIN/SPP: proposed observation-preserving adapter

**Adapter scope:** SAS is the source assertion, anchored by the native `ass` record, CIN its contextual interpretation, and SPP a normalized proposition under a declared policy. They are distinct semantic roles, not an atom's formal identity or a universal encoding. “Lossless” here means recoverable for declared observations, including provenance and consumer-visible projections, not general reversibility or a working adapter.

An exact SAS anchor certifies the named occurrence in its pinned representation, not uninspected original markup or a CIN's meaning. Keep exact retained bytes, extraction/normalization, interpretation and formal lowering on separate lineage steps. A correction to an extraction cannot rewrite an old source version or displace its exact support pin. Multiple originals may support one SPP without merging source occurrences or author/rights. An authorized rendered literal does not replace the SAS/CIN/support graph or supply an otherwise missing formal interpretation.

### 10.1 Preserve the three implementation lines

R1 distinguishes (A) Factory V5.x extraction/assembly, (B) S1/INT-03/INT-04 persistence, and (C) S4 output roundtrip. There is **no demonstrated production bridge** that converts arbitrary Factory records into fully verified S1 propositions. The adapter below is a **design decision** for future integration, not a claim that it runs.

### 10.2 Staged transformation — do not force one output schema into the LLM

1. **Capture original:** immutable DOC/VER, exact bytes or retrieval rights/metadata, source identity/version and representation normalization policy. Keep the original independent of atomization.
2. **Run existing Factory unchanged initially:** preserve its RAW response, locked strategy, source segment IDs, all `template_data`, `graph_edges`, `unmapped_claims`, validity, narrative, confidence and evidence. Preserve unsuccessful/quarantined claims too.
3. **Anchor SAS deterministically:** map each quoted segment to verified byte spans in the selected exact VER representation. Disambiguate multiple identical quotes by prefix/suffix/segment. If offset mapping is uncertain, hold; do not mint a false `quote_digest`.
4. **Build candidate CIN:** represent the source's contextualized meaning using a typed semantic interpretation *or an explicit unresolved state*. Include source actor, negation, modality, quantifier, temporal bindings, qualifiers and roles where found. Do not hardcode `asserted` or `attribution=None` when this falsifies the source.
5. **Predicate/role resolution:** map to candidate registry, resolve entities/events conservatively, preserve original surface strings and confidence of resolution separately from world warrant.
6. **Validate semantic fidelity:** compare candidate CIN to original SAS context, not only the quoted span. Perform structural, temporal, role, modality, negation and quantitative checks. Require an actual entailment/support decision; literal quote matching is insufficient.
7. **Normalize a candidate SPP:** only if all meaning-bearing distinctions can be represented or a documented, non-distorting compatibility encoding is available. If the existing frozen S1 schema cannot carry a necessary distinction, **keep candidate CIN + raw record held** rather than flattening it and calling it admitted SPP.
8. **Allocate object-local address:** select the object that will store the atom and assign its next unused local atom ID. Preserve mappings from legacy SPP/CIN identifiers and approved semantic equivalents without creating a global atom row or reusing a foreign object's local ID.
9. **Attach support/evidence:** connect proposition to the exact SAS/CIN/VER chain with `SUPPORTS`, `CONTRADICTS` or `REPORTS` and independent entailment/origin assessments. Additional sources add attestations, not duplicate world facts or fake independence.
10. **Link objects and publish:** write the local atom into the object BLOB, maintain typed reciprocal cross-object vectors where justified, and bind the presented result to a permitted source/evidence path. Roundtrip-check the generated text.

The adapter should be deterministic where practical **after extraction**. A safe alternative to expensive record-by-record structured extraction is post-processing with explicit holds and targeted review, informed by V5.4-C's weaker measured results. This avoids assuming that more fields in an LLM output automatically mean better preservation. The converter and its normalization adapter must support a good initial atomic population and a recoverable correction path, but must not define the expressive limit of the persistent model. A contributor may provide the same typed candidate by an authored or edited route. An exact normalization must preserve already available meaning; when a value cannot be normalized without semantic loss, retain its original qualified representation and evidence in the proper standing rather than silently deleting it or inventing a substitute. Retention for editing does not authorize an otherwise withheld assertion for operational use.

### 10.3 Crosswalk from Factory containers

| Factory container | Proposed mapping | Mandatory preservation |
|---|---|---|
| `template_data` | `ATTRIBUTE` candidate; optionally relation/event if a slot requires it | Original template, `attribute_code`, typed value, narrative, validity and evidence |
| `graph_edges` | `RELATION` or `EVENT` candidate with explicit argument roles | Both endpoints, direction, original relation name, evidence and any secondary status |
| `unmapped_claims` | **Held structured-candidate queue**, not a semantic type | Exact description, evidence, segment, prior route and any recoverable endpoints |
| `strategy_issues` | Issue/review record; usually not a factual atom | Explanation, source segment and reviewer/agent provenance |
| V5.4-C `SEMANTIC_ENV` | **Research comparison/possible helper only** | Do not silently adopt the rejected per-record mandatory envelope |
| `extraction_confidence` | Extraction-quality assessment only | Never reinterpret as confidence that the claim is true |
| `disputed_in_source` | Source-specific disagreement marker | Do not overwrite with world contradiction until proven |
| `validity` | Candidate valid-time binding | Do not confuse claim validity with source publication or event time |

The source-relative `template`/`parameter` can guide retrieval and assembly, but is **not** the canonical predicate or a global atom identity. A `graph_edges` record between two secondary entities must not be irrecoverably demoted: keep its raw endpoints and relation for review even if the current Factory routes it through `unmapped_claims`.

### 10.4 Bridging without falsifying frozen S1 requirements

The examined S1 store requires CIN semantic keys `{subject,predicate,object,time,modality,qualifiers,polarity}` and at least one link to a SAS anchor. The S2.1 path reportedly hardcodes `modality='asserted'` and `attribution=None`, and the frozen SPP core lacks an attribution field. These limitations are **not** a reason to manufacture a positive, unattributed statement out of a hedged, attributed source sentence.

A valid transition design may attach an **additional versioned adjunct** describing the exact missing scope while storing a non-distorting compatible core; but only after proving that readers, identities, admission policies and roundtrip checks always consult the adjunct. If that cannot be guaranteed, hold the record at the CIN/candidate stage. An approved schema evolution should be driven by demonstrated counterexamples and regression results, **not** by a paper model alone.

### 10.5 Source independence and verification

A different API key is a different billpayer, not necessarily a different model, underlying training source, prompt, retrieval chain or original observation. Repeated extraction of the same page improves confidence in *reading consistency*, not independence of *world evidence*. Preserve at least `origin_family`, `derived_from`, `copy/syndication` and `independence_status`, with `UNKNOWN` as default when lineage cannot be established.

### 10.6 No semantic promotion by string similarity

To merge Factory `constructed_by` and `built_by`, the resolver must show their predicate signatures, roles, time/agency and attribution agree. If one is narrower, weaker or contains different assumptions, keep two propositions and possibly a candidate relation. Similarity scores, a common topic or a word-level paraphrase are insufficient.

---
## 11. Physical storage proposal: object BLOBs, not atom rows

The physical proposal is one compressed JSON BLOB per object, with its properties, local atom records and explicit vectors. No per-atom SQL table, global `BIGINT` identifier or compulsory per-atom SHA-256 is part of this proposal. Verify the actual object table and codec before any implementation change.

### 11.1 Compact relational envelope (design sketch only)

```sql
-- ILLUSTRATIVE ONLY; NOT A MIGRATION OR A CLAIM ABOUT EXISTING TABLE NAMES.
CREATE TABLE object_blob_example (
    object_id INTEGER PRIMARY KEY,
    revision BIGINT NOT NULL DEFAULT 1,
    state TEXT NOT NULL DEFAULT 'ACTIVE',
    compressed_json BYTEA NOT NULL
);
```

The JSON within each BLOB contains `object_properties`, keyed local atoms, and local/cross-object `vectors`. Example addresses are `(100,7)` and `(200,12)`. The revision protects multi-user edits to a whole-object BLOB; it does not identify individual atoms. Field names, actual codec, and historic revision format require code inspection.

### 11.2 Reciprocal link updates

A logical edge between `(100,7)` and `(200,12)` is represented twice: `CAUSE_TO` at the first endpoint, `CAUSED_BY` at the second, with a shared compact edge correlation token. Its direction, endpoint roles, evidence, scope and acceptance state are interpreted through one versioned registry. Neither half is counted as extra evidence. On creation, revision changes and deletion, record link intent to durable history and validate both sides.

An atomic multi-object transaction is desirable where supported, but incomplete operations can be reconstructed from **sufficient** operation history by a reconciliation process. If history is unavailable or ambiguous, mark the link unresolved rather than invent a missing inverse. When an atom is retired, its local ID cannot be reused; preserve a tombstone or safe historical resolver where permitted.

### 11.3 Optional **derived** read indexes (not canonical atoms)

If object-BLOB scans become too expensive, use **rebuildable** indexes of cross-object vector endpoints, predicate/time summaries, source refs, or embeddings. They may contain composite atom addresses; they must not become a second independently editable repository of knowledge. Index design is a performance question to answer with measurements.

### 11.4 Distributed submission and SPP compatibility

A worker may submit a temporary ID for an extracted candidate. The accepted atom receives a **local** ID in the JSON of the object that stores it. Store a versioned mapping between the submitted candidate, SAS/CIN/SPP records (as applicable), and `(object_id,local_atom_id)`. Different source runs may add attestations; their agreement is not independent world verification. Historical S1 IDs for source assertions and propositions remain readable; using SAS in the documentation does not imply a runtime migration.

The [composite-address model](#3-object-contained-atoms-and-globally-resolvable-composite-addresses) describes consistency and recovery; the [link policy](#87-link-record-policy) describes type and grounding.

---

## 12. Fully worked synthetic examples

All examples in this section are **invented to demonstrate structure**. They are not factual assertions, source citations, real database IDs or successful experimental outputs. A real normalized atom would additionally require source/evidence or derivation lineage, admission decisions and an approved canonicalization policy.

### 12.1 One local atom referenced from another object

```yaml
containing_object_id: 100     # Eiffel Tower's BLOB, synthetic
local_atom_id: 7             # address (100,7), not a global BIGINT
form: RELATION
predicate_id: geo.located_in
arguments:
  - {role: located_entity, kind: ENTITY_REF, ref: object:100}
  - {role: container, kind: ENTITY_REF, ref: object:200}
polarity: POSITIVE
modality: ASSERTED
valid_time: UNKNOWN
normalization_status: CANDIDATE
remote_reference:
  from_object: 200
  to_atom: [100, 7]
  purpose: reference_to_tower_location
```

The Champ de Mars object can navigate to `(100,7)` without copying this claim or borrowing its local atom ID. An explicit atom-to-atom vector to a *particular* Champ de Mars atom, if justified, must be reciprocal and catalogued; a simple argument reference to `object:200` is not by itself a two-atom vector.

### 12.2 Two books authored by one person — no replacement

```yaml
containing_object_id: 300
atom_id: 1
form: RELATION
predicate_id: works.authored_by
arguments: [{role: work, ref: work:A}, {role: author, ref: person:K}]

containing_object_id_2: 300
atom_id_2: 2
form_2: RELATION
predicate_id_2: works.authored_by
arguments_2: [{role: work, ref: work:B}, {role: author, ref: person:K}]

relationship: BOTH_STORED  # no automatic TEMPORAL_UPDATE
```

Matching the same author and predicate does not make the second work an amendment to the first.

### 12.3 Conflicting claims about title to land

```yaml
positive_atom:
  form: RELATION
  predicate_id: organization.owns
  arguments: [{role: title_holder, ref: org:A}, {role: property, ref: plot:X}]
  polarity: POSITIVE
  valid_time: {kind: POINT, value: "1980"}
negative_atom:
  form: RELATION
  predicate_id: organization.owns
  arguments: [{role: title_holder, ref: org:A}, {role: property, ref: plot:X}]
  polarity: NEGATIVE
  valid_time: {kind: POINT, value: "1980"}
relation_candidate: CONTRADICTS  # verify that both claims use the same meaning of title
```

Keep the claims separate. Treat them as contradictory only if they use comparable legal definitions and apply at the same time and in the same jurisdiction.

### 12.4 Attributed hypothesis, not an established event

```yaml
content_expression:
  expression_ref: local:E1
  form: EVENT
  predicate_id: event.occurs_at
  argument_status: HYPOTHETICAL
  event_ref: unresolved:event:future
  modality: POSSIBLE

claim_atom:
  form: RELATION
  predicate_id: epistemic.hypothesized_by
  arguments:
    - {role: content, kind: PROPOSITION_REF, ref: local:E1}
    - {role: proposer, kind: ENTITY_REF, ref: scholar:R}
  statement_time: {kind: YEAR, value: "2024"}
  source_stance: REPORTS

forbidden_normalization: "The future event happened."
```

### 12.5 Conditional normative statement

```yaml
form: CONDITIONAL
operator: IF_THEN
conditional_force: NORMATIVE_RULE
antecedent:
  form: RELATION
  predicate_id: core.has_status
  args: [permit:status:issued]
  assertion_role: ANTECEDENT_ONLY
consequent:
  form: RELATION
  predicate_id: core.has_status
  args: [construction:status:permitted]
  modality: DEONTIC_ALLOWED
  assertion_role: CONSEQUENT_ONLY
source_entailment_status: NOT_ASSESSED
```

Neither “permit was issued” nor “construction started” follows from this statement. The example is intentionally schematic, not a production grammar.

### 12.6 Scientific measurement and incompatible precision

```yaml
first_claim:
  form: ATTRIBUTE
  predicate_id: measure.has_height
  value: {kind: QUANTITY, magnitude: "330", unit: m,
          precision_kind: APPROXIMATE}
second_claim:
  form: ATTRIBUTE
  predicate_id: measure.has_height
  value: {kind: QUANTITY, magnitude: "330.0", unit: m,
          precision_kind: EXACT}
relation: POSSIBLY_COMPATIBLE_NOT_IDENTICAL
```

Do not deduplicate these without checking method, uncertainty, source, validity time and measurement basis.

### 12.7 An event with participants, not a misdirected edge

```yaml
form: EVENT
event_ref: local:event:construction-1
event_type: construction
participants:
  - {role: agent, kind: ENTITY_REF, ref: organization:builder}
  - {role: patient, kind: ENTITY_REF, ref: artifact:bridge}
  - {role: location, kind: ENTITY_REF, ref: place:city}
event_time: {start: "1887", end: "1889", precision: year}
polarity: POSITIVE
```

This can generate a binary view `builder built bridge` only if the event roles and time remain bound to the same occurrence.

### 12.8 A source says something false

```text
Source version V contains claim P, at exact span SAS#17.
CIN#33 says the source reports P.
SPP#52 represents the meaning of P.
Support has stance=REPORTS or CONTRADICTS as appropriate.
World-warrant assessment remains NOT_ESTABLISHED.
The source occurrence is valid even if P is false in the world.
```

Do not delete the source assertion or automatically mark P as true merely because SAS/CIN/SPP exist and have valid IDs.

---
## 13. Negative controls and adversarial design cases

These are **required future design checks**, not records of completed test execution. R1 reports partial execution/coverage of some NC01–NC12 and no direct coverage for several. The proposal extends that list so later review can remove, combine or amend cases. Each case is a semantic invariant that an eventual implementation must preserve.

| ID | Trap | Required model behavior |
|---|---|---|
| NC01 | “Did not own” → “owned” | Polarity and negation scope preserved; separate fingerprints |
| NC02 | “Might have happened” → “happened” | Modality preserved; hypothetical content not admitted as occurrence |
| NC03 | “Researcher believed P” → P accepted as world fact | Actor/content distinction; attributed proposition only |
| NC04 | “Owned in 1980” → “owns always” | Valid-time target and precision preserved |
| NC05 | “If P then Q” → Q occurred | Conditional operand role; no assertion propagation |
| NC06 | Builder and building swapped | Typed argument roles/direction |
| NC07 | “After P, Q” → P caused Q | Distinguish `precedes` and `causes` |
| NC08 | Similar predicate names combined without review | Predicate registry equivalence gate |
| NC09 | Ambiguous “she” assigned to one person | Unresolved referent preserved |
| NC10 | A source reports P → P accepted as true | Source support vs world warrant separation |
| NC11 | “Approximately 330 m” → exactly 330, no unit | Quantity dimension, unit and approximation |
| NC12 | Secondary–secondary relation lost | Preserve raw endpoints/evidence; no article-subject reassignment |
| NC13 | Same person authored two books → one book replaces other | Multivalued predicate and full argument identity |
| NC14 | Two distinct source URLs copied from one origin → independent | Source-family lineage and independent-origin assessment |
| NC15 | Two API keys produce same extracted claim → two confirmations | Computational repetition ≠ independent observation |
| NC16 | “Not (A and B)” → “Not A and B” | Explicit operator tree and scope |
| NC17 | “Some X are Y” → “All X are Y” | Quantifier and domain binding |
| NC18 | Same height reported for different years → one timeless measurement | Valid time and method as identity scope |
| NC19 | Source publication date copied into event date | Distinguish source time, event time and statement time |
| NC20 | “Before” relation reversed as “after” without swapping roles | Direction and declared inverse rules |
| NC21 | `authored` and `translated` treated as aliases | Predicate non-equivalence and work/edition identity |
| NC22 | Cross-object reference is treated as a new world fact | A vector/reference does not create an independent proposition or source attestation |
| NC23 | Unresolved pronoun becomes a globally deduplicated entity | No global canonical merge for unresolved referents |
| NC24 | Two almost identical embeddings merged as same proposition | Similarity search not an identity proof |
| NC25 | Quoted false statement dropped as “invalid knowledge” | Source assertion preserved; world-warrant axis separate |
| NC26 | Old source revised, prior quote/version erased | Immutable source versions and historical SAS/CIN |
| NC27 | Local `(object_id,atom_id)` reused for different meaning after correction | Immutable address semantics; new local ID and correction/history link |
| NC28 | A presentation template becomes an intrinsic atom rank | Rank and sequence remain contextual |
| NC29 | A Mars coordinate interpreted under Earth CRS | Body/CRS/epoch invariants |
| NC30 | Derived numerical result asserted without its operands/method | Derivation lineage required; no independent attestation fabricated |
| NC31 | Two values conflict only because different units were not converted | Dimension-aware comparisons before contradiction |
| NC32 | “Not all” becomes “none” | Quantifier-negation scope |
| NC33 | Different assertion time and observation time collapsed | Distinct temporal binding targets |
| NC34 | Predicted event becomes actual event after date passes | Prediction status persists until actual evidence exists |
| NC35 | A whole book's prose reconstructed as purported verbatim original | Original version and narrative form remain independently preserved |
| NC36 | A confidential source quoted through public atom page | Rights/access gate for each evidence path |

For each eventual case record: case ID, source text (real or explicitly synthetic), intended source meaning, tempting wrong normalization, expected hold/accept behavior, affected field/link, existing protection, test implementation path, observed run result, reviewer and limitations. **Do not assign PASS/FAIL to a merely designed example.**

### 13.1 Coverage must distinguish different kinds of PASS

The existence of a schema check for an endpoint does not prove semantic agent/patient role correctness. An R1 report that a routing test passes says the routing is implemented, **not** that all relations survive as normalized knowledge. A quoted span can be byte-correct while a claim about its broader meaning is unsupported. Each control must specify precisely what it measures.

---

## 14. How to use atoms, molecules and article templates together

### 14.1 Retrieve, do not impose an intrinsic reading order

[Intrinsic molecules](KNOWLEDGE_MOLECULES_AND_COMPOSITION_MODEL.md#intrinsic-organization-and-task-relative-composition) may arise from knowledge links and eligible operations. A template selects atoms, exact uses and, when helpful, whole or partial structures, with direct graph access as an independent path. Neither fixed membership nor successful formation is a prerequisite for composition. Selection, presentation and cache materialization do not rewrite meaning or membership.

An atom's content does not inherit the source's exposition order as a universal truth property. Source structure and original literary sequence remain in the source artifact. Argumentative dependencies, event chronology and other context must be represented or referenced when needed to preserve the supported knowledge; they need not be duplicated as independent atoms. A new presentation chooses an ordering only after selecting a viewpoint, audience, template, evidential standard and task.

Knowledge traversal resolves local and cross-object dependencies and eligible links without a presentation task. An article template may then select a construction history, designs or evidence about public reception from those structures and the full graph, ranking and ordering the selected content. Contextual importance does not belong in the canonical `atom` record.

### 14.2 Multiple presentations from one corpus

Example: a cluster of source-grounded atoms about an artifact can generate an encyclopedia description, construction timeline, engineering comparison, history of public perception, or spatial Noo Atlas view. Each requires different grouping and permissible compression. A citation/claim binding must survive all of them. The article writer may vary grammar and order, but not promote speculative, attributed or scope-limited information into unqualified facts.

### 14.3 Why molecules do not require a global atom table

Reproduce an **intrinsic molecule** from exact anchors, graph/revision and link state, and the formation policy. Reproduce a **task selection** with the additional question, template, audience and standing/coverage requirements; the older template-parameterized formula described this second result. Either result may be cached for audit without copying atoms or creating an independent source of warrant.

### 14.4 When a group is more than a simple molecule

Some structures have essential internal identity: event with phases, causal chain, proof with premises, conditional rule, argument with counterargument, original narrative with authorial sequence. Represent them as explicit expressions, event referents and typed links. Do not merely concatenate small attributes into an arbitrary list; that would lose the very dependencies Noopedia needs to preserve.

### 14.5 Retrieval and indexing example (conceptual)

```text
load object 100 BLOB -> decode JSON -> enumerate local atoms
    -> select atoms relevant to question
    -> inspect accepted vectors (edge_ref dedup)
    -> load referenced object BLOBs only as needed
    -> apply scope, evidence, rights and required-context closure
    -> build molecule snapshot from (object_id,local_atom_id,object_revision)
```

Optional derived indexes may accelerate the first two steps. A query or graph traversal does not determine world truth without the separate source/epistemic checks.

---

### 14.6 The separate molecular composition layer

An intrinsic molecule organizes exact knowledge uses and dependencies under a formation policy, not a task purpose. It is not an event referent, a conditional/compound assertion, a new factual proposition or a permanent atom ranking. The historical **purpose-bounded grouping** candidate instead describes selection and coverage: task views carry membership-use reasons, exact evidence paths and optional assembly snapshots. Measure source fidelity separately from fidelity to the material supplied to the renderer; neither a complete input nor a source-correct sentence proves continuity through every stage.

An intrinsic structure may be computed on demand without redefining it for the request. A task view may also be transient. The earlier optional `molecule_id BIGINT`, named recipes, immutable snapshots and separate presentation IDs remain historical persistence proposals, not adopted contracts. An object-to-structure navigation association does not add a fact. **No production molecule table, global molecule identity or general assembler is claimed.**

## 15. Unresolved design and implementation compatibility matrix

These are not unanswered conceptual requests; they are **explicit implementation decisions deferred until this candidate is reviewed against the running code**.

| Area | Adopt in this candidate | Do not silently do |
|---|---|---|
| Logical forms | Three elementary + two composed forms | Five new tables or 20 arbitrary top-level kinds |
| Predicate space | Extensible typed registry, unknowns held | Freeze all possible human predicates now |
| Atom address | `(object_id INT, local_atom_id INT)` inside compressed object JSON | Create a mandatory global atom table or reuse local IDs |
| Object-contained content | One BLOB containing properties, atoms and reciprocal vectors | Duplicate unrelated atoms into other objects |
| Multiple claims | Explicit cardinality/scope | Treat second object/value as correction automatically |
| Factory integration | Staged adapter targeting preservation of declared observations and evidence | Require V5.4-C envelope in production or assume unrestricted losslessness |
| S1 integration | Map SAS, CIN and SPP with versioned crosswalk | Pretend current SPP can carry absent attribution/conditions |
| Semantics | Typed role, scope, numeric/time/attribution checks | Declare JSON validity as semantic fidelity |
| Links | Distinct graph layers and reviewed derived edges | Use `supports`, `part_of`, `causes` interchangeably |
| Vectors | Separate computed embeddings/layout and typed geometry | Treat embedding similarity as proof |
| Molecular assembly | Context-dependent ranking and reproducible groupings | Set a fixed permanent order/importance per atom |
| Publicity | Conceptual specification labeled unimplemented | Promise general TS001 success before execution |

### 15.1 Minimal implementation footprint if approved later

Prefer **an adapter/view over the existing core** and only minimal local-address/vector interoperability machinery. In order of increasing invasiveness:

1. Define semantic normalization and validation **outside** the production extractor, retaining its raw outputs.
2. Version the predicate/role catalog and introduce an explicit unresolved candidate state.
3. Verify the actual compressed object JSON format, local ID allocation, revision history and atom lookup. Add a loss-aware crosswalk from candidate Factory/SAS/CIN/SPP meaning to object-local addresses without replacing old keys.
4. Prototype reciprocal typed vectors, a small inverse-kind registry, revision checks and recovery from history.
5. Add typed temporal/attribution/composite adjuncts **only where a demonstrated information-loss example requires them**.
6. Add optional **derived** cross-object vector indexes and molecule caches only when measured retrieval/assembly costs justify them.

The design supplies destination semantics **without requiring a simultaneous rewrite** of the working Factory, S1 core and article compiler.

---

### 15.2. Comparative research on scope and addressable context

**EXP‑05 native witness, not normative.** The expression-to-native SPP/CIN/SAS join gives body, proof and authoritative standing in a disposable extension. Does not establish universal forms, automatic identity, release safety or a nested stock INSPECT operation. No new form or V-ID.

**EXP‑04 A1 (research witness, not normative):** an exact addressed-expression bridge, with independent scope/mode/polarity, position-preserving refs, versioned basis, and typed refusal on stale or withdrawn targets. No new canonical form or vector was required for the lab cases. A valid target and type do not prove source-licensed binding or a native consumer interface.

LegalRuleML's `Association`/`Context` mechanisms, UMR's document-level graphs and MinIE's semantic annotations are relevant comparisons for the current qualifiers, typed links and expression addresses. First verify that a property or link can address the intended event, condition, consequence, report or reported content without changing its meaning. A generic context edge does not establish a precise proposition binding; equal date values do not establish equal temporal roles. A validator accepting an operator field does not demonstrate identical interpretation by the renderer. Preserve the existing five forms and distinguish design proposals from frozen runtime capabilities.

MINI-04 found limited positive examples for phase and state transition, alongside unresolved operator-scope, observation-time and report-to-content binding questions. No new permanent form, field or relation was justified by that study. MINI-05 subsequently confirmed context-dependent event/state/interval distinctions (M07), with separate extraction and composer attachment errors. M05 produced identical reference composer input for two different report-to-proposition assignments by the same speaker: typed binding remains a scoped gap candidate, not a demonstrated need for a new form or field. Observation attachment and group scope remain unverified. No schema amendment follows from this crosswalk.

## 16. Review gates before adoption (no new tests performed here)

**Evidence boundary through EXP-28.** AM001's frozen reference is unchanged and its validation was bounded. In EXP-26 the baseline covered 33/33 authored obligations from two sources, but the articles did not recover all of them. EXP-27's local realization retained 29/33 versus 27/33 on that pair, with incomplete reconstruction and no isolated grouping effect. EXP-28 varied formalization scope with fixed B1 per source and the same projector and realization procedure per arm. Correct source prose sometimes lacked exact packet support; strict continuity did not improve overall (20/28 at package and 18/28 at article in each arm). A link to a local role or expression can establish addressability without proving lineage, intended binding or entailment. None of these bounded studies establishes a new primitive or general sufficiency.

Noopedia can describe the model now while keeping TS001 **NOT_RUN**. The following are questions for a human/architectural review, not an assertion that any execution has been completed:

- [ ] **R1 provenance:** compare this proposed design against the six R1 reports and relevant frozen source-code contracts; record any change in implementation status.
- [ ] **Atomicity:** decide if the five profiles correctly handle conditional/compound content; identify genuine counterexamples requiring other forms.
- [ ] **Predicate registry:** review the seed definitions, role names, direction, aliases, inverses, cardinality and examples; prune where overly specific.
- [ ] **Object-local:** verify `(object_id,local_atom_id)` non-reuse, real JSON codec, BLOB revisions, cross-reference rules and historic SPP coexistence.
- [ ] **Identity:** review semantic fingerprint policy, immutability and multivalued-counterexample safeguards before any migration.
- [ ] **Source mapping:** prove that the proposed adapter does not lose modal, attribution, scope and original evidence semantics; retain frozen S1 compatibility.
- [ ] **Values/operators:** approve minimal representations for negation, time, quantitative uncertainty, attribution, condition and expression scope.
- [ ] **Links/vectors:** distinguish intrinsic content, meta-relations, source evidence, retrieval indexes and display projections in all APIs.
- [ ] **Negative controls:** decide which NC cases are required before TS001 input fixtures can be constructed.
- [ ] **Storage:** verify the existing object BLOB schema and history; test multi-user revision conflicts and automatic reciprocal-link reconciliation before adopting any storage changes.
- [ ] **Public docs:** mark adopted, provisional or rejected decisions in the canonical documentation; do not obscure historical results.

### 16.1 Explicit acceptance criteria for the *design*, not the implementation

The design is ready for provisional approval only if a reviewer can trace at least one real source example through source version → SAS → CIN → SPP-like meaning → object-contained atom `(object_id,local_atom_id)` → reciprocal vectors → molecule/template use **without inventing semantic content**. It must also explain why two different values under the same predicate may coexist, how to preserve an attributed/conditional claim, where evidence stays, and what happens when a source's wording is corrected. If it cannot, keep it as a research draft and revise it.

### 16.2 How to document later experimental outcomes

A future TS001 or atom-model test must produce a reproducible result report and update the internal evidence registry and conceptual model summary, and this specification's implementation-status statements. Report `PASS_SCOPED`, `FAIL`, `PARTIAL`, or `INCONCLUSIVE` when appropriate; negative findings are part of the knowledge record. Historical R1 and V5.4 outcomes are not retroactively reclassified by adopting a new schema proposal.

---

## 17. Glossary and provenance of this design

**Atom:** a meaning-preserving globally referable proposition/expression, with its evidence and epistemic assessment connected but not fused into the proposition payload.\
**Atom address:** globally resolvable composite `(object_id INT, local_atom_id INT)` inside one object's compressed JSON BLOB.\
**Cross-object vector:** a typed reference between atom addresses, stored with inverse half-links when both endpoints are atoms; not an additional fact or source.\
**Object reference:** an entity argument identifying another object without copying its atoms.\
**Predicate:** typed, directed/role-aware semantic relationship or property with a versioned canonical identifier.\
**Expression form:** `ATTRIBUTE`, `RELATION`, `EVENT`, `CONDITIONAL`, or `COMPOUND` in this candidate.\
**SAS:** source assertion. The existing native `ass` record anchors it to an exact source occurrence.\
**CIN:** contextualized interpretation of source assertion content.\
**SPP:** normalized proposition in the examined S1/INT core.\
**Support:** an anchored relationship of source/interpretation to proposition with stance and decisions; not world truth.\
**Molecule:** a context-dependent assembly of atoms, connections and constraints, not a permanent ordering of knowledge.\
**World-warrant:** evidence adequate to treat a source-supported proposition as knowledge of the world, evaluated separately.\
**Vector:** in the atom graph, a typed reciprocal cross-reference; geometric, embedding and visual vectors are separately typed and must not be conflated.

### Research basis (not an imported source-code certification)

- R1 `01_IMPLEMENTATION_MAP.md`: three implementation lines, Factory containers, SAS/CIN/SPP and INT-04 update policy.
- R1 `02_ATOM_PROPERTIES_INVENTORY.md`: real fields, optionality, validation, time, polarity, provenance and support.
- R1 `03_V54C_COMPARISON.md`: frozen A/B/C results and reasons not to mandate V5.4-C.
- R1 `04_INITIAL_ATOM_TYPOLOGY.md`: evidence-based families, atom/property/link distinctions and unresolved `T-AUX` routing.
- R1 `05_NEGATIVE_CONTROLS.md`: observed and proposed NC01–NC12; limited coverage and unrun controls.
- R1 `06_GAPS_AND_RECOMMENDATIONS.md`: semantic gaps, normalization gaps and cautious integration strategy.

The R1 originals were used to **formulate** this specification. They are not required as linked public artifacts in the GitHub documentation; the document remains self-contained and clearly marks source-derived implementation findings versus proposed design decisions.

**Bottom line:** object-contained atoms with immutable, globally resolvable **composite addresses**, reciprocal typed vectors and history-backed consistency checks; separate source attestations; typed predicates and roles; five candidate expression profiles; explicit operator scope; preserved originals; distinct provenance, domain relations and view projections. These choices supply a detailed **candidate architecture**, not a claim that Noopedia has completed or validated its universal atom model.

## Appendix A. Existing-field inventory mapped to the proposed semantic model

This appendix records **reported existing fields**, not new approved column names. Names and types below follow the supplied R1 `02_ATOM_PROPERTIES_INVENTORY.md`; the underlying source code would need to be reopened before any migration. Differences between similarly named fields are deliberate.

| Existing container / layer | Reported existing fields | Proposed role; limitation |
|---|---|---|
| Factory `template_data` | `attribute_code`, `value` | Property/typed value candidates; `attribute_code` is a **free string**, not canonical predicate ID |
| Factory extraction quality | `extraction_confidence`, `disputed_in_source` | Extraction uncertainty and intra-source dispute; not proof of the world fact |
| Factory evidence | `evidence[{quote,segment_id,prefix,suffix}]` | Exact source anchoring and disambiguation |
| Factory narrative | `narrative{source_school,teleology_intent,content,evidence}` | Historical/situated source meaning, text-carried attribution |
| Factory temporal | `validity{kind,t_start,t_end,calendar,evidence}` | Claim-level time validity; not all possible binding targets |
| Factory `graph_edges` | `subject{kind,mention,entity_id,evidence}`, `object{...}` | Binary endpoints; secondary-to-secondary routing vulnerability |
| Factory relation fields | `relation_type`, `parameter`, `target_template_hint` | Free relation string, template routing slot, entity-template hint |
| Factory held material | `unmapped_claims[{description,evidence}]` | Must preserve for lossless recovery, not declare a type of knowledge |
| Factory issues | `strategy_issues[{description,evidence}]` | Workflow/strategy problems, not automatically atoms |
| V5.4-C experimental | `semantic.subject`, `semantic.predicate`, `semantic.object` | Text/entity-aware SPO, schema-only in experimental arm C |
| V5.4-C experimental | `semantic.polarity`, `semantic.modality`, `semantic.attribution` | Structural operators; **not adopted** in V5.5 |
| V5.4-C experimental | `semantic.temporal_bindings`, `semantic.qualifiers` | Scope/binding targets, experimental, no cross-check by production gate |
| S1 SAS anchor (`ass`) | `id`, `rep`, `start`, `end`, `quote_digest` | Exact source occurrence and span digest |
| S1 SAS segmentation | `legacy_segments`, `computed_segments`, `context` | Segment crosswalk and bounded source context |
| S2.1 SAS extras | `original_text`, `source_evidence`, `extraction_status`, `extraction_provenance`, `speaker`, `assertion_time` | Extraction provenance and text reporting |
| S1 CIN | `id`, `semantic`, `policy`, `cin_ass` mapping | Contextual interpretation; `semantic` includes required S1 keys, at least one source assertion |
| S2.1 CIN extras | `claim_interp_id`, `assertion_id`, `interpretation_version`, `claim_key`, `document_id`, `version_id`, `subject`, `predicate_text`, `object`, `polarity`, `modality`, `temporal`, `qualifiers`, `attribution`, `structuring_status`, `kind`, `claim_text` | Distinct shaped line; `modality` hardcoded `asserted`, `attribution` hardcoded `None` in examined path |
| S1 SPP | `id`, `semantic`, `identity_policy` | Normalized proposition; existing identity/update policy must be crosswalked, not replaced |
| S1 support | `spp`, `cin`, `ass`, `ver`, `stance` | Exact attestation chain; `SUPPORTS`, `CONTRADICTS`, `REPORTS` |
| S1 evidence independence | `origin_state` and decision axis `origin` | Verified-independent / dependent / unknown lineage status |
| S1 decisions | `decision.axis`, `decision.state`, `decision.supersedes` | Independent entailment/admission/origin/document-dependence/acquisition/identity/rights axes |
| S1 inter-proposition links | `proposition_relation(a,b,kind)` | R1-verified `TEMPORAL_UPDATE`, `CONTRADICTION` only |
| S1 output use | `selection`, `obligation`, `output_binding` | Explicit binding of a presented proposition to particular support/evidence |
| S4 semantic output units | `unit_id`, `text`, `origin`, `span`, `marker`, `unit_status`, `raw`, `source`, `source_date`, `parsed_modality`, `line`, `role` | Post-article units for semantic roundtrip; not the primary source→atom model |

**Do not flatten this table into a 50-field atom row.** It lists different entities' fields across different research lines. The new logical atom view should reference the appropriate records, preserving source-occurrence and decision identities. The exact choice of JSONB versus normalized index tables remains a deployment decision, not a philosophical property of the atom.

## Appendix B. What counts as a completed decision

- **Resolved as a design proposal:** five expression profiles; initial predicate registry and roles; **object BLOBs with local `(object_id, atom_id)` addresses and reciprocal typed vectors**; stable address semantics; strict separation of support and world warrant; controlled Factory→S1 mapping; machine-checkable operator/value requirements; history-based repair of missing links.
- **Not yet empirically established beyond the R2 finite reconstructed fragment:** general correctness or sufficiency of the five-form reduction; predicate coverage over real sources; safety of canonicalization; performance/concurrency of the proposed database sketch; lossless Factory→S1 conversion; sufficient negative-control coverage; successful TS001.
- **Requires explicit later authorization:** modifying frozen code, registering mandatory schema fields, renaming native table or record identifiers, replacing SPP identity policy, publishing restricted source originals, treating this candidate as a production standard.

**This document intentionally makes a falsifiable, reviewable choice without claiming to have finished the research.** The useful product now is a coherent semantic target that can be inspected and changed before experiments or implementation consume it.

## Comparative priority: UMR and semantic links

UMR is a priority research reference for atom vectorization, especially the relation between local meaning structure and cross-sentence semantic graphs. The comparative study must map actual node/edge semantics to the current atom and addressability contracts before proposing new types, distinguish graph relations from numerical embeddings, and separate representation, extraction, linkage and composition failures. This is a research priority, not a new design adoption.


## Research note — source-defined semantic units and graph addressing (S02)

As §§1.1 and 14 explain, meaning defines the unit of atomization, not sentence boundaries or the order of presentation. One unit may require evidence and context across several sentences, and one sentence may express several units. Source precision includes retaining unresolved ambiguity rather than manufacturing an exact interpretation.

UMR comparison suggests a research separation between unit extraction, referent/operand resolution, candidate edge extraction, semantic/support validation and molecule formation. A local concept, event referent, proposition, and component of an expression are different address targets; do not force all into a new atom. UMR-style alignment can motivate grounding, but source/version/span and truth commitment remain independent. Report occurrence, report content, source actor and statement/event/validity times must stay correctly attached; M05/M07 motivate verification of existing representations, not new fields. Fixed-node L cannot repair missing units. The S02 pipeline comparison (internal) is a hypothesis, not an adopted implementation. No change to the five forms, existing schema, V01–V23 or admission gates.


## Research note — context sufficiency and decomposition (S04)
A source-grounded semantic unit can require multiple spans and precisely addressed dependencies. Test removal of a contextual component for changes in referent, quantifier, operator scope, temporal target or attribution. Retain unresolved whole readings without promoting either to an asserted fact; missing values are distinct from ambiguous alternatives. Existing five forms, role and evidence contracts are the first candidates; HELD in the working guide is an analytical label, not a new enum. The M05 report/content binding gap remains scoped. S04 guide (internal). DOC_ONLY, NOT_RUN.


## S05 research note — minimum sufficient representation (2026-11-25)

The proposed minimization criterion is preservation of the same source obligations, identities, role assignments, operator scopes, attribution, modality, phase/time, quantities and mandatory dependencies, not word count. A source span is an evidence anchor, not a substitute for a retained semantic operand. Preserve jointly required antecedents, cited content as an expression, scoped quantifiers and n-ary event roles without promoting their components into independently asserted propositions. If an exact carrier is not established, retain the source interpretation and uncertainty; do not infer a new schema from MinIE. Existing M05 report/content ambiguity and T02 phase extraction loss remain distinct. operator and granularity proposal (internal), S05 report (internal). Design comparison only; no new contract or admission rule.


## S06 research note — temporal targets and partial order (2026-11-25)

[MATRES, LR19](https://aclanthology.org/P18-1122/) deliberately compares event starts on a selected semantic axis; its anchorability does not establish actuality. This supports an analytical separation within §§5.3/7.5 of occurrence/phase, state validity, observation act and reference time, report occurrence and embedded content, and source-version metadata. A year may locate an unknown instant without asserting a year-long state. Unknown ends do not imply unlimited duration. Keep the temporal target, scope, precision, source support and any inference premises; do not use the order of source spans as event order. Multiple admissible readings remain separate, and a hypothetical or attributed scenario must not become a verified world claim simply through dating it. This is a research clarification of existing design, not additional fields or an implementation claim. Frozen temporal endpoint and report-content binding contracts remain unverified; MINI-05 M07 and M05 are scoped historical findings. S06 temporal crosswalk (internal).


## S07 research observation — rules, operand scope and defeasibility (non-normative)

LegalRuleML 1.0 (LR01, §§4.2.1–4.4; Annex F Examples 1, 8, 27–29) distinguishes rule force, normative modality, bearer, operands and targeted context. The five reference forms give a starting design vocabulary; this comparison does not establish general sufficiency. Investigate `CONDITIONAL` plus `COMPOUND` and scoped roles/qualifiers for joint prerequisites, operator targets and exceptions. A component of a norm or a reported proposition is not independently asserted. The proposed modality values in §7.2 are not frozen-runtime evidence. Do not infer an actual event from a permission, obligation, violation rule or prohibition. A rule priority needs a precise rule-to-rule target and applicable scope; whether existing RELATION/ref semantics suffice is open. A revised derivation is not necessarily a changed world state or source version. Keep exact SAS/CIN/SPP evidence and distinct legal validity, event, report and revision times. See S07 report (internal), semantic crosswalk (internal). No new form, field, registry entry or execution policy; `DOC_ONLY`, `NOT_RUN`.


## S08 research synthesis — representability versus implementation (non-normative)
The baseline and the criteria for adding or simplifying forms are in [§2](#2-five-logical-forms-the-am001-baseline). LR14/15, LR05/09, LR19 and LR01 support separating references, asserted content, expression operands, scope and contextual dependencies. A semantic unit can span multiple source spans. The design §§5.3, 7.1–7.5 already describe typed temporal roles and operators; exact frozen addresses/projection for M05 and grouped operands remain unverified, not proof of absence. Use R before E/L/B/C/D: distinguish ambiguity of contract, source ambiguity, extraction loss and composition loss. Preserve expression-only operands, modality bearer, joint premises and unknown time bounds. See recommendations and falsifiers (internal). No runtime, schema or canonical obligation added.

**Later DEV evidence.** The scoped EXP-02/1 projection represents the two real windows; this does not say the old frozen profile does. Automatic R1 collapsed all records into EVENT; R3 still exposed qualifier aliasing and an incompatible provisional-assessment shape, even with strong semantic coverage. R4/R5 separate typed mapping from explicit meaning changes. R7's O21 counterexample separates the holder of an attributed judgment from the person credited by the narrator. None of these findings adopts or revises a logical form.

### Internal evidence references — not part of public sync

AM001 freeze (internal); EXP-26 report (internal); EXP-27 mandate (internal) and report (internal); EXP-28 report (internal); [R2 review](research/astra-r2-review.md) and [observation tests](research/astra-r2-followup-tests.md); [CR13-R1](RESEARCH_TESTS_AND_RESULTS.md#am002-cr13-r1) and the [later real-text DEV series](RESEARCH_TESTS_AND_RESULTS.md#am002-autonomous-r1r7).

Earlier DEV details: EXP-10 signed scope (internal), EXP-11 typed payload (internal) and operation-specific normalization (internal), EXP-12 bindings (internal) and EXP-12-R2 transport boundary (internal), EXP-13 native binding witness (internal), EXP-14 projection (internal) and speech roles (internal), [EXP-20 typed contracts](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#exp20-typed-contracts). These are scoped observations, not live requirements.
