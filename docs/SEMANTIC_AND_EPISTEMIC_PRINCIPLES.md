# Noopedia — Semantic and Epistemic Principles

An assertion can accurately report a hypothesis that later proved false. Three questions therefore require separate answers: what does the claim mean, which passage supports that reading, and what warrants accepting it as true? The [R2 working specification](ATOM_SPECIFICATION.md) describes the representation of claims. The following experimental results concern the limits of what a consumer can infer from that representation or from earlier research formats.

## Evidence from bounded studies

EKE-03A Addendum 03 (internal) distinguishes reverse lookup, inference by exchanging roles, symmetry and a separately asserted reverse relation. A vector can point to an existing parameter occurrence. A qualified inverse transformation can inspect the associated quantity without creating a second attestation or assigning a parameter to an unsupported role. In that fixture `null` meant unresolved, not zero. It is not an R2 value.

EKE-03A (internal) compared a natively represented relation, a separately justified mapping of roles and a proposed enrichment. A semantic vector can expose an existing relation without asserting another one. Following it preserves the original modality, polarity, status and dependencies. A type-correct link alone cannot recover a missing contrast or turn a possible event into an occurrence.

In EKE-01 (internal), models could agree on an erroneous attachment to a whole root or an unsupported cross-source identification. An alignment between passages, identity of the event described and independence of the sources each require their own justification. Evidence for one operation need not support another.

In [EXP-35-R1](research/am002-exp35-r1-occurrence-transport.md), an address could resolve to the set of operands without identifying the intended member. Withholding the operation prevented misuse but did not repair the missing distinction. Neither audit metadata nor an authored role map established equivalence or independent support.

EKE-02-R1 (internal) took a common event as a supplied premise. The two descriptions retained different assertions and subevents. The test did not discover the correspondence or establish independent support. It also distinguishes a condition on one binding from a condition on the proposition as a whole.

Acceptance of these studies applies to their stated experimental conditions.

## 1. Semantic content

Noopedia distinguishes the original linguistic expression, its contextualized semantic content, referents, and the relationships between them.

Semantic equivalence cannot be established solely by matching words or by the identity of entities.

For the knowledge extracted from a source, atomization preserves the typed roles of a predicate and its material qualifications: scope of negation, modality and conditions, attribution and its content, temporal roles, and uncertainty.

### Context, interpretation and temporal binding

An atom represents a meaningful unit of knowledge and may contain several independently addressable observations. The text needed to interpret one observation can span a definition, an attributed quotation and a table. Retain the relevant passages even when none supplies an additional assertion on its own.

Context may identify a particular subject without giving it a globally unique name. Replacing an unresolved individual with a class changes the claim. When the evidence does not settle a material ambiguity, retain the competing readings with their qualifications or leave the interpretation unresolved.

An event's occurrence, a state, its validity interval, an observation and a report are different semantic roles for time. A date attached to one does not automatically apply to the others. A state described in a year need not persist throughout that year. Changes inferred from successive states need explicit premises and must not acquire unsupported dates. Normative force, exceptions and applicability belong to rules; they are not claims that the regulated events occurred. A revisable inference is distinct from a correction of its underlying source assertion.

### Preservation is relative to declared observations

A decomposition preserves a specified set of observations if their answers remain recoverable from the components and their bindings, including after the updates under study.

For example, “Ivan bought an apple for EUR 5; Peter bought a pear for EUR 3” and “Ivan bought a pear for EUR 3; Peter bought an apple for EUR 5” have the same buyers, items, amounts and total. If atomization keeps only those separate lists, it cannot determine who bought the apple or how much Ivan paid. Keeping the roles associated with each purchase instance repairs that loss for these questions. The same information could be held in one joint expression or in explicitly linked components; a particular physical storage format does not follow from the example.

In notation, `D(x) = D(y) ⇒ F(x) = F(y)`: if two admissible interpretations have the same available decomposition `D`, their required answers `F` must coincide. Answers can concern attribution, joint readings, event counts after support withdrawal, or source locators, not only truth values. This criterion applies to declared observations; it establishes neither a usable decoder nor a complete set of questions. Equivalent rewordings should preserve meaning, and a material contrast should not disappear. Avoid redundant representations without imposing an atom quota.

<a id="am002-scoped-principles"></a>

### Scientific principles from EXP-33 and ARCH-01

These are architectural interpretations of scoped evidence, not universal theorems or new schema requirements. The [scientific synthesis](research/am002-exp33-arch01-consolidated-findings.md) gives the measured fragment and counterexamples.

