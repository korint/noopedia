# Noopedia — Research Tests and Recorded Results

The R2 EXP-09–20 files are included. References to AM002 reports, model transcripts, handoffs and review records identify internal evidence unless a public copy is linked. [Evidence availability](#evidence-availability).

## Purpose

Noopedia investigates whether knowledge can be separated from the order of its source text, accumulated across versions and reconstructed for different questions without losing meaning or documentary support. The studies below test different parts of that hypothesis. A structural check can establish that a reference resolves. An independent question is whether it resolves to the intended observation and whether the final sentence preserves its scope.

[Start here](START_HERE.md) introduces the design. [Project status](PROJECT_STATUS.md) summarizes current limits. [Research notes](research/README.md) provides worked cases. See [evidence availability](#evidence-availability) for the distinction between summaries and reproducible packages.

| Evidence | What it tests |
|---|---|
| [R2 language studies, EXP-01–20](#r2-studies) · [replay EXP-09–20](../research/NOOPEDIA-R2-EXP-09-20/README.md) | Deterministic readers, alternative encodings, minimal changes, provenance and revisions. No model calls. |
| [Earlier value research](#atom-language-review) · [AUTO-RECON-01](#auto-recon-01--r6-review-and-rc1-finalization) | Archived model outputs, cross-model reconstruction and separate offline tests of the working syntax. |
| [AM002 reconstruction](#rt-recon-04) · [EXP-24–28](#am002-exp24-exp28) · [EXP-33 and ARCH-01 synthesis](research/am002-exp33-arch01-consolidated-findings.md) | Source coverage, packet availability, readback and fidelity of generated text under particular experimental contracts. |
| [ASTRA-R2](#astra-r2-results) · [proposed follow-up tests](research/astra-r2-followup-tests.md) | A separate November review and a research plan, not the December language series. |
| [TS001](#ts001--cross-source-knowledge-to-narrative-assembly) | Planned cross-source narrative comparison; no results. |

Each entry retains its original denominators, version and disposition. `ACCEPT_SCOPED` applies only to the reviewed evidence. Replaying a saved output is different from generating a new answer or independently judging its meaning.

<a id="atom-language-review"></a>

## Value architecture and atom specification · 11–12 December 2026

Can writers represent related observations in one atom while preserving the address, evidence and meaning of each component? The ACCUM-02 trials used model-generated packets. The later value reviews used deterministic conversions and authored examples. A successful conversion does not establish how a model would use the new spelling.

| Material | Observed result and scope |
|---|---|
| ACCUM-02/R1 | Initial run yielded three original responses and two admitted packets. The follow-ups bring this to five outputs including the Qwen retest, three admitted packets. The two Qwen attempts failed on form and then missing roles |
| ACCUM-02/R2 | Three returned writer packets with four admitted roots. All three used `population` with `applies`. None preserved the name as its own assertion. One preserved the city classification. The fourth writer was unavailable |
| ACCUM-02/R3 | Four writers processed the same Norven source: 12 admitted roots, 16 verified component readbacks and four cross-model reconstructions. The model-facing grammar used `parts` and typed scalar objects. These counts describe execution, not a semantic grade. |
| First value review | Moving a keyed component map from `parts` to `v` can preserve its contents. An untagged choice between a map and a scalar object permits collisions. The inverse alone cannot choose the semantics of a group |
| VG1 | 85 named offline checks passed. One test reconstructed 41 historical parsed trees after structural conversion. A separate test checked the converted four original R3 candidates and one pressure-study candidate. |
| 11 December consolidation | A separate replay reproduced the output of 176 named checks byte for byte. They include expected refusals and counterexamples. The tested proposal used keyed groups and seven scalar tags. |
| 12 December documentation | The first edition tested ten constructor keys, annotation placement and selective retrieval with offline examples. The second review adds the proposed reference to a whole expression and verifies the contrast between decision revisions. |

### Independent check of the earlier evidence

The second review on 12 December verified 142 checksums in the original collection, 12 in the VG1 manifest and 17 in the 11 December consolidation. The VG1 driver in a disposable directory reproduced the 85-check result file and its 72 control packets byte for byte. The earlier review script reproduced the 176-check result file byte for byte. Its controls include expected failures. Neither script exercised the proposed `atom` reference.

The archived R3 writer responses and component readbacks agree on 12 roots and 16 distinct addressed reads across four packets. Four original reconstruction texts survive. Each writer preserved the subject, name, class and both dated counts, but the four writers chose different population keys. The archived requests establish the source seen by the writers; a separate source file referenced by the review was absent from the export. These original requests, readbacks and model outputs are not distributed with the R2 study scripts.

Converting the four archived writers to the teaching packet gives the same bindings after retaining a key correspondence. In the first edition's isolated comparison, holding the group layout constant while changing scalar syntax reduced each 636-byte compact rendering to 554 bytes. Individually marked exact and approximate quantities grew by 12 bytes. Earlier disposable checks of the constructors, 34 scope checks and 26 support and retrieval checks reproduced their saved outputs. A historical reader used “reported population”. Whether removing that cue would affect subsequent readings remains untested.

### Corrections after the second review

| Earlier difficulty | Resolution and distinguishing example |
|---|---|
| Several documents offered competing lists of fields | [One grammar](ATOM_SPECIFICATION.md) defines current writing. The broader design catalogs describe candidate ideas, the storage sketches describe physical representations and each preserved experiment uses its dated contract |
| A decision was treated as if it required an address inside a qualification | A standalone CONDITIONAL can be the target of an objection. The archived RC1 Sol pressure example also used separate assertions at `a16–a18` for the pair and its individual evaluations, with separate reading objects |
| A challenge could lose the reviewer’s agreement or point to a later rule | Give the agreement and the challenge separate warrants. Bind the target in its historical view and rebind short handles when projecting two revisions. A current handle by itself can silently identify the wrong decision |
| A prohibition on one negative sign over a collection could be bypassed by unary NOT | Use an explicit proposition in a logical operand. A sequence of readings may still be an argument of a single event |
| A source-level reference could be mistaken for an atom reference | Distinguish the version of a work, an occurrence, an interpretation, a normalized proposition and a root at one revision. A reviewer can identify an item without establishing personal inspection of the original report |
| Mandatory object classification and optional domain assignment were conflated | A supported broad template and specific type are required for an admitted object. A local extraction can be incomplete. Discipline membership requires its own warrant |
| A single observed value was sometimes treated as requiring delivery of a complete series | Resolve all eligible matches in the question’s scope, then close dependencies. A request about an ordinal may need its order witness. A citation error in a new binding does not invalidate previously warranted readings |

### Documentation controls for this revision

The tests use authored examples with stipulated support and object identities. They are small offline checks of selected invariants. Separate denominators prevent treating a collision matrix, a source comparison and a semantic witness as one accuracy measure.

| Material | Procedure and result |
|---|---|
| 20 fenced JSON examples | Decoded the specification’s one root, 11 worked blocks, five scope examples and three domain examples with duplicate-key rejection. Checked the fields and positions exercised by each, including partial examples in their stated context |
| 11 single-key witnesses and 55 conflicts | Accepted one witness for each constructor and refused each unordered pair of two different constructor keys. A separate duplicate with an escaped key also failed. The earlier 45-pair result covers only the original ten keys |
| 40 focused assertions | Tested the three target kinds, revision binding, changing a packet handle, missing targets, evidence separation, negation, grouping, ordinal loss, singleton growth, overlapping aliases and withdrawal. A deliberate stale handle reproduced the wrong-revision error. Assertions include designed counterexamples |
| Source use and arithmetic | Checked each dated binding against the original R3 writer objects, the two distinct coordinate pairs, CODATA last-place uncertainty, the exact fraction and the position of the calendar approximation marker |

**Revision-binding counterexample.** In the [commission packet](ATOM_WORKED_EXAMPLES.md#committee), the forward dependencies of `a4` are `a2` then `a1`. An explicit agreement question additionally needs `a3`. Add `a5` and then assign the new rule the short name `a2` in a new view. Give the first rule `a9`. Without rebinding the objection, a syntactically valid reference now points to the conjunction. Rebind the historical target to `a9` and the single premise is recovered. Omit the old rule and the historical answer becomes incomplete. This exercise demonstrates why revision binding is needed even with short names.

**Limits.** The R3 trial used one controlled source. The offline checks exercised neither a full admission and accumulation service nor a language model. Shorter examples do not imply shorter prompts: the 11 December draft reduced the writer instructions from 16,484 to 15,275 UTF-8 bytes but increased the reader instructions from 8,856 to 13,874. A proposed follow-up would retain shared semantics while limiting each role’s instructions to the operations it performs.

**Edition identity.** The 11–12 December reviews concern earlier documentation snapshots. The historical acceptance record names `NOOPEDIA-CANON-2026-12-10-RC1`; the review exports did not authenticate the Git target. These controls describe the reviewed examples, not a new verification of every subsequent edition.

[Constructor examples](ATOM_VALUE_CONSTRUCTORS.md) · [Scope and qualifications](ATOM_SCOPE_AND_QUALIFICATIONS.md) · [Evidence and retrieval](ATOM_EVIDENCE_AND_RETRIEVAL.md)

<a id="r2-studies"></a>

## R2 atom language · EXP-01–20 · 12 December 2026

**Question.** When two expressions convey the same knowledge, can a reader recover the same answer? When one role, target, condition or source changes, does the answer change in the right place and only there?

**Method.** The R2 language series used deterministic, task-specific writers and readers, prepared answer keys and simulated revisions. No language model ran. The test families, grammars and answer keys were designed together. Results concern those tasks, not unconstrained extraction or interoperability. EXP numbers in this section belong to R2, not to AM002.

**Reproduction.** The [EXP-09–20 research package](../research/NOOPEDIA-R2-EXP-09-20/README.md) includes the [study review](../research/NOOPEDIA-R2-EXP-09-20/NOOPEDIA_EXP_09_20_REVIEW.md), [offline casebook](../research/NOOPEDIA-R2-EXP-09-20/NOOPEDIA_EXP_09_20_CASEBOOK.html) and [recorded summaries](../research/NOOPEDIA-R2-EXP-09-20/results/summary.json). With CPython 3.12, its standard library including SQLite and a UTF-8 environment, run from the project root:

```sh
cd research/NOOPEDIA-R2-EXP-09-20
sha256sum -c SHA256SUMS
python3 -B -S run.py --verify
```

The first check verifies the recorded files. The second regenerates 15 result files in temporary storage and compares them byte for byte. The replay uses a saved baseline of 710 earlier packets and views; it does not rerun EXP-01–08. The archived validator observation in the package concerns the documentation snapshot available to that study, not the current registry.

### Starting evidence

The R2 structural probe matched all 388 labelled decisions: 127 passes, 234 refusals and 27 holds. Twenty wrapped examples from the second documentation review passed. Fourteen meaning-changing variants passed syntactic checks and failed their respective answer checks. Three holds involved a value link resolving to a whole collection under ambiguous scope. The numeric study compared 4,860 deliberately chosen strings with independent digit accounting. The earlier helper could round before testing width. The revised probe agreed with the independent counts at three arithmetic precisions.

The public-source study used 42 primary selections. Its first pass read 39 and matched 104 of 109 lexical expectations. Five of 14 deliberate meaning or evidence changes escaped those checks. Three repaired extractions, two additional treatments of earlier documents and a wildlife selection are represented in the 45 saved cases. Source-grounded coverage, structural eligibility and prose quality require separate judgments.

### R2 EXP-01–08

The designated specialist reader for each task recovered the selected answers for all 505 primary inputs across 255 groups and 709 roots. The controls below test what the same structural checks, rendering procedures or reduced scoring rules could miss. Inputs from the same group are related cases, not independent samples.

| Study | Material | Discriminating result |
|---|---|---|
| 01 · Multiple representations | 20 sets, 80 inputs | Integer-pixel rendering retained only 21 of 46 magnitudes |
| 02 · Mathematics | 30 formulas | All 30 altered operations passed syntax and failed execution checks |
| 03 · Procedures | 20 procedures | 10,911 executions. Reordering steps changed one result from 21 to 462 |
| 04 · Space and graphs | 25 networks | 550 path questions. Cost alone missed six of 25 modifications |
| 05 · Logic | 100 pairs | The chosen finite models distinguished all pairs. Dropping quantifier order collapsed seven |
| 06 · Historical readings | 10 objects | A latest-only policy missed 15 of 34 historical queries |
| 07 · Languages | 30 sets | The 30 three-language comparisons agreed and 30 changed statements remained distinguishable |
| 08 · Special representations | 20 examples | Distinct notations produced identical sound or identical rendered pixels |

For the New York population comparison only three of nine original writer and reader combinations were complete. A common adapter for that measurement family gave nine of nine. Including four additional cities, the twelve original self-readings succeeded and none of eighteen crossed readings was complete before adaptation. In a separate test, 259 of 426 mechanically accepted changes to a negative assertion yielded identical data and text. Two more changed the data alone.

### R2 EXP-09–20

EXP-09 reused 20 public-source selections and added 30 authored texts. The later controlled narratives and interventions were authored. Readers received semantic views without the source passages; network and revision tasks also used stipulated credit or eligibility records. The vocabulary census counts retained occurrences, including earlier material, rather than distinct documents. The removal trials start from hand-authored pairs.

| Study | Material | Result and limitation |
|---|---|---|
| [09 · Questions after extraction](../research/NOOPEDIA-R2-EXP-09-20/exp09.md) | 50 documents, 500 questions | All 205 explicit, 150 derived, 95 unavailable and 50 false-premise answers matched. Removing the first root changed 225 answers: 192 abstentions and 33 different derivations. Only 19 of 150 derivations survived. Questions used frozen readings and predefined operations |
| [10 · Boundaries](../research/NOOPEDIA-R2-EXP-09-20/exp10.md) | 30 reports in four layouts | Each layout preserved 939 fields; all 960 reads matched. For four queries, grouping by topic minimized selective transfer, while grouping by observation minimized aggregate whole-root transfer. All 120 wrong-target substitutions passed syntax and failed answer checks |
| [11 · Paraphrase](../research/NOOPEDIA-R2-EXP-09-20/exp11.md) | 100 items, five versions each (three English, one French, one Russian) | All 1,000 within-item comparisons agreed on scoped answers. Only 600 ordered views matched. Six of nine additional syntactic variants were refused |
| [12 · Minimal changes](../research/NOOPEDIA-R2-EXP-09-20/exp12.md) | 200 pairs across 20 distinctions | All 200 intended changes and 1,530 unchanged field positions matched. Target-only scoring missed 200 extra edits. Ten different-ID same-name pairs collapsed in prose |
| [13 · Ambiguity](../research/NOOPEDIA-R2-EXP-09-20/exp13.md) | 50 ambiguous and 50 clarified passages | Each ambiguous passage retained two authored interpretations. A guess agreed with 25 clarifications but none of the guesses was warranted by the original. A one-candidate excerpt missed coverage in every case |
| [14 · Repeated reconstruction](../research/NOOPEDIA-R2-EXP-09-20/exp14.md) | 30 sets, 20 passes per arm | The clean arm retained 210 commitments. A single scripted change per set left 180. Repeated scripted losses left 38. All 1,800 transitions reparsed prose |
| [15 · Input order](../research/NOOPEDIA-R2-EXP-09-20/exp15.md) | 20 sets of five reports, 120 orders per set | All 2,400 permutations recovered the expected scoped support under stipulated matching. Overwriting lost support or meaning in every order and changed the winning claim with order in 19 sets. The unit of evidence is the set |
| [16 · Correction](../research/NOOPEDIA-R2-EXP-09-20/exp16.md) | 50 scenarios, 220 snapshots | Every selected answer replayed. A flat eligibility filter left dependencies unresolved in 108 snapshots. Follow-up checks caught 233 actor-display mutations and 233 actor-reference mutations on reused views that the initial score missed |
| [17 · Evidence dependence](../research/NOOPEDIA-R2-EXP-09-20/exp17.md) | 30 networks, 125 editions | Edition counts overstated verified origins in 27 networks. Of 36 claims, seven had multiple declared independent origins and eight had none verified |
| [18 · Fictional world](../research/NOOPEDIA-R2-EXP-09-20/exp18.md) | 100 objects, 1,000 documented commitments | All 1,000 survived controlled reading, plus 100 queries crossing three documents. Two compatible worlds differed in 240 hidden facts. Removing attribution introduced 200 unsupported claims. A new passive construction failed on all 100 routes |
| [19 · Vocabulary](../research/NOOPEDIA-R2-EXP-09-20/exp19.md) | 2,687 retained packet occurrences, 8,086 roots | 470 strings served 511 position-specific terms. Twenty count predicates could share one predicate and an explicit counted class in 225 packets, costing 19 more bytes each |
| [20 · Removal tests](../research/NOOPEDIA-R2-EXP-09-20/exp20.md) | Nine alternatives, 18 primary witnesses | All nine shortcuts collapsed a selected distinction. All nine constructive alternatives recovered the chosen answers with extra conventions. One needed an external claim binding and one a different expression grammar |

### What passed syntax and failed reading

A separate [readback audit](../research/NOOPEDIA-R2-EXP-09-20/results/audit.json) stored the roots in SQLite, reopened the database and matched all 2,687 projected views. For EXP-09–18, reversing the insertion order of JSON object keys changed 57 renderings without changing any compared structured answer. Ordered lists remained intact.

The audit then negated one positive root at a time, starting from the original packet and retaining only structurally admissible changes. It left the evidence untouched: the intervention tests reader sensitivity, not whether the original evidence supports the negation. Of 1,675 original packets, 168 lacked an eligible root.

| Sampling rule | Trials | Entire output identical | Data changed, sentence unchanged | Other observable change |
|---|---:|---:|---:|---:|
| First eligible root per packet | 1,507 | 1,237 | 20 | 250 |
| Each remaining eligible root, separately | 3,115 | 3,016 | 0 | 99 |

The second sample gives more weight to packets with many eligible roots. In these complete-reading tasks a missing distinction is a failure; an answer to an unrelated narrow question could legitimately stay unchanged. A change alone does not establish correctness.

A retrospective screen admitted all 1,675 original views but withheld 1,257 first trials and 3,016 further trials. It was designed after observing the failures and covers only selected negative root constructions. Withholding is not recovery. A [separate reader repair](../research/NOOPEDIA-R2-EXP-09-20/results/scope_trial.json) distinguished four scopes in each of 20 modal ownership examples and preserved the unrelated clause in all 80 readbacks. See the [worked contrast](ATOM_WORKED_EXAMPLES.md#modal-ownership).

**Architectural implication.** These studies support retaining the five forms and existing constructor inventory for further testing. The [working reading contract](ATOM_SPECIFICATION.md#reading-contract) calls for checking target identity, support lineage, scope, coverage and final prose against the capabilities of the actual reader. A reversible renaming cannot establish semantic equivalence. Neither minimality nor completeness of the language was demonstrated. Reproducible execution is not a decision to adopt the proposed syntax.

**Provenance.** The earlier archives are `NOOPEDIA_ATOM_R2_OFFLINE_TESTS.zip`, `NOOPEDIA_R2_REAL_KNOWLEDGE_CYCLE.zip` and `NOOPEDIA_R2_EXP_01_08.zip`. They are needed for a separate comparison against the original baseline, not for the ordinary [NOOPEDIA_R2_EXP_09_20.zip replay](../research/NOOPEDIA-R2-EXP-09-20/README.md). The language studies do not change production code or the standing of any AM002 result.

## AUTO-RECON-01 — R6 review and RC1 finalization

**ARD-33 · 10 December 2026:** `RESEARCH_DONE / ACCEPT_SCOPED`; the independent recommendation remains `ACCEPT_AFTER_TARGETED_FIXES`. F1 is `VERIFIED_CLOSED` offline. RC1 is `OWNER_ACCEPTED` for supervised experimental operation only. Autonomous encyclopedia generation and unattended model interchangeability remain `HOLD`; INTEGR/R7 is not required. The five forms suffice for the investigated cases, not for all possible knowledge. Historical R6 ran 30 first attempts (28 reconstructions and two atomizer finals, four using Flex) and skipped three unavailable reconstructions; acceptance did not rerun or rescore them.

The archived payload selected E1 while the system instruction specified E2. The sensor omission is an observation, but the conflicting instructions rule out attributing it unambiguously to E1. The verified forward path uses a versioned target-neutral instruction and refuses inconsistent final messages. The aligned E2 role reversal, unsupported absence-of-evidence addition and original Qwen RAW admission remain dated evidence. Revised instructions eliminated the observed negation inversions in the five matched comparisons. The recovered ten controls and 24-root fixture were not used live; the subsequent 14-root fenced-output check was diagnostic only. No automatic adapter or NOT conversion was added.

RC1 demonstrates scoped components, whole-root mechanical admission and storage, curated retrieval and supervised reconstruction. It does not implement the [new accumulation principles](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#worked-conceptual-example-city-population), persistent cross-document identity, general semantic selection, automatic contradiction management, or component-level admission and evidence merging. A human must review semantic coverage and fidelity. No production transport, new model requests, production deployment or universal model reliability are implied.

See the final research closeout and original review.

## AUTO-RECON-01 — INTEGR/R5 relation roles and selective reconstruction

INTEGR/R5: four network-test atomizations (38/38 admitted), three corresponding reconstructions, one successful selective reconstruction from a pinned Sol pressure-study snapshot, and two full cross-model reconstructions from byte-identical historical inputs. Two Sol reconstruction requests returned HTTP 429; no resend. Offline exact R4 Qwen replay admitted three previously refused relation shapes and retained two refusals; no semantic judgment. Thirty-three tests and readback/replay passed in a fresh extraction. Laboratory consolidation · Closeout assessment. Independent review prepared but not executed; no release or canonical consolidation.

## AUTO-RECON-01 — INTEGR/R4 contextual objects and collective subjects

INTEGR/R4 expanded only the `ATTRIBUTE` subject guard in runtime code and revised both prompts. The exact R3 Qwen `a9` was admitted offline; the independent `a8` evidence failure remained unchanged. Four new atomizations and four stored-snapshot reconstructions completed first attempt: 94 generated, 89 admitted and 5 RAW roots. Terra and Sol each had one admitted collective subject and one valid unresolved-global identity declaration for Tromsø. Fifteen R4 and 47 baseline tests passed. No semantic grade or canonical consolidation. Reference index · Review ZIP; scientific inspection pending.

## AUTO-RECON-01 — INTEGR/R3 live semantic preservation trial

INTEGR/R3 revised both prompts without changing the R2 pipeline or registry. Four new atomizations and four same-model reconstructions from admitted storage completed on first-attempt HTTP 200: 36 generated, 33 admitted, 3 RAW roots. Luna's live Reykjavík `ref: "unknown"` declaration survived readback; Sol's marker lacked `scope` and was refused with its referencing root. Twelve current and 35 baseline tests passed. These are mechanical and custody findings, not a finding of fidelity or a causal prompt effect. Review ZIP; scientific inspection pending.

## AUTO-RECON-01 — INTEGR/R2 replay and reconstruction

INTEGR/R2 admitted Qwen 6/6, Luna 9/9 and Terra 6/6 from the exact original INTEGR/R1 candidates (R1 baseline: 0/6, 2/9 and 0/6). The digest-bound compatibility adapter treated 12 reviewed declarations as trial-local without attributing explicit identity status to the historical candidates. One ordered object-reference collection survived. Eleven R2 and 28 unchanged baseline tests passed, including explicit unresolved-identity readback and strict unit/kind rejection. Three first-attempt reconstructions completed from reopened R2 snapshots with the unchanged REC prompt. No new atomization, live syntax-compliance result, or semantic assessment. Compact inspection package.

## AUTO-RECON-01 — INTEGR/R1 synthetic trial

INTEGR/R1 joined unchanged ATOM R4 and REC R2 through lane-local admitted storage. Four atomizer requests produced three candidates: Qwen and Terra admitted zero roots, Luna admitted two symbol assertions and reconstructed from that subset alone, and Sol did not return a candidate after HTTP 429. Four integration and 24 unchanged baseline tests passed, including exact Terra fixture projection and no-resend checks. This is a technical integration result, not a reconstruction-quality or full-recovery finding. Originals and small review ZIP.

## AUTO-RECON-01 — independent reconstruction from a frozen R4 snapshot

Stage 2 / R1 sent one common view of six admitted Terra atoms, without source text, to four model slots. Qwen, Luna and Terra returned completed paragraphs; Sol returned HTTP 429 and was not resent. The inspection proceeded with Terra; the Sol comparison was deferred. Four reconstruction smoke tests and 20 unchanged R4 tests passed; the four archived request bodies preserved the same frozen messages and R4 generation settings. No semantic grade or evidence of exclusive dependence on the supplied atoms; no integrated pipeline. See process and review boundary.

Stage 2 / R2 (internal) held the same admitted input, reader, and transport settings fixed and changed only the final reconstruction instructions to make the non-enrichment rule explicit. All four models, including Sol, completed on the first attempt. Four offline tests passed and the archived bodies verified the same knowledge and generation settings. Results are unedited and pending scientific inspection; completion and measurements do not establish improved fidelity.

## Fundamental atom review and input boundary — 8–9 December 2026

[Consolidated evidence and replay instructions](research/atomic-input-and-unit-objects-review-2026-12-09.md). The delivered small studies found that a structured ATTRIBUTE may keep joint measurements with separately addressable parts and support, and that one candidate grammar can express multiple domains. The English/Russian water readers reconstructed the main knowledge, while both automatic dependency records lacked a shared-liquid role. The 49-test isolated input prototype and 10-test typed-reference demonstration were reproduced offline during documentation revision. The unit demo checks 20 typed unit occurrences in 67 BIPM roots across 13 selected unit objects. `celsium` is rejected; successful reference lookup alone does not establish dimensional applicability. New independent reader/model requests were not run during this update. No general cross-source identity, completeness, semantic truth checker, canonical wire or production adoption established. Historical AM001/AM002 measurements, receipts and statuses are unchanged.

**Interpretation of historical evidence (8 December 2026).** The [knowledge-first principle](PROJECT_DESCRIPTION_AND_PHILOSOPHY.md#knowledge-not-text) governs current research. The measured semantic-obligation coverage, fidelity, atom counts and composition results below remain valid only under their original frozen protocols; they are not automatically knowledge-only coverage. No historical denominator, count, score or disposition is changed. Future evaluation should distinguish actual knowledge loss from omission of non-knowledge expression, including context cues that establish knowledge without requiring separate atoms. See the [comparative program](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md).

<a id="rt-recon-04"></a>

## AM002-RT-RECON-04 — Common versioned recovery of retained knowledge

The study asked whether a common reader could recover the inputs preserved in RT-RECON-03 and whether reconstruction retained the claims and their citations. Readback was compared with stored inputs. Reconstruction was assessed against 89 distinct obligation groups, counting repeated appearances across presentations separately as instances.

The retained AI reviews distinguish four measures: **A**, fully available in the reader packet; **F**, fully realized relative to the source; **B**, both A and F with full grounding in the writer’s actual packet; **C**, B with applicable citations for every required component and source side. These measures assess documentary recovery, not the truth of the underlying claims.

Internal records: English report; DEV contract; Stage A. The reopened namespaced reader over all seven retained units reproduced the three RT03 accumulated effective inputs byte for byte: 85/89 historically fully available, two partial and two unavailable, no primary storage or reader loss relative to the reference. This neither rerates the sources nor natively integrates A1 semantics. Unchanged S1/F1 preserves exact provenance paths and limited typed fields, but not full nested scope and typed quantity semantics. The separate T01 repair branch resolves the previously withheld sibling operand without changing primary history. The original Stage A ran neither composition nor assessment. No provider refusal was measured.

Internal records: Issued F/G continuation report; API investigation; separate Stage A receipt. Ten requests yielded eight principal and one optional completed Flex responses. The original D1 FULL response was lost before assessment and remained ungraded. Independent P1 and P2/P3 returns cover every completed output, with exact join limitations retained in the 89-group machine matrix. The optional repair output restores the attributed probable finding and explicit unknown reason, with checked applicability for those emitted claims. No historical rerating or predecessor alteration. The first continuation recorded partial execution and pending acceptance; the later disposition below is separate. AM001 FROZEN · AM002 OPEN · TS001 NOT_RUN.

Internal records: Final continuation report; reconciliation; final Stage A receipt. A separate replacement supplied the missing D1 case without repeating successful outputs. Revised claim-address joins on the same eight outputs confirm F 127, B 125 and C 120 of 147, with one earlier B/C credit removed on explicit packet/citation evidence. All nine: A/F/B/C 180/166/164/159 across 189 instances; FULL 85/80/79/76 of 89 unique groups. Optional repaired availability 31/31; all four recovered diagnostic groups pass exact B/C, SF30 remains partial despite availability. The incremental replay matched. Final Stage A closed; original receipts and grades remain frozen. No change to native typed-integration or historic scope.

**Final scientific disposition: `VERIFY / RESEARCH_DONE / ACCEPT_SCOPED` (DEV only; Stage B closed).** The internal record includes the decision, independent evidence check, Stage B receipt and non-scoring annotations. Acceptance covers the versioned reader over seven retained inputs, reconstruction, corrected role-based assessments and the T01 repair. The reader recovered all 85 previously complete groups. Of the 89 groups in FULL, 79 were grounded and 76 citation-supported (79/85 and 76/85 conditional on availability). Correcting the assessment of unchanged outputs does not improve the generator or measure extraction quality. Independent review checked the supplied hashes, RT03 packet references and arithmetic. It did not reproduce the RT04 archives, exact writer inputs or execution, or regrade meaning. Full native S1/F1 typed integration remains negative; no canonical or production adoption. The original D1 response remains unavailable.

## AM002-RT-RECON-02 — Representability, editing and common-version reconstruction

Internal records: English report; machine-readable results; Stage A; private replay specification. The new DEV occurrence preserved the exact 91 obligations and tracked one supplement separately. A1 AUTO→EDITED: independently judged packet availability 73→89/91 and full semantic conservation 70→88/91. All eight templates used the corresponding unchanged EDITED canonical version, but scoped grounding varied. Four pure order changes collectively retained 49/51, as did their nonpermuted peers, with a different obligation set. A strict-valid clock lost in compatibility, a remaining nested probable-cause readback failure, and template inferences from silence are separate mechanisms. The same forms were reused; no universal or human-verified conclusion follows. **`VERIFY / RESEARCH_DONE / ACCEPT_SCOPED`.** Exact decision · lead evidence check · closed Stage B · non-scoring annotations. The 18 newly conserved primary obligations were added without losses from the previously conserved 70. R04-K10 is the continuing current-address duty toward both bodies; the T01 separate-root diagnostic is unverified. The lead's independent component replay is distinct from the Coordinator's full technical replay; neither is full independent semantic reassessment. No earlier acceptance or rating is reopened.

## AM002-RT-RECON-01 — Knowledge reconstruction and semantic conservation

**`VERIFY / RESEARCH_DONE / ACCEPT_SCOPED`.** Scientific lead decision · Stage B · frozen report · Stage A · machine results. Eight closed EKE-04C continuation excerpts, 91 frozen obligations, 32 primary reconstructions and P1, 24 P2. Full availability BASE/A1/EXPLICIT 89/77/76 of 91; end-to-end 81/73/73; SOURCE coverage 79/91. All three atom arms conserved 68 meanings; at least one conserved 86. Upstream time/quantity and notice-dependency losses are distinct from downstream consultation-scope loss. No held-out result, molecule criterion or production inference.

The lead evidence check independently recomputed arithmetic and matched 96 review derivatives plus 2 aggregate files at each seed (13/997), with 310/339 dependency destinations authenticated, two whole replay archives and the actual detached main seal absent for the lead. The Coordinator's prior full clean replay covered 12 checks and 97 derivatives. Neither is fresh generation or a full independent semantic reassessment. Lead P2 overlap screening covers 6 BASE / 1 A1 / 4 EXPLICIT distinct obligations with PARTIAL or UNRESOLVED claim overlap, separately from the frozen scores and the T01 sensitivity. Forty-four reviewer contexts were non-human with instructed isolation. Native citation-directed evaluation is excluded from acceptance: the prompt omitted explicit claim-linked citation guidance and no atom output emitted an evidence ID.

## AM002 EKE-04C-PROSPECTIVE-CONTINUATION scientific closeout

Internal records: Report; unchanged Stage A; Stage B: ACCEPT_SCOPED. Eight excerpts, six origin families; 36 completed requests, four M cases withheld before submission. A0 A1/EXPLICIT produced 204/193 directed nominees but no parameter check or new qualified context effect. EXPLICIT and M contributed source-supported, unlicensed relations; no real multi-root molecule formed, so dependent utilization was not applicable.

The Coordinator's full technical replay used all 14 pinned outside originals. Separately, the lead's audit matched 40 component observations per seed and four M wires under network denial; it did not reproduce the full official verifier or the nonblind documentary assessment. Eleven originals and the actual detached sidecar were not supplied to the lead.

## AM002 EKE-04C-PROSPECTIVE partial scientific closeout

Internal records: Stage A (unchanged); Stage B: ACCEPT_SCOPED. Eight candidate excerpts from six families, one authored membership effect expanding 1→2 roots and 26 withholds, plus exact historical sender incompatibilities. Lead inspected the delivered records, not an independent replay or primary source-meaning assessment. No model trial or result on H1–H4. The continuation addendum (internal) specified how the study could proceed under the original authorization.

## AM002 EKE-04C-OFFLINE scoped scientific closeout

Internal records: Stage A report; lead decision; Stage B: ACCEPT_SCOPED. On six reused sources, 261/307 of 265/311 historical/A0 candidates lack an exact use and the four remaining per version lack a reported binding; zero parameter checks, new real effects and intrinsic memberships. One authored conditionally valid parameter-context mechanism, three positive variants of that one family and ten withheld variants. P06 is a supplied reviewed context licence, not native qualification. No warranted real structures for molecule-dependent evaluation. The later lead kernel diagnostic (internal) reproduces the saved positive effect and seven zero-effect ablations on a supplied feature slice; separate from historical denominators, adapter/replay and nonblind source assessment. No new run or model work. The originally submitted proposal remains an unissued historical document; the later separately issued prospective work is recorded above.

## AM002 EKE-04B scoped scientific closeout

Internal records: Report; documentary assessment; clean replay receipt. Six observed DEV passages, 13 known-address tasks, 252 comparison cells. At 22,500 bytes both matched whole-root and addressed-required arms were adequate on 6/13 historical and 8/13 A0 grant-off tasks. Two assessed scopes saved bytes; other adequately scoped packets grew. Exact P06 licensed deadline closure exceeded the cap. Four prior compositions contained 69 valid occurrences and one unchanged invalid ID detected by exact lookup; authored applicability and documentary judgments are separate. Lead decision · evidence check · Stage B: ACCEPT_SCOPED. The lead checked 252 saved assessment rows and reserialized 207 retained bodies, not independent retrieval tests or documentary judgments. Coordinator bound the retained seal and clean receipt; no new run or model work.

## AM002 EKE-04A scoped scientific closeout

Internal records: Stage A report; contract; saved measures; lead evidence check; Stage B: ACCEPT_SCOPED. On six observed development pairs, A0 restored 4 of 5 unavailable A1 roots (56→60 of 61); a P03 clock is separately usable, not root admission. Derivative graph-level recoveries: 2d, 3e, 4b; 3a remains partial. No historical rescore, new aggregate accuracy, or claim about packet visibility. All 29 historical ratings stay frozen.

Historical/A0 census: 202/215 uses; four matched historical cross-root uses, 0 native beyond inherited licences, 1 reviewed whole-deadline operand as context only, 0 new real memberships. The native policy did not attempt a distinct rule, and formation consumes trusted effects on authored controls. The wider native hypothesis is untested. Coordinator retained and verified its final exact replay receipt; lead independently inspected the increment and compared predecessor pins but did not rerun it or independently regrade documentary ratings. See consolidated limitations (internal).

## EKE-03 scientific closeout

The lead decision closes EKE-03 at scoped experimental completion; prior EKE-03A joint Stage B unchanged. Five scoped receipts separate actual execution from acceptance. Lead technical replay reproduced 147 final readout pins and 11 new wire pins without new requests; it did not independently reproduce documentary ratings.

Final scientific comparison (internal): 29 frozen obligations, six shared-B1 pairs, 28/29 raw and 24/29 operating warranted-STRICT in each arm, with different losses. Two unchanged A1 admissions; 202 A1 resolved reference/use effects, all `SUPPORT_ONLY`, zero multi-root memberships. Four DIRECT compositions: Coordinator source-relative meaning coverage P01 BASE/A1 each 6/6; P04 BASE 3/5 and A1 4/5. Not molecular effectiveness or general retrieval superiority. The six cases and exact outputs are development evidence for any new study.

## AM002 EKE-03B-R4 and R5 — Scoped evidence

**R4 (`PARTIAL / ACCEPT_SCOPED`).** Preliminary B1 STRICT observations were 6/6 on P03 and 5/5 on P04, not independent human ratings or B2 scores. Twelve of 17 slots were not dispatched. No new readable B2, typed effect, molecule, accumulation, retrieval, prospective pair, or generated composition was assessed.

**R5 (separate `ACCEPT_SCOPED` decisions).** The first science run yielded five readable assistant outputs in six attempts, two exact-B1 raw pairs, and two partial successor pairs; no generated composition was assessed at that stage. A separate continuation then recorded new exact-B1 pairs on P02/P05/P06, two unchanged A1 admissions, three partial successors across all six pairs, and four compositions assessed separately against the source and the actual packet. Technical delivery and scoped acceptance do not establish completeness or general scientific validity.

## AM002 EKE-03B-R3

Partial Stage A report and central assessment. The corrected screen passed offline qualification. The new exact P02 BASE response admitted 10/10 roots; Coordinator D FULL 5/5, STRICT 4/5. Four structural links, no licensed typed effect or multi-root formation. DIRECT and closure-correct FALLBACK cover all five reviewed witness sets; local modes cover two (overview) or one (comparison). P02 A1 was withheld by a historical technical check. Its content and the cause of the flag could not be established; no paired or composition result followed. Sixteen slots withheld. R3 Stage B records independent technical replay and scoped acceptance only. The separate classifier diagnostic reproduces a benign versioned-identifier class, not the actual missing response.

## AM002 EKE-03B-R2

Scoped Stage B reconciles the exact frozen R2 definition inventory and accepts only exercised experimental evidence. Partial Stage A report and central assessment. Six deterministic P01 edits preserve the original strict refusal and admit a development-only graph. Closed fallback repairs dependency loss, not molecular formation; both P01 arms retain 5/6 STRICT and the same roster-role limitation. One new P02 B1 settled. The subsequent BASE response was unavailable and 17 slots were withheld. No held-out paired admission, composition or general readiness finding. Experiment-only definitions and the permanent Stage A/B registration policy do not change the canonical model or earlier scores.

## AM002 EKE-03B-R1

Stage A synopsis: `VERIFY / PARTIAL / NOT_ACCEPTED`. P01-A1 completed in the separate follow-up. Its raw meaning was assessable against P01, but its graph was refused by the unchanged exact reader (clock notation `0129`; five other invalid quantity fields). One cross-run raw pair, no admitted pair, no composition, 19 successor slots withheld. No historical rescore or independent human content validation. R1 Stage B subsequently accepted only the bounded engineering and raw-evidence scope, not A1 admission, molecules or composition.

## AM002 EKE-03B

Scoped Stage B: `VERIFY / PARTIAL / ACCEPT_SCOPED`. The scientific lead independently authenticated and replayed the exact packet. The historical transport observation was not a semantic assessment. Offline tests comprised 38 sender checks, 20 authored semantic controls, 12 exact decimal round trips and 16 refusals. Of six sources, four requests were attempted and three outcomes were known. An unresolved A1 response stopped the run. Available P01 BASE: 18/18 exact P0 roots, 7 structural links, 0 eligible typed projections; 6/6 FULL and 5/6 STRICT in Coordinator-only documentary assessment. Direct/fallback kept the six obligations; local organic views omitted content. Zero complete pairs or compositions. Independent human evaluation unavailable.

## AM002 EKE-03A Addendum 03

Separate supplementary Stage A: nine equivalent authored relation tuples across compact/separate/hybrid representations, six exact interaction views, 45 controls (22 positive/retention, 23 refusals). Bare A1 retains owned roles and the body; an additive joint-parameter contract and scoped transform profile handle the new operational needs. No historical execution repeated, no measurements invented, no independent warrant from inverse views. `VERIFY / RESEARCH_DONE / ACCEPT_SCOPED`; see the joint lead decision.

## AM002 ARCH-REVIEW-03 and EKE-03A

Stage A readout: two exact advisory replays, 95 raw roots in 15 saved outputs, frozen raw E0 3/8 designated observations, paired A1 and B 8/8 with equivalent premises (4/8 native-only). Documentary conservation: 85 retained, 5 partial, 3 missing / 93 named condition × proposition observations. Intrinsic exact-use organization: two new useful contexts, no bridge on four targeted negatives. Retrieval: 51/55 direct vs 35 structural, 36 projected, 37 molecular. Separate contextual branch: 110 controlled outcomes; outbound: 261 offline checks, 257 refusals. No existing QA rerun/regrade, new extraction, or live sender qualification. ARCH-REVIEW-03 remains constructive-only. EKE-03A (including Addenda 01 and 02) is `VERIFY / RESEARCH_DONE / ACCEPT_SCOPED`; joint Stage B preserves both separate evidence chains and distinguishes independent lead replay from Coordinator custody checks. No general extraction, retrieval or production claim.

<a id="am002-exp34a"></a>
## AM002 EXP-34A — Graph-only template composition (scoped acceptance of partial evidence)

**`VERIFY / RESEARCH_DONE / ACCEPT_SCOPED`.** Exact lead decision · [composition synthesis and downstream requirements](research/am002-exp34a-composition-synthesis.md) · Stage B receipt. The lead independently replayed the pinned compact archive, not its retained full counterpart, nested originals or complete HTTP envelopes. Neither technical replay nor this decision supplies a second semantic reading or reproduces model inference.

Internal records: Final English report; verified compact evidence. The one valid AI reading found 11 DIRECT and one SELECT complete warranted substrate candidates across 16 rated pairs. Three substantially different templates meet that bounded gate on each of BIO and ECO; two each on HIS and SCI. DIRECT versus SELECT: 132/135 versus 106/135 source FULL, 125/127 versus 99/127 FULL on the substrate denominator, 124/127 versus 98/127 STRICT, 124/127 versus 95/127 warranted STRICT. Template PASS was 14/16 versus 4/16. Scheduled requirements are 152 source-relative and 143 FULL substrate per arm; DIRECT's 124/127 STRICT (97.64%) is not a general quality measure. Paired STRICT changes: 0 gains, 26 losses, 101 unchanged; with exact warrant: 0 gains, 29 losses, 98 unchanged. The tested lexical recipe did not demonstrate an advantage; DIRECT remains the practical experimental baseline. Scope is six fixed authored graphs, one achieved semantic reading, no independent replication of the judgments. Qwen dispatched 60 generation requests: 59 hit the frozen 8,000-token cap and the one valid output was an unscored diagnostic. All 22 Qwen evaluation responses were incomplete; no Qwen principal or reader output was scored. Two Sol pairs were unscored because of reader bound/format gates, not semantic losses.

The lead's separate join of paired STRICT regressions to the frozen failure trace (internal) found 13 all-mapped-support absences, 10 partial mapped gaps, and three cases with mapped roles still available. These are counts of the 26 paired losses, not all non-STRICT rows or inferred internal causes. The original scores are unchanged.

Exact six authored sources and the fixed 103-unit review remain separate from composer inputs. The 18-cell principal matrix reuses four domain-neutral templates; DIRECT and SELECT use the same presentation requirements, with the latter adding traceable selection and explicit dependency/role/warrant closure. Accepted EXP‑32 packet accessibility is not output completeness. Scoped offline controls show local n-ary/linked equality on one shared-denominator query, reject the same-number wrong occurrence, and reject a stale snapshot and LAW helper promotion. The static/dynamic witness tests refresh conditional on a supplied root, not automatic late-intent selection. Preserve exact dependency roles, host and versioned warrant; a mechanically valid address does not entail its wording. Scoped acceptance does not change the five atom forms, adopt an architecture, or validate V1.1-based composition. AM002 remains OPEN.

**Execution recovery, 2026-12-04 10:44:27 UTC.** Receipt census and local evidence: original supervisor active, 28 complete Sol artifacts, 39 Qwen length-incomplete responses, and no primary ratings then. One local AST meaning is preserved across three DIRECT presentations. Local counterexamples distinguish an omitted ECO bill-rate relation from accessible qualifiers distributed across entries, and a mechanically valid AST citation from a potentially unsupported claim about ongoing measurement effort. These are spot checks, not overall completeness estimates or final archive verification. The Qwen cap is a resource result, not semantic loss. This is a historical census; see the run ledger for later terminal and reader-receipt status. The terminal closeout above is a separate observation and leaves the historical execution snapshot unchanged.

<a id="am002-eke-02-r1"></a>

## AM002 EKE-02-R1 — Semantic interface alignment (VERIFY / PARTIAL / ACCEPT_SCOPED)

Internal records: Research registration; Stage A; Stage B. The lead independently verified the exact incremental replay and accepted bounded semantic-interface, documentary projection, exact-use attachment, supplied event-description reference and version containment evidence. Four fresh passages: two grounded documentary projections in one registry-aware passage, and loss of one explicit source-supported contrast. Separate offline review checked all eight negatives. The four out-of-scope QA requests (internal) and their unchanged ratings are audit-only. Execution remains partial; no regrade or repeat. C1, AM001 and earlier evidence unchanged; AM002 OPEN.

## AM002 EKE-02 — Automatic documentary intake (VERIFY / RESEARCH_DONE / ACCEPT_SCOPED)

Internal records: Scientific readout; Stage A. Seven fresh B1/B2 documentary intakes with 45/46 admissions, no frozen rule projection, one exact hybrid context attachment, and no executable real-source C1 bridge. Separate authored C1 positive and lifecycle evidence do not certify natural-source correspondence. Stage B decision (internal) accepts only the bounded findings.

<a id="am002-eke-01"></a>

## AM002 EKE-01 — Integrated experimental engine (VERIFY / RESEARCH_DONE / ACCEPT_SCOPED)

Internal records: Experimental implementation and scoped evidence; Stage A; Stage B. Matched held-out manual transcription: 0/5/7 of seven activations; technical admission controlled separately; no false bridge among nine predefined candidate contrasts. One local review with two material disagreements; no external model calls, canonical adoption or pilot.

<a id="am002-arch-review-02"></a>

## AM002 ARCH-REVIEW-02 — Consultative-only scoped evidence

Internal records: Advisory registration and original pins; lead comparison. The common 19 vectors and 32 anchors were evaluated by both reviewers. Separate documentary intent, addressed roles and executable eligibility; convergence on five context-only licenses is not a general method. Neither advisory architecture adopted.

<a id="am002-exp36-r1"></a>

## AM002 EXP-36-R1 — Exact-use relationship qualification (VERIFY / RESEARCH_DONE / ACCEPT_SCOPED)

Internal records: Lead decision; Stage B.

Internal records: Report; qualification contract; Stage A; pilot prerequisites. All 19 original vectors and 32 anchors inventoried. A separate local model context read 13 neutral cases; five original V08s gained exact local context-only permits with one additional already-admitted carrier per activation. The nested location use did not alter whole landing membership; the old offset permit expired after edition switch and a fresh schedule witness qualified. No documentary ARCH-02 C1 bridge. Both recurring admission refusals reproduced; the existing actor-free event-marker option restores technical admission in separate diagnostic copies only. No human adjudication, general qualification reliability, production change or pilot launch.

<a id="am002-exp36"></a>

## AM002 EXP-36 — Integrated lifecycle (PARTIAL / ACCEPT_SCOPED)

Internal records: Lead decision; Stage B. Exact independent lead replay of the incremental; neither full server ZIP replay by the lead nor a new documentary assessment. The prospective fixed withholding boundary did not estimate vector error rates; both F/M rank across the complete dossier-local record roster. No scan or token advantage.

Internal records: Report; Stage A receipt; AM002 synthesis. Two studied source dossiers and one exact simulated replacement, with fresh automatic extraction and automatic structural formation (no author-provided final membership). All 35 model requests completed; five kept immutable editions, 33 raw/28 admitted atoms; physically resolved 63/70 proposed endpoints. No new semantic relationship or cross-source correspondence licensed. 12/12 identical matched packet pairs; 29/36 active obligation pairs jointly warranted STRICT under two contexts on the same model, 6 neither, 1 unresolved. 16 unrelated views retained exactly during the simulation. Distinguish shared retrieval-cap loss from already-inadmissible causal-purpose knowledge. No universal crosswalk, autonomous semantic molecule finding, independent warrant, production or large-scale result. Prior scopes unchanged; AM002 OPEN.

<a id="am002-exp35-r1"></a>

## AM002 EXP-35-R1 — Occurrence-preserving transport (RESEARCH_DONE; ACCEPT_SCOPED)

[Research synthesis](research/am002-exp35-r1-occurrence-transport.md) · Lead decision · Stage B. Five inputs recovered technically without changing their 32 bodies; all 132 represented endpoints round-trip; 1/30 sidecars eligible for limited attachment in those inputs. The wrong lead/copper bridge is withheld, not repaired. Six A5+ roots/9 uses/17 roles; 176/176 historical oracle and reader-parity checks, 175/176 full saved responses (the time-modifier delta is retained).

A: 15/16 consensus STRICT, 1 disputed, 0 unread; archived EPA attribution missing from the packet. B: 3 exact, 6 inline, 4 absent, 3 wrong targets, 1 unsupported and 7 disputes across 24 probes; 30 emitted claims supported as phrased is not precision or license. C: deterministic formation, separate from those ratings. D: all 27 original nominations supported as scoped by both Sol contexts, 0 ARCH-02 verified or executable; 12 positive probes yielded 5 recovered/3 partial/2 unresolved/2 disputed, six negatives not nominated. Documentary titles were absent from the relevant packets. No regrade, general recall, human or other-family validation, or adoption. Lead reconstruction/replay was offline, not provider or billing verification.

<a id="am002-exp35"></a>

## AM002 EXP-35 — Automatic grounded organization (PARTIAL / ACCEPT_SCOPED)

[Research synthesis](research/am002-exp35-architecture-aware-atomization.md) · Report · Stage A. Two-context Sol readings support one automatically formed landing/site witness and confirm a wrong-endpoint lead/copper bridge. Principal content pass counts 21/18/6 of 27 under different unavailable/unread denominators; 7/7 exact enrichment body preservation, five formed-view input refusals. Addressed correspondence proposals remain unresolved; both group ratings were stopped pre-POST. No general superiority, human gold or adoption. Lead decision · Stage B.

<a id="am002-exp34b"></a>

## AM002 EXP-34B — Intrinsic molecules and multi-source integration

[Research synthesis](research/am002-exp34b-integration-and-molecules.md) · full report · Stage A. Execution complete; lead ACCEPT_SCOPED · Stage B. Bounded typed/link-driven and licensed cross-source views preserve source assertions and can overlap under supplied premises. The later lead trace distinguishes one formed-view coverage gap from three selection gaps; M3 union 63/70, nonmembers retain original-graph access. The separately authorized EXP-35 tested automatic generation of those premises. Controlled boundaries improved with semantic dependencies but discovery showed no real-dossier neighborhood gain. Nine principal templates under matched Sol: DIRECT-UNION 30/31, DIRECT-ALIGNED 31/31 and MOLECULAR-COMPOSE 25/31 STRICT; four molecular packet support gaps preceded generation. No production adoption, universal grouping, independent semantic gold or change to AM001.

<a id="am002-arch02"></a>

## AM002 ARCH-02 — Bounded correspondence (ACCEPT_SCOPED)

Internal records: Scientific lead decision; Stage B receipt. Acceptance covers bounded content correspondence and non-destructive witnesses only. PD-03 requires exact directed assertion endpoints, versions, applicability and evidence; unvalidated relationship summaries are excluded. PD-04 requires canonical integer tokens across entire typed graph/request address envelopes before coercion, not just queries. Historical results/readers are unchanged.

Internal records: Report; contract; verified compact. Under scoped profiles, 52/52 supplied oracle vectors reproduced: 17 equivalences, three strict directions, three partial overlaps, 15 differences, 11 underdetermined and three unsupported. BASE-STRUCT approved 12 false equivalences; OBSERVE achieved 44/52 labels without licensed inversions or joins. Discovery returned 41 proposals across eight pools against 181 bounded subsets, verifying seven of 11 exact targets and one separate partial target. Four targets were missed at a tied cap. Design used 32 development and 20 author-known final-only cases, not independent human semantic verification.

Seventeen exact historical comparisons include the CASE‑06/08 R013 denominator slice, EXP‑32 private owner/slot transport, V1.1 binding/modifier/standing/warrant controls and EXP‑33B rescue boundaries. This does not regrade those experiments. Post-freeze diagnostics (internal) separately show a shape-only retrieval miss, a third-act correction tag falsely readable as a pairwise relationship, and divergent reader behavior on a decimal modifier-target index outside the canonical envelope. Do not consume target-free origin tags as verified relationships or normalized equality as authority to merge. No general equivalence, proof of source truth, adoption or successor grant follows from ARCH-02 acceptance. AM001 unchanged, AM002 OPEN.

**Downstream input, not a change to ARCH-02:** [EXP-34A composition requirements](research/am002-exp34a-composition-synthesis.md#arch02-composition-handoff) identify joint bindings, exact occurrence and content/evidence correspondence as inputs to composition after justified alignment. No change to ARCH-02's frozen conditions, readouts, or decision status.

<a id="am002-arch01-r1"></a>

## AM002 ARCH-01-R1 — `VERIFY / RESEARCH_DONE / ACCEPT_SCOPED`

Internal records: Scientific lead decision; frozen report and compact evidence. The lead independently verified all 44 manifest checksums, byte-identical report and embedded original ZIP, and both offline replays: 680/680 checks per reader, 139/139 parity, 64/64 inverses and zero disagreements **in the final frozen suite**. That suite includes 15 original source slices, all 14 RESCUE dossiers, the nine known diagnostics in both encodings and 40 new cases (13 reserved). Four first-comparison binder-display failures remain documented. V1.1 is accepted as a bounded experimental contract, with A5+ principal and K2 optional. `effective_modifiers` and `read_bundle` expose useful context, but detached bundles are not standalone proofs. No full-source preservation, general inference, unrestricted equivalence, independent human interpretation, complete arbitrary context closure or production resource guarantee is established.

Separate lead observation LEAD-OBS-01: changing only a terminal A5+ role index from `1` to `1.0` gives `invalid/PATH` in R1 and the unchanged Entity b in R2. The Coordinator reproduced the difference on the frozen readers. Use canonical non-negative JSON integer indices and integer resource limits in later bounded experiments; the observation is outside and does not change any frozen score. No ARCH-01-R2 is launched for it. The original ARCH-02 handoff was preparatory; [later results](#am002-arch02) come from a separate mandate.

<a id="am002-arch01"></a>
## AM002 ARCH-01 — Semantic read contract (scoped scientific acceptance)

**`VERIFY / RESEARCH_DONE / ACCEPT_SCOPED`.** The scientific lead (internal) independently replayed the exact compact package: 407 checksums, 334 historical members, nine document snapshots, both readers, conversion, RESCUE and post-lock disagreements. The separately supplied report was byte-identical to the packaged copy. The full historical archive chain was not independently replayed. Keep the five forms, clarify reading and retain K2 only as an experimental projection. V1 is not an approved standard. The findings below, including negative results, remain unchanged.

Internal records: Scientific report; reproducible private dossier. Separate implementations of the same experimental contract distinguish 32/32 authored semantic contrasts in both A5+ and K2, including 16/16 fixed held-out contrasts. The A5+↔K2 conversion preserves all 64 parsed inputs with an explicit sidecar for the original form. The exact historical A5 payload also preserves many of the requested roles; technical projection, semantic extraction, and full documentary preservation are separate. On 15 selected original source slices all 60 typed observations matched; 154 RESCUE requests per reader match the new narrow authored checks, not the historical labels.

Readers agree on 374/376 primary requests; the historical 86/88 control result is unchanged. Targeted later diagnostics produce 14/18 disagreements, including two finite-evaluation errors, disagreement about parameter context and several unspecified conventions. Typed scopes, use versions, bindings, and evidence grouping improve reproducibility for the declared operations; they neither determine every reading nor show a benefit that justifies replacing five forms. An agreement is not a truth or coverage criterion. Neither the held-out author nor the separate implementation supplies a new independent human semantic rating. No model series or adoption; AM001 unchanged, AM002 OPEN.

<a id="am002-arch-review-01"></a>

## AM002 ARCH-REVIEW-01 — `VERIFY / RESEARCH_DONE / CONSULTATIVE_ONLY`

Lead decision · technical reconciliation · [comparative synthesis](research/am002-exp33-arch01-consolidated-findings.md#arch-review-01--what-three-advisory-comparisons-share). The three original packages remain separate. LTEA, Typed Expression Interchange and the A5+/K2 comparison supply constructive examples, not independent proofs or a change to the fundamental model. The distinct Sol 5.6 correction counts 80 category keys, with 14 actual direct refusals (zero dependency, zero other); these were refusal decisions, not conversions.

<a id="am002-exp33b"></a>

## AM002 EXP-33B — Role-preserving formalization (scoped scientific acceptance)

**04 December 2026: `VERIFY / RESEARCH_DONE / ACCEPT_SCOPED`.** The lead decision (internal) followed an independent compact replay (1,165 checksums, 183 generation requests, one nondispatch, 24 reader batches, 726 rows, 17 analyses, 32 original EXP‑33A members, 58 evaluation receipts). Full server archive/HTTP checks were not repeated by the lead; no second independent content reading. BASE remains the practical control; no universal FRAME, AUDIT, or RESCUE advantage, no tested standalone SOF. Historical observations below are retained without regrading.

Internal records: Final scientific analysis; compact exact evidence. Locked main series: 34 compound obligations in eight short sources; repeat and cross-B1 are separate two-source comparisons. Readout: 24/24 stages, 726 arm-unit views, 68 B1 readings and 14 separate RESCUE assessments. Main BASE→FRAME paired STRICT: Sol RAW +3/−0, P0 +2/−1; Qwen RAW +0/−2, P0 +2/−3. Sol has real local binding gains but several decisive score changes reflect omitted roles in readings of available graphs. AUDIT adds individual supported links, yet has no stable broad benefit over CONTROL and cost more than CONTROL on the seven matched Sol sources. Qwen CONTROL gained three P0 positions while weakening roles inside H02 edited atoms. One Sol H07 AUDIT editor was not dispatched, not scored as a loss. Across 204 main RAW/P0 positions with the same shown bodies and locator IDs after namespace rebase, 22 STRICT results switch: do not call those graph changes.

Unchanged EXP‑32 in LAW DEV cleared Sol 1/2/2 refusals without changing the three Qwen graphs (6/8/7); it made no transformations in nine new refused BASE/FRAME graphs. Authored RESCUE v1/v2 admitted 13/14 and 14/14, while deletion admitted 12/14 by removing knowledge. On a separate reading of v2, only two scoped preservations versus twelve partial/changed carriers; no automatic recovery or historical regrade. FRAME/LOCAL are single-step prompts, not evidence for or against a standalone SOF. The result is one staged AI reading with exact forensic checks, not independent human adjudication. The subsequent [ARCH-01 comparison](#am002-arch01) is separate and does not authorize an architecture change; no new series or EXP‑34 without its own mandate. AM001 unchanged; AM002 OPEN.

<a id="am002-exp33a"></a>

## AM002 EXP-33A — Atomization reproducibility: scoped scientific acceptance

**`VERIFY / RESEARCH_DONE / ACCEPT_SCOPED`.** The scientific lead accepted (internal) the bounded comparison on one fixed Census Y source and two observed profiles, after independently running the compact verifier (120 pins, 40 exact replies, 20 views, 37,182 role values, 1,760 unit ratings, 1,280 Q ratings, 440 loss traces, 190 pairs, 12 byte-identical analytical outputs). Accepted: structural variability of all 20 graphs, a stable semantic core, local 1:N correspondences, CASE‑06/08 as a positive fixed-Q witness, and the difference between content preservation and organization. Qwen has 61 RAW `D=FULL, A=P` positions and 20 further full-D losses at admission. Observed STRICT union: Qwen 16/19, Sol 19/19, not a single graph. No concrete counterexample to the five forms on this material; no claim of general sufficiency.

The scope preserves the limitations of reading independence, second-reader precedence and post-outcome operational criteria, the Q14 CASE‑20 inconsistency, and CASE‑07's own-locator limitation rather than absent knowledge. One positive Q pair does not establish inequivalence of the others. The compact verifier is not historical projector replay; frozen results and ratings are unchanged. No repeat series, third full reading, or product integration. The then-proposed EXP‑33B later received its own mandate and [scoped acceptance](#am002-exp33b); the EXP‑33A decision did not itself authorize the later EXP‑34 studies. AM001 unchanged; AM002 OPEN.

**Historical first execution record: `DEV / PARTIAL_SEMANTIC_REVIEW / NOT_ACCEPTED` at that stage.** After the historical route stop below, one series ran: 10 fresh B1→B2 pairs each on Qwen 27B and `gpt-6.2-sol` (40 HTTP 200 / parsed), no retries. Offline custody and projection replay: Qwen 241 G0→228 P0, Sol 226→225; P32 unchanged on all 20 graphs (no accepted operation), with 13 `PROSE_CARRIER` and one `ATTRIBUTE_REQUIRED_ROLES` direct refusal across P0. All 190 pairs differ at E0/E1; that is not semantic difference by itself. A single focused reading covers six of 19 historical groups and nine of 16 operations, not the full source or an independent review. It traces recurrent vintage-role loss in Qwen B2, later admission loss for the inactive cohort, and a one-to-three carrier equivalence witness for shared contributions (Y12/Q03–06). All 20 preserve the scoped update annotation under this reading. Partial E2 distinctions are recorded; no whole-Q E3 or full-key core established. Private execution package and replay (internal). AM001 unchanged; AM002 OPEN.

**Two primary readings and separate adjudication (before the final decision).** The returned second reading used neutral views and self-reported no access to the first reading or arm map; it is an AI reading, not independent human review. Adjudication resolved 285 unit/stage and 140 Q/stage disagreements: Y03 G0 D=FULL 20/20 but A=F 11/20; one projected event/date loss. Q10's scoped negative is present 20/20, but only 4/20 identify its target adequately; Q11 distinguishes the document and product independently. P0/P32 STRICT on 19 groups: Qwen 118/190, Sol 181/190. One pair has positive fixed-16-Q equivalence in G0/P0/P32; no whole-graph equivalence. Both primary readings are unchanged. Private adjudication dossier (internal). At that stage the study had not yet been accepted. AM001 unchanged; AM002 OPEN.

**Compact evidence audit, no regrading.** The Qwen P0 STRICT delta is 39 upgrades minus 3 downgrades; Sol 4 minus 7. These are changes in judgment, not changes in atomization. Qwen already had 61 G0 historical rows with full documentary D but partial A; projection then removed full D in 20 historical rows. The published one-pair E3 also depends on the strict Q10 target threshold and the second reader's pairwise own-locator warrant filter for CASE‑07. Q14 case-level and pair-level decisions disagree for CASE‑20; its affected former positive pairs already fail Q10. These are audit observations, not retrospective changes. Compact scientific evidence and reproducibility (internal).

**Earlier first-reader continuation, not a second assessment.** All 19 historical groups, three diagnostics, 16 fixed operations and all 190 pairs now have Coordinator readouts. At G0 the Y03 release is documentarily recoverable in 20/20 but explicitly organized in 9/20; in one P0 case the date is lost with its event. Q10's negative association is separate from Q11's document/product distinction. Preliminary P0 STRICT totals are 82/190 and 184/190 (Qwen/Sol); three diagnostics excluded. Under the documented Q16 anchor, 21 G0 pairs and 15 P0/P32 pairs agree on 16 correct Q results; neither the counts nor the agreement establish universal equivalence. The lead reproduced the technical evidence, not an independent semantic assessment. Private continuation and neutral second-reader kit (internal). At that historical stage the second reading and adjudication had not yet been received or performed.

**Frozen historical preflight: DEV / BLOCKED_BY_PREFLIGHT / NOT_RUN / NOT_ACCEPTED.** The exact Census Y selection, 19-group key, BASE prompts, supplementary cross-checks, Q and open controls were pinned. Six positive, twelve negative and two shared-error calibration pairs passed; replay of the archived EXP‑32 and projector/resolver wiring on frozen authored REF Y succeeded. These are premodel checks, not observations of automatic atomization. A connectivity failure prevented the Sol access test. The Qwen checkpoint was not independently confirmed beyond local model and runtime metadata. Zero model requests, zero measured pairs; H1–H7 remain untested. The fixed series and historical baselines are not replaced. Private preflight evidence (internal). AM001 unchanged; AM002 OPEN.

<a id="am002-exp32"></a>

## AM002 EXP-32 — Reversible normalization of dependent expressions

**Scientific lead decision: `VERIFY / RESEARCH_DONE / ACCEPT_SCOPED`. AM002 OPEN; AM001 unchanged.** Acceptance is limited to deterministic structural normalization under the tested wire contract. The original delivery preserves the pre-review DEV status. Exact historical inputs and projector in the coordinator's replay: FULL 88/91 → 92/92 admitted, 81 → 84 documentary roots, 145/150 → 150/150 original coverage selectors; EXP31 LAW Sol 8/10 → 11/11 admitted, 7 → 8 roots. A closed typed-role alias restores ECO. A single addressable `expression_only` cut restores each LAW case, retaining its host position, outer scope and inherited source association. Added rows are dependent expressions, not added claims; finer evidence in the manual EXP31 diagnostic is not inferred by the program.

The lead reported independent reproduction of results for 12 historical and 9 open constructive graphs, all 16 negative controls, address maps, invariants, refusals and six changed graphs. **Full independent FULL provenance verification was limited:** the separately supplied original `FULL_SOURCE_INPUTS_ONLY` archive was absent from the reviewer's kit. The coordinator's earlier use of the pinned original does not close that limitation. The original run retains its 27 control subcases and two clean runs with 11 byte-identical result files (wall clocks excluded). A separate later addendum (internal) records independent technical replay with the exact original FULL archive now supplied within the EXP‑33A execution kit. No historical grade or acceptance scope changes.

**The transformation map is required.** A dependent child is read as its original host occurrence; its evidence and lineage are inherited, not a finer citation or an independent attestation. The Qwen semantic atomization was not improved; prose and dependency refusals remain. This experiment provides no basis to change the five fundamental forms. Equivalence under Q is not source warrant, completeness, universal equivalence or recomposition. Frozen artifacts and scores are unchanged. No EXP‑32‑R2 or product integration; further research requires a separate scientific mandate. Decision and private evidence (internal) · [architectural observations](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#exp32-occurrence-normalization).

<a id="am002-exp31"></a>

## AM002 EXP-31 — Single-pass refinement and transfer

Two Sol Flex refinements received only the source and ranges, the original B1, the prior Sol BASE graph and its actual packet. Separate LAW (CC0) and ECO (Treasury yield methodology) tests each used one Qwen B1 across Qwen BASE, Qwen PRECISION R1 and Sol BASE. The common rubric distinguishes documentary fidelity, explicit binding and technical presence. A familiar documentary assertion with an unresolved required role does not count as strict retention; an unambiguous supported equivalent can. No new article or native gate.

- **Refinement:** under the new paired reading, strict key packet retention was **29→32/33** (NTSB 13→13/14; Census 16→19/19), source-FULL B1 **35→36/36**. Shared denominator and precise revision/product and negation targets improved. None of the previously strict items regressed; the NTSB dateline date was still not bound. This is a new rubric for the pair, not a regrade of EXP‑30.
- **Transfer:** strict key raw→packet out of 11 was **1→1 Qwen BASE, 1→1 Qwen R1, 11→10 Sol BASE**; source-FULL B1 out of 35 **14→12, 15→10, 35→34**. Qwen R1 exchanged the retained LAW condition for the ECO rate-to-yield correspondence. Sol restored the last CC0 obligation in raw, but the nested host was not admitted; the consequence was absent from the actual packet. More explicit references did not help when their shared target was itself blocked.

Ten scientific requests completed (six local, four Sol Flex). Matched source/B1 and local replay support the bounded comparison, not independent human grading, general transfer, or complete atomization. No change to BASE or promotion of R1. Internal report, evidence and offline verification (internal).

<a id="am002-exp30"></a>

## AM002 EXP-30 — High-fidelity knowledge atomization

Eight fresh B2 responses compared Qwen 27B and GPT‑6.1 Sol Flex, each with BASE and PRECISION R1 on the same frozen NTSB and Census source+B1. R1 changed the instructions and added three synthetic illustrations; the BASE atom interface and projector were unchanged. A separate source-free check confirmed the Flex configuration. A diagnostic replay was offline and did not supply model input. No article generation or new native gate.

| Profile | Key FULL raw → packet (33) | Source-FULL B1 retained raw → packet (36) |
| --- | ---: | ---: |
| Qwen BASE | 17 → 17 | 23 → 21 |
| Qwen R1 | 22 → 22 | 28 → 28 |
| Sol BASE | 31 → 31 | 36 → 36 |
| Sol R1 | 31 → 31 | 35 → 35 |

These are calibrated **bound-role** judgments on two DEV documents, not repeatable accuracy estimates. Initial agent readouts with uneven string/role criteria gave Qwen packet key **28→22**, versus **17→22** after explicit calibration. The aggregate direction is rubric-sensitive. Still, Qwen R1 explicitly binds Census's two shares to one total and each comparison to its observation; both local arms lose the inactive subgroup at projection, and R1 also points the NTSB topics to the issuance rather than its recommendation object. Sol preserved more under both readings. Its equal key totals conceal swaps: exact release dateline vs recommendation date, and common denominator vs beneficiary-category scope. No BASE adoption, transfer result, complete automatic atomization, article reconstruction, or production validation. The private evidence index (internal) distinguishes judgments, projection, and replay. AM002 remains open.

<a id="am002-exp26-ext"></a>

## AM002 EXP-26 and EXP-26-EXT — Constructive baseline for decomposition and recomposition

**Disposition:** `ACCEPT_SCOPED / FREE_COMPOSITION_OBSERVED / COMPLETE_RECONSTRUCTION_NOT_DEMONSTRATED`. The two studies form a constructive reference: **eight selected real-world texts, 117 authored atoms and 149 addressable ports**. These are inventory totals, not a pooled accuracy score. The source obligations have unequal granularity across and within the studies; some are single facts and others bundle several linked meanings. EXT spans nearby-galaxy catalogue documentation, Darwin's *Origin*, U.S. Treasury yield-curve documentation, a Flaubert letter, the CC0 instrument and a Triton image-processing study.

| Stage | Recorded observation | Boundary |
| --- | --- | --- |
| EXP-26 authored representation | Two texts; **46 atoms / 62 ports**. Author assessment: **33/33** selected documentary obligations represented and available. | Replaying the fixed package checks bytes and structure, not the completeness of its obligation inventory or the historical semantic judgments. The earlier article results below are unchanged. |
| EXP-26-EXT authored representation and templates | Six additional texts; **71 atoms / 87 ports**. Author assessment: **38/38** selected groups representable, encoded, available in the packet and recoverable from structured human-readable cards. | The original projector and resolver were reused. This tests an authored construction, not automatic atomization, arbitrary-source expressiveness or executable legal and quantifier semantics. |
| EXP-26-EXT programmatic composition (K) | **26/38** groups fully retained in controlled prose, as originally scored by the author. | Controlled paragraphs are not freely composed articles. |
| EXP-26-EXT later free recomposition | Six connected articles. In the scientific lead's subsequent reading, **P1 FULL 36/38** against the source, **P2 FULL 37/38** against the actual packet, and **both FULL 36/38**. | These are group-level fidelity judgments, not proportions of all claims or claim-map entries. The later run and review are an addendum, not a regrade of either frozen study. |

**Review limits.** One lead reviewer read the sources, packets, articles, original groups and K scores together. P1 and P2 are separate questions, not blind or independent reviewer sessions. The composer recorded one shared conversation and no source or external access; file checks do not prove this access boundary. There was no human gold standard or exhaustive inventory of assertions. No clear new substantive unsupported addition was found in the group-focused reading; this is not a zero-error certification. Different procedures and evaluators prevent a causal inference from 26/38 versus 36/38.

**What the counts miss.** Darwin's explicit promise of later elucidation was already weaker in the packet; the prose retained the packet's weaker wording (P1 partial, P2 full). The Triton prose changed a reported image-location error into a possibility (partial in both). Broader source reading also found the writer's sense of being burdened in the Flaubert letter and the continuing nature of the expected benefit in the Triton study underrepresented by the original inventory. Treating the former as essential would make P1 and both FULL **35/38**, with P2 still **37/38**; this is a sensitivity note, not a revised grade. The CC0 passage also suggests making the exercise-of-rights role more explicit, without changing its registered grade or claiming executable legal semantics.

See the [three worked cases](WORKED_KNOWLEDGE_EXAMPLE.md#actual-exp26-ext) and [processing boundaries](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#exp26-ext-boundary). The internal evidence index distinguishes the frozen source studies, exact free-composition submission and later review. The public EXP-26 account summarizes these findings. AM002 remains open.

<a id="am002-exp26-ext-full"></a>

## AM002 EXP-26-EXT-FULL — iterative authored decomposition

Separate six-text source-only DEV study on the same EXT selections. Each case retained B1, a graph before review, a revised graph after source-facing readback and a final graph after a targeted role check. The inventory is **83 initial units + 11 readback entries**, **82 → 91 → 91** top-level records, and **150** map selectors. Readback improved concrete distinctions, including actual visits versus failed meeting, affected person versus affected extent under a shared trigger, and the reported residual pair versus coordinate-bound RMS. The final self-review records **90 full, 3 partial, 1 unresolved** in its own evolving inventory, not an exhaustive coverage score and not a regrade of the historical 38 groups. Two context-dependent readings in the Flaubert letter and the residual correspondence in the Triton abstract remain limited by the supplied text.

**Disposition:** `ITERATIVE_AUTHORED_DECOMPOSITION_OBSERVED / COMPLETE_DECOMPOSITION_NOT_DEMONSTRATED`. The five forms suffice for the documented constructions; no new form or native rule was adopted. Shape validation rejected four malformed graph controls but admitted a meaning-changing RMS axis swap. Independent source-first review and free recomposition have not run. Internal report, graphs and replay (internal). AM001 and frozen EXP‑26/EXT and EXT‑FULL author results are unchanged; **AM002 remains open**.

**Separate later projector diagnostic.** The unchanged historical projector exposed **88/91** records and **145/150** listed selectors on the frozen final graphs. ECO lost a structured quotation role because its field name collided with a reserved source/prose key, and a dependent record followed; LAW lost its forbearance record to the lab nesting limit. On two structurally reversible copies, renaming the ECO role and referring to the exact LAW commitment as a dependent `expression_only` record yielded **92/92** readable records (**84** documentary roots) and **150/150** addressable selectors. Inverse and hash checks matched the attached lead probe. These are counts of structurally present data, not a semantic acceptance; LAW's extra record is not an extra assertion. Private diagnostic evidence (internal).

<a id="am002-exp29"></a>

## AM002 EXP-29 — Minimal sufficient representation

Internal records: Recorded experiment; constructive and negative checks; paired readout. On the complete EXP-26 NTSB and Census authored inputs, the strict MINIMAL wire retained **33/33** obligations and exact source witnesses with explicit roles, dependencies and scoped operators intact. Flat nodes, one role-map form, computed local IDs and structural defaults cut canonical UTF-8 bytes **20,303→14,814**. This is a scoped constructive result, not a proof of minimum primitive count or a migration of arbitrary old AUTO records.

Fresh paired B2 used identical frozen B1 and full sources, the same model and common composition from actual packets. MINIMAL was smaller (compact B2 **12,978→9,706 B**); strict supported B1-unit retention fell **30→27/36** and strict key packet retention **24→23/33**. Strict articles tied **20→20/33**, with opposite case effects (NTSB **7→8/14**, Census **13→12/19**). The Census shares were refused at the new converter, which did not infer a joint role from repeated denominator text. This does not refute authored representability, prove a general cost/quality tradeoff, or establish complete reconstruction. Recorded P1/P2 and REF parity are separate; **no AUTO quality gain in this pair**. No adoption, native result, held-out claim or new gate. AM002 OPEN.

<a id="am002-exp24-exp28"></a>

## AM002 EXP-24–28 — From source coverage to strict article continuity

Here **B1** identifies source meaning units, **B2** formalizes them into atoms and bindings, and **C** writes from the admitted packet without the source text. The strict result follows each reviewed obligation through every required stage. **P1** judges article claims against the source; **P2** checks the claims against what the composer actually received. A source-correct assertion is not evidence that the underlying meaning was carried through the packet. These are bounded development comparisons, not a pooled benchmark.

| Study | Paired observation | What it does not establish |
| --- | --- | --- |
| EXP-24/25 — automatic atomization | EXP-24 B1 covered **53/54** source obligations in full. At the formal B1→B2 boundary the 54-obligation readout was **30 preserved, 14 partial, 9 lost, 1 distorted**. In EXP-25, with B1 fixed, the preservation-oriented B2 raised strict packet coverage **17→20/54** while strict article coverage stayed **15→15/54**. Some roles and shared bases were better bound; other meanings were lost or distorted. | High B1 coverage does not measure atomic fidelity, packet availability or article preservation. A valid shape or an apparently correct phrase is not enough. |
| EXP-26 — authored input, DIRECT→RESOLVED | On the same frozen NTSB X and Census Y source selections as EXP-24, human-authored packets made **33/33 reviewed obligations** available in both arms. Revealing endpoint identities and roles in the same packet moved strict article retention **27→28/33** (X **11→12/14**, Y **16→16/19**). Distortions stayed **3→3** and unsupported source additions rose **4→5**. | Authored coverage is not automatic extraction. The first observed losses followed the packet; the prose alone cannot distinguish reading from formulation. No clear overall benefit from endpoint disclosure. |
| EXP-27 — whole-packet vs staged local writing | From the same authored basis, both arms had **33/33** meanings available. GLOBAL→LOCAL strict article retention was **27→29/33**: X **13→13/14**, Y **14→16/19**. Unsupported additions fell **4→0**, but both LOCAL articles were rated MIXED, with more redundant groups in X. No new loss was observed in the copy-only stitch; the four local omissions or weakenings were already in the fragments. | This was a change in writing task, input context and call count, not a test of materialized storage or safe semantic deduplication. |
| EXP-28 — whole-document vs grouped B2 | Given the same full source and B1 per document, both arms used the same projector and one unchanged whole-article C task per document and arm. GLOBAL→LOCAL strict packet retention was **20→20/28** (Census Y **16→14/19**, USDA irrigation Z **4→6/9**); strict article retention was **18→18/28** (Y **15→12/19**, Z **3→6/9**). Source-only P1 `FULL` rose **20→23/28**, but `FULL` outside a full packet rose **1→4**. For example, Y's source-correct shares in LOCAL prose did not establish the binding to their common denominator in the actual packet. | `NO_NET_STRICT_GAIN`: the per-source changes go in opposite directions. Grouping changed B2 call count (2→8) and prompt volume (7,246→30,969 tokens). No natural cross-group link was observed; the synthetic link controls do not establish model use. |

EXP-27 grouped the **writing** task; EXP-28 grouped **formalization** and kept writing global. Neither isolates grouping from the model's changed work or context, and neither demonstrates a benefit from storing or materializing groups instead of deriving them. The results are specific to these sources and to the tested local Qwen 27B setup and prompts. They establish neither full source reconstruction nor native execution, a new semantic primitive, a formal gate change, or architecture or product adoption. **AM002 remains open; TS001 remains `NOT_RUN`.**

<a id="exp28-offline-review"></a>

### EXP-28 — Limited offline acceptance

The scientific lead's offline review, as reported in the project record, checked the private archive's CRC and **324 internal checksum pins** and ran **29 tests** as part of the replay. The review restaged **15 exact request bodies** and **three locks** without calling the model, reproduced the saved assessments and **13 derived artifacts**, checked **147 historical files** against the EXP-24–27 archives, confirmed **36 existing diagram files** were unchanged, and checked registry structure (429 entries). This is **limited acceptance of EXP-28 as DEV evidence**: the replay reproduced recorded judgments, not independent semantic grading. The receipt does not establish full-workspace validation, a diagram rerender, native execution or a separate external detached checksum receipt. It leaves the frozen grades and `NO_NET_STRICT_GAIN` unchanged. The internal receipt and archive are not public downloads.

## Historical run readouts — EXP-15–28

These entries retain the original scoped grades and readouts. Their underlying reports and receipts are internal references, not public downloads.

**EXP‑28 (internal): no net strict gain from grouped B2 on two DEV documents.** Same full source/B1 and same C, 15 serial and closed. GLOBAL→LOCAL strict packet 20→20/28, strict article 18→18/28 (Census 15→12, USDA 3→6), source-only P1 full 20→23; the latter includes more correct but not fully packet-grounded obligations. Paired same C does not isolate grouping from 2 vs 8 B2 calls, 4.27× B2 prompt tokens and different output packets. No complete source reconstruction, form adoption, or validated natural cross-group link.

**EXP‑27 (internal): bounded retention gain from staged LOCAL realization, not a complete article.** 33/33 reviewed meanings in both input arms; strict whole-article GLOBAL→LOCAL 27→29 (NTSB 13→13, Census 14→16), unsupported additions 4→0, NTSB redundant groups 1→4 and both LOCAL articles MIXED. All four LOCAL missing qualifications originated in fragments; deterministic stitching added no observed new semantic loss. Extra operations, task and context prevent isolating a pure grouping effect. Five frozen reference forms are not a ceiling; no new primitive is warranted by these prose failures.

**AM002‑EXP‑26 (internal) — authored documentary coverage without complete article realization.** 33/33 reviewed X/Y obligations available under both DIRECT and RESOLVED. Four exact local calls with the same instruction. Strict articles 27→28/33 (X 11→12/14, Y 16→16/19); distortions 3→3, source additions 4→5; P2 unused 9→6 but one new fully unsupported group. Same-packet endpoint disclosure did not show a clear whole-result advantage. All first losses followed the packet; final prose alone does not distinguish reading from formulation. H/lead offline; prior AUTO is descriptive orientation only.

**AM002‑EXP‑25 — descriptive DEV, scoped binding gains, no strict whole-source article gain.** Fresh B2 BASE vs PRESERVE with the same H/X/Y and 57 frozen B1 units, unchanged forms/adapter/free prose composer, 12 serial local responses. Strict source packets **17→20/54**, strict article **15→15/54**, source-FULL prose 36→29 and source additions 6→12. Preserve gives real shared-denominator ports in Census but loses other knowledge and adds new prose errors. 57-unit trace and seven carrier contrasts. EXP‑24 scientific receipt and lead on frozen copies 53→60 structural only; Y13 separate ambiguity. No historical, native or formal gate change.

**AM002‑EXP‑24 — descriptive DEV, mixed paired gain.** Same whole-source H/X/Y and common final-atom schema: direct A vs B1 meaning units followed by B2 with exact B1 and source. B1 53/54 FULL; B2 30 preserved, 14 partial, 9 lost, 1 distorted; no new FULL obligation. A→B2 raw 36→38, actual packet 21→30, strict in source-free prose 19→27/54 (H3→8/X6→10/Y10→9); source additions 6→7, 7/9 source-full outside full packet, no complete reconstruction. 108 trace rows; no causal B1-only inference. One synthetic compatibility + 15 scientific requests completed. Lead-context probe 82→87 structural on copies separately, no regrade. No gate/native standing.

EXP‑23: paired V/H whole vs part+link strict article **17→27/61**, packet FULL 19→31; source additions 4→7. E whole raw largely human-readable but wire refusal, C not run; 35/82 strictly kept in all A1 articles, no complete article. B separately improves V availability without proving broad relation warrant or text lift. EXP‑22 limited review recorded, never regraded.

EXP‑22 (internal): complete selected-content AUTO extraction and separate authored REF, then six independent-request compositions from structured packets. Per-obligation preservation is evaluated separately at raw, representation, link, availability and article; separate source and packet readings. No formal independent validation.

**EXP‑21 (internal)** is the executed descendant of the EXP‑20/C design, not an update to its historical score. Exact matched inputs and separate P1/P2 prose judgments; elapsed and usage are measured alongside evidence preservation. AM002 remains open.

**EXP‑20 (internal):** scoped predicate/documentary reads and addressable conditional LAB, typed-output computation and proof-sensitive composition inputs. No historical rescore, model run, native issue or gate change.

**EXP‑19 (internal):** retests 5/5, separate 31 atom handoff and five partial document frames, five exact archived composition inputs with separated source/packet review. R08 masked source-true but unwarranted realization. No canonical change; AM002 OPEN.

**EXP‑18 (`PARTIAL`):** results (internal). A 12/15 completed with 31 raw atoms; complete distinguishing triples not established, manual/typed/verifier kept separate. B reused a proved Apollo16 insertion branch with 7→2 typed node reads in both arms, proof work retained; no additional advantage over typed materialization. C one final DART text reproduced R08/R12 but erased documentary family despite the supplied origin. Length/timeout are not semantic errors; neither workspace grants nor gates changed.
**EXP‑17 (scoped LAB):** observed results (internal). Exact archived DART graph, 39 SPP/39 SAS anchors. Full typed query and dynamic molecular closure gave equal boundaries/packets/outputs in five matched configurations; their materialized views have equal bytes and identical 4/6 partial Q2 transfer over Q1. Loss of R05 removes the origin basis, not values; loss of R08 removes the joint historical refinement. P1 32/32 across fresh repeats, P2 125 checked packet claims; no model, live mutation or independent-origin proof. Five atomization triples prepared, not executed.
**EXP‑16 (scoped DEV).** Primary result (internal): 14 historical CONTENT rows replayed, 2 scope-only copies move falsified→partial, none fully supported. 35 historical port refusals diagnosed without presuming duplicates. Three full constructive keyless typed PG reads and three distinct SPP withdrawals; reapproved historical W3 is act-only, W5/6 are separately typed mention refusals. Six new A/S0 windows after §13: 44→42 effective records, 4 source-supported, no complete path or live AUTO native measurement. One tech + six scientific calls; separately sealed evaluation of 13 obligations. Unchanged formal gates and historic scores.
<a id="am002-exp15"></a>

**EXP‑15 (open DEV measurements):** sealed results (internal). Six new windows/55 spans; two technical and 17 scientific requests, one C2 skip; A/B: strict 73/74 records, source-supported independently of key 3/1, no whole speaker-content chain or native AUTO issuance. 29 isolation/mutation cases and 62 checks. Two actual private PostgreSQL act/content withdrawal orders differ in surviving paths and converge only after both withdrawals. Frozen scoring metadata refusal retained; timestamp-only diagnostic and manual audit are separately identified.

## Evidence availability

The [R2 EXP-09–20 package](../research/NOOPEDIA-R2-EXP-09-20/README.md) supports offline replay. Elsewhere, a citation to an internal report identifies the source of a finding; it does not imply that the underlying data are distributed. Missing evidence limits verification, whereas a negative result records an observation.

Internal provenance for the later historical rounds includes the R8 execution report, R9 retrieval report, R10 acceptance record and R11 independent examination. The run sections also name the underlying tests and review packages kept in the full project.

| Material | Available in the public edition | Outside that edition |
| --- | --- | --- |
| R2 language studies | [EXP-01–20 summaries](#r2-studies), the EXP-09–20 study reports, scripts, saved baseline, casebook, result rows and verification manifest. | The three earlier archives used for the optional comparison of the baseline with its sources. |
| External scientific work | [Bibliography](RELATED_RESEARCH_AND_REFERENCES.md) with primary citations, versions and scoped access notes. | Publisher copies, redistribution rights, and uninspected datasets or code. A link does not confer rights. |
| Historical Noopedia experiments | [Research notes](research/README.md) with study IDs, methods, denominators, limitations, and names of underlying records. | Source captures, annotations, model requests and outputs, evaluation workbooks, and replay bundles. The WP6 independent re-audit totals are attributed to the archived acceptance summary; its original audit report was not located in the evidence available for this review. |
| AM001/AM002 | Study and case IDs, comparisons, negative findings, and dispositions below; the [comparative program](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md) explains the research questions. | Frozen runtime data, row-level evidence, verification and blind-review packets, and prototype implementation bundles. References marked *internal* identify the underlying records, not public downloads. |
| TS001 | [Plan and limits](research/ts001-planned-study.md), registered subtests and result contract below. | The full working protocol, fixture design and result template are internal. No run artifacts exist because TS001 has not been executed. |

For earlier AM001/AM002 work, the public record permits inspection of methods, claims and arithmetic rather than full replay. The external ASTRA-R2 replay concerned its own synthetic and manually prepared table experiments. It did not reproduce AM001/AM002 or external authors’ training. Matching hashes verify file identity; independent replication requires separate evidence.

**Architecture audit, not an empirical result.** [Exact source expressions](EXACT_SOURCE_EXPRESSIONS_AND_ASSEMBLY.md) compares four storage options, calculates truncation collisions, and records a bounded storage-layout illustration. The DART source excerpt is unchanged; neither literal assembly nor large-scale atom storage was tested. The real-dossier results and TS001 status below are independent of this design note. Scoped design acceptance (internal) records a reported reproduction of all nine layout results on SQLite 3.46.1 (original illustration: 3.45.1). No new runtime or performance result.

<a id="astra-r2-results"></a>
## ASTRA-R2 — external semantic-model review (28 November 2026; integrated 30 November)

**Disposition for this documentation:** external scoped formal/finite research, package integrity checked and deterministic R2 replay verified; not a new AM001/AM002/TS001 experiment, runtime acceptance, independent replication, or implementation claim. The study targeted layer A at revision `9e582fe65a3db3994b3fa38bdbf44ca9e4c084f9`, with B/C used only for the historical R1 comparison; its reader of A is a researcher's reconstruction. The current docs are a separate later snapshot. See [ASTRA-R2 integration](research/astra-r2-review.md). The internal companion contains the report, data, scripts, hashes and deterministic results. All 39 manifest entries verified; the script reproduced the recorded output byte for byte. Timings were not rerun. R1 input archives, live repository, human gold and independent transfer are not supplied.

| Experiment | Recorded observation | Boundary |
|---|---|---|
| Determinacy and decomposition | 100/256 exact two-projection joins; 156/256 lossy. Twelve positive support histories: instance-specific support determined all six queries; counts/source union fail after withdrawal. | Finite binary ternary relations and declared support-survival policy; not arbitrary text or negative-event coverage. |
| A5/B2/C1 | 72/72 profile round-trips per core encoding; 2,304 equal evaluations; 336 resolvable occurrences; 32 quantifier comparisons matched oracle. | Limited signatures and preserved occurrence table; no complete model proof. |
| H1 | Context-aware substitution 24/24; referent-only 16/24 with six unsafe YES. Independent ambiguity lists preserve 30/30 unary answers but lose 6/45 compound answers. | Controlled artificial cases; no independent reader or language-general result. |
| H2 | Environment-aware readings zero errors on 1,568 cases; capture-prone substitution 296 errors, node-only cache 584. | Finite lexical-binding example, not product cache benchmark. |
| H3 | Grouped applications, Boolean provenance polynomial, minimal grounds and oracle agree in 64 withdrawal cases. | Positive finite acyclic rules, no negation/attack probability or actual-history inference from polynomials. |
| H4 | Direct SQL, typed closure, snapshot and versioned recipe each 48/48; weak BFS 0/48. Calibration change makes 2/48 snapshots incomplete; targeted rebuild fixes them. | Synthetic tasks, budget and topology dependent; warm latency is not full-cycle economics or human narrative quality. |
| H5 | Eight carriers × two tuples = 16/16; changing scale/legend changes the reading; missing legend leaves unknown. | Synthetic annotated media; no automated extraction or arbitrary-carrier validation. |
| Vector controls | Strict before 7/7 chains; 812/4,697 overlap-chain failures; inclusion 175/175; 194/254 incompatibility-chain failures; causal cancellation countermodel. | Conditional formal relations, not changes to 23 catalog flags or native inference. |
| Published numeric tables | 22 manually transcribed cells from UMR, ChartQA, UMRP; eight query answers matched, one correctly indeterminate; swapped ChartQA-M cells reverse sign. | Source role/value binding test, not retraining authors' models or PDF extraction. |

**Reported secondary measurements (not rerun):** the 48 snapshots occupied 1,961 additional serialized bytes and 48 recipes 2,369; reported median warm-read times in microseconds were SQL 7.77, untyped BFS 3.10, typed closure 1.76, snapshot 0.05, recipe 1.63 (nine series of 480 calls; no build/maintenance cost). Do not extrapolate to production. In the published-table check, UMR sentence-level and document-level annotations covered 2,202 and 1,525 sentences respectively, not counts of documents; ChartQA-H/M/Overall differences were +4.76/−0.16/+1.80 percentage points, and the UMRP 4-way MBSE conversion changes were +14.7 Smatch and +11.6 AnCast points. These are manually verified table arithmetic in the declared R2 comparison, not Noopedia metrics.

These denominators cannot be pooled into one accuracy score. Negative outcomes and open questions constrain the design without authorizing schema changes. The [standing program](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#astra-r2-follow-up) records the residual proposals.

<a id="real-cross-source-cohort"></a>

## AM002 — one real cross-source dossier, preparation and reconciliation (no study run)

Preparation report (internal): one Dimorphos–Didymos orbit question, three captured, rights-cleared versions, ten preliminary source loci, separate independently reviewable sources and restricted candidate interpretations. No reading or evaluation in the preparation itself.

<a id="real-cross-source-composition-rc2"></a>

### AM002 RC2 · Consumer packet and paired real article composition

Run record, protocol, source bundle and outputs (internal). Exact accepted RC1 S1/F1 state supplies 39 role-bound semantic and support units plus source addresses, not the prior LAB answer; quote-free consumer parity 39/39, 7/7 controls. Missing essential linkage is refused; R20 is not evidence. Separate clocks, origins, as-cited references and report/model distinctions survive without new canonical records. Compare two direct Sol articles on one question: raw allowed windows A vs LAB package B. Two P1 context-separated, same-model readings each: A 6 FULL twice, B 9/8 FULL (D03 detail can be available yet omitted); one same-model P2 sees the actual packet, not sources, and found no material deviations. At initial delivery external readings were pending; not a statistical or extraction result. B 14,953 vs A 2,647 input tokens; seven exact counts with seven generations. Both texts address sources, but citation resolution is not entailment.

**Separate evidence reconciliation, not regrading.** Historical and diagnostic index: P7c‑E confirms 48/48 address traces, not human semantics; AUTOQA‑03 omits an uncertainty flag in 10/11 cases while retaining fail-closed verdicts. Later diagnostics of normative status, coverage, explicit reversal and compact guards have their own evidence and limitations. Keep reported replays without raw logs separate from directly replayed proof. See the current operational state.

<a id="rc2-final-rc3-offline"></a>

#### RC2 final reconciliation and RC3 offline comparison

The exact RC2 result was accepted in scope: `RESEARCH_DONE / SCOPED_PAIRED_DEV_RESULT / ACCEPT_SCOPED`. RU / EN and evidence. FULL A/B: Sol 12/18 vs 17/18; GPT‑5.6 Extra High (reported label) 10/18 vs 17/18; Google Hydrogen Low (reported label) 14/18 vs 18/18. New P1 total 24/36 vs 35/36; all 36/54 vs 52/54 (+29.63 pp). Eight new P1 and two P2 reviews are byte-pinned, not certified context/model independence. P2 filename GPT‑5.6 differs from declared GPT‑6.2; Google P2 lacks separate provenance declarations. One pair, nine obligations, no general RAG/statistical claim.

Both new P2 note strong retention of quantities, joint bindings, uncertainty and distinct clocks/axes, with less source detail; do not aggregate P2. B omits Daly’s attribution, catalog number (local identity remains), named method-lineage endpoints, and D03’s observation context/telescope role (disputed by readings). Some P1 FULL rationales fill in article omissions from source. Separate D01 diagnostic: the aim of improving measurement precision is stated in D01:L4 and the A-only reading, first verified absent in RC1 manual lowering, present again in B prose by an unknown mechanism. P1 source warrant is not P2 transfer; exact addresses are not sufficient grounds.

RC3 (offline): one unchanged B, two audited compactions, both canonical round-trip and semantic-field parity without audit, 39/39 exact handle resolutions each, separate reject/neutral controls and toy exact insertion. Wire bytes B 51,040 → Named 36,738, Columns 23,646; local pinned Qwen message text 17,261 → 8,820 and 6,321 tokens, not native Sol. LLM readout and prose preservation untested. Methods and proposed next experiment (internal). No new calls or spend, no TS001 or native production result.

<a id="am002-exp-05-native"></a>

### AM002-EXP-05 · isolated native semantic resolution (30 November 2026)

Internal records: RU; EN; bounds. 22/22 preregistered observations in disposable PG16.15 with frozen S3 gates, including typed nested role output, semantic fields+proof, two barrier-ordered races, refusal on stale/new authority, history-vs-current, valid-but-wrong mode and evidence. Experimental SQL joins are not shipped INSPECT. EXP‑05 VERIFY, prior EXP‑04 scoped lab acceptance/addenda; prior scores unchanged. Initial RC3 gate STOP is historical and did not change EXP‑05.

<a id="am002-rc3-model-r1"></a>

### AM002 RC3 MODEL R1 · availability versus model readout

Internal records: Report and exact evidence; separate review/presentation. All six requests returned (59,201 input and 5,868 output tokens). M: 3 valid JSON, 0/3 exact preregistered R08 joint and 0/3 D01‑K09 method/absence/evidence. The unchanged request did not uniquely identify those loci; full/named selected a second valid revision carrier (R16), not proof of inaccessible R08. W syntax-only locator addressability named 26/26, columns 21/27, full 0/53 (53/53 byte-span matches are not line references). One dossier and one sample per arm/task, not a ranking or native-consumer result.

**Six-review reconciliation:** 6/6 archive/JSON pins, 580 presented knowledge records, 1,077 evidence attachments, 106 literal citations; nine preexisting OIDs aligned to original P2 IDs without a pooled score. Distinct first boundaries: D02-K12 changed Moskovitz (2024) to (2023) in RC1 manual lowering; named W faithfully repeated the inaccurate B. D02 initial and total quantities retained original minute values and second uncertainties in B but W introduced wrong units or roles. Both provenance caveats were addressed without regrading originals. Three original first-phase P2 inventories and prospective operator locks/reader isolation not verified; descriptive use only. Primary-source follow-up checked the exact developer instruction (inclusive line numbers), all 53 raw UTF‑8 quote hashes and R05 as a scoped reader inference about a reported episode, not raw-data independence.

<a id="am002-exp-04-bridge"></a>

### AM002-EXP-04 · addressed semantic bridge LAB (30 November 2026)

`VERIFY / SCOPED_BRIDGE_EVIDENCE_COMPLETE / SCIENTIFIC_REVIEW_PENDING`. RU · EN · boundaries. An immutable-foundation A1 bridge reused existing EXP‑02 addresses and evidence; 16/16 authorial expectations, 10 reached the lab consumer (including a semantically wrong admitted swap), 6 precisely unavailable, 4 extra fault controls. Scoped modality/standing are not categorical truth. Existing S3 typed nested resolution is `CONTRACT_INACCESSIBLE` by current contract; no new native execution/production evidence. RC3 6 locked future requests, 0 dispatch, no widening of AM002/G gates.

<a id="am002-exp-03-carrier"></a>

### AM002-EXP-03 · addressed-role semantic carrier LAB (30 November 2026)

Current scoped lab acceptance: external reported result, local exact reproducibility, and separate modalities/coverage addenda (internal). Historical status and readouts below remain as originally delivered.

Internal records: Result, tests and evidence; replay and disclosed review. Eighteen preregistered variants (15 synthetic, three new short windows from one retained NASA source). Sixteen structural admits include three semantic mismatches and one omission; two typed rejects. The constrained lab resolves role paths, signed nondependence, local scope, authorial alternatives and embedded stance without upgrading them to world facts. Reversal and an explicitly mapped technical readdressing preserve 177 reads across all 16 admitted graphs. Exact lead R1 collision and three R2 supplements are now documented without historical revision; the project attestation and scientific lead review do not change the R2 status. Native S3 evidence is separate, nested role dereference not supported by that observed contract. Prospective RC3 MODEL plan (internal): three exact archived carrier payloads pass scoped R08 availability, negative D01 aim remains absent; zero model calls. This result justifies developing existing mechanisms, not modifying the five forms. `VERIFY`, AM002 open.

<a id="cr13-r2-reconciliation"></a>

### CR13-R2 · descriptive reconciliation of submitted reader outputs (30 November 2026)

Internal records: Scientific report and primary evidence; disclosed REVIEW, SHA and replay. Four byte-preserved artifacts: 15+15 schema-conformant individual results, 14+14 ordered comparisons, and 26 evidence-linked obligations. F4c: natural but defeasible actor/holder attribution made categorical in GOLD and L, a candidate reference issue. F2c: omitted focal recollection, distinct from extra source-only context. F6b: an explicit denial of forecast dependence cannot be recovered from the lack of a conditional edge; matched operator scope remains readable. No confirmed GRAPH read error in the adjudicated obligations. Both traces identify as ChatGPT; distinct independent readers and the pre-phase-2 lock remain unverified. Separate descriptive result, not a change to R1 or an AM002 promotion. No new experimental model calls.

<a id="post-cr13-addressed-bindings"></a>

### Post-CR13-R1 · sealed independent views; addressed-binding diagnostic (30 November 2026)

Internal records: Technical report and exact evidence; delivery/pins. **CR13-R2** prepared two 15-case reader packets; neither delivered, and independent semantic review is `NOT_RUN`. **CR‑02/08** reproduced the disclosed repeated-action collision against unchanged R1 `diagnostic()` (external JSON not received); joint `goal/result → action instance` differs even with the same action predicate and inventory. The existing anchored S3/PG16.15 runtime admitted 10 of 12 DEV variants and refused two expected typed violations. Typed paths through support and SAS anchors are addressable; generic qualifiers can contain swapped or dangling targets, while the typed nested role path is `CONTRACT_INACCESSIBLE`. Native composition `NOT_MEASURED`. Technical rename and order controls passed. Three exact fresh outputs reproduced from the disclosed archive; no promotion of the original R1 24/24 or of AM002. Future RC3 protocol supplement (internal) records exact-input and joint-binding checks without changing the historical draft.

<a id="am002-cr13-r1"></a>

### AM002-CR13-R1 · scoped offline goal/intention evidence (29 November 2026)

`VERIFY / OFFLINE_EVIDENCE_COMPLETE / INDEPENDENT_SEMANTIC_REVIEW_NOT_RUN`. English report · Russian report · evidence. The exact D01-K09 source and accepted replay locate missing precision intent at RC1 manual lowering, not at storage or the RC2 B transform. The retained quote is separately retrievable; the B locator is not its text. The article B purpose witness has unknown origin. Historical source-relative P1 and given-base P2 do not resolve the same question.

In 8 families/24 variants, manually composed typed roles and scopes match the 24 predeclared readouts and all 24 matched pairs, without promoting intended or possible outcomes to observed facts. Equal inventories masked alternate host/outcome bindings. The unchanged EXP‑02/1 accepts supported outer content/conclusion only and refuses tested nested goal/result bindings in 22 cases. Disposable S1/F1 and RC2 LAB carry 24 graphs and six controls as opaque semantic payload, including an invalid nested reference; INT‑04 is lineage-only. Not independent gold, runtime composer availability, a new semantic form, or a model run. S3, E/C1/C2 and new P1/P2 not run; AM002 remains open. Future evaluation constraints (internal) are proposals only.

<a id="real-cross-source-composition-rc1"></a>

### AM002 · Real cross-source composition RC1 — scoped mixed result

Decision `8771f776` records acceptance of the exact RC1 result (internal). Separate technical replay confirmed the assessment (environment metadata only in observations); no native or independent semantic verdict follows.

Internal records: Full record; RU report / EN report. One DART orbit/event, three pinned NASA/Naidu/NASA source windows and nine required obligations. A separate post-disclosure review accepted the exact DEV reference (internal), not a new blind reading. Manual source-side lowering admitted 290 records with 39/39 semantic envelopes retained by read-only S1/F1 SQL/CAS; exact typed revision/evolution edge previews refused, not merged as `TEMPORAL_UPDATE`. SQL/CAS → INT‑04 lineage is first observed loss of role/clock/attribution/origin access, despite 65 exact citation-address blocks. Standalone `CONTRACT_INACCESSIBLE`; useful semantics remain in the store. LAB applied joins over visible typed ends; externally checked 9/9/9 base/reverse/R20 omission, 9/5/5 masked roles, 9/7/7 missing actual R12, fixed query population/9 controls. The 12-hour Goldstone observation and two separate histories remain distinct; six scope/origin limits remain `UNKNOWN`. No native production result, H‑S/B, composer or TS001 run.

<a id="real-cross-source-reconciliation"></a>

Separate reconciliation under `51b6cdfd`: exact A-only reading fixed before B disclosure; 10 preliminary obligations, 32 meaning units, 29 relations; static verification 10 B loci, 39 unique reading loci and 140 repeated witness bindings. Source-first matching routes split/joined obligations, omissions and context without count-based recall. Thomas's reported estimate history and method qualifications complement the draft. Keep estimates revised with new data separate from physical changes reported by the model; early NASA reuse adds no independent credit. Exact commensurability, common observation rows and lineage of the revised 33 min remain unknown. Evidence · proposed Q/OIDs · design-level representation. At reconciliation delivery the candidate awaited scientific review. The [separate acceptance and restricted experiment above](#real-cross-source-composition-rc1) do not rewrite that historical state. No truth adjudication or H‑S/B. TS001 and TS001.07 remain `NOT_RUN`.

Post-reconciliation source check (internal): the author traced each of nine proposed OIDs to the fixed windows and documented forbidden substitutions. In D02 the 12-hour marker belongs to the observations, not an estimate's timestamp. Report dependence is not measurement lineage; estimate refinement and physical transition remain distinct. This is not independent review, acceptance or execution of the proposed readout.

<a id="cross-source-prep"></a>

<a id="am002-exp14"></a>

### EXP‑14 — Integrated offline native readout

Results and review package (internal): 37 projection controls; 8 authored B cases / 17 refusals; four profiles on exact archived AUTO, 17 values + 2 links with license vs 15 + 0 without, 2/11 full reads vs 0/11. Four F relation withdrawals preserve exact independently warranted approach-rate SAS within the new native profile. REF separate, K C1 remains missing. no model requests, no historical/stock release changes.

<a id="am002-exp13"></a>

### EXP‑13 — C2 wire fidelity and extended documentary composition

**RESEARCH_DONE / SCOPED.** Report · review ZIP. 3 technical + 24 C2, four S1 cap/parse refusals. P1S0 9/17 warranted, 7 values and no link in native; B old/new 3/6→6/6 authored REF. Same-F real withdrawal removes dependent count only; K expression separately withheld after withdrawal. [Trace](WORKED_KNOWLEDGE_EXAMPLE.md#actual-phobos-trace) · [architecture](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#architecture-start). AM002 open, no formal gate change.

<a id="am002-exp12-r2"></a>

### EXP‑12‑R2 — Structured output compatibility and addressed extraction

**RESEARCH_DONE / NO_ADMITTED_AUTO_BINDINGS.** Report and review: 8 technical + 24 scientific requests to a local model; full parse, 54 emitted AUTO facts/0 strict, 51 paired obligations retained as contract refusals. Paired object inventory improves, admitted links do not. PG16.15 frozen reader, exact EXP‑10/11 history and REF-only 3 full/3 partial. Pilot scope, not formal validation.

<a id="am002-exp12"></a>

### EXP‑12 — Addressed objects, specific roles, staged extraction

**PARTIAL / MODEL_COMPARISON_NOT_MEASURED.** Report: lead 5/5, 27 authored controls, 8 transport mocks, native PG16.15 (EXP‑10/11 byte-exact, REF 3 full/3 partial, withdrawal and occurrence controls). Two local attempts, A/D source rows but no admissible local refs, B/D 400 xgrammar/guidance; C not run and A→B/B→C unmeasured. Reproducible review ZIP; no stock/production changes.

<a id="am002-exp11"></a>

## AM002‑EXP‑11 — semantic normalization, extraction, and the same research core

**RESEARCH_DONE / SCOPED_NORMALIZATION_AND_NATIVE_DEV / NEGATIVE_AUTO_EXTRACTION.** Subsequent reported scientific lead replay: scoped recommendation pending gates, no live lead PG. Report · review and separately pinned EXP‑06–10. 36 authored controls / 15 axes, six recovered equivalences, zero new false equiv; separate historical precision diagnostic, no rescoring. On six real paired windows, 12/12 JSON shapes pass, 26 object memberships unresolved, 12 AUTO stops, TYPED 0/6 actual peer refs. No AUTO repair. REF six native full documentary answers, 12 scalars and six typed relations, distinct source/occurrence pins, reused checks and withdrawal. Offline plus native clean 9/9; 12 local requests without retries or fallback. Prior lead receipts concern EXP‑06/10 offline, not live PG at the lead.

<a id="am002-exp10"></a>

## AM002‑EXP‑10 — calibration, signed scope, and consolidated DEV reads

**RESEARCH_DONE / SCOPED_CALIBRATION_AND_NATIVE_DEV / INDEPENDENT_REVIEW_NOT_RUN.** Report · review and separately pinned EXP‑06–09. Direct V1 versus candidate-blind V2 (13 positive/15 negative): true accepts 13/8, false accepts 1/0, detected 14/6, false rejects 0/4, unresolved positive/negative 0/0 vs 1/9. Full preregistered basis within nominal accepts 12/5. Schema BASE→SCHEMA 4/8→5/8, addressable primary ports 8/8 each; local IDs in relational payloads remain unlicensed. Exact EXP‑09 lead reproduction 4/4 plus 67 new signed controls, original 18 unchanged. Clean PG16.15 corroborates current and history separation, partial receipt reuse and refusal on scope/withdrawal; exact 6/6 exports. 32 serial Qwen requests without retries or fallback. No independent or production claim.

## AM002‑EXP‑09 — semantic warrant and native composition contract

Review and dependencies. Exact retained leads, 18 documentary/10 scalar controls, 15 committed and 4 read-only native controls, separate audit-only history repair. Six windows, three subjects, 24 local trials; BASE/PLUS 1/6 and 2/6 full but 7/12 correct issued values each; REF 6/6 and 12/12. Both Qwen readouts combined approved 71/71 candidates and changed zero answers. Distinguish structural `content` read, scoped warrant, assembly sufficiency and release authority. EXP‑08 limited lead recommendation did not reproduce its native runs; no historical scoring changed.

## AM002‑EXP‑08 — source anchoring, episode composition and epistemic guard

Review and separate reproducibility archives. Four new NASA/USGS windows; 8 local requests. Exact IDs 4/4 input windows (QUOTE/A1 3/4), no increased full source fidelity in the separate DIRECT comparison (1/4 both, REF 4/4). Original native `ROLE_RANGE` for SPEECH/content to a compound remains. Separate direct addressed operands preserve disjoint proofs and episode associations under explicit rules; 15 signed and 5 native controls, full-to-partial on withdrawal. Legacy incoherent history pair observed and refused by a diagnostic wrapper; no old result rescored. EXP‑07 lead disposition remains scoped recommended, not lead-native reproduced.

## AM002‑EXP‑07 — end-to-end real-source DEV

Scientific review and exact artifacts. Five local E calls on five exact NASA/USGS windows; 4/5 documentary answers and 9/12 addressed results without repairing E. USGS onset window stopped before admission (non-exact source quotations); distinct reference ran 5/5 and 12/12. Scoped native witness selection preserved claim roles and provenance, and refused reuse after withdrawing a required ground. Five epistemic controls separate alternatives/absence/negative/conflict/sufficiency; a positive-only diagnostic is insufficient on a signed conflict. No change to gates, authority or scientific acceptance of earlier frozen results. Preceding acceptance and scientific review record.

## AM002 — Qwen MODEL PILOT R2 and EXP‑06 ATOMIC‑R1

New review and primary evidence (internal). Stateless singleton inputs for the new iff AND/OR pilot: 28 local requests, at most two concurrent, strict B 4/4 and W 8/9 twice; both W reports recognized the two rival locations but chose `INSUFFICIENT` rather than `INDETERMINATE`. No independent-reader or MIN-R1 confirmation. One new S3/EXP‑05 adjunct transaction composed four exact witnesses across a staged withdrawal commit at unchanged MVCC snapshot. A separate current gate refused old answer; fresh OR branch served as internal diagnostic only, all grounds lost at `PURGE_PENDING`. Not atomic production release, no historical result changed.

## AM002 — warrant-aware composition and a preliminary local MODEL PILOT

Internal records: EXP‑06; two REVIEW ZIPs. Open constructive DEV: 12 cases in two domains, exact role/instance and supplied AND/OR authorial warrants, LAB/native answer-signature parity with different provenance surfaces. Stable selection receipt saves four logical role resolutions on one repeat (fresh authority remains mandatory); registered S3 selection/output binding invalidated on withdrawal, no publication. New native EXP05-POST-STATIC-01 proves mixed historical seq/current digest, but reuse and post-purge read refused; historic 22/22 not edited. Qwen pilot (internal): six serial local original calls; retained same-model agreement with a one-way AND rule and metaclaim ambiguity found on reconciliation, not blind scientific validation. Formal CR‑07 MIN‑R1 and G1b remain blocked.

## AM002 — minimal CR‑07 preflight, retained trace D and EXP‑05 follow-up

Internal records: Disclosed evidence; current ledger. The new small AND/OR design is blocked before authorship on independent channels; the open packager check (one stub, 11/11) is not H‑S/B. D traces bounded primary records: D01‑K09 aim loss and Moskovitz year drift at manual lowering, correct units/roles lost along B→W, and two retained automatic R3 E cases ending at compiler admission. No matched complete automatic pipeline for these cases; no new stages or scores. EXP‑05 adviser receipt (internal) recommends scoped acceptance pending gates; missing PG16.15 stopped independent replay before native execution. `history+dependence` is a static candidate, not measured. RC3 descriptive VERIFY and formal gates unchanged.

## AM002 — cross-source composition preparation (not a TS001 run)

**`RESEARCH_DONE / SCOPED_LAB_RESULT / ACCEPT_SCOPED`** (decision `fcbdc847` (internal)). INT‑03 S1/F1 made separately versioned attestations and their native evidence paths available in one synthetic fixture. A Q-specific lab derivation retained both incompatible reports and their premises, plus complementary content and a separately evidenced reprint. Moving one report out of scope withheld the joint verdict without hiding the report. The native fields sufficed for that lab operation; native composition and H‑S/B `NOT_MEASURED`; independent semantic review `NOT_RUN`.

3/3 rows, 7/7 controls; 12/12 attestation occurrences, OID slots 15/15/14. Referent totals `3 documents / 4 attestations / 0 verified independent families / 1 reprint / 3 origins unknown`. RU · EN · replay and evidence · [real-candidate preparation](#real-cross-source-cohort). The acceptance record reports that external verification replayed the lab on saved native views only; the Coordinator's prior full local replay is separate. TS001 and TS001.07 remain `PLANNED / NOT_RUN`.

<a id="cr05-cr06-semantic-whole"></a>

## CR‑05/06 — Semantic Whole: stored comparison vs derived order (28 November 2026)

**`RESEARCH_DONE / SCOPED_LAB_RESULT / ACCEPT_SCOPED`** (decision `bc31de80` (internal)). One fixed synthetic source and queried event-frame pair on exact R11 `produce → gate → project → consume`. The full graph and actual standalone closure distinguished explicit `LEFT/RIGHT/BEARER` evidence from an order derivable from the same part fields. Omitting the explicit relation at intake changed its recorded provenance, not the computable `BEFORE`. Removing a needed coordinate without a sufficient alternative left the order unknown. A connected thematic addition had no effect; a narrow event view answered its own task without promising the comparison. No new membership or storage was needed in this profile.

**Evidence:** 7/7 variant rows and 10/10 cross-controls; pair requested/evidence/determinate 7/7/5, narrow 7/7/7. Open synthetic, no independent semantic reading, native answer/H‑S/B `NOT_MEASURED`. The acceptance record reports technical reproduction under Python 3.13.5, with version metadata differing from the 3.12.3 capture (no cross-version byte parity). A separate reported diagnostic found a one-source `TIME_EXPLICIT_CONTRADICTION` refusal; it is outside the frozen controls and does not adjudicate competing source claims. Run state · EN · RU · Exact replay.

## CR-02/CR-08 — typed composition through a shared referent (28 November 2026)

**Acceptance record `7f0fb2cc`:** accepted as `RESEARCH_DONE / SCOPED_LAB_RESULT / ACCEPT_SCOPED`. The record reports 11/11 content pins, 5/5 pre-run pins and lab reproduction from recorded native views; this is not independent S2 reproduction (16 runtime modules external to ZIP). The later coverage/domain diagnostic was reported separately and is not part of the frozen results. See the two-stage evidence audit for methods, denominators, first losses and limits. Native join and H-S/B remain `NOT_MEASURED`.

Internal records: Evidence and scoped result; EN report. Decision `8f71c4b7` prioritized research on role-based composition; it did not approve a schema or engine change. Actual EENT/S2 views produced joint endpoint bindings and pinned identity information from one declared DEV snapshot. One lab readout `Q-CAL-STD-1` / `O-CAL-STUDY` yielded two `MATCH`, one local `NO_MATCH_IN_SNAPSHOT`, two `UNKNOWN_IDENTITY`, and preserved the separation of hiding and assertion status (9/9 controls). Native query `NOT_MEASURED`; zero model calls, no independent review or production assertion.

## CR-02/CR-08 — observed compositional-input boundary (28 November 2026)

Acceptance record `8f71c4b7` (internal): `RESEARCH_DONE / SCOPED_WIRE_RESULT / ACCEPT_SCOPED`. Native query was not measured; historical delivery unchanged.

Internal records: Recorded AM002 witness; English result. `RESEARCH_DONE / SCOPED_WIRE_RESULT`. In one open synthetic family, equal marginal answers do not suffice for a query after a fixed shared-role join. The exact historical R10 transport retained qualified joint role strings and `SOURCE_CLAIM`. The intentionally under-specified label-only inputs had distinct upstream source/record pins but identical complete C1 request bytes; the reversible audit map is off-wire. Native typed join/readout `NOT_MEASURED`; no model calls, independent review or product claim. `H-S/B NOT_MEASURED` is unchanged.

## AM001 and AM002 — scoped semantic studies

The MINI-04 final independent review and final pair map (24 November 2026, internal) supersede the preliminary `PARTIAL` account within that study's scope. The MINI-05 result archive (25 November 2026, internal) contains the report, link-expressivity and pair maps, reconciliation, edge audit, and counters. A prior archive check recorded a valid CRC and 319/319 matching listed SHA-256 digests; that is packaging evidence, not a new experiment or independent semantic adjudication. Neither archive is provided with this documentation.

| Study | Status and scope |
| --- | --- |
| AM001 | Frozen `AM001-PROTO-FINAL-1.0`, experimental baseline; not proof of the universal model. |
| MINI-01–03 | Scoped exploratory studies completed per supplied AM002 roadmap; original detailed results not re-audited in this update. |
| AUTOQA-01–03 | Scoped research closed; AUTOQA-02/03 `PARTIAL / NOT_READY` for autonomous semantic gating. AUTOQA-04 not planned for execution. |
| MINI-04 | `RESEARCH_DONE / COMPLETE_SCOPED`: 12 DEV contrast pairs / 24 cases, 58 historical local calls, independent review of all 24 cases in two substantive requests; 18/24 extracted inputs passed structural checks, 6 compositions blocked. No universal PASS, no human gold. |
| MINI-05 | `RESEARCH_DONE / COMPLETE_SCOPED`: 8 main + 3 transfer synthetic DEV pairs (22 cases); 60 local calls (22 E, 20 C1, 12 C2, 6 L), two-stage independent model review of all 22 cases; 12/22 extracted cases admitted to C2, 10 blocked (9 structural, 1 projection). Nine offline tests and saved-request replay reported successful. No human gold, formal gate or molecule experiment. |
| MINI-06 | `RESEARCH_DONE / COMPLETE_SCOPED`: six development cases, three input arms and two repetitions. Fixed membership did not improve target contextual completeness at a ceiling. See the measured denominators below. |
| REAL-TEXT DEV | Historical frozen R2: `R_BLOCKED / NOT_RUN`. Later independent review of an experimental projection: 45/45 fully represented obligations. A **separate** exact C1-FREEZE-R1 reconstruction was completed and accepted for these windows. |
| AM002-EXP-01 | `RESEARCH_DONE / COMPLETE_SCOPED`, static expressivity and stage-localization analysis, no model experiment. |
| AM002-EXP-02 | Isolated addressable-expression prototype: `RESEARCH_DONE / SCOPED_PROTOTYPE / ACCEPT_SCOPED`; not a change to the frozen result or canonical contract. |
| AM002 AUTONOMOUS R1–R7 | [Scoped DEV results](#am002-autonomous-r1r7): R1–R5 negative at distinct upstream gates, R6 completed the measured chain, R7 compared composer configurations on frozen R6 input. All seven exact results accepted in scope; AM002 remains open. |
| AM002 AUTONOMOUS R8/R9 | [Scoped mixed results, exact archives accepted](#am002-autonomous-r8r9): controlled planning, retrospective P2 evidence recovery and offline selective retrieval. |
| AM002 AUTONOMOUS R10 (CR-08) | [Mixed result accepted in scope](#cr-08--am002-autonomous-r10): cross-expression atomization, semantic matching and fixed-graph multilingual realization. |
| Formal validation/holdout | Not established by MINI, literature or AUTONOMOUS DEV work; G1b paused in supplied evidence. |

MINI-04 findings: beginning/continuation collapse was localized to extraction for T02; T04B was genuinely ambiguous without context, and exact text reconstruction did not establish preservation of both readings; M08 separate report and event dates did not establish precise report-content binding. Operator scope and observation-time interpretation remain unverified in general. `STATE_CHANGES_TO` retained the transition in a limited example. No new permanent form, field or link was justified. Independent categorical agreement is not an accuracy measure. Preserve all raw results and caveats.

### MINI-05 — document-level semantics and typed links (2026-11-25)

- **Context and temporal meaning (M07):** the identical opening sentence denotes an existing state in A (the full 2019 operating period is supplied separately) and the first official opening event in B, with year-level precision. A extraction converted state into event and overextended 2020; C1 B attached “first official” to the museum instead of the opening. Visitor access in 2021 does not date a reopening. The two failure locations must not be conflated. C1 A retained the target distinction but broadened visitor access to general operation.
- **Link endpoints and types (M02–M04):** M04 preserved cause versus sequence and the intended pump; M03A fixed-node L preserved explicit order despite reversed exposition; M03B wrongly proposed a part-of relation from a shared entity. M02 distinguishes identity of events from identity of descriptions; absent identity edges do not encode explicit nonidentity.
- **Attribution binding (M05/M06/T01):** two assignments of propositions to reports by the same speaker produced byte-identical C1 requests. The tested contract did not establish typed proposition-to-specific-report binding; separate dates and generic context links do not establish it. This is a scoped `GAP_CANDIDATE`, not proof of impossibility or justification for a new canonical relation. Different-speaker attribution was representable in a limited T01 reference case. A successful C2 on short textual clauses is not proof of typed binding.
- **Remaining limits:** observation-act attachment, progressive aspect, unresolved ambiguity, group antecedent scope and general extraction reliability are not established (T02/T03/M08). Molecule construction was not tested. The independent review used two staged requests to `gpt-5.5-2026-04-23`, first source-only and then representations and outputs, without coordinator labels; it is not strictly blinded or human gold. Technical blocks are not semantic failures of unexecuted compositions; disagreement between categorical labels and explanations is recorded in the reconciliation. No new field, atom form or canonical link was adopted. The MINI-05 decision recorded `NEXT=NONE`; MINI-06 required separate authorization.

### MINI-06 — fixed membership versus the same graph

The primary comparison isolated fixed grouping: A received flat atoms, B the same atoms plus explicit links, and C the same linked graph plus fixed molecule membership. Six development cases were tested across three arms and two repetitions (36 generated outputs). Pooled across four primary paired repetitions from two cases, B and C each gave **6/6 full contextual slots** (not six per pair). The exact pilot was accepted in scope. The observed difference was zero with B at ceiling. The reported `[0,0]` bounds vary permitted `UNKNOWN` dispositions, not statistical uncertainty. Across active slots B and C both had 36/36 `FULL` in the first evaluation. The secondary B−A contrast was **34→36/36**, coming from two repetitions of a single case, not independent evidence from two cases. Source-fidelity and naturalness were separate outcomes: only 34/36 outputs received the second evaluation; the two missing C outputs for that case were technically blocked, not semantic failures or zero scores. An initial blinding-selection defect was corrected before unblinding without rerunning model generation or the two evaluation passes. These results do not establish equivalence, performance on larger graphs, or the quality of automatic molecule discovery. Primary records: MINI-06 execution, scientific conclusion, paired comparison, and independent review (internal).

### AM002-EXP-01 — static expressivity analysis

The 34-construction analysis traced identical saved MINI-05 M05 A/B C1 bodies (2,461 bytes each) to a missing typed report→content distinction in the admitted R graph, not a collapse between two correct graphs at projection. A literal can preserve wording without supplying a typed consumer binding; V09 gives context, not that exact binding. The separate saved MINI-04 T02 C2 bodies also matched (2,501 bytes each). Nine temporal obligations distinguished V03 address ordering from universal interpretation of start/end/observation roles or causality. This was archival analysis, not fresh generation or a canonical field/vector decision. Evidence: internal `AM002-EXP-01` report, static checks and contract expressivity map. It motivated the isolated addressable-expression profile.

### Real-text representation audit and addressable-expression prototype

The frozen AM001 R2 audit for REAL-TEXT DEV compared two unchanged full source windows against 45 source-defined obligations and seven primary context obligations. The projection audit classified **41 exact, one limited, and three gap-candidate obligations**. Two gaps concerned binding the `offline(SCE)` proposition to the conclusion of the exact diagnosis; the other concerned addressing the two independently represented observations that together support a probabilistic statement. Neither whole window passed representation admission. Generation arms A/B/C, parity and comparative evaluation did not run. This is **`R_BLOCKED / NOT_RUN`**, not a negative grouping result or proof of general inexpressibility.

AM002-EXP-02 subsequently explored `PROPOSITION_REF` and `EXPRESSION_ONLY` in a separate sidecar profile. It tested exact report–content roles, scoped diagnostic operands, and a joint evidence group pointing to the two original observations while preserving the group's support relation. The local output records seven main positive round-trips and 31 negative controls. For the two full windows, the 41 prior exact projections remained intact; the three gaps became candidate exact projections under the experimental profile, while the one limitation remained. The prototype was independently reviewed and accepted for this scoped architecture, code and deterministic result, not as an independent full-window semantic judgment or canonical change.

A separate REAL-TEXT DEV semantic review then checked the experimental projection against the unchanged source windows and criteria: **23/23 in RT01 and 22/22 in RT02** were rated fully represented. The review resolved the earlier limited response-scope case without inferring a precise trigger the source did not establish. This conclusion concerned the exact projected inputs; at that stage reconstruction had not run. The later [C1 experiment](#real-text-dev-c1) measured generated outputs separately. Neither representation nor admission alone establishes narrative fidelity or a grouping benefit. No canonical or frozen-profile migration follows. Primary records: the historical R2 audit, the AM002-EXP-02 experiment and compatibility reports, and the separate REAL-TEXT DEV independent semantic review (internal).

### REAL-TEXT DEV C1

The accepted `C1-FREEZE-R1` study used the two unchanged DEV windows and hand-built EXP-02/1 projections: A exposed atoms with intrarecord semantics, B added separate typed vectors, C added fixed membership to B. Qwen3.8-27B generated 12 narratives (two windows × three arms × two technical repeats). P1 compared to the source, P2 to the exact supplied input. The final result, after bounded expert resolution of specific disagreements, is `RESEARCH_DONE / COMPLETE_SCOPED / ACCEPT_SCOPED`. C−B did not increase CTX (**14/14→14/14**) or all FULL labels (**88/90→88/90**). B−A all FULL was **83/90→88/90** after the allowed adjudication (raw **85→88**), with CTX unchanged. This is a ceiling-limited membership observation, not proof of equivalence or of no value for molecularization. The two archived evaluation STOPs and original/derived grades remain distinct. Evidence: internal C1 completion and scoped acceptance, exact frozen result archive and blind expert review. No real automatic E or L is measured by C1.

## AM002 AUTONOMOUS R1–R7

These studies used the same two known DEV windows and 45 source obligations including seven primary context criteria, except for named synthetic and authored controls. `R1`–`R7` here mean AUTONOMOUS, not the historical REAL-TEXT admission revisions. The exact run protocols, raw responses, ledgers, independent reviews, acceptance records and replay manifests are retained internally under the matching `AM002-AUTONOMOUS-Rn` evidence IDs. This registry summarizes outcomes; it does not imply that those files have been released or that anyone replicated the experiments.

| Round and scope | Recorded result | Boundary and consequence |
| --- | --- | --- |
| **R1 — automatic C2 feasibility** | Qwen3.8-27B: two windows × two technical repeats; 4 E and 4 L calls. E: 44 FULL, 29 PARTIAL, 5 MISSING, 12 UNKNOWN of 90 slots. All 81 records EVENT, absent root source-claim role, 58/58 self-bindings; no vectors returned on these E rosters; **0/4 B**. | Whitespace and paired wording probes localized structural issues but did not repair the baseline. C2 and narrative grades NOT_RUN. |
| **R2 — extractor selection and isolated L** | Qwen transport variants and GPT-6.1 Sol on the synthetic contrast. Sol **10/11 diagnostic FULL** but **0/2 E admission** (empty semantic subjects). A separate valid synthetic roster produced **5/6 required typed links**, no forbidden edge, B PASS. | No eligible extractor, no real C2. Scope of final acceptance closed finance-control finding F4 only for local code and receipts, not invoice verification; the independent REVISE stands. |
| **R3 — extraction contract V2** | Sol V2, 4/4 synthetic E gates and 18/18 diagnostic FULL; real E 2/2 outputs, **37 FULL/3 PARTIAL/5 UNKNOWN** of 45, **0/2** admitted. RT01 scope and quantity collided on one native qualifier; RT02 probable `MOVE` did not fit the provisional-assessment representation. | Both separate bounded repairs rejected. Repair link proposals are not stage L. No real L or downstream fidelity. |
| **R4 — Semantic Compiler / controlled retrieval** | Exact deterministic transform of retained E preserves #28's quantity and scope distinction, but does not decide scope or supply an attribution holder. Two narrow Sol responses parsed and both failed strict quotation-boundary witnesses, despite substantively compatible choices. Separately, curated ranked prefix / typed closure / membership+closure gave **15/18/19 complete cells of 30** under matched byte caps. | Mapping, semantic correction and semantic supplementation require separate provenance. No L or narrative. Retrieval gain localized to a curated qualifier query and one deliberately unranked endpoint; no general ranking or molecule result. |
| **R5 — exact recovery and real L** | Role-local exact subspans recover 33/22 E records using accepted earlier decisions. Both local Qwen L calls complete but **0/2 Strict B**: invalid precondition/host in RT01; RT02 binds one operand of the V13 joint support rather than the group. | Earlier prelaunch STOPs were review checkpoints with no calls. The final B rejection was measured; C2/P1/P2 not run. Later singleton checks are not retroactive strict or semantic passes. Separate authored retrieval controls distinguish rank, closure and membership packing only. |
| **R6 — Strong L and reconstructed narratives** | One Sol Strong L per window; Strict B **1/2**, retained-edge B **2/2** (14/14 and 4/6, preserving proposed joint V13). On recovered E, consensus EL graded E **41/2/2 FULL/PARTIAL/UNKNOWN** and L **14 FULL/1 PARTIAL/1 MISSING/2 UNKNOWN/27 N/A**. Two graph-only Qwen narratives; P1 **38/45 FULL**, **6/7 CTX**; P2 **8/53 NOT_PRESENT**. | First full chain on both windows using recovered automatic E and derived graph admission, not a fresh raw E run. RT01 narrative reversed both correctly directed causes; B PASS did not assure fidelity. C1-B comparison is descriptive, not causal. |
| **R7 — fixed-graph composer contrast** | A historical Qwen original, B Sol original, C Qwen compact, D Sol compact. Exact **55 atoms/18 vectors**; 40,709→19,881 bytes (−51.2%). Composer input counts Qwen 16,137→5,768; Sol 13,581→5,689. P1 FULL **38/43/41/43 of 45**, CTX **6/7/6/7**, P2 NOT_PRESENT **8/53, 0/50, 7/53, 0/47**. Sol B/D retain both RT01 directions; Qwen A/C reverse them. | Six new narratives, no rerun/regrade of A, no new E/L. Sol and compact are a research choice on these cases, not an isolated model effect or proved equivalence. O21 narrator credit was attributed to Aaron in the input atom and reproduced by B/D; P2 did not flag that source error. O22 A/C scored P1 FULL but P2 NOT_PRESENT. |

**Dispositions and grading.** All seven are `RESEARCH_DONE / ACCEPT_SCOPED` for the exact delivered artifacts. R1–R5 are `SCOPED_NEGATIVE_RESULT`, R6/R7 `COMPLETE_SCOPED`. Early REVISE, STOP and archive-time waiting statuses retain their historical meaning. Source-based P1 and exact-input P2 judge different objects, with different denominators. A structural pass is not a semantic grade, `R_EXACT` is not automatic extraction, and UNKNOWN or a technical stop is not MISSING or an observed zero effect. This is neither statistical validation nor a production or canonical contract decision. See [research directions](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#real-text-continuity-through-semantic-planning) for the next question.

## AM002 AUTONOMOUS R8–R9

**R8 — controlled C1, goal change and reference-only planning.** On three new fixed manual DEV graphs, direct 6/6 vs planned 3/6 (three plans rejected structurally). With full (G1) and focused (G2) goals, A→B source FULL stayed **37→37/39** and **11→11/13** on jointly known obligations. All-roster bounds were **[−38.10, 0.00]** and **[−65.22, +8.70] pp**, respectively, not confidence intervals. Of three usable planned narratives, independent adherence found one followed and two partly followed the plan; all three respected initial block order, not necessarily all roots. All 18 P1 reads were usable; original frozen P2 was **2/9**, insufficient for a paired P2 conclusion. The exact archive was accepted; no observed paired source-FULL increase is not evidence of equivalence. R8 evidence (internal) remains immutable. Sol + compact direct is a scoped research configuration only.

**R9 — retrospective evidence recovery and selective molecular retrieval.** On the nine actual R8 P2 responses, all 236 fixed claim labels/reasons/refs preserved. The 19 shortened spans had unique lexical chains; independent review admitted 15, rejected two and left two unresolved. Derived 232/236 usable anchors and six of nine complete *returned-claim anchor* packets; original 2/9 unchanged. No regrading and no claim of whole-narrative inventory coverage. New block/fragment technical contract supports row-local invalidity and quarantines discontinuities pending scope assessment.

On three unchanged G2 DEV graphs, four retrieval arms × nine goal/cap cells: types/closure make B/C/D 27/27 structurally usable versus A 0/9. Required reference coverage 24/35/46/35 of 114; context 11/11/10/11 of 24. Membership-directed C sometimes finds additional references or displaces others under budget; it is an index, not permission to assert bundle contents. D does not improve B under these exact lexical and scope policies. The preregistered B/D payloads are identical in all three 5500-byte pairs; targeted composition `NOT_ADMITTED`. No comparison of newly generated outputs. R9 run state · R9 evidence. The exact R9 archive was accepted (SHA-256 `fc330b27c428281f88139b0499a7a4df88aa88680674697970feb9b2b4592330`); the scoped conclusions and frozen R8 evidence remain unchanged.

## CR-08 / AM002 AUTONOMOUS R10

**`RESEARCH_DONE / SCOPED_MIXED_RESULT / ACCEPT_SCOPED`.** The exact immutable R10 ZIP was accepted (SHA-256 `55171fc4be17f5111a55b85113f9dbfa01369a5091f9b8e49f78b14c5ff06eb8`), citing independent confirmation of 730/730 digests, 28/28 tests, all eight README verification groups, the scientific readouts and the compiler/consumer limits. See the acceptance record (internal). This is a separate decision from the independent prelaunch review; R11 did not start. Six new classes; 54 independently reviewed EN/FR/RU expressions with 44 O/N obligations. Language versions and paraphrases of a class are not independent cases. Manual representability and actual strict admission differ: two graphs replayed for C1, with profile denials for nested reporting, focal certainty and categorical joint support. R9’s joint-support token was implementation-specific; removing it would not fix incompatible producer/consumer ownership and operand roles.

Three classes received automatic E. Raw 27/27 was reviewed independently twice: 15 FULL, 4 PARTIAL, 8 UNKNOWN. Compiler 16/27; S02 only, five of nine proceeded to L, five FULL L and five strict B. All three S02 paraphrases were semantically readable in raw E but not admitted to L. Of 45 equivalent contrasts, 4 confirmed; of 54 minimal-foil contrasts, 12 correctly distinct. The other 83 comparisons are unknown, not merges, splits, or misses. Eleven of the 27 outputs yielded a correct family assignment; 16 were unknown. In S03 the two Russian O/P readings preserve the earlier inner speech in raw E despite strict nested-binding refusal. In S04 the two readers disagree on eight cases about encoding certainty as intensity. These are typed role and scope counterexamples, not evidence that particular languages are inequivalent.

Source-free compact direct Sol on two fixed graphs yielded six narratives, all in the intended languages by an independent target-blind read; 21/21 joint P1 obligations FULL and 13/13 returned P2 claim anchors usable. Neither inventory completeness nor pipeline-wide or universal invariance was established. 56 generations and 56 native counts. Run state · R10 evidence. AM002 remains open; no production or VALIDATION/HOLDOUT result.

## Comparative literature and research directions

The [annotated bibliography](RELATED_RESEARCH_AND_REFERENCES.md) covers atomic claim extraction, decontextualization, semantic parsing and discourse, time and scope, formal legal knowledge, provenance and reconstruction. The [comparative research program](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md) specifies CR-01–09 and a separate LEGAL-01–04 proposal. Unexecuted comparisons remain `NOT_RUN`; a recorded scoped result, such as CR-08 R10, does not close an entire research direction. Reuse existing evidence before scheduling new cases. The live AM002 roadmap remains the execution authority and must be reconciled rather than replaced. Neither literature review nor completion of MINI-04/05 implies that TS001 or formal gates have run.

The permanent scientific research cycle is problem → literature → architectural comparison → minimal controlled comparison (or reuse of adequate evidence) → scientific conclusion → justified model evolution. UMR is an explicit priority for atom vectorization and document-level semantic relations; LR14/LR15/LR34 guide the CR-03 comparison and separate assessment of node and edge fidelity. See the [comparative program](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md). These are adopted research priorities; new comparisons remain `NOT_RUN`.

## AM002 AUTONOMOUS R11 — typed contract transfer

**`RESEARCH_DONE / SCOPED_MIXED_RESULT / ACCEPT_SCOPED`.** The exact archive was accepted after independent scientific examination. This later decision closes R11 only; AM002 remains open. Exact review ZIP · receipt · run state. Eight synthetic DEV families, 48 manual typed expressions (EN/FR/RU); 111/111 archive hashes and 36 tests checked from clean unpack. Original closed metadata incompatibility retained as STOP/NOT_RUN; a separate reviewed metadata-only shim allowed replay without changing the frozen laboratory contract.

A true producer→strict lab gate→projection→consumer path preserved report-owned joint probabilistic support on the bounded witnesses. Closed H-J still lost the permission-to-classify scope: all six closed J04/J05 instances were inconsistent with the source obligation, despite enforced standalone refusal. Open alignment: 30 FULL/54 PARTIAL of 84; closed: 80 FULL/28 PARTIAL/6 CONTRADICTED of 114. Geometry, nested roles and qualitative modal force were visible in tested contrasts; formal temporal anchoring, unrestricted epistemic scope, general invariance and product readiness were not established. R11-E `NOT_SCHEDULED`; no new experimental creates/counts. No native B, new C/D/P runs, canonical change, formal HOLDOUT or R12.

### Research roadmap at 25 November 2026 (historical)

This is the state before the staged literature synthesis and MINI-06 execution. The current dispositions are listed above.

**Historical plan after MINI-05.** The document-level link and context study was complete. The plan proposed reconciliation with UMR (LR14/LR15) and AnCast++ (LR34) in AM002-LIT-01, followed by MINI-06 and real-text DEV reconstruction. It prioritized typed semantic vectors without requiring embeddings or replacing the atom model. It called for mapping relation families to the existing contract and reusing MINI-05/P5/P5R/P7c evidence before testing a new distinction. At that date the plan recorded neither literature results nor a MINI-06 run; the [subsequent MINI-06 comparison](#mini-06--fixed-membership-versus-the-same-graph) has its own record. See the [research sequence](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#research-sequence-and-current-dispositions). Multilingual and legal comparisons remain separate candidates; formal evaluation gates and TS001 are unchanged.

### AM002-LIT-01 S00 — documentation preparation (2026-11-25)

This preparation stage used documentation only. It did not inspect the MINI-04/05 or R1 primary packages available to earlier reviewers; the reported findings and earlier verification scopes were not independently repeated at S00. S00 prepared a project map and evidence inventory (internal) in the full research archive. Preparation status: `PARTIAL` (working plans and primary materials absent); subsequent literature stages `NOT_STARTED`; all new experimental work and independent review `NOT_RUN`. At S00, UMR and AnCast++ were priorities and MINI-06 had not started. The S00 record documents preparation, not a measurement or an admission decision.

## TS001 — Cross-Source Knowledge-to-Narrative Assembly

**Design prerequisite:** The [Comprehensive Atom Model — Design Candidate](ATOM_MODEL_COMPREHENSIVE_DESIGN.md) proposes atom forms and constraints for review. It is not a TS001 result and does not change the status `NOT_RUN`.

**Question:** Can Noopedia generate coherent, substantively accurate, traceable texts from unordered, differently sourced knowledge atoms, without reconstructing an original article, hiding contradictions, or introducing unsupported meaning?

**Scope:** Initial controlled study of atom-based multi-source assembly for encyclopedia descriptions, historical narratives, and histories of understanding. It tests the [knowledge-atom conceptual model](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md) and the [original-sources / narrative-assembly principles](SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md); it does not automatically establish production readiness.

**Current status: `NOT_RUN`** — a protocol and result-recording contract have been prepared, but no TS001 trial results are represented by this documentation package.

**Prospective design update only.** The [TS001 study plan](research/ts001-planned-study.md#prospective-multi-source-and-version-coverage) maps intra- and cross-source disagreement, equivalent and dependent attestations, version correspondence, the four histories, localized accumulation and same-snapshot template reuse to the existing subtests. The separately issued RT-RECON-03 revision 2 is `ACCEPT_SCOPED`: documentary UNION→ACCUMULATED delivered 39→39/42, 18→21/31, and 13→14/16. ACCUMULATED adds scoped descriptive correspondence, not complete native import. The Stage B notes distinguish component from full Coordinator replay; frozen scores are unchanged. Neither supplies TS001 observations.

| Subtest | Short name | Primary question | Result |
| --- | --- | --- | --- |
| **TS001.01** | Corpus and input integrity | Are source versions, atom candidates, semantic gold and source independence recorded and verifiable? | `NOT_RUN` |
| **TS001.02** | Order independence | Does shuffling atoms change factual content or only acceptable composition? | `NOT_RUN` |
| **TS001.03** | Template sensitivity | Can the same atom pool yield distinct, valid narrative forms and coverage choices? | `NOT_RUN` |
| **TS001.04** | Cross-source assembly | Can a synthesis use relevant claims from different sources without relying on a pre-existing article? | `NOT_RUN` |
| **TS001.05** | Provenance and citation | Are generated claims actually supported by exact, independently inspectable source evidence? | `NOT_RUN` |
| **TS001.06** | Semantic-constraint preservation | Are negation, modality, time, causality, attribution, conditions and referents preserved? | `NOT_RUN` |
| **TS001.07** | MPOV and changing understanding | Can different perspectives and historical changes be represented without flattening disagreements? | `NOT_RUN` |
| **TS001.08** | Blind comparison | How does atom-based writing compare with a source-direct baseline under independent evaluation? | `NOT_RUN` |
| **TS001.09** | Updates and reproducibility | Does a changed source affect the right outputs without losing earlier evidence and conclusions? | `NOT_RUN` |
| **TS001.10** | Negative and adversarial controls | Does the system reject misleading combinations, missing evidence and false causal or temporal connections? | `NOT_RUN` |

### What counts as a result

For each execution, report **both** claim-level correctness and narrative usefulness, not a single opaque score. At minimum record:

1. Source/corpus manifest, license and access conditions, source/version identifiers, origin families, input atom inventory, unresolved/held candidates and a frozen review set.
2. Execution manifest: code commit if available, models, prompts and parameters, templates, shuffle seeds, exact input hashes, environment and cost/latency when measurable.
3. Atom-level source-support and coverage denominators; generated factual claims traced via their knowledge atom and supporting interpretation (CIN) to exact occurrence (SAS), version (VER) and evidence constituent, with DOC identity and unsupported claims recorded.
4. Fidelity errors (referent swaps, polarity, modality, condition, time, causation, attribution), omissions, contradictions and citation failures.
5. At least two separately assessed outputs for each required template, blinded evaluators, disagreements and adjudication records, and comparison with the declared baseline.
6. Result for **each** TS001 subtest: `PASS_SCOPED`, `PARTIAL`, `FAIL`, `INCONCLUSIVE`, or `NOT_RUN`; separately state the global disposition and what remains untested.

The test program requires documented case selection, controls, review instructions, acceptance criteria, and a traceable result record for each run. A defined protocol is **not a test result**.

### Mandatory publication and revision rule

**Every concluded TS001 run, including a failed, partial, or inconclusive run, must be recorded in the published documentation:**

1. **`docs/RESEARCH_TESTS_AND_RESULTS.md` (this file):** set the global status, populate every subtest's result, summarize measured denominators, failure modes, limitations and evidence links; record exact run IDs and the assessed source/code/model scope.
2. **`docs/SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md`:** update the TS001 evidence section with what the run establishes or fails to establish about unordered, cross-source narrative assembly. Do not describe a hypothesis as proven.
3. **`docs/KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md`:** record any demonstrated implications for logical atom structure or unresolved representation gaps. Do not turn a small pilot into an unreviewed permanent-schema change.
4. **`docs/TECHNICAL_FOUNDATIONS.md`:** update the tested implementation boundary and constraints, if the run actually tested them.
5. **Evidence retention:** retain complete test inputs, independently reviewed outputs, negative controls, and exact run manifests so the published summary can be audited.

The summary must distinguish **source fidelity, source support, epistemic warrant, narrative coherence and product readiness**. A passing presentation test cannot automatically authorize world-fact verification, schema modification or production release. Do not delete negative controls or replace the baseline after viewing results without documenting an explicitly new run.

### Result summary — pending experiment

| Measure | Observed | Interpretation |
| --- | --- | --- |
| Tested real source cohorts | Not run | No real corpus evaluated under TS001. |
| Evaluated generated outputs | Not run | No blinded comparison measured. |
| Claim-level source support | Not measured | Cannot infer factual accuracy. |
| Evidence/citation integrity | Not measured | Cannot infer traceability in generation. |
| Semantic constraint violations | Not measured | Cannot infer safe reconstruction. |
| Essential content coverage | Not measured | Cannot infer completeness. |
| Independent narrative-quality scores | Not measured | Cannot infer coherence. |
| Global TS001 conclusion | **`NOT_RUN`** | Protocol prepared; empirical conclusion pending. |

See also [documentation evidence boundaries](DOCUMENTATION_SCOPE.md): implementation status, experimental success and philosophical ambition are distinct categories.

## AM002-LIT-01 S01 — literature analysis (2026-11-25)

`RESEARCH_DONE / COMPLETE_SCOPED` (literature only). LR14 and official companion materials studied as recorded in source notes (internal); six published/guideline examples and a separate illustrative museum analysis distinguish node, assertion, event identity, temporal attachment and cognizer commitment. The report and proposed comparisons are internal. S01 did not have the corpus files or the primary MINI records. No new model requests, human gold, independent review, benchmark or experiment (`NOT_RUN`); MINI-04/05 and AUTOQA historical statuses/results unchanged. No change to schema, frozen AM001, vector inventory or gates. S02 had not started at that point.

## AM002-LIT-01 S02 — comparison of UMR relations (2026-11-25)

`RESEARCH_DONE / COMPLETE_SCOPED` for LR15 reading and CR-03/LIT-B design comparison; frozen runtime/primary evidence `PARTIAL`. The internal report includes a 38-mechanism comparison, a pipeline comparison, and notes on molecule design. LR15 reported results are external parsing metrics, not Noopedia measurements. MINI-05 M02–M04 scoped findings are reused for planning; M05 specific report/content binding and M07 E/C1 failure locations retained, no new adjudication. No new experiments or independent review (`NOT_RUN`), no human gold, no change to frozen AM001/MINI records/gates. No molecule experiment. MINI-06 had not started at this stage. The comparison informed its design but did not establish readiness to run.

## AM002-LIT-01 S03 — AnCast++ literature and evaluation proposal (2026-11-25)

`RESEARCH_DONE / COMPLETE_SCOPED` (LR34 FULL_TEXT, analytical method); primary Noopedia evidence and frozen-contract completeness PARTIAL. The report, evaluation method, and design notes are internal. Six manual ILLUSTRATIVE_DEV contrasts are definitions, not new model runs or human gold. The reported external parser scores are not Noopedia measurements. Preserve MINI-04/05 closed scope and E/L/C/B/D counts; no recomputed scores from incomplete evidence. New experiments and independent review NOT_RUN; no AUTOQA-04, new gate or MINI-06 execution. The comparison informed planning but was not sufficient to start MINI-06.

## AM002-LIT-01 S04 — contextual atomization literature (2026-11-25)
`RESEARCH_DONE / COMPLETE_SCOPED` for selected LR05 reading and design comparison; primary evidence and exhaustive appendix reading PARTIAL. Report, crosswalk, routing. M07 A extraction and B reference reconstruction errors remain distinct; T04B unresolved readings not certified by EXACT_MATCH. No new calls, human gold, independent review or tests (`NOT_RUN`). No changes to AM001, MINI-04/05, AUTOQA or gates.

## AM002-LIT-01 S05 — MinIE (literature-only, 2026-11-25)

`RESEARCH_DONE / COMPLETE_SCOPED` for LR09/LR47 reading and design mapping. The S05 report, proposal on operators and granularity, design comparison, and proposed tests are internal. External scores are not Noopedia measurements; 7 manual ILLUSTRATIVE_DEV contrasts are not experimental cases or human gold. Primary MINI and frozen contract unavailable; historical summaries retained without new adjudication. T02 onset/continuation collapse is an E issue, not proof of universal R failure. M05 remains the existing scoped gap candidate. No new experimental calls, independent review, schema/field/V-ID, gate or historical result changes. All proposed comparisons remained `NOT_RUN`.

## S06 — AM002-LIT-01 temporal semantics (literature only, 2026-11-25)

LR19 MATRES main text and LR49 appendices support the distinction between start-point ordering and full intervals, and between anchorability and actual occurrence. S06 report (internal) records five illustrative topics, source locators and limits; the internal temporal comparison and proposed tests distinguish design analysis from empirical support. Existing MINI-04/05 summaries are reused for T02/T04B/M08, state transition, M02/M03/M04/M05/M06/M07; no original payloads reviewed or metrics recalculated. V03 endpoint-role ambiguity and remaining interval/observation/scenario contrasts are research questions, not new verified failures. No new tests or independent review (NOT_RUN); frozen runtime UNVERIFIED. Historical results/statuses/gates unchanged. No AUTOQA-04 or MINI-06 run.

## AM002-LIT-01 S07 — literature record (2026-11-25)

Scoped review of LR01 LegalRuleML and LR02 abstract, not an experimental run or legal verification. `RESEARCH_DONE / COMPLETE_SCOPED`; standalone XML and primary/frozen evidence `PARTIAL`. 26 analytical mappings; five official examples reviewed as published Annex F excerpts. The report and proposed tests are internal. Existing M05 binding gap and M08 group-scope limits retained; no new conclusion about frozen expressivity. One conditional priority contrast deferred pending reuse audit. All new experiments and independent review `NOT_RUN`. Historical MINI-04/05 and AUTOQA records, G1a/G1b and LEGAL-01–04 unchanged; no new form or vector.

## AM002-LIT-01 — S08 synthesis (2026-11-25, literature record)
`RESEARCH_DONE / COMPLETE_SCOPED` for the literature synthesis; primary experiment/runtime/working-plan verification `PARTIAL`. Final report, synthesis, UMR-to-molecule map, future research. All seven analytical reports and 175 mappings retained; 57 consolidated groups, not experimental outcomes. Existing M05 scoped GAP_CANDIDATE, M07 A:E/B:C1 and T02 E loss retained, no new adjudication. V03 endpoint/point-role and group/operand interpretation unresolved. MINI-04/05 closed scoped; AUTOQA-02/03 autonomy NOT_READY; G1a frozen, G1b paused. MINI-06 ready only for scoped planning, not freeze/run. No new model calls, human gold, experiment, independent review or recomputation; no changed AM001, V01–V23, YAML or gates. Not AM002 completion. Historical claims of earlier archive checks refer to earlier editors, not S08 raw verification.

## LIT-C — targeted literature supplement (2026-11-26)

**Integration at the literature stage (historical):** merge and preservation checks. At the time of integration, the follow-up MINI-06 protocol was `DRAFT / NOT_RUN`, for design review only. The later completed run is recorded in the MINI-06 results above. No change to the status of AM002 or any historical run; design review (if completed) is not evaluation of new model outputs.

`RESEARCH_DONE / COMPLETE_SCOPED` for DisSim/WebNLG reading and comparison; broader LIT-C sources remain unread. No new experiment, independent review or runtime verification. Report; protocol input; EXP-01. Existing evidence reused: P5R synthetic weak/held and state controls, MINI-04/05 scoped failures, P7c-E distinct discourse errors and absence of independently scored semantic gains. At this stage MINI-06 was `COMPARE_PROPOSED / NOT_RUN`, ready for restricted protocol design only; the later scoped pilot is reported above. No changes to historical results, AM001, AM002 overall state, AUTOQA or gates.

## AM002 AUTONOMOUS R13 — first loss and source grounds (2026-11-28)

`RESEARCH_DONE / SCOPED_MIXED_RESULT / ACCEPT_SCOPED` for the first offline stage. The exact delivery was accepted in message `7b3684ce`; the reported external reproduction does not change the observations or add an independent semantic reading. The later, separate R13-B mandate and preflight do not change this result. On four open EN DEV families, the unchanged F1 store retained correct incomplete readings, but 8 intentional one-coordinate shifts and 4 shortened declared evidence chains passed structural checks. The first difference is distinguishable at prepared interpretation, candidate SPP input or evidence linking; this is not evidence of spontaneous extractor or Product2 failure. An exact quote, stance and output binding do not establish source entailment. No autonomous approval or new independent reading; no model or paid use, no second stage. Run and exact ZIP · matrix. The R12 closeout record takes precedence over the historical no-result note below.

## AM002 AUTONOMOUS R13-B — independent reading preflight (2026-11-28)

`PARTIAL / NOT_MEASURED` under the separate conditional mandate `c8454814`. A single open technical fixture reproduced A/B/C/W packaging, but no independent closed-set custodian or complete reader/reviewer roster was confirmed. Closed preparation, exact review, freeze and reveal did not run; 0/8 readings and no external spend. This is not evidence for or against H-S/B or the semantic outcomes by class. Preflight record and exact ZIP. This exact historical delivery was accepted in scope; the STOP is unchanged.

## AM002 AUTONOMOUS R13-B-R1 — isolated author intake (2026-11-28)

`PARTIAL / ACCEPT_SCOPED / AUTHOR_INTAKE_STOP / H-S/B NOT_MEASURED`. The exact partial delivery was accepted in `a543b064`; additional technical checks are not new semantic evidence. A separate local AI author returned one family entry out of six; the response stopped at corpus intake, not semantic review. No independent reviewer/reader roster, no target freeze or release, 0/8 independent readings and no external spend. The narrower B/W study did not run either. Record and exact ZIP. Do not repeat full R13-B or reopen the rejected draft. The minimal AND/OR B/W comparison is a future proposal only, after confirmation of separate eligible channels and under a separate mandate; otherwise defer H-S/B without holding up other AM002 work. Historical R13 and R13-B evidence is unchanged; AM002 remains open.

## ASTRA-DOCS-01 evidence reconciliation

On 28 November 2026 the auditor regrouped the archived C1 paired obligation rows (internal). Over the two windows and two repetitions, B and C both had 88/90 FULL, including 14/14 primary contextual slots. All 90 B→C pairs retained the same grade. A→B had five PARTIAL→FULL transitions (83→88/90), with no change on the 14 primary contextual slots. The two residual PARTIAL slots leave room on the all-obligation measure even though the primary subset is at ceiling. These are pooled repeated obligations. This arithmetic checks the published aggregates; it neither rereads their semantic grades nor replicates the generation. The calculation and exact counts are part of the internal ASTRA-DOCS-02 archive.

Separately, a finite scope calculation enumerated all 16 two-by-two Boolean relations for “each investigator checked some record” versus “one record was checked by all investigators”. Exactly two models distinguish these readings. This supplies a mathematical negative control for CR-02. It tests a scope-erasing abstraction; it does not measure any Noopedia encoder or change AM001/AM002 outcomes.

The R12 approval accepts the H-N/H-P protocol. This audit predated the [scoped R12 result](PROJECT_STATUS.md#research-after-r11). It recorded authorization, not execution of a new Noopedia experiment. The scientific comparison and proposed agenda are indexed in the [comparative program](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#project-wide-research-agenda).
