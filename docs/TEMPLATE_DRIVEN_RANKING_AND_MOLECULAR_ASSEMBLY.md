# Noopedia — Context-Dependent Knowledge Ranking and Molecular Assembly

**Terminology clarification — 9 December 2026.** The ten broad object templates and specific object types are not the same as a task/output template. Their selected classification atoms determine applicable research questions, default editor controls and default rendering (e.g. `TECH / measurement_unit`). A task may override display and ranking without changing knowledge or classification. Neither classification nor output profile defines the storage schema or makes molecule formation a prerequisite. [Template/type decision](reference/NOOPEDIA_2_TEMPLATE_SYSTEM_V2_UPDATED.md#templates-as-research-editor-and-display-profiles).

**Document role:** guiding requirements for contextual selection, grouping, prioritization, and ordering. Here assembly means template-relative retrieval and presentation, distinct from [intrinsic molecular organization](KNOWLEDGE_MOLECULES_AND_COMPOSITION_MODEL.md) through internal links and typed semantic vectors. Intrinsic organization is an owner-approved design principle with bounded experimental support; template-driven examples do not demonstrate it. [EXP-34B's frozen templates](research/am002-exp34b-integration-and-molecules.md) reuse intrinsic views without redefining them, but the tested narrower packets lost required support and underperformed DIRECT in matched composition. The later lead trace identifies one formed-view coverage gap and three selection gaps; this does not explain model behavior. Keep the original graph as fallback. [EXP-35-R1](research/am002-exp35-r1-occurrence-transport.md) is accepted for bounded addressed context under a seed-only policy, not better retrieval or composition. EXP-36's restricted comparison (internal) used the same deterministic renderers and caps in both retrieval conditions. It measured candidate pools, selected evidence and explicit fallback separately; neither the query nor the rendering defines intrinsic view membership. The lead accepted this scope and noted that both arms score the complete local roster before molecular restriction, so the exact packet tie establishes no scan or token savings. EXP-36-R1 (internal) is accepted for scoped exact-use formation effects, not retrieval or composition gains. EKE-01 (internal) and EKE-03A (internal) add accepted offline evidence within their respective limits.
**Implementation status:** a design principle and evaluation target, not proof of a deployed end-to-end ranking mechanism.


**Graph-driven formation:** Molecules may be discovered from typed local and reciprocal cross-object atom vectors **before** choosing an article template. Typed link semantics, scope, accepted/candidate state and grouping policy determine which edges are structural, mandatory dependencies, contrasts or weak search hints. A semantic link is not automatically a grouping rule: a required premise and an incidental association have different roles. A template then selects and orders such compositions, without making an atom's place in a source its permanent narrative order.

**Experimental evidence, not a ranking contract.** [EXP-34A](research/am002-exp34a-composition-synthesis.md) retained the same authored graphs and generic template instructions for DIRECT and the tested lexical SELECT. SELECT seeds roughly 67% of documentary roots under its bounds and closes explicit references; this can miss template-required cross-root roles. One valid AI reading found no STRICT gains and 26 losses on 127 paired FULL-substrate requirements. Keep DIRECT as the practical experimental baseline. Test template-aware, identity-aware and evidential selection under future, separate mandates; do not make lexical SELECT mandatory or equate a ranking signal with sufficient knowledge.

## 1. Core principle

**Atomic knowledge in Noopedia does not have one universal, permanent importance rank.**

An atom's relative importance is determined by the purpose for which it is used, its semantic context, the selected representation template, and its relationships with other knowledge.

The same set of atoms may be used to construct an encyclopedic article, a scientific review, a chronology, a spatial Noo Atlas representation, a Noo-View semantic graph, or other forms.

The original content, provenance, epistemic status, modality, qualifiers, and material semantic relations must be preserved.

**Ranking is a property of contextual assembly, not a property of the atom itself.**

## 2. Intrinsic formation and template-relative composition

[Intrinsic formation](KNOWLEDGE_MOLECULES_AND_COMPOSITION_MODEL.md#12-formation-pipeline--intrinsic-organization-and-task-use) derives meaningful, overlapping structures from exact internal references, bindings and eligible typed semantic vectors. It is independent of task relevance, question and output order.

Template-relative composition selects relevant atoms and constituent uses, directly from the eligible graph or with the help of naturally arising molecular structures. It preserves dependencies and scope, then ranks and orders the selected content. Formation is optional for composition; no permanent grouping or pre-arranged article structure is required. Selection, task grouping and ranking may iterate without changing the underlying knowledge or intrinsic membership. Relevance and importance do not establish semantic compatibility or evidential validity.

## 3. The role of templates

A **template** specifies the purpose and organizing principles of a knowledge representation.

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

Manually ranking atoms for each separate article is not Noopedia's primary operating model.

By default, the system should independently group, select, rank, and assemble knowledge according to the chosen template.

People may create and modify templates, set presentation goals, select an audience, and, where needed, specify editorial constraints.

These presentation settings must not change the semantic content or provenance of the underlying atoms. A separate knowledge-editing operation may correct or supplement the shared atoms themselves, with source support, standing, version history and review recorded; later templates then use the corrected knowledge version. Contributors should not have to repair a separate copy of the knowledge in every output.

Distinguish template editing, knowledge editing and prose editing from automatic results. None of these acts is, by itself, evidence that the underlying knowledge is factually correct. See [the correctable knowledge lifecycle](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#correctable-knowledge-lifecycle).

## 8. Reproducibility and explainability

For automatic assembly, it must be possible to reconstruct:

- which original atoms and source versions were used;
- which molecules were formed;
- which template and template version were applied;
- why elements were selected, excluded, or assigned a particular relative priority;
- which semantic and structural constraints influenced the final order.

Complete determinism of generated language is not required, but decisions about selection and material ordering must be auditable.

If LLM-based ranking is used, its decisions must remain separate from structural constraints and be tested for regressions, omissions, unjustified strengthening, and instability.

**R2 policy clarification (H4).** A template defines a task-specific observation and closure contract; a persistent molecule has no demonstrated inherent accuracy advantage over a direct query or typed closure. Preserve required roles and grouped alternatives before ranking; weak adjacency does not license a conclusion. For old views pin membership or query/policy/data slice; for live views track newly eligible records as well as changed members. Evaluate complete build, update/invalidation and repeated-read costs, not just warm reads. A correct semantic selection is not evidence of faithful realized prose. [ASTRA-R2 integration](research/astra-r2-review.md).

## 9. Architectural principle

Contextual ranking and molecular assembly are functions of Noopedia's existing architecture.

This does **not** require a permanent global atom rank, a separate semantic database, a new article engine, or an additional durable record kind.

Ranking must happen in the context of a particular assembly using existing atoms, relations, metadata, and representation configuration.

The existing **D11 article compiler** should be treated as the first candidate for implementing these principles in encyclopedic articles.

Common grouping and ranking rules should, where possible, be reused by other Noopedia views, without creating parallel incompatible mechanisms.

Any architectural extension requires demonstrated necessity, quality assessment, and consideration of current and future maintenance costs.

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

## Cross-source narrative feasibility research

Context-dependent grouping and ranking are design principles rather than proven narrative-generation quality. The [TS001 experiment](PROJECT_STATUS.md#ts001-cross-source-knowledge-to-narrative-assembly) tests whether an unordered cross-source atom pool can be assembled into distinct, faithful texts under different output templates, with independent review and negative controls. **Current evidence status: `NOT_RUN`.**
