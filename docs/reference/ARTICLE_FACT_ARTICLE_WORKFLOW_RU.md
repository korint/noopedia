# NOOPEDIA 2.0 — Articles ⇄ Atomic Facts Workflow

**Document version:** V4.7 · 2026-10-22

> English edition of the historical reference, including its dated clarifications. The original filename is retained for link compatibility. Status statements describe the period covered by the source document.

## 1. Main principle

NOOPEDIA should not use the finished article as the primary unit of knowledge. A durable atomic layer sits between input documents and output texts:

`SOURCE DOCUMENTS → evidence → SAS → CIN → SPP → reconciled/support/dependency graph → DURABLE KNOWLEDGE → selection/plan → OUTPUT`

Input and output are intentionally asymmetric: the source text is decomposed into atomic assertions traceable to the exact source bytes; new text is compiled from selected propositions without extracting the source documents again.

## 2. Source plane

`DOC → VER → CAPTURE → BLOB → evidence spans` records the logical document, specific version, capture event, retained bytes and exact evidence coordinates. `SOURCE_REFERENCE` records a known original that has not yet been obtained; `DOCUMENT_LINK` records a citation, republication or other relationship between documents. A URL is not, on its own, retained evidence.

## 3. Knowledge plane

- **SAS** — what exactly the source asserts.
- **CIN** — the contextual interpretation of that assertion.
- **SPP** — a normalized proposition that can be compared across documents.
- Separate edges or statuses represent equivalence, contradiction, supersession, support, source dependence, independent origin and entailment.
- Do not turn source attribution into an unconditional fact: “the company stated X” and “X is true” are different propositions.
- Do not average conflicting values merely to produce smoother text. An unresolved discrepancy is itself knowledge.

For news, atoms must preserve the relevant temporal coordinates at least where they differ: event or effective time, publication time, and observation or capture time. A new current value does not erase the historical value.

<a name="topic-independent-atomization"></a>

### 3.1. Topic-independent atomization — normative principle

Atomization must identify **all semantically independent assertions supported by the source being processed**, not just assertions about the article's main subject or those that fit the chosen primary template. The boundaries of knowledge do not coincide with the boundaries of documents, sentences or topics. A passage may support several atoms; a document may support knowledge about several entities and events, their properties, relations and temporal or spatial characteristics. The mere mention of a name does not support additional properties of the entity.

The Strategist's primary template organizes processing for the main subject but **does not set the boundary of admissible knowledge**. An incidental assertion must receive its own correct referent and evidence link. If the current format or identification does not permit it to proceed, explicitly retain the candidate or the reason for the limitation in the designated staging or review path, rather than silently dropping it or assigning it to the main subject. Links to existing entities and candidates for new entities go through the existing Resolver, validation, admission and publication gates. Extraction does not authorize creation of a production entity.

Decomposition must preserve context, the scope of time and place, modality, negation, attribution and the exact link to source evidence through the existing SAS/CIN/SPP and evidence contracts. It does not authorize filling gaps from external memory or drawing an unsupported inference. For example, “built by the time of the 1889 exhibition” may support a temporal link to the exhibition but does not on its own establish the venue or the exact year in which the tower was completed.

**Several atoms do not imply several independent pieces of evidence.** Atoms from the same passage retain common source, version and origin lineage. Separate SAS records, spans, entities, molecules and retellings do not add independent confirmation. There is no required number of records per sentence: semantic decomposition and physical storage granularity are separate questions. The rules on source dependence and zero new independence credit for derived outputs (§7) still apply.

**Extraction completeness and assertion support are assessed separately.** Assess completeness against the explicitly declared source material processed, including incidental assertions, not just the populated fields of the primary template or the planned article. Source inventory and omission review must make knowledge outside the template visible. Unprocessed passages and held candidates remain visible limitations. An exact quotation does not establish semantic support, and successful verification of extracted atoms does not establish the absence of omissions. Selection for a particular output (§4) is a separate operation: irrelevance to the planned article does not justify failing to extract source knowledge.

