# Status (16 October 2026)

**R5 clarification.** The [open object-type catalog and Knowledge Tree](../OBJECT_TYPES_AND_KNOWLEDGE_TREE.md) distinguishes broad templates, concrete types and knowledge domains. Preserve the original 14-Domain Knowledge Tree reference; its full taxonomy is not present in the supplied documentation snapshot. Domain objects and atomic domain relations are a proposed knowledge basis for navigable domain views, not a new layer or replacement taxonomy.

**Current design clarification — 9 December 2026.** Current project decisions supersede legacy claims about an immutable template, a template-specific knowledge schema, and independent semantic header fields. The ten templates retain their conceptual role as non-exhaustive modes of human perception and inquiry; they are not ten storage schemas. The fourteen layers retain their five complementary conceptual roles (AXIS, VIEW, ASPECT, DERIVED, ATTACHMENT). A common atom grammar does not flatten knowledge. See [template framework](NOOPEDIA_2_TEMPLATE_SYSTEM_V2_UPDATED.md) and [layer framework](NOOPEDIA_2_LAYER_MODEL_V2_UPDATED.md). Both broad template and specific type are mandatory classification atoms; names are atomic. `TECH / measurement_unit` selects the default Celsius editor and display. The fourteen layers remain projections, aspects and technical mechanisms as clarified in [Layer Model](NOOPEDIA_2_LAYER_MODEL_V2_UPDATED.md). See [current template specification](NOOPEDIA_2_TEMPLATE_SYSTEM_V2_UPDATED.md#templates-as-research-editor-and-display-profiles). The older overview is preserved below for historical interpretation; no production migration is implied.

> The 16-October-2026 operational-integration status block formerly inlined in this document now lives in one shared file: `NOOPEDIA_2_OPERATIONAL_INTEGRATION_STATUS.md`. Current work status: `INTEGRATION_STATUS_2026-10-18.md`. The specification text below is unchanged.


# NOOPEDIA 2.0 (NOOSPHERE) — Core Architecture Brief
**Architecture edition: v2.0; editorial synchronization: 13 October 2026.** The architecture remains a **target specification**, not an assertion that the full system is deployed. Historical v2.0 structural contracts are preserved.

**Historical status (v2.0): canonical architecture overview.** Read subject to the current clarification above. The layer table (§4) and template table (§5) are summaries — *Layer Model v2* and *Template System v2* are canonical for their domains. The pipeline description (§7) is a summary — *Content Pipeline v2.1* (30 September 2026) is canonical for the pipeline. The Stage 6.3/Stage 7 research-handoff status is summarized in §13 and is not itself a production migration.

---

## 1. THE VISION

NOOSPHERE is a next-generation spatial knowledge engine — a Web 3.0 counterweight and complement to Wikipedia.

- **Wikipedia** answers "*what is known*" — a text-centric Library of Consensus (Web 1.0/2.0), forcing one neutral article (NPOV) per topic.
- **NOOSPHERE** answers "*where, when, and how is it connected — and what interpretations exist*" — a spatial-centric Neural Network of Meaning built on Multiple Points of View (MPOV / FPOV).

NOOSPHERE is not an anti-Wikipedia. It makes visible what Wikipedia must hide between the lines: disagreements, contexts, competing narratives. Wikipedia averages; NOOSPHERE maps the divergence — where disputes arise, who holds which position, and why.

**Core metaphors:** Google Earth × Time Machine × Wikipedia. The Memory of the Planet.

**Knowledge boundaries are not document boundaries.** Atomization covers source-supported independent assertions about both the main subject and incidental entities; the document's primary template is not a topical extraction filter. Reusable atoms, rather than article-shaped bundles, feed later views on different subjects. The normative rule and its evidence/admission limits are in [Articles ⇄ Atomic Facts Workflow §3.1](ARTICLE_FACT_ARTICLE_WORKFLOW_RU.md#31-topic-independent-atomization--normative-principle); this is an architectural requirement, not a claim that every extraction route is implemented.

**Meaning, not mentions (research clarification, 2026-11-08).** Distinctly grounded knowledge may be carried by verbs, states, relations, conditions and subordinate constructions, not merely by named entities. An action can support a proposition without requiring a new CHRONOS row for every verb; event roles can be retained as structure rather than independently asserted facts. Expected but unattested properties are questions/coverage gaps, not invented claims. The sole normative treatment is [Workflow §§3.1–3.2](ARTICLE_FACT_ARTICLE_WORKFLOW_RU.md); the companion research note `SEMANTIC_ATOMIZATION_PRINCIPLES.md` is explanatory. No change to the 14 layers, ten templates, storage classes or authority boundaries follows from this note.

**Research scope (2026-11-08): two possible mechanisms.** Noopedia explores **(1) disassemble/assemble** — decomposing sources into independently supported knowledge and assembling different molecules while preserving evidence — and **(2) new visualization mechanisms** for relationships, events, semantic/geographic space and time. A public explanation, reproducible examples and early prototypes are valuable even without a final encyclopedia. **Preserve evidence-grounded knowledge; derive applicable questions; show missing answers within the inspected scope.** The Mendeleev-table analogy only describes how an understood structure suggests further questions. Normative anchor: Workflow §3.3. Concept brief: `NOOPEDIA_DISASSEMBLE_ASSEMBLE_AND_VISUALIZATION.md`.

**Visual distinction.** Geo-View corresponds to sourced physical geometry; Noo-View may be explained as a sphere of semantic referents with differently directed **labeled predicate arrows**; time provides a separate dimension. An arrow is not evidence by itself, a diagram-space direction or length does not certify similarity/causality, and a computed expected question must be visually distinct from a source-anchored relation. This is a research visualization brief, **not** a claim of implemented spherical layout/embeddings and **not** a change to the two target view definitions below.

## 2. CORE PHILOSOPHY: FACT ≠ INTERPRETATION

Every unit of knowledge is split into:

- **Factual propositions** — source-attested assertions about coordinates, dates, quantities, events or other observables. They may become well-established hard facts **only after appropriate validation**; even dates and quantities can be disputed, approximate or source-dependent.
- **Narrative Layers (MPOV)** — attributed interpretations coexisting as toggleable lenses: `{source_school, teleology_intent, content}`. We never delete conflicting views; we map them (the "Rashomon effect" as an architectural principle).

Example — event "Territorial change":
- Version A (State 1): "Reunification"
- Version B (State 2): "Annexation"
- Version C (UN): "Temporary occupation"

The user switches lenses. NOOPEDIA does not manufacture consensus or treat all interpretations as equally supported. It preserves disagreements while making their evidence, provenance, and verification status visible. Interpretation conflicts are not edit wars here — they are data.

**Rashomon protocol:** editors don't fight over one text. They create narrative layers with sources. The Mediator/Tribunal roles resolve disputes over the *markup itself* (since classifying someone's narrative is also an interpretation).

