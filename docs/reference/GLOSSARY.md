# Noopedia — Research Glossary

This glossary explains terms used in the current concept, research, and design documents. It does not define a running API, approved storage schema, licensing policy, or governance contract. Terms used only by the historical architecture and operational notes are not carried forward as requirements.

## Meaning, records, and evidence

| Term | Meaning and boundary |
| --- | --- |
| **Knowledge atom** | A unit of source-grounded meaning defined by what the source expresses, not by a sentence boundary. An embedded expression may need to be addressable without being asserted or admitted on its own. See the [structural model](../KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md). |
| **SAS — source assertion** | An occurrence of a statement in a specific source and the evidence locating it. The same surface string in another context need not express the same assertion. |
| **CIN — contextual interpretation** | A reading of a source assertion that resolves, or explicitly leaves unresolved, referents, roles, attribution, modality, scope, and time. |
| **SPP — normalized proposition** | A normalized, source-grounded meaning that can be compared and reused. Normalization is not independent confirmation or admission as fact. |
| **Evidence anchor** | A locator in an identified source representation and version. Exact quote identity checks the anchor; it does not show that the evidence entails the claim. Coordinate units are part of the locator convention. See the [source registry proposal](../SOURCE_REGISTRY_AND_TEXT_SPAN_REFERENCES.md). |
| **Source support** | Evidence that a source expresses a given meaning. Distinct from reliability, independent corroboration, and truth in the world. |
| **Source independence** | Independence of origin for the claim and scope under study. Different documents, URLs or source IDs do not certify independent origins; unknown does not mean dependent. See [Source Independence](../research/source-independence.md). |
| **Scoped knowledge gap** | An applicable question not answered by sufficient evidence in a stated source or corpus. Not stated, not established, contested, inapplicable, and not evaluated are different states. A missing answer is not a negative assertion. |
| **Admission** | A decision to allow a representation for a specified use or store under stated rules. A candidate that passes anchoring, a model judge, or structural validation is not necessarily admitted. |

## Composition and perspectives

| Term | Meaning and boundary |
| --- | --- |
| **Predicate and semantic role** | A predicate expresses the relation, state, or event being described. Roles specify what the participants or expressions contribute to that predicate. A role is not a claim about independent evidential status. |
| **Semantic vector** | A directed, typed relation with endpoints and scope, not a numerical embedding. Reciprocal representations of one edge are not independent evidence. See the [candidate relation catalog](../ATOM_VECTOR_RELATION_CATALOG.md). |
| **Molecule** | A purpose-dependent composition of atoms and their justified dependencies, proposed as an assembly unit. Membership is not a new asserted fact, and overlaps are possible. See the [composition model](../KNOWLEDGE_MOLECULES_AND_COMPOSITION_MODEL.md). |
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
