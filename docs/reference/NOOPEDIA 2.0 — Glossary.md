# NOOPEDIA 2.0 — Glossary

**Status: reference page. Scope: terms actually used in the corpus that are undefined at first use, easily confused, or project-specific. Canonical documents are named where useful. Ordinary technical vocabulary (API, JSON, LLM, database indexing) is intentionally excluded.**

---

## Project concepts

**Atom / atomic knowledge (research usage)** — a semantically independent, evidence-grounded knowledge claim suitable for separate checking/reuse, not necessarily a sentence, named entity, verb or one physical storage row. In the current operational vocabulary SAS (source assertion), CIN (contextual interpretation) and SPP (normalized proposition) are distinct roles, not interchangeable synonyms. Authority: *Articles ⇄ Atomic Facts Workflow §§3.1–3.2* and the frozen semantic contract (frozen `AKS-S1-F1 0.2.0`; read-only document inspection only); this glossary does not redefine record types.

**Predicate / semantic role / event** — a predicate expresses what is asserted about referents; roles describe participants and circumstances within an action or relation. A separately identified CHRONOS event is a possible referent, not a required record for each verb. Authority: *Template System v2*, *Content Pipeline v2.1* and *Workflow §§3.1–3.2*.

**Knowledge gap / expected property** — a goal- and context-relative applicable question not answered by sufficient admitted evidence in a specified source or processed cohort. “Not stated here”, “not established in the processed cohort”, “contested”, “not applicable” and “not assessed” are not equivalent; none is automatically a negative assertion or a new persistent status. See *Workflow §3.2*.

**Epistemic triad / «сохраняем — вычисляем — показываем»** — a rule distinguishing (1) source-supported assertions and their evidence, (2) applicable questions derived from type/relation/context, and (3) scoped unanswered, contested, inapplicable or unassessed questions. *Expected* never means *true*; *absent in a version* never means *non-existent*. Authority: Workflow §3.3; analogy note: `MENDELEEV_ANALOGY_AND_KNOWLEDGE_GAPS.md`.

**Mendeleev-table analogy / аналогия с таблицей Менделеева** — when a structure is known, it becomes possible to see **which further pieces of information are worth seeking**. The analogy suggests questions, not their answers or new stored facts.

**Two research directions / два направления Noopedia** — **disassemble/assemble** (semantic decomposition and recomposition with provenance) and **new visualization mechanisms** (relations, events, geography, time and semantic space). Public experiments and demonstrations have value even if a complete encyclopedia is not built. See `NOOPEDIA_DISASSEMBLE_ASSEMBLE_AND_VISUALIZATION.md`.

**Noo-View vectors / векторы Noo-View** — in the public illustration, directed, labeled semantic relations. They are not automatically geometric embedding coordinates or proof of claim validity. Geo-View and the time axis remain separate linked projections.

**Layer** — a named dimension of knowledge that can be independently indexed, filtered, or rendered; exists in five non-peer classes (AXIS, VIEW, ASPECT, DERIVED, ATTACHMENT). Canonical: *Layer Model v2*.

**Template** — a schema contract defining what an entity *is internally* and which questions the system must answer about it (ten templates: BIO, CHRONOS, TOPO, LOGOS, TECH, ART, ORG, ETHNOS, PHENOMENON, ARTIFACT). Not a storage type. Canonical: *Template System v2*.

**Hard fact / soft layer** — “hard” denotes a source-attested factual proposition eligible for validation; dates, coordinates and quantities can still be contested or uncertain. A soft layer holds attributed interpretations; epistemic verification is distinct from source entailment. Source: *Core Architecture Brief §2*, *Content Pipeline v2.1 §7.2*.

**MPOV (Multiple Points of View)** — the principle that conflicting interpretations coexist as attributed, queryable data rather than being averaged into one consensus text. Object form: `{source_school, teleology_intent, content}`. Canonical: Core Architecture Brief §2.

MPOV — Multiple Points of View, not a catalogue of alternative opinions.

MPOV enables knowledge to be explored through multiple meaningful perspectives, preserving the distinction between factual propositions, interpretations, and their supporting evidence. Different aspects and interpretations of the same subject may coexist, but each retains its provenance, evidentiary support, temporal scope, and verification status.