MPOV — Multiple Points of View, not a catalogue of alternative opinions.

MPOV enables knowledge to be explored through multiple meaningful perspectives, preserving the distinction between factual propositions, interpretations, and their supporting evidence. Different aspects and interpretations of the same subject may coexist, but each retains its provenance, evidentiary support, temporal scope, and verification status.

The coexistence of perspectives does not imply equal evidentiary weight. A perspective is not validated merely by being expressed. MPOV represents both the diversity of knowledge and the differences in how well particular claims are supported.


## 3. INTERFACES

Two view modes over one database:

1. **Geo-View (Geosphere)** — 3D Earth, physical history and geography, 4D Time Slider showing evolution of territories, events, cultures.
2. **Noo-View (Noosphere)** — semantic map of knowledge domains (Philosophy, Physics, Art...) as clusters and trees, routed via a 14-Domain Knowledge Tree.

The magic is the link between them: click "Cambridge" on Earth → a thread leads to "Physics" in the knowledge map (Newton worked there). Articles are generated on-the-fly (JIT) from atomic facts, per user language and selected lens — they are views, not stored text.

**Audience entry points:** schoolchildren (visual answers, timelines) / 17–25 (conflicting versions of events) / 25–40 (causal chains) / 40+ (historical depth); historians (archives + interpretation layers).

## 4. LAYER MODEL v2

*Full specification (canonical): **Layer Model — Full Specification (v2)**. The tables below are a summary.*

A **Layer** is a named dimension of knowledge that can be independently indexed, filtered, or rendered. Layers exist in five classes — they are NOT peers:

### AXIS — the coordinate system (dedicated DB indexes, "the Skeleton")
| # | Name | Implementation |
|---|---|---|
| 1 | **Space (Geo)** | PostGIS. Optional, typed anchor: `origin` (birthplace of an idea) / `locus` (where it manifests) / `boundary` / `none`. Carries `certainty` (exact/approximate/disputed). Fictional entities use a separate fictional SRID. |
| 2 | **Time (Chronos)** | **EDTF** (Extended Date/Time Format) — supports `1347~`, `/1347`, open intervals, BC dates. Explicit `calendar` field (Julian/Gregorian). Feeds the 4D slider. |
| 3 | **Relations (Graph)** | Directed typed edges with SMALLINT type dictionary. **Every edge carries provenance + confidence + temporal validity** — causality is itself an interpretation. |

