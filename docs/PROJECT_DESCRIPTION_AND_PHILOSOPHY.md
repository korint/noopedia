# Noopedia — Project Description, Purpose, and Philosophy

Noopedia studies how to organize knowledge so that a reader can trace an assertion to its evidence, compare accounts, correct an interpretation and reuse the result in further inquiry. The [introduction](START_HERE.md) and [worked example](WORKED_KNOWLEDGE_EXAMPLE.md) illustrate the approach.

## 1. An open research concept

### The guiding question

> How can humanity organize the accumulation, preservation, interconnection, and continuous development of knowledge so that the resulting knowledge structure itself helps advance further understanding?

**Knowledge → Atomization → Accumulation → Retrieval → Reconstruction**

Consider a city's [population in two different years](ATOM_WORKED_EXAMPLES.md#population). One source supplies the counts. Another might corroborate a count, revise it or measure a different population. To use the estimates together, a reader needs to recover the date, population definition and evidence for each, including any corrections. A useful representation retains these distinctions even when the observations appear in a different order or language.

### What Noopedia seeks to become

The aim is a common human scientific apparatus through which investigators can share results, examine their grounds, challenge interpretations and identify unanswered questions. Encyclopedia articles, maps and comparisons would present selections from this body of knowledge.

The project investigates atomic representation and composition, multiple perspectives (MPOV), Noo-View, Noo Atlas and collaboration between people and AI systems. The research question also applies to other implementations. See [About Noopedia](ABOUT.md) for a brief account and credits.

## 2. Vernadsky and the noosphere: the intellectual foundation