An admitted atom can participate in different molecules and presentations, including on topics other than that of its source document, without re-atomizing the original. Its identity, version, evidence and admission and selection lineage are preserved. This is a requirement for semantic completeness, **not a claim that all routes are fully implemented** or a change to frozen schemas or prompt contracts. See [Content Pipeline §4.1.1](NOOPEDIA_2_CONTENT_PIPELINE_V2_1_UPDATED.md#411-topic-independent-extraction-and-routing) for routing requirements. The worked example “One paragraph, several atoms, different views” is in the archived reference `docs_work/legacy_entrypoints/NOOPEDIA 2.0 — Start Here.md`, which is not included in this repository.

### 3.2. Deep semantic atomization and semantic completeness (clarification, 2026-11-08)

**Deep Semantic Atomization** is the working research name for the principle already established in §3.1, not a new subsystem. The semantic requirement is to extract independently supportable assertions expressed not only by names and sentences but also by predicates, actions, states, relations, conditions, negation, modality, and causal and temporal links. Semantic roles must inform interpretation; **not every role and not every verb need be materialized as a separate atom or CHRONOS entity**. A distinct assertion must be independently verifiable or reusable and not a redundant duplicate. Physical records remain governed by existing SAS/CIN/SPP, template and registry contracts.

For each candidate, distinguish (a) what the source actually says (SAS), (b) a licensed contextual interpretation, including anaphora resolution and semantic roles (CIN), and (c) a normalized, comparable proposition when the transformation is warranted (SPP). E0 (direct statement) and strictly warranted E1 (entailment under fixed context) are **analytical categories**, not new database states. E2 (plausible hypothesis) cannot enter confirmed knowledge without its own warrant. E3 (knowledge outside the source being processed) is only a candidate for subsequent lookup in other sources. Normalization must not strengthen “might,” change negation, replace “after” with “because of,” lose the speaker or extend the period of applicability.

**Knowledge Gap Discovery** is research into *meaningful, applicable and unanswered questions*, not a way to create null facts. For example, “the tower was built” supplies evidence of construction; it does not license inventing a builder, start date, materials or duration. The event's possible roles (participants, dates, method, materials), properties of the result (the object's own material or location), and properties of the source text are different subjects of inquiry. Applicability depends on the referent type, context, current template or registry, and the particular output or research profile. A missing value is not always an error.

**Epistemic distinctions** do not create a new mandatory classification of records: *the source supports a value*; *the source does not specify a value*; *an answer has not been established in the processed system slice*; *there are competing assertions*; *the characteristic does not apply*. Absence of mention **is not a negative assertion** and does not establish that the knowledge is absent in the world. If the source or corpus was not analyzed for the purpose in question, “not assessed” is more accurate than “absent.” An unfilled role may remain an inventory item, a checklist item or a research question. **No new tables, enums, fictitious atoms or mandatory empty fields are introduced.** To state a system-level status, explicitly bound the source set, snapshot time and sufficient-answer criterion.

**Completeness has two different denominators:** (1) the share of independent source assertions actually present in the declared corpus or passage that are preserved without distortion, including incidental referents; (2) the goal-relative completeness of knowledge or a molecule against applicable questions. Neither is measured by the number of generated atoms. Uncovered assertions, unresolved or held candidates, and unsupported inferences are counted separately. Deeper analysis uses the existing Cheap, Standard, Deep and review routes; there is no mandatory recursive multiplication of facts or requirement for extra model calls.

Later sources can add verified dates and materials to an already known event or object through the ordinary identity, evidence, comparison, admission and versioned-dependency rules. A duration computed from supported dates is a **derived result with a formula and dependencies**, not a new independent attestation. Neither secondary molecules nor empty expected roles receive independent-source credit. `SEMANTIC_ATOMIZATION_PRINCIPLES.md` and `SEMANTIC_EXTRACTION_CANONICAL_CASES.md` provide research commentary and examples; they do not replace this contract.

