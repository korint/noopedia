# Noopedia — Semantic and Epistemic Principles

**Document role:** guiding semantic and epistemic requirements.  
**Relationship to implementation:** constraints on the existing architecture; not a mandate for new database tables, ontologies, or services.

## 1. Semantic content

Noopedia distinguishes the original linguistic expression, its contextualized semantic content, referents, and the relationships between them.

Semantic equivalence cannot be established solely by matching words or by the identity of entities.

Atomization must preserve semantic roles, conditions, operator scope, modality, attribution, and uncertainty.

### Context, interpretation and temporal binding

An atom is a unit of knowledge representation, not necessarily a unit of source segmentation. Its meaning may depend on earlier or later text, definitions, a quotation's attribution or a referenced table. Preserve the minimal sufficient context and exact evidence spans, not just the sentence containing the words. Resolve ambiguity when the source context warrants it; otherwise preserve or hold the alternatives without promoting them to unconditional propositions.

An event's occurrence, a state, its validity interval, an observation and a report are different semantic roles for time. A date attached to one does not automatically apply to the others. A state described in a year need not persist throughout that year. Changes inferred from successive states need explicit premises and must not acquire unsupported dates. Normative force, exceptions and applicability belong to rules; they are not claims that the regulated events occurred. A revisable inference is distinct from a correction of its underlying source assertion. For comparison, see the [LegalRuleML standard](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/os/legalruleml-core-spec-v1.0-os.html), [MATRES](https://aclanthology.org/P18-1122/), and [OWL-Time](https://www.w3.org/TR/owl-time/).

### Preservation is relative to declared observations

**In plain language:** separating a piece of knowledge is safe only while its required answers remain recoverable from the resulting components and their bindings, under the intended contexts and updates. Preserving every individual word, value or object is not sufficient if their meaningful relationships disappear.

For example, “Ivan bought an apple for EUR 5; Peter bought a pear for EUR 3” and “Ivan bought a pear for EUR 3; Peter bought an apple for EUR 5” have the same buyers, items, amounts and total. If atomization keeps only those separate lists, it cannot determine who bought the apple or how much Ivan paid. Keeping the roles associated with each purchase instance repairs that loss for these questions. The same information could be held in one joint expression or in explicitly linked components; a particular physical storage format does not follow from the example.

