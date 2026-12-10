# Noopedia — Technical Foundations

**Project direction and bounded implementation evidence — 9 December 2026.** [Atomic identity, classification and the input boundary](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#atomic-object-identity-and-classification) supersede any interpretation of object BLOB properties or lookup dictionaries as independent knowledge storage. The existing five forms carry names, classes, definitions and measured quantities. The ten templates and fourteen layers retain their conceptual roles in human inquiry and organization of knowledge. Templates/types additionally govern editor and display views; indexes, access controls, technical history, receipts and evidence custody implement those roles without constituting competing knowledge stores. [Layer framework](reference/NOOPEDIA_2_LAYER_MODEL_V2_UPDATED.md). [Isolated Python/SQLite prototype and resolver evidence](research/atomic-input-and-unit-objects-review-2026-12-09.md) do not establish native integration. Reuse existing exact numeric functions and deterministic validation; save invalid candidates outside admitted atoms and do not infer semantic truth from a pass.

The technical work explores possible mechanisms for a wider philosophical aim: making the accumulated knowledge of humanity more interconnected, revisable, inspectable, and useful for further inquiry. This document describes **research and design foundations**, not a declaration that a complete end-to-end system is operating.

**Storage proposal:** An object would hold a compressed JSON BLOB containing its local atoms (including knowledge of its properties) and technical data. Atoms would be addressed by `(object_id, local_atom_id)`, not by standalone SQL rows. An explicit link between two atoms would record reciprocal typed references (for example `CAUSE_TO` / `CAUSED_BY`), with history-backed integrity checks and reconciliation. These are design constraints, not confirmation of a running protocol.

## Sources, interpretations, and propositions

A source can be a publication, observation record, archival document, or other material lawfully available for processing. The system must preserve the identity and specific revision of the source, the relevant evidence, and the circumstances needed to interpret its statements.

The shared semantic chain is expressed as **SAS / CIN / SPP**:

- **SAS (source assertion)** identifies what a specific source actually states and where the evidence is located.
- **CIN (contextual interpretation)** represents the meaning of a claim in context, including reference resolution, attribution, modality, negation, time, and uncertainty.
- **SPP (normalized proposition)** represents a source-grounded proposition in a form suitable for comparison and reuse, while retaining the distinctions and limits inherited from SAS and CIN.

A statement can be faithfully recorded while remaining untrue or unverified. The software should not collapse semantic fidelity, source support, and independent justification into one positive result.

The [initial atom model](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md) consolidates semantic roles, referents, qualifiers, provenance, attribution, temporal scope, evidence/support boundaries and typed relations. It is a **conceptual structure**, not a specification for a new atom table or evidence of an already implemented storage envelope. Technical implementation must be verified against actual schemas and code before modifying contracts.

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
Interconnected, versioned atomic knowledge
          ↕  human/AI inspection, correction and supplementation
          |---- optional intrinsic organization (no task) ----|
          |---- direct atom/graph access ----------------------+
                                                               ↓
                                           Contextual template selection
                                                               ↓
Articles · MPOV · Noo-View · Noo Atlas · other presentations
          ↖  Questions, criticism, corrections, new research
```

Each stage is conceptual. A historical experiment or accepted local component does not prove that the whole flow is implemented or production-ready.

## Atomization and assembly

Atomization aims to preserve reusable units of meaning without erasing the original source wording or its semantic conditions. These units should be useful across many topics and presentations, not extracted solely to reproduce the section structure of one article.

Automatic conversion quality and knowledge-model adequacy are independent engineering and scientific concerns. The converter should preserve as much supported content as possible and expose uncertain or unrepresented candidates for correction. The structure must support deliberate, local, versioned authoring and editing of meaning, then preserve its roles, operators, evidence and dependencies through actual storage and readback. A correctly entered atom should be usable by any suitable template independently of its entry route. Do not make the limits of an extraction prompt, entity template or normalization adapter the expressive limits of the model. This is a design target; present components have not established universal expressibility or human editing usability.

**Intrinsic molecules** are potentially overlapping structures derived from exact atom-internal references, bindings and eligible typed links. They do not depend on a question or template and are not a separate fact store. Task-relative selection uses atoms and exact constituent uses directly, optionally with molecular structures. The absence of a molecule does not block the ordinary composition route. Selection and priority depend on the task; explain inclusion and exclusion without assigning a permanent global rank to each atom. See the [composition model](KNOWLEDGE_MOLECULES_AND_COMPOSITION_MODEL.md#intrinsic-organization-and-task-relative-composition) and [template-driven assembly](TEMPLATE_DRIVEN_RANKING_AND_MOLECULAR_ASSEMBLY.md).

**Design-evaluation criterion (ASTRA-R2):** verify that the actually exposed decomposition determines the required typed answers under declared contexts and updates. Preserve joint bindings, not just individual values; a resolvable pointer or valid record is not a semantic oracle. A direct typed query may produce the same task-specific composition as a snapshot or recipe. Retain the query/policy/data slice for historical reproduction and track selection-predicate dependencies for live invalidation. The [R2 review](research/astra-r2-review.md) supports these scoped safeguards, not new runtime fields.

An **entity template** describes applicable fields or questions for a class of objects. An **output template** describes how knowledge is selected, grouped, and presented. They must not be conflated.

**Knowledge has no mandatory source-derived exposition order.** Source sequence should remain attached to the original; material event order, causal structure, argumentative dependencies, attribution, and narrative disclosure should be retained when meaningful. A generated description is a **new, evidence-grounded presentation**, not a verbatim restoration of its source. Its claims should resolve back to original source versions and exact evidence, with appropriate source links and rights controls. See [Original Sources, Atomization, and Narrative Assembly](SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md).

The experimental feasibility of cross-source, order-independent recomposition is not established by a pipeline diagram. [TS001](PROJECT_STATUS.md#ts001-cross-source-knowledge-to-narrative-assembly) defines ten tests and requires measured results, including negative findings and evidence links, to be published in `/docs/`. **Current TS001 status: `NOT_RUN`.**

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