### VIEW — typed projections over the template system (filters, NOT storage)
| # | Name | Definition |
|---|---|---|
| 4 | **Entities (Agents)** | Filter: `template_type IN (BIO, ORG, ETHNOS)` |
| 5 | **Events (Actions)** | Filter: `template_type IN (CHRONOS, PHENOMENON)` — animated via phase structure |
| 6 | **Ideas (Semantics)** | Filter: `template_type IN (LOGOS, TECH)` — core of Noo-View |
| 7 | **Artifacts (Evidence)** | Filter: `template_type IN (ARTIFACT, TOPO)` + primary-source links |

### ASPECT — cross-cutting metadata on every fact and edge
| # | Name | Implementation |
|---|---|---|
| 8 | **Narrative (MPOV)** | Attached per-fact and per-edge: `{source_school, teleology_intent, content}`. Lenses are generated on read by filtering `source_school` — a lens is a query, not a document. |
| 9 | **Confidence** | Per-fact: `verified / disputed / unverified` + moderation states. Formal home of the **Invisible Layer** (failed auto-moderation: stored, queryable, hidden by default — never deleted, never shown). |
| 10 | **Locale** | `name_original` matrix `{lang: ISO_code, value}` + fact-level language tags. Lenses × locales compose. |
| 11 | **Visibility** | Per-fact `public / restricted / embargoed`, enforced at query layer (not UI). Mandatory from day one (sensitive objects, personal data, jurisdictions). |
| 12 | **Lineage** | Append-only audit trail per fact/edge: who, when, old→new value, source. Powers honest reputation (contribution survival rate). |

### DERIVED — computed, never hand-entered
| # | Name | Implementation |
|---|---|---|
| 13 | **Magnitude** | Vector, not scalar: `{geo_scope, time_span, people_affected, graph_centrality, citation_count}`. Public versioned formula → zoom-level visibility. Manual override only with mandatory source, publicly marked. |

### ATTACHMENT — evidence payloads bound to facts
| # | Name | Implementation |
|---|---|---|
| 14 | **Media (Sensory)** | Hyperlinks + content hashes bound to specific facts, MIME-typed, with license metadata. Photos, 3D (.obj/.glb), audio. Live IoT streams: `experimental`, Phase 3+. |

**Layer rules:** (1) an entity is stored once, positioned optionally, described multiply, ranked computationally, illustrated by attachments; (2) aspects apply to facts, not entities; (3) anything a human can type, another human can contest — so all contestable content carries provenance by construction.

## 5. TEMPLATE SYSTEM v2

*Full specification (canonical): **Template System — Full Specification (v2)**. The table and rules below are a summary.*

A **Template** is a schema contract — the "DNA" defining what an entity *is internally*. It is NOT a storage type: storage is one row per entity in ENTITY_STORAGE; the template defines which body schema the blob follows and which index rows get written. (OOP analogy: Template = class, Entity = instance, blob = serialized object, Layers = indexes/interfaces.)

Templates serve four functions: **extraction contract** (Prompt 2 fills only hardcoded fields), **storage schema** (body blob vs. index projection), **rendering card** (entity page layout), **routing** (powering VIEW layers).

### The ten templates
| ID | Template | Mode of being | Core parameters (5th = primary narrative container) |
|---|---|---|---|
| 1 | **BIO** | Individual path (real/fictional persons) | Identity, Genealogy, Timeline, Attributes, *MPOV_Portraits* |
| 2 | **CHRONOS** | Discrete state change (events, battles, eras) | Preconditions, Triggers, Phases, Results, *Narrative_Conflict* |
| 3 | **TOPO** | Persistent spatial reality (terrain, cities, buildings) | Coordinates, Physical_Specs, Admin_History, Landmarks, Demographics |
| 4 | **LOGOS** | Abstract thought systems (theories, religions, laws) | Axioms, Lineage_of_Ideas, Evidence, *Criticisms*, Schools |
| 5 | **TECH** | Functional mechanisms (inventions, species, chemicals) | Specs, Development, Taxonomy, Use_Cases, *Impact* |
| 6 | **ART** | Creative works (books, films, paintings) | Medium, Synopsis, Motifs_Themes, Components, *Reception* |
| 7 | **ORG** | Formal collective power (states, corporations, armies) | Hierarchy, Charter, Assets_Territory, Allies_Enemies, *Impact* |
| 8 | **ETHNOS** | Informal collective identity (peoples, cultures, languages) | Language, Customs, Mythology, Distribution, Relations |
| 9 | **PHENOMENON** | Systemic processes (pandemics, inflation, movements) | Triggers, Scale, Observation_Records, Effects, Prediction |
| 10 | **ARTIFACT** | Unique tangible objects with biographies | Physicality, Provenance, *Symbolism*, State, Value |

