# Status (16 October 2026)

> The 16-October-2026 operational-integration status block formerly inlined in this document now lives in one shared file: `NOOPEDIA_2_OPERATIONAL_INTEGRATION_STATUS.md`. Current work status: `INTEGRATION_STATUS_2026-10-18.md`. The specification text below is unchanged.


**NOOSPHERE Template System — Full Specification (v2)**

**Status: canonical TARGET specification of the Template System (10 templates, storage classes, F1–F10 rules); editorial annotation 13 October 2026.** The Core Architecture Brief §5 is a summary. It does not assert full implementation of the template master YAML or production storage.

**1\. What a Template Actually Is (and What It Is Not)**

**A template is not an object storage type.** Storage is one thing — every entity lives as a single row in ENTITY\_STORAGE (id \+ compressed blob). A template is a **schema contract**: the definition of *what kind of thing an entity is* and *which questions the system is obligated to answer about it*.

**A primary template is not a source-topic filter.** One source may establish claims about referents of several template types. The locked document/main-entity template does not turn those referents into facets of the main entity or authorize dropping their claims. Preserve the per-entity template contract and route unsupported shapes to the existing evidence-bearing review paths; do not widen the five-key envelope or reassign a claim's subject to make it fit. See the normative [Workflow §3.1](ARTICLE_FACT_ARTICLE_WORKFLOW_RU.md#topic-independent-atomization) and operational clarification in [Content Pipeline §4.1.1](NOOPEDIA_2_CONTENT_PIPELINE_V2_1_UPDATED.md#411-topic-independent-extraction-and-routing).

**Applicability is not a recorded value (semantic completeness note, 2026-11-08).** The phrase “which questions the system is obligated to answer” defines a template's *applicable schema and questions*, not a requirement to fabricate answers or populate all slots. A source about a construction may justify asking who worked on it, when it started and what materials were used, even when the source gives no answer. Such unanswered questions are research/coverage observations, not negative claims or mandatory `null` FACT/CHRONOS records. Object attributes (e.g. the current material of a tower) are not automatically equivalent to creation-event attributes (materials used during construction). Applicability depends on entity/event type, context, evidence and output goal. Use the existing review/completeness and [Workflow §§3.1–3.2](ARTICLE_FACT_ARTICLE_WORKFLOW_RU.md); do not invent additional fields, schema classes or entity records for every possible role. Concrete constraints remain at leaf-attribute/registry level, not in this research note.

**Types suggest questions, not answers (research clarification).** Just as the structure of Mendeleev's table points to gaps worth investigating, a template or registered predicate can suggest a bounded set of **applicable questions**, such as who took part in construction, when it occurred, what materials were used, and what it produced. This helps formulate questions without requiring empty attributes. A question about materials used concerns the process; a question about the tower's present composition concerns the object. See Workflow §3.3 for the normative distinction and `MENDELEEV_ANALOGY_AND_KNOWLEDGE_GAPS.md` for the visualization and research analogy. F1–F10 and all ten templates remain unchanged.

The precise OOP analogy:

**Table**

| Concept | OOP equivalent | NOOSPHERE equivalent |
| :---- | :---- | :---- |
| Class definition | class Person { ... } | Template (BIO) |
| Instance | napoleon \= new Person() | Entity \#1001 |
| Serialized object | JSON/blob on disk | data\_blob in ENTITY\_STORAGE |
| Indexes / interfaces | DB indexes, API views | Layers (Axes, Views, Aspects) |

The "DNA vs. Nervous System" metaphor is retained:

* **Templates are the DNA** — they define what an entity *is internally*: a person has genealogy, an event has phases, an artifact has provenance. You cannot ask a river about its "trigger" or a battle about its "material."  
* **Layers are the nervous system** — they define how any entity *connects outward*: where it sits in space, time, the graph, and under which lens it's seen.

The division of labor:

**Table**

| Question | Answered by |
| :---- | :---- |
| "What IS this thing?" | Template |
| "What do we know about its internals?" | Template parameters (Body) |
| "Where/when/how is it connected?" | Layers (Axes 1–3) |
| "Who claims this, and how sure are we?" | Aspects (Layers 8–12) |
| "How important is it?" | Derived (Layer 13\) |

