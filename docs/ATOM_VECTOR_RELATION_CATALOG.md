# Noopedia — Atom Vector Relations: Typed Catalog and Automatic Molecular Formation

A **semantic vector** is a typed, oriented relation between precisely addressed endpoints, with scope and grounding. It is not a coordinate, an embedding, or another independent assertion. This candidate catalog describes relation semantics and discovery policy, not production behavior. See [what a link represents](#2-link-versus-atom-predicate-versus-source-citation) and [what validates it](#6-rule-for-promoting-discovered-relations).

## 1. Why a relation catalog is necessary

A catalog prevents causal, temporal, evidential, and merely topical links from being treated alike. Each type declares endpoint roles, its direction or symmetry, permitted converse, scope, status, and grouping policy. A discovery link helps find related material; it does not license a new inference.

In the object-contained storage candidate, a persisted cross-object atom link has reciprocal views at composite addresses `(object_id, local_atom_id)`. A reciprocal half-link is navigation and integrity metadata for the same relation and proof, not another observation. The V01–V23 definitions and registry flags are unchanged.

There is no justified claim that the full vocabulary can be fixed permanently at 15–20 relation types. The catalog begins with a substantial **candidate** vocabulary that can be condensed, split or expanded after evaluating real sources and adverse examples. Predicate vocabularies for **world-level facts** are larger and distinct from this atom-to-atom vector catalog.

**Machine-readable companion (draft):** `ATOM_VECTOR_RELATIONS_PROPOSED.yaml` lists the same proposed forward/inverse pairs and grouping roles to support future schema reviews and test generation. It is **not** a production registry. V22 and V23 can be recorded as retrieval hints without a semantic review in this draft; their review flags do not authorize fact admission, inference, or mandatory grouping.

## 2. Link versus atom predicate versus source citation

**EKE-03 qualification boundary.** In the completed comparison (internal), all 202 resolved A1 references/uses were `SUPPORT_ONLY`, not automatically operative semantic vectors or membership edges. For example, P06 a2 uses a1's extraordinary-circumstances condition; a4's exact `timing_requirement` use targets the whole a3 deadline rule, not the ten-day nomination value. These are development witnesses, not qualified catalog entries. An effect beyond support needs operation-specific evidence about the exact role, occurrence, scope, direction and documentary authority; declarations, constituent uses, dependency, applicability, identity, attribution and provenance cannot be conflated. No lexical predicate alone, shared referent, automatic inverse or co-occurrence licenses it. No catalog entries or rules changed at Stage B.

**EKE-04A scoped follow-up.** Trace and measures (internal) · experimental effect contract (internal) · Stage B (internal). On four exact historical cross-root uses, the native arm preserved inherited `SUPPORT_ONLY` (no new native qualification rule tested). A single trusted reviewed premise licenses P06 a4's exact directed use of the whole deadline rule as `CONTEXT_ONLY`, not the nomination timing value, an inverse, evidence transfer, or membership. The 13 extra A0 uses were declarations; the A0 census is not new matched qualification. Operation licensing and formation eligibility remain separate. No catalog predicate, relationship type, or rule changed at Stage B.

The accepted EKE-03A evidence (internal) distinguishes a represented relationship, a versioned declarative projection and a separately qualified use mapping. Unsupported or merely proposed meanings stay readable without execution. Exact typed endpoints can address a parameter or its concrete use, not silently the entire relation; a citation or reciprocal navigation pointer is not an inverse semantic assertion. The Addendum 03 profile (internal) requires an explicit, version- and input-bound grant for a directional transform, with no transfer of evidence or general license.

Consider the phrase *“Event A caused event B.”*

- **World-facing claim:** an atom records the source-supported proposition that event A caused event B, with any author attribution, time and uncertainty. Its predicate may be `causes` and its arguments refer to events A and B.
- **Graph vector projection:** a `CAUSE_TO` vector from an atom describing event A to an atom describing event B, mirrored as `CAUSED_BY`. The vector exists to navigate, group and compare. When a causal claim is not supported, the link stays a candidate and must not be rendered as established fact.
- **Evidence and document navigation:** a separate SAS/CIN/SPP/attestation path connects a claim to its original source version and exact text span; the document record stores reverse **document → object** vectors, not per-atom inverse links. This is not a `CAUSE_TO` link.

If two atom records merely share an entity ID, that does not establish an entailment or causal relationship. Similarly, a citation URL is not an atom endpoint unless the system explicitly models it as one.

## 3. Proposed relation-entry contract

The catalog itself can be a small, versioned static artifact; it need not be repeated in full in every object BLOB. A relation entry should define:

| Field | Contract |
|---|---|
| `kind_id` / `name` | Stable compact integer code and unambiguous public label |
| `inverse_kind_id` / `inverse_name` | Declared converse for the candidate reciprocal encoding; symmetric links self-invert. This is not a separate inference or assertion. |
| `meaning` | One precise proposition about the endpoints |
| `source_role`, `target_role` | Participant meaning, not merely graph display direction |
| `endpoint_signature` | Permitted atom forms, event/argument references or named relationship groups |
| `transitivity`, `symmetry`, `reflexivity` | Defaults **false** unless formally established; inverse alone does not mean symmetric |
| `cardinality` | `many`, or constrained only under explicitly reviewed semantics and time scope |
| `scope_required` | Time, source, viewpoint, world validity, condition, or derivation context if relevant |
| `proof_policy` | Required attestation/review/derivation before promoting the link to an accepted assertion |
| `grouping_role` | `mandatory`, `structural`, `contrast`, `weak`, or `none` |
| `subgraph_policy` | Whether traversal may expand a candidate molecule through this link |
| `deprecated_aliases` | Old names and explicit migration mappings, never silent reinterpretation |

**Never infer transitivity by default.** `CAUSE_TO(A,B)` and `CAUSE_TO(B,C)` may be a causal chain in some models, but they do not license a new verified direct claim `CAUSE_TO(A,C)` without explicit inference policy and evidence. `BEFORE` often composes under consistent time order; if time anchors are uncertain, do not automatically materialize the inferred link.

## 4. Candidate initial catalog

**Status for every row below: `PROPOSED`**, except that the R1 audit reports two prior `proposition_relation` kinds, `TEMPORAL_UPDATE` and `CONTRADICTION`, in a **separate S1 semantic-core path**. Their *concepts* are grounded, but the reciprocal object-BLOB implementations below **are not**.

### 4.1 Causal and temporal relations

| Code | Forward vector | Reverse vector | Meaning and allowed use | Grouping |
|---|---|---|---|---|
| V01 | `CAUSE_TO` | `CAUSED_BY` | Described event/process at source causes described event/process at target; requires causal evidence, never mere succession | structural when accepted |
| V02 | `CONTRIBUTES_TO` | `INFLUENCED_BY` | Source is one contributing influence, not necessarily a sufficient cause | structural when grounded |
| V03 | `PRECEDES` | `FOLLOWS` | Scoped temporal precedence; never implies causation | structural for timelines |
| V04 | `TEMPORALLY_OVERLAPS` | `TEMPORALLY_OVERLAPS` | Two relevant time intervals overlap under compatible temporal frames | structural |
| V05 | `STATE_CHANGES_TO` | `STATE_CHANGES_FROM` | Old and new states of the **same referent** are related by a documented world change, not an editorial edit | structural |
| V06 | `SAME_EVENT_AS` | `SAME_EVENT_AS` | Two claims describe the same resolved event; requires reviewed event identity | structural; avoid explicit all-pairs cliques |

`CAUSE_TO` and `CAUSED_BY` are the **same causal relation viewed from opposite endpoints**, not two semantically independent types of causation. If a source describes an alleged or disputed cause, the link must retain this status and attribution.

### 4.2 Composition and contextual necessity

| Code | Forward vector | Reverse vector | Meaning and allowed use | Grouping |
|---|---|---|---|---|
| V07 | `PART_OF_EVENT` | `HAS_EVENT_PART` | One described occurrence or phase is part of a larger, identified occurrence | structural |
| V08 | `QUALIFIES` | `QUALIFIED_BY` | One atom limits/interprets another (e.g. precision, exception, population) | **mandatory closure** when material |
| V09 | `REQUIRES_CONTEXT` | `CONTEXT_FOR` | Understanding the target correctly requires an atom outside the quoted span or local statement | **mandatory closure** |
| V10 | `HAS_PRECONDITION` | `PRECONDITION_FOR` | A rule/event claim specifies an antecedent; never asserts that antecedent occurred | **mandatory logical scope** |
| V11 | `DEPENDS_ON` | `DEPENDENCY_OF` | Derivation or explanation requires identified premises; a group of premises may be required together | mandatory if output uses conclusion |
| V12 | `EXPLAINS` | `EXPLAINED_BY` | An atom provides part of an explicitly supported explanation; not a synonym for topical proximity | structural when grounded |

For `HAS_PRECONDITION` the **forward source** is the conditional/rule expression and the **target** is its stated prerequisite. To make a true two-premise implication, preserve the conjunction/group semantics; two independent vectors do not constitute proof.

### 4.3 Argument, contradiction, revision and interpretation

| Code | Forward vector | Reverse vector | Meaning and allowed use | Grouping |
|---|---|---|---|---|
| V13 | `SUPPORTS_ARGUMENT` | `ARGUED_FROM` | Atom is offered as a premise for another argument; not necessarily verified entailment | structural only if argument is included |
| V14 | `CHALLENGES` | `CHALLENGED_BY` | Scoped challenge/criticism, which need not logically contradict the target | contrast |
| V15 | `CONTRADICTS` | `CONTRADICTS` | Logically incompatible in overlapping scope, with resolved referents, times and modality | contrast; **never automatically collapse** |
| V16 | `DERIVED_FROM` | `DERIVATION_INPUT_TO` | Output is derived from an input using identified method and complete premises | mandatory provenance closure |
| V17 | `CORRECTS` | `CORRECTED_BY` | A later interpretation corrects an earlier representation; the earlier record remains historical | structural in history views |
| V18 | `SOURCE_VERSION_REVISES` | `REVISED_BY_SOURCE_VERSION` | Versioned source statement revises another *as source content*, not automatically a changed world fact | structural for source history |
| V19 | `ALTERNATIVE_VIEW_OF` | `ALTERNATIVE_VIEW_OF` | Distinct attributed perspectives on one subject, not automatically a contradiction or conspiracy | contrast |

`CORRECTS` is **not** the same relation as `STATE_CHANGES_TO`, and neither is identical to historical `TEMPORAL_UPDATE` in S1 until its endpoint and update rules are mapped and validated. R1 reports historical S1 `CONTRADICTION`; a crosswalk may map it to V15 only after checking scope and orientation. Preserve original legacy codes in historical records.

### 4.4 Semantic and topical candidates

| Code | Forward vector | Reverse vector | Meaning and allowed use | Grouping |
|---|---|---|---|---|
| V20 | `NARROWER_THAN` | `BROADER_THAN` | Reviewed subsumption/generalization of the proposition's content | structural only when reviewed |
| V21 | `SAME_MEANING_AS` | `SAME_MEANING_AS` | Demonstrated equivalent meaning under a stated comparison policy | structural, but **not** automatic deletion/merge |
| V22 | `POSSIBLE_EQUIVALENT_TO` | `POSSIBLE_EQUIVALENT_TO` | A candidate obtained from search/model comparison | **none** for assertive assembly |
| V23 | `TOPICALLY_RELATED_TO` | `TOPICALLY_RELATED_TO` | Weak relation: shared subject, keyword, or other relevance signal | **weak**, never unbounded expansion |

These candidate IDs are a registry proposal, not an instruction to eagerly create every link between every atom. For many atoms about one event, **a shared event reference is cheaper and more accurate** than storing all pairwise `SAME_EVENT_AS` vectors. Similarly, embeddings can generate a search shortlist but **cannot promote V22 to V21** without explicit semantic verification.

### 4.5 Links deliberately outside this catalog

- `LOCATED_IN`, `BUILT_BY`, `HEIGHT_OF`, `PARENT_OF`: normally **world-facing predicates inside atoms**, or entity-to-entity relations backed by those atoms. Do not duplicate them as unsupported atom-to-atom vectors.
- `SAS → CIN → SPP` and support/stance records: **source evidence architecture**, not reciprocal causal/temporal links.
- Original source URLs, pages, byte spans, archive links and licenses: **source references**, not atom-to-atom reciprocal vectors. **A document → object reverse cross-link does exist as a separate proposed navigation relation family** (`MENTIONS`/`PROVIDES_EVIDENCE`), outside this atom-vector catalog.
- `PRESENTED_BEFORE`, `GROUPED_ON_PAGE`, visual-neighbor relations: **template/view decisions**, not durable semantic edges.
- Geographical vector, timeline coordinate, embedding or Noo-View layout: distinct typed numeric/projection data, not this catalog.

<a id="astra-r2-vector-readings"></a>

### 4.6 ASTRA-R2 conditional semantic readings (all V01–V23)

The following interpretation safeguards supplement the candidate descriptions above, not the serialized registry. R2 reassessed all 23 relations without changing their forward/inverse labels, endpoint roles, symmetry, grouping flags, review flags or disabled transitivity. A logical law for a narrowly defined relation must not be copied to a more general navigation label. A derived edge requires a named semantic profile, resolved typed endpoints, complete premises, scope/interpretation and provenance; formal entailment, an asserted source claim and an actual historical derivation are distinct. An internal reassessment records analogues, conditions and counterexamples row by row; it does not replace the relation definitions.

| ID | R2 interpretation safeguard |
|---|---|
| V01 | Distinguish attributed causal explanation from an identified intervention effect. Require model/assumptions for the latter; a chain of local effects is not a direct or total effect. |
| V02 | Scope contribution to its causal model; no established numeric threshold separates contribution from V01. |
| V03 | Strict interval before is transitive under a common defined order and endpoints; no automatic transitivity of the catalog label. |
| V04 | Symmetric interval intersection is not transitive; Allen directed overlaps is only one base relation, not the entire V04 meaning. |
| V05 | Keep world-state change of one bearer distinct from changed belief, description or estimate. |
| V06 | Resolved event-token coreference does not authorize merging attestations, or substitution inside an opaque context. |
| V07 | Bind the part to the identified event; part-of laws do not transfer to causes or evidence dependencies. |
| V08 | A qualification targets the precise occurrence and its scope; a pointer without binding environment may misread it. |
| V09 | Required context may depend on occurrence, interpretation and versioned assembly policy; generic proximity is insufficient. |
| V10 | Bind the actual antecedent and conditional force; material implication, norm and causal requirement are not interchangeable. |
| V11 | Dependence is relative to one application or a family of alternative proofs; not every available premise is individually necessary. |
| V12 | Distinguish causal, methodical and discourse explanation; no general inference law follows from the label. |
| V13 | Navigation from complete argument applications is possible; a collection of support edges cannot recover grouped premises or prove entailment. |
| V14 | A directed attack may target a method, argument or warrant even if its conclusion is true; not equivalent to contradiction. |
| V15 | Distinguish exact negation from scoped joint unsatisfiability; record the theory/context and justification. Neither incompatibility nor contradiction chains license a third edge. |
| V16 | Distinguish actual derivation activity from formal derivability. Record the method/run and input group; a possible proof does not reconstruct the activity log. |
| V17 | Retain both the act of correction and the separate verdict on its correctness. |
| V18 | Version revision and semantic correction V17 are independent; do not infer world change from source lineage. |
| V19 | Alternative interpretation or attributed perspective need not be mutually exclusive. |
| V20 | Distinguish subsumption of a class or fixed-theory entailment from informal topical specificity; derived logical profile does not change catalog transitivity. |
| V21 | Equivalence is relative to a fixed observation/context policy; substitution under a different operator requires separate permission. |
| V22 | Similarity is a candidate retrieval signal, not verified meaning equivalence or source independence. |
| V23 | Topic adjacency helps retrieval only; do not treat it as an obligatory semantic closure or proof. |

In the finite controls, strict interval-before chains were all valid (7/7); 812 of 4,697 intersection chains had disjoint endpoints. Fixed-theory inclusion was transitive on 175/175 chains, while 194/254 incompatibility chains had compatible endpoints. A structural model with `M=X, Y=X xor M` gave nonzero local intervention effects but zero total effect of `X` on `Y`. These are conditional mathematical controls, not validations of V03/V04/V15/V20/V01 runtime behavior. The proposed YAML is intentionally unchanged.

### Conceptual relationship crosswalk

The owner’s distinctions are requirements on preserved meaning. The entries below are **existing candidates**, not adopted vector types, new inference laws, or changes to the catalogue or YAML. Compare the correct endpoints first: version lineage, occurrence correspondence, assertion meaning, evidential support and editorial history are different planes.

| Distinction | Existing route | Clarification or unresolved question |
| --- | --- | --- |
| Equivalence | V21 reviewed comparison; V22 candidate only | Requires matched roles, scope, modal force and comparison policy. Even established equivalence does not merge provenance or authorize substitution in a different context. |
| Complementarity | Composition/selection of compatible contributions; V08, V09 or V12 only when those meanings actually apply | No generic complementarity vector is established. Determine when compatibility plus useful addition is a warranted relation rather than a template-relative grouping. Neither compatibility nor topical proximity licenses fusion. |
| Contradiction | V15 candidate; distinguish V14 challenge | Requires justified incompatibility in matching or overlapping scope; not mere unequal values, alternate readings or changing states. |
| Refinement | V08 qualification and, where demonstrated, V20 narrower/broader content | A more precise observation may add or change a commitment rather than entail its predecessor. Typed comparison for qualified measurements and context-sensitive scope remains research. |
| Correction | V17 and separate source/representation histories | Preserve the evidenced act identifying an earlier statement as erroneous, the replacement content and any separate correctness assessment. V18 or publication date alone does not establish correction. |
| Supersession | Scoped replacement in source, institution, or representation/decision history; V18 only for its documented source-content revision scope | No general semantic supersession operator is accepted. Who replaced what, when, under which policy and effect must be recoverable without implying falsity or correction. |
| Alternative interpretation | V19 for evidenced perspectives; CIN alternatives for unresolved readings of an occurrence | Do not conflate an actual attributed hypothesis with ambiguity in a reader’s interpretation. Alternatives may coexist or genuinely conflict. |
| Derivation | V16 with V11 dependency where warranted | Distinguish an actual recorded derivation with method and complete premises from possible entailment or publication dependence. |

See the [source-version distinction](SOURCE_REGISTRY_AND_TEXT_SPAN_REFERENCES.md#version-lineage-and-assertion-correspondence), [semantic comparison principles](SEMANTIC_AND_EPISTEMIC_PRINCIPLES.md#contradiction-versus-change) and prospective tests (internal). Do not manufacture an edge to fit an unqualified label.

## 5. Properties of atoms relevant to vector semantics

To determine whether a vector is meaningful, the source and target atoms must expose enough semantic structure. The following is the **target logical contract**, not a claim that today's Factory validates every field:

| Atom property | Needed for | Minimum validation |
|---|---|---|
| `form` (`ATTRIBUTE`,`RELATION`,`EVENT`,`CONDITIONAL`,`COMPOUND`) | Endpoint-compatibility checking | Valid form code or explicit hold for unknown form |
| `predicate` + signed/typed roles | Directed world relations | Registered predicate or clearly marked unmapped candidate |
| `subject` and referenced arguments | Referential coherence | Resolvable object IDs or explicitly unknown/ambiguous refs |
| `polarity` and negation scope | Contradiction, causal claims | Do not drop `not` or apply it to wrong subexpression |
| `modality` | Reported, asserted, possible, conditional claims | Do not upgrade possibility to fact |
| `attribution` | MPOV, source report, named interpretation | Reporting actor kept distinct from truth of reported content |
| `time` and target of each temporal binding | Before/after, state changes | Explicit role, interval, precision and unknown state |
| `conditions` and antecedent group | V10/V11 | Implication cannot turn into asserted antecedent/result |
| `quantities`, units and measurement precision | Quantitative comparisons | Comparable units/frames; conversion trace where applicable |
| `source_refs`, `support_state` and `rights` | Any accepted factual vector | Exact source-version/evidence route, access and status |
| `atom_status` and object `revision` | Address resolution and repair | A rejected/tombstoned atom cannot be silently used as active evidence |
| local `vectors[]` | Graph traversal and molecule formation | Known kind, endpoints, inverse policy, status, valid scope |

Not all fields are required for every atom. `EVENT` and event identity can remain separate from a claim about an event. `CONDITIONAL` and `COMPOUND` may require structured subexpressions, not mere free-text operator names. If a required distinction cannot be expressed, the claim/vector must remain held or unmapped rather than falsely normalized.

## 6. Rule for promoting discovered relations

Candidate extraction may propose a link. Before accepting it as a semantically reliable vector:

1. **Type-check** both endpoints and their argument/event referents.
2. **Validate direction and role binding** using the catalog; form a converse traversal only as declared by the type.
3. **Validate the scope** (time interval, polarity, condition, perspective, source attribution).
4. **Inspect evidence** for the relationship itself, not merely a keyword near both claims.
5. **Classify epistemic status** separately from link existence: confirmed source statement, contested claim, model inference, candidate relation, etc.
6. **If stored under the reciprocal BLOB design**, use half-links with one `edge_ref` and one shared logical state.
7. **For such writes**, record an auditable operation and verify or schedule reconciliation.

**No link type may be promoted based solely on embedding similarity, common object identity, temporal sequence or repeated citations.** Specifically, V01 must have causation evidence distinct from V03's temporal order.

## 7. Automatic molecule discovery based on vectors

Formation uses internal references, exact bindings and eligible typed links. The catalog below is a design candidate for those links, not an adopted policy or a template selector. A carrier attached at an exact use cannot reseed or propagate to the root or other constituents.

```text
Object BLOBs → decode atoms/vectors → resolve target addresses
            → validate link symmetry and review/status
            → derive local structures from exact anchors and eligible dependencies
            → traverse meaningful typed links within boundaries
            → enforce closure of required context/premises/qualifiers
            → retain contrasts and unresolved hypotheses
            → emit molecule graph + provenance (not a fixed prose order)
```

### 7.1 Relation-driven grouping rules

- `mandatory`: V08, V09, V10, V11 and V16 — include necessary qualifiers, conditions, premise *groups* and derivation information when using a dependent claim, or hold it if those are unavailable.
- `structural`: V01–V07, V12–V13, V17–V18, V20–V21 — may connect atoms into a cluster **only when the edge is accepted and its scope agrees**; a contextual or sourced caveat remains visible.
- `contrast`: V14–V15, V19 — generate a comparison/conflict component without conflating claims, and do not use an opponent's statement as independent support.
- `weak`: V23 — candidate discovery/search only; by default does **not** merge existing molecules or expand a cluster transitively.
- `none`: V22 and presentation-only relationships — no automatic factual grouping.

**This table describes research rules for later testing**, not verified thresholds or a deployed grouping algorithm. Review whether an accepted explanatory or causal edge truly deserves strong grouping across different topic boundaries; link type alone is not a universal clustering instruction.

### 7.2 Boundary rules

A global connected component is not a molecule. Stop expansion at topic/event boundaries, review-state barriers, incompatible validity windows, explicit time/perspective differences, weak-link frontiers, and configured size/depth limits. Atoms can belong to multiple molecule builds; cross-object references are allowed. A reciprocal half-link is counted **once** through `edge_ref`.

Two object atoms might link without belonging to one molecule: a distant reference can be kept as an **external dependency**. Molecules may be discovered **before** any request to generate an article; presentation templates select, rank and arrange them afterward.

### 7.3 Minimal reproducible molecule output (design example)

```yaml
molecule:
  anchor: {kind: event, ref: event-A}
  members:
    - {address: [100, 7], role: event_description}
    - {address: [200, 12], role: resulting_event_description}
  relations:
    - {edge_ref: [100, 7, 3], kind: CAUSE_TO, status: accepted}
  unresolved: []
  inputs:
    - {object_id: 100, revision: 42}
    - {object_id: 200, revision: 31}
  policy: molecule-link-closure-draft
```

This output is an **illustration**, not evidence that events A/B or the causal relationship occurred or that code currently emits this shape.

## 8. Review and versioning of relation vocabulary

The registry should start small **in production**, even if this research document is intentionally comprehensive. New types are discovered and tested during real source processing, rather than invented from every verb.

**Controlled new-type lifecycle:**

1. A processed article or test exposes an atom/vector that cannot be represented without loss by an existing type.
2. Record the exact source expression, an intended atom pair, candidate type, direction, semantic scope and negative counterexample.
3. Check whether it is a new *predicate*, a qualifier/operator, an event role, an evidence link, an object reference or a genuine new **atom-vector kind**.
4. Compare with nearest existing types; prefer a documented alias only when strict semantic equivalence is supported.
5. Add the candidate type to the versioned catalog as `PROPOSED`, with inverse, schema, lifecycle, permissions, molecule behavior and adversarial tests.
6. Test on multiple independent article genres, with positive and negative controls and compatibility cases.
7. Accept, merge, split, deprecate or reject the candidate. Preserve historical names and mappings so old BLOB vectors remain readable.
8. Update the atom model, molecular model, public research-status record and test fixtures to reflect the actual decision and evidence.

The initial V01–V23 catalogue is intentionally **overcomplete** for such pruning; none is declared adopted merely by inclusion in this document.

### 8.1 Type growth must not turn into uncontrolled vocabulary growth

A new relation type is justified only when an existing type cannot preserve an **observable, testable meaning difference**. Domain predicates (e.g., `built_by`, `translated_by`, `published_in`) are not all new inter-atom vector kinds. A presentation relation (e.g., `put_this_first`) is not a permanent semantic link.

## 9. Negative controls for the catalog and molecule builder

All controls below are **proposals**, not tests reported as PASS. A real test must supply exact input atoms, expected vectors, forbidden transformations, evidence and the implementation run identifier.

| ID | Scenario | Forbidden behavior |
|---|---|---|
| VL01 | `CAUSE_TO(A,B)` forward, no reverse at B | Treat an inconsistent pair as fully accepted without journal/reconciliation |
| VL02 | B points back `CAUSE_TO(B,A)` | Accept it as the inverse of V01 rather than `CAUSED_BY` |
| VL03 | A before B | Infer `CAUSE_TO` from `PRECEDES` |
| VL04 | Two cited articles copy the same source | Treat reciprocal links or duplicated source reports as independent evidence |
| VL05 | Two candidate atoms share a keyword | Produce a verified `SAME_MEANING_AS` link |
| VL06 | Correction of old source interpretation | Misrepresent as `STATE_CHANGES_TO` in the world |
| VL07 | A and B are alternative Soviet/US interpretations | Force `CONTRADICTS` without compatible scope or explicit conflict |
| VL08 | A qualified statement loses necessary context | Assemble as an unqualified world fact |
| VL09 | Conditional A→B with A unverified | Assert A and B actually occurred |
| VL10 | Premise group {A,B} jointly needed for C | Accept A alone as sufficient derivation |
| VL11 | Atom removed from its storage object but still referenced by another object | Reuse the retired local ID or silently retarget the link |
| VL12 | Forward and inverse have different scopes | Merge without checking history and status |
| VL13 | One object revision overwritten by another editor | Lose a previously saved vector with no detected conflict |
| VL14 | Large graph joined through only `TOPICALLY_RELATED_TO` | Form a single global molecule from weak-link connectivity |
| VL15 | Two atoms share a referring event ID | Materialize a quadratic all-pairs clique of duplicate `SAME_EVENT_AS` vectors |
| VL16 | Link target is private or redacted | Leak atom content through public reverse navigation |
| VL17 | Two causal links between same endpoints but different scopes | Collapse distinct logical edges because they share kind+endpoints |
| VL18 | Object renamed, merged or deleted | Reassign `(object_id,atom_id)` to unrelated meaning |
| VL19 | Numeric comparison with different units or precision | Assert a contradiction without compatible units/frames |
| VL20 | Candidate `POSSIBLE_EQUIVALENT_TO` from embedding | Deduplicate source claims or grant truth by similarity |
| VL21 | Object-BLOB snapshot restored from backup | Mistake the old vector for a current accepted link without checking history |
| VL22 | Temporary failure after writing only one object | Invent a reverse that contradicts the latest authoritative unlink operation |
| VL23 | SPP legacy `TEMPORAL_UPDATE` imported without direction policy | Silently relabel it as `CORRECTS` or `STATE_CHANGES_TO` |
| VL24 | Multiple object atoms refer to one source claim | Count extra object references as additional evidence families |

## 10. Design decisions and open review questions

| Topic | Proposal | What must still be verified |
|---|---|---|
| Canonical storage | Object BLOB with properties and local atoms | Actual codec and JSON contract in production |
| Record address | `(object_id INT, local_atom_id INT)` | ID allocation; snapshots, merges and deletion; not meaning or referent identity |
| Reciprocal vectors | Both BLOBs store corresponding half-links | Existing link representation and update API |
| Inverse relations | `kind` maps to `inverse_kind` in one registry | Exact initial vocabulary after real source sampling |
| Catalog status | V01–V23 are design candidates | Positive and negative semantic coverage |
| Vector status | Candidate/accepted/disputed/etc. separate from content truth | Actual moderation and rights workflows |
| Recovery | Audited history + periodic/targeted reconciliation | Quality and retention of operation log |
| Molecular assembly | Group from accepted typed vectors, preserving closure and boundaries | Whether link-only graph suffices on mixed corpora |
| Optional indexes | Rebuildable, cross-object only when justified | Scale, compression cost, cache consistency |
| Sources and SPP | Distinct support/evidence identities | Verified adapter to current code |

No new tests were run in the preparation of this specification. TS001 remains `NOT_RUN`. A rigorous next step is to review both endpoint typing and reciprocal rules against a small group of real historical source examples **before** treating any of these vector types as production canon.

## Comparative research: precise endpoints and rule context

Inspect the actual frozen contract before claiming support for attaching a qualifier to an expression part, a report to its content, an exception to a rule, or a shared evidence span to multiple assertions. A temporal order relation is not causation, and a general qualification relation is not a formally defined override. LegalRuleML provides a useful comparison for targeted context and defeasible rule relations; UMR and discourse annotation offer contrasts for cross-sentence dependencies. Compare candidate mappings under research tracks CR-03 and CR-09 without altering V01–V23 or the YAML registry.

## Priority comparison: UMR and typed atom vectors

Uniform Meaning Representation (UMR) is a priority external formalism for investigating automatic creation and semantic evaluation of Noopedia atom vectors. Compare its local and document-level graph structures with existing atom roles and V01–V23 relations, especially coreference, temporal order and modal dependencies. Verify endpoint identity, direction, scope, typed inverse meaning, source support and the distinction between explicit and inferred edges. A graph edge is not a numeric embedding vector; an embedding may propose candidates but cannot certify the relation. UMR coreference does not by itself imply equivalence of entire propositions or membership in one molecule. CR-03 specifies the research crosswalk and minimal comparison (reference items LR14, LR15 and LR34). MINI-05 supplies scoped controls for this comparison: M02/M03 demonstrate risks of confusing a description with its event or a shared object with part-of; M04 preserves a causal versus temporal distinction; M05 leaves report-to-specific-proposition binding unverified. Use the recorded MINI-05 results, separating semantic evidence from structural acceptance. No catalog entries are promoted by this note.

## Research note — endpoint planes and UMR document dependencies (S01)

[LR36, Coreference/Temporal/Modal Dependency](https://umr4nlp.github.io/web/UMRSchemaPages/Document-Level-Graph.html) distinguishes entity/event identity, event/time relations and cognizer–target assessments. Normalize direction from the actual version and endpoint meaning, not the spelling of a relation: in the June 2025 reference, `(L :before R)` means R precedes L, and `(L :contained R)` places R temporally inside L. The subset convention requires further version-specific confirmation. A temporal interval inclusion is not necessarily event-part membership. A UMR role, local variable reference or modality attribute is not necessarily an atom-to-atom vector. V03/V04/V06/V07 are conditional analytical candidates only after endpoint resolution, scope and direction checks. Modal commitment does not prove source support. [LR40, modal attributes](https://umr4nlp.github.io/web/UMRSchemaPages/Modal-Annotation.html) also distinguishes a particular reporting/modal predicate from the holder of commitment; this motivates revisiting the **existing** M05 content-binding gap, not creating a new relation type now.

S01 provides a preliminary crosswalk (internal); S02 will audit exact directions, explicit/inferred status and molecule closure. V01–V23 and proposed YAML unchanged; no runtime certification or new experiment.


## Research note — S02 normalized endpoints and relation policies

The UMR vector crosswalk (internal) is an analytical comparison, not a change to the proposed catalog. Normalize UMR document-level temporal argument order before projecting V03; temporal `:depends-on` denotes a time anchor, not V11. Interval containment does not establish V07. Entity coreference may be represented by a shared entity reference; reviewed event identity may use a shared event reference rather than all-pairs V06 links, and does not entail V21. V08/V09 can preserve required context but do not by themselves prove a binding from a particular report occurrence to its precise proposition or operator scope (MINI-05 M05). V15/V19 require their own matched scope/attribution evidence. V22/V23 cannot promote semantic equality or establish molecule closure. Evaluate typed direction, inverse, endpoint role and evidence before grouping; count reciprocal halves as one relation. All V01–V23 and YAML unchanged. The S02 report and molecule design notes are internal.


## Research note — S03 relation fidelity, explicit and derived links

[AnCast++ (LR34)](https://aclanthology.org/2025.findings-acl.1008/) motivates separate evaluation of node correspondence and document relation families. In Noopedia a proposed audit unit is one canonical logical vector with exact eligible endpoint addresses/roles, type, direction, scope and group/operand identity. Normalize an approved inverse (e.g. FOLLOWS(B,A) = PRECEDES(A,B)); reciprocal half-link integrity is a separate B check and neither mirror is independent evidence. Incorrect identity, scope or attachment is not rescued by a correct label. Preserve explicit/derived provenance: compare explicit and closure-equivalent views separately, only under independently justified composition rules and compatible scope. Never infer arbitrary transitivity from connectivity, especially for overlap, causal, context, contradiction and topical links. Evaluate source support and completeness outside graph alignment, report unknown and N/A separately, do not use a single score to authorize links. S03 evaluation proposal (internal) is DOC_ONLY and NOT_RUN; no change to V01–V23 or the YAML catalog.


## S06 research note — point roles, intervals and temporal scope (2026-11-25)

LR19 MATRES `BEFORE(A,B)` compares starts, whereas the June 2025 UMR reference LR36 uses right-to-left temporal arguments. Neither label establishes the endpoint semantics of V03 by itself. A start-before relation is compatible with disjoint, intersecting or nested intervals; clarify the frozen V03 comparison role before conversion (`CONTRACT_AMBIGUITY`, not a new V-ID). V04 requires supported overlap under a compatible frame and is not transitive; V05 requires a documented world transition of the same resolved referent/property, not source revision. Equal starts do not imply V06 or V21; interval inclusion does not imply V07; order does not imply V01. No automatic closure across incompatible modal/attribution contexts. Preserve explicit versus derived provenance, and count reciprocal halves as one logical relation. Reuse documented MINI-05 M03/M04/M07 and MINI-04 state-transition findings in their tested scope. Analysis and proposed residual controls (internal), crosswalk (internal). No YAML/catalog promotion, transitivity flag change or runtime certification.


## S07 research observation — qualification, priority and exact targets (non-normative)

LR01 §§4.2.1, 4.4: `Override` relates a higher-priority rule to a lower-priority rule, whereas context associations may target a precise component. Preserve the existing forward/inverse pairs: V08 qualifier→qualified atom; V09 dependent→required context; V10 rule→antecedent; V11 conclusion→joint premises; V16 derived output→derivation inputs. V08 is not executable override; V09 does not establish exact report-content or operator-operand binding; V10 does not assert that its antecedent occurred. Do not split AND groups into independently sufficient rules. Inverse records are structural invariants, not independent support. A potential rule-to-rule domain RELATION is a design question (`CONTRACT_AMBIGUITY`), not a new vector kind. A changed derived conclusion is not automatically V05/V17/V18. V15/V19 require their existing scope/attribution semantics. See S07 report (internal), semantic crosswalk (internal). YAML V01–V23 unchanged; frozen support unverified.


## S08 research synthesis — precise endpoints and molecule policies (non-normative)
UMR-to-molecule map (internal) consolidates LR14/15/36/34. Normalize the *semantic* orientation of temporal roles, not surface labels or TC²'s internal `r`; V03 start-vs-end/interval contract remains ambiguous, V04 non-transitive; temporal depends-on is not V11. Distinguish entity/event refs, claim equivalence, domain predicate, graph projection and evidence links. Exact report/operand binding is not generic V09 (M05). Mandatory, structural, contrast, weak and none are different uses; no merge from common entity or connected component, no all-pairs identity requirement. Strict explicit vs separately justified derived edge audit; one logical edge and separate reciprocal integrity, source support independent. All V01–V23 remain proposed, YAML unchanged; no new inference or grouping rule adopted.


## EXP-35 observation — A plausible relationship can carry the wrong address

[Partial EXP-35 evidence](research/am002-exp35-architecture-aware-atomization.md) includes one model-proposed V09 admitted at a root even though its intended target role belonged to a particular operand; the result expanded a molecular view to the enclosing alternatives. Technical admission and a source substring do not establish the occurrence, direction or meaning of a link. Candidate, licensed semantic link and traversable arc are different statuses. This does not revise the catalog or promote any relation type. [EXP-35-R1's scoped acceptance](research/am002-exp35-r1-occurrence-transport.md) keeps the exact intended use and physical carrier separate. Only one of 30 sidecar claims in the technically recovered inputs may attach a carrier in the bounded experiment; the other 29 remain withheld. The wrong whole-operand target was refused, not repaired. This does not extend the catalog or grant automatic authority, nesting, inheritance or identity.

## Research note — LIT-C: discourse labels are not domain relations

LR11/LR58/LR59 support examining the exact target of a discourse context, but LIST, ELABORATION, BACKGROUND and CONTRAST do not automatically establish AND, PART_OF_EVENT, mandatory dependency or CONTRADICTS. The restricted LR59 evaluation merges Cause and Explanation; this is not permission to merge V01 and V12. TEMPORAL requires an identified time host, not narrative adjacency; ATTRIBUTION needs the actual proposition binding (EXP-01 M05 remains scoped unresolved for the typed profile). Rhetorical markers or embeddings may propose candidates; evidence and exact role, direction, scope and status are still separate. See LIT-C crosswalk (internal). No change to V01–V23, YAML, frozen contract or candidate grouping policies.

**Non-normative evidence note.** In the R5 DEV study, single observation→claim did not satisfy joint support; RT01 also exposed inadmissible conditional and contextual endpoints. R6 retained a proposal that addressed the original joint operand in RT02, and R7 compact preserved that address. In RT01 the R6 composer nevertheless reversed two valid directed causal relations. Validate endpoint role and direction in the link, and again in the realized clause; this does not revise any vector definition.
