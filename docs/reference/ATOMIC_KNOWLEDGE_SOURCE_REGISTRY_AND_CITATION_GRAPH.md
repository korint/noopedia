# NOOPEDIA — Atomic Knowledge, Source Registry & Citation Graph
**Operational documentation addendum V4.7 · 2026-10-22**

**Status:** **INT-03 is independently `ACCEPTED` and closed.** The frozen durable semantic contract remains `AKS-S1-F1 0.2.0`, with the accepted 860-record canonical reference at seq-1 head `afdfb88b75c1fb6a71becb257bf4379e802d4c499ced0c8794ae98834089b608`. PostgreSQL deployment-equivalence, S3 native semantic/current projections and the S4/F5a trust boundary are accepted. INT-04 S1 is now authorized for revision ingestion, exact invalidation, selective recompilation and human review. The durable semantic model itself remains frozen; production object storage, HA/DR, publication rollout and legal deletion across backups remain later operational gates. See `INTEGRATION_STATUS_2026-10-22.md`, `INT03_S4_F5_ACCEPTANCE_2026-10-22.md`, `V4_8_INT04_SCOPE_RU.md`, and `INT04_S1_AGENT_PROMPT.md`.

## 1. Principle
A proposition is not a document, a source assertion is not verified reality, a URL is not an archived version, and a quotation of a source is not independent corroboration. Preserve each distinction through extraction, reconciliation, compilation and publication.

The pipeline has two logically independent functions:
1. **Ingest and accumulate:** authorized documents → immutable captures and versions → source-grounded `SAS_*` and `CIN_*` → identity/reconciliation → propositions and source-origin evidence → versioned knowledge store.
2. **Select and compile:** Article Request → evidence-grounded knowledge selection → WP5 plan/article → WP6 independent source-entailment and reverse completeness → review → eventual versioned commit. News, encyclopedia entries and briefings share the knowledge substrate and differ primarily in selection and composition policy.

## 2. Accepted durable model versus remaining deployment extensions
| Layer | Existing operational/research objects | Proposed durable extension |
|---|---|---|
| Logical source | `DOC_*`, source metadata, `original_url` where supplied | `source_document` with authoritative title, authors, publisher, canonical URL plus URL history |
| Revision | `VER_*`, text hash, publication/retrieval times | immutable `source_version`, declared relationship to other revisions |
| Physical evidence | S1 `snapshot/original.bin`, S2 source segments | `capture_id` and immutable blob store with byte SHA-256, acquisition receipt, media type, rights and retention |
| Assertion | `SAS_*` + exact evidence span | immutable assertion occurrence linked to a particular version and segment |
| Interpretation | `CIN_*` | separately versioned claim interpretation, modality, polarity, time, subject/object identity |
| Reconciled knowledge | WP2 relations, WP3 propositions/packets | stable proposition identity, versioned support edges and review state; never silently merge contradictory claims |
| Source dependence | WP4 origin hypotheses/supplements | typed document-citation graph and claim-specific origin families |
| Publication | WP5 plans/lineage, WP6 ledgers | Article Request, selection ledger, article version and reverse dependency index |

Do not claim a persistent cross-cohort master database, fully resolved citations or archived external originals exist today.

## 3. Suggested normalized records (names and fields are proposals)
- `source_document(document_id, title, authors, publisher, canonical_url, language, created_at)`
- `source_url(document_id, url, url_role, observed_from, observed_until)`
- `source_version(version_id, document_id, publication_time, observed_at, normalized_text_sha256, previous_version_id)`
- `source_capture(capture_id, version_id, blob_sha256, storage_ref, acquired_at, acquisition_url, http_metadata_ref, rights_status, capture_status)`
- `source_segment(segment_id, version_id, offset_start, offset_end, exact_text_sha256, normalization_version)`
- `source_assertion(assertion_id, version_id, segment_id, offset_start, offset_end, exact_quote, extraction_run_id)`
- `claim_interpretation(interpretation_id, assertion_id, subject_ref, predicate, object_ref, temporal_scope, polarity, modality, status)`
- `proposition(proposition_id, proposition_version, normalized_content, status)`
- `proposition_support(proposition_id, assertion_id, interpretation_id, support_type, adjudication_ref)`
- `document_reference(reference_id, citing_version_id, cited_document_id NULL, cited_version_id NULL, literal_citation, cited_url NULL, citing_segment_id, relation_type, resolution_status, evidence_ref)`
- `origin_dependency(dependency_id, claim_scope, from_document_version, to_document_version, dependency_kind, verification_status, evidence_ref)`
- `article_request(request_id, profile, subject, as_of, time_scope, selection_policy_version)`
- `article_selection(request_id, proposition_id, proposition_version, disposition, reason, evidence_refs)`
- `article_version(article_version_id, request_id, compiler_run_id, semantic_verification_ref, publication_status)`