**2\. What Templates Are For — Four Functions**

1\.     **Extraction contract.** The template tells Prompt 2 (Extractor) exactly which fields to fill and forbids everything else. Without hardcoded fields, the LLM invents keys ("Description", "Overview", "Biography") and the database dissolves into unqueryable soup.

2\.     **Storage schema.** The template determines what goes into the compressed body blob and — critically — what gets *projected* into the index tables (Skeleton). One write, two destinations.

3\.     **Rendering card.** The UI entity page is generated from the template: a BIO page shows a genealogy tree and timeline; a CHRONOS page shows a phase animation. The template is the bridge between data and design.

4\.     **Routing.** template\_type powers the VIEW layers (4–7 in the layer model): "show all Events" \= filter CHRONOS ∪ PHENOMENON.

**3\. Template Anatomy — The Three Kinds of Parameters**

Your document already intuits this with the "Skeleton / Body" split — now it needs to be a **formal rule**, because it's the fix for the biggest structural problem: several template parameters currently *duplicate the layers*.

Every parameter of every template belongs to exactly one of three storage classes:

**Table**

| Class | What it is | Where it lives | Examples |
| :---- | :---- | :---- | :---- |
| **AXIS projection** | A position on Space/Time | GEO\_INDEX / TIME\_INDEX, never in the body blob | TOPO.Coordinates, BIO.Timeline, ETHNOS.Distribution |
| **GRAPH edge** | A typed relation to another entity, with provenance \+ temporal validity | RELATIONS\_GRAPH, never in the body blob | BIO.Genealogy, ORG.Allies\_Enemies, LOGOS.Lineage, ARTIFACT.Provenance |
| **BODY fact** | An intrinsic property that exists nowhere else | Compressed JSON blob in ENTITY\_STORAGE | TECH.Specs, ART.Synopsis, LOGOS.Axioms |

**The rule: no parameter may store in the body what an axis or the graph already stores.** Coordinates, dates, and entity-to-entity relationships are not template content — they are layer content that the template *references*. Otherwise you get two copies of the same fact (one in GEO\_INDEX, one in the JSON blob) that drift apart.

**4\. Systemic Fixes (Before the Per-Template Detail)**

These apply across all ten templates:

* **F1 — Three storage classes, no fourth.** Every parameter is declared as axis\_projection | graph\_edge | body\_fact in the master schema. This is what lets Prompts, DDL, and this spec be generated from one file.  
* **F2 — MPOV is an aspect, not a slot.** Currently each template designates one parameter as "the opinion place" (BIO.MPOV\_Portraits, CHRONOS.Narrative\_Conflict...). Wrong granularity: opinions attach to *individual facts* (a disputed birth date inside Timeline, not a separate box). Keep the designated soft layer as the **primary narrative container**, but Layer 8 (Narrative aspect) must be attachable to any parameter. Also unify the object structure — the earlier {source\_id, characterization} form is superseded by {source\_school, teleology\_intent, content} as used in Prompts 2–4, which is richer.  
* **F3 — Anything that changes over time must be time-indexed.** ORG.Hierarchy (CEOs change), ARTIFACT.State (lost → found), TOPO.Demographics are currently static fields describing dynamic reality. Rule: if a fact can cease to be true, it needs \[t\_start, t\_end\].  
* **F4 — Causality is a graph claim, not body JSON.** CHRONOS.Triggers, PHENOMENON.Effects, LOGOS.Lineage are causal assertions — and causal assertions are historiographic positions. They must be edges carrying provenance and confidence (Layer 3 rule), or your MPOV architecture has a back door.  
* **F5 — Delete manual importance scores.** ARTIFACT.Value.historic\_val (1–100), TECH.impact\_score — hand-typed significance contradicts the computed Magnitude layer and invites edit wars. Physical scales (Richter, watts, casualties) stay; *importance* is derived (Layer 13).  
* **F6 — Real/Fictional is entity-level.** Currently only BIO.Identity carries the ontological status. A fictional city (TOPO), a fictional artifact (Excalibur), a fictional organization (Jedi Order) all need it. Move it to the entity header (Layer 0 ontology block), where the pipeline already puts it.  
* **F7 — One primary template \+ facets.** Reality doesn't respect ten boxes: a treaty is simultaneously a document (ARTIFACT), a legal system fragment (LOGOS), and an event (CHRONOS). Rule: **exactly one primary template** (chosen by *what the entity IS*, not what it's about — see decision rule below), plus optional lightweight **facets**: read-only projections of another template's key fields, not full second schemas.  
* **F8 — One taxonomy.** TECH.Taxonomy.category\_id and ART.Motifs/Themes currently reference private dictionaries, while the pipeline routes everything through the 14-Domain Knowledge Tree. Merge them: category slots are Knowledge Tree paths; themes are *edges to LOGOS entities* ("Loneliness" is a node, not a string).  
* **F9 — The decision rule for borderline entities.** When several templates fit, ask: *what would remain if you removed everything else?* The physical Declaration of Independence \= ARTIFACT; the ideas in it \= LOGOS; the signing \= CHRONOS; the men \= BIO. In NOOSPHERE these are **four linked entities**, not one compromised one. When in doubt, split and link — the graph is free, a wrong template is forever.  
* **F10 — Dictionaries are generated.** All SMALLINT enums (status\_id, medium\_id, condition\_id...) come from the master schema file, not from prompt text. Earlier drafts of the documents and prompts already disagreed; a single YAML source ends that.