In [§61 of *Scientific Thought as a Planetary Phenomenon*](https://infoliolib.ru/philos/vernadsky/nmysl3.html), Vladimir I. Vernadsky describes a unified scientific apparatus that brings observations from different places and investigators into a common form. Access to these observations enables criticism, reflection and further scientific work. The surrounding discussion connects the dissemination of knowledge with the freedom to pursue science.

Noopedia takes this account as a starting point for the design of a contemporary scientific apparatus. The proposed ways of representing and computing with knowledge are the project's own. Scientific accessibility remains subject to source rights.

See [Vernadsky, the Noosphere, and a Common Human Scientific Apparatus](VERNADSKY_NOOSPHERE_AND_SCIENTIFIC_APPARATUS.md) for sources and the distinction between Vernadsky's account and the project's interpretation.

## 3. Three foundational ideas

### Unity of knowledge

Findings from different disciplines, periods and languages can refer to the same objects. Connecting them requires preserving the scope, sources and competing interpretations of each finding.

#### Unity without loss of organization

The [five expression forms](ATOM_SPECIFICATION.md#1-five-fixed-shapes) describe how to represent a unit of knowledge. The [ten broad templates](reference/NOOPEDIA_2_TEMPLATE_SYSTEM_V2_UPDATED.md) organize questions about different kinds of objects. The [fourteen layers](reference/NOOPEDIA_2_LAYER_MODEL_V2_UPDATED.md) distinguish aspects of inquiry such as time, space, relations, perspectives, evidence and warrant. These categories guide research and presentation; their usefulness is open to study. They do not purport to exhaust human cognition.

An open catalog of specific types refines the broad classifications. The proposed [Knowledge Tree](OBJECT_TYPES_AND_KNOWLEDGE_TREE.md) would let readers explore fields of knowledge through atomic relations to and between domain objects. A tree view, index or technical header can expose those relations without becoming a second authority for them.

### Continuity of knowledge

A correction should make it possible to recover the earlier interpretation, the evidence for the change and its consequences. Superseded explanations, new observations and unresolved questions all contribute to the history of inquiry.

### Commonality of knowledge

Knowledge develops through collective work. Others should be able to examine, criticize, reuse and extend the results, subject to source rights, access rules and safety constraints.

## 4. Not only preserving knowledge, but enabling new knowledge

A shared structure could reveal connections that individual documents leave implicit. For example, an apparent disagreement between two population estimates may lead to a question about when a city boundary changed. The discrepancy suggests a line of inquiry; establishing a boundary change requires further evidence. Whether organizing knowledge in this way helps investigators make discoveries is a research question.

## 5. People, technologies, and the work of interpretation

The envisaged system needs automatic extraction to process varied sources at reasonable cost. Extractors should expose uncertainty and omissions for inspection. Researchers, editors, students and volunteers can also contribute knowledge directly, with or without AI assistance. The proposed Noopedia@home network is one way of distributing computation and verification (§17).

An editor must be able to correct a participant, value, condition, relationship or evidence reference in the knowledge itself. Later compositions should use the correction while preserving the original source and the interpretation's previous standing. An editable representation can accommodate an imperfect extraction. Even an accurate extractor cannot recover a distinction that the representation loses on storage or retrieval.

A single publication may report incompatible hypotheses or disputed observations. The [atomic model](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#one-body-of-knowledge-many-source-bound-commitments) preserves the commitments and their attribution. The [source model](SOURCE_REGISTRY_AND_TEXT_SPAN_REFERENCES.md#first-class-sources-and-atomic-provenance) and the [four histories](EVOLUTION_OF_UNDERSTANDING_IN_ARTICLES.md#2-four-distinct-kinds-of-history) distinguish changes in the subject, its interpretation, the documents and the knowledge records.

## 6. Why the project needs an evidence-aware structure

A source can report a result, quote a critic and draw a conclusion in one paragraph. An article assembled from that paragraph must distinguish the result, the critic's position and the author's inference. Fluent prose alone gives no assurance that a writer or model preserved these distinctions.

Repeated statements also require scrutiny. Several accounts derived from one report can document its reception without providing independent confirmation of the original observation. The system should retain how assertions were recorded, interpreted, compared, selected, challenged and revised.

## 7. A source is not an atom; an atom is not a verified fact

A documentary source may be a paper, historical document, news item, official statement, web page or other permitted material. The relevant version and evidence must remain identifiable for each extracted assertion.

An [atom](ATOM_SPECIFICATION.md) represents a meaningful unit of knowledge. It may contain several observations if each remains separately addressable with its applicable context and support. The project distinguishes three stages of interpretation:

- **SAS — source assertion:** what a specific version of a source states, linked to its evidence.
- **CIN — contextual interpretation:** a reading of that assertion that resolves references and semantic roles where the context warrants it.
- **SPP — normalized proposition:** a proposition prepared for comparison and reuse under the applicable validation and admission rules.

These distinctions do not prescribe three additional record types. They help separate three questions: Did a transformation preserve the meaning? Does the cited material support that reading? What grounds are there to accept the claim about the world? Semantic fidelity and documentary support alone cannot establish the truth of a claim.

## 8. Deep semantic atomization

<a id="knowledge-not-text"></a>

### Knowledge, not text, is the subject of atomization

The boundary of an atom depends on the knowledge that the source supports. A title may identify the subject of a paragraph; a table heading may supply the unit for an entire column. Establishing one observation can require several passages, while a single sentence can support several units of knowledge. A phrase may supply necessary evidence without yielding an atom of its own.

Two examples illustrate how context affects extraction:

- In a diary, “But the day is past” alone establishes no date. Adjacent entries may identify an event and establish a change of day. Preserve the supported temporal relation with its evidence and precision. If the context establishes only relative order, a calendar date would add information the source did not supply.
- “The leaf is green on both sides” may describe a particular specimen or a defined class. The surrounding material determines which reading, if either, is justified. The referent must be sufficiently clear for that observation; it need not have a global name. Without that context, retain the evidence as appropriate but infer neither a species nor a property of all leaves.

An encyclopedia article often supplies a subject and scope through its title and headings. A diary, novel or poem can also provide knowledge, including evidence about authorship, publication or literary history. Reconstruction aims to express the knowledge for a given purpose. The source remains the authority for its wording, artistic expression and composition.

A justified finding that a source yields no atoms differs from an incomplete or failed extraction. Hypotheses, attributed beliefs, disputed claims, rules, definitions and earlier states of understanding can all qualify as knowledge when their scope and standing are preserved. Extraction must also consider secondary subjects, negation, modality, attribution and dependencies across clauses and passages.

**Compactness.** Prefer the simplest representation that preserves the intended knowledge, qualifications and evidential connections. Evaluate the semantic representation separately from source custody, storage identity, integrity checks, audit records, experimental records and the input supplied to a model for reconstruction. Removing duplicate labels may help; explicit context can legitimately require more space than the original wording. Measure compactness alongside fidelity and reuse.

**Completeness.** Test whether a missing distinction can be added, stored and recovered. An omitted but expressible participant indicates an extraction problem. Inability to express the participant's role indicates a representational limitation. Loss on readback points to a different defect. A proposed extension to the forms needs a concrete example that the existing forms cannot represent adequately.

A description of a construction may leave its builders, dates or materials unspecified. Three operations must remain distinct:

1. Extract the knowledge supported within a defined body of evidence.
2. Derive relevant questions from the known relationships.
3. Identify which answers remain absent or unresolved within that scope.

An unanswered question establishes neither a negative fact nor universal absence.

### One object, atomic knowledge, many languages

An object has a technical identity. Its localized and historical names, properties, specific type and broad template classification are knowledge expressed in atoms. Both classifications are required for an admitted knowledge object. For example, the degree Celsius has the classification `TECH / measurement_unit`. Its definition, names, symbol and relations are ordinary atoms. A unit selector displays a derived view. See the [object and classification principle](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#atomic-object-identity-and-classification) and [organization of inquiry](#unity-without-loss-of-organization).

Translations can express the same knowledge; language-specific names and usage can themselves be knowledge. A multilingual study must test equivalence and source independence separately, preserve complementary and conflicting accounts, and assess reconstruction in each language. The [water trials](research/atomic-input-and-unit-objects-review-2026-12-09.md) provide small-scale evidence on this problem. General cross-language identity remains unresolved.

## 9. Knowledge molecules: context-specific recombination

References and other meaningful relationships can link atoms into a semantic whole. A molecule is an optional grouping that may overlap others, change over time or remain implicit. Whether such groupings can be derived reliably from atomic relations is a research question. A composition can use a whole molecule, part of one, or individual atoms with their necessary dependencies.

An output template can specify a purpose, audience, level of detail, coverage, relevant relations, ordering constraints and treatment of uncertainty. A timeline may follow chronology while a technical account follows explanatory dependencies. Ranking indicates relevance to the task, not truth. A grouping's relevance depends on the relations among its atoms as well as on the individual observations.

Selection should preserve essential qualifications, material contradictions and the provenance of any corroboration. A reader should be able to inspect why material was included or omitted and which template and source versions were used.

## 10. One knowledge base, many possible expressions

A claim need not appear third in an article because it appeared in the third paragraph of the source. In contrast, an event's chronology, a proof's dependencies, a quoted speaker's identity or a novel's sequence of revelations may be part of the knowledge itself. Reordering the exposition must preserve those relations.

A generated account is a new composition. Its claims must remain traceable to specific source versions and passages. The original's words, authorship, composition and edition remain distinct from the extracted meaning. Access to the original is subject to rights and restrictions. See [Original Sources, Atomization, and Narrative Assembly](SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md).

The proposed flow is:

```text
Permitted source and its exact revision
    → source-supported assertions (SAS)
    → justified contextual interpretations (CIN)
    → comparable propositions (SPP) and provenance/relations
    → shared atomic knowledge (automatically populated, editable, versioned)
    ↔ human/AI inspection, correction and supplementation
    → controlled selection for a purpose and template
    → presentation plan, using natural semantic groupings where useful
    → article / comparison / timeline / Noo-View / Noo Atlas / other output
    → check semantic and epistemic integrity against original evidence
```

This conceptual sequence includes proposed capabilities. Actual automation, admission rules, source access, identity checks and publication status depend on the implementation. Assembly requires its own selection, coverage and ordering decisions. Reusing the resulting article elsewhere does not turn it into independent evidence for the claims it presents.

## 11. MPOV: different projections of the same subject

MPOV (Multiple Points of View) presents the same subject from different social, cultural, institutional, disciplinary or historical perspectives. Perspectives can differ in emphasis even when they agree on the facts.

For example, accounts of the space race from the USSR and the US may draw on different sources and address different questions. A comparative account can identify shared events, disagreements and uncertainties. Neither country speaks with one voice; claims require specific actors and evidence.

Selection, grouping and emphasis may vary. Each view must preserve the meaning and attribution of claims, including the distinction between a reported belief and an independently supported conclusion.

The earlier layer model proposed *Western / Soviet / Local / Consensus* lenses as selections made at read time. This historical proposal is distinct from current implementation. See [MPOV — Multiple Perspectives on Shared Knowledge](MPOV_MULTIPLE_PERSPECTIVES.md) for the conceptual model and verification criteria.

## 12. How humanity’s understanding of a subject evolves

An article on Mars may describe how earlier hypotheses gave way to later interpretations of observations. The planet's history, the history of ideas about it, revisions to the documents and changes to Noopedia's records are four different histories.

MPOV compares perspectives that may coexist. A history of understanding traces how explanations arise, interact and change. Each significant transition needs evidence. Where evidence is sparse, an article should identify the gap rather than supply a narrative of inevitable progress. See [Evolution of Understanding in Encyclopedic Articles](EVOLUTION_OF_UNDERSTANDING_IN_ARTICLES.md).

## 13. Knowledge has spatial, temporal, and semantic dimensions

- **Noo-View** explores relations among entities, events, propositions, evidence, contradictions and questions through graph, radial, spherical or temporal views. A line should denote an identifiable relation; visual proximity alone does not establish one.
- **Geo-View / Noo Atlas** connects knowledge to places, territories, planets and other geographic contexts. Geographic and astronomical views require appropriate coordinates, data and provenance.
- **Time** distinguishes changes in subjects, source statements, interpretations and accepted knowledge.

## 14. Noopedia and the open future of the noosphere

Noopedia explores whether changing how people share and organize knowledge can change how they investigate and collaborate. A possible contribution to the evolution of the noosphere is a philosophical hypothesis. The project itself is distinct from that wider planetary phenomenon.

```text
Vernadsky: scientific thought as a planetary phenomenon
       ↓
Noopedia: shared human scientific apparatus
       unity · continuity · commonality
       ↓
Potential new capacities for collective inquiry
       ↓
Possible contributions to the evolution of the noosphere
```

## 15. Research before claims of completeness

An experiment should identify its materials, what the system actually did and which conclusions the observations support. Limited test cases, unresolved references, withheld assertions, missed content and false positives all affect interpretation.

A short passage about the Eiffel Tower might support relationships to Paris, a world's fair, a year and a namesake. The evidence determines which relationships can be extracted and reused. A template can ask about the builders; a model's background knowledge cannot supply missing evidence from that passage.

[TS001](PROJECT_STATUS.md#ts001-cross-source-knowledge-to-narrative-assembly) asks whether independently sourced, unordered atoms can support multiple coherent, traceable narratives. Its ten planned subtests require recording positive, negative and inconclusive results in the main documentation. **TS001 has not been run.**

### Continuous engagement with existing scientific research

For each substantial semantic problem, the project compares existing approaches with its architecture, reuses relevant evidence and designs a minimal comparison where a question remains open. Negative and inconclusive findings belong in the record. A literature comparison can motivate a hypothesis; changing the model requires evidence and a separate decision. See [Project Status](PROJECT_STATUS.md).

[Claimify](https://aclanthology.org/2025.acl-long.348/) informs comparisons of contextual claim extraction. [Uniform Meaning Representation](https://aclanthology.org/2024.lrec-main.229/) (UMR) is a priority comparison for typed, directed links between atoms, especially across sentence boundaries. Here *vectorization* refers to those semantic relations, not numerical embeddings. The [LegalRuleML standard](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/os/legalruleml-core-spec-v1.0-os.html) provides a comparison for normative knowledge. None of these comparisons implies adoption of the external format.

## 16. The project’s engineering ethic

Prefer existing structures and validation paths when they meet the demonstrated requirements. A shared semantic core can support interpretation profiles for different sources. A specialized engine, ranking method or storage structure needs evidence of a concrete limitation, comparison with simpler alternatives, regression tests and an assessment of maintenance costs.

Models may assist interpretation, selection and generation. Source admission, factual verification, changes to canonical records and publication remain subject to the applicable source, review and commit rules.

## 17. Community-scale processing (proposal)

Noopedia@home proposes two ways to contribute computation and verification. A participant could authorize a limited share of an AI provider budget through centrally managed API credentials, or run a Python worker with local credentials or a local model. Either mode could support candidate extraction or independent verification, and a task could combine both modes. The proposal draws on SETI@home.

An initial benchmark would measure behavior and cost with one project-controlled key and fixed inputs, prompts, model versions and schemas. A separately reviewed reference set would provide the correctness standard. Routine tasks would receive two blind, separately identified candidate executions. Agreement would lead to an additional source-grounded check by the server or an authorized contributor. Disagreement or unsupported agreement would lead to HOLD or adjudication.

Different keys can reach the same model, so reasoning and validator independence require separate assessment. Participation confers no authority to bypass semantic, provenance, admission or publication controls. The protocol, Python client, credential broker and verification network remain proposals. See [Noopedia@home — Distributed Knowledge Processing and Independent Verification](DISTRIBUTED_VOLUNTEER_PROCESSING.md).

## 18. Openness, stewardship, and unresolved choices

Public methods and reproducible evidence allow independent scrutiny. Source rights, outbound licensing, access rules and governance remain distinct policy questions. Historical proposals on commercial access, governance and source acquisition differ. Adopting one requires an explicit policy decision. Determining whether it has been implemented requires checking the actual system. Open methods do not override copyright or license terms.

## 19. What success would mean

The proposed approach can be assessed by examining whether:

- storage and retrieval preserve meanings, bindings, qualifications and evidence;
- automatic extraction across genres produces useful initial knowledge at a measurable correction cost;
- a local correction preserves history and unrelated content, and later outputs reuse it without re-extracting the source;
- different templates retrieve the relevant knowledge and expose selection decisions, with or without molecular groupings;
- readers can distinguish supported, disputed, hypothetical and unknown claims within a specified scope;
- provenance checks detect circular and duplicated corroboration;
- accounts distinguish changes in the subject from changes in understanding and differences in perspective; and
- semantic, temporal and geographic views help readers examine these distinctions.

Each criterion concerns observable behavior. The [project status](PROJECT_STATUS.md) distinguishes experimental results from proposed capabilities.

## Reading next

- [Vernadsky, the Noosphere, and a Common Human Scientific Apparatus](VERNADSKY_NOOSPHERE_AND_SCIENTIFIC_APPARATUS.md) — philosophical foundations and sources.
- [MPOV — Multiple Perspectives on Shared Knowledge](MPOV_MULTIPLE_PERSPECTIVES.md) — comparative accounts and attribution.
- [Evolution of Understanding in Encyclopedic Articles](EVOLUTION_OF_UNDERSTANDING_IN_ARTICLES.md) — histories of interpretation.
- [Semantic and Epistemic Principles](SEMANTIC_AND_EPISTEMIC_PRINCIPLES.md) — meaning, evidence and warrant.
- [Template-Driven Ranking and Molecular Assembly](TEMPLATE_DRIVEN_RANKING_AND_MOLECULAR_ASSEMBLY.md) — contextual ranking.
- [Original Sources, Atomization, and Narrative Assembly](SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md) — source evidence and narrative dependencies.
- [Knowledge Lifecycle and Architecture](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md) — technical design.
- [Noopedia@home](DISTRIBUTED_VOLUNTEER_PROCESSING.md) — proposed distributed processing and verification.
- [Documentation Guide](README.md) — reading paths.