### 3.3. Preserve what is supported, compute what to ask, show what is missing (clarification, 2026-11-08)

**Normative statement of the research principle:** **“Preserve what is supported. Compute what to ask. Show what is missing. Do not conflate the three.”** Here, *supported* means warranted **as an assertion by a particular source** and retained with its scope and attribution. It does not mean final objective truth. The usual identity, semantic validation, origin, rights, review, admission and publication gates remain mandatory; `SAS`, `CIN` and `SPP` are not interchangeable.

1. **Preserve what is supported:** the source's independent assertions, including incidental referents, negations, modality, relations and temporal applicability. Preserve source, version and exact evidence; do not count one piece of evidence as multiple independent confirmations.
2. **Compute what to ask:** applicable *questions* licensed by the entity or event type, predicate, semantic roles, current context and selected research or output profile. This is a **read-side research view**, not insertion of speculative values or automatic creation of empty Entity, FACT, CHRONOS or SPP records. An expected question does not have to become a permanent task, have an answer or require a new schema.
3. **Show what is missing:** state exactly what was checked: “not specified in this passage or version,” “not established in the reviewed corpus or snapshot,” “contested,” “not applicable under a known rule,” or “not assessed.” A missing value implies neither negation, global ignorance nor zero. Without complete review it cannot be reported as “unknown in the system” without qualification.

**The periodic-table analogy** means only this: knowing the type of an action or object helps identify **what further information it makes sense to ask for** and where answers have yet to be presented. Construction, for example, suggests questions about participants, dates and method but supplies no values for them. The analogy is not an independent source of facts and requires no new atoms, mandatory empty fields or special storage. See `MENDELEEV_ANALOGY_AND_KNOWLEDGE_GAPS.md` for an explanation, not a second contract.

**Example.** From “the tower was built by the time of the 1889 exhibition,” preserve the supported relations between the construction, the tower and the exhibition, and attach the year to the exhibition. The construction predicate licenses *asking* about the participants, period, materials and method, not answering those questions. An empty answer must not be stored as a negative assertion. The properties of the construction event are not identical to the properties of the finished tower. When new sources arrive, the usual SAS/CIN/SPP and Resolver steps add evidence; existing reverse dependency closure **plus bounded forward candidate discovery** update affected selections without losing earlier provenance. A duration computed from two supported dates remains a derived result with its formula, input versions and dependencies, not a new independent source.

**Materialization boundary:** an action does not require a separate CHRONOS entity unless the event's separate identity is warranted by evidence specific to it, its distinction from other events, and useful independent relations. An applicable slot for an answer is neither an event nor an atom. Do not initiate a new schema, a second database of expected questions, background search or recursive LLM calls without a separately approved engineering task.

**Scope of Noopedia research:** (1) **disassemble/assemble** — whether sources can be decomposed into verifiable knowledge and reassembled into different structures; (2) **new ways of visualizing knowledge** — semantic relations, events, time and geography, including the concept of a sphere with directed, labeled arrows. A public launch and verifiable examples are valuable independently of a future Encyclopedia Beta. See `NOOPEDIA_DISASSEMBLE_ASSEMBLE_AND_VISUALIZATION.md`. This statement introduces no new technical contracts and does not establish that an end-to-end test has taken place.

## 4. Synthesis plane

Output does not go directly from `SPP → LLM → article`. The following are recorded before prose is generated:

`ARTICLE_REQUEST → OUTPUT_PROFILE → KNOWLEDGE_SELECTION → ARTICLE_OBLIGATIONS → FACT_BUNDLE → ARTICLE_PLAN`

**KNOWLEDGE_SELECTION** must record selected and rejected propositions, temporal or freshness cutoff, evidence threshold, contradiction policy, source-independence requirements and reasons for disposition. Omitted knowledge must not disappear from the coverage denominator.

