# Noopedia — Source Registry and Compact Text-Span References

DEV continuation: EKE-03B-R1 (internal) renewed grants for the same exact six versions/locators and fixed API recipient, separately from reproduction rights. The historical B1/BASE trace and new A1 raw locators remained attributable to the same P01; these pins do not confer admission, cross-source identity, independent support or any new composition transfer.

DEV evidence: EKE-03B (internal) pinned six exact UTF-8 excerpt slices of saved readable public source editions. Reproduction rights, authority for model transfer, exact range resolution, and evidential warrant remain separate. A repeated publisher account of a proposition is neither an identity proof nor evidence independence. No cross-source support transfer was licensed.

EKE-03A Addendum 03, accepted within scope (internal) keeps the source edition, evidence, joint sample and affected role attached to each parameter occurrence. Two measurements about the same interaction can retain independent attestations and different conditions; neither a split storage record nor a derived inverse is new source evidence.

EKE-03A offline evidence, accepted within scope (internal): an internal address and contextual binding keep exact source edition, byte range and assertion owner. Shared referents do not transfer warrant or erase independent attestations. A qualified reference cannot use foreign selectors to attribute one proposition's roles to another's evidence. Public availability of text does not authorize model transfer of that text or privately authored research materials.

Scoped EKE evidence (internal) separates immutable documentary custody (source, edition and exact evidence) from graph-bound addresses (use, role and graph version). A stable source span is not a warrant or a transferable graph address. A new edition must be checked afresh even when a label or local ID recurs. In the scoped EKE-02-R1 experiment (internal), the engine additionally binds particular context and documentary-reference operations to exact occurrence uses and versioned rule or mapping evidence. A valid source quotation is not a substitute for that binding.

**Status:** The first-class source and atomic provenance requirements below are project principles. The compact text-span field and reverse-link layout remain design candidates, not implemented canonical object-JSON fields. They reuse, rather than replace, the existing SAS / CIN / SPP provenance chain. See [Knowledge Atoms](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md), [Comprehensive Atom Model](ATOM_MODEL_COMPREHENSIVE_DESIGN.md), [Original Sources and Narrative Assembly](SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md), and [Object-Contained Atoms](OBJECT_CONTAINED_ATOMS_AND_LINK_INTEGRITY.md).

## 1. Purpose

Every source-derived atom should be able to point precisely to the textual evidence from which it was extracted. The ordinary, compact locator in an object's compressed JSON is:

`[source_id: INT, start: INT, end: INT]`

The compact locator is the **atom-to-source side** of bidirectional source navigation. The **document-to-object side** is a stored reverse vector from a logical document to each related Noopedia object (not to each atom). These sides operate at **different granularity**: a passage address is not an atom-to-atom vector, and the reverse document vector does not identify a particular atom or certify the claim. A link to a passage does **not** prove that the passage entails the entire claim; contextual interpretation and support assessment remain necessary.

Example, illustrative only (not a production schema or validated Eiffel Tower measurement):

```json
{
  "atoms": {
    "7": {
      "form": "ATTRIBUTE",
      "predicate": "height",
      "value": {"number": 330, "unit": "m"},
      "evidence": [[501, 120, 158], [827, 340, 391]]
    }
  }
}
```

Both triples refer to independently stored source texts; neither duplicates the source inside the atom. The number of evidence entries is not necessarily the number of **independent origins**.

### First-class sources and atomic provenance

**Project requirement, not a new registry or storage contract.** The source is itself a knowledge object: title, authorship, language, origin, publication, editions and relationships to other works can be the subjects of knowledge atoms with their own evidence. Keep that source-about knowledge distinct from assertions *within* the source. Registry metadata and atoms describing that metadata need not be physically co-located or duplicated. An uninspected work cited by another document is a bibliographic reference, not a verified capture of the work.