### Structural rules (the v2 fixes)
- **F1 — Three storage classes, no fourth.** Every parameter is declared `axis_projection` (GEO/TIME index), `graph_edge` (RELATIONS_GRAPH with provenance), or `body_fact` (JSON blob). Nothing stored twice.
- **F2 — MPOV is an aspect, not a slot.** The designated soft-layer parameter is the *primary* narrative container, but the Narrative aspect (Layer 8) attaches to ANY fact. Unified object: `{source_school, teleology_intent, content}`.
- **F3 — Time-index everything dynamic.** If a fact can cease to be true (org hierarchies, artifact state, demographics), it carries `[t_start, t_end]`.
- **F4 — Causality is a graph claim.** Triggers, Effects, Lineage = edges with provenance + confidence, never body text.
- **F5 — No manual importance scores.** Physical scales stay (Richter, watts, casualties); *significance* is computed by Layer 13 only.
- **F6 — Real/Fictional status lives in the entity header** (applies to all templates: fictional cities, artifacts, orgs).
- **F7 — Exactly one primary template per entity + optional facets.** Borderline cases split and link: the treaty document = ARTIFACT, its legal content = LOGOS, its signing = CHRONOS, its signatories = BIO — four linked entities.
- **F8 — One taxonomy.** All category slots are paths in the 14-Domain Knowledge Tree; themes are edges to LOGOS entities.
- **F9 — Decision rule:** template is chosen by what the entity *IS*, not what it is *about*. When in doubt — split and link; the graph is free, a wrong template is forever. Type change over time (pharaoh → mummy) = two entities + `became` edge; never mutate template_type.
- **F10 — All dictionaries/enums generated** from the master schema file.

## 6. DATABASE ARCHITECTURE (HIGH-LOAD)

**Constraint:** finite resources, speed paramount. INT (32-bit) keys and composite keys only. NO UUIDs.

**PRIMARY STORAGE (the "Body"):**
- `ENTITY_STORAGE`: `id INT UNSIGNED PK` + `type_id SMALLINT` + `data_blob` (full structured JSON/Protobuf, LZ4/Zstd compressed). One entity page = one clustered read, zero assembly cost.
- `FACTS`: `(entity_id, local_fact_id)` clustered PK, `attribute_id SMALLINT` (dictionary), `value_type TINYINT`, binary value. Dictionary encoding for all strings.
- `RELATIONS_GRAPH`: `(from_id, relation_type, to_id)` PK + provenance/confidence/validity per edge.
- `INTERPRETATIONS`: MPOV layer linking facts/relations to viewpoints.

**SEARCH INDICES (the "Skeleton"):** GEO_INDEX (PostGIS), TIME_INDEX (start/end + precision), RELATIONS_GRAPH, external TEXT_SEARCH (Manticore/Elastic).

**Write pipeline (v2.1 authority):** models propose only source-backed, schema-constrained merge interpretations; **code** validates and applies the versioned transactional commit, then projects committed records to `ENTITY_STORAGE` / `FACTS` / indexes according to the eventual production DDL. `Final_Master_JSON` is older shorthand, not a model-authorized direct write format.

**Assembly (JIT article view):** single clustered fetch → filter by user language/lens → template engine (or lightweight LLM) stitches facts into sentences → Redis cache.

## 7. CONTENT PIPELINE: THE FACTORY (target summary, v2.1)

**Governing specification:** *NOOPEDIA 2.0 — Content Pipeline v2.1 (7 Stages + Prompts)*, revision 30 September 2026. The previous v2 summary and earlier four-prompt shorthand are superseded for pipeline behavior. **These are release contracts, not a claim of deployed end-to-end implementation.**