**5\. The Ten Templates — Revised Detail**

**Table**

| \# | Template | What it IS | What it's FOR | Revised parameter anatomy |
| :---- | :---- | :---- | :---- | :---- |
| 1 | **BIO** | An individual path through time: one consciousness, real or fictional. | People are the primary entry point to knowledge ("who did this?"). BIO anchors agents for every event edge. | **Identity** (body: naming matrix, pseudonyms — ontological status moved to entity header per F6) · **Genealogy** (graph: father\_of, mentor\_of edges with temporal validity) · **Timeline** (axis: life state-changes projected to TIME\_INDEX) · **Attributes** (body: dictionary-coded physical/psychological traits; psychological traits are auto-flagged disputable — "cruel" is a claim, needs source) · **MPOV\_Portraits** (soft layer, unified {source\_school, teleology\_intent, content} per F2). |
| 2 | **CHRONOS** | A discrete state change with internal phase structure: battles, treaties, eras. | The connective tissue of history — events link who, where, when into causal chains; powers the animated 4D view. | **Preconditions** (graph: edges to prior entities/events, with provenance per F4) · **Triggers** (graph: the spark edge — causality, therefore attributable) · **Phases** (body \+ axis: named sub-intervals with EDTF bounds) · **Results** (body: hard outcomes — casualties, border deltas as links to TOPO/CHRONOS) · **Narrative\_Conflict** (soft layer: the Rashomon container; per-fact disputes still go through Layer 8 aspect). |
| 3 | **TOPO** | Persistent spatial reality: terrain, cities, buildings. | The stage on which everything else happens; the backbone of Geo-View. | **Coordinates** (axis: PostGIS anchor, typed boundary/point, with certainty — never duplicated in body, per F1) · **Physical\_Specs** (body: area, elevation, climate dictionary) · **Admin\_History** (graph, time-indexed: controlled\_by edges with \[t\_start, t\_end\] — border ownership is a relationship with a lifespan, not a text field; contested control \= parallel edges with provenance) · **Landmarks** (graph: contains) · **Demographics** (body time-series, per-fact confidence). |
| 4 | **LOGOS** | Abstract systems of thought: theories, religions, legal/philosophical frameworks. | The core of Noo-View — ideas are the geography of the semantic map. | **Axioms** (body: canonical statements) · **Lineage\_of\_Ideas** (graph: derived\_from, with provenance — intellectual ancestry is itself debated) · **Evidence** (attachment links per Layer 14: proofs, primary texts — references, not stored text) · **Criticisms** (soft layer) · **Schools** (graph: has\_branch). Spatial anchor: typed origin (Layer 1), optional. |
| 5 | **TECH** | Functional mechanisms: inventions, species, chemicals, standards. | Captures the "how it works" layer of civilization — specs are hard facts par excellence. | **Specs** (body: {attr\_id, value, unit\_id} — unit dictionary mandatory) · **Development** (axis: version/evolution stages, time-indexed per F3) · **Taxonomy** (body: **Knowledge Tree path**, not a private category\_id — F8) · **Use\_Cases** (body) · **Impact** (soft layer; delete impact\_score per F5 — footprint claims are quantitative body facts, *importance* is derived). |
| 6 | **ART** | Creative works and their internal structure: books, films, symphonies, paintings. | Art is how cultures encode meaning — and ART entities are hubs connecting BIO (creators), LOGOS (themes), TOPO (settings). | **Medium** (body: dictionary) · **Synopsis** (body: structural arc; spoiler-flagged for UI) · **Motifs\_Themes** (graph per F8: edges to LOGOS/concept entities with strength, not free strings) · **Components** (graph: contains — chapters, characters→BIO) · **Reception** (soft layer, time-indexed: "public sentiment, 1850 vs 1950" is a time-series of opinion). |
| 7 | **ORG** | Collective power with formal structure: states, corporations, armies, institutions. | Organizations are the actors of large-scale history; without ORG, causality has no agents above the individual. | **Hierarchy** (graph, time-indexed per F3: holds\_role edges with validity intervals — the org chart of 1990 is not the org chart of 2000\) · **Charter** (body: founding docs, mission) · **Assets\_Territory** (graph: links to TOPO, time-indexed) · **Allies\_Enemies** (graph: allied\_with/hostile\_to with provenance per F4 — alliance claims are interpretive) · **Impact** (soft layer). |
| 8 | **ETHNOS** | Informal collectives bound by shared identity: peoples, cultures, language communities. | Covers what ORG cannot: groups without charters or hierarchies — and cultural migration across the map. | **Language** (body: lang dictionary \+ dialect arrays; a language that is itself notable becomes its own entity, linked — F9) · **Customs** (body: rituals) · **Mythology** (graph: reveres edges to BIO entities marked Fictional — F6 makes this clean) · **Distribution** (axis: time-indexed polygons — "where they lived in 800 vs 1800" is core to the 4D slider) · **Relations** (graph: assimilated, traded\_with, fought — with provenance). |
| 9 | **PHENOMENON** | Systemic processes larger than any actor: pandemics, inflation, climate events, social movements. | Some of the most important knowledge has no villain and no hero — this template prevents forcing agent-shaped narratives onto agentless reality. | **Triggers** (graph: causal edges with provenance — "what caused the 1929 crash" is *the* contested question, F4 applies doubly) · **Scale** (body: physical magnitude — Richter, %, km²; feeds derived Layer 13\) · **Observation\_Records** (graph: links to CHRONOS instances) · **Effects** (graph: consequence edges; severity as sourced claim, not bare 1–10) · **Prediction** (body, auto-flagged confidence speculative — forecasts are a distinct epistemic class). |
| 10 | **ARTIFACT** | Unique tangible objects with individual biographies: crowns, manuscripts, wrecks, the Voyager disk. | The evidence spine — artifacts ground facts in physical reality and anchor the Media layer (3D scans, photos). | **Physicality** (body: material \+ condition dictionaries) · **Provenance** (graph, time-indexed: owned\_by edges — the ownership chain *is* a graph traversal, not a JSON array) · **Symbolism** (soft layer: meaning per culture) · **State** (body, **time-indexed** per F3: lost → in-museum → destroyed are states with intervals) · **Value** (body: market\_val only — delete historic\_val 1–100 per F5). |

