# Status (16 October 2026)

**R5 cross-reference.** The [open object-type catalog and Knowledge Tree](../OBJECT_TYPES_AND_KNOWLEDGE_TREE.md) adds a proposed atomic basis for domain navigation across the existing template system. The Knowledge Tree is distinct from the fourteen layers; it does not add, remove or redefine any of them.

## Current atomic interpretation — 9 December 2026

**The owner retains all fourteen layers and their five categories as a substantive part of the Noopedia concept.** They describe complementary dimensions of human perception, inquiry, interpretation and use of knowledge, not merely database tables, indexes or interface toggles. They organize one interconnected knowledge space rather than fourteen competing authoritative knowledge stores. Their original roles, numbering and category distinctions remain active conceptual design. Read historical storage language below through the [current atomic model](../KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#atomic-object-identity-and-classification) and [template/type decision](NOOPEDIA_2_TEMPLATE_SYSTEM_V2_UPDATED.md#templates-as-research-editor-and-display-profiles).

### Five complementary roles, not interchangeable categories

| Class | Layers | Conceptual function |
|---|---|---|
| AXIS | 1–3 | Space, time and relations give knowledge its spatial, temporal and semantic coordinates: where, when, and how things are connected. An abstract or unlocated object need not have every anchor. |
| VIEW | 4–7 | Entities, events, ideas and artifacts focus inquiry on different subjects and perspectives, using the ten template classifications rather than duplicating them. |
| ASPECT | 8–12 | Narrative, confidence, locale, visibility and lineage let us distinguish perspectives, epistemic status, language, accessible scope and the history of knowledge. They cross-cut subjects and must not be reduced to object-wide labels. |
| DERIVED | 13 | Magnitude provides explicit, revisable, computed measures of scale or significance for navigation and investigation, distinct from source claims. |
| ATTACHMENT | 14 | Media connects knowledge to sensory representations and evidence, preserving their association with the relevant facts. |

The classification and the layer framework solve different problems. `TECH / measurement_unit` identifies the research and default-presentation profile for Celsius; the axes, views and aspects locate its connected scientific and historical knowledge and make the relevant evidence and provenance available. These relationships remain important even before they are implemented in a UI. A uniform atom format must not flatten the knowledge space or remove the original ways of navigating it.

### Atomic implementation and continuing layer roles

| Layer | Interpretation in the current design |
|---|---|
| 1 Space | Where something originates, manifests or has a boundary; retain typed anchors and certainty in knowledge. PostGIS is a derived index; fictional coordinates remain separate. No fabricated coordinates. |
| 2 Time | When something existed, happened, changed or was valid; preserve precision, calendar and intervals. EDTF and a temporal index support this dimension and the time slider; the index is not extra knowledge. |
| 3 Relations | How objects and knowledge are connected, including explicitly supported causes and semantic relations; retain roles, direction, provenance, uncertainty and relevant temporal validity. A graph index is derived. |
| 4 Entities | View over selected `BIO`, `ORG`, `ETHNOS` classifications. |
| 5 Events | View over `CHRONOS`, `PHENOMENON`; distinct from the `EVENT` atom form. |
| 6 Ideas | View over `LOGOS`, `TECH`. |
| 7 Artifacts | View over `ARTIFACT`, `TOPO` and related evidence, emphasizing material/spatial subjects and their evidential roles. `ART` is not explicitly covered by the original four VIEW filters; retain its conceptual distinction and template/type presentation. Review the coverage of those filters separately; no new membership or layer is decided here. |
| 8 Narrative | Attributed and competing interpretations are knowledge atoms and scoped content, not a second narrative document store. |
| 9 Confidence | Epistemic standing/uncertainty stays with the relevant knowledge; moderation and validation states are separate operational assessments. Preserve unresolved RAW subject to policy; it is not admitted truth. |
| 10 Locale | Names and language-specific usage are atoms; localized names, lists and articles are derived. Source language belongs to evidence. |
| 11 Visibility | Access policy enforced at query/admission/release boundaries, not only hidden in the editor. |
| 12 Lineage | Append-only operational history and versioned knowledge/source linkage; distinguish source evolution from edit history. |
| 13 Magnitude | Derived, versioned score/vector; not a new knowledge atom simply because it is computed. Sourced assertions used in computing it stay atomic. |
| 14 Media | Evidence payloads/attachments linked to exact knowledge/source versions; MIME, hash, licensing and custody are technical records. Claims about media are atoms. |

Object type/template/name indexes, spatial/temporal/graph indexes, UI controls and technical custody are not competing knowledge authorities. In particular historical `name_original`, `template_type`, independent AXIS/GRAPH/BODY storage and old master-schema generation wording are not current mandates to duplicate or constrain knowledge. The original filter memberships and layer numbers are retained; this does not assert deployment of them or invent a new layer. The earlier v2 text below is retained for its original conceptual reasoning and as a historical target implementation specification. Its descriptions of what the layers are, why they matter, and how their roles differ continue to inform current design; earlier storage-specific prescriptions do not supersede the common atomic model. Where inconsistent, this clarification prevails.

---

> The 16-October-2026 operational-integration status block formerly inlined in this document now lives in one shared file: `NOOPEDIA_2_OPERATIONAL_INTEGRATION_STATUS.md`. Current work status: `INTEGRATION_STATUS_2026-10-18.md`. The specification text below is unchanged.


**Historical status as of 13 October 2026: canonical TARGET specification of the Layer Model (14 layers, 5 classes).** Current atomic interpretation is stated above. The Core Architecture Brief §4 summarizes it. This is not a claim that each index or UI layer already exists in the research DB.

**1\. What a "Layer" Actually Is**

In the NOOSPHERE architecture, a **Layer is a named dimension of knowledge that can be independently indexed, filtered, or rendered**. It is not a folder, not a table, and not a category of content. It is a *lens* through which the same underlying data can be sliced.

A useful test: if you can ask the system a question *along* that dimension — "show me everything **here**", "show me everything **then**", "show me everything **according to this school**", "show me only **verified** facts" — then that dimension is a layer.

Layers serve three functions simultaneously:

1\.     **Storage function** — they define what indexes and tables exist in the database (the "Skeleton": GEO\_INDEX, TIME\_INDEX, RELATIONS\_GRAPH).

2\.     **Query function** — they define how users and machines filter the graph (the API surface).

3\.     **Rendering function** — they define what the UI can toggle, highlight, or dim (Geo-View, Noo-View, narrative lenses, zoom hierarchy).

The original 10-layer list failed because it mixed five different kinds of things under one word. "Space" is a physical axis. "Events" is a content type. "Narrative" is metadata about other data. "Magnitude" is a computed number. "Sensory" is a file attachment. Treating them as peers creates parallel taxonomies that drift out of sync — exactly what happened between the 7-layer concept, the 10-template system, and the database schema.

**2\. The Five Classes of Layers**

**AXIS — the coordinate system of reality**

Axes are the dimensions along which *any* entity can be positioned. They are the only layers that get dedicated hard indexes in the database (the "Skeleton" tables). Everything else is built on top of them.

* Stored as: compact INT/FLOAT index tables with foreign keys to ENTITY\_STORAGE  
* Queried as: range scans ("all entities within this polygon, between these years, within 2 hops of this node")  
* Rendered as: the map, the timeline, the graph view

There are exactly three axes: **Space, Time, Relations**. An entity may lack a position on an axis (an abstract idea has no mandatory coordinate) — axes are *optional anchors*, not *mandatory fields*.

**VIEW — typed projections of the template system**

Views are not storage. They are pre-defined filters over the 10 content templates (BIO, CHRONOS, TOPO, LOGOS, TECH, ART, ORG, ETHNOS, PHENOMENON, ARTIFACT). When the UI shows an "Events layer," it is running template\_type IN (CHRONOS, PHENOMENON) AND has\_time\_anchor \= true.

* Stored as: nothing (a view definition / saved query)  
* Queried as: filter over ENTITY\_STORAGE \+ axis indexes  
* Rendered as: toggleable content categories on the map

This eliminates the fatal flaw of the old model: two parallel taxonomies (layers vs. templates) describing the same entity types twice.

**ASPECT — cross-cutting metadata on every fact**

Aspects are properties that attach to *individual facts and edges*, regardless of what the fact is about. A coordinate can be disputed. A causal claim can be in Russian. A population figure can be restricted. Aspects travel with the data atom wherever it goes.

* Stored as: fields on the fact/edge record itself  
* Queried as: filters combinable with any other layer ("show me the Western lens, verified only, in French")  
* Rendered as: lenses, confidence badges, language switchers, visibility gates

Aspects are where MPOV actually lives. This is the most important correction to the original model: narrative is not a layer *beside* the facts — it is a property *of* the facts.

**DERIVED — computed properties, never source data**

Derived layers are calculated from the graph, not entered by humans. They exist to drive rendering and ranking decisions.

* Stored as: cached computed values, regenerated on graph changes  
* Queried as: sorted/aggregated reads  
* Rendered as: node size, brightness, zoom-level visibility

The rule is absolute: **humans may propose, the formula disposes.** A hand-typed importance score would reproduce Wikipedia's edit wars in numeric form.

**ATTACHMENT — evidence payloads bound to facts**

Attachments are files and streams that prove or illustrate a specific fact. They hang off facts the way exhibits hang off a court case.

* Stored as: hyperlinks \+ content hashes (dedup \+ integrity), MIME-typed  
* Queried as: "all evidence for fact \#N"  
* Rendered as: media panels, 3D viewers, audio players

 

**3\. The Full Layer Table (Detailed)**

**Table**

| \# | Class | Name | What it is | Why we need it | How to handle it (Implementation) |
| :---- | :---- | :---- | :---- | :---- | :---- |
| 1 | **AXIS** | **Space (Geo)** | The physical anchor: where in the universe an entity is positioned. | Without spatial anchoring, Geo-View is impossible and half of all human knowledge (history, politics, nature) loses its primary organizing principle. | PostGIS geometry column \+ spatial index. **Optional, not mandatory** — pure abstractions have no coordinate. Each anchor is typed: origin (birthplace of an idea — Cambridge for Newton's physics), locus (where it operates/manifests), boundary (polygons for territories), none. Every anchor carries certainty: exact / approximate / disputed. Fictional entities get a separate fictional SRID (a coordinate system inside the fictional universe, never mixed with Earth). |
| 2 | **AXIS** | **Time (Chronos)** | The temporal anchor: when an entity existed, happened, or was valid. | Enables the 4D Time Slider, evolution tracking, and all "state of the world at year X" queries. | **EDTF (Extended Date/Time Format)** — not plain ISO 8601\. Real history needs 1347\~ (approximate), /1347 (open start / not after), 134X (unspecified decade), 1347? (uncertain date), open intervals, and deep BC dates. Explicit calendar field (Julian / Gregorian / other) to avoid silent 10-day shifts in 16th-century sources. Stored in TIME\_INDEX as entity\_id \+ t\_start \+ t\_end \+ precision\_flag. |
| 3 | **AXIS** | **Relations (Graph)** | The causal/semantic fabric: typed, directed edges between entities. | This is what turns an encyclopedia into a Knowledge Graph — the answer to "How is it connected?" Relations carry the "Why." | RELATIONS\_GRAPH table: (from\_id, relation\_type\_id, to\_id) with SMALLINT type dictionary. **Critical: every edge carries its own provenance (which source claims this), confidence, and temporal validity** — because "A caused B" is usually a historiographic position, not a hard fact. An unattributed causal edge is an MPOV violation smuggled past the narrative filter. |
| 4 | **VIEW** | **Entities (Agents)** | The "Who": people, organizations, peoples. | Users think in terms of actors; this is the most common entry point after places. | Not a table — a UI filter: template\_type IN (BIO, ORG, ETHNOS). The entity itself is stored once, in the template system, with its full hardcoded schema (Genealogy, Hierarchy, Customs...). The view simply projects entities with actor semantics onto the map and graph. |
| 5 | **VIEW** | **Events (Actions)** | The "What happened": discrete state changes — battles, treaties, disasters, trends. | Events are the connective tissue of history: they link agents (Layer 4), places (Layer 1), and moments (Layer 2\) into narrative chains. | UI filter: template\_type IN (CHRONOS, PHENOMENON) with time anchors. Rendering emphasizes the phase structure (Preconditions → Triggers → Phases → Results) already defined in the CHRONOS template, so the map can animate an event unfolding, not just show a pin. |
| 6 | **VIEW** | **Ideas (Semantics)** | The "Meaning": theories, philosophies, religions, inventions, laws. | This is the core of Noo-View — the semantic map where knowledge domains are the geography. The Bastille → "Freedom" connection lives here. | UI filter: template\_type IN (LOGOS, TECH). Ideas get a *typed* spatial anchor (origin, not locus) and a mandatory position in the 14-Domain Knowledge Tree (Taxonomy Primary/Secondary Paths from Prompt 1). Links between a physical place and an abstract idea are Layer 3 edges with provenance — never a plain text field. |
| 7 | **VIEW** | **Artifacts (Evidence)** | The "Proof": tangible objects, documents, sites, and their provenance chains. | Evidence is what separates NOOSPHERE from a collection of opinions. Every hard fact should ultimately trace to an artifact or record. | UI filter: template\_type IN (ARTIFACT, TOPO) plus outbound links to primary sources (museum records, archives). The ARTIFACT template's Provenance chain (owner \+ time range) is itself expressed as Layer 3 edges — provenance *is* a graph, not a paragraph. |
| 8 | **ASPECT** | **Narrative (MPOV)** | The "According to whom": multiple coexisting interpretations of the same fact. | The project's founding distinction from Wikipedia. Instead of one consensus text, every disputed fact carries parallel, attributed readings. | **Cross-cutting: attached to every fact and every edge**, never stored as a parallel layer. Structure (as in Prompts 2–4): {source\_school, teleology\_intent, content}. "Lenses" (Western / Soviet / Local / Consensus) are *generated on read* by filtering facts by source\_school — a lens is a query, not a document. The narrative markup itself is disputable through the Mediator/Tribunal role process, because classifying someone's narrative is also an interpretation. |
| 9 | **ASPECT** | **Confidence (Epistemic Status)** | The "How sure are we": verification state of each fact. | An honest knowledge system must distinguish what is established from what is claimed. Also the legal shield: unverified content is visibly labeled as such. | Per-fact enum: verified / disputed / unverified, plus moderation workflow states. **This is the formal home of the "Invisible Layer":** content that failed auto-moderation is stored, queryable, and hidden by default — not deleted, not displayed. Confidence propagates: an entity's summary badge is derived from the worst confidence of its key facts. |
| 10 | **ASPECT** | **Locale (Language)** | The "In which language": multilingual identity and content. | NOOSPHERE claims to be planetary memory; that memory is not English-only. Names, sources, and narratives are natively multilingual. | name\_original matrix per entity: {lang: ISO\_code, value} (already Layer 0 in the pipeline). Fact-level language tagging, so lenses and locales compose: "Soviet historiography, in the original Russian, with machine translation on demand." Assembly layer (Prompt 4 / JIT article generation) translates *meaning*, not just text. |
| 11 | **ASPECT** | **Visibility (Access & Sensitivity)** | The "Who may see this": legal and security perimeter of each fact. | The project will hold sensitive data (military-adjacent sites, personal data of living people, jurisdiction-restricted content). Retrofitting access control onto an open graph is nearly impossible. | Per-fact flag: public / restricted / embargoed, enforced at the query layer, not the UI layer (the API must never return what the UI would then hide). Jurisdiction dimension reserved: a fact may be public globally but restricted in specific legal zones. Defined in the schema from day one, even if MVP ships with everything public. |
| 12 | **ASPECT** | **Lineage (Versioning)** | The "How this record evolved": full audit trail of every change. | A system claiming to be "the memory of the planet" that cannot answer "who changed this, when, and from what" is not a memory — it is a rumor mill. | Append-only history per fact/edge: (editor\_id, timestamp, old\_value, new\_value, source\_ref). Also powers gamification honestly: a Cartographer's reputation is computed from the *survival rate* of their contributions through subsequent edits — measurable, not self-reported. |
| 13 | **DERIVED** | **Magnitude (Scale)** | The "How much does this matter": visual hierarchy driver. | A map of everything must decide what to show when zoomed out. WWII must survive planetary zoom; a local poet appears only on close zoom. | **Computed, never hand-entered.** A vector, not a scalar: {geo\_scope, time\_span, people\_affected, graph\_centrality, citation\_count}. A public, versioned formula collapses the vector into zoom-level visibility. Manual override exists but requires a mandatory source and public justification, and is itself visible as an override — otherwise Magnitude becomes the new edit-war battlefield ("why is X more important than Y?"). The formula being public is a neutrality commitment, not a cosmetic choice. |
| 14 | **ATTACHMENT** | **Media (Sensory)** | The "Show me": photos, 3D models, audio, video — the experiential payload. | Immersion is the project's promised wow-effect; a spatial encyclopedia that is text-only has no advantage over the text encyclopedia. | Hyperlinks \+ content hashes bound to *specific facts* as evidence payload, MIME-typed, with license metadata (rights clearance is the real bottleneck, not storage). 3D (.obj/.glb) for sites and artifacts; audio for languages, music, oral history. **Live IoT/API streams are flagged experimental and deferred to Phase 3+** — they are a separate engineering program (streaming infra, uptime, liability), not part of the knowledge foundation. |

 

**4\. Rules That Hold the Model Together**

**1\.**     **An entity is stored once (in its template), positioned optionally (on axes), described multiply (through aspects), ranked computationally (derived), and illustrated (attachments). No entity, fact, or relationship is ever entered twice in two systems.**

**2\.**     **Aspects apply to facts, not entities. "Disputed" is a property of a birth date, not of a person. This granularity is what makes lenses possible.**

**3\.**     **Anything a human can type, another human can contest. Therefore all contestable content (narratives, causality, magnitude overrides) must carry provenance by construction — not as a moderation afterthought.**

**4\.**     **One source of truth. This table, the 10 templates, the extraction prompts, and the database DDL must all be generated from a single machine-readable schema file. The drift between "7 layers" and "10 layers" already demonstrated what happens otherwise.**

**5\. Phasing**

* **MVP: Axes 1–3 \+ Aspects 8–9 (Narrative, Confidence) \+ Magnitude limited to graph\_centrality only.**  
* **In schema from day one, UI in Phase 2: Aspects 10–12 (Locale, Visibility, Lineage) — retrofitting these later is the classic way projects like this die.**  
* **Phase 3: full Magnitude vector, full Media layer, fictional SRIDs.**  
* **Phase 3+ (experimental): IoT/live streams.**

**Status note: the next planned artifact is the machine-readable master schema (YAML) that generates the prompts, the DDL, and this table itself — not yet created; this specification remains authoritative until it exists (see Core Architecture Brief §8).**

 



---

**Research integration note (13 October 2026; informative, no change to the 14-layer model)**

Recent Stage 6.3 and Stage 7 work changes the *implementation status*, not the five-class taxonomy:

1. **Entity identity is not claim identity.** Accepted `GRV_8ddd56e9016bff34` and canonical `CID_ENT_*`/`CID_EVE_*` clusters represent versioned mention identity; they do not create `EQUIVALENT` proposition groups. In the intended Relation axis, claim-to-claim semantic links must be separately evidenced and, where appropriate, directional (`REFINES`, `UPDATES`, `CONTRADICTS`, `OVERLAPS`, etc.). This is planned for WP2/WP3, not already implemented by the identity graph.
2. **ASPECT provenance is per-assertion, per-edge and per-interpretation.** The experimental `SAS_*` + `CIN_*` separation demonstrates why an exact quotation supports the existence of source text but not necessarily the claim's entailment or independent verification. Source span, interpreter verdict and verification status must not collapse into a single `verified` flag.
3. **Source independence is not a magnitude or confidence proxy.** WP0 records source-origin uncertainty; WP4 must distinguish several articles reporting the same upstream claim from genuinely independent testimony. Multiple citations cannot be automatically counted as independent corroboration.
4. **View is a projection, not a synthesis.** Global Views V6 label claim attribution as `DIRECT` / `RELATED` / `UNRESOLVED` relative to a pinned graph. They are not the future UI layer definitions and not yet multi-source proposition packets.
5. **Status boundary.** Spatial/temporal/graph indexing, the 14-layer UI, normalized production storage and a fully automated 7-stage ingestion/publication path remain target contracts unless separately established by implementation evidence. Do not treat the SQLite identity research database as the final `ENTITY_STORAGE`/PostGIS production schema.

No layer was added, removed or renumbered by this annotation.


### Stage 7 WP0/WP1 freeze-integrity status update (13 October 2026; informative)

Corrective patch v3 closes the earlier WP1 missing-manifest trust-anchor defect with a separately retained study-local `audit/FROZEN_DB_PIN.json`, fail-closed verification, and both v1 and v2 logical digests alongside the frozen DB byte SHA. WP1 remains `WP1_HANDOFF_FROZEN`, WP0 remains `WP0_READY_WITH_PROVISIONAL_LABELS`; overall `READY_FOR_WP2_WITH_EVALUATION_LIMITATIONS`. No Stage 6.3 identity rule, 14-layer / 10-template ontology, or full production schema is changed by this audit update. WP2 reconciliation, WP3 proposition assembly, WP4 source independence, WP5 compiler adaptation and WP6 multi-source validation remain future work.

### Operational projection boundary (16 Oct 2026; proposed, ontology unchanged)

The source-claim/evidence ledger, identity snapshots, proposition graph and article versions are **not new Layers**. They are versioned operational records that may be projected into the existing AXIS/VIEW/ASPECT/DERIVED/ATTACHMENT distinctions only after validated semantic admission and transactional commit. In particular, a VIEW is a projection, not a new authoritative storage layer; `DERIVED` must remain reproducible; source-spans and exact quotes remain ATTACHMENT/evidence-linked; provenance, temporal validity, polarity, modality and verification remain separate ASPECT fields. Do not silently infer that 14 target layers are implemented in current tables. See `WORKFLOW_RUNTIME_CONTRACTS.md` and `OPERATIONAL_ARCHITECTURE.md`.