1. **Stage 0 — Pre-process (code):** registration/license gate, immutable source snapshot, versioned normalization, segmentation, retrieval, conservative hints and chunk map. The source is anchored before decisions are made.
2. **Stage 1 — Strategist (Prompt 1):** proposes a document-level identity/template/taxonomy and section strategy. Code locks an explicit strategy revision. It does not invent trusted identifiers or make knowledge writes.
3. **Stage 2 — Extractor (Prompt 2):** chunk-level, schema-constrained proposals of claims, graph edges, narrative interpretations and **quoted evidence references**. The model must **not** emit character offsets or persistent dictionary IDs. **Code** computes and verifies normalized-text `[start, end)` spans; authentic spans alone are not proof of entailment.
4. **Stage 3 — Resolver (code + Prompt R):** retrieves identity candidates, checks easy bands and escalates ambiguity. A "new entity" is **only a proposal in staging**, not an auto-created live entity or stub. Empty retrieval does not prove nonexistence.
5. **Stage 4 — Validation & publication gate:** Loop 1 deterministic checks in every cost mode; Loop 2 semantic source-entailment Critic (Prompt 3) where required; Loop 3 **code-generated** database comparison packet. Cheap mode may defer/escalate uncertain cases, but it cannot publish claims under a weaker evidence floor.
6. **Stage 5 — Merger & transactional commit (code first; Prompt 4 only for unresolved semantic comparisons):** non-destructive, evidence-aware merging through a versioned optimistic-concurrency transaction. Preserve conflicting claims and validity periods. No speculative writes to live knowledge before this stage.
7. **Stage 6 — Projection, badges and queues (code):** storage/index projection, visibility gates, citations, metrics and controlled queue publication.

**Authority:** LLMs propose interpretations; code owns offset computation, normalization version, IDs, schema validation, verification/publication status, authorization, commit and index projections. `source_span` always means a **code-produced** anchor. `verification_status` is not model confidence. Provenance, temporal scope, polarity, modality, evidence and narrated perspectives remain distinguishable.

**Cost modes:** Cheap / Standard / Deep retain one common publication floor. The five prompt roles are 1, 2, R, 3 and 4. The target seven stages are not identical to the already implemented research families (`factory` v5.13, GCL/eent Stage 6.3, and the existing article compiler), which still require explicit integration work.

## 8. SINGLE SOURCE OF TRUTH (GOVERNANCE)

Layer table, template table, Prompts 1–4, and the DDL must all be **generated from one machine-readable master schema file (YAML)**: types, fields, storage classes, enum dictionaries. Earlier drafts already drifted (7 vs. 10 layers; "no schemaless JSON" vs. JSON blob; two different MPOV object structures). The proposed master schema would end that drift. **It is a governance requirement, not an implementation already demonstrated by the present studies.** Once implemented, architecture changes should flow through the master schema and regenerated contracts.

**Status: the master YAML schema file is planned but not yet created. Until it exists, the specifications (this document, Layer Model v2, Template System v2, Content Pipeline v2.1) remain authoritative for their respective domains as release-target specifications.**

## 9. GAMIFICATION (STEWARDSHIP MODEL)

Deep, intellectual, adult gamification — contributors are Architects of Knowledge, rewarded for competence, not activity:

- **Roles with levels and responsibility:** Cartographer of Facts (geo verification), Keeper of History (timelines), Interpretation Analyst (MPOV structuring), Archivist (sources/media), Mediator (narrative disputes), Tribunal (judges).
- **Elite reward design:** achievements as orders/academic degrees/glyphs; profile = "Passport of a Future Scientist."
- **Impact panel:** "Teacher of Machines" (your edits trained N AI models), "Knowledge Graph Impact" (your node now anchors 500 events — watch your tree grow).
- Reputation computed from contribution **survival rate** through subsequent edits (Lineage layer) — measurable, not self-reported.

## 10. MONETIZATION

Monetize data, not users. B2B licensing of structured, machine-readable, MPOV-tagged data for: AI training (the dataset is an exoskeleton for next-gen models), GIS, GameDev (procedural world-building). Secondary: grants, donations, subscriptions, commercial contour. NOOSPHERE is built both for humans and as training infrastructure for AI.

*Licensing terms (canonical): Source & Licensing Policy §9. Economic constraints — what money may never buy (canonical): Threat Model & Governance §11.*

## 11. PHASING

- **MVP:** Axes 1–3 + Aspects 8–9 (Narrative, Confidence) + Magnitude (graph centrality only); templates TOPO, CHRONOS, BIO, ORG.
- **Phase 2:** Aspects 10–12 UI (Locale, Visibility, Lineage — in DB schema from day one); templates LOGOS, TECH, ART activate Noo-View.
- **Phase 3:** full Magnitude vector, full Media layer, fictional SRIDs, templates ETHNOS, PHENOMENON, ARTIFACT.
- **Phase 3+ (experimental):** live IoT/API streams.