**6\. Coverage Map — Is Ten Enough?**

The ten templates partition reality by *mode of being*: individual (BIO), occurrence (CHRONOS), place (TOPO), thought (LOGOS), mechanism (TECH), expression (ART), institution (ORG), collective identity (ETHNOS), process (PHENOMENON), object (ARTIFACT). That's a defensible ontology — ten is few enough for the Extractor to choose reliably, many enough that nothing important is homeless.

Known stress points (decisions pending; encode outcomes in the master schema):

* **Documents/texts** (constitutions, treaties, manuscripts) → split per F9: physical object \= ARTIFACT, content \= LOGOS or ART.  
* **Languages** → ETHNOS facet, or standalone entity when the language itself is the subject.  
* **Fictional universes** → all ten templates work; entity header carries Fictional \+ fictional SRID for TOPO.  
* **Type changes over time** → allowed: a pharaoh (BIO) becomes a mummy (ARTIFACT). Model as two entities with a became edge — never mutate template\_type on a live entity.

**7\. Phasing**

* **MVP:** TOPO, CHRONOS, BIO, ORG — the four that make a historical map come alive.  
* **Phase 2:** LOGOS, TECH, ART — activates Noo-View.  
* **Phase 3:** ETHNOS, PHENOMENON, ARTIFACT — full coverage.

 