In mathematical notation, `D(x) = D(y) ⇒ F(x) = F(y)`: if two admissible source interpretations have the same available decomposition `D`, then their required answer families `F` must coincide. See the [worked example and intuitive explanation](research/meaning-preservation.md#plain-language-determinacy) and the [formal statement and proof](research/meaning-preservation.md#astra-r2-determinacy).

A decomposition preserves knowledge for a declared class of questions, contexts and updates precisely when equal available representations entail equal required answers (query determinacy). The observation contract may include source attribution, the set of joint readings, event counts after support withdrawal, or exact source locators, not only truth values. A mathematical factorization alone does not establish a usable decoder or a complete question family. It is possible to preserve every local value and still lose the permissible combinations. In that case preserve the joint dependency, or do not split the expression. See [observation determinacy criterion](research/meaning-preservation.md#astra-r2-determinacy). This is the general mathematical foundation adopted for research evaluation, not a claim that arbitrary human knowledge has already been encoded.

## 2. A universal semantic engine

Noopedia uses a shared semantic core based on the existing **SAS/CIN/SPP** representations.

Different source genres and functions may require different ways of interpreting content, but this does not imply separate atomization engines by default.

A **source profile** provides an interpretive context; it is not a basis for certifying truth.

Specialization is permissible only when its necessity has been demonstrated, taking into account both the initial implementation cost and the future cost of maintenance.

## 3. Types of content

A source may contain factual assertions, observations, hypotheses, instructions or prescriptions, questions, evaluations, quotations, reports of other people's beliefs, and other semantic constructions.

The system must not automatically turn an instruction into an event that occurred, a hypothesis into an established result, a source's statement into an objective fact, or ambiguity into definite knowledge.

The existing `modality`, `stance`, `qualifiers`, `statuses`, and `provenance` mechanisms must be used to preserve these distinctions.

## 4. Epistemic justification

Three different questions must be distinguished:

- **Semantic fidelity:** Has the intended semantic content been represented correctly?
- **Source support:** Is the specific assertion supported by the specific source?
- **Epistemic warrant:** What grounds exist for accepting the assertion as knowledge about the world?

A source can demonstrably contain a false statement. Complete source traceability does not establish the truth of its content.

No local source-admission decision may automatically become world verification.

Separate an expression, an assertion of that expression, its acceptance under a named policy, sufficient possible grounds, and the historical activity that actually used particular grounds. Equal propositions or multiple source records do not establish independent origins. Retain jointly required inputs and alternative sufficient grounds separately. A derivable conclusion need not have been stated or derived by the source; a source report need not be true. Withdrawal of an attestation changes support; it does not retroactively erase an event. [ASTRA-R2 integration](research/astra-r2-review.md) (H3).

## 5. Preservation of history and uncertainty

Noopedia preserves provenance, argumentation, contradictions, changes, and the boundaries of what is known.

Historically false statements, contested hypotheses, and uncertain information may have research value in their own right.

Preserving that material does not mean publishing it as established encyclopedic fact.

## 6. Reverse assembly

Every representation of knowledge—whether an encyclopedic article, Noo-View, Noo Atlas, or another output—must preserve the material semantic and epistemic constraints of the originating atoms.

Reverse assembly must not silently strengthen modality, change referents, drop conditions, remove attribution, or conceal material uncertainty.

**Reverse assembly is not the verbatim recovery of an original work.** Source expression, authorship, original order, and version-specific evidence must remain independently inspectable where permitted. An output may choose a different narrative sequence, but only while respecting meaningful temporal, logical, argumentative, or narrative dependencies. See [Original Sources, Atomization, and Narrative Assembly](SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md).

This does not forbid selectively reproducing an exact expression when it is itself knowledge, a necessary representation, or a permitted source quotation. For selected content, [verify exact insertion programmatically](EXACT_SOURCE_EXPRESSIONS_AND_ASSEMBLY.md), while checking meaning, support and truth separately. Exact bytes of a malformed extraction certify only that retained rendition: not the output of a speculation or an inaccessible original.

## 7. Engineering principle

These principles establish invariants for the existing architecture; they do not, by themselves, require new tables, permanent record types, an ontology, or separate engines.

Any change to the schema or a mandatory admission path requires concrete counterexamples, a measured benefit, and independent regression verification.

---

**Implementation boundary:** These principles describe intended behavior; they do not establish that every behavior has been implemented. See [Documentation Scope](DOCUMENTATION_SCOPE.md).

## Atom structure and empirical verification

The [initial knowledge-atom model](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md) consolidates the semantic roles already required by these principles without creating new storage contracts. [TS001](PROJECT_STATUS.md#ts001-cross-source-knowledge-to-narrative-assembly) is the named, currently **unexecuted** research program for testing whether an unordered, multi-source set of such atoms can form coherent, traceable narratives. Any observations, including failure, must be reflected in the main `/docs/` evidence registry.

## Research note — semantic graph structure, attribution and uncertainty (S01)

[Uniform Meaning Representation](https://aclanthology.org/2024.lrec-main.229/) and its [document-level annotation guidance](https://umr4nlp.github.io/web/UMRSchemaPages/Document-Level-Graph.html) illustrate why event identity, proposition content and a cognizer's commitment must remain distinct. Categorical modal labels are not probabilities or independent proof of truth. A report's occurrence, the proposition reported, its particular reporting event and its speaker are separate semantic targets; shared speaker alone cannot determine which report carried which content. Negation and conditions require retained scope, not unconditional assertion of their operands. Sentence-level time or aspect annotations cannot by themselves establish exact real-world interval boundaries. An ambiguous museum-opening statement can denote an occurrence or an already-existing state during the stated year; neither a complete year of operation nor a precise opening date follows without evidence. Retain alternative context-sensitive interpretations without asserting their conjunction or promoting one to fact. These are research observations under the existing principles, not a new alternative-interpretation contract.


## Research clarification — S02

Source-defined knowledge units are independent of sentence boundaries and exposition order, not independent of evidential context. Precisely resolved referents, expression targets, scope and statement/event/valid times are necessary for meaning preservation. Semantic graph alignment, a reciprocal link, modal commitment and source attestation are distinct from world warrant. Comparison with [pipelined UMR parsing](https://aclanthology.org/2024.textgraphs-1.3/) motivates separate unit and edge fidelity checks without changing the existing semantic or epistemic contract.


## Research note — source obligations versus fact-checkability (S04)
The [Claimify study](https://aclanthology.org/2025.acl-long.348/) motivates separate assessment of source support, content coverage and context sufficiency. A shared external verification verdict does not establish preserved meaning. Unverifiable opinions, norms and hypotheses may be meaningful source content; retain their epistemic roles rather than treating them as false or automatically excluding them. Preserve independently grounded common content across unresolved readings, without asserting incompatible alternatives jointly. Research proposal, not an automatic admission gate.


## S07 research observation — source support, norm and inference (non-normative)

Distinguish (1) a source-supported assertion that a rule exists or was expressed, (2) the rule's applicability and modality, (3) a conclusion under specified premises, priority and logic, and (4) real-world truth or legal determination. Unknown conditions are not automatically false; absence of an obligation is not prohibition, and permission is not occurrence. Preserve alternative readings of a source without promoting all of them as simultaneously asserted facts. An XML-valid formalization can be semantically wrong; a logically valid inference can be legally inapplicable. Compare [LegalRuleML, §§4.2–4.4 and 7](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/os/legalruleml-core-spec-v1.0-os.html). These distinctions do not establish a new admission gate.


## S08 research synthesis — meaning, support and inference (non-normative)
Separate structural similarity, semantic fidelity to the source, world verification and admissibility of a derived conclusion. Modality, source stance, norm/actuality and temporal anchorability must not be collapsed into truth. Alternative readings of one source are not necessarily MPOV. A changed inference under new context does not imply a changed fact or source version. [AnCast++](https://aclanthology.org/2025.findings-acl.1008/) graph agreement, entailment checks in claim extraction, and [MinIE](https://aclanthology.org/D17-1278/) compactness measure different things. None is a universal admission criterion.