## 12. NON-NEGOTIABLE INVARIANTS (FOR ALL AI INTERACTIONS)

1. **Strict typing everywhere.** INT keys, dictionary-encoded strings, no ad-hoc keys outside template schemas.
2. **MPOV by construction.** Every fact/edge may carry confidence + narrative attribution; nothing contestable enters without provenance.
3. **4D by construction.** Every object has a temporal dimension `[t_start, t_end]`; EDTF, not plain ISO 8601.
4. **Store once.** Facts live in exactly one place — body blob, axis index, or graph. Never duplicate.
5. **Hard facts vs. narratives separation is absolute** — subjective content in a hard field is a fatal architectural error.
6. **Derived, not declared.** Importance/ranking is computed by public formula; manual overrides are sourced and visible.
7. **Economy.** Save every byte; decompression speed over compression ratio.
8. **Schema changes go through the master YAML** — never patch prompts, DDL, or specs independently.

*Motto: "Where Knowledge Becomes Space." / Structure: Fact-Anchored. Meaning-Visible.*


## 13. Research implementation boundary — status note (13 October 2026)

This section is **informative, not a change to the 14-layer / 10-template ontology**. The full system described above is the proposed production design; the following are experimentally implemented research tracks:

- **Single-document extraction (`factory` v5.13):** C1 inventory, eligibility, P3 projection and evidence/completeness ledgers. Its P3 IR identifiers are not interchangeable with the GCL/eent `SAS_*`/`CIN_*` keys.
- **Cross-document identity (`eent`, accepted Stage 6.3):** graph `GRV_8ddd56e9016bff34`, 17 current entity/event clusters, Global Views V6 and source-grounded identity proofs. A shared `CID_*` **never** entails claim equivalence.
- **Stage 7 WP0/WP1 (corrective patch v3):** the population includes all 25 historical GCL pairs (15 calibration, 10 held-out, with P08/P10 unscorable), 4 synthetic fixtures and 6 distinct DB-structural controls. WP1 has an immutable-by-contract read-only snapshot, 35 hash-pinned `.py` files and the bundled M3 registry. The previous missing-manifest self-pinning flaw is closed by `audit/FROZEN_DB_PIN.json` and fail-closed verification. Both logical digests (v1 table+row, v2 complete `sqlite_master` schema+rows) are pinned alongside the physical byte hash. The pin itself is protected only by the study directory, not external signing.
- **Single-document article compiler:** `KNOWLEDGE_ENVELOPE_V1` compilation and fidelity checks are an independent research line. WP5's Stage 7 source/claim/proposition adapter remains to be built.

**Next substantive sequence:** WP2 claim reconciliation → WP3 proposition assembly and WP4 source independence → WP5 compiler bridge → WP6 synthesis/fidelity evaluation. Neither multi-source synthesis nor the canonical production DDL/YAML schema is claimed complete.

For evidence, code-level details and residual audit issues see `archive/NOOPEDIA_STAGE7_HANDOFF_UPDATED.md` and `archive/NOOPEDIA_PIPELINE_SUMMARY_UPDATED.md`. The v2 Layer and Template rules remain target contracts. Their `Confidence`, `Narrative`, `Lineage` and edge-provenance aspects must attach to *specific claims/facts*, not be inferred from a canonical entity identity.

## 14. OPERATIONAL INTEGRATION DECISIONS (16 OCT 2026; PROPOSED)

Keep the canonical 14-layer ontology, ten templates, and envisioned 32-bit integer production IDs intact. Do **not** mistake research SQLite databases for the target `ENTITY_STORAGE` / `FACTS` / `RELATIONS_GRAPH` operational schema. Runtime persistence will require a separate migration design and CAS transaction boundary before any public writes. The project-wide master YAML/type registry is an outstanding governance deliverable, not an existing artifact; pilot schemas may be generated only from an explicitly versioned registry and cross-checked against current specifications.

Use one orchestration control plane for both source-only and multi-source jobs; treat WP0–WP6 as versioned algorithmic components, not seven production stages. The producer of a new research run must return exact source, identity graph, WP2/WP3/WP4 and compiler/WP6 manifests plus externally pinned digests. Operational publication becomes an explicit decision *after* WP6 and review, not the side effect of article generation. Details in `OPERATIONAL_ARCHITECTURE.md`.
