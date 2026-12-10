# Project goal — a common atomic-knowledge substrate for documents and news

**Current architecture statement (18 October 2026).** This is the **target** architecture and its mapping onto already accepted milestones, not a declaration that a persistent store or publication service exists.

**Design-priority clarification (7 December 2026):** automatic atomization is a required intake capability, not the only entry route or the definition of a complete knowledge structure. A good converter creates an initial, inspectable representation; human and AI contributors must be able to author, correct and supplement that representation directly and preserve the intended meaning through storage and readback. One versioned knowledge substrate then serves distinct templates without arranging atoms as an article or re-extracting the original documents. The October milestone diagram and dated implementation snapshots below remain historical; the correction workflow is a target, not an implemented bridge. See [the correctable lifecycle](../KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#correctable-knowledge-lifecycle).

## One pipeline, multiple publication types

An incoming source can be a news article, an official report, a historical letter, a scientific paper or an existing web page. It is first stored as an immutable `source_revision`, with rights and exact source bytes, then decomposed into evidence-anchored atomic assertions and interpretations. eent separates identity from claim semantics; WP2 records scoped relationships; WP3 assembles propositions; WP4 preserves origin dependence and uncertainty. A reprint is another document **but not another independent source of evidence**. Any derived NOOPEDIA article retains lineage to the ORIGINAL inputs and cannot certify itself.

The *same accepted source-bound knowledge* may appear in multiple new outputs:

| Output request | Selection emphasis | Mandatory invariant |
|---|---|---|
| `NEWS_EVENT` (proposed) | What changed, when, what remains disputed, background/context | Event/referent identity, time and update direction not inferred without proof |
| `ENCYCLOPEDIA` (proposed) | Stable overview and chronological historical depth | Attribution and source differences remain visible |
| `TIMELINE` (proposed) | Date-ordered claims, fact-vs-report time | Estimates/plans not quietly converted to completed events |
| `ANALYTICAL_REVIEW` (proposed) | Disagreement, origin families, confidence limits | No arithmetic averaging of incompatible claims |
| `BRIEFING_AUDIO` (proposed) | Spoken-friendly rendering of a fully verified selection | No factual changes through simplification |

Profiles are **planned schemas**, not currently callable endpoints. The factual/evidence gate must be shared regardless of presentation style.

## Two-process end state

```mermaid
flowchart TD
  SRC[News / documents / research / government records] --> SNAP[Snapshot + rights + source version]
  SNAP --> EX[Factory / GCL assertions + spans]
  EX --> ID[eent identity]
  ID --> REL[WP2 relations]
  REL --> PROP[WP3 propositions]
  PROP --> ORIGIN[WP4 source dependence]
  ORIGIN --> STORE[(Versioned shared atomic knowledge store — INT-03 TARGET)]
  STORE --> SELECT[Article Request + scoped knowledge selection — INT-02 TARGET]
  SELECT --> PLAN[WP5 compilation plan / article AST]
  PLAN --> SEM[WP6 forward entailment + reverse completeness]
  SEM --> REVIEW[Review / authorization]
  REVIEW --> VERSION[Article version / news story / encyclopedia]
```

In **INT-01** we run a cohort-scoped route without the target persistent master. It proves that the engine layers can interoperate on new data. **INT-02** tests selection/reuse *across different authenticated cohorts* (snapshot mode); **INT-03** implements durable transactional accumulation and versioned selection. **INT-04** adds update-triggered invalidation and recompilation.

## Article Request (PROPOSED CONTRACT, not implemented)

```json
{
  "contract_version": "article-request-proposal-v1",
  "profile": "NEWS_EVENT",
  "subject_query": "Bridge collapse and later investigation",
  "as_of": "2026-10-18",
  "temporal_scope": "latest_with_history",
  "included_source_types": ["news", "government_report", "historical_document"],
  "selection_policy": "evidence_first",
  "require_origin_lineage": true,
  "include_disputed_as_attributed": true,
  "publication_mode": "DRAFT_ONLY"
}
```

A selection ledger must be explicit and independently authenticated **before** article generation. Each candidate assertion/proposition has a disposition (selected / withheld / ambiguous / inapplicable / superseded-with-history / review) and source lineage. Content omitted from the article cannot disappear from coverage evaluation by changing a topic list or plan. A model may propose selection; code/governance authorizes it.

## Distinct layers of status

- **Technical execution:** `COMPLETED` only means processing finished.
- **Provenance/evidence:** authentic source bytes, authenticated quote, identity and origin status are distinct facts.
- **Structural article:** WP5 allowed or blocked the *exact rendered bytes*.
- **Semantic article:** WP6 evaluated forward support and reverse obligation coverage; result can PASS/REVIEW/WITHHOLD/ABSTAIN/INCOMPLETE.
- **Human/review:** not implied by either WP5 or WP6.
- **Publication:** a separate later commit and visibility decision; **not implemented in INT-01**.

## What success ultimately means

1. Three genuinely different documents yield source-bound atomic knowledge without false identity or independence.
2. The same stored knowledge can produce a scoped news article and an encyclopedia article **without re-extracting the documents**.
3. A new version of one source updates affected knowledge and dependent articles while older evidence/article versions remain replayable.
4. Every published factual unit is traceable back to a source revision, evidence span, proposition and policy/review decision.
5. A publishability claim has independent structural AND semantic evidence, not just a model's self-rating.
6. A contributor can correct or add a semantic unit in the shared knowledge version, retain its evidence and history, and recover the corrected meaning in multiple compositions without altering unrelated valid knowledge or regenerating the entire source. Test this separately from automatic intake accuracy.

The current S3 fixture has 0 confirmed identity unions and WP4 independence UNKNOWN; it must not be advertised as proof of merged corroboration. S4 can evaluate conservative attributed drafts; a later positive controlled fixture must show genuinely compatible synthesis without making up missing evidence.

## Status update — 2026-10-19 / V4.3

INT-02 S1 has now demonstrated the cross-cohort selection half of this architecture and is closed `ACCEPTED_WITH_LIMITATIONS`. The target `STORE` in the diagram remains **not yet implemented as a durable master**. INT-03 S1 is authorized to freeze the persistent `DOC/VER/CAPTURE/BLOB/SAS/CIN/SPP` + citation-graph contract and validate it in an isolated prototype before any production migration.

## Status update — 2026-10-20 / V4.4

The target `STORE` is no longer only a design target: INT-03 S1/F1 freezes the durable semantic contract and INT-03 S2/F1 demonstrates PostgreSQL deployment-equivalence for the accepted 860-record canonical state. This remains a bounded deployment carrier, not production authorization.

The next missing layer is native PostgreSQL semantic projection/query behavior. INT-03 S3 must make current capture/source eligibility, citation/quote state, publication time, proposition support, origin/dependency, rights/availability and reverse lineage directly queryable from PostgreSQL without normal dependence on SQLite replay, while preserving the frozen S1/F1 oracle as a differential reference.

## V4.5 — durable substrate nearly complete

INT-03 S3/F1 is accepted: PostgreSQL now provides native current semantic projections over the frozen 860-record durable store, preserving the accepted canonical head and semantic SHA. The final INT-03 gap is operational trust separation, not another data model.

INT-03 S4 therefore establishes least-privilege runtime roles, security-policy attestation and an independent signed anchor so that normal writer authority cannot redefine what counts as trusted current history. If S4 passes independent audit, the durable substrate milestone closes and NOOPEDIA should proceed to INT-04 changed-source invalidation, recompilation and human review.



## V4.7 — output compilation model (historical closing-gate snapshot)

The current closing trust gate is S4/F4, not a new knowledge-model stage. F3 fixed continuity-bound authority advancement; F4 must bind rotated-key cryptographic identity and code-gate lifecycle rotation before trust mutation/signing. INT-04 remains blocked until F4 independent acceptance.

The durable knowledge plane is an intermediate representation, not a final article store. The normative outward path is `ARTICLE_REQUEST → OUTPUT_PROFILE → KNOWLEDGE_SELECTION → ARTICLE_OBLIGATIONS → FACT_BUNDLE → ARTICLE_PLAN → text/citation compiler → semantic verification`. `OUTPUT_PROFILE` controls epistemic/selection rules; `EDITORIAL_STYLE` controls prose form; a `VIEW` can render one semantic plan as full article, short summary, bullets, timeline or mobile card. A NOOPEDIA-derived article may be stored/versioned but receives zero new independence credit for propositions inherited from its inputs. See `ARTICLE_FACT_ARTICLE_WORKFLOW.md`.


## V4.8 — durable/trust substrate accepted; lifecycle becomes the problem

INT-03 is independently accepted and closed. The system now has the durable semantic substrate, native PostgreSQL current-state/reverse-lineage surfaces and an accepted trust boundary. The next missing product property is **change propagation**, not another representation or storage layer.

INT-04 S1 therefore reuses the existing substrate to prove: changed source version → semantic delta → exact existing-consumer impact plus bounded discovery of newly relevant knowledge → affected output recompilation → existing verification → append-only human disposition → new output version. Old source/output states remain independently replayable.

The architectural bias is intentionally conservative: one thin coordinator is preferable to adding general-purpose workflow infrastructure before real load or operational evidence requires it.