IDs, field types and schema names require design review and migration tests. Keep content-addressed blob hashes distinct from acquisition event IDs: identical bytes can be captured on multiple occasions. A document may have many revisions; a version may have many captures; one proposition may have many supporting assertion occurrences.

## 4. Citation graph: do not mistake reported provenance for inspected evidence
A document B may quote document A without NOOPEDIA having captured A. Record `document_reference` from B's version, including exact B citation span and the literal claimed A reference. Set `cited_document_id` / `cited_version_id` to null until uniquely resolved; **do not synthesize an A capture or claim direct observation of A**.

Distinct questions and statuses (proposed, not WP4 enum):
- `DIRECT_CAPTURE_VERIFIED`: authenticated bytes of the document version were captured; not proof that its assertions are true.
- `CITED_ORIGINAL_UNVERIFIED`: another document names an unavailable or unverified original.
- `CITATION_MATCH_VERIFIED`: cited quotation matches an authenticated original version; not proof of factual truth.
- `DERIVED_REPORT`: supported copying/quotation/dependency edge.
- `DEPENDENCY_UNKNOWN`: evidence insufficient to classify independence.
- `INDEPENDENT_ORIGINS_VERIFIED`: verified claim-scoped independent origins under explicit WP4 policy.

Keep citation edges (`CITES`, `QUOTES`, `SUMMARIZES`, `REPRINTS`, `CORRECTS`, `BASED_ON`) separate from claim-support edges (`SUPPORTS`, `CONTRADICTS`, `UPDATES`, `OVERLAPS`). A citation alone does not entail the cited factual assertion. Two publications drawing from the same original are not two independent witnesses. Missing cited originals never count as verified origins.

**Non-normative evidence note.** The accepted CR‑05/06 lab result (workspace: `research/AM002-REAL-TEXT-DEV/CR05_CR06_SEMANTIC_WHOLE_OWNER_CLOSURE_RU.md`) retained the exact source path in the packet, not in the graph view. An explicitly attested comparison and a derivation of the same order have different provenance and status; two paths into one journal are not two independent witnesses. The reported one-source consistency refusal is not a policy for deleting or falsifying differently sourced claims. If attestations conflict, each retains its source, version, scope, attribution, and evidence path; a shared referent does not merge their provenance. This note establishes no new admission rule or storage contract.

