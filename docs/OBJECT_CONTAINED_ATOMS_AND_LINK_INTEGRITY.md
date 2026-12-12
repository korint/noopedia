# Noopedia — Object-Contained Atoms, Composite Addresses, and Link Integrity

**Storage design.** Object containment is the architectural model. The numeric addresses, reciprocal storage layout and repair procedures below are proposals, not a description of a deployed implementation. Use the [R2 specification](ATOM_SPECIFICATION.md) for packet syntax.

**Related:** [Atom Vector Relation Catalog](ATOM_VECTOR_RELATION_CATALOG.md) · [Comprehensive Atom Model](ATOM_MODEL_COMPREHENSIVE_DESIGN.md) · [Knowledge Molecules](KNOWLEDGE_MOLECULES_AND_COMPOSITION_MODEL.md) · [Knowledge Atoms](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md).

## 1. Architecture: the object is the physical storage unit

The design stores an object’s local atoms, links and technical data as one compressed JSON payload in a BLOB keyed by an integer object identifier. It requires no global table with one SQL row per atom. Names, classifications and other knowledge reside in atoms; materialized properties are derived views.

Logical atom and component addresses resolve within their declared scope. A stable local referent need not have a known global counterpart. Neither a display label, a classification nor physical placement establishes identity. The bounded SQLite experiment does not establish the deployed schema, codec, history mechanism or SPP adapter.

```text
Database object record                       Compressed JSON payload after decoding
┌────────────┬──────────────────┐           ┌────────────────────────────────────────┐
│ object_id  │ compressed_blob  │  decode   │ atomic knowledge (incl. class/name)    │
│ 100        │ ...              │ ────────> │ atom[1], atom[2], atom[3], ...         │
│ 200        │ ...              │           │ local and cross-object vectors         │
└────────────┴──────────────────┘           │ optional local metadata and revisions  │
                                           └────────────────────────────────────────┘
```

