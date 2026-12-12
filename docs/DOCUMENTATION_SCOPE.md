# Noopedia — Documentation Scope and Evidence Boundaries

Use the [R2 specification](ATOM_SPECIFICATION.md) for the syntax of current examples and the [decision table](DOCUMENTATION_STATUS_AND_DECISIONS.md#atom-specification-review) for adoption status. Read historical packets under the contracts that generated them. A conceptual taxonomy, a storage diagram and a test result answer different questions.

**Architectural decisions of 9 December 2026.** Names, synonyms, symbols and classifications are knowledge atoms; the broad template and specific object type are mandatory classification atoms for admitted knowledge objects. The ten templates are meaningful, non-exhaustive classifications for human inquiry and research/editor/default display, not separate storage schemas. All fourteen layers and their five distinct functions remain part of the concept, not merely implementation conveniences. Celsius is `TECH / measurement_unit`; `UNITS` is a derived selectable view, with new unit registration separate from editing. [Current principles](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#atomic-object-identity-and-classification) · [input validator and unit references](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#atomic-input-and-typed-references) · [template/type profiles](reference/NOOPEDIA_2_TEMPLATE_SYSTEM_V2_UPDATED.md#templates-as-research-editor-and-display-profiles) · [review and isolated evidence](research/atomic-input-and-unit-objects-review-2026-12-09.md). The five forms remain the reference set; the candidate format and resolver are provisional, not canon or production.

## What the documentation represents

Noopedia studies whether organizing human knowledge differently can help people discover connections, compare interpretations, and ask better questions. These documents describe the research as well as the software. An implementation is one way to test the approach, not a definition of the project.

The [knowledge-first principle](PROJECT_DESCRIPTION_AND_PHILOSOPHY.md#knowledge-not-text) applies throughout current documentation: extract knowledge from contextual evidence, represent it compactly, and reconstruct knowledge, not all meaningful source content. Historical contracts and reports retain their original scopes and wording; a result measured against historical semantic obligations is not automatically a measurement of knowledge-only completeness. This clarification does not itself authorize a schema or protocol change.

Alongside the project's philosophical aims, distinguish five kinds of claims:

1. **Hypothesis** — a question or expectation that has not been established by evidence.
2. **Proposal** — a candidate design, method, or protocol; it is not yet an accepted contract.
3. **Experimental implementation** — what was built or exercised in a named prototype or run, without implying deployment or general validity.
4. **Verified finding** — what the named evidence and checks support within a stated scope. Editorial verification, replay, independent review, and independent replication are different checks.
5. **Established architectural decision** — a choice explicitly adopted for a stated scope. Adoption is not evidence that the design has been implemented or validated in production.

## Where to look

Start with the [plain-language overview](START_HERE.md) and the [worked example](WORKED_KNOWLEDGE_EXAMPLE.md). The public selection contains explanations and scoped results, not the underlying research workspace. See [evidence availability](RESEARCH_TESTS_AND_RESULTS.md#evidence-availability).

- [`PROJECT_DESCRIPTION_AND_PHILOSOPHY.md`](PROJECT_DESCRIPTION_AND_PHILOSOPHY.md) — central concept, guiding question, and research direction.
- [Documentation Guide](README.md) — reading paths for the project concept, model, architecture, and development status.
- [`VERNADSKY_NOOSPHERE_AND_SCIENTIFIC_APPARATUS.md`](VERNADSKY_NOOSPHERE_AND_SCIENTIFIC_APPARATUS.md) — intellectual roots and the open noosphere hypothesis.
- [`MPOV_MULTIPLE_PERSPECTIVES.md`](MPOV_MULTIPLE_PERSPECTIVES.md), [`EVOLUTION_OF_UNDERSTANDING_IN_ARTICLES.md`](EVOLUTION_OF_UNDERSTANDING_IN_ARTICLES.md) — perspectives and the history of changing human understanding.
- [`SEMANTIC_AND_EPISTEMIC_PRINCIPLES.md`](SEMANTIC_AND_EPISTEMIC_PRINCIPLES.md) and [`TEMPLATE_DRIVEN_RANKING_AND_MOLECULAR_ASSEMBLY.md`](TEMPLATE_DRIVEN_RANKING_AND_MOLECULAR_ASSEMBLY.md) — semantic integrity and context-sensitive assembly.
- [`KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md`](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md) — minimal sufficient representation of source-grounded meaning, distinct from an implemented schema.
- [Project Status](PROJECT_STATUS.md) — summary of scoped findings, limits of the evidence, and work that has not run. Results must be recorded in the main documentation even when negative.
- [`SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md`](SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md) — the conceptual boundary between original expression and reusable knowledge, the links to authenticated originals, and the limits of template-driven narrative generation.
- [`TECHNICAL_FOUNDATIONS.md`](TECHNICAL_FOUNDATIONS.md) and [`KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md`](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md) — technical concepts, not a declaration of production readiness.
- [`DISTRIBUTED_VOLUNTEER_PROCESSING.md`](DISTRIBUTED_VOLUNTEER_PROCESSING.md) — a proposed volunteer execution and verification mechanism.

External literature informs candidate mechanisms and experimental design. It does not certify Noopedia's implementation, and a proposed comparison is not an executed one.

## Interpretive safeguards

- **The model is open to revision.** AM001's five forms are a frozen reference hypothesis. Add a form only for a demonstrated semantic distinction the existing ones cannot carry; simplify when a smaller representation retains the required answers, dependencies, and evidence. Test fixtures do not define new implemented record types.
- **TS001 has not run.** A registered test and a result template are not outcome evidence.
- Use **SAS** for source assertion, **CIN** for contextual interpretation, and **SPP** for normalized proposition. Refer to the native `ass` record only when explaining how a SAS is anchored in storage. Keep literal identifiers in archived evidence unchanged; documentation terminology does not rename tables or imply a migration.
- **Source support is not world verification.** A source can faithfully contain an incorrect claim.
- **MPOV is a contextual projection**, not a license to treat unfounded claims as established truth.
- **A history of understanding is different from a change log.** It concerns how human beliefs, interpretations, and explanations of a subject changed, based on attributable evidence.
- **Object templates and output templates differ.** Broad classifications guide inquiry without restricting which properties an object may have. An output template organizes a presentation for a particular purpose.
- **Original text is not regenerated by atomization.** Source sequence and expression remain source properties; meaningful dependencies remain semantic constraints; output order is chosen for the representation. A source URL is not an authenticated source version or proof of access to its exact passage.
- **The noosphere hypothesis is open.** Noopedia is neither identical to the noosphere nor guaranteed to influence it in any predetermined way.

**ASTRA-R2 evidence boundary (30 November 2026).** The received report and verified deterministic replay concern a reconstructed reader of an earlier pinned design, not an implementation review of the latest docs or code. Formal statements hold on their declared domains; reported finite controls do not establish universal preservation or benchmark production. The canonical documentation summarizes its scientific distinctions in English; original evidence is retained unchanged in the private research archive and is not included in the public selection. [ASTRA-R2 integration](research/astra-r2-review.md).

## Maintaining the main documentation

- **Canonical source.** Edit `docs/` first. The public edition selects English documentation from the working tree. Its [entry point](../README.md) combines the project description with a first example and applicable verification instructions. Keep the [Documentation Guide](README.md) in sync with the selected files.
- **Follow research, not software releases.** Update the relevant documents as scientific findings and concepts develop, even when no software is released. Organize by durable subject. Retain scientific detail, negative and inconclusive results, open problems, and relevant historical findings, with dates, methods, denominators, and limits where they matter. Technical revision identifiers may be necessary for source snapshots, evidence, and compatibility; they do not make the documentation a succession of release notes.
- **Check every public update.** Review the selected content for confidential information, credentials, private infrastructure, rights and attribution, and references to internal work. Check claim status against its evidence, navigation in the public checkout, and synchronization with the canonical sources. Keep internal evidence identifiable without implying its files are public.
- **Release research artifacts separately.** Datasets, full protocols, and reproducibility artifacts may be valuable future releases. Review each package separately for rights, privacy, provenance, and what others can actually reproduce. Their absence does not prevent publishing the documentation, but it limits claims about public reproducibility.
