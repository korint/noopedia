# NOOPEDIA 2.0 — Articles ⇄ Atomic Facts Workflow

**Current owner clarification, 9 December 2026.** Knowledge, including names, broad classification and the specific object type, is stored in atoms. The ten templates and the specific type guide research, editing and presentation; they are neither separate storage schemas nor a prohibition on other properties. Celsius is `TECH / measurement_unit`. The input validator checks structure, normalized values and typed reference resolution; a zero-atom result is valid, and invalid data is retained in RAW outside admitted atoms. The older rules for particular experimental converters below are retained for historical context and do not supersede these principles. See the [structural model](../KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#atomic-object-identity-and-classification) and [results](../research/atomic-input-and-unit-objects-review-2026-12-09.md).

**Document version:** V4.7 · 2026-10-22

## 1. Main principle

NOOPEDIA must not use a finished article as the primary unit of knowledge. A durable atomic layer sits between input documents and output texts:

`SOURCE DOCUMENTS → evidence → SAS → CIN → SPP → reconciled/support/dependency graph → DURABLE KNOWLEDGE → selection/plan → OUTPUT`

Input and output are deliberately asymmetric: the original text is decomposed into atomic assertions with exact traceability to source bytes; new text is compiled from previously selected propositions without extracting the original documents again.

## 2. Source plane

`DOC → VER → CAPTURE → BLOB → evidence spans` records the logical document, the specific version, the acquisition event, the stored bytes and exact evidence coordinates. `SOURCE_REFERENCE` stores a known original that has not yet been acquired; `DOCUMENT_LINK` records citation, republication or relationships between documents. A URL alone is not stored evidence.

## 3. Knowledge plane

- **SAS** — what exactly the source asserts.
- **CIN** — contextual interpretation of that assertion.
- **SPP** — a normalized proposition suitable for comparison across documents.
- Separate edges/statuses record equivalence, contradiction, supersession, support, source dependence, independent origin and entailment.
- Source attribution must not be converted into an unconditional fact: “the company stated X” and “X is true” are distinct propositions.
- Conflicting values must not be averaged merely to produce smooth prose. Unresolved disagreement is itself knowledge.

For news, atoms must preserve temporal coordinates at least wherever they differ: event/effective time, publication time, observation/capture time. A new current value does not erase the historical one.

<a id="31-topic-independent-atomization--normative-principle"></a>

### 3.1. Topic-independent atomization — normative principle

Atomization must identify **all semantically independent assertions warranted by the source being processed**, not merely assertions about the article's main subject or those fitting the selected primary template. The boundaries of knowledge do not coincide with document, sentence or topic boundaries. One fragment may warrant several atoms; one document may warrant knowledge about several entities and events, their properties, relationships and temporal and spatial characteristics. The mere occurrence of a name does not warrant additional properties of an entity.

The Strategist's primary template organizes processing of the main subject but **does not define the boundary of admissible knowledge**. An incidental assertion must have its own correct referent and evidence link. If the current format or identification prevents further processing, the candidate and reason for the limitation must be explicitly preserved in the designated staging/review route, rather than silently discarded or attributed to the main subject. Links to existing entities and candidates for new entities pass through the existing Resolver, validation and admission/publication gates; extraction does not authorize creation of a production entity.

Decomposition must preserve context, temporal and spatial scope, modality, negation, attribution and the exact link to original evidence through the existing SAS/CIN/SPP and evidence contracts. It does not authorize filling in knowledge from external memory or drawing an unsupported inference. For example, “built for the 1889 exhibition” may warrant the temporal anchoring of the exhibition, but does not by itself establish either its venue or the exact year in which the tower was completed.

**Several atoms ≠ several independent pieces of evidence.** Atoms from one fragment retain common source/version/origin lineage; separate SAS records, spans, entities, molecules and paraphrases do not add independent corroboration. No fixed number of records per sentence is required: semantic decomposition and physical storage granularity are separate issues. The source-dependence rules and zero new credit for derived outputs (§7) remain in force.

**Extraction completeness and assertion warrant are evaluated separately.** Completeness is assessed against the explicitly declared source material processed, including incidental assertions, not merely filled fields of the primary template or prospective article. Source inventory/omission review must allow knowledge outside that template to be noticed; unparsed fragments and held candidates remain visible limitations. An exact quotation does not prove semantic support, and successful verification of extracted atoms does not prove that nothing was omitted. Selection for a particular output (§4) is a separate operation: irrelevance to a prospective article is not a reason to omit extracting knowledge from the source.

One admitted atom may participate in different molecules/presentations, including on topics other than the original document's topic, without re-atomizing the original. Its identity/version, evidence and admission/selection lineage are preserved. This is a semantic completeness requirement, **not a claim that all routes are fully implemented** or a change to frozen schemas or prompt contracts. Routing requirements are detailed in [Content Pipeline §4.1.1](NOOPEDIA_2_CONTENT_PIPELINE_V2_1_UPDATED.md#411-topic-independent-extraction-and-routing); a human-readable example is in Start Here (internal).

### 3.2. Deep semantic atomization and semantic completeness (principle clarification, 2026-11-08)

**Deep Semantic Atomization** is a working research name for the principle already established in §3.1, not a new subsystem. The semantic requirement is to extract independently warranted assertions expressed not only by names and sentences, but also by predicates, actions, states, relations, conditions, negation, modality, causal and temporal relationships. Semantic roles must be considered in interpretation; **not every role and every verb needs to be materialized as a separate atom or CHRONOS entity**. The boundary of a separate assertion is determined by independent verifiability/reusability and the absence of redundant duplication; physical records remain subject to the existing SAS/CIN/SPP, template and registry contracts.

For any candidate, distinguish (a) what exactly the source reports (SAS); (b) permissible contextual interpretation, including anaphora resolution and semantic roles (CIN); and (c) a normalized comparable proposition when the transformation is warranted (SPP). E0 (direct statement) and strictly warranted E1 (consequence under a fixed context) are **analytical categories**, not new database states. E2 (plausible hypothesis) is not admitted to confirmed knowledge without independent grounds; E3 (knowledge outside the processed source) is only a candidate for later research in other sources. Normalization must not strengthen “could,” change negation, substitute “because of” for “after,” lose the speaker or extend the period of applicability.

**Knowledge Gap Discovery** is the research task of identifying *meaningful, applicable and unanswered questions*, not a way to create null facts. For example, “the tower was built” provides evidence of construction but does not justify inventing the builder, start date, materials or duration. Potential event roles (participants, dates, methods, materials), properties of the result (the object's own material, location) and properties of the source text are distinct subjects of inquiry. Question applicability is determined by referent type, context, the current template/registry and the specific output/research profile; a missing value is not always an error.

**Epistemic distinctions** do not constitute a new mandatory record classification: *there is a supported value in this source*; *this source does not specify the value*; *the answer has not yet been established in the processed system cut*; *competing assertions exist*; *the characteristic is inapplicable*. Absence of mention **is not equivalent to a negative assertion** and does not justify concluding that knowledge is absent from the world. If the source/corpus was not analyzed for the relevant purpose, “not assessed” is more accurate than “absent.” An unfilled role can remain an item in an overview source inventory, checklist or research question; **no new tables, enums, fictitious atoms or mandatory empty fields are introduced**. A system-level status requires explicit limits on source coverage, the time of the cut and the criterion for a sufficient answer.

**Completeness has two distinct denominators:** (1) the share of independent source assertions actually contained in the declared corpus/fragment that were preserved without distortion, including incidental referents; (2) goal-relative completeness of knowledge/a molecule against applicable questions. Neither is measured by the number of generated atoms. Uncovered assertions, unresolved/held candidates and unwarranted inferences are accounted for separately. Deep analysis is carried out through the existing Cheap / Standard / Deep and review routes; there is no mandatory recursive multiplication of facts or new model calls.

Later sources may add verified dates and materials to a previously known event/object through ordinary identity, evidence, comparison, admission and versioned-dependency rules. A duration calculated from confirmed dates is **a derived result with a formula and dependencies**, not a new independent attestation. Neither secondary molecules nor empty expected roles receive independent source-independence credit. Research explanations and examples: `SEMANTIC_ATOMIZATION_PRINCIPLES.md` and `SEMANTIC_EXTRACTION_CANONICAL_CASES.md`; they do not replace this contract.

### 3.3. Preserve the supported, compute the expected, show the missing — without conflating them (clarification, 2026-11-08)

**Normative formulation of the research principle:** **“Preserve the supported. Compute the expected. Show the missing. But do not conflate these three things.”** Here *supported* means evidentially warranted **as a report by a particular source** and preserved with scope/attribution, not a claim of final objective truth. Ordinary identity, semantic validation, origin, rights, review/admission and publication gates remain mandatory; `SAS`, `CIN` and `SPP` do not substitute for one another.

1. **Preserve the warranted:** independent assertions contained in the source, including incidental referents, negation, modality, relations and temporal applicability; retain source/version/exact evidence and do not count one piece of evidence as multiple independent confirmations.
2. **Compute the expected:** applicable *questions* allowed by the entity/event type, predicate, semantic roles, current context and selected research/output profile. This is a **read-side research presentation**, not insertion of assumed values or automatic creation of empty Entity/FACT/CHRONOS/SPP records. An expected question need not become a permanent task, need not have an answer and does not require a new schema.
3. **Show the missing:** only with explicit review coverage — “not specified in this fragment/version,” “not established in the reviewed corpus/cut,” “disputed,” “inapplicable under a known rule,” or “not reviewed.” A missing value does not imply negation, global ignorance or zero. If review completeness has not been achieved, the status cannot become “unknown in the system” without qualification.

**The Mendeleev periodic table analogy** means only this: by knowing the type of an action or object, we can understand **what additional information it makes sense to ask about it** and notice where answers have not yet been represented. Construction, for example, suggests questions about participants, timing and method, but does not supply particular values. The analogy is not an independent source of facts; it does not require new atoms, mandatory empty fields or a special storage mechanism. Detailed explanation: `MENDELEEV_ANALOGY_AND_KNOWLEDGE_GAPS.md` (not a second contract).

**Example.** From “the tower was built for the 1889 exhibition,” preserve the supported relationships among construction, the tower and the exhibition and the binding of the year to the exhibition. The construction predicate enables us to *ask* about participants, period, materials and methods of work, but not to *answer*. An empty answer must not be recorded as a negative assertion. Characteristics of the construction event are not identical to characteristics of the finished tower. As new sources appear, ordinary SAS/CIN/SPP and the Resolver add evidence, and existing reverse dependency closure **plus bounded forward candidate discovery** update affected selections without losing older provenance. Duration computed from two confirmed dates remains a derived result with a formula, input versions and dependencies, not a new independent source.

**Materialization boundary:** an action does not require a separate CHRONOS entity until a separate event identity is justified by its own evidence, distinguishability from other events and useful independent relationships. An applicable place for an answer is not itself an event or atom. Do not initiate a new schema, a second database of expectations, background search or recursive LLM calls without a separately approved technical task.

**Noopedia's research scope:** (1) **disassemble/assemble** — the ability to decompose sources into verifiable knowledge and reassemble it into different structures; (2) **new mechanisms for knowledge visualization** — semantic relations, events, time and geography, including the concept of a sphere with directed, labeled arrows. Public release and verifiable examples are valuable independently of the future Encyclopedia Beta. Details: `NOOPEDIA_DISASSEMBLE_ASSEMBLE_AND_VISUALIZATION.md`. This formulation introduces no new technical contracts and is not evidence that an end-to-end test has been performed.

## 4. Synthesis plane

Output is not built directly as `SPP → LLM → article`. Before text generation, the following are fixed:

`ARTICLE_REQUEST → OUTPUT_PROFILE → KNOWLEDGE_SELECTION → ARTICLE_OBLIGATIONS → FACT_BUNDLE → ARTICLE_PLAN`

**KNOWLEDGE_SELECTION** must retain selected and rejected propositions, temporal/freshness cutoff, evidence threshold, contradiction policy, source-independence requirements and disposition reasons. Omitted knowledge must not disappear from the coverage denominator.

**FACT_BUNDLE** is a thematic set of propositions for a future block of text: core fact, context, attribution, counterpoint/uncertainty. **ARTICLE_PLAN** links specific obligations and propositions to lead/sections/paragraph blocks before prose generation.

## 5. Output profile ≠ editorial style ≠ view

These three levels must not be conflated.

- **OUTPUT_PROFILE** defines the semantic contract: what must be selected, freshness, evidence threshold, mandatory attribution, admissibility of provisional claims and section order.
- **EDITORIAL_STYLE** defines language and form: density, length, tone, paragraph size and degree of compression.
- **VIEW** renders one already assembled semantic plan as a full article, short summary, bullets, timeline, mobile card, FAQ or push notification.

Minimal profile set:

| Profile | Main question | Nature of selection |
|---|---|---|
| `BREAKING_NEWS` | What just happened? | novelty/recency, provisional only with attribution |
| `NEWS_UPDATE` | What changed relative to the previous version? | added/corrected/retracted facts + unchanged context |
| `DAILY_BRIEF` | Which changes matter most within the window? | ranking clusters, dedup, delta since prior brief |
| `ANALYTICAL_NEWS` | What happened, why does it matter, what may explain it? | facts separate from attributed causes/inference |
| `ENCYCLOPEDIA_ARTICLE` | What constitutes durable knowledge about the object? | stable/significant/support-rich, transient noise suppressed |
| `ACADEMIC_SYNTHESIS` | What does the evidence base show? | method/population/outcome/effect/limitations preserved |
| `FACT_SHEET` | Which typed values are current? | minimal prose, typed facts + time + source |
| `TIMELINE` | What happened over time? | event-time ordering |

One knowledge cohort can yield several such outputs without repeated atomization.

## 6. Citation rendering

The citation graph is shared; rendering differs. An academic profile may render formal references; news uses textual attribution + hyperlinks; encyclopedia uses inline citations. In every case the sentence/claim must remain traceable back through proposition/SAS/evidence span/VER.

## 7. Derived-output non-independence invariant

Generated NOOPEDIA output can be registered as DOC/VER for provenance and revisions, but does not become new independent corroboration of its own underlying propositions:

`DERIVED_DOCUMENT = true`

`origin_dependencies = [source/proposition lineage]`

`independence_credit = 0` for the same assertions/propositions.

This prevents E1-like circular self-corroboration.

## 8. Update loop — INT-04 (active next milestone)

Following independent acceptance of INT-03, the working arc is unblocked:

`new source VER → semantic delta → reverse dependency impact + bounded forward discovery → affected selections/fact bundles/article plans → selective recompilation → factual/coverage verification → human review → new output VER`

INT-04 does not create a second knowledge graph or a new master store. It uses the already accepted `invalidation`, native reverse dependencies and `selection_lineage`. Reverse closure is exact for existing dependency edges, but does not by itself discover new relevance; new/changed propositions therefore require bounded candidate rediscovery or explicit `REVIEW_REQUIRED`.

S1 does not need a complex output-state taxonomy. Versioned output + append-only review disposition and an explicit current/stale/held indicator in the existing output/run ledger are sufficient. If the product later genuinely needs `STALE_NONCRITICAL`/`STALE_MATERIAL`/`RETRACTED`, introduce them based on specific use cases, not in advance.

The old article version and its exact evidence/selection dependencies remain reproducible. Selective recompilation means primarily selecting the **affected outputs** correctly; if the current compiler rebuilds the entire article, this is acceptable for an affected article and does not require a premature paragraph-level incremental compiler.

## 9. Product proof after INT-04

The full cycle is considered demonstrated only when one real multi-source knowledge cohort is compiled without repeated extraction into at least:

1. a short news item;
2. an analytical news item;
3. an encyclopedic presentation;
4. fact/timeline view;

and then a change to one source causes only targeted invalidation/recompilation of affected semantic blocks, with the old version retained.