| Existing mechanism | Conceptual role and boundary |
| --- | --- |
| **DOC** | Stable identity of the logical work, independent of title, URL, or any particular edition. Group editions and revisions by established work identity. A translation may be a version of that work or a related work, depending on documented identity and derivation; a common title or author is not enough. |
| **VER** | Stable identity of one source version under its applicable identity policy; binds the cited representations. Preserve older VERs and references. A capture records acquisition; repeated captures of the same version are not new editions. A new extraction or representation does not by itself mean the publisher revised the work. |
| **SAS** (anchored occurrence; `ASS` in the INT-03 contract) | The version-owned assertion, observation, or meaningful occurrence: what was expressed and exactly where. Distinct occurrences may share a span, wording or underlying claim without sharing identity. Attribution and assertion context must remain recoverable; the source's text may quote or reject the expressed content. |
| **CIN** | Interprets an exact occurrence or group of occurrences with the relevant roles, referents, stance, modality, conditions and scope. Alternatives and unresolved bindings can coexist; a CIN is not itself a source version or a cross-source identity. |
| **SPP** | Policy-qualified normalized proposition and existing general-knowledge candidate role, distinct from the version-owned assertion. Through support links to CINs it can refer to multiple compatible attestations without replacing the individual evidence paths. A normalized match is not a warrant of truth or independent origin. |
| **Source attachment / evidence locator** | Binds the occurrence to a pinned representation and exact evidence, with original/capture mapping, access and availability as applicable. Examples: a text span, table cell with required headings, image region with legend, timestamp or audiovisual segment on a known track and timebase. These are allowed conceptual constituents, not a claim that the current text adapters implement every media selector. |

```text
General knowledge atom (SPP-side meaning; may also be about a source itself)
 ├─ evidence association → CIN A → SAS A → VER 1 → DOC X
 │                                   └─ selector in VER 1 representation → exact original evidence A
 ├─ evidence association → CIN B → SAS B → VER 2 → DOC X
 │                                   └─ selector in VER 2 representation → exact original evidence B
 └─ evidence association → CIN C → SAS C → VER 3 → DOC Y
                                     └─ selector in VER 3 representation → exact original evidence C
```

