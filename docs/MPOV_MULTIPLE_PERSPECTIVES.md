# Noopedia — MPOV: Multiple Perspectives on Shared Knowledge

**Design and evaluation criteria.** The proposed projections have not been validated as a production system.

## 1. What MPOV means

Multiple Points of View (MPOV) lets a reader compare accounts of the same subject from explicitly identified perspectives. A perspective describes a position from which someone examines the subject. A projection is the selection and arrangement of shared knowledge for that perspective.

An institution, discipline, community, place or historical period can shape the questions an account asks. Two observers may agree on an event and its date yet emphasize different causes, consequences or evidence. An account of a disputed belief can document who expressed it and why it mattered without endorsing its content.

## 2. An illustrative comparison: the USSR and the United States

Consider an article about a historical episode of the space race or the Cold War:

- A **Soviet perspective** may foreground the goals, institutions, public language, scientific achievements, and political context of the USSR, as evidenced by identified sources from that setting.
- A **US perspective** may foreground corresponding American institutions, strategic concerns, political debates, scientific priorities, and contemporary interpretations, again supported by identified sources.
- A **comparative projection** may place these emphases alongside each other, identify shared empirical anchors, and explain meaningful differences of attention, framing, and interpretation.

These examples are hypothetical. Identify the actor, organization, author, date, audience and type of source where possible. One official statement cannot establish what an entire population believed. A change of projection preserves the event identity, chronology, measurements and evidence paths, including any documented dispute about the historical record.

## 3. Projection, not a parallel truth store

A projection can filter, group and order atoms or particular observations within them. Each selected observation retains its applicable conditions, stance and evidence. A reader should be able to inspect how the account was assembled:

- **Whose view?** The actor, publication, institution, school, or carefully delimited group, with its temporal and geographic context.
- **Which sources?** Exact source passages, provenance, versions, and possible source dependencies.
- **What changes?** The emphasis, subset, terminology in attributable quotations, interpretive grouping, and presentation sequence.
- **What is common?** Shared empirical reference points and claims supported across relevant sources.
- **What is disputed?** Genuine interpretive or factual conflicts, not invented disagreements arising merely from a different presentation order.
- **What is unknown?** Missing or uncertain evidence, limitations of corpus coverage, and unresolved attribution.

Different projections may legitimately emphasize different features without contradicting one another. They may also contain competing interpretations that require explicit epistemic comparison. No projection should silently turn an attributed viewpoint into an independently established fact.

