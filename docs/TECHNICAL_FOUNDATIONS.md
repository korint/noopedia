# Noopedia — Technical Foundations

**Knowledge → Atomization → Accumulation → Retrieval → Reconstruction**

An atom represents a meaningful unit of knowledge. It may contain several observations that a reader can retrieve separately. The [R2 working specification](ATOM_SPECIFICATION.md) defines five expression forms, their value structure and the status of proposed additions. An extensible semantic vocabulary supplies the domain terms. The [ten object templates and fourteen conceptual layers](reference/NOOPEDIA_2_LAYER_MODEL_V2_UPDATED.md) organize inquiry, editing and presentation; they do not prescribe additional expression forms.

The [design decision of 9 December 2026](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#atomic-object-identity-and-classification) treats names, classifications, definitions and measured quantities as knowledge. An index can expose a name for lookup, but the atom retains its source, language and period of use. This distinction allows two historical names to coexist without making a display label the authority for either. The [Python/SQLite prototype](research/atomic-input-and-unit-objects-review-2026-12-09.md) tested input and resolution in isolation. It did not establish native integration. Exact numeric functions and deterministic checks test representation; invalid candidates remain separate from admitted atoms. Passing those checks cannot establish truth.

In the [proposed storage design](OBJECT_CONTAINED_ATOMS_AND_LINK_INTEGRITY.md), a compressed JSON BLOB holds an object's local atoms and technical data. The pair `(object_id, local_atom_id)` addresses a stored atom. Reciprocal typed links (for example `CAUSE_TO` / `CAUSED_BY`) support integrity checks and reconciliation against history. These storage addresses serve a different purpose from the local handles in a versioned R2 example.

## Sources, interpretations, and propositions

A source can be a publication, observation record, archival document, or other material lawfully available for processing. The system must preserve the identity and specific revision of the source, the relevant evidence, and the circumstances needed to interpret its statements.

Three analytical stages distinguish the documentary record from the interpretation used for comparison. Their labels describe processing roles, not required fields on an R2 atom:

- **SAS (source assertion)** identifies what a specific source actually states and where the evidence is located.
- **CIN (contextual interpretation)** represents the meaning of a claim in context, including reference resolution, attribution, modality, negation, time, and uncertainty.
- **SPP (normalized proposition)** represents a source-grounded proposition in a form suitable for comparison and reuse, while retaining the distinctions and limits inherited from SAS and CIN.

A statement can be faithfully recorded while remaining untrue or unverified. The software should not collapse semantic fidelity, source support, and independent justification into one positive result.

When equivalent knowledge recurs, accumulation can add documentary support to the same content. Reprints may share an origin. Incompatible values or interpretations remain retrievable with their respective conditions and evidence. See [evidence and retrieval](ATOM_EVIDENCE_AND_RETRIEVAL.md).

## Conceptual knowledge flow

```text
Permitted sources + evidence
          ↓
Automatic converter or authored contribution
          ↓
Source assertions and contextual interpretation
          ↓
Candidate atomic knowledge + provenance
          ↓
Independent checks / review / controlled admission
          ↓
Accumulation of versioned atoms and documentary support
          ↕  human/AI inspection, correction and supplementation
          |---- optional intrinsic organization (no task) ----|
          |---- direct atom/graph access ----------------------+
                                                               ↓
                                          Retrieval for a stated task
                                                               ↓
                                          Reconstruction for the reader
                                                               ↓
Articles · MPOV · Noo-View · Noo Atlas · other presentations
          ↖  Questions, criticism, corrections, new research
```

Each stage is conceptual. A historical experiment or accepted local component does not prove that the whole flow is implemented or production-ready.

## Atomization and assembly

Atomization aims to preserve reusable units of meaning without erasing the original source wording or its semantic conditions. These units should be useful across many topics and presentations, not extracted solely to reproduce the section structure of one article.

A missed distinction can originate in extraction, representation, storage or retrieval. To locate the loss, compare the automatic result with an authored or corrected atom. Read both back through the same interface and check the roles, operators, evidence and dependencies available to the same template. Preserve unresolved candidates for correction. This comparison tests a specific capability; general expressibility and the usability of human editing remain open questions.

**Intrinsic molecules** are potentially overlapping structures derived from exact atom-internal references, bindings and eligible typed links. They do not depend on a question or template and are not a separate fact store. Task-relative selection uses atoms and exact constituent uses directly, optionally with molecular structures. The absence of a molecule does not block the ordinary composition route. Selection and priority depend on the task; explain inclusion and exclusion without assigning a permanent global rank to each atom. See the [composition model](KNOWLEDGE_MOLECULES_AND_COMPOSITION_MODEL.md#intrinsic-organization-and-task-relative-composition) and [template-driven assembly](TEMPLATE_DRIVEN_RANKING_AND_MOLECULAR_ASSEMBLY.md).

The earlier [ASTRA-R2 design review](research/astra-r2-review.md) proposes testing which questions a consumer can answer after decomposition and updates. For example, a consumer that receives the right values and dates in separate lists may still be unable to pair them. Compare direct queries with snapshots or recipes on the same input. Historical replay requires the query, policy and data used at the time. A live view must also track changes that can alter membership, including newly eligible records. These are evaluation criteria, distinct from the R2 language proposal.

An **entity template** describes applicable fields or questions for a class of objects. An **output template** describes how knowledge is selected, grouped, and presented. They must not be conflated.

**Knowledge has no mandatory source-derived exposition order.** Source sequence should remain attached to the original; material event order, causal structure, argumentative dependencies, attribution, and narrative disclosure should be retained when meaningful. A generated description is a **new, evidence-grounded presentation**, not a verbatim restoration of its source. Its claims should resolve back to original source versions and exact evidence, with appropriate source links and rights controls. See [Original Sources, Atomization, and Narrative Assembly](SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md).

[TS001](PROJECT_STATUS.md#ts001-cross-source-knowledge-to-narrative-assembly) specifies ten tests of cross-source reconstruction without source exposition order. The suite remains `NOT_RUN`; its reporting plan includes negative findings and links to the evidence.

## Views and historical context

- **MPOV** makes differently situated, source-grounded perspectives available as projections over shared knowledge; different emphases do not necessarily amount to incompatible facts.
- **Evolution of understanding** makes it possible for articles to describe how interpretations and explanations changed over time, separately from the history of the subject itself or the database's audit trail.
- **Noo-View** and **Noo Atlas** explore semantic, temporal, geographic, and planetary presentations, with no implication that the rendering technology or present interaction model is final.

These presentations must not silently strengthen the epistemic status of the knowledge they show.

## Processing, verification, and change

Proposed execution methods include centrally operated tools and voluntary distributed processing. Multiple independently executed candidates can be compared, but their agreement alone is not proof of correctness; support against exact source passages and controlled review remain essential.

A correction or source update should preserve prior context and allow affected representations to be reconsidered. Changes to schemas, storage, review requirements, or services should be justified by concrete counterexamples and independently checked regressions, with attention to future maintenance costs.

## Safety and engineering limits

Source permissions, licensing, privacy, credential custody, untrusted clients, prompt injection, and data provenance require explicit boundaries. Contributed computation must not grant automatic publication authority. The project's intent to support collective inquiry does not nullify the rights of source creators or the need for reliable validation.

For a fuller conceptual processing map, see [Knowledge Lifecycle and Architecture](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md).
