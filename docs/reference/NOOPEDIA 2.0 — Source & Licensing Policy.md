# NOOPEDIA 2.0 — SOURCE & LICENSING POLICY
**Version 1.1 — governing document. Binding for the Content Pipeline, the Media layer, contributor terms, and B2B distribution.**
**v1.1 change: project decision — Wikipedia is the PRIMARY content source; generated articles are openly downloadable (CC BY-SA); the structured layer is commercial. Wikidata retained as auxiliary CC0 backbone.**

---

## 1. PURPOSE

NOOSPHERE ingests external texts and data at planetary scale. Without an explicit source policy, the project faces three fatal risks: (a) copyright/database-rights litigation, (b) community backlash over license violations, (c) contamination of the knowledge graph with legally unusable or untrusted data. This document defines **what may enter the system, under what conditions, with what attribution, and what may leave it.**

## 2. CORE LEGAL PRINCIPLES

1. **Facts are free; expression is licensed.** Dates, coordinates, quantities, and relationships are not copyrightable (Feist v. Rural, US; equivalents elsewhere). What is protected: the *text* expressing them, the *creative selection/arrangement* of a compilation, and — in the EU — the *database itself* (sui generis right, Directive 96/9/EC).
2. **Extraction ≠ republication.** Our pipeline decomposes source texts into atomic facts. Atomic facts are clean — the **structured layer (fact graph, provenance, spans, confidence) may remain proprietary and commercial**. Any *text we render* (summaries, JIT articles, narrative layers) is a derivative work of its source expression and inherits its license — which matches the project decision to publish generated articles openly under CC BY-SA anyway (§9).
3. **License terms beat wishes.** Terms of Service and licenses of each source override our preferences. Where a source's terms prohibit bulk use, the source is blacklisted regardless of its informational value.
4. **Provenance is architecture, not paperwork.** Every fact in NOOPEDIA already carries `source_ref` (Pipeline v2) — this policy makes that field legally mandatory, not optional.

## 3. SOURCE TIERS

Every source is registered in the **Source Registry** (machine-readable, part of the master YAML schema) with: `source_id`, `license`, `usage_class`, `attribution_template`, `trust_weight`, `jurisdiction_flags`.

