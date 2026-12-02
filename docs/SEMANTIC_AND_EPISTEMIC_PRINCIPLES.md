# Noopedia — Semantic and Epistemic Principles

Preserve what a claim means, what its source supports, and what warrants treating it as true. These are separate questions. The principles guide design and review; they do not prescribe a storage format or establish that the behaviors are implemented.

## 1. Semantic content

Noopedia distinguishes the original linguistic expression, its contextualized semantic content, referents, and the relationships between them.

Semantic equivalence cannot be established solely by matching words or by the identity of entities.

Atomization preserves the typed roles of a predicate and its material qualifications: scope of negation, modality and conditions, attribution and its content, temporal roles, and uncertainty.

### Context, interpretation and temporal binding

An atom is a unit of meaning, not a segment of text or a storage record. Its meaning may depend on earlier or later text, definitions, a quotation's attribution or a referenced table. Preserve the minimal sufficient context and exact evidence spans, not just the sentence containing the words. Resolve ambiguity when the source context warrants it; otherwise preserve or hold the alternatives without promoting them to unconditional propositions.

An event's occurrence, a state, its validity interval, an observation and a report are different semantic roles for time. A date attached to one does not automatically apply to the others. A state described in a year need not persist throughout that year. Changes inferred from successive states need explicit premises and must not acquire unsupported dates. Normative force, exceptions and applicability belong to rules; they are not claims that the regulated events occurred. A revisable inference is distinct from a correction of its underlying source assertion.

### Preservation is relative to declared observations

**In plain language:** separating a piece of knowledge is safe only while its required answers remain recoverable from the resulting components and their bindings, under the intended contexts and updates. Preserving every individual word, value or object is not sufficient if their meaningful relationships disappear.

For example, “Ivan bought an apple for EUR 5; Peter bought a pear for EUR 3” and “Ivan bought a pear for EUR 3; Peter bought an apple for EUR 5” have the same buyers, items, amounts and total. If atomization keeps only those separate lists, it cannot determine who bought the apple or how much Ivan paid. Keeping the roles associated with each purchase instance repairs that loss for these questions. The same information could be held in one joint expression or in explicitly linked components; a particular physical storage format does not follow from the example.

In notation, `D(x) = D(y) ⇒ F(x) = F(y)`: if two admissible interpretations have the same available decomposition `D`, their required answers `F` must coincide. Answers can concern attribution, joint readings, event counts after support withdrawal, or source locators, not only truth values. This criterion applies to declared observations; it establishes neither a usable decoder nor a complete set of questions. Equivalent rewordings should preserve meaning, and a material contrast should not disappear. Avoid redundant representations without imposing an atom quota.

## 2. A universal semantic engine

The aim is to share semantic principles across domains, not to assume one engine is implemented or complete. **SAS** (source assertion), **CIN** (contextual interpretation), and **SPP** (normalized proposition) distinguish source evidence, interpreted meaning, and policy-qualified comparison. They are not a formal atom identifier or a prescribed code or schema.

Different source genres and functions may require different ways of interpreting content, but this does not imply separate atomization engines by default.

A **source profile** provides an interpretive context; it is not a basis for certifying truth.

Specialization is permissible only when its necessity has been demonstrated, taking into account both the initial implementation cost and the future cost of maintenance.

## 3. Types of content

A source may contain factual assertions, observations, hypotheses, instructions or prescriptions, questions, evaluations, quotations, reports of other people's beliefs, and other semantic constructions.

The system must not automatically turn an instruction into an event that occurred, a hypothesis into an established result, a source's statement into an objective fact, or ambiguity into definite knowledge.

Preserve these distinctions in the applicable representation. A field named `modality`, `stance`, or `provenance` is not proof that the right operand or source was retained.

## 4. Epistemic justification

Three different questions must be distinguished:

- **Semantic fidelity:** Has the intended semantic content been represented correctly?
- **Source support:** Is the specific assertion supported by the specific source?
- **Epistemic warrant:** What grounds exist for accepting the assertion as knowledge about the world?

A source can demonstrably contain a false statement. Complete source traceability does not establish the truth of its content.

No local source-admission decision may automatically become world verification.

Separate an expression, an assertion of that expression, its acceptance under a named policy, sufficient possible grounds, and the historical activity that actually used particular grounds. Equal propositions or multiple source records do not establish independent origins. Retain jointly required inputs and alternative sufficient grounds separately. A derivable conclusion need not have been stated or derived by the source; a source report need not be true. Withdrawal of an attestation changes support; it does not retroactively erase an event.

## 5. Preservation of history and uncertainty

Noopedia preserves provenance, argumentation, contradictions, changes, and the boundaries of what is known.

Historically false statements, contested hypotheses, and uncertain information may have research value in their own right.

Preserving that material does not mean publishing it as established encyclopedic fact.

## 6. Reverse assembly

An encyclopedic article, Noo-View, Noo Atlas, or other output must preserve the material constraints of the claims it presents. A view may select relevant claims rather than render every atom; it must not present omitted coverage as complete.

Reverse assembly must not silently strengthen modality, change referents, drop conditions, remove attribution, or conceal material uncertainty.

**Reverse assembly is not the verbatim recovery of an original work.** Source expression, authorship, original order, and version-specific evidence must remain independently inspectable where permitted. An output may choose a different narrative sequence, but only while respecting meaningful temporal, logical, argumentative, or narrative dependencies.

This does not forbid selectively reproducing an exact expression when it is itself knowledge, a necessary representation, or a permitted source quotation. For selected content, verify exact insertion programmatically, while checking meaning, support and truth separately. Exact bytes of a malformed extraction certify only that retained rendition: not the output of a speculation or an inaccessible original.

## 7. Engineering principle

These principles establish invariants for the existing architecture; they do not, by themselves, require new tables, permanent record types, an ontology, or separate engines.

Any change to the schema or a mandatory admission path requires concrete counterexamples, a measured benefit, and independent regression verification.

---

**Implementation boundary:** These principles describe intended behavior; they do not establish that every behavior has been implemented.

## Atom structure and empirical verification

The five AM001 reference forms belong to a frozen prototype, not a fixed ontology. Later AM002 development studies distinguish authored representability, automatic extraction and projection, and prose fidelity. They do not establish complete reconstruction or a new form. TS001 is the separate, unexecuted integrated cross-source narrative test. Distinguish the question each test answers from the principles it is designed to probe.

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