The underlying claims are not created by the projection. A single historical source may present two competing explanations, or quote one in order to reject it. Preserve both source-bound occurrences, the original speakers and the reporting or critical stance, then expose the disagreement as warranted in each relevant view. Multiple sources can also attest the same view without constituting independent support. See [contradiction versus change](SEMANTIC_AND_EPISTEMIC_PRINCIPLES.md#contradiction-versus-change) and [atomic evidence paths](SOURCE_REGISTRY_AND_TEXT_SPAN_REFERENCES.md#first-class-sources-and-atomic-provenance).

## 4. Relationship to interpretation and verification

In the [commission example](ATOM_WORKED_EXAMPLES.md#committee), agreement about the measurements coexists with disagreement about the rule. A projection that assigns the objection to the measurements changes the reviewer’s position. The [R2 working specification](ATOM_SPECIFICATION.md) distinguishes a reference to a value or binding (`part`) from the proposed reference to an entire root expression (`atom`). In either case, citing the target conveys no endorsement.

Assess evidential weight for each claim. Count neither the number of views nor the number of publishers as a proxy for independent corroboration.

Preserve at least the distinctions between:

1. **A source's wording and stance** — what a particular actor actually said or emphasized.
2. **An evidence-grounded account of the subject** — what is supportable in the checked material.
3. **A reader-selected projection** — what the user chooses to focus on and how the relevant content is arranged.
4. **A contested or false historical claim** — a possible object of historical research, not automatically a true assertion about the world.

Source provenance and epistemic review apply to every projection. In particular, labels such as “Soviet,” “American,” or “Western” must not be inferred solely from language, geographic origin, or a single quotation. Source-school classification itself may be disputed and should remain reviewable.

## 5. MPOV and the history of understanding

MPOV and intellectual history are **distinct complementary dimensions**:

- **MPOV:** how different actors, traditions, or communities approach the subject, including at the *same* time.
- **Evolution of understanding:** how those views appeared, changed, interacted, were challenged, or acquired or lost evidential support over time.

For example, a reader could compare Soviet and US perspectives on one period, then move forward in time to study how each perspective evolved. A Noopedia article should be capable of explaining historically significant changes of understanding **without making the reader switch to a separate MPOV view**. See [Evolution of Understanding in Encyclopedic Articles](EVOLUTION_OF_UNDERSTANDING_IN_ARTICLES.md).

## 6. MPOV in articles and visualizations

An article can pair a common account with contrasting passages, parallel timelines, thematic filters, comparative tables or source lists. Each rendering should distinguish source claims, interpretations and independently supported conclusions.

The same perspective definitions could inform Noo-View's graph, radial, spherical, and temporal modes and geographically grounded Noo Atlas views. These views present relations, positions, and contrasts: their appearance is not itself evidence of a factual connection.

An earlier design explored **Western / Soviet / Local / Consensus** lenses as read-time projections over source-attributed knowledge. These examples illustrate the perspective mechanism, not proof of implementation or a requirement to preserve any particular database model.

## 7. Evaluation requirements

A functional MPOV implementation should pass independent cases in which:

1. **Two perspectives differ mainly in emphasis**, not in claims of fact. Both must produce meaningfully distinct, source-supported presentations.
2. **Perspectives disagree on an interpretation.** The disagreement, author, supporting reasons, and uncertainty remain visible.
3. **A source perspective is uncertain or misclassified.** The system avoids fabricated national or institutional attribution and supports correction.
4. **A user changes projection.** Canonical claims, source versions, evidence anchors, and epistemic statuses remain stable; the explanatory selection may change.
5. **The comparison spans several periods.** A chosen perspective and the development of that perspective over time can be shown separately and together.
6. **Source coverage is asymmetric.** The system identifies missing coverage rather than implying that a missing perspective is empty or that one side's record has been disproved.

These tests concern what a reader can recover. They can be applied to the [SAS/CIN/SPP processing model](TECHNICAL_FOUNDATIONS.md) and existing provenance, template and view components without assuming a fixed taxonomy of schools or a particular storage layout.

See also [Project Philosophy](PROJECT_DESCRIPTION_AND_PHILOSOPHY.md) and [Vernadsky and the Common Scientific Apparatus](VERNADSKY_NOOSPHERE_AND_SCIENTIFIC_APPARATUS.md).

## 8. Alternative readings versus perspectives

A text may admit multiple interpretations before any contextual perspective is selected. A source assertion and its alternative contextual readings must not be conflated with different authors' statements, conflicting source accounts or independent corroboration. Surrounding evidence can resolve a linguistic ambiguity; otherwise alternatives remain qualified or held. MPOV can display supported situated interpretations, but does not automatically promote every reading to an established SPP. [LegalRuleML's representation of alternative interpretations](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/os/legalruleml-core-spec-v1.0-os.html) provides a comparative research direction, not a direct equivalence to CIN or a new implementation requirement.


## S07 research observation — competing readings and rule applicability (non-normative)

LegalRuleML §4.2.4 and Annex F, examples 11–12, associate competing formal interpretations with their sources. A priority between applicable rules or a qualified exception can explain a different outcome without any disagreement between interpreters. In such a case the projection should show the applicable rule and its scope. The comparison supplies no criterion for adjudicating legal validity.

## Cross-source preparation (non-normative)

One lab fixture (internal) kept both source-scoped reports with their evidence paths, even when an explicitly single-valued measurement at the same referent and slot made them incompatible. Moving one report to a different slot removed the license to derive that incompatibility, not the report. A disagreement record about attestations is not a world claim or a reason to suppress a perspective. This did not measure MPOV, historical changes, source truth or independent corroboration.

The real-dossier reconciliation (internal) keeps initial NASA reporting, retrospective reuse, attributed Thomas refinement, and modeled physical phases separate for one referent. Differences across observation conditions, methods or publication dates do not license conflicting community perspectives, an equivalence, or a truth vote. Exact comparability is not established. In [RC1](RESEARCH_TESTS_AND_RESULTS.md#real-cross-source-composition-rc1), the LAB separates those histories and does not count the recap as independent support or equate the two 33-minute estimates; hiding lineage loses an obligation even when values survive. This is not a new MPOV selection or TS001.07 measurement.

## A comparison for TS001.07

PerSphere associates each query with two opposing claims and evaluates coverage of the perspectives represented in the retrieved sources. It supplies a candidate retrieval baseline. Add a separate Noopedia control with two institutions that agree about the event but emphasize different evidence. For each view, assess the shared facts, attributed differences, omitted relevant evidence and source versions. The history-of-understanding arm additionally needs period-specific sources. [PerSphere](https://aclanthology.org/2025.acl-long.1057/) · [Registered protocol](research/ts001-planned-study.md).