**FACT_BUNDLE** is a topical set of propositions for a planned text block: core fact, context, attribution, and counterpoint or uncertainty. **ARTICLE_PLAN** binds specific obligations and propositions to the lead, sections or paragraph blocks before prose generation.

## 5. Output profile ≠ editorial style ≠ view

The three levels must remain distinct.

- **OUTPUT_PROFILE** defines the semantic contract: what must be selected, freshness, evidence threshold, required attribution, whether provisional claims are admissible, and section order.
- **EDITORIAL_STYLE** defines language and form: density, length, tone, paragraph size and degree of compression.
- **VIEW** renders one assembled semantic plan as a full article, short summary, bullets, timeline, mobile card, FAQ or push notification.

Minimum set of profiles:

| Profile | Main question | Selection criteria |
|---|---|---|
| `BREAKING_NEWS` | What just happened? | Novelty and recency; provisional claims only with attribution |
| `NEWS_UPDATE` | What changed since the previous version? | Added, corrected or retracted facts and unchanged context |
| `DAILY_BRIEF` | Which changes matter most over the window? | Rank clusters, deduplicate and identify changes since the prior brief |
| `ANALYTICAL_NEWS` | What happened, why does it matter, and what may explain it? | Separate facts from attributed causes and inferences |
| `ENCYCLOPEDIA_ARTICLE` | What is stable knowledge about the subject? | Prefer stable, significant, well-supported knowledge; suppress transient noise |
| `ACADEMIC_SYNTHESIS` | What does the body of evidence show? | Retain method, population, outcome, effect and limitations |
| `FACT_SHEET` | Which typed values are current? | Minimal prose: typed facts with time and source |
| `TIMELINE` | What happened, and in what order? | Order by event time |

A single knowledge cohort can supply several such outputs without re-atomization.

## 6. Citation rendering

The citation graph is shared; rendering varies. An academic profile may show formal references, news may use textual attribution and a hyperlink, and an encyclopedia may use inline citations. In all cases, the sentence or claim must remain traceable through proposition, SAS, evidence span and VER.

## 7. Derived-output non-independence invariant

A generated NOOPEDIA output may be registered as DOC/VER for provenance and revisions, but it does not become new independent confirmation of its input propositions:

`DERIVED_DOCUMENT = true`

`origin_dependencies = [source/proposition lineage]`

`independence_credit = 0` for the same assertions or propositions.

This prevents E1-like circular self-confirmation.

## 8. Update loop — INT-04 (active next milestone in the historical reference)

Following independent acceptance of INT-03, the workflow was unblocked:

`new source VER → semantic delta → reverse dependency impact + bounded forward discovery → affected selections/fact bundles/article plans → selective recompilation → factual/coverage verification → human review → new output VER`

INT-04 does not create a second knowledge graph or a new master store. It uses the already accepted `invalidation`, native reverse dependencies and `selection_lineage`. Reverse closure is exact for existing dependency edges but cannot discover newly relevant knowledge on its own. New or changed propositions therefore require bounded candidate rediscovery or an explicit `REVIEW_REQUIRED`.

S1 does not need a complex output-state taxonomy. A versioned output, append-only review disposition and an explicit current, stale or held indicator in the existing output or run ledger suffice. If the product later needs `STALE_NONCRITICAL`, `STALE_MATERIAL` or `RETRACTED`, introduce them for concrete use cases, not in advance.

The previous article version and its exact evidence and selection dependencies remain reproducible. Selective recompilation first requires correctly selecting the **affected outputs**. If the current compiler rebuilds an entire affected article, that is acceptable and does not require a premature paragraph-level incremental compiler.

## 9. Product proof after INT-04

The full loop is demonstrated only when one real multi-source knowledge cohort is compiled, without re-extraction, into at least:

1. a short news item;
2. an analytical news item;
3. an encyclopedic presentation;
4. a fact or timeline view;

and then a change in one source triggers only targeted invalidation and recompilation of affected semantic blocks while preserving the previous version.
