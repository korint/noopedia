# Noopedia — Atom Types, Properties, Links, and Vectors

**Architectural distinction · 9 December 2026.** An atom’s `form` describes the structure of knowledge. An object’s `template` and `type` classify its referent for research, editing and display. For the degree Celsius these are `TECH` and `measurement_unit`. [Admitted objects](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#atomic-object-identity-and-classification) require both classifications as atoms. Names and symbols are also atomic knowledge; indexes project them for lookup. The `type` tag in the [historical value profile](research/atomic-input-and-unit-objects-review-2026-12-09.md) instead described a value.

The [open object-type catalog and Knowledge Tree](OBJECT_TYPES_AND_KNOWLEDGE_TREE.md) illustrates domain relations with `studied_in` and `subdomain_of`. These proposed predicates neither add to the ten templates nor extend the [five expression forms](ATOM_SPECIFICATION.md#1-five-fixed-shapes). Their semantic signatures remain unregistered.

## Comparative semantics — research boundary

Surrounding statements may establish whether a date describes an occurrence, a state’s validity, an observation or a report. A duration is distinct from the interval it measures. Modality and scope likewise require interpretation in context. LegalRuleML, AMR/UMR, MinIE and OWL-Time supply comparisons, not rules for the Noopedia grammar.

## Purpose and evidence status

This research taxonomy compares the [five planes](#1-five-different-planes-must-remain-separate) with the historical implementation examined in [Atom Model Reconstruction R1](#11-source-traceability-and-limits). The field inventories and YAML are design sketches. Use the [R2 specification](ATOM_SPECIFICATION.md) for new examples.

The criterion for a compact representation is whether readers can recover the intended distinctions and their source dependencies. An omitted role may reflect a converter error, a limitation of the representation or a reader defect. Test these [separately](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#representation-and-converter), including whether an editor can correct the omission.

### What R1 actually found

| Existing mechanism | Verified in R1 as | It is **not** |
| --- | --- | --- |
| Factory `template_data` | Schema-checked attribute/value container | A complete ontology of atom types |
| Factory `graph_edges` | Schema-checked subject–relation–object container | A closed vocabulary of relations or semantic role checks |
| Factory `unmapped_claims` | Textual preservation/routing bucket | A distinct logical kind of knowledge |
| `SAS` (code name `ass`), `CIN`, `SPP` | Separate source assertion, contextual interpretation, and normalized proposition records in an S1/INT implementation line | One physical record called an atom, or evidence that the factory and S1 are integrated |
| `proposition_relation` | `TEMPORAL_UPDATE` and `CONTRADICTION` in the examined S1 path | A complete catalog of semantic, causal, logical, or interpretive relations |
| V5.4-C `semantic` envelope | Executed **experimental** fields for subject, predicate, object, polarity, modality, attribution, time bindings, qualifiers | A production schema; V5.5 did not integrate it |

R1 counted six distinguishable record shapes or link kinds, not six semantic atom forms. The ten templates `BIO`, `CHRONOS`, `TOPO`, `LOGOS`, `TECH`, `ART`, `ORG`, `ETHNOS`, `PHENOMENON` and `ARTIFACT` classified the described entities. The examined Factory accepted free strings for `attribute_code` and `relation_type`; R1 found no complete predicate or attribute dictionary.

In the V5.4 comparison, structured-envelope arm C preserved 71.6% of 210 inventoried source propositions on average, versus 78.9% for improved-prompt arm B. Arm C also had more polarity, modality and attribution errors and a 3.1% unsupported-record rate. Additional structure did not improve preservation in this comparison.

---

## 1. Five different planes must remain separate

1. **Statement form:** what shape of proposition is being expressed (attribute, relation, event, rule, composition).
2. **Predicate and argument roles:** which property or relationship is asserted, and which entity/value fills each role.
3. **Scope and qualification:** which expressions negation, modality and attribution govern; which time, conditions, comparison basis or uncertainty apply to a binding.
4. **Evidence and proposition links:** which source version supports what, how interpretations and propositions are connected, and which typed semantic vectors relate scoped claims.
5. **Coordinates, embeddings and projections:** spatial or temporal values, optional learned retrieval indexes, graph layout, and perspective-specific renderings. These are not semantic vectors; none establishes truth.

A single atom can carry several operators, have multiple source attestations, participate in several link networks, and be projected into many views. None of those necessarily introduces a new statement form.

## 2. Proposed statement-form taxonomy

The [five forms](ATOM_SPECIFICATION.md#1-five-fixed-shapes) retain the AM001 baseline. Their sufficiency across domains remains an empirical question. The table pairs their working fields with historical R1 observations. The latter describe earlier capabilities, not R2 implementation status.

| Form | Structure | Essential meaning | Working fields beyond `form`, root ID and evidence | Historical R1 observation |
| --- | --- | --- | --- | --- |
| `ATTRIBUTE` | Basic | Property, measurement, classification or state | `p`, `roles` including `subject`, one `v` | Factory `template_data` approximated this shape; S1 could store an attribute-like proposition |
| `RELATION` | Basic | Relation with directed or symmetric participant roles | `p`, `roles` | Factory `graph_edges` was binary; edges between secondary entities could be demoted. S1 could store relational propositions |
| `EVENT` | Basic | Occurrence, action, change or process | `p`, `roles` | `CHRONOS` and `PHENOMENON` were entity templates; no distinct claim-level event form was found |
| `CONDITIONAL` | Composed | A dependency that does not independently assert either branch | `if`, `then` | V5.4-C’s `modality=conditional` label did not encode the structure |
| `COMPOUND` | Composed | Conjunction, inclusive disjunction or negation | `op`, `args` containing nested expressions | No claim-level structured representation was found |

### 2.1 ATTRIBUTE

Examples: “The bridge is approximately 340 metres long”; “The laboratory was closed in 1990”; “The material is steel.”

A property binds a subject to a value, including any units, applicability interval and comparison basis. Preserve stated exactness or approximation separately from measurement uncertainty and reported precision. A state can be a property when it requires no separate event structure. A second value may reflect another date, measurement method or legitimate alternative rather than a correction.

### 2.2 RELATION

Examples: “A is located in B”; “X translated work Y”; “School A influenced thinker B.”

**Semantics:** a predicate with typed argument roles; at least two participants for a conventional binary relation. The logical design should allow *n-ary* roles without pretending that all events and explanations are faithfully reducible to an unqualified binary edge. Preserve direction where the roles are directional, and preserve genuinely symmetric relations where the meaning warrants it. An inverse relation requires an explicitly registered inverse policy; reversal is never assumed safe. Neither serialization order nor a participant collection entails symmetry, transitivity, all-pairs expansion or distribution. An assertion about a pair jointly does not by itself assert the same thing of either member separately.

`RELATION` includes propositions where both endpoints are **secondary entities** relative to the source article. An extractor must not attach them silently to the article subject or exile them permanently as unstructured text.

### 2.3 EVENT

Examples: “Organization A built bridge B from year X to year Y”; “A council announced a possible reopening”; “A person moved from city P to city Q.”

`EVENT` represents an occurrence with named roles, such as `agent`, `patient`, `instrument` or `location`. Preserve temporal bounds, phases and results where supported. The occurrence can also have a separate object identity. A process can be an occurrence with duration; a change can relate two states. Neither requires another expression form.

For an announcement about a possible future event, distinguish the announcement from its content. Preserve the attribution and possibility without asserting that the predicted event occurred.

### 2.4 CONDITIONAL

Example: “If rainfall exceeds the threshold, the gates are closed.”

**Semantics:** `IF` (antecedent) → `THEN` (consequent), with a statement about that dependency, **not** unconditional evidence that it rained or that the gates closed. The condition may be a proposition or a structured comparison. Record the operator's scope, qualifying expressions, and whether the conditional is a norm, prediction, generalization, or observed mechanism; do not silently convert it to material implication or real-world causality.

### 2.5 COMPOUND

Examples: “Either A or B”; “Both A and B”; “Not (A and B)” versus “(Not A) and B.”

**Semantics.** A COMPOUND contains nested expressions and their logical operator. A source can assert a disjunction without asserting either alternative separately. In the current writing profile the operands are expressions. A link to an earlier claim can be a semantic argument in one of those expressions.

### 2.6 Not fundamental statement types

- `UNMAPPED` / `AUXILIARY`: **processing state** for a meaningful claim not yet safely mapped. Preserve the original claim, evidence, and any known endpoints; do not treat it as a permanent semantic class.
- Denial, possibility, reporting, approximation and disagreement have separate meanings. Use scoped polarity or logic, modality, a report event when warranted, numeric qualification or a separately supported challenge as appropriate.
- `DERIVED`: **derivation provenance**; any resulting claim still has one of the ordinary statement forms.
- A research question records an information need. An explicit source statement that a value is unknown can use the proposed `{"unknown":true}` in an ordinary ATTRIBUTE. An absent assertion leaves that slot unfilled.
- `BIO`, `ARTIFACT`, `CHRONOS`, etc.: entity or topic templates, not atom forms.
- `SPP`: durable normalized-proposition role in the examined S1 line, not a sixth semantic form.

### 2.7 Expression families: coverage checklist, not additional storage kinds

The historical checklist groups 18 families by the distinctions a reader must recover. Its feature labels describe conceptual options, not additional R2 operators.

| Family | Primary form / feature |
| --- | --- |
| 1. Qualitative attribute | ATTRIBUTE + typed value |
| 2. Quantity and measurement | ATTRIBUTE + quantity, unit, precision |
| 3. Classification and membership | ATTRIBUTE or RELATION + taxonomy policy |
| 4. Location and containment | RELATION + place referent or geometry |
| 5. Part–whole and possession | RELATION, context/time |
| 6. Binary action relationship | RELATION + roles |
| 7. Multi-participant event | EVENT + role list |
| 8. Ongoing state/process | ATTRIBUTE or EVENT + valid interval |
| 9. Transition or change | State/event claims plus time/update relation |
| 10. Temporal ordering | RELATION between events, `BEFORE`/`AFTER` |
| 11. Causation | Typed causal predicate/link with independent support |
| 12. Comparison | ATTRIBUTE/RELATION + comparator and comparison base |
| 13. Conditional rule | CONDITIONAL + antecedent/consequent |
| 14. Conjunction or disjunction | COMPOUND + explicit logical scope |
| 15. Negated claim | Any form + polarity and negation scope |
| 16. Modal or hypothetical claim | Any form + modality |
| 17. Attributed statement or historical belief | Claim about a claim + attribution/actor/time |
| 18. Derived/inferred statement | Any form + derivation link and premises |

This table is a **test of coverage**, not a claim that the design already handles each family correctly.

### 2.8 Short examples of the remaining forms

The earlier taxonomy described conceptual roles with names such as `property`, `predicate`, `event_type`, `event_ref`, `antecedent`, `consequent`, `operator` and `component_claim_refs`. These labels describe the older design, not required packet keys.

These synthetic sketches use historical YAML notation and local references. The abbreviated provenance illustrates where real source claims need support. For current syntax, including nested `args` rather than `components`, see the [worked R2 examples](ATOM_WORKED_EXAMPLES.md).

```yaml
# RELATION: both endpoints are secondary entities of an unrelated article.
form: RELATION
predicate: {source_surface: "translated", registry_status: unresolved}
arguments:
  - {role: agent, kind: ENTITY_REF, ref: synthetic:translator}
  - {role: theme, kind: ENTITY_REF, ref: synthetic:book}
provenance: {source_version_ref: synthetic:ver:2, evidence_refs: [synthetic:span:2]}
```

```yaml
# EVENT: an announcement of a POSSIBLE future action, not proof of that action.
form: EVENT
event_ref: synthetic:announcement:event
predicate: {source_surface: "announced"}
arguments:
  - {role: speaker, kind: ENTITY_REF, ref: synthetic:council}
  - {role: reported_content, kind: PROPOSITION_REF, ref: synthetic:possible-reopening}
operators:
  event_time: "2040-05-12"
  reported_content_modality: possible
provenance: {source_version_ref: synthetic:ver:3, evidence_refs: [synthetic:span:3]}
```

```yaml
# CONDITIONAL: P and Q are expression components, not asserted events.
form: CONDITIONAL
antecedent: synthetic:expression:rain-above-threshold
consequent: synthetic:expression:gates-closed
conditional_force: source_statement
provenance: {source_version_ref: synthetic:ver:4, evidence_refs: [synthetic:span:4]}
```

```yaml
# COMPOUND: this does not imply that either branch is independently established.
form: COMPOUND
operator: OR
components: [synthetic:claim:A, synthetic:claim:B]
logical_scope: entire_disjunction
provenance: {source_version_ref: synthetic:ver:5, evidence_refs: [synthetic:span:5]}
```

In a future implementation, `PROPOSITION_REF` in an `EVENT`, `CONDITIONAL`, or `COMPOUND` expression must **not** mean that the referenced content has been independently admitted as a world fact. It may be a merely *mentioned*, hypothetical, attributed, or unresolved expression.

---

**ASTRA-R2 qualification.** The five existing forms are retained as expression profiles, not an exhaustive semantic primitive basis. A typed two-constructor core and binary applicative encoding were equivalent on a limited finite fragment, conditional on signature, role, binding and occurrence preservation. No general expressivity, migration, extraction or learning advantage was demonstrated. Keep the distinction between root assertion and nested expression, instance identity and source-act identity.

## 3. Logical properties of an atom

**Literal content and use (proposal).** `TEXT` can be exact only with a bound representation; `STRUCTURED_VALUE` is a profiled formal/normalized value, not a byte-preserving claim; `QUANTITY` keeps typed magnitude, unit and uncertainty apart from its source spelling. Bind content/representation/evidence and exactness on the use, not by allocating a new atom or vector type per format. Keep HASH32/HASH64 as optional packed byte guards under the candidate exact expression profile, not logical atom properties that confer identity.

The candidate view groups properties by function. A group can describe the assertion, its evidence, an assessment or a derived view; the field names are not R2 keys.

| Group | Proposed conceptual fields | Distinction to preserve |
| --- | --- | --- |
| Identity | `local_atom_ref`, `form`, `schema_policy`, `normalization_state` | Preserve candidate identity separately from normalized proposition identity; never fabricate a canonical ID |
| Predicate | `predicate_id` or unresolved `predicate_surface`, predicate registry status | Do not normalize unknown synonyms by string similarity |
| Participants | `arguments[{role, value_kind, value/ref, source_surface, resolution}]` | Preserve role direction, participant multiplicity, and uncertainty |
| Value | `value.kind`, typed data, units/range/precision where relevant | Preserve the exact semantic type and qualifiers of a measured value |
| Polarity | `polarity`, `negation_scope` | Do not infer a positive assertion by silently removing negation |
| Modality | `modality.kind`, `modality_surface`, `modal_scope` | Do not turn possible/reported/alleged into established facts |
| Attribution | `attributed_actor`, `statement_kind`, `utterance_time`, `attributed_claim_ref` | Distinguish “actor asserted P” from P itself |
| Temporal | `valid_time`, `event_time`, `temporal_bindings[{value, bind_target}]` | Distinguish what date attaches to which assertion part |
| Linguistic realization (research candidate) | Original source language/surface, grammatical aspect and tense cues, event phase, possession/coreference and uncertainty | Preserve meaning-bearing English or other-language constructions without turning grammatical labels into ungrounded facts |
| Scope/logic | `qualifiers`, `conditions`, `quantifiers`, `comparisons`, `logical_scope` | Do not remove restrictions or attach them to the wrong proposition |
| Source provenance | source `DOC/VER`, representation/segment, `SAS` references, exact spans/digests/quotes | Every source-derived atom must trace to an identifiable source version and anchored evidence, or remain unresolved |
| Interpretive provenance | `CIN` references, normalization/extraction policy, `SPP` references (if admitted) | An interpretation must remain inspectable rather than becoming an unqualified world claim |
| Evaluations | semantic fidelity, source entailment, admission, independence, rights, world warrant as **separate dimensions** | A source-supported claim is not automatically true; extraction confidence is not truth confidence |
| Links | relation records to propositions, arguments, events, sources, or output obligations | Keep link domain, direction, constraints, and evidence explicit |
| History | source revision, interpretation revision, applicable supersession relations | Preserve earlier supported claims and why they changed |
| Presentation | contextual ranking, molecule membership, viewpoint, layout | These are **derived output data**, not permanent intrinsic importance or exposition order |

### 3.1 Typed value vocabulary (initial proposal)

For writing, use [the constructor table](ATOM_SPECIFICATION.md#2-values). Quantities take decimal strings, date detail follows the validated date, and grouped observations use records and collections. A bare string remains literal even when it resembles a number. `type` as a classification predicate stays separate from the historical scalar tag.

`ENTITY_REF`, `PROPOSITION_REF`, `EVENT_REF`, `TEXT(language, text)`, `BOOLEAN`, `NUMBER`, `QUANTITY(value, unit, precision, approximation, uncertainty)`, `RANGE(min, max, inclusivity, unit)`, `DATE/TIME`, `INTERVAL`, `GEO_POINT`, `GEO_GEOMETRY`, `CATEGORY_REF`, `COLLECTION`, and `STRUCTURED_VALUE`. No single type must be required where the source does not justify it.

For quantities, **the number alone is not the fact**: 340, “340 m”, “about 340 m”, and “340 ± 5 m” have different meanings. If a source only supports a prose value, preserve the prose and mark the numeric parse unresolved rather than inventing precision.

Geospatial positions need a named coordinate reference frame and, where relevant, a celestial body and epoch; `lat,lon` without metadata cannot be silently treated as universal. Geographic and astronomical positioning is a value/projection issue, not a new atom form.

### 3.2 Argument roles

Minimum role catalog to explore: `subject`, `property_value`, `relation_target`, `agent`, `patient`, `recipient`, `instrument`, `location`, `source_location`, `destination`, `time`, `event`, `theme`, `experiencer`, `speaker`, `reported_content`, `condition`, `consequence`, `comparison_base`.

The role catalog is a **candidate vocabulary**, not an assertion that all roles currently occur in schemas. Each predicate must declare its allowed roles, arity/cardinality, inverses (if any), and type constraints. A role missing from the source must be left unresolved rather than guessed.

### 3.3 Polarity, modality, and source stance are not interchangeable

- **Polarity:** whether a proposition is affirmed or denied, with its scope (“not all” ≠ “none”). R1 observed mainly lexical Factory encodings (`does_not_*`), a structural S1 `polarity` slot (`pos` in fixtures) and V5.4-C’s `affirmed|negated`. It found no shared mapping.
- In the historical V5.4-C and S2.1 experiments modality labels included such readings as `asserted` and `reported`. Use the [working stance rules](ATOM_SCOPE_AND_QUALIFICATIONS.md#3-modality-estimates-and-unspecified-holders) for new examples.
- **Source stance:** the source’s relationship to a proposition. The examined S1 contract permitted `SUPPORTS|CONTRADICTS|REPORTS`. `REPORTS` must not become `SUPPORTS`, and `SUPPORTS` does not establish world truth.
- **Assessment status:** the evaluator's view of source entailment, admission and independent origins; it is a separate set of decisions, not a modal operator in the source.

### 3.4 A minimal conceptual atom instance

This historical YAML sketch separates assessment from attribution. Its numeric `value`, operators and `null` placeholders are not R2 value syntax.

```yaml
# SYNTHETIC research illustration — NOT a factory/S1 runtime schema.
local_atom_ref: draft:atom:bridge-length
form: ATTRIBUTE
predicate:
  id: null
  source_surface: "was approximately 340 metres long"
arguments:
  - role: subject
    kind: ENTITY_REF
    ref: synthetic:bridge
  - role: property_value
    kind: QUANTITY
    value: 340
    unit: m
    approximation: approximate
    uncertainty: null
operators:
  polarity: affirmative
  modality: asserted_by_source
  valid_time: {kind: unknown}
  attribution: null
  qualifiers: []
provenance:
  source_version_ref: synthetic:version:1
  sas_refs: [synthetic:sas:1]
  cin_refs: [synthetic:cin:1]
  evidence_refs: [synthetic:span:1]
normalization:
  spp_ref: null
  state: candidate_not_normalized
assessment:
  source_entailment: not_assessed
  world_warrant: not_assessed
```

This example does **not** mean the bridge was really 340 metres long, or that `asserted_by_source` is an accepted runtime enum. It only demonstrates the fields that need to survive if the source expresses them.

### 3.5 Natural language as semantic syntax — the English/programming-language analogy

**Research analogy, not ontology:** an English sentence can be analyzed *as if it were source code*, because constructions such as `if`, `not`, `some`, `her`, `will`, `was ...-ing`, `started` and `finished` constrain how a claim is interpreted. English itself remains a **natural language**, not a formal programming language. The purpose is to preserve semantic operators while mapping source expressions to the five existing atom forms, roles, qualifiers and evidence. No new canonical fields or atom kinds are adopted here.

| English contrast | Meaning-preserving property / constraint |
| --- | --- |
| `Mary's blouse was getting wet` / `Mary's blouse got wet` | Possessor = Mary; ongoing change versus completed change of state; do not reduce both to `is_wet` |
| `The wind started blowing` / `The wind was blowing` | Onset versus ongoing process; do not discard `starts` in reconstruction |
| `They finished reading` / `They were reading` | Completion versus an ongoing action; distinguish phase from grammatical tense |
| `People recommend it` / `People recommended it` | Present versus past reference; never write `past` into a fabricated day-precision `DATE` |
| `If strong wind begins, ...` | Keep condition, intensity, beginning and prediction in scope; do not assert that the condition happened |
| `Her blouse` following `Mary` | Resolve the possessor only where context supports it; do not invent `CAUSE_TO` from adjacent sentences |

A proposed semantic intermediate representation may need to retain **surface tense/aspect** separately from **event phase**, **time reference**, and **state transition**, alongside original spans and unresolved alternatives. First test whether existing properties and roles already carry each distinction. Candidate `phase`, `tense_form` or `change_of_state` annotations are **not implemented or approved by this paragraph**. See the worked note the internal *Natural Language as Semantic Syntax — English Example* note, including how an atom about the analogy itself differs from falsely classifying English as a programming language.

---

## 4. The predicate and property registry

[EXP‑32](RESEARCH_TESTS_AND_RESULTS.md#am002-exp32) tested one closed typed alias for a market-quotation argument colliding with a LAB reserved name. Matching a key or textual value alone cannot identify a semantic role or license renaming a citation; this was not a new universal predicate convention.

A finite set of atom **forms** does **not** imply a finite set of world predicates. `height`, `located_in`, `authored`, `translated`, `believes`, `before`, and `caused_by` have different argument and validity rules. R1 found no complete canonical predicate registry.

Each registered predicate should specify, initially as **documentation rather than code**:

| Proposed field | Meaning |
| --- | --- |
| `predicate_id` | Stable, language-neutral identifier, once approved |
| `definition` | Meaning in ordinary language, including exclusions |
| `form_compatibility` | ATTRIBUTE / RELATION / EVENT / CONDITIONAL / COMPOUND as appropriate |
| `roles` | Role names, type constraints, optionality, min/max cardinality |
| `direction` | Orientation of arguments; inverse predicate ID only if justified |
| `value_type` | Numeric, unit-bearing, entity, temporal, spatial, category, etc. |
| `temporal_behavior` | Static, time-bounded, repeated, multivalued, event-dated |
| `polarity_and_modality` | Applicable operator/scoping rules, not ad-hoc negated verb names |
| `equivalence_relations` | `EXACT_EQUIVALENT`, `INVERSE`, `BROADER`, `NARROWER`, `RELATED`, or `UNRESOLVED`, each justified |
| `evidence_requirements` | What source text must establish to use this predicate |
| `examples_and_counterexamples` | Positive and hard negative cases |
| `registry_status` | Candidate / reviewed / accepted; change history |

**Do not infer synonymy from morphology.** The R1 frozen outputs contain `believe_in`/`believes_in`, `authored`/`composed_by`, and `included_in`/`excluded_from`/`present_in`. These cannot simply be merged or reversed by string manipulation; different predicates may have different role direction, polarity, scope, or strength.

A registry should be extensible: an unknown but well-supported predicate must be representable as a **candidate** with its source surface and evidence, not deleted for lacking an enum. A registry entry is **not** world evidence.

---

## 5. Links: four non-interchangeable domains

The word *link* is ambiguous. A source citation, a world relation, a logical relationship between propositions, and a presentation connection have different truth conditions and must never share an untyped `edge` field.

### 5.1 Source and attestation links — implemented counterparts

| Relationship / data path | R1 evidence | Meaning |
| --- | --- | --- |
| `DOC → VER → representation → SEG/SAS` | S1 `schema.sql`; SAS (`ass`) byte span and quote digest | Exactly which captured source version contains the text |
| `SAS ↔ CIN` (`cin_ass`) | S1 `store.py`, CIN requires at least one SAS | Which source assertion an interpretation depends on |
| `CIN → SPP` via support and normalization | S1 `support(spp,cin,ass,ver,stance)` | Which interpretation/attestation relates to the proposition |
| `support.stance` | `SUPPORTS`, `CONTRADICTS`, `REPORTS` | What the source does **relative to the proposition**, not an absolute world-truth rating |
| `source_reference` / `document_link` / `candidate` / `resolution` / `quote_match` | S1 source registry | Citation and document relationships, including potentially dependent sources |
| `selection → obligation → output_binding` | S1 output path | How a generated statement is bound to a selected proposition and particular attestation |

SAS denotes a source assertion. The S1 table `ass` stored its anchor.

### 5.2 Links between normalized propositions

A `ref` selects an object, `part` selects a value binding, the proposed `atom` selects an expression in a fixed revision and `e` supplies documentary support. A citation cannot imply agreement. A [challenge to a commission decision](ATOM_WORKED_EXAMPLES.md#committee) is an asserted event that needs its own warrant. No additional inverse predicate has to be written into its target.

The following names belong to the design proposed after the R1 audit. For example, `CAUSES` here is a proposed proposition link. The [vector catalog](ATOM_VECTOR_RELATION_CATALOG.md) separately describes `CAUSE_TO` and its converse. Similar names do not establish an executable mapping.

| Proposed link kind | Direction | Already in R1 implementation? | Meaning and guard |
| --- | --- | --- | --- |
| `TEMPORAL_UPDATE` | old → new | **Yes, S1** | A defined correction/update relation under the existing identity policy; not valid for every differing value |
| `CONTRADICTION` | symmetric concept; stored as directed endpoints | **Yes, S1** | Genuine incompatible propositions under comparable scope, referents, time, modality and quantification |
| `DERIVED_FROM` | derived → premise | **No (proposal)** | Explicit derivation dependency, method, assumptions, and all premises; not a second independent source |
| `ENTAILS` | premise → conclusion | **No (proposal)** | A justified inferential relationship under declared logic/context; not mere lexical similarity |
| `CONDITION_OF` | antecedent → consequent / conditional record | **No (proposal)** | Conditional dependency; must not assert either endpoint as an actual event |
| `TEMPORALLY_PRECEDES` | earlier event → later event | **No (proposal)** | Temporal order, never automatically `CAUSES` |
| `CAUSES` | cause → effect | **No (proposal)** | Causal claim only with evidence appropriate to that strength |
| `REFINES` / `RESTRICTS` | narrower claim → broader claim | **No (proposal)** | Scope qualification; does not establish both claims as true |
| `ALTERNATIVE_INTERPRETATION` | interpretation ↔ interpretation | **No (proposal)** | Competing supported readings, without fabricated resolution |
| `ABOUT_SAME_REFERENT` | claim ↔ claim | **No (proposal)** | Shared grounded referent; not equivalence of propositions |
| `PART_OF_EVENT` | subevent → event | **No (proposal)** | Merological event relation, with source or derivation evidence |

The exact names beyond the two implemented kinds are **research vocabulary**, not instructions to extend `proposition_relation` or create tables. Some proposed edges are more naturally *ordinary propositions* with typed predicates; a single logical relationship must not be duplicated as two independent facts merely to create a graph edge.

### 5.3 Entity-to-entity relations and event roles

`located_in`, `part_of`, `wrote`, `translated`, `built`, `influenced`, `caused` and other domain relationships are **predicate instances whose arguments happen to be entities or events**. They are not meta-links that automatically express agreement or contradiction between source claims. A relationship between two secondary entities is as semantically eligible as one involving the article subject.

All role edges need direction and referent identity. “Book X was authored by Y” and “Y authored book X” may be equivalent only under an explicitly registered inverse mapping and identical scope. A role reversal is otherwise a fidelity defect.

### 5.4 Interpretation, viewpoint, and composition links

Perspective-specific readings (e.g., official USSR and US accounts of the same event), historically held beliefs, interpretation candidates, and unresolved referents belong to an **interpretive layer** with explicit actors and source contexts. A belief can be historically real as a *belief* even when its content is false.

Molecule membership, section inclusion, narrative order, chosen emphasis and visual graph-layout connections belong to a **presentation plan**. They depend on purpose and template; they are not durable facts about the world. No atom receives a permanent narrative order or globally fixed rank.

### 5.5 A proposed minimal link record

```yaml
# SYNTHETIC link-view illustration, not an existing S1 table.
link_ref: draft:link:1
link_domain: proposition_relation
kind: TEMPORALLY_PRECEDES
from: synthetic:event:fire
to: synthetic:event:evacuation
direction: from_to
semantic_scope: {kind: event_order}
evidence_refs: [synthetic:span:2]
origin: source_asserted
verification: not_assessed
```

A simple *arrow* is insufficient. Every link should identify its domain, endpoint types and roles, scope, grounding, and whether it is asserted, inferred, uncertain, or computed for visualization.

---

## 6. Vectors: what the term can and cannot mean

**R1 does not identify an implemented general-purpose atom vector or embedding contract.** Its confirmed `lat/lon` value type and directed graph endpoints should not be described as an embedding system. Noo-View's sphere or a map does not imply every atom has a permanent three-dimensional position.

A **semantic vector** is an oriented relation with a declared type, precise endpoints, scope and warrant. Symmetric relations can still be traversed in either direction under the declared policy. Keep semantic vectors distinct from these numerical and presentation families:

| Family | Representation | Purpose | Identity / evidence rule |
| --- | --- | --- | --- |
| **Geographic / planetary coordinates** | Point/geometry with frame, body, units, epoch/precision | Location and Noo Atlas rendering | Position belongs to an entity/event or measurement; it must be source-grounded or explicitly computed |
| **Temporal coordinate / interval** | Date, interval, precision, calendar, time role | History and chronology | Distinguish valid/event/utterance/publication/capture/review times; never float a date to another argument |
| **Semantic vector** | Typed edge between exact endpoints with named roles, orientation and scope | Semantic navigation or composition | Not a numeric vector; a reverse traversal is not a second assertion |
| **Semantic embedding** | Numerical vector with model ID, model version, dimension, normalization, target-content digest, creation details | Similarity search, candidate discovery, clustering | **Derived index, not a fact**. Similar embeddings do not prove identical propositions, entailment, independence or truth |
| **View/layout vector** | Derived 2D/3D coordinates for a chosen visualization/configuration | Noo-View graph, sphere, radial layout | Computed per layout/perspective; never a canonical attribute of the atom |
| **Perspective projection** | Named viewpoint/selection policy and contextual axes, optionally encoded as coordinates for a given UI | MPOV, time/space/semantic comparisons | Viewpoint is not a world-truth score and does not change source content |
| **Epistemic dimensions** | Separate statuses for source entailment, admission, origin independence, warrant | Filtering and responsible explanation | Keep each axis distinct; do not collapse to a universal scalar `truth_vector` |

### 6.1 Proposed metadata for an optional embedding

An embedding index entry should identify **exactly what was embedded** (source quote, resolved proposition, entire contextual interpretation, entity description, or molecule). At minimum: `target_kind`, `target_ref`, `target_content_digest`, `model_id`, `model_version`, `dimension`, `vector_format`, `language`, `normalization_method`, `created_at`, and the numeric values or storage reference. On source/interpretation revision, the corresponding embedding becomes stale and must be rederived.

An embedding can suggest candidates to compare. It **must not** silently normalize predicate synonyms, merge contradictory propositions, identify referents, or establish source independence.

### 6.2 Spatial, temporal, and semantic axes are not one coordinate system

A source may state *when* a building was constructed, *where* it stood, *who* described it and *how* its meaning changed. Those are different data relations. A visualization can project them together, but it must preserve the original binding of each datum and expose which axes are observed, inferred or merely rendered.

For Noo Atlas, coordinate reference systems, planetary body, longitude conventions and datum/epoch may matter. They should be defined by the geospatial layer, not fixed into the universal meaning of an atom.

### 6.3 Relation direction versus motion vectors

`A → authored → B` is a **directed semantic edge**, not a geometric arrow specifying movement or force. Likewise `TEMPORAL_UPDATE` points from an older proposition to a newer proposition; this is not necessarily a spatial or semantic embedding displacement. Avoid inferring a numeric vector from either edge type.

---

### 6.4 Priority research: UMR and semantic vectorization

Investigate UMR's local and document-level graphs as an external reference for constructing typed directed links between Noopedia atoms. Coreference, temporal and modal dependencies should be compared at their correct addressable endpoints, independently of numeric embeddings and visual projections. If embeddings are later studied, keep candidate retrieval and semantic acceptance separate. No graph format or new vector family is adopted by this research priority.

## 7. Identity, equivalence, multiplicity and updates

R1 documents the existing INT-04 matching rule:

```text
semantic_key  = canonical(subject, predicate, modality, polarity)
content_key   = canonical(subject, predicate, object, time,
                          modality, polarity, qualifiers)
```

Under that **specific** policy, changing object/time/qualifiers can supersede a matched proposition. This is an implemented update convention, **not** a demonstrated general law of logical atom identity.

For a multivalued predicate, the same subject may legitimately have multiple objects under the same modality and polarity: a person may have authored several works; a bridge may connect two places; a building may have different measurements at different times or by different methods. A new object is not necessarily a correction. Before asserting `TEMPORAL_UPDATE`, check the predicate's declared functional/multivalued cardinality, equivalent referents, effective time, and source context.

A safe research model distinguishes:

1. **Source occurrence:** a specific SAS span in a specific source version.
2. **Contextual reading:** a CIN attached to one or more source assertions.
3. **Normalized proposition content:** an SPP-like semantic claim with a declared identity/normalization policy.
4. **Logical atom view:** a non-durable projection combining eligible proposition content, interpretations, and evidence/assessment references.
5. **Revision relation:** an evidence-backed or policy-defined claim that one proposition updates another — not merely a changed field.

Do **not** introduce a new global ID algorithm before reviewing the existing `SEPARATE_PROPOSITION_V1` rule and counterexamples. A generated text, translated text, or reused claim does not add an independent source attestation.

---

**Joint meaning and context.** Where questions distinguish participant tuples, source support by event instance, or correlated readings, independently correct fields are insufficient. Preserve the joint assignment and test its recovery. V21 equivalence does not imply substitution in quotations, attributed belief or a different policy. A nested occurrence needs the applicable version, role path and binding environment; semantic caches must use the context relevant to their result. See the internal ASTRA-R2 observation determinacy notes.

## 8. Mapping the design to existing software

| Proposed logical component | Factory in R1 | S1 / INT in R1 | What remains unresolved |
| --- | --- | --- | --- |
| Attribute | `template_data` | SPP semantic tuple can hold attribute-like propositions | Predicate dictionary and unit/precision |
| Relation | `graph_edges`, `unmapped_claims` | SPP with referents and support | Secondary–secondary preservation, direction, n-ary roles |
| Event | CHRONOS/PHENOMENON **entity templates** | Can be represented as linked propositions | Distinct event referent/roles and phases |
| Conditional | Text in claim/narrative; V5.4-C `conditional` enum (rejected) | No `antecedent/consequent` structural field found | Expression structure and scope |
| Compound | Text | No claim-level expression AST found | Conjunction, disjunction, quantification and negation scope |
| Modality / attribution | Primarily free text and prompt rules; weak drift warnings | SPP has `modality`; one CIN path hardcodes modality/attribution | Reliable preservation without repeating V5.4-C's costly unsuccessful strategy |
| Valid time / temporal binding | `validity` window | Single `time` value in SPP semantic | Multiple dates and the correct binding target |
| Source evidence | quote + segment anchoring, deterministic repair | SAS byte span/digest, CIN/support chain | Defined, tested adapter between factory and S1 |
| Semantic links | Relation claims, but no atom-to-atom meta-relations | `TEMPORAL_UPDATE`, `CONTRADICTION` | Logic, derivation, causality, interpretive links |
| Vectors | Coordinates appear as typed values | No general embedding contract found | Separate geospatial/embedding/layout contracts, if needed |

An integration must preserve the *full source meaning* even if the normalized proposition remains unresolved. A factory record must not automatically be promoted to an accepted SPP merely because it passes a JSON schema or has an anchored quote.

---

## 9. Negative control requirements before adopting the model

The R1 report defined **NC01–NC12**. The following is a **design checklist**, not a claim that these controls have all been executed.

| Case | Forbidden semantic distortion | Property or link under test |
| --- | --- | --- |
| NC01 | “Did not own” → “owned” | polarity, negation scope |
| NC02 | “May have happened” → “happened” | modality |
| NC03 | “Researcher claimed P” → P accepted as fact | attribution, claim-about-claim |
| NC04 | “Owned until 1980” → owned unconditionally | valid time, binding role |
| NC05 | “If P then Q” → Q occurred | CONDITIONAL antecedent/consequent |
| NC06 | Builder and building exchanged roles | directed predicate roles |
| NC07 | “After P, Q” → P caused Q | temporal versus causal link |
| NC08 | `authored` / `translated` collapsed by lexical similarity | predicate registry, equivalence policy |
| NC09 | Ambiguous “he” assigned to a known actor | referent resolution, unresolved state |
| NC10 | Source reports/supports P → P is true | support vs independent warrant |
| NC11 | “Approximately 340 m” → exact 340, no unit | quantity and uncertainty |
| NC12 | Secondary–secondary relation lost or misattached | argument roles, lossless preservation |

R1 reported 49 selected offline Factory tests passing. NC05, NC07, NC09 and NC11 were among controls with partial coverage, no direct unit test or no execution. The batch did not establish general atomization quality, integrated SAS/CIN/SPP processing or TS001.

---

## 10. Decisions to make before TS001 data construction

The proposed TS001 fixtures depend on explicit choices about meaning, support and implementation. Unsettled assumptions must remain visible when interpreting any future result.

| Topic | Proposed starting point | Open design question |
| --- | --- | --- |
| Atom forms | Use the five AM001 reference profiles as a testable baseline | Whether a distinguishing case warrants changing the vocabulary or choosing a different runtime encoding |
| Unmapped claims | Preserve as candidates with evidence, do not treat as a final atom type | How and when to promote them to structured representations |
| Properties | Explicitly inventory meaning-bearing operators, especially time/units/modality/attribution | Minimal safe contract and schema mapping |
| Predicate registry | Add a candidate registry and declared role/direction rules; do not prematurely close extraction | Canonical identifiers and reviewed equivalences |
| Links | Keep evidence, world, proposition, interpretation and presentation links separate | Minimal set of new executable relations, if any |
| Vectors | Keep embedding and layout as **optional derived indexes**; keep space/time as typed data | Whether each is needed for TS001 (most are not) |
| Identity | Do not infer updates solely from matching subject+predicate | Functional/multivalued predicates and time-scope policy |
| Source integrity | Exact source version + recoverable span/digest or explicit unresolved state | Reuse the actual SAS/CIN/SPP contracts without fiction |
| Testability | Preserve NC01–NC12 as counterexamples for the eventual fixture | New test runs are pending, not already PASS |

### Minimum pre-TS001 specimen set (illustrative only)

Before running TS001, specify at least one fully worked, source-anchored candidate for each basic form and one hard counterexample per meaning-bearing operator. Cases should include a multivalued predicate, an attributed possible event, a time/condition distinction, a quantified measurement, a true contradiction and a mere difference in reporting scope. Freeze the *model description* and fixture semantics for review; only then evaluate implementation.

**TS001 · `NOT_RUN`.** The proposed test asks whether unordered, source-grounded knowledge can be assembled into new narratives. Future changes to the input model must remain distinguishable from the rules used to obtain earlier results.

## 11. Source-traceability and limits

The internal *Atom Model Reconstruction R1* audit comprises six reports:

- `01_IMPLEMENTATION_MAP.md` — three code lines, schema paths, SAS/CIN/SPP semantics and update keys.
- `02_ATOM_PROPERTIES_INVENTORY.md` — actual fields, types, validation, and experimental envelope.
- `03_V54C_COMPARISON.md` — why the V5.4-C schema extension was not selected and what was measured.
- `04_INITIAL_ATOM_TYPOLOGY.md` — the four proposed forms and predicate/link distinctions; this document refines the proposal by **excluding AUX as a fundamental form** and proposing two composed forms.
- `05_NEGATIVE_CONTROLS.md` — NC01–NC12, executed versus unexecuted coverage.
- `06_GAPS_AND_RECOMMENDATIONS.md` — missing semantics, identity, predicate registry, and integration gaps.

The R1 author inspected historical Factory extraction and gate definitions, S1 prototype schema and storage logic, INT-04 update logic, and frozen V5.4/V5.5 artifacts. Neither the R1 report nor this documentation includes the implementation files. Implementation assertions here are attributed to R1, not presented as a new source-code verification.

An addition must preserve a contrast that the baseline and its roles, operators and dependencies cannot express. A simplification must preserve those contrasts, including source warrant, with less machinery. Neither changes the frozen AM001 reference.

## Research note — UMR graph nodes and Noopedia assertions (S01)

[LR14, §2, Figures 1–2](https://aclanthology.org/2024.lrec-main.229.pdf) and [LR37, UMR File Format](https://ufal.mff.cuni.cz/umr-parsing/umr-file-format) distinguish local node identifiers, concept labels, participant roles, reentrancy and document dependencies. A UMR node may denote an entity, event, predicative expression or other semantic component; it is not automatically a source-supported atomic assertion. One node and its incident edges can contribute to multiple assertions; several nodes and scoped roles may be necessary for one assertion. Shared entity/event references do not establish claim equivalence. Do not turn a role filler, literal, calendar anchor or expression component into an atom merely to connect it by a vector. Distinguish the asserted predication, its participants, the address of an atom and scoped expression components. Temporal granularity and event/state aspect are independent; modality must retain its target and cognizer.

This is an analytical mapping to the existing five forms, roles, qualifiers and object-contained addressing, not a new schema or verified implementation. S01 report and limitations (internal).


## S05 research note — semantic minimality and annotation scope (2026-11-25)

LR09 MinIE distinguishes compact surface triples from semantic annotations. For Noopedia, lexical deletion and relocation of meaning are different operations: preserve the exact operand and scope of negation, modality, attribution, quantity and time/phase. A short entailed projection may omit a source obligation and cannot replace the source-defined unit. Local negative polarity and a quantifier field alone do not distinguish `NOT(ALL(...))` from `ALL(NOT(...))`. Use existing five forms and documented role/qualifier/expression carriers first; a required context link does not by itself bind an operator to its operand. MinIE does not solve general scope or nested representations; its annotation types are not new Noopedia fields. operator and granularity proposal (internal), crosswalk (internal). Research only, DOC_ONLY; frozen contract unverified; no new form, V-ID, property, gate or execution.


## S08 research synthesis — semantic granularity and address roles (non-normative)
Minimality concerns semantic sufficiency, not word count. LR14/36 node/edge vs atom distinction, LR05 context sufficiency and LR09 annotation limits support treating predicates, participants, operand addresses, qualifiers and references separately. Event identity does not entail claim equivalence. Typed graph vectors are not embeddings; a numeric index can propose candidates, not truth, causal or identity evidence. Preserve scoped negation/modality and source-defined obligations even when represented through necessary dependencies. Unified crosswalk (internal). No new property, atom form or vector adopted.

In the AUTONOMOUS DEV comparison, defective automatic R1 records yielded zero L, whereas a valid fixed R2 roster yielded 5/6 typed links. R5 showed that source-supported text or a joint gloss is not an address for a valid endpoint. R6 rejected two original proposals from the derived RT02 graph while retaining the originally proposed joint V13. Structural filtering is not semantic grading, and the result does not speak to numerical embedding quality.
