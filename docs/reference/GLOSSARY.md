# Noopedia — Research Glossary

**R5 terminology:** [Concrete object type and Knowledge Tree](../OBJECT_TYPES_AND_KNOWLEDGE_TREE.md). **Concrete object type:** open specialization of a broad template, represented by mandatory classification knowledge. **Knowledge domain:** proposed ordinary object representing a field of inquiry; **Knowledge Tree:** proposed navigational projection of supported domain relations, distinct from the fourteen layers and from the template/type classification. The full original 14-domain taxonomy is to be recovered.

**Current terminology (9 December 2026).** [Structural model](../KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#atomic-object-identity-and-classification). **Object** = identity/referent, not a parallel fact record. **LID** = proposed stable technical logical identifier, not a natural-language name. **Template** = meaningful broad classification of subjects of human perception and inquiry, used for research/editor/default display (`TECH` etc.); **Layer** = one of fourteen complementary organizational, perspectival, derived or evidential dimensions, grouped as AXIS, VIEW, ASPECT, DERIVED and ATTACHMENT; **object type** = more specific classification (`measurement_unit`); both represented by mandatory atoms. **Form** = one of the five atomic structural profiles, independent of object class. **Naming atom** = ordinary knowledge atom for language-specific names/aliases, with usage and evidence. **UNITS** = derived selection of admitted unit objects; **unit reference** = stable selected object ID, not arbitrary spelling. **RAW / invalid_format** = preserved unadmitted candidate, not an atom form. **Input validator** = deterministic normalization, structure and reference checks, not truth/entailment assessment.

This glossary explains terms used in the current concept, research, and design documents. It does not define a running API, approved storage schema, licensing policy, or governance contract. Terms used only by the historical architecture and operational notes are not carried forward as requirements.

## Meaning, records, and evidence

| Term | Meaning and boundary |
| --- | --- |
| **Knowledge atom** | A reusable, correctable, semantically sufficient unit of knowledge, independent of source wording, sentence boundaries and future presentation order. Meaningful expression or a grammatically complete assertion alone need not constitute knowledge; the relevant referent and scope must be established where material. A phrase can be contextual evidence without an independent atom. Its source, contributor or derivation and applicable standing remain explicit. An embedded expression may need to be addressable without being asserted or admitted on its own. See the [structural model](../KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md). |
| **Automatic atomization / converter** | Source-facing extraction of knowledge in context and formalization into initial atomic knowledge candidates. A source may legitimately yield no atoms; this differs from incomplete or failed extraction. A required capability whose coverage, correctness and correction effort are measured independently of the representation's expressive capacity. |
| **Correctability** | Ability to modify or supplement the intended atomic meaning with appropriate provenance and version history and recover it faithfully after actual readback, without damaging unrelated valid knowledge. |
| **SAS — source assertion** | A statement as made in a specific source, linked to the evidence that locates it. The locator is not the assertion, and the same wording in another context need not express the same assertion. |
| **CIN — contextual interpretation** | A reading of a source assertion that resolves, or explicitly leaves unresolved, referents, roles, attribution, modality, scope, and time. |
| **SPP — normalized proposition** | A normalized, source-grounded meaning that can be compared and reused. Normalization is not independent confirmation or admission as fact. |
| **Minimally sufficient representation** | Keep the fewest units, roles and links that preserve the required supported distinctions and dependencies. Fewer fields are not an improvement if they conflate different answers; more fields are not an improvement if they repeat one meaning. |
| **Baseline form** | `ATTRIBUTE`, `RELATION`, `EVENT`, `CONDITIONAL`, or `COMPOUND` in the frozen AM001 reference. The set is a research hypothesis, not a limit or a required physical schema. |
| **Evidence anchor** | A locator in an identified source representation and version. Exact quote identity checks the anchor; it does not show that the evidence entails the claim. Coordinate units are part of the locator convention. See the [source registry proposal](../SOURCE_REGISTRY_AND_TEXT_SPAN_REFERENCES.md). |
| **Source support** | Evidence that a source expresses a given meaning. Distinct from reliability, independent corroboration, and truth in the world. |
| **Source independence** | Independence of origin for the claim and scope under study. Different documents, URLs or source IDs do not certify independent origins; unknown does not mean dependent. See [Source Independence](../research/source-independence.md). |
| **Scoped knowledge gap** | An applicable question not answered by sufficient evidence in a stated source or corpus. Not stated, not established, contested, inapplicable, and not evaluated are different states. A missing answer is not a negative assertion. |
| **Admission** | A decision to allow a representation for a specified use or store under stated rules. A candidate that passes anchoring, a model judge, or structural validation is not necessarily admitted. |

- **Exact source expression.** Literally preserved value in a named original, retained representation or slice; may be content, representation or evidence. Exactness is scoped to that version and bytes, not semantic equivalence or origin independence.
- **Materialized literal.** Permitted direct bytes in the consumer's atom view, checked against an authoritative representation or exact retained copy; not necessarily physically inline in durable storage.
- **HASH32/HASH64.** Optional first 4/8 SHA‑256 bytes as a compact local guard or non-unique prefilter, not a source or evidence identity. Full evidence hashes remain pinned. See [exact expressions and checksums](../EXACT_SOURCE_EXPRESSIONS_AND_ASSEMBLY.md#compact-checksums).

## Composition and perspectives

| Term | Meaning and boundary |
| --- | --- |
| **Predicate and semantic role** | A predicate expresses the relation, state, or event being described. Roles specify what the participants or expressions contribute to that predicate. A role is not a claim about independent evidential status. |
| **Semantic vector** | A directed, typed relation with endpoints and scope, not a numerical embedding. Reciprocal representations of one edge are not independent evidence. See the [candidate relation catalog](../ATOM_VECTOR_RELATION_CATALOG.md). |
| **Semantic whole** | Meaning whose material parts or dependencies must be understood together in its scope; it need not have stored membership. |
| **Intrinsic molecule** | A potentially overlapping structure arising from exact internal references, bindings and eligible typed links, independent of questions and templates. Sharing a member creates neither a new assertion nor another evidence source. See the [composition model](../KNOWLEDGE_MOLECULES_AND_COMPOSITION_MODEL.md). Formation is optional for ordinary reconstruction; a molecule need not be a fixed stored object. |
| **Task-relative view** | A selection of atoms, constituent uses and molecular structures for a question or template. It can supplement molecular access with full-graph retrieval without redefining intrinsic membership. |
| **Entity template** | A schema or set of applicable questions about an entity class. Applicability does not supply an answer. |
| **Output template** | A policy for selecting, grouping, ordering, or rendering knowledge for a purpose. It does not change the meaning or evidential status of an atom. See [Ranking and Assembly](../TEMPLATE_DRIVEN_RANKING_AND_MOLECULAR_ASSEMBLY.md). |
| **MPOV — multiple points of view** | Situated projections over shared, evidence-linked knowledge. Their coexistence does not imply equal justification. Alternative readings of one source are not automatically different attributed perspectives. See [Multiple Perspectives](../MPOV_MULTIPLE_PERSPECTIVES.md). |
| **Evolution of understanding** | The evidence-supported history of how a subject was interpreted or explained, distinct from the history of the subject and from the knowledge store's revision log. |

## Reading the evidence labels

- **Design candidate:** a structured proposal with conditions, counterexamples, or tests, not an implemented contract.
- **`NOT_RUN`:** no execution of the stated experiment or protocol. Preparation, literature comparison, and a structurally similar pilot are not execution.
- **Scoped result:** an observation limited to the named inputs, methods, and denominators. A result may report a failure, a null observation, or a blocked comparison.
- **Replay:** re-execution with retained inputs or recorded model decisions. It is not fresh inference or independent scientific replication. See the [results registry](../RESEARCH_TESTS_AND_RESULTS.md#evidence-availability) for what the repository provides.

## Identity in comparisons

A **record address** selects a stored item. **Proposition identity** depends on the named contract and normalization policy. **Equivalence for a question set** is a research comparison between supported readings within an explicit scope. Two records can answer a limited set of questions identically while differing in the referent, attribution or uncertainty needed by another question. See [CR-08](../COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md).

## EXP-33 and ARCH-01 research terminology

- **D / A / STRICT (EXP-33):** documentary preservation, explicit semantic organization and the joint criterion `D=FULL` with `A=F` or `A=N` (no additional organization needed). B1 is extracted material; RAW/G0 is pre-admission; P0 is admitted; P32 is the scoped normalized view. The observed STRICT union includes groups successful at least once; the stable kernel includes groups successful in every run of the stated view.
- **Occurrence / standing:** a particular use of a versioned expression in an addressed context; standing identifies whether/how the content is asserted. An address or a dependent expression does not grant standing.
- **Warrant group:** jointly needed evidence members for a sufficient ground, distinct from alternative grounds, shared origin and independent confirmation. An explicit empty group list is not a false assertion or an absent warrant field.
- **Scoped Q-equivalence:** equality of answers to a declared question family under its scope and warrant rules. It is not complete graph equivalence, proof of referent identity or a general merge rule.
- **A5+ / K2 / V1.1:** principal experimental five-form encoding, optional `Call` / `Op` / `Bind` projection and accepted bounded read contract, respectively. None names a replacement for the canonical atom model. **SOF** means a materialized Semantic Obligation Frame (untested); FRAME is a one-step prompt, not SOF.
- **`effective_modifiers` / `read_bundle`:** experimental reads of exact occurrence qualification and bounded context, standing and warrant. No complete standalone proof or arbitrary context closure is implied. See the [synthesis](../research/am002-exp33-arch01-consolidated-findings.md).

## ASTRA-R2 research terminology

| Term | Meaning and boundary |
|---|---|
| **Observation determinacy** | Equal available decompositions must determine equal typed required answers under the predeclared contexts and updates; see [formal criterion](../research/meaning-preservation.md#astra-r2-determinacy). |
| **Collision witness** | Two admissible interpreted states with the same available representation and different required observations. |
| **Joint reading** | A permitted combination of interpretations; independent local alternatives need not be freely combinable. |
| **Occurrence and environment** | A rooted, version-specific expression use and applicable bindings/context; record identity alone is not an evaluation key. |
| **Grouped application** | An identified or equivalently represented rule/method application with jointly required inputs, output and scope; alternative applications are distinct from joint inputs. |
| **Actual derivation activity** | Recorded performed method, run and inputs, not merely a possible proof or a supported conclusion. |
| **Snapshot / recipe** | Pinned membership vs versioned selection policy; a historical recipe requires a pinned data slice, whereas live recomputation can incorporate changes. |
| **Composite selector** | Multiple version-specific loci with their roles and interpretation dependencies (e.g. chart value and scale/legend); does not establish source truth. |

These are explanatory research terms, not new runtime enums or mandatory fields.

## A few terms for reading test reports

| Term | Plain-language meaning |
|---|---|
| **Observation contract** | The questions, contexts, permitted changes and answer types agreed before evaluating outputs. |
| **First-loss boundary** | The earliest observed stage at which a required distinction is lost or made wrong; unknown if earlier evidence is missing. |
| **Carrier availability** | The information and typed addresses actually exposed to the reader/consumer, not what the upstream schema might theoretically contain. |
| **Source-relative vs input-relative assessment** | Check what an output says against the original evidence versus against its actual supplied representation; neither assessment can substitute for the other. |
| **Correct refusal vs failed measurement** | A supported UNKNOWN or refusal can be the right semantic answer; a test that could not execute or inspect required evidence is a measurement limitation. |
| **Selection dependency** | A query may change when a newly qualifying record is inserted, not just when one of its previous members changes. |

See [follow-up test plan](../research/astra-r2-followup-tests.md). These terms do not add fields or enums.