---

**Research integration note (13 October 2026; informative, F1–F10 unchanged)**

- **Template ≠ claim and template ≠ canonical identity.** A BIO/CHRONOS/other template supplies the allowed projection contract for an entity, while `SAS_*` (source assertion), `CIN_*` (claim interpretation) and `CID_*@GRV_*` (versioned identity) play different evidence/identity roles in the implemented research. One matched referent cannot authorize merging its claims.
- **Source evidence and fact correctness are separate.** P3-style projection must preserve quote, source revision, normalized span, evidence and uncertainty. The quote is anchored by code; its semantic support, attribution, confidence and independent verification remain separately testable. Correct schema conformance (including `axis_projection`, `graph_edge` and `body_fact`) does not mean factual or semantic truth.
- **Qualifiers must survive projection.** Temporal intervals, `unknown` versus `not_applicable`, calendar, polarity, modality, source-attributed motive and qualifiers are part of claim meaning. F3 and F4 are not licenses to reduce time-dependent or causal statements to an unqualified slot or plain relationship.
- **Multi-source compilation is future work.** Stage 7 WP2 must reconcile claims; WP3 must assemble proposition groups only from justified equivalence; WP4 must track upstream source independence. A future WP5 adapter must map those outputs to `KNOWLEDGE_ENVELOPE_V1`; no implicit P3-IR↔GCL/eent identifier join exists today.
- **Governance status.** Master YAML generation of templates/DDL/prompt dictionaries remains a target described in F10, not a confirmed completed artifact in the attached studies. Identity Stage 6.3 and Stage 7 WP0/WP1 are reproducible research tools, not a deployed implementation of all ten templates.

The taxonomy and F1–F10 requirements remain exactly as specified above.


### Stage 7 WP0/WP1 freeze-integrity status update (13 October 2026; informative)

Corrective patch v3 closes the earlier WP1 missing-manifest trust-anchor defect with a separately retained study-local `audit/FROZEN_DB_PIN.json`, fail-closed verification, and both v1 and v2 logical digests alongside the frozen DB byte SHA. WP1 remains `WP1_HANDOFF_FROZEN`, WP0 remains `WP0_READY_WITH_PROVISIONAL_LABELS`; overall `READY_FOR_WP2_WITH_EVALUATION_LIMITATIONS`. No Stage 6.3 identity rule, 14-layer / 10-template ontology, or full production schema is changed by this audit update. WP2 reconciliation, WP3 proposition assembly, WP4 source independence, WP5 compiler adaptation and WP6 multi-source validation remain future work.

### Runtime schema/version governance (16 Oct 2026; proposed, templates unchanged)

All ten v2 templates and existing cardinality/refinement rules stay unchanged. For the initial vertical slice choose ONE existing registered template and its *complete applicable field contract*; do not treat a sample pilot fixture as the final schema. Add versioned template registry resolution to the run envelope; version-lock attribute enums, citation/render rules and factual vs narrative slots. Unknown template attributes and ambiguous semantic interpretations must be staged/reviewed, never silently squeezed into a nearest-looking field. A future master YAML generator is required for authoritative template/type/DDL derivation; it must not claim to have replaced the frozen original v2 specs until independently checked.


## V4.7 clarification — profile, style and view

Templates must not collapse semantic selection and prose formatting into one prompt. Use three explicit layers: `OUTPUT_PROFILE` (required facts, freshness/evidence/attribution/structure policy), `EDITORIAL_STYLE` (tone, density, language, paragraph/sentence form), and `VIEW` (full article, short, bullets, timeline, card/FAQ). The same frozen knowledge selection may have multiple views; materially different epistemic selection requires a different output profile and a separately auditable selection ledger.