This is one navigable provenance chain, not a linear foreign-key or containment mandate: version identity resolves logical source; location resolves through the SAS attachment in the **exact version**, not from DOC or a live URL. A quote in a secondary source is anchored there; a second link to an earlier original is separately resolved and only credited when inspected and warranted. Preserve access restrictions and explicit unavailability. Multiple paths are not votes: translations, editions, quotations, reprints and independent-looking publishers can share a claim origin. Record dependence or uncertainty separately from semantic equivalence and never count unidentified origin as independent confirmation. See the [operational reference](reference/ATOMIC_KNOWLEDGE_SOURCE_REGISTRY_AND_CITATION_GRAPH.md), INT-03 contract (internal), and [pinned expression layers](EXACT_SOURCE_EXPRESSIONS_AND_ASSEMBLY.md#representation-layers-and-identity) for their narrower contracts.

## 2. What exactly is `source_id`?

**Decision candidate: make `source_id` identify one *immutable, addressable, canonical text representation*.** A new editorial version or a change to canonical extraction produces a different `source_id`; IDs must never be reused. Thus an atom needs only three integers, not an extra version field, to resolve a stable span.

A source registry maps `source_id` to metadata, for example:

| Field | Purpose |
| --- | --- |
| `source_id INT` | Globally unique positive ID for this *immutable text representation* |
| `document_id INT` | Stable logical document identity that owns the reverse object links; groups immutable `source_id` representations and versions |
| `version_label` | Publisher edition or retrieval timestamp where available; never a substitute for immutable content identity |
| `content_encoding` | Canonical `UTF-8` for the text against which offsets are measured |
| `text_profile` | Versioned extraction/normalization policy (for example `TEXT_V1`), including Unicode and line-ending rules |
| `byte_length` | Size of the stored canonical uncompressed UTF-8 text in bytes |
| `content_digest` | Hash of canonical full text, stored **once in the registry**, not repeated inside every atom or vector |
| `original_locator` | Publisher URL, bibliographic identifier, file reference or archive handle, with retrieval details |
| `original_format` / `original_digest` | PDF, HTML, plain text, scan, etc., and original-file integrity evidence when legally available |
| `origin_mapping` | Optional map from canonical text offsets to PDF page, HTML section, paragraph, timestamp or original byte location |
| `rights` / `access_policy` | Whether the original can be archived, quoted or served to this user |
| `lifecycle` | Active, withdrawn, superseded, inaccessible, etc., without ID reassignment |
| `document.objects` (proposed) | Stored reverse document-to-object vectors, one entry per distinct `object_id`; optional relation role (`MENTIONS`, `PROVIDES_EVIDENCE`) and contributing `source_id` references |

**Why two identifiers?** `document_id` identifies a logical work that may evolve; `source_id` identifies exactly the immutable text that an atom actually cites. A new version of a web article must not alter earlier anchors. If source storage already uses distinct `DOC`, `VER` and `representation` IDs, the adapter may map a single compact `source_id` to the pinned representation rather than invent another unrelated canonical truth layer.

The registry may be implemented as existing source/document records, a file-backed index or another durable store. It does **not** require one SQL row per atom, and is separate from object BLOBs. The text bytes associated with `source_id` remain immutable; reverse object links are **mutable metadata of the logical document**, maintained separately from the frozen source representation and its digest.

<a id="3-offset-semantics-one-normative-convention"></a>

<a id="3-offset-semantics-byte-locator-design-versus-pinned-sasass-profile"></a>

## 3. Offset semantics: byte-locator design versus pinned SAS profile

For the proposed byte-indexed text profile, use the following rules; they do not change the executable INT‑03 S1/F1 profile linking SRC to a SAS anchor (zero-based Unicode code points, half-open, UTF‑8 quote digest). A non-text selector names a different typed target; an adapter must identify representation and unit, not silently reinterpret three integers.

1. Use **zero-based offsets** over the **uncompressed bytes** of the immutable canonical UTF-8 text selected by `source_id`, regardless of how the text is physically compressed or archived.
2. `start` is **inclusive**, `end` is **exclusive**: cited bytes are `text_bytes[start:end]`.
3. Require `0 <= start < end <= byte_length`. Offsets are non-negative signed 32-bit integers; zero is valid for the start of the text. Both endpoints must be UTF-8 code-point boundaries for a text span. If a text exceeds that address space, segment it with independently numbered source texts or explicitly adopt wider offsets only for that case.
4. Compute the positions **after** the recorded text-extraction/normalization policy, not in an upstream HTML/PDF container. That policy and exact canonical bytes must be versioned and recoverable.
5. Never mix UTF-8 byte offsets, Unicode code-point offsets, Python string indices and UTF-16 browser offsets under the same locator type. Convert for display at the client boundary.

6. Validate that the bytes at the locator yield the expected intended passage. Repeated identical quotations must be disambiguated by their actual positions and, when needed, surrounding context.
7. A quotation that cannot yet be anchored must remain `UNRESOLVED_ANCHOR` or otherwise held; do not fabricate `(start,end)` or use arbitrary `0,0` as a verified anchor.

**Compatibility boundary.** The inspected historical SAS adapter and span checker used indices into decoded text (Unicode code points); the triple above is a candidate UTF-8 **byte** locator, not a drop-in replacement. Record the source and target units in any adapter and convert against the exact same immutable representation, with no intervening normalization. In `Café — prêt.`, the exact quote `prêt` is `[7,11)` in code points but `[10,15)` in UTF-8 bytes. The ranges reproduce the same quote only in their own units; this illustration does not validate a runtime migration. In external annotation exchange, W3C TextPositionSelector counts normalized text characters. Conversion requires the pinned representation and its units ([Web Annotation Data Model, selectors](https://www.w3.org/TR/annotation-model/#selectors)).

For PDF/scanned or audiovisual works, do not apply this triple directly to raw binary. First establish a canonical text representation with a documented mapping back to the original; non-text regions/time ranges require separate **typed locators** in future work. Never reinterpret a millisecond range as text byte offsets.

## 4. Multiple passages and evidence roles

An original-locus selector and the interpretation of that locus are different contracts. Preserve document and version identity, the anchored occurrence and its contextual interpretation, and the normalization policy that links them to a claim. Record when localization is coarse or unavailable; a valid locator, shape and source support are distinct judgments. Preserve exact original attempts and reasons for RAW exclusions separately from admitted claims; retain independently supportable content when its required bindings remain available. For nontext sources retain the needed version, role, scale, unit and legend dependencies or an auditable reverse map; first test existing mechanisms on authorized original carriers. [T7 proposed comparison](research/astra-r2-followup-tests.md).

An occurrence may resolve through the SAS anchor to DOC/VER, pinned encoding/representation, typed selector, holder and rights without copying URL or full hashes on each use. Materialized short bytes are verified against authority, optionally screened with a [compact 4/8-byte guard](EXACT_SOURCE_EXPRESSIONS_AND_ASSEMBLY.md#compact-checksums). For a disjoint quote retain ordered loci and per-piece evidence; separators are editorial. Half-open START/END and START+LENGTH are equivalent only in the same representation/unit with checked bounds; do not duplicate authoritative coordinates.

One atom may depend on several passages in one source, on passages from different sources, or on context outside the shortest quoted span. Accordingly, `evidence` is an array of triples; preserve the original order of the anchors only for reproducible capture, not as the order in which the knowledge must be narrated.

The three-integer locator answers **where the text is**. It does not encode whether a source `SUPPORTS`, `CONTRADICTS`, or merely `REPORTS` an assertion, whether several sources are independent, or whether the claim is currently admitted. These belong in attestation and interpretation metadata (the existing SAS/CIN/SPP support/decision chain), optionally referenced compactly from the atom. Do not treat source count as corroboration count.

When a claim requires more context, preserve additional context spans/segment IDs as evidence metadata. A short quote can be exact yet fail to entail the claim; comparison with sufficient source context remains necessary.

**Research boundary (non-normative).** In the real-dossier reconciliation (internal), a shortened interpretation or nested citation can share exact bytes without sharing every obligation. Maintain independent occurrence and holder records; a retrospective report of the same result does not supply independent evidence, and an embedded citation to Thomas has an exact anchor in the inspected Naidu version, not in the unavailable Thomas original. No offset or citation contract changed.

**Beyond text (R2, H5; candidate research contract).** Keep the existing versioned text-span profile unchanged. Other media may need compound selectors (a cell plus header, chart bar plus scale, map symbol plus legend, raster cell plus mapping and color table, SQL row/column and snapshot). A versioned text interpretation may be used if the mapping back to all required original loci is checkable. Source/Selector/State in W3C Web Annotation provides an analogy, not validation of the reading. Distinguish source, selector, interpretation rule, unit, reference frame/epoch and precision; identical source pixels with different legends can yield different semantic values. If a required legend, scale or transform is unknown, hold the interpretation. Do not infer independence from different media encodings of one origin. See [ASTRA-R2 integration](research/astra-r2-review.md).

## 5. Bidirectional links: exact atom spans and reverse document-to-object vectors

The object BLOB stores its atoms by local ID. An atom has the stable address `(object_id, atom_id)`; a source anchor has `(source_id, start, end)`; and a logical document has `document_id`. These are **different address spaces and levels of granularity**.

**Forward direction (fine-grained):** an atom inside object `100` contains `evidence: [[501,120,158], ...]`. The immutable `source_id = 501` resolves to a text representation and its owning logical `document_id = 77`. The triple identifies the actual passage, not an object-level approximation.

**Reverse direction (coarse-grained):** the record of document `77` contains a **stored document-to-object reverse vector** to `object_id = 100` (and any other related objects). It does **not** enumerate `100:7`, `100:8` or every cited span. A document can refer to many objects; an object can have evidence from many documents.

Illustrative **document metadata**, not an implemented schema:

```json
{
  "document_id": 77,
  "source_ids": [501, 502],
  "objects": [
    {
      "object_id": 100,
      "relations": ["MENTIONS", "PROVIDES_EVIDENCE"],
      "contributing_source_ids": [501]
    },
    {
      "object_id": 200,
      "relations": ["MENTIONS"],
      "contributing_source_ids": [502]
    }
  ]
}
```

For the smallest storage representation, a document may keep a unique sorted `objects: [100, 200]` list, with role and version details in separate compact metadata. The example intentionally shows how the **same `object_id` is listed once**, regardless of how many atoms or spans it supports. `contributing_source_ids` are optional audit hints, not a requirement to copy the complete atom evidence list into the document.

### 5.1 Distinguish the roles of document-to-object links

| Role | Meaning | How it can be established | When it may be withdrawn |
| --- | --- | --- | --- |
| `MENTIONS` | An identified text/representation refers to the object, whether or not any atom was admitted | Entity recognition and referent-resolution evidence; can precede atomization | When the mention is corrected/invalidated, or the document relationship is withdrawn under review |
| `PROVIDES_EVIDENCE` | At least one atom belonging to this object cites a verified span of a version belonging to the document | Resolve its atom anchors through `source_id → document_id`, checking support status | Only after verifying that **no remaining eligible atom** of this object relies on the document for that role |

`PROVIDES_EVIDENCE` means that the document **provides cited material**, not that the corresponding claims are true. `MENTIONS` and `PROVIDES_EVIDENCE` may coexist but must not be conflated. A mere mention does not necessarily support a proposition; a quoted claim may be disputed or false. An object can be marked `MENTIONS` even if no atom has yet been extracted.

### 5.2 Relation to other vectors and semantic evidence

- A source anchor is **not copied into a second object** and does not create a new atom.
- This **document → object** reverse vector is a real navigational cross-link. It is **not** an atom-to-atom `CAUSE_TO`/`CAUSED_BY` vector, so it does not require a mirrored per-atom half-link in the document.
- An object-to-document route is resolved through its atoms' source spans (and through any explicit object-level document association, if supported). The reverse endpoint is only `object_id`; atom-level inspection happens **after** loading that object's compressed JSON.
- The existing S1 `ass` record anchors a SAS and carries `rep`, `start`, `end` and `quote_digest`, as documented in R1. A proposed adapter resolves S1 `rep` to immutable `source_id` and then `document_id`, retaining SAS/CIN/SPP support/decision semantics and avoiding redundant SHA-256 digests in every atom.
- Source/document reverse links form a **different relation family** from atom-to-atom semantic vectors. A reverse object link never counts as a second independent witness or as evidence for `CAUSE_TO`.

### 5.3 Maintaining and repairing the reverse vectors

1. **On ingestion:** register the document and its immutable source representations; resolved object mentions can add `MENTIONS` even before atomization.
2. **On accepted source anchoring:** when an atom in object `O` cites source `S`, resolve `S → document D` and ensure that `D.objects` includes `O` with `PROVIDES_EVIDENCE` if the cited span meets the chosen eligibility policy. Maintain one pair `D–O`, not one link per atom.
3. **On removal or correction:** examine the object's remaining atoms and evidence decisions before removing `PROVIDES_EVIDENCE`. Do not remove a surviving `MENTIONS` relation because an atom was deleted. Historical versions remain linked to their original `document_id`.
4. **On document/representation update:** create a fresh `source_id` for changed text, preserve earlier anchors, and update the document's relation metadata without rewriting previous source bytes.
5. **On a mismatch or partial write:** compare object BLOB revisions, source registry records and durable operation history; rebuild the document-to-object entry when the surviving evidence establishes it. If meaning or authority is uncertain, mark it `UNRESOLVED`, not silently accepted.
6. **On deletion, restrictions or merges:** retain an authorized tombstone/redirect or safe unavailable status for links where appropriate; do not expose private object identities through public document navigation.

A batch reconciler may scan object BLOBs and group their eligible source anchors as `(document_id, object_id)`, compare the result to the document `objects` vectors, and propose repair operations. Separately established `MENTIONS` links must be checked against mention evidence/history, **not** removed merely because there are no atom anchors. A derived reverse index can accelerate searches, but it must not replace the document's stored reverse object relationships in this design.

**Design status:** these reverse links, update operations and integrity checks are proposals requiring code-level implementation and tests. The existing SAS/CIN/SPP source-span mechanism does not by itself demonstrate that they already exist in runtime.

## 6. Source ingestion, revisions and correction

1. **Register** the logical work and its metadata when a new source arrives. Deduplicate identical ingested bytes only under an explicit identity policy; different websites may still share one original origin.
2. **Preserve** the original file, a legally valid archival pointer, or a clear `UNAVAILABLE` status. Do not silently promise access to content you do not retain or have permission to serve.
3. **Extract** canonical text deterministically with a recorded versioned extraction profile.
4. **Freeze and number** the text representation (`source_id`) and store its byte length and integrity digest.
5. **Atomize and anchor** the reported passages by deterministic matching; the model proposes quotations/meanings, but does not get to invent offsets or verification statuses.
6. **Interpret and assess** context and support via the SAS/CIN/SPP lineage. Store accepted source locators in the object's atoms alongside source support references or through a resolved mapping.
7. **Maintain reverse object vectors** in the logical document record: add or preserve the distinct `object_id` and its justified `MENTIONS`/`PROVIDES_EVIDENCE` roles, without copying per-atom citations.
8. **Update** a changed work by minting a new `source_id` for the new text; never shift old spans in place. Record version relationships and recheck affected atoms as a separate operation.
9. **Repair** missing source pointers and document-to-object reverse links through the immutable registry, object state and history when possible; if source text is genuinely lost, mark evidence unavailable rather than manufacturing a matching excerpt.

### Version lineage and assertion correspondence

```text
DOC S
 ├─ VER V1 ── contains ── SAS A1 (retained even if later removed)
 └─ VER V2 ── contains ── SAS A2

V1 → V2   documented succession / revision (not inferred from capture order)
A1 ↔ A2   separately evidenced correspondence, or explicitly unresolved
```

Documented succession, revision, translation/derivation and amendments concern carriers or works. A version comparison may establish unchanged, refined, corrected, superseded, added or removed content, but only relative to the compared versions, with the scope, direction, evidence and uncertainty recorded. Match at assertion granularity using resolved meaning and contextual bindings, not paragraph number, order, similar wording or a shared subject. A genuinely new assertion has no earlier counterpart; removal preserves the old occurrence and is not negation, falsification, or proof of authorial retraction. Incomplete evidence supports an unresolved comparison, not a positive addition or removal. Keep editorial acts and their warrants distinct from the semantic verdict on the content. The representation and readback of version lineage and uncertain assertion correspondence are research questions in RT-RECON-03 (internal).

A correction to an atom's interpretation does not mutate past source bytes. Withdrawing an atom from an object does not remove the source registry entry on which other atoms or audit records depend, and **does not automatically remove** the document-to-object reverse vector. Privacy and removal obligations may require restriction or deletion of original content, with explicit tombstone/impact handling.

## 7. Minimal validators and AM001 coverage

A proposed `SourceSpan` validator should require valid integer values and non-reused IDs, an existing and accessible source representation, the selected extraction profile, correct byte bounds, and a successfully decoded UTF-8 span. Where a stored quote or SAS `quote_digest` is available, compare it with the retrieved bytes. This verifies **anchoring**, not world truth. A **separate document–object link validator** should resolve eligible spans to `document_id`, check distinct reverse `object_id` entries and their roles, and verify repairs against available history.

The next AM001 experiments should add the following **not-yet-executed** checks:

| Control | Expected behavior |
| --- | --- |
| `SRC01` | A UTF-8 text with Cyrillic or accented characters is anchored by byte position, not mistakenly by character index |
| `SRC02` | Repeating identical sentences at two places yields distinguishable valid spans |
| `SRC03` | A document update mints a new `source_id`; old atoms keep resolving to the original text |
| `SRC04` | An atom with two evidence spans retrieves both and retains independent support assessments |
| `SRC05` | An out-of-range, reversed, missing or fabricated span is held, not accepted |
| `SRC06` | An exact quote that does not entail the wider claim is rejected or held for contextual support review |
| `SRC07` | An atom-to-atom reciprocal vector does not masquerade as a source reference and vice versa |
| `SRC08` | Loss or restricted availability of a source is reflected in provenance status, without redirecting to a different version |
| `SRC09` | Two different source IDs derived from the same original are not counted as independent confirmations |
| `SRC10` | Normalized text, original document page/section and rendering offsets can be mapped or limitations made explicit |
| `SRC11` | Two atoms in one object citing a document create **one** document-to-object reverse entry, not two |
| `SRC12` | One document citing several objects retains one object-level entry per object and no atom IDs |
| `SRC13` | A verified mention before atomization creates `MENTIONS` but does not fabricate `PROVIDES_EVIDENCE` |
| `SRC14` | Removing one cited atom preserves `PROVIDES_EVIDENCE` when another eligible atom remains |
| `SRC15` | Removing the last eligible cited atom removes/reviews `PROVIDES_EVIDENCE` without erasing an independently valid `MENTIONS` link |
| `SRC16` | Interrupted reverse-link write is detected and repaired from sufficient source/object history, otherwise held `UNRESOLVED` |
| `SRC17` | Multiple `source_id` versions of the same `document_id` do not create duplicate document-to-object links or independent confirmations |
| `SRC18` | Private or redacted object relations are not leaked via document-to-object navigation |

These are proposals for test fixtures, **not existing PASS claims**. AM001.00/.01/.02/.08/.10/.11 should consume the result of source registration and anchoring before their respective success gates.

## 8. Open questions requiring measurement

- Can repeated source IDs in the compressed object JSON be represented most economically as plain triples, or is an object-local source dictionary worthwhile? Start with the simpler triples and measure compressed size.
- Measure the cost of maintaining stored **document → object** reverse vectors under large numbers of atoms and multiple `source_id` versions. A `(source_id → object_id, atom_id)` lookup, if later justified, remains an optional **derived** index, not the primary reverse document link or a second canonical atom store.
- Should the default address ceiling remain signed 32-bit for every canonical text, or will any legitimate source require larger ranges? Measure the corpus before widening everything.
- How much text normalization should precede anchoring without obscuring page, paragraph, layout or quotation context? Freeze the policy and compare recovery rates.

**Design principle:** fine-grained atom → source-span citations and coarse-grained stored document → object reverse vectors jointly support bidirectional navigation. Neither the link pair nor its successful reconciliation establishes semantic fidelity, independent corroboration or world truth.

For tables, images and timed media the [CR-07 research dossier](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#route-cr-07) asks whether a versioned locator retains the unit, legend or attribution needed to support the assertion. LR68, LR92 and LR93 in the [literature register](RELATED_RESEARCH_AND_REFERENCES.md#living-register) supply comparison formats. The existing text-span proposal above retains its stated scope.
