# Noopedia — Context-Dependent Knowledge Ranking and Molecular Assembly

An output template specifies what a reader needs to recover from a body of knowledge. The design below separates relevance to that task from the dependencies required to interpret the selected observations. [Controlled comparisons](#scoped-dev-retrieval-evidence) test parts of this design; an integrated ranking system has not been demonstrated.

## 1. Core principle

A chronology may foreground the date of a measurement, a scientific review its uncertainty and a map its location. All three can retrieve the same observation from an atom containing a series. Each needs the conditions and evidence that make that observation interpretable. Rank belongs to a particular assembly; the underlying knowledge and its epistemic status remain the same. See [R2 binding and evidence rules](ATOM_EVIDENCE_AND_RETRIEVAL.md).

## 2. Intrinsic formation and template-relative composition

[Intrinsic formation](KNOWLEDGE_MOLECULES_AND_COMPOSITION_MODEL.md#12-formation-pipeline--intrinsic-organization-and-task-use) derives meaningful, overlapping structures from exact internal references, bindings and eligible typed semantic vectors. It is independent of task relevance, question and output order.

An intrinsic molecule may span objects through typed local and reciprocal links. Its formation is an accepted design principle. Link meaning, scope, status and grouping policy distinguish a required premise from a contrast or an incidental association.

Composition can retrieve atoms and their bindings directly or use a molecule as a starting point. The template can revise its selection, grouping and order without changing intrinsic membership. A relevant candidate still needs the applicable dependencies and evidence.

## 3. The role of templates

The [decision of 9 December 2026](reference/NOOPEDIA_2_TEMPLATE_SYSTEM_V2_UPDATED.md#templates-as-research-editor-and-display-profiles) distinguishes the ten broad object templates and their specific types from output templates. Classification atoms such as those identifying `TECH / measurement_unit` guide research questions, editor controls and default display. An output template can change that display and the ranking for one task without reclassifying the object or prescribing its storage.

It may define:

- output type: article, chronology, map, graph, or comparative review;
- target audience and required level of detail;
- preferred kinds of semantic relationships;
- rules for forming sections and groups;
- relevance and relative-importance criteria;
- length restrictions;
- rules for chronological, causal, thematic, or spatial ordering;
- requirements for displaying uncertainties, contradictions, and sources.

A template must not contain a preselected sequence of specific atoms for every object.

Instead, it defines a general policy that can be applied automatically to different knowledge sets.

The same atom may receive different ranks depending on the template, task, and context.

### Different presentations of one knowledge snapshot

Use the same accumulated, versioned atom pool without re-atomizing the originals for each presentation. The template governs selection, organization and display, not source identity, atom meaning or epistemic standing. Physical atom order is irrelevant; evidence-backed temporal, causal, logical, theoretical or procedural order may be required.

| Template | Objective |
| --- | --- |
| Encyclopedic article | General account of a subject |
| Historical chronology | Events ordered by world time, with dating uncertainty |
| History of scientific understanding | Development, acceptance and coexistence of attributed accounts |
| Scientific theory | Assumptions, evidence and consequences of one identified theory |
| Comparative review | Compare competing interpretations on corresponding questions |
| Evidence overview | Show supporting, conflicting, dependent or incomplete evidence |
| Historical source analysis | Compare carriers, editions and corresponding or unresolved assertions |
| Current knowledge overview | Present current warranted knowledge with its limits and uncertainty |

A template may omit material out of scope, but it must not change the retained meaning, invent evidence, silently adjudicate real contradictions, or present unwarranted conclusions as fact. Make material selection boundaries legible. Keep exact source evidence and the knowledge snapshot traceable from output claims. Molecules are optional, potentially emergent aids: direct atom-and-dependency composition remains a valid route; no pre-materialization or permanent membership is required. These are design targets, not a claim that all listed templates exist. See [the four histories](EVOLUTION_OF_UNDERSTANDING_IN_ARTICLES.md#2-four-distinct-kinds-of-history) and the prospective comparison (internal).

## 4. Multi-level ranking

At least three operations must be distinguished.

### 4.1. Atom relevance

This indicates how necessary or useful an atom is in a specific context.

Relevant signals may include:

- its relationship to the principal subject or question;
- semantic proximity to the topic;
- participation in important events and relationships;
- necessity for understanding other atoms;
- uniqueness and informational novelty;
- spatial and temporal relevance.

**Relevance is not truth.**

### 4.2. Molecule importance

This indicates the role of a meaningful group in the overall representation.

A molecule may be central, introductory, explanatory, qualifying, comparative, evidential, or supporting.

Its importance depends on the relationships among its atoms, not merely the properties of the atoms in isolation.

Molecule importance must not automatically be calculated as a simple sum of its atoms' ranks.

### 4.3. Presentation order

After determining relevance, the system must establish an order for written exposition or visual presentation.

Ordering may depend on chronology, causal dependencies, explanatory logic, spatial relationships, and template structure.

A high rank alone does not imply that an element should be presented first.

For example, a necessary premise may need to precede a more important conclusion.

**No atom inherits a globally mandatory position from the order in which its source happens to narrate it.** The original's paragraph/chapter order must remain recoverable as source information, while chronology, logical dependency, causality, and disclosure order remain available as semantic constraints when they matter. The output template chooses a purposeful arrangement without erasing those distinctions. [Original Sources, Atomization, and Narrative Assembly](SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md) develops this principle and explains why template-driven prose is not verbatim reconstruction.

## 5. Constraints on automatic ranking

Rank only selections whose meaning can be recovered. When a proposed answer includes acceptance of two readings together, account for both readings and the qualification before fitting the answer to a budget. A shorter view may omit the entire joint point or disclose limited coverage. Removing one reading and describing the other as individually accepted changes the source knowledge. [Question-relative completeness](ATOM_EVIDENCE_AND_RETRIEVAL.md#3-addressed-retrieval)

The ranking algorithm must not:

- change the meaning of atoms;
- strengthen modality or epistemic status;
- turn a source-supported assertion into an independently verified fact;
- replace importance with the number of repetitions across sources;
- delete material conditions or constraints to make the text shorter;
- merge incompatible assertions without explicitly representing the contradiction;
- hide uncertainty essential for understanding;
- violate causal or temporal dependencies to satisfy a higher score.

The **admissibility of knowledge for use** and its **relative importance in a particular representation** must remain separate questions.

A low rank does not mean that knowledge is false.

A high rank does not mean that knowledge is true.

Numerous sources do not automatically constitute independent corroboration.

**Exact material after ranking (proposal).** Choose meanings and mandatory context for the task first; a selected use may require an unchanged expression, permit one, allow only a reference, or keep evidence only. A template can ask for the format but cannot grant storage, reproduction rights or exactness credentials. Bulk materialize permitted selected expressions, and insert by typed address independent of narrative prose. See [exact selection and rendering](EXACT_SOURCE_EXPRESSIONS_AND_ASSEMBLY.md#5-reproduction-policy-and-deterministic-insertion).

## 6. Coverage and informational diversity

Automatic assembly must account not only for the highest relevance of individual items but also for adequate coverage of the subject.

Several similar or repetitive atoms must not crowd out less frequent but fundamentally important knowledge.

The algorithm should consider:

- coverage of the main aspects of the topic;
- informational redundancy;
- dependencies of later statements on earlier ones;
- contextual information needed for correct interpretation;
- the presence of material contradictions;
- gaps and unknown values relevant to the selected template.

An abbreviated representation may omit secondary details, but it must not create a false impression of certainty or completeness.

## 7. Automation and human involvement

The design assigns selection, grouping and ranking to the assembler. Editors define the template, intended audience, purpose and presentation constraints.

These presentation settings must not change the semantic content or provenance of the underlying atoms. A separate knowledge-editing operation may correct or supplement the shared atoms themselves, with source support, standing, version history and review recorded; later templates then use the corrected knowledge version. Contributors should not have to repair a separate copy of the knowledge in every output.

Distinguish template editing, knowledge editing and prose editing from automatic results. None of these acts is, by itself, evidence that the underlying knowledge is factually correct. See [the correctable knowledge lifecycle](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#correctable-knowledge-lifecycle).

## 8. Reproducibility and explainability

For automatic assembly, it must be possible to reconstruct:

- which original atoms and source versions were used;
- which molecules, if any, contributed to retrieval;
- which template and template version were applied;
- why elements were selected, excluded, or assigned a particular relative priority;
- which semantic and structural constraints influenced the final order.

Complete determinism of generated language is not required, but decisions about selection and material ordering must be auditable.

If LLM-based ranking is used, its decisions must remain separate from structural constraints and be tested for regressions, omissions, unjustified strengthening, and instability.

The [ASTRA-R2 review, H4](research/astra-r2-review.md) proposes comparing a stored molecule with a direct query and with retrieval that follows required typed dependencies. No inherent accuracy advantage has been established. Preserve necessary roles and grouped alternatives before ranking. To reproduce an earlier view, retain its membership or the query, policy and data used to derive it. For a live view, track newly eligible records as well as changes to existing members. Measure construction, invalidation, updates and repeated reads separately. Evaluate the resulting prose independently of selection.

## 9. Architectural principle

The existing D11 article compiler is the first candidate for testing contextual ranking on encyclopedic articles. Other views can reuse grouping and ranking rules where their requirements coincide. An extension should address a demonstrated limitation and justify its quality and maintenance costs.

## 10. Verification criteria

The quality of template-based knowledge composition, directly from atoms or with optional grouping, should be evaluated on these independent dimensions:

1. **Semantic fidelity** — whether the original atoms' meanings are preserved.
2. **Relevance** — whether selected knowledge matches the purpose of the representation.
3. **Coverage** — whether essential aspects of the subject are included.
4. **Coherence** — whether knowledge is logically grouped and ordered.
5. **Non-redundancy** — whether unjustified repetition is avoided.
6. **Epistemic integrity** — whether sources, restrictions, uncertainties, and contradictions are preserved.
7. **Reproducibility** — whether ranking decisions can be explained and reconstructed.
8. **Template sensitivity** — whether different templates genuinely produce different yet semantically correct results.

Use the same frozen corrected knowledge version for a matched template comparison. Do not prearrange atoms by article sections: a timeline should use semantic event-time bindings; a theory explanation should use hypotheses, observations, explanatory relationships and their standing. An optional molecule must earn its use through a demonstrated contribution compared with direct access to the same knowledge.

**Desired Noopedia property:** one universal corpus of atomic knowledge that automatically forms different meaningful compositions and representations without changing the original knowledge.

---

**Implementation boundary:** These principles are design and evaluation criteria, not evidence that an automatic ranking pipeline already meets them. They do not mandate a new database schema.

## Detailed molecular model (design candidate)

The [composition model](KNOWLEDGE_MOLECULES_AND_COMPOSITION_MODEL.md) distinguishes intrinsic closure from task coverage, and preserves earlier contextual build proposals as historical designs. Bounded experiments do not establish a general implemented assembler, a new fact type or need for a durable molecule table.

## Scoped DEV retrieval evidence

Keep four interventions distinct: ordering candidates, mandatory closure over typed dependencies, expanding by historical membership, and packing whole groups under the budget. [R4 P7 REF](RESEARCH_TESTS_AND_RESULTS.md#am002-autonomous-r1r7) used one curated graph and matched byte caps; ranked prefix, typed closure and membership+closure completed 15, 18 and 19 of 30 cells. The last gain was one deliberately unranked endpoint. R5's authored controls distinguish bridge recovery from budget crowd-out. Neither tests natural ranking, latency, automatic molecule discovery, production retrieval, or semantic efficacy of grouping on a general corpus.

[R9](RESEARCH_TESTS_AND_RESULTS.md#am002-autonomous-r8r9) compared four frozen policies on three focused DEV graphs and three byte caps. Typed closure made B/C/D structurally usable in all 27 cells; A was usable in none of nine. Membership expansion (C) increased pooled required-reference availability versus B (46 vs 35 of 114) but retained less requested context (10 vs 11 of 24). Per-candidate recheck (D) produced the same measured reference/context counts as B, and all three preregistered B/D payload pairs were byte-identical at 5,500 bytes. Targeted generation was not admitted. These are offline availability observations, not measured effects on narratives or a general molecule ranking result.

[EXP-34A](research/am002-exp34a-composition-synthesis.md) compared DIRECT with lexical SELECT on the same authored graphs and generic template instructions. SELECT began with roughly 67% of documentary roots and followed explicit references. It could miss roles spanning roots. One valid AI assessment found 26 STRICT losses and no gains across 127 paired FULL requirements. DIRECT remains the experimental baseline.

[EXP-34B](research/am002-exp34b-integration-and-molecules.md) reused intrinsic views under frozen templates. Narrower inputs lost required support and underperformed DIRECT. Subsequent tracing identified one gap in the formed view and three in selection, without establishing why the model responded as it did. Direct access to the original graph remains available. [EXP-35-R1](research/am002-exp35-r1-occurrence-transport.md) established access to addressed context under a seed-only policy, not an improvement in retrieval or composition.

EXP-36 (internal) held deterministic rendering and size limits constant, measuring candidate sets, selected evidence and fallback separately. Both conditions scored the complete local set before restriction. Identical packets therefore showed no reduction in scanning or token use. EXP-36-R1 (internal) identified effects on formation for exact uses. Its acceptance did not extend to retrieval or composition gains. EKE-01 (internal) and EKE-03A (internal) supply further offline evidence within their respective scopes.

## Cross-source narrative feasibility research

Context-dependent grouping and ranking are design principles rather than proven narrative-generation quality. The [TS001 experiment](PROJECT_STATUS.md#ts001-cross-source-knowledge-to-narrative-assembly) tests whether an unordered cross-source atom pool can be assembled into distinct, faithful texts under different output templates, with independent review and negative controls. **Current evidence status: `NOT_RUN`.**