**[Identity and classification](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#atomic-object-identity-and-classification) · 9 December 2026.** The object header carries only technical identity (for example `id` and `lid`). Mandatory template and type atoms supply the selected classification for routing, such as `TECH / measurement_unit` for the degree Celsius. Names and aliases supply editor labels. `UNITS` projects admitted unit objects. Global registration, alias and type authority, source-local alignment and receipt pinning remain open.

### 1.1 Atom address

The proposed stable address is **`(object_id INT, atom_id INT)`**. Both values are integers; `atom_id` is unique *within the object that stores it*, not globally. `100:7` and `200:7` are different atoms. An address is not a statement of truth, topic importance, or semantic equivalence.

- **Storage object**: the object whose BLOB contains the atom.
- **Semantic subject**: the entity or event the claim is *about*. It need not be the storage object.
- **Object reference**: another object's identifier used as a semantic argument, without creating a second copy of an atom.
- **Cross-object atom address**: a reference to an explicitly identified atom in another object, e.g., `(200, 12)`.
- **Intrinsic molecular membership**: an optional grouping derived from exact references and eligible links, possibly across objects. Membership neither transfers storage ownership nor creates a duplicate assertion.
- **Article/task inclusion**: selection for presentation; not intrinsic membership or a semantic role.

#### Logical and physical addressing

The [reference table](ATOM_SPECIFICATION.md#4-references-and-history) specifies what an author can target. A short packet handle such as `a2` can designate a complete decision at a historical revision. Resolve it in the view supplied by the system. Keep separate the decision’s identity, its expressed version, the evidence version, and any physical revision that only repacks the same knowledge. During packet assembly two distinct revisions need two distinct handles. On disk, retain enough information to resolve the original target even after the current view changes.

`(object_id, local_atom_id)` names the object-contained storage locator in this design. EKE's logical `article_id` identifies an article context and `atom_id` an atom in the declared resolution scope; neither is assumed interchangeable with `object_id` or `local_atom_id`. A scoped crosswalk may map the logical atom anchor to a physical record, but article referent, assertion identity, storage container and subject or other participant roles remain independent. An internal anchor (e.g. experimental `inside_atom_id` plus typed path/use context) identifies a constituent or occurrence of the owning atom; reliable reuse also resolves owner, role, source/graph version and applicable authorization. Valid resolution is not evidence that the binding is true. This correspondence does not define a new canonical address, imply physical migration or change the current codec.

In the 12 December proposal, `{"part":["a1","v1"]}` selects a value binding in a pinned revision. The processor keeps its correspondence across edits. A local qualification on two such bindings requires both when that qualification is material to the read. Their shared participation creates no reciprocal vector. [Component identity](ATOM_SPECIFICATION.md) · [Qualification retrieval](ATOM_SCOPE_AND_QUALIFICATIONS.md)

The local ID is never reused after publication, rejection, correction, archival, or deletion. This prevents a historic link to `100:7` from silently acquiring a different meaning. The object ID must also never be reassigned. If object merge/move operations are introduced, old object addresses need stable redirect or archival resolution, not silent reassignment.

### 1.2 Design size and identity decisions

Two 32-bit integer components occupy eight bytes before serialization and record overhead. This permits links without a separate global `BIGINT` per atom or a 256-bit digest on every vector. Compact local IDs and a relation codebook may reduce storage further. Measure the complete compressed payload; the width of one field does not predict it.

An optional checksum of a **source version**, object snapshot, or canonical semantic payload may aid integrity or reproducibility. It does not replace `(object_id, atom_id)` and does not certify semantic equality. The existing content-addressed SPP IDs, where present, stay in their separate semantic/evidence layer; do not recast them as the object's physical atom ID.

### 1.3 The object is not the meaning of every contained claim

An Eiffel Tower object can hold an atom about its location at the Champ de Mars; the atom may contain `target_object_id: 200` as an argument. The Champ de Mars object does **not** need to copy the tower's height, date or location atoms. If an explicit vector points to a specific foreign atom, the remote object carries a corresponding reverse vector. These are cross-references, **not two independently asserted world facts**.

The storage object does not determine the subject of an event or a relationship with several participants. When a stable event object exists, its claims can be stored there; otherwise the ingestion rule for choosing a storage object still needs review. A later change to the *preferred subject* must not readdress a published atom by moving it silently between BLOBs.

**Research cross-reference (non-normative).** In the CR‑02/08 evidence audit (internal), equal local record keys in two document spaces did not identify a shared participant. A licensed join requires joint role values, a scoped identity decision and an export to the consumer; even a pinned proposition address or off-wire audit map does not substitute for those. Hiding limits external access to a role; `EXPRESSION_ONLY` limits use of an embedded proposition as a standalone assertion. Those are separate restrictions. This note adds no address, link kind or schema change.

**Literal availability is not physical co-storage (proposal).** The object BLOB remains the atom storage unit in this design. A read view may expose short permitted exact bytes directly by an in-object dictionary or verified detachable materialization. Long/reused payloads keep their existing addressable representation/BLOB, fetched for selected atoms in bounded batches. Fetch/cache keys are based on pinned version/selectors and policy, never a short hash alone; no cleartext inline copy may break retention withdrawal. See [storage comparison and width calculations](EXACT_SOURCE_EXPRESSIONS_AND_ASSEMBLY.md).

## 2. Three separate link planes

[EXP‑32 offline observation](RESEARCH_TESTS_AND_RESULTS.md#am002-exp32): a physical path may change from a nested expression to a reference target while the logical occurrence remains at its original slot. Keep both paths and their binding, not merely the new target ID. This is not a change to the object-address scheme or reciprocal-link transaction rules.

1. **World/domain claims:** `located_in`, `built_by`, `caused`, `has_height`, etc. are content of atoms, with semantic arguments and source evidence. They assert something *about the world*, including attributed or conditional claims.
2. **Atom-to-atom vectors:** typed, directional relationships connecting two addresses: explanatory, temporal, contextual, contradictory, revisional, or topical. They may support molecular discovery. A vector **does not by itself prove** the relationship it describes.
3. **Source/evidence and document–object navigation:** an atom points to precise source spans via `[source_id, start, end]`; the logical **document stores reverse links to related `object_id` values**, optionally typed `MENTIONS` or `PROVIDES_EVIDENCE`. Source provenance continues through SAS/CIN/SPP. This is **bidirectional navigation at unequal granularity**, not a mirrored atom-to-atom semantic vector.

A domain claim may refer to another **object** without pointing to a particular atom. A vector to a **foreign atom** does not implicitly assert that both objects are identical, that both atoms are true, or that a source supports both. A reverse **document → object** link is a distinct vector family and must not be read as evidence of any particular atomic truth.

**Terminology:** here a **vector** means a typed cross-reference/graph edge. It is not a mathematical embedding, spatial displacement, Noo Atlas coordinate vector, MPOV projection or Noo-View layout direction. Those remain separate derived/typed data families.

## 3. Canonical reciprocal vector convention

In this proposed storage convention, an accepted cross-object link from `A=(100,7)` to `B=(200,12)` has one **half-link** in each object’s JSON. “Canonical” here describes the pair within this layout, not a required R2 field or an adopted relation vocabulary:

```text
Object 100 / Atom 7                Object 200 / Atom 12
  kind: CAUSE_TO                     kind: CAUSED_BY
  target: (200,12)                  target: (100,7)
  ─────────── directed meaning ───────────>
```

The two entries represent **one logical relationship**, not two independent claims. The catalog defines the inverse type. A symmetric type (e.g., `CONTRADICTS`) has the same name in both directions; an asymmetric type does not. The reverse link must not reverse the causal *truth claim* itself.

### 3.1 Minimal proposed payload, illustrative only

This historical layout illustrates a decoded storage object. The working authoring packet instead uses an array of roots. Any `object_properties.label` in this illustration is a derived display cache. The authoritative name is a sourced atom. `predicate`, `arguments`, `vectors` and technical addresses here describe the storage sketch.

```json
{
  "object_properties": {"label": "Object 100"},
  "schema_policy": "object-atoms-draft",
  "revision": 42,
  "next_atom_id": 8,
  "atoms": {
    "7": {
      "form": "EVENT",
      "predicate": "event_occurs",
      "arguments": {"event_ref": "event-A"},
      "semantic_status": "candidate",
      "source_refs": ["SAS-reference-if-available"],
      "vectors": [
        {
          "vector_id": 3,
          "kind": "CAUSE_TO",
          "target": [200, 12],
          "edge_ref": [100, 7, 3],
          "scope": {"relationship": "event-A -> event-B"},
          "status": "candidate",
          "evidence_refs": []
        }
      ]
    }
  }
}
```

The matching entry at `(200,12)` uses `kind: "CAUSED_BY"`, `target: [100,7]`, and the **same** `edge_ref: [100,7,3]`. This triple is a compact *logical edge locator*, not a hash. `vector_id` is locally assigned and never reused within its declaring atom. An implementation may choose a different compact correlator, but **the two half-links must be matchable even when two endpoints have several relations of the same kind and different scopes**.

### 3.2 Minimal properties of a vector

| Property | Meaning | Requirement |
|---|---|---|
| `kind` / `kind_code` | Catalogued semantic relation | Mandatory, versioned catalog meaning |
| `target` | `(object_id, atom_id)` or explicitly typed other target | Mandatory, endpoint type checked |
| `edge_ref` or stable compact correlation token | Identifies both mirrored halves of one logical edge | Mandatory for cross-object atom links in proposed contract |
| `scope` | Temporal, modal, perspective or subject conditions of the link | Explicit empty/unknown when not specified; do not invent |
| `status` | `candidate`, `accepted`, `disputed`, `rejected`, `tombstoned`, `unresolved` | Mandatory; statuses are not truth probabilities |
| `evidence_refs` / rationale | Where a *nontrivial* semantic link came from | Required for promotion to an asserted/accepted causal, derivational, equivalence or contradiction link |
| `created_by_policy` / review trace | How it was generated or approved | Required in durable history; may be compact in payload |
| `peer_revision` | Optional last known revision of counterpart | Hint for reconciliation, not an identity component |

**Compact mirrored storage.** A reverse half-link need not duplicate a long rationale, all citations or a full semantic JSON object. It may store only its inverse kind, target address, shared `edge_ref` and compact state, while detailed scope/evidence is resolved from the canonical half and a durable link-operation history. The integrity checker must still be able to reconstruct and validate the full relation, even if one half is missing. Choose a compact representation only after measuring real compressed object payloads; readability of the proposed JSON is not a requirement to persist identical verbose keys in every vector.

The same logical edge also needs an explicit **endpoint semantics** contract (which endpoint is cause, effect, premise, condition, revised claim, etc.). The direction must derive from `kind` and the catalog, not from arbitrary display orientation. Candidate links may exist with missing evidence only when visibly marked as unverified and ineligible for automatic factual promotion.

### 3.3 Local vectors

Within one object, a link from `(100,7)` to `(100,8)` uses the same vocabulary and address shape. A reciprocal entry may exist in the same compressed JSON. This local case needs no inter-object commit. A self-link is only allowed when the relation explicitly permits it (normally prohibited for causation, contradiction and identity-review links).

### 3.4 Multi-premise dependencies

A conclusion may require **A and B together**. Two ordinary binary `DEPENDS_ON` vectors cannot safely express that neither premise alone is sufficient. Preserve the full antecedent group inside the logical expression, a group reference, or an explicitly typed compound atom; vectors then point to the group without pretending that single edges are independent proofs. Never infer accepted entailment from a visual path alone.

**R2 occurrence and group integrity.** Composite atom addresses identify records; a root/role-path in a pinned expression version can identify a nested occurrence in the tested fragment. On edit, resolve the original version or validate an explicit remapping; otherwise refuse to resolve rather than silently redirecting. Capture-free evaluation must use the applicable lexical environment and relevant world/policy/version context; a shared node is not a context-independent result. Grouped premise applications require preservation of their joint input roles and alternative applications; reciprocal pair integrity alone cannot certify them. No new durable global occurrence ID, table or V-ID is established. [ASTRA-R2 integration](research/astra-r2-review.md).

## 4. Create, revise, unlink and remove

This section distinguishes **recommended behavior** from features actually verified in the project.

### Create a link

1. Resolve both addresses and verify that the target atoms exist and the caller can inspect/link them.
2. Check the catalog signature, direction, permitted endpoint forms, scope and semantic evidence requirement.
3. Reserve or derive one compact logical `edge_ref`; record the intended operation in the durable history/journal.
4. Insert the forward and inverse half-links into the owning object JSONs; increment each affected object's revision; recompress and save the BLOBs.
5. Verify that the pair is reciprocal. Mark a temporarily incomplete pair as `pending_repair`, not as an accepted completed link.

A single transaction can cover both objects where practical. Separate commits require a durable journal and a way to repair incomplete pairs. To prevent concurrent editors from overwriting one another, serialize writes or compare revisions for each affected object. On conflict, reload the current object and replay the atom-level operation rather than writing a stale BLOB.

### Update an atom

The physical storage envelope must support precise, local semantic editing regardless of whether an atom was generated by a converter or entered by a contributor. A proposed correction should address the atom or its version-specific constituent, preserve its prior evidence and standing, and produce a reviewable change rather than requiring complete source re-atomization. After an edit, test that the intended roles, values, conditions and relationships survive decode/readback and that unrelated atoms and their links are unchanged. Recheck affected bindings and evidence; invalidate only the dependent current views according to the actual version policy. An atom's storage order or owner is not its position in any future article. These are requirements for a correctable knowledge substrate, not an implemented edit endpoint.

- **Metadata/display update:** if meaning is unchanged, the local address remains stable. Preserve historic source/review context.
- **Meaning change:** create a new atom ID or an explicitly versioned meaning, and record `CORRECTS`/`SUPERSEDES` if warranted. Do not silently redefine a published address.
- **Source correction:** update source/evidence decisions without quietly changing an assertion's semantic content.
- **Link change:** modify the logical edge and both halves, preserving its earlier state in history.

### Remove an atom or object

- **Remove from a particular view:** change a derived selection, not the underlying atom.
- **Withdraw/reject:** retain an addressable tombstone (or a resolvable historical entry) with a reason and an optional replacement address.
- **Object deletion:** first examine inbound/outbound links, rights, source dependencies and revisions. Prefer archival/redirect states over identity reuse. For lawful physical erasure, purge sensitive content while preserving only non-sensitive reference-status metadata when permitted; references then resolve as `REDACTED`/`UNAVAILABLE`, not as a different atom.
- **Never reassign** `(object_id, atom_id)` to new meaning after deletion.

Reciprocal vectors help discover dependencies **when both halves are intact**; they do not make deletion safe if a reverse half was never written. Repair and/or a derived inbound-link index may be necessary to detect orphan references.

## 5. History-backed automatic integrity reconciliation

Automatic recovery depends on reconstructing the intended operation. The proposed ledger records its ID, both addressed endpoints, relation and inverse, scope, writer, relevant revisions, operation state and any review or evidence state.

### 5.1 Reconciliation algorithm

For each local or cross-object vector:

1. **Decode** the owning object at a known revision and validate local atom structure.
2. **Resolve** the target object and target atom (possibly from its tombstone/redirect).
3. **Match** a reciprocal half-link by `edge_ref`, endpoint inversion and catalog inverse (`CAUSE_TO` ↔ `CAUSED_BY`).
4. **Check** scope, state, evidence/review metadata and revision history for compatibility.
5. **Compare** the history of any mismatch to distinguish an unfinished insertion from a deliberate unlink, corrected meaning, target retirement, stale link, or inconsistent edit.
6. **Repair deterministically only when history settles intent**: restore a missing half, remove a stale half, or mark a retired endpoint. Otherwise mark `UNRESOLVED` for review; never guess a new target.
7. **Record** the repair as a new auditable operation and re-check both endpoints.

| Fault | Recovery when history is sufficient | Otherwise |
|---|---|---|
| Forward link exists, reverse missing | Recreate the correct inverse **only if** edge is still intended | Quarantine link |
| Reverse exists, forward missing | Restore intended forward or remove stale reverse | Quarantine link |
| Target atom absent | Resolve historical tombstone/redirect; never retarget arbitrarily | Dangling/unresolved |
| Wrong reverse type | Recompute from versioned catalog after validating intent | Review; no silent semantics change |
| Different scopes/statuses | Restore latest authoritative decision from history | Review conflict |
| Duplicate half-links | Coalesce only identical `edge_ref` and state; keep separate scoped claims | Review ambiguous duplicates |
| Object revision race | Replay intended operation against latest BLOB | Retry/review conflict |
| Missing historical record | No reliable automatic restoration is possible | Report evidence gap |

### 5.2 When to inspect

- Immediately after a link mutation, when practical.
- When loading an object referenced by another object and a missing inverse is detected.
- During scheduled integrity scans and after restoration from backups.
- Before permanently retiring an object or publishing a molecule built from cross-object vectors.
- After changes to the relation catalog, with old catalog versions retained for interpretation.

The implementation may scan objects in batches or use an **optional, rebuildable, cross-object vector index** to avoid decoding the entire corpus on every validation. That index is not a second system of record and contains only routing/repair metadata, not canonical atom rows.

## 6. Search and automatic molecule discovery

A reader can fetch BLOBs by object ID, decode them into a temporary local graph and follow selected cross-object addresses. Topical similarity alone does not justify a durable edge, and connectivity alone does not establish a molecule. Measure read amplification as object counts grow before adding a bounded cache or derived referrer index.

Suggested retrieval dimensions:

- start from an object, its own atom IDs and referenced objects;
- use predicate/kind/time/semantic-argument summaries when efficient;
- follow catalogued vectors with explicit `grouping_role` (`mandatory`, `structural`, `contrast`, `weak`, `none`);
- respect candidate/rejected/accepted status, contradictory links and source/rights restrictions;
- apply a bounded search radius, maximum members and an explicit stop policy;
- close over required qualifiers, antecedents and essential context before rendering;
- allow a molecule to span several objects **without copying** atoms to another BLOB;
- record the selected addresses, link policy and source/evidence revision set for reproducibility.

**Graph discovery can proceed even without a page template.** A template may later select or arrange discovered structures but does not determine their intrinsic membership. The same atom can appear in several molecules. A molecule does not need a durable SQL row or separate global ID: for ephemeral builds, a build recipe and exact members/versions are sufficient. Optional durable recipes must have evidence of repeated use before a new storage commitment.

A link's **inverse half is not a second independent vote** for molecule membership or evidence. Count the logical `edge_ref` once. Links flagged `weak` cannot cause unbounded transitive clustering. `CONTRADICTS` and `ALTERNATIVE_VIEW_OF` organize contrasting claims but cannot be treated as positive evidential reinforcement.

## 7. Multiple users and independent contributions

The address `(object_id, atom_id)` identifies content within the shared object namespace, **not an individual user's private record**. Distinguish contributor, source author, extractor, reviewer and publishing authority. One person can withdraw their own submission; this does not automatically erase previously published knowledge, another person's independent attestation or a historic correction trail.

Recommended operation flow: user proposes an atom or vector → source and rights checks → semantic validation → candidate resolution against existing local claims / SPP interpretations → approval or hold → object BLOB update and audit entry. Two contributions with identical wording are not automatically independent world evidence. When changing two objects, resolve concurrent revisions independently and maintain the cross-link operation's history for reconciliation.

An evidence-linked edit should target the exact representation revision, constituent or relation. Append a genuinely new attestation without replacing earlier SAS evidence; keep a competing interpretation separate unless the scoped meanings are established as equivalent. Do not equate an object-local address with the identity of a source occurrence, and do not mint a source VER when only Noopedia's interpretation changes. See the [correctable lifecycle](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#correctable-knowledge-lifecycle) and [source version map](SOURCE_REGISTRY_AND_TEXT_SPAN_REFERENCES.md#first-class-sources-and-atomic-provenance).

Permissions also apply to traversal: a public object must not disclose a hidden private atom via an exposed back-reference, error message, preview or molecule. A redacted target should resolve to a safe status rather than raw private content.

## 8. Factory and the SAS/CIN/SPP line

The R1 investigation found a Factory line with `template_data`, `graph_edges` and `unmapped_claims`, and a **separate** semantic-core line with **SAS** anchored by native `ass` records, `CIN`, `SPP` and support/decision records. They must not be assumed integrated merely because this design connects them conceptually.

A *proposed* loss-aware adapter:

```text
source version + cited span
        ↓
Factory candidate (property / graph edge / unmapped)
        ↓  preserve original record, roles, conditions, unknowns, evidence
SAS anchor → CIN interpretation → SPP candidate/support/decisions
        ↓  after review, normalization, and selection of a storage object
object BLOB local atom (object_id, local_atom_id)
        ↓
matched reciprocal vectors and optional derived navigation indexes
        ↓
computed molecule / article / Noo-View / Noo Atlas
```

Rules: do not discard `unmapped_claims`; do not silently convert string similarity into SPP equality; do not confuse source support with world truth; preserve existing source assertion identifiers in frozen software. A candidate atom may refer to several source paths and SPP interpretations, but those mappings are **semantic/evidential crosswalks**, not required global SQL atom records. Existing SPP content-addressing is distinct from the local physical address.

**Document–object reverse vectors.** In addition to its local `(object_id, atom_id)` address, an atom may hold `evidence: [[source_id, start, end], ...]` references to immutable canonical source texts. Resolving `source_id → document_id` associates the object with its source document. The **document record holds a stored reverse vector to that `object_id`**, **not** to each atom. The optional link role distinguishes `MENTIONS` from `PROVIDES_EVIDENCE`. This is a bidirectional navigation scheme with different detail on the two sides; it is **not** a duplicate atom-to-atom inverse. See [Source Registry and Text-Span References](SOURCE_REGISTRY_AND_TEXT_SPAN_REFERENCES.md).

When an atom is removed, the reverse document–object relation must be reviewed against **all remaining eligible atom citations and separately established mentions**. A history-backed repair process can reconstruct missing coarse-grained links where intent is recoverable. The immutable source text and existing SAS/CIN/SPP judgments remain separate. Such repair is **proposed**, not demonstrated in current code.

## 9. What needs verification before implementation

This document records explicit design decisions to be reviewed, **not tests claimed to have passed**. Before approving a mandatory implementation, verify:

1. The actual object table, BLOB codec, current JSON shape, update history and rollback APIs.
2. Local ID persistence and non-reuse across revisions, migrations and merges.
3. Reciprocal inversion for all accepted relation types, including symmetric types.
4. Multi-user races: edits to different atoms of one object cannot overwrite each other.
5. Incomplete two-object link writes recover correctly from available history.
6. Redaction, object retirement, replacement/redirect and unavailable endpoints.
7. The distinction between candidate semantic links and source-supported links.
8. Dynamic molecule discovery does not merge the entire graph through weak links.
9. Resource cost: BLOB reads, compression, per-object revisions and optional read indexes at realistic scale.
10. Document → object reverse vector maintenance (including `MENTIONS` versus `PROVIDES_EVIDENCE`), deletion, missing-link recovery, source-version aggregation and permissions.
11. New source processing proposes new link types only through controlled catalog review.

No results are claimed here for TS001 or for these design controls. Related test proposals appear in [Atom Vector Relation Catalog](ATOM_VECTOR_RELATION_CATALOG.md).


## Research note — S02 precise endpoint resolution before reciprocal links

A graph variable, entity/event reference, expression component and composite atom address must not be treated as interchangeable. A proposed atom-to-atom vector requires two resolvable, eligible atom endpoints and their semantic roles; if the necessary target is a non-atom expression component, use the documented expression/role contract where supported or retain an unresolved candidate. Do not mint an atom for a UMR root/time constant or manufacture a generic vector to hide missing scope. The proposed `edge_ref` convention preserves one logical relation with its inverse; successful reference resolution and reciprocal integrity do not prove correct semantic attachment or independent support. Prefer a reviewed shared event reference over an all-pairs clique. Preserve joint premise groups and precise report-content binding, not only generic context links. S02 crosswalk (internal) documents these research checks; frozen serialization and runtime remain unverified. No storage mutation or contract change.


## S08 research note — addressing and graph audit (non-normative)
AnCast++ motivates separate identity alignment and edge evaluation; fixed-node L must not remap endpoints to improve the score. A valid composite atom address and a reciprocal edge pair establish integrity, not correct operand selection or source support. M05 requires the existing specific report-to-content pointer and projection to be checked against saved inputs, not inferred from two dates or a generic link. Shared references avoid all-pairs cliques; inverse is not a separate observation. See S08 recommendations (internal) and grouping map (internal). Frozen runtime unverified, no persistence change.
