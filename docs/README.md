# Noopedia — Documentation Guide

Noopedia asks how knowledge can be accumulated, connected, corrected, and reused so that the resulting structure helps people discover and investigate new questions. The project is a research concept with experimental implementations, not a finished encyclopedia or a claim about what a live service can do.

## Start here: choose a reading path

New to Noopedia? Read [Noopedia in plain language](START_HERE.md), then follow the teaching and real source-to-article examples in the [worked example](WORKED_KNOWLEDGE_EXAMPLE.md).

| Reader | Suggested path |
|---|---|
| Curious reader | [Start here](START_HERE.md) → [example](WORKED_KNOWLEDGE_EXAMPLE.md) → [philosophy](PROJECT_DESCRIPTION_AND_PHILOSOPHY.md) |
| Developer | [Example](WORKED_KNOWLEDGE_EXAMPLE.md) → [lifecycle](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md) → [design](ATOM_MODEL_COMPREHENSIVE_DESIGN.md) → [authority](DOCUMENTATION_STATUS_AND_DECISIONS.md) |
| Researcher/reviewer | [Formal criterion](research/meaning-preservation.md#astra-r2-determinacy) → [results](RESEARCH_TESTS_AND_RESULTS.md) → [follow-up tests](research/astra-r2-followup-tests.md) → [programme](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md) |

Use the [file index](FILE_INDEX.md) for detailed navigation. The English public selection explains the work but does not include the full research workspace. Check [evidence availability](RESEARCH_TESTS_AND_RESULTS.md#evidence-availability) before treating a documented result as independently reproducible from these pages.

## Purpose and intellectual foundations

- [Project Description and Philosophy](PROJECT_DESCRIPTION_AND_PHILOSOPHY.md) — the guiding question, the project's objectives, and the principles of unity, continuity, and commonality of knowledge.
- [Vernadsky, the Noosphere, and a Common Human Scientific Apparatus](VERNADSKY_NOOSPHERE_AND_SCIENTIFIC_APPARATUS.md) — the intellectual roots of the project and the limits of the analogy.
- [MPOV — Multiple Perspectives](MPOV_MULTIPLE_PERSPECTIVES.md) and [Evolution of Understanding](EVOLUTION_OF_UNDERSTANDING_IN_ARTICLES.md) — how to present situated perspectives and the history of changing explanations without collapsing their differences or treating all claims as equally warranted.

## Knowledge model and methodology

- [Semantic and Epistemic Principles](SEMANTIC_AND_EPISTEMIC_PRINCIPLES.md) — what it means to preserve meaning, uncertainty, attribution, and evidence. Source support is not independent verification.
- [Knowledge Atoms and Structural Model](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md) — minimal sufficient units of source-grounded meaning, the five reference forms, and the distinct roles of source assertion (SAS), contextual interpretation (CIN), and normalized proposition (SPP).
- [Original Sources, Atomization, and Narrative Assembly](SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md) — how reusable knowledge remains linked to exact original evidence and what a new narrative may and may not change.
- [Context-Dependent Ranking and Molecular Assembly](TEMPLATE_DRIVEN_RANKING_AND_MOLECULAR_ASSEMBLY.md) — how related atoms can be grouped and selected for different outputs without assigning them a single global narrative order.

## Architecture and implementation boundaries

- [Knowledge Lifecycle and Architecture](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md) — follow evidence from original sources through interpretation, review, assembly, and presentation.
- [Technical Foundations](TECHNICAL_FOUNDATIONS.md) — proposed storage, processing, provenance, and verification constraints. This is not an API or a description of a deployed system.
- [Noopedia@home](DISTRIBUTED_VOLUNTEER_PROCESSING.md) — a research proposal for volunteer processing and independent checks, not a service that accepts contributions today.

## Development status and ways to contribute

- [Project Status](PROJECT_STATUS.md) — scoped prototype findings, negative results, and experiments that have not run.
- [Documentation Scope and Evidence Boundaries](DOCUMENTATION_SCOPE.md) — how to distinguish philosophical claims, design candidates, scoped experiments, and verified runtime behavior.

Researchers can start with a specific representation gap or an evaluation confound described in the status page. Developers can trace a proposed invariant from the architecture to a concrete example in the model documents. Potential contributors can identify a counterexample, document the original evidence and intended meaning, and state what would distinguish a design flaw from an extraction or presentation error. The architecture is subject to revision when such evidence warrants it.

## Scientific foundations and research

- [Related Research and References](RELATED_RESEARCH_AND_REFERENCES.md) — annotated bibliography, source-access levels, and the limits of the comparisons.
- [Comparative Semantic Research Program](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md) — questions, hypotheses, controls, staged literature comparisons, and open problems.
- [Research Tests and Recorded Results](RESEARCH_TESTS_AND_RESULTS.md) — outcomes through EXP‑28: automatic formalization, authored representation, article realization, and evidence boundaries.
- [Research Notes](research/README.md) — individual empirical and methodological studies, including limitations and the TS001 plan.

## Detailed design candidates and reference

These documents specify options and testable invariants. None of the candidate specifications defines the deployed interface or authorizes a migration.

- [Comprehensive Atom Model](ATOM_MODEL_COMPREHENSIVE_DESIGN.md) and [Atom Types, Properties, Links, and Vectors](ATOM_TYPES_PROPERTIES_LINKS_AND_VECTORS.md) — expression forms, qualifiers, predicate and argument roles, and the historical mapping that motivated the design.
- [Object-Contained Atoms and Link Integrity](OBJECT_CONTAINED_ATOMS_AND_LINK_INTEGRITY.md) and [Source Registry and Text-Span References](SOURCE_REGISTRY_AND_TEXT_SPAN_REFERENCES.md) — addresses, revisions, reciprocal references, and version-specific evidence coordinates.
- [Atom Vector Relation Catalog](ATOM_VECTOR_RELATION_CATALOG.md) and its [experimental YAML companion](ATOM_VECTOR_RELATIONS_PROPOSED.yaml) — proposed typed links, inverses, and grouping roles. The YAML is a research fixture, not a runtime registry.
- [Knowledge Molecules and the Composition Model](KNOWLEDGE_MOLECULES_AND_COMPOSITION_MODEL.md) — alternative membership and composition rules with proposed tests.
- [English as Semantic Syntax for Atoms](ENGLISH_AS_SEMANTIC_SYNTAX_FOR_ATOMS.md) — a linguistic analogy and worked examples of context, negation, attribution, and scope.
- [Research Glossary](reference/GLOSSARY.md) — current terminology; see the [historical reference index](reference/README.md) for prior proposals rather than current policy.

## ASTRA-R2: where to start

**ASTRA-R2 (integrated 30 November 2026):** start with the [review integration and evidence boundary](research/astra-r2-review.md), the [plain-language example](research/meaning-preservation.md#plain-language-determinacy) and [formal determinacy criterion](research/meaning-preservation.md#astra-r2-determinacy), the [recorded results](RESEARCH_TESTS_AND_RESULTS.md#astra-r2-results) and the [routed follow-up research](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#astra-r2-follow-up). The original review material is not part of the public documentation or an implementation mandate.

Start with the [standing research programme](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#project-wide-research-agenda) to find a question, its evidence and the next discriminating test. The [literature register](RELATED_RESEARCH_AND_REFERENCES.md#living-register) records what was read and which results can be reused. The [meaning-preservation note](research/meaning-preservation.md) gives a worked example of the distinction between a recoverable fact and a lost binding. Check the [project status](PROJECT_STATUS.md) and [results registry](RESEARCH_TESTS_AND_RESULTS.md) for actual mandates, completed runs and limits on the evidence.