| Principle | Evidence and limit |
| --- | --- |
| **A. Knowledge is not its storage representation.** | The [EXP-33A](RESEARCH_TESTS_AND_RESULTS.md#am002-exp33a) CASE-06/08 fixed-Q witness preserves local knowledge under different organizations; it does not equate complete graphs. |
| **B. Addressability is not assertion.** | [EXP-32](RESEARCH_TESTS_AND_RESULTS.md#am002-exp32) moves a supported dependent expression with a required map and inherited standing; an independent storage address does not assert the child or create own evidence. |
| **C. Interpret the particular use in context.** | [ARCH-01-R1](RESEARCH_TESTS_AND_RESULTS.md#am002-arch01-r1) distinguishes dependencies, bindings, modifiers and standing at different uses of identical bodies. The bounded reader does not establish context closure for arbitrary representations. |
| **D. Technical validity is not semantic correctness.** | [EXP-33B](RESEARCH_TESTS_AND_RESULTS.md#am002-exp33b) RESCUE-v2 admits 14/14 technically, with only two scoped preservations; [ARCH-01](RESEARCH_TESTS_AND_RESULTS.md#am002-arch01) conversion checks a map-preserving representation, not every interpretation. |
| **E. Structural identity is not semantic identity.** | [ARCH-01](RESEARCH_TESTS_AND_RESULTS.md#am002-arch01) controls distinguish similar expressions by binding, scope and warrant. Matching names, identifiers, values or graph shapes do not license a merge. [ARCH-02 scoped accepted evidence](RESEARCH_TESTS_AND_RESULTS.md#am002-arch02) also distinguishes directional/partial use-set correspondence from entity identity, assertion identity and evidence independence. |
| **F. Content equivalence is not evidence independence.** | [ASTRA-R2](research/astra-r2-review.md) and [ARCH-01](RESEARCH_TESTS_AND_RESULTS.md#am002-arch01) distinguish joint premises, sufficient alternatives and shared origins; matched content leaves evidence dependence independent, dependent or unresolved. |
| **G. Completeness is relative to declared requirements.** | [EXP-26/EXT](RESEARCH_TESTS_AND_RESULTS.md#am002-exp26-ext) and [EXP-33A](RESEARCH_TESTS_AND_RESULTS.md#am002-exp33a) test bounded obligations/observations. Successful selection for one template is not permission to delete other knowledge. |
| **H. Do not design around one weak model.** | [EXP-33B](RESEARCH_TESTS_AND_RESULTS.md#am002-exp33b) separates profile-specific extraction/formalization errors from expressivity. Prefer a generally suitable representation over architectural compensation for one measured profile. |
| **I. Additional complexity needs evidence.** | [EXP-33B](RESEARCH_TESTS_AND_RESULTS.md#am002-exp33b) finds no robust FRAME/AUDIT advantage and does not test a materialized SOF. Calls, intermediate structures and audit layers need comparative evidence before becoming mandatory. |

<a id="2-a-universal-semantic-engine"></a>

## 2. Shared semantic principles for knowledge

The [knowledge-first principle](PROJECT_DESCRIPTION_AND_PHILOSOPHY.md#knowledge-not-text) makes the intended meaning the basis of comparison across genres. A source profile can help distinguish a prescription in a regulation from a description in a report. It cannot certify either claim as true.

The [SAS/CIN/SPP model](TECHNICAL_FOUNDATIONS.md) distinguishes a source assertion, a contextual interpretation and a normalized proposition suitable for comparison. These are analytical roles, not atom identifiers. A specialized processing route needs evidence of a distinction the shared approach misses and an assessment of implementation and maintenance costs.

## 3. Types of content

An objection to a rule governing two quantities gives no evidence that either value is wrong. The [commission example](ATOM_WORKED_EXAMPLES.md#committee) grounds acceptance of the two measurements independently of the objection. A joint judgment remains about the pair. Two independent denials require two targets with separate negative scope. For instance, if P holds and Q fails, denial of their conjunction is true while denial of each is false. [Scope and attribution](ATOM_SCOPE_AND_QUALIFICATIONS.md)

A question can document a research concern without asserting its answer. An instruction can establish an obligation without documenting compliance. Interpret metaphors, transitions and quotations in context before deciding whether they supply knowledge. Distinguish passages that support no separate claim from candidates whose interpretation remains unresolved.

The 12 December proposal distinguishes doubt about a measured value from a confidently asserted approximation. An attributed belief in non-occurrence puts the negation inside the belief. Denying that the person holds the belief puts negation outside it. The proposed placement rules identify that scope for each binding and each joint qualification. [Annotation scope](ATOM_SCOPE_AND_QUALIFICATIONS.md) · [Quantitative modifiers under consideration](ATOM_VALUE_CONSTRUCTORS.md)

## 4. Epistemic justification

Three different questions must be distinguished:

- **Semantic fidelity:** Has the intended semantic content been represented correctly?
- **Source support:** Is the specific assertion supported by the specific source?
- **Epistemic warrant:** What grounds exist for accepting the assertion as knowledge about the world?

A source can demonstrably contain a false statement. Complete source traceability does not establish the truth of its content.

No local source-admission decision may automatically become world verification.

Separate an expression, an assertion of that expression, its acceptance under a named policy, sufficient possible grounds, and the historical activity that actually used particular grounds. Equal propositions or multiple source records do not establish independent origins. Retain jointly required inputs and alternative sufficient grounds separately. A derivable conclusion need not have been stated or derived by the source; a source report need not be true. Withdrawal of an attestation changes support; it does not retroactively erase an event.

### Contradiction versus change

Compare commitments, not strings or isolated values. Align the referents and event identity, argument and measurement roles, units/precision, world-time scope, conditions, polarity, modality and attribution. Record the justification for incompatibility in the applicable context. If alignment, interpretation or evidence is unsettled, preserve the claims and the uncertainty rather than inventing either equivalence or contradiction.

- A city's population in 1900 and in 1950 describes different times, not necessarily disagreement. Different population boundaries, estimates or measurement methods can also explain apparent differences.
- Two historians dating the same resolved event differently under comparable calendar and event-role conventions may disagree. An observation date, report date and proposed event date are not interchangeable.
- A scientist's revised result may be a refinement or a documented correction. Preserve the earlier measurement, the act of revision and its evidence; do not infer correction or truth from recency.
- Competing theories can coexist with different or incomplete support. A document can report, quote, criticize or reject a theory without endorsing it. Represent the speaker's claim, the reporting or critical stance, and any separate warrant for the content.

A general atom can collect equivalent attestations, but material differences stay recoverable. Do not equate frequency with independent confirmation or neutrality with silently flattening conflict. See [MPOV](MPOV_MULTIPLE_PERSPECTIVES.md#3-projection-not-a-parallel-truth-store) and the [four histories](EVOLUTION_OF_UNDERSTANDING_IN_ARTICLES.md#2-four-distinct-kinds-of-history).

## 5. Preservation of history and uncertainty

Accumulate new knowledge without overwriting original assertions, qualifications, interpretations or attestations. A new basis for an otherwise identical proposition need not duplicate the proposition, but its exact source and epistemic scope remain independently inspectable. Typed addressing and a valid digest establish mechanical integrity, not a correct role assignment or warrant; the origin owns its role decision. A licensed projection, including a directional view, does not create new independent evidence. Non-occurrence, occurrence with an adverse outcome, occurrence with no stated outcome, occurrence with an explicitly unknown outcome, uncertainty about occurrence, and source silence are distinct. Deny only the commitment in scope: no decision to reject a pair does not exclude other decisions. Silence does not support a negative event assertion, an unknown assertion, or a claim that no evidence exists elsewhere.

A superseded theory may still support a [history of understanding](EVOLUTION_OF_UNDERSTANDING_IN_ARTICLES.md). Preserve its arguments, dates and provenance alongside the evidence that led to its rejection.

## 6. Reverse assembly

An encyclopedic article, Noo-View, Noo Atlas, or other output must preserve the material constraints of the claims it presents. A view may select relevant claims rather than render every atom; it must not present omitted coverage as complete. Evaluate coverage against the intended source commitments, and fidelity against the actual supplied knowledge and complete task. Inspect contradictions, role or value transfers, scope loss and unsupported additions separately, even in otherwise complete prose. An unavailable answer is not a semantic failure.

Reverse assembly must not silently strengthen modality, change referents, drop conditions, remove attribution, or conceal material uncertainty.

**Reverse assembly is not the verbatim recovery of an original work.** Source expression, authorship, original order, and version-specific evidence must remain independently inspectable where permitted. An output may choose a different narrative sequence, but only while respecting meaningful temporal, logical, argumentative, or narrative dependencies.

This does not forbid selectively reproducing an exact expression when it is itself knowledge, a necessary representation, or a permitted source quotation. For selected content, verify exact insertion programmatically, while checking meaning, support and truth separately. A byte match against faulty OCR certifies fidelity to that rendition alone, not to an inaccessible original.

## 7. Engineering principle

Test a proposed change to a schema or mandatory admission path against a reproducible counterexample, measure the gain and check independently for regressions. These design criteria do not establish implementation status.

## Atom structure and empirical verification

The [R2 working language](ATOM_SPECIFICATION.md) fixes five expression forms while leaving the semantic vocabulary extensible. The frozen AM001 prototype has its own serialization. AM002 studies separately tested authored representation, automatic extraction, projection and prose fidelity. None establishes complete reconstruction. TS001, the integrated cross-source narrative test, remains unexecuted.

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