The coexistence of perspectives does not imply equal evidentiary weight. A perspective is not validated merely by being expressed. MPOV represents both the diversity of knowledge and the differences in how well particular claims are supported.

**FPOV** — appears once (Core Architecture Brief §1, "MPOV / FPOV"), never expanded or reused. *Status: pending author confirmation — likely vestigial.*

**Lens** — a reading of the data generated on read by filtering facts and narratives by `source_school` (e.g., Western / Soviet / Local / Consensus). A lens is a query, not a document.

**Invisible Layer** — the moderation state of content that failed auto-moderation: stored, queryable, hidden by default — never deleted, never displayed. Formal home: Layer 9 (Confidence).

**Skeleton / Body** — storage metaphor: the *Body* is `ENTITY_STORAGE` (one compressed record per entity); the *Skeleton* is the index set (GEO_INDEX, TIME_INDEX, RELATIONS_GRAPH, text search) projected from it. Canonical: Core Architecture Brief §6.

**Master JSON (Final_Master_JSON)** — an entity's consolidated structured record, produced by the pipeline's Merger and stored as the body blob.

**Stub** — a minimal entity for a source-supported **approved distinct** referent lacking full content, created only after identity/review and commit gates. An ambiguous mention or unvalidated extraction never automatically creates a live stub (*Content Pipeline v2.1 §§5.2, 7.3*).

**Cheap / Standard / Deep** — three cost modes sharing one publication standard: Cheap may stage unaudited candidates but cannot automatically publish them; Standard provides required semantic review; Deep adds broader investigation for high-risk cases. Canonical: *Content Pipeline v2.1 §§6.5, 9.3*.

**Survival rate** — reputation metric: the share of a contributor's edits that survive subsequent edits, computed from the Lineage layer. Measurable, not self-reported.

**`source_school`** — the attribution field of an MPOV narrative object: which school/source tradition a narrative belongs to. The vocabulary of schools is governed editorially (see Threat Model & Governance).

**`trust_weight`** — per-source reliability score (0–1) in the Source Registry, revised by outcomes; used by the Merger's confidence arbitration. Canonical: Source & Licensing Policy §11.

**Extraction confidence vs. verification status** — two distinct per-fact quantities: extraction confidence (`high | medium | low`) is the pipeline's provisional, machine-assigned reading; verification status (`verified | disputed | unverified`, Layer 9) is the governed, stored state. Relationship and mapping: Content Pipeline v2, Stage 6.

**Roles (Stewards)** — Cartographer of Facts, Keeper of History, Interpretation Analyst, Archivist, Mediator, Tribunal — contributor roles with levels and responsibility. Canonical definitions: Core Architecture Brief §9; dispute powers: Threat Model & Governance §8.

## Abbreviations used in the corpus

**JIT** — just-in-time: articles are generated on demand from atomic facts per user language and lens, not stored as text (Core Architecture Brief §3).

**EDTF** — Extended Date/Time Format; the project's temporal representation (approximate `1347~`, open start `/1347`, unspecified decade `134X`, uncertain date `1347?`). Canonical examples: Layer Model v2, Layer 2.

**SRID** — spatial reference system identifier; fictional entities use a separate fictional SRID so fictional geography never mixes with Earth coordinates (Layer Model v2, Layer 1).

**ADR** — Architecture Decision Record: every architectural decision is published with rationale and alternatives considered (Threat Model & Governance §6).

**GLAM** — galleries, libraries, archives, museums; a source tier for media and archival data (Source & Licensing Policy §3, T2).

**TDM** — text and data mining; EU DSM Directive 2019/790 exceptions and opt-outs recorded per source (Source & Licensing Policy §5).

**DCO** — Developer Certificate of Origin; the lightweight click-through style used for contributor terms (Source & Licensing Policy §8).

**SLAPP** — strategic lawsuit against public participation; a legal-attack class considered in jurisdiction choice (Threat Model & Governance V8).

**BDFL** — Benevolent Dictator For Life; one of the governance precedents (Python's BDFL→Steering Council) for staged sovereignty (Threat Model & Governance §5).

**SHAG** — Russian шаг, "step"; used as the step keyword inside pipeline prompts (Content Pipeline v2).

**Grokipedia** — xAI's AI-generated encyclopedia; maintained in the project as the "what we refuse to do" benchmark (Threat Model & Governance V8).
