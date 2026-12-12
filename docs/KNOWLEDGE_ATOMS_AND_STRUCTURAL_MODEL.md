# Noopedia — Knowledge Atoms and Their Structural Model

**Knowledge → Atomization → Accumulation → Retrieval → Reconstruction**

A city’s population series can be [one atom](#worked-conceptual-example-city-population). A question about 1950 selects the observations for that year, with their definitions, evidence and any disagreement. A new source can support an existing observation or supply a different one. Neither operation requires copying the series into each article that uses it.

The [definition](#1-what-an-atom-is), [logical anatomy](#3-logical-anatomy) and [boundary test](#5-atomization-boundary-and-stopping-rule) describe the conceptual model. Use the [R2 working specification](ATOM_SPECIFICATION.md) for packet syntax and the [verification program](#12-verification-program) and [contextual composition studies](#experimental-evidence-contextual-composition-eke-03a) for the limits of the evidence.

## Scope and status

**12 December 2026.** The architecture retains the five expression forms frozen for AM001: `ATTRIBUTE`, `RELATION`, `EVENT`, `CONDITIONAL` and `COMPOUND`. The forms constrain structure, not the vocabulary available to describe a domain. Their sufficiency for arbitrary sources remains a hypothesis. A case that distinguishes competing designs would be needed to justify changing the set.

In the [working value profile](ATOM_VALUE_CONSTRUCTORS.md), ATTRIBUTE has one content field `v`. A `record` binds constituents of one value; a `collection` binds repeated observations. For example, two observations made at the same time can each have a latitude and longitude. Address each coordinate through its observation and retain the shared frame. These conventions describe the writing profile, not a deployed API or storage schema.

[AM002 EXP‑26 and EXP‑26‑EXT](RESEARCH_TESTS_AND_RESULTS.md#am002-exp26-ext) provide constructive evidence: authored examples carry scoped negation and quantification, shared conditional operands and qualified measurement roles across eight selected real-world texts. No additional fundamental form was shown necessary on those cases. A readable scope qualifier is not an implemented quantifier or legal operator, and a correct authored atom does not establish automatic extraction or lossless recomposition. See the [worked cases](WORKED_KNOWLEDGE_EXAMPLE.md#actual-exp26-ext).

The object-contained compressed JSON BLOB and stable `(object_id, local_atom_id)` address are storage design candidates. An address locates a representation; it does not identify a proposition across objects or sources, establish referent identity, or make a claim true.

<a id="representation-and-converter"></a>

### Representation, converter and correction are separate requirements

The primary target of the atomic model is a **semantically sufficient, durable, editable representation of intended knowledge**. It should retain the distinctions necessary to reconstruct the knowledge entered by a contributor, whether that knowledge originated in an automatic conversion, an authored construction, or a later correction. Automatic atomization is indispensable and should be as accurate and comprehensive as practicable, but its output is a candidate contribution, not the limit of what the representation may contain.

| Requirement | What must be demonstrated |
| --- | --- |
| Expressibility | A faithful source-grounded construction can encode the intended meaning, including internal roles, joint parameters, conditions, uncertainty and evidence. |
| Conversion quality | The automatic converter supplies a useful initial population, exposes unresolved or omitted material and minimizes avoidable correction work. Extraction defects remain measurable even when an editor can repair them. |
| Correctability | A contributor can add, correct or withdraw a particular assertion, qualifier, internal role or relation using versioned, evidence-linked operations; other valid meanings and historic references are preserved. |
| Storage and readback | The same semantic content remains available after actual serialization, storage, normalization, admission and reading. A representable but inaccessible distinction is not a successful practical result. |
| Recovery and reuse | An independent consumer can reconstruct the intended knowledge from the actual authorized representation; different templates can select and order it without rewriting the underlying knowledge. |

A wrong extraction that an editor can faithfully correct in the existing model is a converter-quality issue. A correct construction that is refused or loses meaning at the reader is an operational problem. If no faithful construction is possible, record a representation-gap candidate. If the correct and available meaning is omitted by the composer, investigate composition. Assess these separately, using the same intended source meaning and the actual consumer-visible data. The goal is completeness of the represented knowledge, not verbatim source reconstruction, automatic world-truth verification, or a promise of universal expressibility.

The five forms are retained and accepted as expressive within the investigated AUTO-RECON-01 scope, not as universally complete. Neither an extractor’s current vocabulary nor a preferred output template defines the possible knowledge. See [the source-to-knowledge method](SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md#knowledge-decomposition-and-recomposition) and [the lifecycle](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#correctable-knowledge-lifecycle).

## 1. What an atom is

**ARD-28 · 2026-12-10.** A knowledge atom is a meaningful unit of knowledge that can be reused with its necessary context. It may contain several independently addressable observations. Meaning determines its boundary; there is no fixed correspondence to a sentence, a triple, a document or a storage record.

An assertion expresses a commitment. A value supplies content in a particular role. A binding associates that content with its role and applicable context. An address locates a component in a representation; it does not turn the component into an independent assertion. A series groups related observations while preserving their individual bindings.

A contextual object can have knowledge of its own. For example, an experiment with participants, conditions, observations and results can have ordinary atoms rather than appearing solely as a field of another property. Sharing that object does not justify grouping unrelated claims.

Keep the knowledge distinguishable, reusable and correctable without unrelated content. Aim for minimal semantic sufficiency rather than a fixed granularity. Its evidence may span multiple sentences or depend on an exactly identified expression elsewhere. One sentence can express several units, or none. A grammatical subject or a complete-looking predicate does not by itself identify what the knowledge is about. Determine the referent and applicable scope from the relevant context where they matter; do not generalize an unresolved local description into knowledge about a whole class. A contextual cue can help establish a date, referent, condition or relation without becoming an independent atom. Source wording and order are evidence, not the knowledge boundary. See the [knowledge-first principle and examples](PROJECT_DESCRIPTION_AND_PHILOSOPHY.md#knowledge-not-text).

For example, “Ivan bought an apple for EUR 5; Peter bought a pear for EUR 3” keeps buyer, item, and price bound for each purchase. Unconnected lists of those values cannot distinguish it from a swap between the buyers. Preserve the joint roles or exact, recoverable dependencies; do not force a separate atom for each value or combine the two purchases just because they share a sentence.

### One structure for each form

Use [the five expression shapes](ATOM_SPECIFICATION.md#1-five-fixed-shapes) before considering a domain-specific term. A temperature observation uses ATTRIBUTE. A comparison uses RELATION. A review can be an EVENT. A commission’s rule can be a CONDITIONAL and the precise objection can target that rule at the time it was read. A logical combination uses COMPOUND. A collection of values alone supplies no conjunction.

Preserve a claim inside its original scope. A component address can locate the second of two readings. The conditional decision governing their use is separately asserted, so it can have its own root. Neither its premise nor its consequence thereby becomes a fact. [Decision and objection](ATOM_WORKED_EXAMPLES.md#committee)

### Joint parameters and independent measurements

Keep parameters together when the evidence warrants them jointly for the same interaction under the same conditions. An address can select one parameter without removing it from its containing atom. A separately warranted measurement needs its own address, provenance and conditions; it can refer to the interaction without restating it. A new attestation of an equivalent proposition adds support, not a duplicate assertion. The [constructive evidence](#experimental-evidence-contextual-composition-eke-03a) concerns this distinction, not a particular storage format.

#### Context-relative roles

Use an explicit role-specific reference when a shared declaration already identifies the referent; a missing or unknown role does not inherit from storage or article context. In the Earth knowledge object, Earth can be the subject of a mass assertion, the influencing participant in Earth’s influence on the Moon, or the affected participant in the Moon’s influence on Earth. Storage ownership, object identity, article referent, assertion identity and expression occurrence are distinct from these roles. See [logical and physical addressing](OBJECT_CONTAINED_ATOMS_AND_LINK_INTEGRITY.md#logical-and-physical-addressing).

#### Earth–Moon example

In the working profile, jointly observed parameters can be the structured value of a measured property, with the affected body as subject and the influencing body in its stated role. A field such as `acceleration` is then reachable by `part`. A separate RELATION can describe the interaction when independently asserted. A parameter supplied only as an argument of a RELATION retains that role and frame. Retrieve that relation for its argument. The current component syntax provides no path through `roles`. This limits the syntax of a link, while the named argument is still available to the reader.

Addendum 03's atom 17 (internal) represents Earth's influence on the Moon with force, acceleration and separation slots. Those slots are **unresolved**, not zero; the fixture provides no measurements. If a source jointly reported those quantities for one encounter, keep the bound values, units and conditions in one atom. A reference to the affected body's acceleration would point to that constituent, not the entire assertion or just its numerical magnitude. If a second source independently reported separation under different conditions, give that measurement its own atom and evidence. Both atoms may appear in an [Earth–Moon molecular view](KNOWLEDGE_MOLECULES_AND_COMPOSITION_MODEL.md#co-membership-without-merging-measurements); the second measurement does not fill or replace a missing slot in the first. The reports in this walkthrough are hypothetical, not additions to the fixture.

### Worked conceptual example: city population

Where the subject and population basis are established, one atom can hold four observations of a city’s population:

| Year | Population |
| --- | ---: |
| 1900 | 10,000 |
| 1950 | 25,000 |
| 2000 | 70,000 |
| 2020 | 95,000 |

Each record can have an independent address, temporal applicability, a value and quantitative status, applicable definition and methodology, territorial and other qualifications, documentary evidence and attribution. A city can have hundreds of such records without requiring hundreds of population atoms. A newly documented year can extend the atom. When an independent document confirms a value under equivalent conditions, attach its evidence to the corresponding record without duplicating that claim.

| Year | Population | Evidence |
| --- | ---: | --- |
| 1950 | 25,000 | S2, S5 |
| 1950 | 26,200 | S6 |

These are separately addressable alternatives when their conditions are comparable. Keep each with its evidence and do not silently select a winner. Different territorial boundaries, definitions, methods, reference dates or applicability may explain the difference; check those before calling it a contradiction. Values for different years are not inherently contradictory. Population, historical names, chemical composition, measurements, leadership, orbital parameters and territorial extent can all have useful internal organization, but these are conceptual examples, not mandatory list schemas.

**Internal addressability and growth (ARD-29).** An internally organized atom must support meaningful independent access, evidence, selection, correction and supplementation, alternatives and references to its elements with the applicable bindings. An address should not depend solely on mutable array positions or presentation order. An atom may grow while preserving its logical identity; indexing or physical partitioning need not create new logical atoms. Exact stable addresses, update behavior and physical layout remain implementation questions. RC1 shows scoped component addresses and structured values and admits eligible whole roots, not incremental record admission, cross-document equivalence, evidence merging or general retrieval of arbitrary records.

For a question about 1950, select every eligible 1950 binding under the requested definition and recover its evidence, scope, units and relevant qualifications. The two alternatives above can appear together in an answer. If S6 uses a different territorial boundary, preserve that difference. Adding another year leaves earlier references pinned to their original versions. [Evidence and selective retrieval](ATOM_EVIDENCE_AND_RETRIEVAL.md)

### Non-examples

- A mentioned name does not prove that the named entity took part in an event.
- An unanswered template question does not assert that the answer is unknown or false.
- A generated article or a duplicated extraction is not an independent source for the material it reuses.
- A record, hash, embedding, or link is not itself the knowledge it locates, describes, or relates.
- A stylistic or narrative transition is not an atom merely because it has meaning. Contextual evidence can be retained without a separate general atom.

<a id="atomic-object-identity-and-classification"></a>

<a id="objects-classification-and-names--owner-decision-9-december-2026"></a>
<a id="objects-classification-and-names--project-decision-9-december-2026"></a>

### Objects, classification and names — 9 December 2026

A knowledge object identifies a referent. Its names, symbols, descriptions, applicability and classifications are knowledge expressed in atoms. In the proposed header `{"id":45654,"lid":"celsius"}`, both the numeric ID and the language-independent logical identifier serve technical identification. Neither establishes a preferred name. Global identity policy and the address codec remain open; experimental source-local declarations do not implement this header.

An admitted object requires classification atoms for its broad `template` and specific `type`. For the degree Celsius these are `TECH` and `measurement_unit`. The ten templates guide research, editing and presentation without claiming an exhaustive taxonomy. The object type specializes that profile; the atom form describes the structure of an assertion. The numeric `type` discriminator in the historical value grammar had a different function.

The default editor and display must be able to resolve the selected classifications. If identity or classification lacks support, keep the candidate and the available knowledge pending resolution. Preserve competing and revised classifications with their evidence and history, including those omitted from the default view.

Names are knowledge, not the object's ID or LID. A structured ATTRIBUTE can group language-specific names and alternative names for the same object, with their own language, source, applicable time and usage/equivalence qualification where relevant. A name of unknown status must not silently become an exact synonym or trusted lookup alias. For example, `degree Celsius` (en), `градус Цельсия` (ru) and the historical alternative `Centigrade` (en) refer to the same unit in the established context. Their use as input aliases is a distinct, reviewed selection. A translation of a label must not be presented as a sourced name if it is only a generated display translation. Group related values inside an atom when the subject, scope and evidential bindings remain recoverable; no requirement to create an atom for every language or for every property component.

A small worked conceptual record makes the separation explicit (not an admitted packet or a final JSON schema):

| Technical object identity | Knowledge atom(s) owned by or referring to the object |
|---|---|
| `id: 45654`, `lid: celsius` | Mandatory broad classification: `TECH`; mandatory specific type: `measurement_unit`. |
| Same object | Naming ATTRIBUTE with the English and Russian names and the attributed English alternative `Centigrade`; retain the status and evidence of each name. |
| Same object | Symbol `°C`, applicability to Celsius temperature and temperature difference, unit magnitude equal to kelvin; separate the related scale's origin. |
| A pure-water object | In the December 9 illustrative profile, an ATTRIBUTE with a freezing-point component containing `{"type":"approximate","value":"0","unit":"celsius"}`, its pressure, purity, applicable qualification and evidence. The unit definition is not copied into the water atom. |

A classification or naming atom is ordinary `ATTRIBUTE` or `RELATION` as appropriate to the existing semantic model. The working terms are `template` and `type`. The registration of the first type objects and the corresponding profiles still require a focused test; the conceptual requirement does not silently introduce a sixth form or a new wire schema.

A stored or indexed `template`, `type`, name or list of aliases may exist as a reproducible projection of the selected atoms. It is not a parallel knowledge store, and editing it must create or revise the appropriate atoms rather than change the projection independently. For research and UI behavior see [template/type profiles](reference/NOOPEDIA_2_TEMPLATE_SYSTEM_V2_UPDATED.md#templates-as-research-editor-and-display-profiles); for reference admission see [typed input](#atomic-input-and-typed-references).

The [open object-type catalog and Knowledge Tree](OBJECT_TYPES_AND_KNOWLEDGE_TREE.md) develops the open concrete-type vocabulary and proposes ordinary RELATION atoms from an object to identified knowledge domains, and between domains. Domain association is distinct from mandatory template/type classification; its own mandatory status remains open. Example relation labels are not registered signatures or a new wire contract.

### A common grammar within an organized space of knowledge

Keep these distinctions explicit: object identity identifies the referent; the five forms structure the individual knowledge atom; the ten templates classify broad modes of inquiry; the specific type specializes the applicable questions and default editor/display; the fourteen layers organize knowledge across spatial, temporal, relational, categorical, epistemic, linguistic, access, historical, significance and evidential dimensions. A shared atom may participate in several relevant views and layers without being copied or assigned a new fundamental form.

The classification `TECH / measurement_unit` gives Celsius a stable research and presentation context. Its relations to kelvin, temperature and standards situate it in the knowledge graph; its naming history is temporal knowledge; its labels are linguistic knowledge; its sources, confidence and lineage make it inspectable. Do not invent a geographic position merely because a spatial layer exists. Do not collapse these distinctions into an unstructured bag of properties, or require parallel authorities for them. See the [layer framework](reference/NOOPEDIA_2_LAYER_MODEL_V2_UPDATED.md) and [template framework](reference/NOOPEDIA_2_TEMPLATE_SYSTEM_V2_UPDATED.md).

<a id="atomic-input-and-typed-references"></a>

### Stable atomic grammar and deterministic input boundary

**Version boundary.** The 9 December experiments, RC1 and ACCUM-02/R3 used `parts` and value cells with version-specific evidence, validation and address rules. Read each historical packet under its original profile. In the 12 December [constructor proposal](ATOM_VALUE_CONSTRUCTORS.md), `{"quantity":"0","unit":"celsius","exactness":"approximate"}` expresses approximately zero degrees Celsius. The unit object, its symbol and the measured quantity kind have distinct roles. Predicates such as `freezing_point` or `leaf_colour` identify the property; its conditions and qualifications remain separately accessible.

**Input validation.** The experimental design applies the same deterministic checks to model output and manual input. Validate JSON/duplicate keys, form-specific structure, types, exact numeric grammar, condition scopes, logical operands, references, source/version and evidence coordinates. Numeric quantities use a decimal string under the selected grammar. Keep the submitted spelling when deriving comparison values. Numeric magnitude, exactness/approximation, unit, reported precision, interval/uncertainty and unknown are distinct. A known decimal convention may normalize source notation; ambiguous punctuation is not guessed. Keep the original source/version. The validator does not infer a subject from the file or a quantity kind from arbitrary predicate spelling, nor does structural success establish source entailment or truth.

An empty atom collection is a valid result, including where the source has no extractable knowledge. Distinguish extraction failure from justified abstention. For malformed or inadequately representable candidates, preserve the original bytes, source/version, available evidence, separately supplied extracted knowledge and error before attempting admission. `invalid_format` denotes a non-admitted raw record, not a sixth form. A reported expressibility gap is a claim for review, not proof the grammar is insufficient. A technical failure is also separate. Reprocess as a new attempt; the original stays recoverable. Do not count RAW records as successfully atomized knowledge or use them as admitted facts. If raw custody itself fails, do not claim retention.

Measurement units are ordinary knowledge objects. In the 12 December proposal the approximate value uses `{"quantity":"0","unit":"celsius","exactness":"approximate"}`. The admitted unit identifier is `celsius`. Unit identity, names, symbols, quantity uses and definitions are themselves knowledge atoms. The degree Celsius and the Celsius scale are distinguishable; a temperature point and a temperature difference require distinct semantic roles. The unit-object demonstration used `one`. RC1, R3 and the current documentation candidate use `unit:"1"` for a dimensionless quantity. For a count, preserve what is counted in the predicate, roles and applicable context. Historical records retain the identifier of their own profile.

The proposed stricter admission resolves a unit against a selected, versioned set of existing objects, types and authorized aliases, checks that it is a `measurement_unit`, and, where a quantity kind is explicitly bound, checks applicability. Known aliases `Celsius`, `°C`, `градус Цельсия` may resolve to `celsius`; a typo `celsium`, a homonym or wrong category is rejected without guessing. Case matters (`K` versus `k`). Do not assume a valid unit is applicable to every quantity. Resolve by the same typed mechanism for other object categories as appropriate. Record the identity/alias selection pin with the enclosing admission receipt/snapshot; this is a design requirement, not yet exercised in every receipt. See [experimental results](research/atomic-input-and-unit-objects-review-2026-12-09.md).

The `UNITS` collection is a derived view of admitted objects of the selected unit type. In manual editing, select an existing unit from the collection; filter by established quantity kind. Adding a new unit or authorizing a new alias is a separate object-registration/review operation with evidence, not implicit free text during atom editing or automated extraction. Unknown references remain recoverable in RAW. Incomplete historical definitions may be retained with their actual scope; the validator must not invent identity, definitions or conversion rules. No comprehensive ontology or general conversion engine is required to exercise the reference boundary.

The structural profile, typed-unit resolver and raw intake are bounded experimental results, not production capability. No new fundamental form, mandatory B1 layer or molecular prerequisite follows from the experiments.

## 2. Three distinct semantic roles: SAS, CIN, SPP

These are roles in the evidence and interpretation chain, not three names for an atom or a definition of formal identity, a code, or a storage format.

| Role | Question it answers | Boundary |
| --- | --- | --- |
| **SAS — Source Assertion** | What does this source version state, and where is the evidence? | A source-bound assertion is not world truth. |
| **CIN — Contextual Interpretation** | What does it mean in context, with which referents, roles, and scope? | There can be unresolved or alternative readings. Preserve their dependencies; do not assert them jointly. |
| **SPP — Normalized Proposition** | Can the supported meaning be represented for comparison without changing it? | Normalization is policy-qualified. Equal normalized content does not establish a shared report act, event occurrence, or independent origin. |

Do not promote a candidate merely because its syntax, address, or normalization is valid. Separate fidelity to the intended reading, support by the inspected source, and warrant for a world claim. Multiple attestations can support one meaning while retaining their separate readings, exact selectors, and common lineage where applicable. Keep literal-as-content distinct from quotation-as-evidence; access to a permitted exact quotation does not require successful formal interpretation.

### One body of knowledge, many source-bound commitments

A source-owned SAS is independently addressable in an exact VER. A general atom is reusable knowledge, not a document passage, an arbitrary meaningful expression, or a claim that the source endorses it. Link through the applicable CIN(s) to exact SAS evidence; one general meaning may have many attestations where scoped equivalence is established. Preserve each occurrence, wording where accessible, context, precision, attribution, qualifications and dependence. Keep partial overlaps and incompatible contents separately representable; share only an established equivalent unit, never merge the remaining commitments. See the [provenance and version map](SOURCE_REGISTRY_AND_TEXT_SPAN_REFERENCES.md#first-class-sources-and-atomic-provenance).

```text
Same event E
 ├─ Hypothesis H1: proposed cause X ← CIN A ← SAS A in VER 1
 └─ Hypothesis H2: proposed cause Y ← CIN B ← SAS B in VER 1 or VER 2
        H1 ↔ H2: alternatives; mark contradiction only if jointly incompatible

Separate commitments: “researcher proposed H1”, “source quotes and rejects H1”,
                      and “H1 is true” (not warranted by either report alone).
```

This works both within one work/version and across works. The competing meanings and report acts belong in the knowledge, not just in a display filter. The same subject is not semantic identity, and disagreement is not a reason to delete, average or silently choose one account. See [contradiction versus change](SEMANTIC_AND_EPISTEMIC_PRINCIPLES.md#contradiction-versus-change) and the [candidate relation crosswalk](ATOM_VECTOR_RELATION_CATALOG.md#conceptual-relationship-crosswalk).

## 3. Logical anatomy

This is an inventory of distinctions to preserve when applicable, not a mandatory flat record. A typed predicate says what is asserted and declares the roles of its arguments. Values, referents, and precisely identified expressions can occupy different roles; resolving an address does not establish that it is the intended operand.

| Concern | Preserve when material |
| --- | --- |
| Claim and roles | Predicate meaning, direction or symmetry, typed arguments, role binding, referents, and unresolved alternatives. |
| Values | Type, unit, precision, quantity kind, spatial frame, and the bound basis of comparison or denominator. |
| Scope | The operand and reach of negation, modality, conditions, exceptions, and quantifiers; attribution and its content; event, validity, and reporting times where distinct. |
| Evidence and lineage | Exact source version, evidence selectors, source vs. speaker, sufficient vs. jointly required evidence, and origin or derivation dependencies. |
| Review and change | Source support, world warrant, admission and publication eligibility as separate assessments; revisions and what they affect. |

Where possible, keep storage identifiers, hashes, repeated audit metadata and experimental intermediates outside the knowledge payload while retaining required source links and context. A reader can derive a display label from a predicate and its bound roles. Assess compactness and preservation both in storage and in the input actually supplied to the reader.

Rank, output order, and molecule membership are not permanent properties of meaning. A language-specific cue may be evidence for a distinction; it is not itself a universal semantic rule.

## 4. A non-normative logical example

The following TS001 illustration uses historical fixture notation, not R2 syntax. Suppose a fictional report says: “On 12 May 2040, the council announced that the library might reopen in June.” The reporting act is positive; possibility qualifies the reopening, not whether the announcement occurred. The reporting date is not the date of the reopening. Nothing here warrants an actual reopening.

```yaml
# Illustrative TS001 fixture envelope — NOT a live Noopedia schema
fixture_atom_id: ATOM-001
meaning:
  predicate: announce
  roles:
    speaker: {ref: 'synthetic:council'}
    content:
      predicate: reopen
      roles: {patient: {ref: 'synthetic:library'}}
      modality: possible
      possible_period: 2040-06
  statement_date: 2040-05-12
  polarity: positive
provenance:
  document_ref: SYNTH-DOC-1
  version_ref: SYNTH-VER-1
  evidence_refs: [SYNTH-SPAN-1]
  sas_refs: [SYNTH-SAS-1]
  cin_refs: [SYNTH-CIN-1]
  spp_refs: []
assessment:
  source_support: not_yet_reviewed
  world_warrant: not_assessed
  admission: candidate
```

This notation illustrates scoped roles, not a required payload. A later source that attests an actual reopening on a particular date supplies a distinct claim; it does not overwrite the earlier announcement or retroactively make its content unconditional.

## 5. Atomization: boundary and stopping rule

### Testing a proposed boundary

Keep the meaning, source and questions fixed and try two groupings. Check whether each preserves the same observations, asserted relationships, disagreements and paths through revisions. Then compare what must travel with the selected observation, what can be reused independently and what an edit obliges the editor to revisit. Start with one meaningful observation when its constituents must stay together. Repeated observations of the same function can share an atom when each keeps its own scope, support and stable address. An independently issued decision deserves its own root even when it concerns those same observations.

In [R2 EXP-10](RESEARCH_TESTS_AND_RESULTS.md#r2-studies), whole-document encoding minimized stored packet size. Separate facts minimized a single-capacity read. Topic grouping minimized selective transfer over the four questions together. Grouping by observation minimized aggregate transfer for readers requiring complete roots. All four carried the answers on the tested reports. Byte counts inform selection and editing policy after semantic adequacy is established.

### Applying the stopping rule

Use the smallest **semantically sufficient** construction for the declared scope. Do not prescribe atoms per sentence, per article, or per record. Give commitments that may change and be retrieved independently an independent address, as an atom or a recoverable component. Keep a joint, relational, conditional or inseparable expression intact if splitting would change an answer or imply an unsupported claim. Shared objects may participate in several independently addressable assertions without duplication or structural parent and child fields. Keep distinct scope or provenance rather than deleting it as duplication. Reusing the same meaning or warrant does not multiply independent claims.

Test two directions: equivalent rewordings should preserve the scoped meaning, and a minimal change in a role, referent, scope, or warrant should remain distinguishable. Use the actual representation seen by its consumer. If two admissible cases collapse despite requiring different answers, determine whether the loss is in extraction, role binding, scope, qualification, projection, or realization before changing fundamental forms. A simplification must pass the same checks as an addition.

Seek distinct supported knowledge within the declared source scope, including knowledge about secondary entities. Do not require a separate atom for every meaningful phrase or every source assertion; use contextual evidence without duplicating it as general knowledge. No atoms is valid when no extractable knowledge is identified. Distinguish this from missed knowledge, ambiguity and converter failure. An isolated expression with an unresolved referent, such as “the leaf is green on both sides”, need not produce a standalone knowledge atom. Consult its context; retain unresolved source material or a genuine knowledge candidate for review where useful, rather than inventing a referent, universalizing the description or generating records to reach a quota. Direct expression and strict contextual entailment can be reviewed as source support; hypotheses and outside knowledge are not facts extracted from the source.

Do not optimize the stored atom structure for an extractor's convenience or one future article. Preserve a correctable candidate and its evidence when a converter fails; distinguish what is represented and readable from unresolved material that is retained for later editing. A correction is a new versioned interpretation or knowledge contribution, not a silent rewrite of the source.

## 6. Relations among atoms

A **semantic vector** is a typed, oriented relation between precisely identified endpoints, not an embedding, a numeric coordinate, or an arbitrary connection. A type may be symmetric or declare an inverse; use the declared meaning and endpoint roles. A reverse lookup does not supply independent evidence. A link needs its own warrant or a declared inference with its dependencies; text adjacency is not causation.

Distinguish domain relations, proposition relations, source/evidence links, interpretation links, and composition-only links. The same atom can participate in several molecules without changing its meaning or making new attestations. In the BLOB design candidate, an explicit cross-object atom link can have reciprocal records for navigation and repair; they represent one logical relation, not two facts.

**Scoped EKE-04C offline DEV finding.** Scientific closeout (internal) distinguishes locally nominated exact endpoints from an admissible operation. In one authored control family, a reported parameter with an exact role-use and other bound arguments in the same recorded occurrence earns an exact context obligation; the same topology without the binding does not. This does not certify source truth or make shared references, matching magnitudes or narrative order equivalent to scoped argument binding. None of the observed real candidates reached the parameter check. Retain the five experimental forms and native binding/provenance boundary unchanged; no new canonical vector or atom type.

## 7. Time, history and changing understanding

A date can describe the event, the time of a belief, publication or a revision of the stored representation. Preserve the target of each date. For example, an obsolete belief remains attributable without becoming a current assertion. See [four kinds of history](EVOLUTION_OF_UNDERSTANDING_IN_ARTICLES.md#2-four-distinct-kinds-of-history).

## 8. Original documents and citation linkage

Atomization does not replace the authored original or promise verbatim reconstruction. Retain edition, exact version, evidence selectors, and permitted access. A URL alone does not establish that an original was inspected. A compiled sentence must remain traceable to eligible claims and their supporting versions, including any jointly required dependencies.

**Design candidate:** `[source_id, start, end]` denotes a zero-based half-open UTF-8 byte range in a pinned source rendition. Translate any code-point selectors only against the same rendition. Proposed reverse links live at document–object granularity (`object_id`), not per atom; `MENTIONS` and `PROVIDES_EVIDENCE` are different from one another and from a truth judgment.

## 9. Missing knowledge and open questions

Absence from a passage or corpus differs from explicit uncertainty, disagreement, inapplicability and lack of assessment. An unanswered question supplies neither a negative assertion nor a warrant for the proposed [explicit unknown value](ATOM_VALUE_CONSTRUCTORS.md#4-explicit-unknown-and-other-absence-cases). A derived result needs its formula or inference and dependencies; it is not a new independent attestation.

## 10. Atom-to-text composition

The answer to a component-level question can draw on the binding and its sufficient context. An assertion that two values were accepted together requires both targets and the grounds for the single joint decision. Where a selection exposes only part of an inseparable assertion, expand the selection or identify the missing information. [Scope and qualifications](ATOM_SCOPE_AND_QUALIFICATIONS.md) · [Evidence and retrieval](ATOM_EVIDENCE_AND_RETRIEVAL.md)

Select eligible meanings from the same corrected knowledge version, plan coverage and dependencies, optionally group related material, then realize and audit the prose. An output template chooses relevance, organization and order, not a permanent position or new fact on each atom. A timeline orders supported event-time relations; a theory overview organizes observations, hypotheses and their explicitly grounded relationships. The new exposition need not copy the source's sequence, but cannot drop sequence or dependency that is itself meaningful. Neither template requires a prewritten article-shaped graph or prior molecular formation.

Check source fidelity and fidelity to the actual input package separately. A well-formed package can yield incomplete prose, and correct-looking prose can recover a source detail absent from its package without proving that detail survived the chain. Grouping and repetition alone are neither evidence nor new meaning.

## 11. Open structural questions to test before implementation

- Can existing roles, scoped operators, and exact addresses distinguish the observed cases at the consuming boundary?
- Can the same subject and event be followed across reporting acts, revisions, and changes of evidence without merging distinct commitments?
- Can selection and realization preserve cross-group dependencies and provenance without duplicating meaning or concealing gaps?

These questions do not require new tables, enums, or a universal semantic engine. A representation change needs a distinguishing counterexample, checks of equivalence and contrast, and a scope-specific account of compatibility and replay.

## 12. Verification program

AM001 is a frozen, bounded prototype result, not a validation of arbitrary prose, live extraction, or production publication. Later AM002 development studies distinguished authored expressibility from automatic extraction, formal projection, and prose realization. In EXP-26 the baseline could express all 33 authored obligations on two sources, but no article recovered all of them. EXP-27 found a local realization gain on that pair (27/33 to 29/33) without complete reconstruction or an isolated grouping effect. EXP-28 changed the scope of formalization tasks rather than local prose realization; strict continuity showed no net gain (20/28 to 20/28 at package, 18/28 to 18/28 at article). This is not a general result about grouping or an established need for a new form. TS001 is a separate, unexecuted integrated narrative test, not a name for these AM002 studies.

## Experimental read contracts and canonical forms

The five reference forms and the historical serialization and projector remain unchanged. [EXP-33A](RESEARCH_TESTS_AND_RESULTS.md#am002-exp33a) shows local 1:N variation in organization, not an unrestricted substitution rule. [ARCH-01](RESEARCH_TESTS_AND_RESULTS.md#am002-arch01) preserves original form via an explicit conversion map; it gives no basis to replace the forms with `Call` / `Op` / `Bind`. Within that study A5+ is the principal experimental representation and K2 an optional projection. [V1.1](RESEARCH_TESTS_AND_RESULTS.md#am002-arch01-r1) reads addressed occurrences under declared observations and supported scope. Its constructs are not canonical record fields or a specification for migrating existing knowledge. These results establish neither universal expressivity nor production adoption.

## Experimental evidence: contextual composition (EKE-03A)

The EKE-03A offline comparison (internal) distinguishes independent access from independent interpretation. Explicit role references can supply shared context without repeating the referent. Article, storage owner, article referent, subject, focus, assertion and evidence have distinct functions. A declaration does not identify a particular role use or its containing proposition. `inside_atom_id` alone establishes neither type nor execution version. Preserve unresolved mentions and original evidence; missing roles do not default to the storage owner. Scoped defaults and fully explicit alternatives remain possible.

A structural address identifies one use in one version. Role matches from different events cannot establish one binding. The evidence must support the arguments in the same frame, with the original operand, polarity, attachment and scope. EKE-01 (internal) tested exact-use transport and conservative withholding in a bounded fragment. EKE-02-R1 (internal) distinguished open descriptive vocabulary from versioned operation signatures. A label or symbol alone does not bind a role. A description can remain inspectable even where a projection is unavailable.

EKE-03A Addendum 03 (internal), accepted within scope, tested a parameterized RELATION. It preserves jointly warranted roles, quantities, values, conditions and qualifiers. A separate measurement can refer to the interaction or a constituent; shared referents alone do not establish direction. The atomic composition extension (internal) retains the five forms.

The final EKE-03 assessment (internal) accepted the fixed-output evidence within scope and preferred A1 with explicit role references and the bounded parameter extension as the experimental successor, retaining BASE for comparison. This result does not establish automatic extraction quality or adopt a serialization.

| EKE-03B development study | Observation and limit |
|---|---|
| Prospective atomization (internal) | Authored controls recovered decimal notation, units, precision and parameter bindings separately while retaining joint assertions. The one automatic BASE case kept a compact 1-of-23 population assertion. No automatic A1 comparison established improved granularity. |
| EKE-03B-R1 (internal) | Generated clock and number-word notation failed the exact-decimal requirement. The raw 1-of-23 observation was still joint; its unreadable parameter did not make it two atoms. |
| EKE-03B-R2 · P01 (internal) | A derived reading separated type-conforming values, recoverable notation and unavailable operands while preserving source and scope. It withheld incomplete joint assertions. Fixed BASE and derived A1 both preserved the onboard injury count jointly; neither fully linked bridge outcomes to the roster. |
| EKE-03B-R3 · P02 (internal) | BASE preserved the joint presence of the crew and inspector, the separate group to which the death count applied and two supported collapse destinations. It lacked an explicit shared collapse-occurrence role join. Screening excluded the A1 reply, leaving no graph to compare. |
| EKE-03B-R4 · P03/P04 (internal) | Stage B accepted preliminary documentary units only. B1 preserved two approximate quantities for the DAL rejection phase and nested obstacle, radius and scope distinctions. Neither passage yielded a readable B2. A1 reached the output cap. These cases do not test final boundaries, typed binding or admission. |

The completed EKE-03B comparison assessed documentary meaning, admission without changes, normalized successors and packet availability separately. The bounded count rule normalized P02 `seven` with `person`, but neither `one`/`inspector` nor `Six`/`highway workers`. Number, counted kind, physical unit, population, scope and original notation must remain distinguishable. P03’s clock supplies neither a scalar nor an inferred timestamp. For P04, the A1 successor withheld the joint altitude/radius tuple; BASE retained it but admitted neither of two separate exception roots. Extending normalization to new cases requires separate testing. The experimental approach preserves originals, leaves unavailable canonical values null and withholds affected dependencies without discarding unrelated assertions.

## Comparative research on contextual meaning

**Internal evidence notes (not part of public sync).** AM001 freeze (internal); EXP-26 report (internal); EXP-27 mandate (internal) and report (internal); EXP-28 report (internal); [TS001 scope](PROJECT_STATUS.md#ts001-cross-source-knowledge-to-narrative-assembly).

MINI-04/05 distinguish state, independently asserted duration, opening event, and exact report-content attachment. Earlier DEV cases separate instance addresses, epistemic states and explicit negatives; a correctly typed address to a sibling does not carry the source witness for the intended occurrence. The [real-text DEV series](RESEARCH_TESTS_AND_RESULTS.md#am002-autonomous-r1r7) likewise separates exact representability, automatic extraction and realization; high input fidelity can reproduce a wrong input attribution. These observations neither add to nor close the form vocabulary.
