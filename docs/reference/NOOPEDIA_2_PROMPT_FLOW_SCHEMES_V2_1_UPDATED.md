# Status (16 October 2026)

**12 December 2026 editorial note.** Use the [shared language](../ATOM_SPECIFICATION.md) to review new atom examples. Each template can suggest different questions and editor controls. The historical instruction to use a template-specific strict schema concerns the workflow described below. It does not create per-template variants of the five knowledge forms.

**Current design clarification — 9 December 2026.** The diagrams below describe historical target orchestration. For the current design use a common knowledge-atom grammar, not a template-specific allowlist, and separate a justified empty result from a failed candidate. Code retains invalid RAW and validates deterministic values/references before commit; it does not decide truth. Template/type atoms feed research, editor and default display projections. [Current input boundary](../KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#atomic-input-and-typed-references); [prototype evidence](../research/atomic-input-and-unit-objects-review-2026-12-09.md).

> The 16-October-2026 operational-integration status block formerly inlined in this document now lives in one shared file: `NOOPEDIA_2_OPERATIONAL_INTEGRATION_STATUS.md`. Current work status: `INTEGRATION_STATUS_2026-10-18.md`. The specification text below is unchanged.


# NOOPEDIA 2.0 — Prompt Flow Schemes (v2.1)

**Status:** reader aid for the **target** Content Pipeline v2.1; research-status update 13 October 2026. The specification remains authoritative for Stage 0–6 behavior, while the Stage 6.3 / Stage 7 research state is summarized in SCHEME 10 below. A diagram is not evidence of deployed integration. Section references (§) point into that document.

**The one rule that explains every diagram below:** *LLMs interpret; code validates and commits* (§0.1). A prompt never emits character offsets, dictionary IDs, verification status, publication status or database writes — code owns all of those. Prompts only propose: strategies, claims with quote evidence, identity matches, audit verdicts, merge decisions.

---

**Reading the single-template arrows:** “ONE document-level strategy” and “template-specific strict schema” describe orchestration/envelope constraints, not a restriction to knowledge about the article's main subject. Secondary-referent assertions must retain evidence and an explicit route or hold; the arrows do not imply multi-template durable admission is already implemented. See [Workflow §3.1](ARTICLE_FACT_ARTICLE_WORKFLOW_RU.md#31-topic-independent-atomization--normative-principle) and [Content Pipeline §4.1.1](NOOPEDIA_2_CONTENT_PIPELINE_V2_1_UPDATED.md#411-topic-independent-extraction-and-routing).

## SCHEME 1 — The 7 stages at a glance (who is code, who is a prompt)

```
SOURCE TEXT
    │
    ▼
┌────────────────────────────────────────────────────────────────────┐
│ STAGE 0 · PRE-PROCESS                        [code only — NO LLM]  │ §2
│ license/registration gate → normalize once (versioned fn)          │
│ → segment IDs → NLP hints (NER/time/geo, fallible)                 │
│ → chunk map (>12k tok ⇒ 4–8k chunks, ~10% overlap)                 │
│ → subject candidate retrieval                                      │
└────────────────────────────────────────────────────────────────────┘
    │  pinned snapshot + segments + chunks + hints + candidates
    ▼
┌──────────────────────────────────────────────────┐
│ STAGE 1 · STRATEGIST  ── PROMPT 1                │ §3
│ ONE document-level strategy (locked, versioned)  │
│ long docs: section map → bounded section         │
│ analyses → reconciliation (advisory only)        │
└──────────────────────────────────────────────────┘
    │  LOCKED STRATEGY: identity, template, taxonomy,
    │  narrative landscape, section plan
    ▼
┌──────────────────────────────────────────────────┐
│ STAGE 2 · EXTRACTOR   ── PROMPT 2                │ §4
│ one call PER CHUNK (parallel), template-specific │
│ strict schema compiled by code before the call   │
└──────────────────────────────────────────────────┘
    │  staged claims + edges + narratives (quote evidence only)
    ▼
   [code] aggregate chunks → dedup → DETERMINISTIC ANCHORING §2.2
          (exact match → prefix/suffix disambiguation → bounded repair;
           failures → rejected-claim ledger with reason codes)
    │  evidence anchored to [start, end) offsets by code
    ▼
┌──────────────────────────────────────────────────┐
│ STAGE 3 · RESOLVER                               │ §5
│ code retrieval + scoring bands;                  │
│ PROMPT R only for the ambiguous middle band      │
└──────────────────────────────────────────────────┘
    │  resolution proposals (which entity / new entity)
    ▼
┌────────────────────────────────────────────────────────────────────┐
│ STAGE 4 · VALIDATION & PUBLICATION GATE                            │ §6
│   Loop 1 · deterministic checks            [code — every mode]     │
│   Loop 2 · semantic audit ── PROMPT 3 CRITIC [Standard/Deep only]  │
│   Loop 3 · DB comparison packet            [code — every mode]     │
└────────────────────────────────────────────────────────────────────┘
    │  validated claims + comparison packet
    ▼
┌──────────────────────────────────────────────────┐
│ STAGE 5 · MERGER & TRANSACTIONAL COMMIT          │ §7
│ code merge plan → optimistic-concurrency commit  │
│ PROMPT 4 MERGER only for unresolved semantic     │
│ comparisons (Standard/Deep; Cheap → escalation)  │
└──────────────────────────────────────────────────┘
    │  committed master version v → v+1, lineage, outbox
    ▼
┌──────────────────────────────────────────────────┐
│ STAGE 6 · PROJECTION, BADGES, QUEUES   [NO LLM]  │ §8
│ hot storage, JIT articles, search indexes,       │
│ badges, stub-crawl queues, metrics               │
└──────────────────────────────────────────────────┘
    │
    ▼
PUBLISHED KNOWLEDGE (facts + attributed narratives + source spans)
```

---

## SCHEME 2 — The five prompts as data-flow nodes

Each box: what goes IN (left), what the prompt is allowed to produce (right), and what it must NEVER do (below).

```
                        ══════════════ PROMPT 1 · STRATEGIST ══════════════ §3
 pinned source +        ┌─────────────────────────────┐   identity_proposal
 segment IDs            │  "Knowledge Architect"      │   ontology_proposal (1 template,
 NLP hints (advisory) ──▶│  1 call per document        │──▶  Real/Fictional, ≤2 facets)
 retrieved candidates    │  (large model)              │   taxonomy_proposal (1+≤3 paths)
 registry + taxonomy     │                             │   narrative_landscape
 job constraints         └─────────────────────────────┘   section_plan, split_proposals,
                                                          warnings
                        ✖ offsets ✖ IDs ✖ verification ✖ user-facing prose


 LOCKED strategy +      ══════════════ PROMPT 2 · EXTRACTOR ═══════════════ §4
 strategy revision      ┌─────────────────────────────┐   template_data (5 keys,
 chunk + segment IDs ──▶│  "Extraction engine"        │──▶  null = nothing extracted)
 template registry      │  1 call per chunk           │   graph_edges
 compiled strict schema │  (cheap model)              │   unmapped_claims
                        └─────────────────────────────┘   strategy_issues
                        ✖ offsets ✖ IDs ✖ header rewrite ✖ invent relations
                        ✖ extract from prior knowledge


 candidates + scores +  ══════════════ PROMPT R · RESOLVER ═══════════════ §5.2
 claim summary          ┌─────────────────────────────┐   match_status
 quote evidence ───────▶│  identity adjudicator       │──▶ chosen_candidate_id (or null)
 master snapshot        │  only the middle band       │   reasoning, coreference_links
 (Standard/Deep only)   │  (cheap model)              │   new_alias_proposals
                        └─────────────────────────────┘
                        ✖ invent candidate IDs ✖ merge anything itself
                        (code re-verifies every link)


 locked strategy +      ══════════════ PROMPT 3 · CRITIC ═════════════════ §6.2
 source text (chunks)   ┌─────────────────────────────┐   PASS  → proceed
 anchored claims ──────▶│  semantic auditor           │──▶ FLAG → bounded repair,
 edges, narratives      │  "does the quote ENTAIL     │   then re-validate
 resolution decisions   │   the claim?"               │   REROUTE → wrong template/
 (Standard/Deep;        │  (larger reasoning model)   │   identity ⇒ NEW strategy
  Cheap: sampled only)  └─────────────────────────────┘   revision, dependents void
                        ✖ repair facts itself ✖ change live entity types


 comparison packet      ══════════════ PROMPT 4 · MERGER ════════════════ §7.1
 (POTENTIAL_CONFLICT /  ┌─────────────────────────────┐   per item:
  SCOPE_UNCERTAIN) ────▶│  semantic tie-breaker       │──▶ match_status + merge_action:
 existing master claims │  1 call per unresolved      │   UPDATE_EXISTING /
 + evidence + validity  │  batch (larger model)       │   KEEP_BOTH / MARK_DISPUTED /
 (Standard/Deep only)   └─────────────────────────────┘   REJECT_INCOMING
                        ✖ create entity IDs ✖ delete claims ✖ write to DB
                        (code applies the decision in one versioned transaction)
```

---

## SCHEME 3 — Sequence view: one job end-to-end (swimlanes)

```
 CODE (orchestrator)          LLM PROMPTS               CODE (validators/DB)
 ───────────────────          ───────────               ─────────────────────
      │
 Stage 0: gate, normalize,
 segment, chunk, retrieve
      │
      ├──── source+segments ────▶ PROMPT 1
      │                           │ strategy proposal
      │◀──────────────────────────┘
      │ lock strategy (versioned)
      │
      │        ┌──── chunk 1 ────▶ PROMPT 2 ──┐
      │        ├──── chunk 2 ────▶ PROMPT 2 ──┤ staged claims
      │        └──── chunk N ────▶ PROMPT 2 ──┘ (parallel)
      │◀─────────────────────────────────────┘
      │ aggregate + dedup
      ├─────────────────────────────────────▶ anchoring: exact match,
      │                                       offsets, repair pass,
      │                                       rejected-claim ledger
      │
 Stage 3: retrieve candidates, score bands
      │   ┌── only middle band ──▶ PROMPT R ──┐ (Standard/Deep)
      │◀──┘   match/no-match decisions        │
      ├─────────────────────────────────────▶ re-verify every link (code)
      │
 Stage 4: ┌────────────────────────────────▶ Loop 1: deterministic checks
      │   │                                    (every mode, every claim)
      │   └── validated subset ──▶ PROMPT 3 ──┐
      │◀──────────────────────────────────────┘ PASS / FLAG / REROUTE
      │        (REROUTE ⇒ back to Stage 1 with new strategy revision)
      ├─────────────────────────────────────▶ Loop 3: compare vs master
      │                                       snapshot → comparison packet
      │
 Stage 5: ┌── unresolved comparisons ─▶ PROMPT 4 ──┐ (Standard/Deep)
      │◀──┘  merge decisions                       │
      ├─────────────────────────────────────▶ non-destructive merge plan → CAS commit
      │                                       v→v+1, lineage, outbox
      │
 Stage 6: projection, badges, queues (no LLM anywhere)
```

---

## SCHEME 4 — Stage 4 gate: the three loops in detail

```
              staged claims (anchored, resolved)
                          │
                          ▼
        ┌─────────────────────────────────────┐
        │ LOOP 1 · code · EVERY mode          │ §6.1
        │ evidence nonempty + exact anchor;   │
        │ registry/type/date/range checks;    │
        │ narrative + causal attribution;     │
        │ temporal consistency; graph rules   │
        └─────────────────────────────────────┘
              │ pass                    │ fail
              ▼                         ▼
   mode?                     rejected-claim ledger
   ┌───┴────────────┐        (reason codes; bounded repair §6.4)
   │                │
 CHEAP          STANDARD / DEEP
   │                │
   │                ▼
   │      ┌──────────────────────────────┐
   │      │ LOOP 2 · PROMPT 3 CRITIC     │ §6.2
   │      │ quote must ENTAIL the claim  │
   │      └──────────────────────────────┘
   │          │        │          │
   │        PASS     FLAG      REROUTE
   │          │        │          │
   │          │        ▼          ▼
   │          │   bounded     new STRATEGY revision:
   │          │   repair →    back to Stage 1;
   │          │   re-validate extraction/resolution/
   │          │   (bounded    merge proposals for the
   │          │   retries)    old revision are VOID
   │          │        │
   ▼          ▼        ▼
 ┌─────────────────────────────────────────┐
 │ LOOP 3 · code · EVERY mode              │ §6.3
 │ compare vs versioned master snapshot:   │
 │  NO_CHANGE → attestation/no-op          │
 │  NEW_INFORMATION → stage for merge      │
 │  POTENTIAL_CONFLICT / SCOPE_UNCERTAIN   │
 │      → Prompt 4 batch or human review;  │
 │      pending dispute recorded           │
 └─────────────────────────────────────────┘
              │
              ▼
        Stage 5 (merge)

CHEAP-mode caveat §6.5: claims skipping Loop 2 stay QUARANTINED —
no default views, no JIT articles, no default lenses, no training exports.
```

---

## SCHEME 5 — Stage 3 resolution: the three bands

```
 code scores retrieved candidates against the staged subject
                          │
        ┌─────────────────┼──────────────────────┐
        ▼                 ▼                      ▼
  score ≥ upper     lower < score < upper    score ≤ lower
  AUTOLINK band     MIDDLE BAND              with retrieval coverage
        │                 │                      │
        ▼                 ▼                      ▼
  auto-link to      ┌───────────────┐      NEW_ENTITY_PROPOSED
  existing entity   │ CHEAP: queue  │      (empty result is NEVER
  (same rules in    │ STD/DEEP:     │      proof of nonexistence —
    all modes)      │ PROMPT R      │      §0.6)
                    └───────────────┘            │
                          │                      │
                    match │ no match             │
                          ▼                      ▼
                    RESOLVED_EXISTING      needs_review /
                    (code re-verifies)     new entity at commit
```

---

## SCHEME 6 — Cost modes: which prompts fire when (§9.3)

```
 STAGE / PROMPT            CHEAP              STANDARD            DEEP
 ────────────────────────  ─────────────────  ──────────────────  ──────────────────
 0 pre-process (code)      ✔                  ✔                   ✔
 1 PROMPT 1 Strategist     ✔ (1 per doc)      ✔                   ✔
 2 PROMPT 2 Extractor      ✔ (per chunk)      ✔                   ✔
 3 PROMPT R Resolver       ✖ (queue/review)   ✔ middle band only  ✔ middle band only
 4 Loop 1 (code)           ✔                  ✔                   ✔
 4 PROMPT 3 Critic         sampled only       ✔ full              ✔ full
 4 Loop 3 (code)           ✔                  ✔                   ✔
 5 PROMPT 4 Merger         ✖ (hold for        ✔ unresolved        ✔ unresolved
                             escalation)        comparisons only    comparisons only
 6 projection (code)       staged/quarantined ✔ publish           ✔ publish

 Key: Cheap saves compute by DEFERRING uncertain work — never by
 publishing weaker evidence (§0.7). Same publication floor for all modes.
```

---

## SCHEME 7 — Feedback & repair loops (where the flow goes BACKWARD)

```
 ┌─ bounded repair (anchoring) ───────────────────────────────┐
 │ quote fails exact match → fuzzy DIAGNOSTIC only → repaired │
 │ quote must re-pass exact anchoring + semantic support §2.2 │
 └────────────────────────────────────────────────────────────┘

 ┌─ bounded repair (validation) ──────────────────────────────┐
 │ Critic FLAG → repair → re-validate; bounded retries §9.2   │
 └────────────────────────────────────────────────────────────┘

 ┌─ REROUTE (the big reset) ──────────────────────────────────┐
 │ Critic finds wrong template/identity:                      │
 │   NEW strategy revision → extraction/resolution/merge      │
 │   proposals of the old revision are INVALIDATED            │
 │   (never retypes a live entity automatically) §3           │
 └────────────────────────────────────────────────────────────┘

 ┌─ strategy_issues (Extractor → Strategist, upward) ─────────┐
 │ a chunk contradicts the locked strategy → issue reported;  │
 │ the chunk does NOT overwrite the header §2.1               │
 └────────────────────────────────────────────────────────────┘

 ┌─ CAS conflict at commit ───────────────────────────────────┐
 │ master_version changed mid-job → reload, rebuild           │
 │ comparisons, re-run semantic decisions IF their compared   │
 │ claims changed; never replay a stale patch §7.3            │
 └────────────────────────────────────────────────────────────┘
```

---

## SCHEME 8 — Journey of one fact (artifact transformation view)

```
 "was born on 15 August 1769 in Ajaccio"          ← raw source text
        │  Stage 0: normalize once, assign segment p17
        ▼
 { quote: "was born on 15 August 1769 in Ajaccio",
   segment_id: "p17", prefix: null, suffix: null } ← PROMPT 2 evidence ref
        │  code anchoring: exact match in p17
        ▼
 { source_ref, source_revision, normalized_hash,
   start: 1842, end: 1881, quote, anchor_method }  ← stored anchor (code)
        │  wrapped into a claim: attribute birth_date,
        │  confidence, disputed_in_source, validity (EDTF)
        ▼
 staged claim ──▶ Stage 3: entity linked (or NEW) ──▶ Stage 4:
 Loop 1 schema+rules ✔ → Loop 2 entailment ✔ → Loop 3 NEW_INFORMATION
        │
        ▼  Stage 5: non-destructive merge plan → CAS commit
 PUBLISHED FACT: value + source_span + provenance + lineage
        │
        ▼  Stage 6: hover prose rendered DETERMINISTICALLY from
           stored claims (§3) — no generative summary in the pipeline
```

---

## SCHEME 9 — One-line cheat sheet

```
 PROMPT 1  WHO/WHAT is this document?   → locked strategy      (1×/doc,   large)
 PROMPT 2  WHAT does the text say?      → claims + quotes      (1×/chunk, cheap)
 PROMPT R  IS this the same entity?     → match proposal       (mid-band, cheap)
 PROMPT 3  DOES the quote prove it?     → PASS/FLAG/REROUTE    (per batch, large)
 PROMPT 4  HOW do these claims relate? → safe merge proposal  (conflicts, large)
 Loop 3    (code) WHAT changed vs DB?   → comparison packet    (every mode)
 ─────────  everything else — offsets, IDs, commits, indexes,
             badges, queues — is CODE. Prompts propose; code disposes.
```

---

*Derived from "NOOPEDIA 2.0 — Content Pipeline v2.1" (30 Sep 2026). Cross-checks: Layer Model & Template System define the structure the prompts target; Threat Model & Source & Licensing Policy gate what enters Stage 0.*


---

## SCHEME 10 — Research artifact lineage versus planned Stage 7 synthesis (13 October 2026)

This scheme is an **implementation-status overlay**, not Stage 7 added to the seven *production* stages. Solid arrows are implemented data reuse; dashed arrows mean planned bridge/work.

```mermaid
flowchart TB
    S["Frozen source corpus / versioned text"]
    S --> F["factory v5.13: C1 → eligibility → P3 IR"]
    S --> G["GCL: normalized text + 427 SAS / CIN"]
    G --> I["eent Stage 6.3: identity proofs + GRV_8ddd56e9016bff34"]
    I --> V["Global Views V6: DIRECT / RELATED / UNRESOLVED"]
    V --> W["Stage 7 WP0 evaluation + WP1 pinned read-only handoff"]
    W -. "WP2 claim relation reconciliation (planned)" .-> R["Claim relation links"]
    R -. "WP3 propositions + WP4 source independence (planned)" .-> P["Evidence-safe proposition packets"]
    F --> C["Existing single-document KNOWLEDGE_ENVELOPE_V1 compiler"]
    P -. "WP5 adapter (planned; no implicit ID join)" .-> C
    C --> A["Cited articles + fidelity evaluation"]
    W --> X["WP1: trusted pin + byte/v1/v2 digest verification (v3)"]
```

**Verified research facts:** Stage 6.3 accepted graph has 17 current clusters and 897 pinned decisions. Corrective patch v3 preserves the 25-pair population, 15 calibration / 10 held-out (2 pending adjudication), 23 non-gold references, 4 synthetic fixtures, 6 DB-structural controls, and DB byte hash `5bca2165…`; it adds the independently retained study-local pin, logical v1/v2 checks, and fixes repeat-refreeze versioning.

**Boundary caution:** the missing-manifest self-pinning defect from v2 is closed in v3; pin, manifest, on-disk hash, 35 file hashes and v1/v2 digests agree in the uploaded archive. The local agent reports 72/72 tests in the full repository; the standalone archive produced 60 passes with 12 external-dependency failures. This is a verified research handoff, not a claim of signed tamper-proof storage or complete production synthesis.

The target Content Pipeline still has **seven production stages (0–6)** and **five prompt roles (1, 2, R, 3, 4)**. WP0–WP6 are a *separate cross-document research roadmap*, not new prompt stages in this flow.

## SCHEME 11 — Operational production workflow after accepted Stage 7 (proposed; 16 October 2026)

```mermaid
flowchart TB
    I[Submit source URL/file + license + metadata] --> S0[Stage 0: immutable snapshot + normalize + chunk]
    S0 --> S1[Stage 1: versioned strategy]
    S1 --> S2[Stage 2: extract quote-backed claims / P3 + GCL]
    S2 --> S3[Stage 3: proof-aware identity resolution]
    S3 --> R[Stage 7 research components reused at runtime: WP2 relations → WP3 propositions → WP4 origin]
    R --> B[WP5 bridge → existing article compiler]
    B --> V[WP5 structural admission + WP6 semantic/roundtrip review]
    V --> D{All applicable gates pass?}
    D -- No --> Q[HOLD / REVIEW / REPAIR with bounded retries]
    D -- Yes --> M[Stage 5: CAS transactional merge/commit]
    M --> P[Stage 6: projections/indexes/article version]
    P --> E[Monitor provenance & re-ingest updates]
    E --> S0
```

**Important:** this is a target interop design, not a currently executable diagram. Source-only pilot can avoid cross-document merge and commit by producing a `DRAFT_REVIEWABLE` article; it cannot claim independence. Re-ingest appends source versions instead of overwriting history. `WORKFLOW_RUNTIME_CONTRACTS.md` specifies concrete job envelopes and state transitions.