| Tier | Class | Examples | What we may do | Obligations |
|---|---|---|---|---|
| **T0** | CC0 / Public Domain structured data | **Wikidata**, GeoNames, PubChem, national open-data portals | Full import: facts, identifiers, multilingual labels, links | None legally; attribution kept as trust metadata |
| **T1** | CC BY / CC BY-SA texts | **Wikipedia (PRIMARY source)**, CC-licensed encyclopedias | Full extraction substrate: facts + narrative layers; derived articles published openly under ShareAlike | Attribution block on every derived text + license inheritance (see §6); use official dumps only (§4.5) |
| **T2** | Open GLAM & archives | Europeana, museum APIs, library scans (rights-cleared) | Facts + media per item-level license | Item-level license metadata; some items are NC-only |
| **T3** | Copyrighted sources (books, news, papers) | Britannica, monographs, news archives | **Fact extraction only** (facts aren't protected); no verbatim text beyond short quotation; no storage of full text | None for facts; strict no-text-reuse rule |
| **T4** | User-contributed content | Editor submissions, field data, oral history | Governed by our Contributor Terms (§8) | Contributors grant defined licenses |
| **T5** | Licensed proprietary data | Commercial GIS, paid archives | Per contract; kept in a segregated namespace with `restricted` visibility | Contract terms; never mixed into open dumps |
| **TX** | Prohibited | Pirated corpora, ToS-violating scrapes, leaked data, personal-data dumps | **Never ingested.** Registry blacklist | Immediate purge + Lineage note if discovered |

**Ingestion gate (pipeline rule):** Stage 0 rejects any job whose `source_ref` is absent from the Source Registry or blacklisted. Unregistered sources go to a review queue — no exceptions, including "just this one test."

## 4. THE WIKIPEDIA-PRIMARY STRATEGY (project decision, v1.1)

### 4.1 Decision

**Wikipedia text is the primary content source for NOOSPHERE.** The 7-stage pipeline ingests Wikipedia articles as its main extraction substrate: hard facts, narrative layers, MPOV landscape, and graph edges all derive primarily from Wikipedia text. Generated articles are published openly (CC BY-SA, §9) — which makes the ShareAlike obligation not a constraint but a feature: the license Wikipedia forces on us is exactly the license we would choose.

### 4.2 Why this is legally workable

1. **Facts extracted → our structured layer:** facts are not copyrightable; the fact graph, provenance metadata, confidence scores, and span indices are our own compilation and may be commercial. CC BY-SA does not attach to extracted facts.
2. **Texts we generate → derivative expression:** generated articles derived from Wikipedia expression are published under **CC BY-SA 4.0** with per-article attribution (§6). Since article openness is a project goal, ShareAlike compliance and product strategy coincide.
3. **EU sui generis risk assessment:** Wikimedia Foundation is US-based; EU database right exposure is assessed as low. Extraction is performed by *reading* article text (LLM pipeline) rather than bulk-copying a protected database's structure. Residual risk documented; reviewed annually (§12).

### 4.3 The Wikidata backbone (auxiliary, retained)

Wikidata remains in the architecture as a **free engineering accelerator** — not as a content source, but as infrastructure:

- **QID bridge:** Wikidata QIDs stored as external identifiers on our entities → strongest deduplication signal for Resolver Stage 3, interlinking with the linked-open-data cloud.
- **Multilingual labels for free:** CC0 labels seed the `name_original` Locale matrix in dozens of languages before any LLM runs.
- **Import is deterministic code** (no LLM cost): identifiers, labels, coordinates (P625), core dates, external IDs (VIAF, GND, GeoNames).
- Unreferenced Wikidata statements enter at Confidence `unverified`; our primary facts still come from Wikipedia text with span citations.

This does not contradict the Wikipedia-primary decision: Wikidata is part of the same Wikimedia ecosystem and serves the graph's skeleton; Wikipedia text supplies the flesh.

### 4.4 Ingestion phases (Wikipedia)

1. **Beachhead vertical** (to be selected): one domain fully decomposed — quality benchmark.
2. **Language editions priority queue:** en → ru → fr → de → ... per audience strategy; cross-language entity linking via Wikidata QIDs.
3. **Full sweep in Cheap mode** (Pipeline §9.3): Stages 0–3 + Loop 1 only; Standard/Deep modes for contested and high-impact entities.
4. **Freshness loop:** Wikipedia change-stream (RecentChanges feed) → re-ingestion queue; article-level `source_revision` pinned in Lineage so every fact traces to the exact Wikipedia revision it came from.

### 4.5 Technical etiquette (ToS compliance)

- Bulk ingestion **only from official dumps** (dumps.wikimedia.org) — never API scraping at scale.
- Live freshness via the official event streams, within published rate limits.
- User-Agent identification per Wikimedia policy.

### 4.6 The "not a mirror" requirement (product + legal hygiene)

Generated articles must carry visible added value beyond the source text: structured fact cards, narrative lenses, 4D placement, span-citations to sources. This is both the product's reason to exist and the strongest evidence that articles are transformative derivatives rather than re-hosted content. An article that merely paraphrases Wikipedia text is a policy violation flagged at Critic Loop 2 (`mpov_fidelity` / value-add check).

## 5. EU DATABASE RIGHT & TDM — SPECIFIC RULES

- **Sui generis:** we avoid "extraction of a substantial part" of any protected database *as a database*. Our defense-in-depth: prefer CC0 dumps (Wikidata grants this right explicitly), extract facts via LLM-reading of texts rather than bulk field-copying from protected databases, and document extraction ratios per source.
- **Text & Data Mining (EU DSM 2019/790):** TDM exceptions assist research, but rights-holders may opt out for commercial TDM (Art. 4). The Source Registry records `tdm_optout` flags; flagged sources are TX for commercial pipeline runs.
- **US:** fair use covers transformative fact extraction; we still apply the same Registry discipline globally (single standard, lowest-risk common denominator).

## 6. ATTRIBUTION ARCHITECTURE

Attribution is implemented at three levels:

1. **Fact level:** every fact carries `source_ref` (Registry ID) + `source_span` (already in Pipeline v2). This is provenance; it doubles as legal traceability.
2. **License metadata level:** every fact and media item stores `license_id`. Facts extracted from T3 sources get `license_id: fact-no-copyright`. Texts we *render* inherit the strictest source license in their fact set.
3. **Page level:** every generated article and entity page carries an auto-generated attribution footer:
   > *"This article is derived from the Wikipedia article "X" (contributors), licensed CC BY-SA 4.0, source revision: R. Structured decomposition, narrative lenses, and 4D data: NOOPEDIA. Media: see per-item licenses. This article is licensed CC BY-SA 4.0."*
   The footer is assembled by code from `license_id` and `source_ref`/`source_revision` values — never handwritten, never forgotten. Attribution must survive into the downloadable article dumps (each dump record embeds the same attribution block; a top-level NOTICE file lists source editions).

**ShareAlike inheritance rule:** any NOOPEDIA-generated *article* that derives from Wikipedia expression is published under **CC BY-SA 4.0** with attribution — by legal obligation and by project decision (§9). The underlying structured facts remain a separate proprietary compilation (facts are not copyrightable). The separation is possible precisely because our architecture separates facts from text — this is a legal dividend of the Fact/Narrative split.

## 7. MEDIA POLICY (Layer 14)

- Primary source: Wikimedia Commons and T2 GLAM APIs, **per-item** license capture at ingestion (author, license, source URL).
- No media without complete license metadata enters storage — enforced at Stage 6.
- NC-licensed media (museums often require) are flagged `noncommercial` and excluded from commercial API responses.
- Hosting vs. hotlinking: hotlink where terms allow (saves storage); host only public-domain/CC0 derivatives we transform (thumbnails, 3D optimizations).
- **Takedown:** DMCA-equivalent procedure — public form, 72h SLA, removal + Lineage note + hash-blocklist to prevent re-ingestion.

## 8. CONTRIBUTOR TERMS (T4)

- **Facts contributed** → dedicated to **CC0** (like Wikidata: maximal reuse, and it keeps our B2B data product sellable).
- **Narrative texts contributed** (interpretations, descriptions) → **CC BY-SA 4.0**, author attributed in Lineage.
- Contributors warrant they have rights to submitted material; repeat violators lose roles (Stewardship enforcement).
- Signed via lightweight click-through (DCO-style), stored with editor account; no heavy CLA.

## 9. OUTBOUND LICENSING & THE MONETIZATION RESOLUTION (project decision, v1.1)

**Project decision:** the **generated articles are openly downloadable**; the **structured layer** (fact graph, provenance, spans, confidence, MPOV weights, temporal indices) is the commercial asset.

| Product | License | Price |
|---|---|---|
| **Generated article dumps** (periodic snapshots, all languages) | **CC BY-SA 4.0** (ShareAlike inheritance, §6) | Free, open download |
| **Narrative layer texts** | CC BY-SA 4.0 | Free (inside article dumps) |
| **Public article API** (rate-limited, rendered articles + attribution) | CC BY-SA 4.0 | Free tier |
| **Structured Knowledge API** (facts, graph edges, provenance, span-citations, confidence, MPOV weights, EDTF timelines — SLA, high volume) | Commercial license | Paid |
| **AI-training datasets** (curated structured snapshots: facts + provenance + confidence, deduplicated) | Commercial license | Paid |
| **Bulk fact dumps** | Not published (commercial asset) | — |

Principles:
1. **Open articles, closed structure.** What a reader sees is free forever; what a machine trains on is licensed. The article is the advertisement; the graph is the product.
2. **Legal basis:** ShareAlike binds the *expression* (articles), not the extracted *facts* (structure). This split is lawful (§2, §4.2) and stated publicly before launch.
3. **Community honesty:** contributor terms (§8) disclose the split upfront: articles open to all, structured layer commercial. Contributors' own narrative texts remain CC BY-SA (they can reuse their work anywhere); contributed facts are dedicated CC0 so the structured layer remains licensable.
4. **No retroactive monetization** (Reddit/StackOverflow precedent): the model is fixed in the public charter before the first external editor joins.

**Risk note (recorded):** openness of articles makes NOOPEDIA citable and linkable (SEO, goodwill, academic adoption) while competitors can reuse our articles — but cannot reuse the structure that makes them. The moat is the graph, not the text.

## 10. SENSITIVE & RESTRICTED CONTENT

- **Living persons (BIO):** stricter rules — only facts attested in T0–T3 sources; no user-generated claims about private individuals; GDPR right-to-erasure procedure (fact-level deletion with Lineage tombstone; narrative layers about living persons held to `verified` confidence only).
- **Military/strategic sites:** coordinates marked `restricted` where disclosure is illegal in an operating jurisdiction (Visibility layer, Layer 11); jurisdiction matrix maintained per operating country; we map publicly documented sites, never leaked/classified data (TX).
- **Contested territories:** Admin_History edges carry jurisdiction qualifiers; the map UI defaults to showing all claims (MPOV), not adjudicating them.

## 11. TRUST & SOURCE QUALITY

License is necessary, not sufficient. The Registry also holds `trust_weight` (0–1) per source, used by the Merger's confidence arbitration:

- Primary sources (treaty texts, measurement data) > secondary (encyclopedias) > tertiary (aggregators).
- A source's trust_weight is *revised by outcomes*: if facts from source X are repeatedly disputed-and-corrected, weight drops automatically (computed from Lineage survival stats).
- State-controlled media on contested topics: usable for *that state's narrative layer* (it is the authoritative statement of its own position), never for hard facts without independent attestation.

## 12. COMPLIANCE WORKFLOW

1. **Registry review board** (role: Archivist+Tribunal): approves new sources, sets tier and trust_weight.
2. **Quarterly license audit:** sample 1k facts per tier, verify `license_id` correctness.
3. **Violation response:** purge procedure with Lineage tombstones (deletion is itself auditable), downstream cache invalidation, dump regeneration note.
4. **Annual policy review:** this document is versioned in the master YAML like everything else (F10 rule).

## 13. OPEN QUESTIONS (flagged, not solved)

1. Jurisdiction of incorporation — determines which database-rights and data-protection regimes are primary. Decision needed before commercial API launch.
2. ~~Article license~~ **Resolved in v1.1:** generated articles = CC BY-SA 4.0 (ShareAlike inheritance + project openness decision).
3. AI-training opt-out metadata (`tdm_reservation` headers) for *our own* articles — moot for CC BY-SA articles (anyone may reuse under the license), but relevant for the commercial structured API (contractual TDM terms).
4. **Attribution granularity in dumps:** whether per-record attribution blocks (chosen default) satisfy "reasonable manner" attribution at dump scale, or whether a central NOTICE registry suffices — needs counsel sign-off before first public dump.
5. **Contributor-fact CC0 dedication vs. EU moral rights** — in jurisdictions where moral rights can't be waived, CC0 dedication has fallback wording; counsel review needed.

---

*This policy is part of the NOOPEDIA master schema set. Changes follow the F10 rule: edit the master YAML, regenerate dependent documents, version the change.*