**Cross-source prep (non-normative).** The one S1/F1 result (workspace: `research/AM002-REAL-TEXT-DEV/cross-source-prep/RESULT_EN.md`) read exact `DOC/VER → SAS anchor ← CIN → support` lineage (via `cin_ass` and support's CIN reference), a separate citation-resolution/quote-match path, and claim-scoped origin decisions in verified projections. A reproducible exact reprint and an unknown-origin basis are different from independent evidence. The Q-specific incompatibility record points to both source-version slices and their licensed comparison rule; it is not an admitted source fact. This does not change admission or the frozen model.

The real-source reconciliation (workspace: `docs_work/tests/AM002/RUN_STATE.md#real-cross-source-reconciliation`) preserves separate exact A/B/I, 10 draft locators, 39 distinct reader locators and 140 repeated relation anchors. Anchors identify accessible evidence, not entailment. The early retrospective reuse is a report-level relation, not a verified byte copy; attributed Thomas statements have direct D02 testimony, not newly minted Thomas versions or source spans. Unknown primary-observation overlap remains distinct from positive report dependence. In [separate RC1](../RESEARCH_TESTS_AND_RESULTS.md#real-cross-source-composition-rc1), 39 retained SAS anchors verified exact code-point/UTF‑8 loci in the window and two native `CITATION` links remained unresolved `SOURCE_REFERENCE`s for Thomas; no resolved Thomas `VER`, no asserted verbatim copy path. D03 early-report dependence uses a scoped support-level origin decision, not a citation-resolution verdict. Exact addresses survive the INT‑04 artifact while typed linkage and origin do not. No contract change or generalized rights admission.

[RC2](../RESEARCH_TESTS_AND_RESULTS.md#real-cross-source-composition-rc2) carries exact proof addresses and citation metadata without quote bytes. The bibliography, version digests, byte/code-point intervals and source line mapping survive into the LAB packet; the standalone article uses linked lines rather than embedding original fragments. Direct primary observation is still not licensed by a nested as-cited reference. Resolution is checked offline, separately from P1 support and P2 packet fidelity. Exact-expression design D is unchanged, not implemented by this result.

**Exact content with separate provenance (proposal).** DOC/VER/representation and the SAS anchor are already the authority for a pinned retained text slice. A read-view literal or deduplicated BLOB never subsumes the citing, cited and supporting occurrence identities. A nested report requires its own observed source location; resolved target and full exact checks remain necessary for quote-match. Role (`content`, `representation`, `evidence`) and allowed reproduction are evaluated per use. Neither a short hash nor exact same bytes upgrades source trust, entailment or origin independence. See [hybrid materialization and citation policy](../EXACT_SOURCE_EXPRESSIONS_AND_ASSEMBLY.md).

[RC3 offline](../RESEARCH_TESTS_AND_RESULTS.md#rc2-final-rc3-offline) demonstrates one detached-audit boundary: LLM-facing `[E<n>]` numbers are packet-local, with source and version context visible, but exact CP/UTF‑8 spans, full digests and stable addresses recover from the bound audit. Both variants resolved all 39 occurrences and rejected a wrong map and an unbound handle. This does not generalize across registries, authorize literal use or validate that any particular citation entails the article clause. Two unresolved as-cited targets remain unresolved, not source versions.

## 5. End-to-end source and truth boundary
For each candidate article clause, retain an auditable chain:
`article_version → selection/obligation → proposition → claim interpretation → source assertion → exact segment/offset → source version → capture/blob → original bibliographic metadata`.
If only a secondary source was captured, the chain terminates at that secondary source; any link to an unseen original is labeled *reported, not authenticated*.

**S4 E1 hard requirement:** WP3 canonical proposition and generated article text are **targets/context** for semantic adjudication, never independent evidence of their own truth. The entailment evidence set must be composed of authenticated source spans and explicitly checked external originals. Fail closed on insufficient excerpts, unsupported attribution, scope inflation or unresolved source identity. Preserve the original quote and exact offsets, and do not silently repair inadequate evidence with derived CANON text.

## 6. News and encyclopedia: shared knowledge, different selection
The same source assertions/propositions may feed `NEWS_EVENT`, `ENCYCLOPEDIA`, `TIMELINE`, `BRIEFING` and audio presentations (profiles are proposed). News selection prioritizes event change, time, and attribution; encyclopedia selection prioritizes durable scope and history. Every selection decision must have an explicit inclusion, exclusion or withheld disposition. Re-ingesting NOOPEDIA's own generated articles must preserve their full derivation graph and cannot create independent corroboration.

## 7. Work plan and acceptance
- **INT-01 S4 E1:** **CLOSED — ACCEPTED_WITH_LIMITATIONS** (independent bounded audit, 2026-10-18). The original `SRC + CANON` self-attestation was eliminated; 17/17 adjudications used source-only premises, yielding 6 `ENTAILED`, 10 `NOT_ESTABLISHED`, 1 ambiguous. This does not prove real-world truth or independent sources; do not reopen this corrective loop absent a new material reproduction.
- **INT-02:** define and demonstrate cross-cohort selection over **separately authenticated immutable snapshot indexes** before a permanent master database exists; preserve full provenance without re-extracting stored claims; demonstrate two output profiles. This can be a bounded prototype, not a claim of durable global storage.
- **INT-03:** implement and independently verify durable document/version/capture/`SOURCE_REFERENCE`/`DOCUMENT_LINK` registry, immutable blobs, claim supports, staged knowledge commit, optimistic CAS, migration, retention/rights and rollback. Durable cross-cohort operation requires this gate.
- **INT-04:** revision ingestion, source correction, dependency invalidation and recompilation without destructive rewriting.
- **INT-05/06:** labeled pilot, human review, publication governance and production controls.

Acceptance cases: (1) same URL changed content creates a new version; (2) identical bytes from two URLs deduplicate blobs but not acquisition events; (3) B cites inaccessible A without fabricated A evidence; (4) verified quotation from A does not certify factual truth; (5) two reprints do not increase independent-origin count; (6) one assertion reused in news and encyclopedia without re-extraction; (7) source correction invalidates dependent drafts only; (8) tampered capture/manifest is rejected against independent trust anchor; (9) no WP3 CANON self-certification; (10) frozen WP1–WP6 remain byte-identical.

## 8. Documentation precedence
This addendum specifies **new desired behavior**. Existing accepted research manifests and executable schemas control present runtime behavior. Historical v4 statements about readiness are snapshots from 2026-10-16, not current acceptance claims. Update the implementation only via separate tasks and independent audit; no implied schema migration or code change in this documentation release.

## 9. v4.2 — Three distinct source objects, one evidence trail

The distinction is **mandatory in the proposed new contract** and must not be retrofitted by rewriting accepted S1/S2/S4 artifacts:

| Entity | Identity / definition | Cardinality and invariant |
|---|---|---|
| `source_document` / `DOC_ID` | One *logical* authored work/article, independent of URL changes or future edits. Preserve title, authors, publisher, language and observed URL history. | `DOC 1→N VER`; title is **bibliographic metadata**, never inferred from a slug as fact. |
| `source_version` / `VER_ID` | A specified edition/revision of one document, with extraction text digest and explicit normalization/decoder. | `VER N→1 DOC`; publication time may differ from observation/acquisition time. |
| `source_capture` / `CAPTURE_ID` (alias proposal `SNAPSHOT_ID`) | One retrieval/acquisition event, including provenance, rights and verification state, referencing an immutable raw blob *if actually retained*. | `VER 1→N captures`, or capture held unassigned until resolution; identical blobs may be reused by captures **without collapsing the acquisition events**. |
| `archive_blob` / `BLOB_SHA256` | Physical bytes of a stored object (e.g., S1 `snapshot/original.bin`); digest on **raw bytes**, not normalized text. | Content-addressed dedup; do not deduplicate acquisition provenance or rights on hash alone. |
| `source_segment` / `SEG_ID` | Version-bound slice of exactly specified text representation. | Record source version, digest, normalization version and offset coordinate system. |
| `source_assertion` / `SAS_ID` | What **one captured source says**, anchored in a version/spans; not an unqualified fact. | `SAS → VER + evidence`; a support edge may connect many assertions to one proposition. |
| `claim_interpretation` / `CIN_ID` | Typed reading of assertion (predicate, identity, time, negation, modality, attribution). | Interpretation may be replaced/versioned without rewriting original assertion. |
| `proposition` / `SPP_ID` or durable ID | Normalized claim with multiple, possibly conflicting support occurrences and versioned decisions. | **M:N** to assertions via `proposition_support`; no unique `source_url` as a substitute for evidence. |
| `source_reference` / `SOURCE_REFERENCE_ID` | **Bibliographic target mentioned in a captured document** (may not have a `DOC_ID`, full text or capture). | Stable tentative referenced-work record, title/URL/author as **reported in the citing source**, with unresolved/resolved/candidate identity evidence. |
| `document_link` / `DOCUMENT_LINK_ID` | **Observed occurrence of one document/version citing or deriving from another target**. | `citing VER → source_reference`; optional, evidence-backed resolution to target `DOC/VER`; relation type & span belong to *citing* version. |

`SOURCE_REFERENCE_ID` and `DOCUMENT_LINK_ID` are new proposed identifiers, not current S2 identifiers and not aliases for `SAS_ID`. The v4.1 `document_reference` proposal can migrate to `document_link` **only through an explicit adapter/migration**: copy its literal citation and citing-version anchors, map bibliographic targets to `source_reference`, then preserve old IDs as external aliases. Do not assume a completed rename or invent historical IDs.

**Title gap in current data:** `source_documents` currently uses `slug`, `publisher` and `original_url`; S1 `rights.title` may carry a title. In the future authoritative `source_document.title` store the verified/attributed display title, its source (`page_metadata | rights_metadata | manual_review | other`) and confidence/unknown reason. A filename, slug, or generated article title must not silently become a verified original title.

## 10. v4.2 — Proposed normalized extensions and constraints

The record names in §3 are illustrative. Refine them rather than interpreting the example JSON as the storage layout:

```text
source_reference(
  reference_id PK, reported_title NULL, reported_authors NULL,
  reported_publisher NULL, reported_url NULL, reported_publication_time NULL,
  referring_evidence_ref, resolution_state, resolved_document_id NULL,
  resolution_evidence_ref NULL, resolution_policy_version NULL
)
document_link(
  link_id PK, citing_version_id FK NOT NULL, reference_id FK NOT NULL,
  citing_evidence_span_id FK NOT NULL, relation_type,
  cited_version_id NULL, evidence_status, match_evidence_ref NULL,
  dependency_status, policy_version, reviewed_at NULL
)
source_capture(
  capture_id PK, version_id NULL, blob_sha256 NULL,
  storage_ref NULL, acquisition_url, resolved_url NULL, acquired_at,
  response_metadata_ref NULL, rights_status, retention_policy_ref,
  capture_status, receipt_digest NULL, normalization_input_hash NULL
)
source_evidence_span(
  evidence_span_id PK, version_id FK NOT NULL, assertion_id FK NULL,
  normalized_content_hash NOT NULL, normalization_version NOT NULL,
  offset_unit NOT NULL, start_offset NOT NULL, end_offset_exclusive NOT NULL,
  exact_quote NOT NULL, exact_quote_sha256 NOT NULL,
  related_segment_ids, span_coverage_policy_version, context_ref NULL
)
```

Additional design rules before freezing DDL:

1. `DOC_ID` and `VER_ID` are identity assertions governed by a resolution policy, **not automatically SHA hashes**. Two URLs with identical raw bytes still have separate retrieval records; whether they are the *same logical document* requires identity evidence. Two captures of the same logical revision may have different HTML containers: preserve raw capture hashes and the normalization/edition decision separately.
2. A capture can be registered **before** its document-version identity is resolved; no fabricated `VER_ID` just to satisfy a foreign key. A captured byte stream with missing rights or absent stored bytes may remain `UNAVAILABLE` / `METADATA_ONLY`; never label it `DIRECT_CAPTURE_VERIFIED` if authenticated source text is unavailable for adjudication.
3. Source text used for entailment must trace through `VER_ID` to the *specific normalized content hash*, normalization algorithm/version and one or more independently authenticated captures. If lawful retention is limited, record the restriction and mark the resulting evidence capabilities honestly; do not imply indefinitely replayable quotation evidence.
4. The *raw* blob SHA-256, *normalized* source text SHA-256, *exact quote* SHA-256, and *expanded source context* SHA-256 are different checksums for different byte strings. Record representation, encoding and offset unit (e.g., Unicode code points versus UTF-8 bytes); never reuse offsets across representations without an explicit verified mapping. Intervals are `[start,end)`.
5. Evidence may intersect several segments. Compute `overlapping_segments` from interval intersection and preserve original `listed_segment_ids` separately when migrating S2. **The independent E1 audit noted four source assertions with non-exhaustive `segment_ids` lists** while their overall text/span/hashes remained correct. Do not rewrite the sealed original lists or assume they are exhaustive.
6. `source_context` expansion, when present, is bounded, fully sourced from authenticated original `VER` text, with start/end/hash and policy version. It **cannot** be reconstructed from `CIN/SPP/CANON`, an LLM-generated explanation, or a quoted but unavailable external document.
7. `proposition_support` references a specific interpretation **version**, assertion/span/capture lineage and support relation (`SOURCE_REPORTS | SUPPORTS | CONTRADICTS | UPDATES | OVERLAPS`). It does not imply the proposition's truth or independent corroboration. Contradictions and revision history are append-only and time-scoped.
8. A `CITATION_MATCH_VERIFIED` link must record which captured original **version**, source span and exact quotation was compared against the citing text; do not infer equivalence of the *whole article* or authorship from a short match. A reported link can resolve to a `DOC_ID` without verifying its textual citation.
9. Preserve content/identity/policy hashes across cohort boundaries and provide a migration crosswalk for legacy `DOC/VER/SEG/SAS/CIN/SPP` IDs. `archive://sha256/...` is an example storage URI, **not evidence that a blob exists** until repository receipt, bytes and an independently retained expected digest check out.

## 11. v4.2 — Provenance axes are NOT one status enum

The six names proposed in v4.1 and in design discussions express **different predicates**. They should not be alternatives in one `status` column:

| Axis | Examples (proposed, not live WP4 enums) | What it actually verifies |
|---|---|---|
| Acquisition / byte authenticity | `DIRECT_CAPTURE_VERIFIED`, `CAPTURE_UNAVAILABLE`, `CAPTURE_UNVERIFIED` | Whether *this* version's captured bytes are authenticated and retained/accessibly verified. |
| Citation resolution / text match | `CITED_ORIGINAL_UNVERIFIED`, `CITATION_MATCH_VERIFIED`, `CITATION_MISMATCH`, `REFERENCE_UNRESOLVED` | Whether a cited original is identified and an attributed quote is textually matched. |
| Document dependence | `DERIVED_REPORT`, `DEPENDENCY_UNKNOWN`, `DEPENDENCY_SUPPORTED`, `DEPENDENCY_REJECTED` | Whether B derives reporting from A; relation is claim- and evidence-specific where appropriate. |
| Claim-scoped source origin | `INDEPENDENT_ORIGINS_VERIFIED`, `DEPENDENCY_UNKNOWN`, `INDEPENDENCE_NOT_ESTABLISHED` | Whether independent origin families exist for the **particular claim**, under a versioned WP4 policy. |
| Claim epistemics | `SOURCE_ATTESTED`, `ENTAILED_BY_SOURCE`, `NOT_ESTABLISHED`, `CONTRADICTED`, `REVIEW` | What the evidence says *and whether the compiled sentence is justified*, not objective truth. |
| Admission/visibility | `WITHHELD`, `BLOCKED_STRUCTURAL`, `REVIEW_REQUIRED`, `APPROVED`, `PUBLISHED` | Publication policy decision, independent of source or citation match. |

An implementation may instead use typed columns and controlled vocabularies; names are **design candidates**, not migration-ready enums. Existing WP4 `DEPENDENCY_UNKNOWN` retains its current contract; a new graph must not reinterpret it as verified independence. A `CITATION_MATCH_VERIFIED` quotation does **not** verify factual truth, and `DIRECT_CAPTURE_VERIFIED` does **not** prove the source's factual reliability.

**Example — B reports A but A is missing:** persist captured B (`DOC_B/VER_B/CAPTURE_B`), an `SAS_B` for the *attributed statement*, `SOURCE_REFERENCE_A` with reported metadata, and `DOCUMENT_LINK_B→A` anchored to B's exact span with `CITED_ORIGINAL_UNVERIFIED`; leave A's `DOC_ID/VER_ID/CAPTURE_ID` unresolved until independently found. Do **not** manufacture direct A support for the claim. If a real A later arrives and the quotation matches, record the matching event/version but do not retroactively turn B into an independent corroborating origin.

## 12. v4.2 — E1 audit closure as an evidence boundary

The independent audit dated 2026-10-18 reports (bounded scope): source-only premises `('SRC',)` for all 17 real Qwen3.8-27B calls, all premises reconstructed from authenticated source spans, 6 `ENTAILED`, 10 `NOT_ESTABLISHED`, 1 ambiguous, and six `CERTIFIED` source-supported clauses. Archived E0 had fed `SRC + CANON` to the judge. The E1 change corrected that self-certification mechanism. WP5 `G8_UNGROUNDED_CONJUNCT` remains blocking; WP4 `DEPENDENCY_UNKNOWN` remains for 17/17; the selection/obligation denominator remains 17; `published_correctness` and `selection_completeness` are **separately computed dimensions** (both 6/17 in this fixture).

**Bounded limitations must travel with the status:** full server replay/pytest were inspected in provided logs, **not independently executed** in the exported environment, which lacked complete Factory/WP5/WP6 dependencies; four inherited S2 assertion segment lists are non-exhaustive; internal label identity (`PH1`, `R1`, etc.) has a distinct deterministic verification boundary. `CERTIFIED` means source-supported within the tested rubric, **not independently verified historical truth**. No automatic publishing/production commit was performed. No further E1 correction is required absent a **new reproducible critical defect**.

## 13. v4.2 — Storage and cross-cohort reuse protocol (historical design framing; partially implemented by accepted INT-02/INT-03)

1. **Capture/registry admission:** register acquisition receipt, rights, raw blob digest, source version, normalization, stable title/URL history and citation occurrences; withhold unverifiable or unauthorized material.
2. **Extract once per authenticated version and extractor-policy fingerprint:** keep immutable source assertions and interpretations, preserving superseded readings; idempotent jobs do not duplicate occurrences or blindly collapse distinct documents.
3. **Reconcile in a declared identity/WP2/WP3/WP4 snapshot:** a durable knowledge occurrence may be reused in future cohorts, but support/origin decisions must carry the exact input/policy/version that justified them. Reassess decisions invalidated by new sources or changed graph/policy; this does *not* mean re-extract an unchanged archived source by default.
4. **Article Request → Knowledge Selection:** produce a committed immutable selection ledger with included/excluded/withheld candidates, reasons, time scope, origin scope and complete original obligation denominator. No cherry-picking denominator from printed units.
5. **Compilation and gate:** compile only selected evidence-backed knowledge; retain WP5 `G8_UNGROUNDED_CONJUNCT`, source-only WP6 E1 entailment, independently calculated `published_correctness` / `selection_completeness`, explicit `REVIEW/WITHHELD/NOT_ESTABLISHED` and source-origin uncertainty.
6. **Persistence:** staged write set → operator/review admission → CAS commit → article version/projection with reverse dependency indexes; no LLM writes to master. Existing snapshots and sealed runs are immutable; reruns do not silently heal or re-sign tampered files.

At V4.2 this section described future work. By V4.4, INT-02 reuse and INT-03 S1/S2 durable semantics/deployment-equivalence are independently accepted with limitations; the protocol remains useful as historical design rationale, while current status is governed by §§17 and `INTEGRATION_STATUS_2026-10-20.md`.

## 14. v4.2 — Detailed acceptance additions (historical gate definitions; current status recorded in V4.4)

- Captured source B cites unavailable A: B's quote is authentic **as B's assertion**; no synthesized A capture; A adds no verified origin, and B's claim does not silently inherit A's authority.
- Multiple citation occurrences or revisions of B pointing at one A retain **separate citing spans**; a later verified match of A never invents B's independence.
- Changed bytes at the same URL produce an auditable new capture and, when applicable, new version; changed URL with same bytes preserves observed link history without inventing document identity.
- Two captures of byte-identical material deduplicate raw blobs but preserve both retrieval receipts, rights and observed URLs.
- Capture→normalized text→evidence span can be reconstructed with UTF-8/code-point mapping; cross-segment assertions persist all **computed overlapping segment IDs** and the unchanged historical list, with mismatch reported.
- `SOURCE_REFERENCE` resolves to a `DOC` with explicit provenance, no loss of literal citation or unmatched candidates; a citation match with a wrong edition must not certify the correct one.
- One proposition supported by multiple `SAS` from different `DOC/VER` and cohorts retains all support edges and WP4 claim-scoped dependence; two reprints are one origin at most, and often `UNKNOWN`.
- An unchanged authenticated assertion is selected for two distinct article profiles without running source extraction again; absent or invalidated origin evidence is reviewed, not rubber-stamped.
- A source correction causes selective invalidation and versioned recompilation while old documents, captures, source spans, decisions and articles remain replayable.
- Tampered blobs/manifest/extracted text and any model-facing non-`SRC` premise fail before semantic certification; an offline replay cannot self-repair, silently regenerate, re-sign, or invoke the model.
- A compiled article with a G8 conjunct or unexplained missing obligation stays blocked despite `ENTAILED` labels on some clauses, and both coverage metrics remain separately auditable.

## 15. Historical open contract choices before INT-03 schema freeze (resolved/frozen by S1/F1 unless explicitly carried forward)

Record decisions and rationale in `V4_2_DECISIONS_AND_OPEN_QUESTIONS_RU.md`: title provenance and precedence; whether `DOC_ID` can be assigned before citation identity resolution; normative offset units and normalization policies; mapping raw captures to normalized revisions; identity of citation occurrences vs targets; rights/retention/delete and the conditions for verifiable source evidence; origin-family policy versioning; and explicit migration tests. These are **not** grounds to reopen accepted INT-01 S4 E1.

## 16. v4.3 — INT-02 closure and INT-03 S1 design authorization (historical status snapshot)

INT-02 S1 independently demonstrated bounded reuse of already extracted knowledge from multiple authenticated cohorts and is closed `ACCEPTED_WITH_LIMITATIONS`. Therefore AK09 has operational precursor evidence: the same underlying atomic knowledge substrate can feed distinct NEWS and ENCYCLOPEDIA Article Requests without re-extracting unchanged sources. This does **not** make the snapshot index the durable master.

INT-03 S1 must now turn this proposal into a schema and transaction contract that can be independently audited before permanent writes are authorized. Required design outputs include:

- entity/relationship definitions and lifecycle rules for `DOC`, `VER`, `CAPTURE`, `BLOB`, `SAS`, `CIN`, `SPP/proposition`, `SOURCE_REFERENCE`, `DOCUMENT_LINK`;
- stable-ID and migration/crosswalk policy preserving old accepted IDs and cohort provenance;
- exact evidence coordinate/normalization contract and computed segment overlap semantics;
- bibliographic identity resolution with explicit ambiguity and reversible merge/split decisions;
- content-addressed raw storage separated from capture/acquisition metadata and rights/retention state;
- M:N proposition-support and claim-scoped origin/dependency/conflict/update records;
- reverse-dependency invalidation;
- staging/validation/review/CAS/receipt/projection transaction boundary;
- immutable audit/replay and external trust-anchor rules;
- adversarial validation of AK01–AK14 on an isolated disposable store.

Do not migrate a production master, rewrite sealed INT-01/INT-02 runs, or begin publication/deployment in S1. The exact database technology is an engineering choice to be justified against these invariants.

## 17. v4.4 — frozen durable contract, accepted PostgreSQL carrier, S3 projection frontier

INT-03 S1/F1 closes the semantic/storage contract at `AKS-S1-F1 0.2.0`; INT-03 S2/F1 closes PostgreSQL 16 deployment-equivalence with limitations. The accepted PostgreSQL carrier preserves the same 860 canonical records and accepted seq-1 head as the frozen reference. The first S2 candidate is superseded after the trigger+mutable-catalog-repin bypass; F1 moves the expected PostgreSQL 16 schema/catalog digest into package-authenticated code.

S2 intentionally does not implement a second native semantic engine. Typed/current state is reconstructed through the frozen S1/F1 oracle for bounded equivalence. INT-03 S3 therefore owns the next layer: native PostgreSQL projections/current selectors for capture assignment/source eligibility, citation resolution/quote eligibility, publication time, SAS/CIN/SPP support, WP4 dependency/origin, rights/availability, reverse dependencies and stored selection lineage.

Canonical ledger, receipts and external expected head remain authoritative. Native projections are derived/rebuildable and must be record-level equivalent to the frozen oracle, incrementally maintained, reproducible by a clean full rebuild and independently verifiable without repair. Production trust/roles/off-host anchors are not part of S3.

## 18. v4.5 — S3 closure and S4 production trust boundary

INT-03 S3/F1 is independently `ACCEPTED`. The accepted native PostgreSQL semantic state preserves the frozen `AKS-S1-F1 0.2.0` meaning across 860 canonical records and 3927/3927 record-level checks, with dependency identity over the S1/F1 + S2/F1 runtime closure. No further semantic-store redesign is authorized by this status.

INT-03 S4 wraps this accepted store in a production-shaped trust boundary. It must separate runtime writer authority from verifier/signing authority, attest security-relevant PostgreSQL roles/memberships/ownership/ACL/default-ACL/function-security state, and anchor the accepted store head outside PostgreSQL with an independently held signing key and chained external history. Citation/support/origin semantics do not change in S4.

A database rollback to a previously valid state may remain historically verifiable but must not pass as current when a newer independent anchor exists. The normal writer cannot define the expected latest anchor or sign arbitrary self-reported digests. If independently accepted, S4 closes INT-03 and the next work moves to source-update invalidation/review.

## 19. V4.7 — final S4 trust-identity gate (historical)

The durable knowledge model and native PostgreSQL semantic projections are frozen; F4 is not a schema or epistemic redesign. The remaining trust invariant is that an authorized signer rotation must bind the **cryptographic identity** of the activated key, not merely its key id. The retiring-key-signed lifecycle transition must carry the activated public-key fingerprint (or equivalent immutable public-key digest), and authority advancement must verify exact equality against the live key record and the candidate anchor signer. The authority witness should bind the exact signed-anchor identity so signature-only substitution cannot preserve the witnessed value.

Lifecycle rotation is itself authority-bearing behavior and therefore must pass the frozen S4 CODE/DEP identity gates **before** any trust-root/history mutation or transition signing. A failed gate must leave authority and mirror lifecycle state unchanged. These rules do not change `DOC/VER/CAPTURE/BLOB/SAS/CIN/SPP`, citation semantics, WP4 origin semantics or output-profile selection. After independent F4 acceptance, INT-03 closes and INT-04 owns source-version updates, reverse-dependency invalidation, affected knowledge selections/article plans, selective recompilation and human review.



## V4.8 — INT-03 accepted; INT-04 update lifecycle active

INT-04 must reuse the existing `invalidation` object, native `dependencies` reverse index and `selection_lineage` rather than create a second dependency architecture. Existing reverse closure gives exact consumers of already-known inputs at an authenticated prior read version. It is **not** sufficient for newly relevant information: changed/new propositions also require bounded forward candidate/selection discovery, or an explicit review hold when that discovery cannot be completed safely.

The first INT-04 implementation is deliberately small: append a new source version only when authenticated content changes; derive changed semantic state through the existing pipeline; record exact impact; recompile affected outputs only; run existing verification; record an append-only human disposition; and create a new output version without overwriting the old one. UI, distributed queues and generic workflow infrastructure are deferred.
