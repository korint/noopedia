# Noopedia — Knowledge Lifecycle and Architecture

The diagrams are available in the [file map](FILE_MAP.md#architecture-diagrams). Named operational records, transport receipts and implementation snapshots are internal evidence. [Evidence availability](RESEARCH_TESTS_AND_RESULTS.md#evidence-availability).

**Knowledge → Atomization → Accumulation → Retrieval → Reconstruction**


Noopedia aims to preserve a claim through a change of source version, use or presentation. A reader should be able to recover what was asserted, under which conditions, by whom and on what evidence. A later correction can change which reading is current without erasing what a previous edition said.

| Stage | What must remain recoverable |
| --- | --- |
| Knowledge | The source version, relevant passages and context needed to interpret the claim. |
| Atomization | A meaningful unit with its roles, qualifications and evidence. Several observations can remain individually addressable within one atom. |
| Accumulation | Additional support for equivalent knowledge, distinct origins of attestations and separate records of incompatible or unresolved readings. |
| Retrieval | The requested binding or expression, its governing scope, the necessary dependencies and any material omissions. |
| Reconstruction | An account that preserves the retrieved meaning and identifies the documentary basis for each claim. |

The [R2 working specification](ATOM_SPECIFICATION.md) defines five forms and distinguishes established structure from proposals under review. The [worked JSON examples](ATOM_WORKED_EXAMPLES.md) use that profile. The [architecture diagrams](#architecture-start) and [protocols](#execution-protocol) document earlier, separately versioned implementations and experiments. Their field names and intermediate stages are not additions to the R2 grammar.

## Evidence for accumulation and retrieval

[R2 language experiments 15–17](RESEARCH_TESTS_AND_RESULTS.md#r2-studies) tested deterministic readers with stipulated matching and simulated revisions. Across 2,400 report permutations, accumulation preserved the expected scoped support. Overwriting lost meaning or support in every order and changed the winning claim with order in 19 of 20 sets. In the correction study, a flat eligibility filter left dependencies unresolved in 108 of 220 snapshots. In the provenance study, edition counts overstated verified origins in 27 of 30 networks. These controls test what follows from supplied matches and origin relationships, not whether a system can discover them in new documents.

The [9 December 2026 design](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#atomic-input-and-typed-references) distinguishes an object's technical identity from its names and both levels of classification, which are knowledge expressed in atoms. `UNITS`, editor controls and default displays derive from selected atoms. The [ten templates](reference/NOOPEDIA_2_TEMPLATE_SYSTEM_V2_UPDATED.md) and [fourteen layers](reference/NOOPEDIA_2_LAYER_MODEL_V2_UPDATED.md) organize inquiry, linking, interpretation and reconstruction. The [prototype](research/atomic-input-and-unit-objects-review-2026-12-09.md) tested isolated source snapshots. Deterministic normalization and validation can commit a versioned candidate or retain non-admitted RAW material. Semantic justification requires a separate assessment.

## Research transport and historical implementation evidence

AM002, EKE and ARCH identifiers below refer to their respective studies. Their acceptance applies to the tested operations. In particular, EKE revision labels such as R2 do not refer to the R2 atom language.

The active research API policy and Responses v2 custody contract govern response handling. Transport and settlement deliver the exact selected assistant bytes or record local unavailability. Neither outcome decides graph admission or documentary support. The implementation discards opaque provider fields without searching them. An exact match to the configured key withholds the affected material; secure loading, authentication and applicable system-wide protections remain in force.

R5 Stage B (internal) accepted the tested private lineage, custody, settlement and release of the specific reviewed pairs. The earlier screening procedures are historical evidence. This assessment established neither universal security nor production readiness and conferred no authorization for a new run.

In AM002-RT-RECON-04 (internal), reopening the shared store by namespace reproduced the retained inputs. A separate repair recovered an attributed finding and an explicitly unknown value without changing the historical head. Acceptance covered recovery and reconstruction in that study. Full nested S1/F1 access and correct attachment of native evidence to the applicable source remain incomplete. The common addresses used to assess output claims belong to the study, not to the atoms.

EKE-04C (internal) tested how a local candidate becomes an admitted premise, how a rule qualifies its use and what a consumer can then read. The authored rule assumed correct versioned inputs. On the observed graphs there was no exact use for the nomination and the reported binding was absent, so no parameter checks ran. A context-only result did not create membership. Acceptance covered the offline experiment.

EKE-03 (internal) recorded six BASE edition additions and six addressed A1 editions. This count establishes neither accumulation over time nor independent corroboration. The P01/P02 overlap did not justify merging the two, and a validated cost receipt did not resolve the historical V2 stop. The study distinguishes generation, admission, documentary support, eligibility for use, retrieved coverage and composition fidelity.

The isolated ENGINEERING-API-01 response boundary hands exact screened assistant bytes to the existing EKE implementation. Its versioned live successor preserves the distinction between provider framing, typed completion, selective custody, accounting, effective retention and knowledge admission. It supplies exact assistant bytes, not a reconstructed envelope, to unchanged R5 readers. Its experimental catalog adds no canonical lifecycle rule, atom or state. The v2 authorization overlay separates consent to standard retention for exact permitted sources from independently unverified administrative settings. Actual R5 readouts distinguish source warrant, unchanged admission, partial operating subsets, structural membership and withheld lifecycle operations; a validated cost receipt does not clear a security stop.

DEV continuation: EKE-03B-R1 (internal) distinguishes a complete terminal model response, readable raw content, and admission to the knowledge ledger. The transport correction reached the first two for P01 A1; the unchanged numerical gate refused the third. The historical BASE edition remained the only admitted graph, with no accumulation or migration claim.

DEV evidence: EKE-03B (internal) appended six version-pinned sources through the experimental intake, but had only one admissible BASE graph after the stop. Exact-use and directional grants fail on a changed source edition in the authored controls; they do not carry to a new version or independently add source warrant. No inference about general cross-source accumulation or production lifecycle follows.

EKE-03A Addendum 03, accepted within scope (internal): a joint parameter sample carries owner, provenance, roles, applicability and typed addresses. Role exchange alone cannot license parameter transformations. The fixture inverse grant pins the exact joint input and declared model/profile; changed input or revocation blocks it without changing documentary content. Relocation alone does not rebind the article referent.

EKE-03A offline evidence, accepted within scope (internal): an execution address pins source edition, graph, occurrence, context/binding, qualification and policy. A revoked decision is retained, not reactivated by repeating its digest. Location or label changes are not semantic rebinding. A reference can be detached only with resolved roles, sufficient context, or exact recoverable versioned dependencies; unresolved and stale references are explicit. Derived molecular revision must not silently revise assertion meaning. This is not a production authority or storage migration.

Experimental EKE-02-R1 (internal) revalidates exact scope, occurrence address and active evidence for a supplied event-description reference; a later edition or repeated ordinal cannot reactivate it. A changed signature, mapping or policy withholds an older qualified context effect. Historical reads remain available. Acceptance covered this version-specific behavior. ARCH-02 C1 remained unchanged.

### Historical representation and read contracts

[EXP-35-R1](research/am002-exp35-r1-occurrence-transport.md) retained the five forms, A5+ as its principal representation, V1.1 for reading and OCC-R1 for transport. The study recorded correspondence without rewriting the inputs, derived views from graph links and retained access to the original graph. Acceptance did not extend to arbitrary identity, nested traversal or superior retrieval. Neither OCC-R1 nor K2 became a general contract.

EXP-36 reused occurrence addresses and technical dependencies when adding a source, simulating a new edition and reconstructing a historical one. A readable proposal could still fail technical admission. The accepted structural result did not establish new semantic vectors or cross-source correspondence. [EXP-36-R1](research/am002-exp36-integrated-lifecycle-and-qualification.md) tested versioned permissions for context and retrieval of required dependencies. The assessment covered the specific uses tested, not a general translator or production policy.

ARCH-REVIEW-02 informed the EKE-01 experimental engine. Its accepted results cover simulated immutable editions of one source, historical access, revalidation after a missing dependency and non-transfer of evidence between uses. Stale addresses remained inspectable historically but were ineligible for current operations. Withdrawal did not disprove the original assertion. These tests did not establish autonomous correction or identity resolution.

**EXP‑33B boundary (DEV, non-normative).** A well-formed graph, explicit role binding and recoverable knowledge are different observations. New LAW probes distinguish reversible extraction of a typed dependent occurrence (an unchanged EXP‑32 operation) from authored reconstruction of a prose role (RESCUE). The latter needs separate semantic evidence, even when the historical projector accepts it. In one authored reconstruction, `future` no longer unambiguously qualified the benefits rather than the onset of eligibility; a model patch also weakened roles inside edited records despite keeping unrelated ports intact. The pilot FRAME and LOCAL methods are one-step prompting, not measured standalone intermediate artifacts. Graph-only diagnosis, source-grounded correction and technical intervention remain separate experiment stages. See [the recorded observations](RESEARCH_TESTS_AND_RESULTS.md#am002-exp33b).

**Accepted partial composition evidence, not implementation validation.** [EXP-34A](RESEARCH_TESTS_AND_RESULTS.md#am002-exp34a) preserves the distinction between semantic content, occurrence context and warrant. Use DIRECT as the practical experimental baseline and keep template-aware selection and versioned molecules in research scope. EXP-34A neither evaluated V1.1-based selection/composition nor altered the production lifecycle or five forms. [Downstream composition requirements](research/am002-exp34a-composition-synthesis.md#arch02-composition-handoff) do not amend any frozen research contract.

**Accepted experimental read contract, not an architecture change.** [ARCH‑01‑R1](RESEARCH_TESTS_AND_RESULTS.md#am002-arch01-r1) distinguishes lexical capture from displayed binder scope and exact ancestor targets from inheritance. With A5+ principal and K2 optional, use `effective_modifiers` and `read_bundle` for bounded observations. A bundle preserves uses and warrants without turning dependent expressions into facts; a detached bundle is not a standalone proof. Use canonical non-negative JSON integer indices and integer resource limits in later experiments. These findings do not alter the five forms or this lifecycle, mandate new physical records, or authorize production use.

**ARCH‑01 — scoped research acceptance, not contract adoption.** [The comparison](RESEARCH_TESTS_AND_RESULTS.md#am002-arch01) retains the distinctions from scoped EXP‑33B and the three completed consultations. An exact expression version can be reused at separate addressed uses with local context/binding; a use is not automatically an assertion or an independent source. A5+ and isolated Call/Op/Bind share one experimental read algebra, with no established migration benefit. Validated role and context observations in the fixed set do not erase the later reader disagreements (scope closure, terminal role, parameter context, finite-model checks). Keep the current lifecycle, five forms and historical projection. No SOF, editor stage, standalone RESCUE converter, production schema or new atom form is adopted.

<a id="exp32-occurrence-normalization"></a>

## EXP-32 — Accepted scoped occurrence-bound normalization (experimental, non-normative)

Separate EKE-03B-R2 value-readout delta: exact original versus type-aware replacement, explicit nonvalue availability and preserved incomplete roots, with a different version and experimental standing. Operability, documentary support, technical admission and scientific acceptance are separate. R2 Stage B accepts only the exercised experimental scope. In the R3 readout the two BASE editions accumulate as separately available records, with no identity, revised source, or warrant transfer; A1 has only the prior developmental edition. A complete frame on verified TLS and validated usage can coexist with withheld scientific material and a campaign stop. R4 exercises isolated withholding with independent continuation and a later mandatory stop; neither a withheld nor a safe incomplete response enters the knowledge ledger. Its scoped acceptance preserves that experimental custody distinction without adopting a production security policy. The two BASE editions and one developmental A1 edition are unchanged. No revision to EXP-32 or adoption of a general canonical value or lifecycle schema.

[Observed in the offline experiment](RESEARCH_TESTS_AND_RESULTS.md#am002-exp32): a private addressed `expression_only` child can replace one typed inline occurrence in the unchanged legacy projector. The envelope keeps the host slot, scope/order, physical target and inherited source association distinct. The edge means **use in this context**, not an independent assertion or license to share by equal JSON. A consumer must carry the map; the new upper-level evidence wrapper is not a finer citation. Closed typed-role aliasing is separate from decomposing prose. Scientific acceptance is scoped to the tested wire contract, with the transformation map mandatory and attribution only inherited. The experiment gives no basis to change the five fundamental forms. No storage migration, general context binder, new atom form, or product integration was adopted.

[EXP‑33A follow-on](RESEARCH_TESTS_AND_RESULTS.md#am002-exp33a): all 20 automatic Census outputs had identical P0/P32 packets under the same accepted normalizer and address-map checks. The 14 direct refusals (prose guards and one missing required role) did not match the two allowed repairs. A focused reading witnessed addressable common-denominator roles via one shared argument or separate explicit references; repeated descriptions did not suffice. The subsequent first-reader continuation distinguishes a documentary join licensed by a uniquely identified event, releaser and product from an explicit, reusable role or co-reference (Y03). Loss of that event cannot be repaired by taking a date from the document; a negative association (Q10) likewise cannot establish object identity (Q11). Adjudication retained the documentary join while requiring an explicit released-item role for structured vintage, a resolvable negation target for Q10, and separate product/document identity for Q11. Scope weakening by OR over assertions is not the same as alternatives under a role. The compact audit separates RAW organization (61 Qwen full-D/partial-A historical rows) from technical admission (20 Qwen first D losses), including numeric count roles blocked by a prose qualifier in the same record. That is a candidate for scoped decomposition or reversible separation, not proof either is safe. Constructive witnesses and implications (internal). Acceptance was limited to the tested source and profiles: local 1:N correspondence does not require a canonical graph, and no observed failure supplies a counterexample to the five forms. That is not evidence of universal sufficiency. These are evidence criteria, not new join rules or permission to broaden normalization or integrate into the product.

<a id="exp31-refinement-boundary"></a>

**EXP‑31 refinement and carrier boundary.** [Actual packet readback and transfer](RESEARCH_TESTS_AND_RESULTS.md#am002-exp31) distinguish the producer's prior graph from what a consumer really receives. One common addressed total repaired two documentary shares without changing their quantities or roles. In a separate case, making multiple consequences depend on one expression increased losses when that expression was refused, and a fully written conditional disappeared under a laboratory nesting bound. Prefer a valid shared target and preserve separately typed antecedent, scope, consequence and standing; verify documentary fidelity, addressability and packet presence independently. This is a studied organization pattern, not a new verifier or change to the BASE schema.

<a id="exp30-fidelity-boundary"></a>

**EXP‑30 producer boundary.** [High-fidelity B2](RESEARCH_TESTS_AND_RESULTS.md#am002-exp30) held the BASE interface and local projector fixed. Distinguish the raw model's claim, closure/admission and actual packet knowledge. Two near-identical denominator strings are not a shared addressed total. A valid ref to an issuance event is not a ref selecting its issued recommendations; a document's printed editorial date is not observation or revision time. A structured `OR` can still be on the wrong level: beneficiary relationship types are not alternative propositions about which categories are included. These are review distinctions, not new grammar, execution semantics, or a universal verifier.

<a id="exp26-ext-boundary"></a>

**EXP‑26 and EXT constructive boundary.** [The two-study baseline](RESEARCH_TESTS_AND_RESULTS.md#am002-exp26-ext) distinguishes expressiveness, authored evidence, automatic extraction and the use of an admitted packet. EXT reuses the historical projector and endpoint resolver through a separate DEV source-provider adapter. The authored graph, resolved packet, structured cards, deterministic paragraphs and later free articles are different artifacts. The subsequent assessment scored source fidelity (P1) and actual-packet fidelity (P2) separately, without blind or independent review sessions; a valid path or mapped clause does not establish semantic completeness.

Distinguish an object in a semantic role from an addressable statement *about* the object: a valid link can substitute the wrong level. Named `expression_only` records can share a non-asserted operand without promoting it. A listed nested-expression output path is not a legal inbound producer reference in this profile. Documentary scope is readable, not necessarily executable. [Darwin's scoped conclusion, CC0's two conditions and Triton's roles](WORKED_KNOWLEDGE_EXAMPLE.md#actual-exp26-ext) show these distinctions. No new form, native port API or automated meaning gate is adopted here.

**Iterative authored checking.** [EXP‑26‑EXT‑FULL](RESEARCH_TESTS_AND_RESULTS.md#am002-exp26-ext-full) separates the first model-authored inventory and graph from revisions made after reading both the graph and its source. Preserve versions and evidence pointers; a leaf or path being reachable is not proof of correct binding. The same BASE structure admitted a mutated RMS axis swap in the local check. The final graphs are producer candidates, not new execution semantics or production admission. The later projection diagnostic (internal) distinguishes a source/prose key collision from a nesting limit and from a missing semantic primitive. Unique role names and an addressed dependent expression repaired these two transport cases without granting the expression documentary standing. A visible selector can still expose scope that is opaque for execution.

<a id="exp29-minimal-representation"></a>

**EXP‑29 interface boundary.** [Minimal-representation evidence](RESEARCH_TESTS_AND_RESULTS.md#am002-exp29) distinguishes what the model must express (predicate, essential scoped roles/dependencies and witness selection) from deterministic local IDs, structural defaults, locator checks and lowering. A smaller output language retained authored NTSB/Census claims, but fresh MIN B2 was not better in aggregate. The C interface remained the same actual typed packet. This experimental adapter does not replace the architectural or frozen native contracts.

<a id="architecture-start"></a>

<a id="architecture-ru"></a>

## Navigation: from source to verifiable output

The diagrams distinguish a source assertion (SAS) in an exact passage, its contextual interpretation (CIN) and a normalized proposition (SPP) used for comparison. Admission of a record does not establish that a specific operation is justified, its evidence is current or its result can be reissued.

| Question | Diagram | Where to read next |
| --- | --- | --- |
| Can the same linked knowledge support different ways of assembling an article? | [EXP‑26 · SVG](architecture/exp26-realization.svg) · [Mermaid](architecture/exp26-realization.mmd) | [Contract](#exp26-realization) |
| How can identified semantic roles be preserved during formalization? | [EXP‑25 · SVG](architecture/exp25-preservation.svg) · [Mermaid](architecture/exp25-preservation.mmd) | [Continuation of EXP‑24](#exp25-preservation) · [shared denominator — worked example](WORKED_KNOWLEDGE_EXAMPLE.md#actual-exp25) |
| Does semantic analysis before formalization help? | [EXP‑24 · SVG](architecture/exp24-decomposition.svg) · [Mermaid](architecture/exp24-decomposition.mmd) | [Actual interfaces](#exp24-decomposition) · [NOAA analysis](WORKED_KNOWLEDGE_EXAMPLE.md#actual-exp24) |
| How do all sections of a complete source reach one new article? | [EXP‑23 · SVG](architecture/exp23-coverage.svg) · [Mermaid](architecture/exp23-coverage.mmd) | [Actual interfaces](#exp23-full-coverage) · [two-role example](WORKED_KNOWLEDGE_EXAMPLE.md#actual-exp23) |
| How are source capture, AUTO/REF, native reading and reuse connected? | [Overall pipeline · SVG](architecture/knowledge-pipeline.svg) · [Mermaid](architecture/knowledge-pipeline.mmd) | [Execution protocol (§8)](#execution-protocol) |
| What changes after a support withdrawal, and what remains in the history? | [Lifecycle · SVG](architecture/knowledge-lifecycle.svg) · [Mermaid](architecture/knowledge-lifecycle.mmd) | [Evidence, time, revisions (§3)](#3-evidence-time-and-revisions) |
| How are SAS, CIN, SUP and SPP related, and how do they differ? | [Semantic model · SVG](architecture/semantic-model.svg) · [Mermaid](architecture/semantic-model.mmd) | [Form/storage crosswalk](#semantic-storage-crosswalk) |
| How did EXP‑13 separate the model run, frozen AUTO and independent DEV REF? | [EXP‑13 stand · SVG](architecture/exp13-stand.svg) · [Mermaid](architecture/exp13-stand.mmd) | [EXP‑13 stage handovers](#exp13-handovers) |
| Can a shared branch from the first answer be reused to assemble the second? | [EXP‑18 · Apollo 16](architecture/exp18-reuse.svg) · [Mermaid](architecture/exp18-reuse.mmd) | [Actual interfaces](#exp18-handovers) · [end-to-end trace](WORKED_KNOWLEDGE_EXAMPLE.md#actual-exp18) |
| How do template-based and model-based composition differ? | [EXP‑18 · DART](architecture/exp18-text.svg) · [Mermaid](architecture/exp18-text.mmd) | [One packet, different assemblers](#exp18-handovers) |
| How does one graph become coherent text, and what does a molecule provide beyond the query? | [EXP‑17 · flow](architecture/exp17-molecules.svg) · [Mermaid](architecture/exp17-molecules.mmd) · [DART Q1/Q2/mask](architecture/exp17-dart-trace.svg) | [Actual interfaces](#exp17-handovers) · [example](WORKED_KNOWLEDGE_EXAMPLE.md#actual-dart-exp17) |
| Where is relation scope aligned with the originating act, and how is exact source warrant admitted? | [EXP‑16 · SVG](architecture/exp16-scope-warrant.svg) · [Mermaid](architecture/exp16-scope-warrant.mmd) | [Final EXP‑16 interfaces](#exp16-handovers) |
| How did EXP‑15 keep the answer key separate from admission and freeze the result before evaluation? | [EXP‑15 · SVG](architecture/exp15-source-grounded.svg) · [Mermaid](architecture/exp15-source-grounded.mmd) | [EXP‑15 stages and first loss](#exp15-handovers) |
| Where does EXP‑14 verify the native operation license, compare four consumers and verify attribution separately? | [EXP‑14 stand · SVG](architecture/exp14-integrated-readout.svg) · [Mermaid](architecture/exp14-integrated-readout.mmd) | [EXP‑14 inputs, outputs and consumers](#exp14-handovers) |

**Diagram legend:** green denotes an inspected storage or interface component; blue, archived development tests or authored references; yellow, the EXP‑13 route; purple, a proposal; gray, a concept; orange, a hold, refusal or stop. Arrows trace data, control flow or a labeled correspondence. Dashed links do not imply runtime calls. See the [file map](FILE_MAP.md), [index](FILE_INDEX.md), registry (internal) and [offline diagram checks](#render-architecture-diagrams).

## Start here: follow one piece of knowledge

In the [worked Census example](WORKED_KNOWLEDGE_EXAMPLE.md), a source reports an employee share of 24.2%. Following the evidence to a number is only the first step. Which total does the share divide? What year does it cover? Did the writer receive those relationships, or did the article supply them without an explicit binding? The [logical model](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md) identifies what the representation must preserve. Before reusing an answer, check that its source, permission and dependencies remain current.

The [proposed storage model](TECHNICAL_FOUNDATIONS.md) locates an atom by `(object_id, local_atom_id)` within an object's compressed JSON payload. Knowledge of properties resides in atoms. Reciprocal typed links would support traversal across objects without copying atom payloads. Their targets need to resolve against the stored history, with unresolved links reported explicitly.

## 1. A reusable knowledge substrate

The [project principles](PROJECT_DESCRIPTION_AND_PHILOSOPHY.md) of unity, continuity and commonality draw on [Vernadsky's account of scientific thought and the noosphere](VERNADSKY_NOOSPHERE_AND_SCIENTIFIC_APPARATUS.md). The proposed architecture tests one practical implication: can different readers reuse and correct the same knowledge without losing the documentary record?

Noopedia's intended unit of reuse is evidence-grounded knowledge, not the document page or an arbitrary meaningful expression. Read source context to extract knowledge, including knowledge that depends on several passages. See the [knowledge-first principle](PROJECT_DESCRIPTION_AND_PHILOSOPHY.md#knowledge-not-text). A source may mention many subjects and may establish different claims with different time, scope, modality, and attribution. The same accepted knowledge may contribute to an article, timeline, comparative review, Noo-View graph, or Noo Atlas display without reclassifying that claim as a new independent source.

```text
SOURCE       exact permitted version → passage(s), provenance and rights
INTAKE       contextual knowledge extraction (or authored contribution)
             ├─ no extractable knowledge → source retained; no new atoms
             └─ knowledge candidates → contextual reading and source support
MEANING      source assertion → contextual reading → comparable proposition when warranted
ACCUMULATION versioned atoms, typed roles, evidence and supported links
CORRECTION   human/AI inspection, local correction, supplementation → new version + readback
RETRIEVAL    question/template + eligible graph → actual input (optional molecules)
RECONSTRUCTION new article or other view → check fidelity to the input and the source
PUBLICATION  separate decision; a valid candidate or fluent draft is not approval
```

A passage may legitimately yield no atoms. That outcome differs from an unresolved interpretation, a rejected candidate or an interrupted request. An author can provide a typed reference directly; the historical AUTO route can separate interpretation (B1) from formalization (B2). The diagram describes functions rather than mandatory calls or storage steps.

The writer can use only the material it receives. Include the relevant bindings, qualifications, dependencies and evidence handles. Keep integrity hashes, audit histories, expanded technical addresses and intermediate readings separately when the writer does not need them. Measure source size, represented knowledge, physical storage and reader input separately. A correct sentence can conceal a loss at an earlier stage.

The [logical atom model](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md) defines semantic distinctions to preserve, not mandatory storage tables. Evidence from several sources can support complementary or conflicting claims in one view. Keep their attributions and time scopes distinct; resolve identity or claim dependence only with evidence, not by matching labels or values. The reserved [TS001](PROJECT_STATUS.md#ts001-cross-source-knowledge-to-narrative-assembly) study of unsequenced multi-source composition has **not run**. Scoped demonstrations are not that test.

**Experimental alignment evidence, not an architecture adoption.** [ARCH‑02](RESEARCH_TESTS_AND_RESULTS.md#am002-arch02) tests versioned, addressed use-set correspondence under declared profiles. One n-ary carrier and several linked carriers can share a jointly bound interpretation; equivalence, direction, overlap and unresolved observations can be recorded without rewriting anything. Keep storage, referent/event identity, body, occurrence, proposition, source act and warrant separate. Typed keys, explicit role licenses and sufficient context are necessary premises, not universal identity or entailment rules. A loose source correction/dependence tag does not establish a versioned relationship between selected SAS endpoints. The [assessment](RESEARCH_TESTS_AND_RESULTS.md#am002-arch02) accepted the tested ARCH-02 content operations, not the entire interface. PD-03 requires exact directed, applicable, versioned endpoints and evidence; PD-04 requires whole-envelope typed canonical address validation before coercion. The historical EXP‑34B interface recommendations (internal) are not an architecture adoption.

In the proposed architecture, [intrinsic molecules](KNOWLEDGE_MOLECULES_AND_COMPOSITION_MODEL.md) arise from internal atom links and eligible typed vectors. They can overlap and change as the graph evolves. A template can use these groupings or retrieve atoms directly. Changing the presentation does not redefine membership.

<a id="correctable-knowledge-lifecycle"></a>

### Correctable knowledge lifecycle — design target

Automatic atomization is an indispensable intake capability. It should create a comprehensive, usable initial representation, while retaining the source and unresolved or refused candidates for inspection. The persistent semantic structure must not depend on the converter being infallible. Contributors should be able to enter knowledge themselves, amend an automatic interpretation, repair a role or value, add a missing atom, revise a relationship or withdraw an erroneous assertion. The edit concerns the knowledge layer, not a single output document.

Reuse the [versioned atom and link operations](OBJECT_CONTAINED_ATOMS_AND_LINK_INTEGRITY.md#update-an-atom): resolve the affected unit or constituent, preserve the previous version and evidence, apply an evidence-linked change, check unaffected meanings and required dependencies, and read the actual resulting representation. New contributor knowledge, source corrections, interpretations and derived conclusions have different provenance and standing. An edit does not silently rewrite an original source or make a claim true.

A correctly authored or corrected meaning should remain recoverable through serialization, storage, admission, normalization and consumer projection. Distinguish a converter miss from a representation gap and a reader defect. A faithful candidate may remain held; preserving it for later editing is not authority to use it as an admitted fact. Compare the unchanged AUTO and reviewed/edited routes, not an edited graph mislabeled as automatic output. Use the same frozen knowledge version for different templates. This proposed lifecycle does not establish a deployed editing API, actual human usability or a new storage contract; the archived diagrams above retain their evidence boundaries.

#### Incremental accumulation and collaborative correction

Start from a retained, addressable knowledge snapshot. A contributor (human or AI) should be able to append evidence for an equivalent meaning, add an omitted or competing assertion, refine a qualification, or revise a semantic relationship without re-atomizing unchanged sources or overwriting valid earlier evidence. Evaluate only the dependencies affected by the new contribution; unrelated atoms and their evidence must remain stable. Retain the previous snapshot, the affected assertion/constituent and relation identities, the change's author or process, rationale and exact evidence, and unresolved or withdrawn standing. Record new original evidence as such, not as a repair to the old source. Applicable rights may restrict readback; do not promise recovery of unavailable bytes.

A publisher's new VER and a Noopedia representation edit are independent events. Link each output to its input knowledge snapshot and exact source evidence, with separate times for the world, human understanding, source history and system history. Operational human editing remains an objective; bounded research can exercise editing and evaluation with AI agents and deterministic checks without demonstrating human usability or formal human review. See the [four histories](EVOLUTION_OF_UNDERSTANDING_IN_ARTICLES.md#2-four-distinct-kinds-of-history) and the proposed multi-source evaluation (internal).

## 2. Information that must not be collapsed

| Distinction | Why it matters |
| --- | --- |
| Source expression vs. semantic content | Identical words can convey different meanings in different contexts; one meaning may have different linguistic expressions. |
| Source composition vs. semantic dependency vs. output order | Preserve original sequence and meaningful temporal/logical/narrative constraints without making a source's exposition order the permanent order of reusable knowledge. |
| Source identity/link vs. authenticated version and evidence | A URL or a reported citation is not proof that a specific original version or passage was inspected; retain verified anchors and access limitations. |
| Assertion (SAS) vs. interpretation (CIN) vs. proposition (SPP) | Contextual resolution and normalization must not erase what was actually written. |
| Source support vs. world truth | A perfectly cited statement may still be false, mistaken, or contested. |
| Claim vs. quotation vs. hypothesis vs. prescription | The type of speech act, modality, stance, conditions, and operator scope change its interpretation. |
| Identity vs. content equivalence | Two references to an entity do not establish that two claims have the same meaning. |
| Source repetition vs. independent corroboration | Multiple reprints or derivatives can reflect the same origin rather than independent evidence. |
| Knowledge vs. question | An expected value absent from the evidence is a question, not a stored zero-valued fact. |
| Eligibility vs. contextual priority | Knowledge admissible in a representation need not be important in that particular representation. |
| Atom rank vs. molecule importance vs. presentation order | These are context-dependent operations with different meanings and constraints. |
| Perspective projection (MPOV) vs. competing truth claims | Different institutional, cultural, or historical views may emphasize different aspects of the same subject without disagreeing on verified facts. A lens changes presentation, not underlying evidence or canonical claim meaning. |
| Subject history vs. history of understanding vs. source/record history | An event chronology or change log cannot substitute for how attributed interpretations of a subject changed across periods. |
| Research experiment vs. production capability | A successful fixture is not proof of full-product readiness. |

## 3. Evidence, time, and revisions

For one logical population atom, distinguish the following changes. Another source can add support to an already aligned reading. A new year can extend the series. A revised definition can require an alternative for that same year. An encoding correction can change the stored representation while preserving the original observation. The [reference rules](ATOM_SPECIFICATION.md#4-references-and-history) preserve the revision cited by a downstream atom in all four cases. For the [commission decision](ATOM_WORKED_EXAMPLES.md#committee), publication of revised minutes, alteration of the rule, and re-encoding a packet are separate operations.

**Knowledge accumulation (ARD-30–ARD-32).** Reuse the same atom or relevant internal element where referent, meaning and applicable conditions are equivalent. Different wording or documents can express equivalent knowledge; identical bytes alone do not establish it. Retain each documentary assertion and its provenance separately. Attach additional support at the atom, component or record that it actually warrants. A new commitment may require a new atom, component or record, or an additional semantic relationship.

Preserve alternative interpretations and incompatible assertions as distinct atoms or separately addressable commitments within an appropriate shared atom. Keep their support and relationships. Scores may characterize equivalence, confidence, evidential support, relevance or relationship strength; a score must not silently erase an alternative or replace its provenance. Do not mistake values for different times or scopes for contradictions. This is a conceptual rule, not authorization for an automatic scoring or truth-selection mechanism.

Distinguish four histories: the world (event or applicability time), human understanding (assertion, observation or belief time), source documents and versions (publication or version time), and Noopedia’s representations (creation and revision time). Time may qualify the atom as a whole or a component or record; distinct dates and validity intervals do not themselves show incompatibility. An influential false belief can be recorded as an attributed historical belief without asserting it as present truth.

The intended source trail links an output back through selected propositions and original assertions to a specific source version, evidence passage, and capture. Revisions, invalidation, and history must be handled without silently replacing older evidence or attributing new information to the old source.

A source can reliably support that **a person made a statement** without supporting that **the statement is true**. Derived articles and presentation views do not acquire independent-source status merely by repeating a proposition. This constraint is essential for both publication and scoring.

The **history of understanding** is distinct from source revision and canonical-record history: it represents attributed, time-situated beliefs, explanations, disagreements, and changes in interpretation. Time of a view, time of the event it concerns, publication/capture time, and Noopedia revision time can differ and must not silently be collapsed.

The [exact expression lifecycle](EXACT_SOURCE_EXPRESSIONS_AND_ASSEMBLY.md) separates original/version, retained copy, extraction/OCR, normalization, interpretation and operational formalization. A corrected extraction is a new pinned derivative, not world change or evidence that the publisher revised the source. Update or withdrawal invalidates dependent views and allowed uses rather than rewriting old coordinates. Historical hashes can remain if permitted; physical purge includes copies/caches and is not an assertion that earlier exported copies have disappeared.

**Addressed consumer boundary (EXP‑04, research only).** The A1 bridge (internal) distinguishes an exact immutable expression pin from an authoritative live-standing epoch. On revision, unavailability or withdrawal, fail closed; never retarget a stale expression to a successor based on lexical match. A future native contract should reuse S3 anchored reads, certified scope/role and INT‑04 dependency invalidation, not treat lineage as semantic proof. The lab epoch is not a native runtime gate.

**Native follow-up EXP‑05 (non-normative).** Disposable PostgreSQL evidence (internal) distinguishes a valid as-of precommit snapshot from an obsolete next read: an already-established REPEATABLE READ can complete coherently after a commit; a new transaction must pass current anchor/standing and eligibility. Native invalidation closure reaches the selected output binding but does not retract distributed bytes. Historical reads are conscious audit, do not republish, and still respect current evidence availability. Shipped INSPECT remains unchanged.

**Post-EXP‑05 consumer proposal, not a deployed contract.** Scoped composition prerequisites: versioned role/content and identity license; jointly required vs alternative evidence sets; polarity, scope and documentary status; separate coherent read snapshot and present authority; revoke, invalidate and no stale re-publication. Disclosed static lead observation: a successful older `dependence(history=…)` could return historical seq with current digest in the adjunct, unlike `path`. No native execution or changed 22-case result. A semantic result label must not be used as a read mode or reuse grant.

**EXP‑06 observation, not a changed contract.** Native result and control (internal): constituent paths at a verified fixed S3 head can yield a scoped composed answer with exact support; query-wide atomicity across authority/rights changes was not measured. Native `history+dependence` in the unchanged adjunct did return an old seq with current digest; `reuse()` refused and evidence denial persisted in history. Registered selection/obligation/output binding is included in withdrawal impact before any new output, not authorization to re-publish. Keep proof snapshot, current authority and epistemic status separate.

**EXP‑06 ATOMIC‑R1 (separate DEV evidence).** One-transaction read receipt (internal) maintained the same PostgreSQL snapshot across four roles when a verified withdrawal commit occurred after role 1. A second, fresh current-authority check denied the old receipt; the surviving branch needed fresh composition. Availability withdrawal made both branches unknown. Separate read/current hand-off observed, not a proof of atomic external publication or physical CAS/ACL races.

**EXP‑07 (DEV evidence, not a normative or deployment change).** Real source → E → native (internal) distinguished a folded quotation in raw extraction from rejection by exact-anchor lowering, and a valid but mislabeled non-target occurrence from the final resolved answer. Admitted carriers and SPP provenance do not prove source fidelity or scientific truth. One receipt reuse kept current authority and document-content checks; withdrawing one actual supporting SPP invalidated current reuse. The signed conflict control shows why positive-only assembly is not a consumer issue-time gate.

**EXP‑08 (research boundary, no contract change).** Separate byte, episode and issue checks (internal) preserve two disjoint proofs with native SAS anchors instead of treating formatted text as one quote. A directly addressed `AND` with a separate episode certificate passed a bounded consumer where native `SPEECH→COMPOUND` still returned `ROLE_RANGE`. Reuse requires the current verified authority and policy; revoking the operator witness revoked full composition. The old `history+dependence` inconsistent pair is reproducible and refused by an isolated pair check, not repaired upstream.

**EXP‑09 (DEV candidate, not canon).** Experimental native contract (internal) resolves one licensed statement-to-AND `content` edge with exact native address, same-version provenance, ordered ports and current authority; other `ROLE_RANGE` checks are unchanged. A well-typed current edge and exact quote do not establish claim value/sign or documentary warrant. Separate append-only historical patch returned a coherent old pair and audit-only standing without granting reuse. No deployment approval.

### Evidence for joint and independent measurements

For [joint parameters](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#joint-parameters-and-independent-measurements), retain the observation's conditions, role bindings and source version when resolving an internal constituent. Give a separately warranted measurement its own evidence trail and conditions even when both atoms appear in the same view. A revision or withdrawal affects dependent reads; it does not license replacing a historical value with a value from the other atom.

The 12 December proposal also allows separately supported observations in one atom. When an added observation has a faulty citation, hold the failed support association and preserve the earlier supported bindings. Reassess coupled qualifications before admitting a partial change. A component read can answer a single-year question when it includes all eligible matches in the declared scope and their required context. [Accumulation and selective retrieval](ATOM_EVIDENCE_AND_RETRIEVAL.md)

## 4. Topic-independent disassembly

A source's apparent main topic is not a filter that licenses dropping other independently supported knowledge. It is not necessary to encode every meaningful expression; retain contextual cues as evidence for the knowledge they establish. Atomization must find semantic roles and relations expressed by verbs, clauses, conditions, modifiers, and attribution while avoiding spurious facts. Genre profiles may change interpretation needs, but the shared semantic foundation remains the default.

The research exploration of knowledge gaps can derive applicable questions from object or relation types. Those questions belong in a **separate query or presentation layer**, not in the canonical store as fictitious answered atoms. Absence is explicitly scoped to the checked materials.

## 5. Template-based assembly

The selection template defines purpose, audience, output type, coverage requirements, relevant relations and ordering. It consumes one version of eligible atomic knowledge, not an article-shaped intermediate graph. Direct graph/atom access is a complete candidate route; [intrinsic molecular organization](KNOWLEDGE_MOLECULES_AND_COMPOSITION_MODEL.md#intrinsic-organization-and-task-relative-composition), if useful, follows exact knowledge references and eligible links independently of a template. Task grouping, ranking and presentation may iterate but do not change intrinsic membership, assertions or evidence. Audit selection and, where used, formation separately. The same corrected knowledge should support a chronology from event-time roles, a theory overview from observations and supported explanatory relations, or a general description without re-atomization.

```text
Versioned atoms, exact constituent uses and eligible links
  |-- optional formation (no template) --> overlapping intrinsic views ---|
  |-- direct full-graph access --------------------------------------------+--> task/template selection
                                                                               --> coverage and dependency checks
                                                                               --> render and verify exact claims
```

This diagram represents the current design. The archived [overall pipeline](architecture/knowledge-pipeline.svg) and [individual lifecycle](architecture/knowledge-lifecycle.svg) describe candidate processing. They leave open how to recognize a passage with no extractable knowledge. [EXP-17](architecture/exp17-molecules.svg) grouped material for a specified question, so it did not test intrinsic formation.

The output plan can change the order of exposition. Chronology, causal direction and logical prerequisites remain constraints when they determine meaning. The order of disclosure matters, for example, in a claim about a narrative technique. Keep the original wording and source version available within the applicable rights. See [narrative assembly](SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md).

An abbreviated account must retain any qualification or contradiction that materially affects the reading. Priority in an article measures relevance, not epistemic confidence.

**Encyclopedia-article coverage includes the evolution of human understanding of the subject** when relevant and supported: material historical interpretations, their attribution, coexistence, revision, and evidential context should be selected and assembled alongside an account of the subject itself. Do not substitute record history for intellectual history or fill evidence gaps with invented transitions. See [Evolution of Understanding in Encyclopedic Articles](EVOLUTION_OF_UNDERSTANDING_IN_ARTICLES.md).

Older Noopedia 2.0 documents called an entity-type schema a *template*. Here an entity template guides questions about a class of objects. An output template governs selection and presentation for a task. Neither determines the structural grammar of an atom.

The earlier [ASTRA-R2 review](research/astra-r2-review.md) proposes testing [which answers remain recoverable](research/meaning-preservation.md#astra-r2-determinacy) after interpretation, representation, projection, selection and rendering. A valid join can still lose a role or its support. Recheck affected uses under withdrawal, including the versions and readings of nested occurrences. Replaying a historical recipe requires its query, policy and data. Updating a live selection also requires detecting newly eligible records.

## 6. Visual projections

**Noo-View** proposes relationship-driven semantic, temporal, and other knowledge visualizations, with citations and status retained in the interface. **Noo Atlas** provides a geographic/planetary direction for spatial display where the required place identity and coordinate/source evidence exists. Neither visualization should substitute for proof or make unsourced relations appear verified.

**MPOV** is likewise a perspective-specific projection over shared, evidence-linked knowledge. Different institutional or cultural lenses (for example USSR and US) may change focus or interpretation without inventing parallel factual stores or implying fringe views. See [MPOV — Multiple Perspectives on Shared Knowledge](MPOV_MULTIPLE_PERSPECTIVES.md).

Multiple views are different renderings and selections over shared knowledge, not multiple independent bodies of evidence.

## 7. Controlled automation and engineering boundaries

LLMs can propose extraction, interpretation, grouping, ranking, or prose. Deterministic controls can check such things as exact evidence addresses, declared types and dependency closure. They do not decide entailment, correct attribution, independent sources, or public authority by themselves. Check each separately. Reuse an existing mechanism where it adequately preserves the meaning and standing; do not turn an adapter's restrictions into scientific requirements.

An extension to the storage or processing architecture needs a demonstrated deficiency in the existing approach, independent quality tests and an assessment of maintenance costs.

The [AM002 DEV evidence](RESEARCH_TESTS_AND_RESULTS.md#am002-autonomous-r1r7) illustrates why structural admission and semantic assessment must remain independent. A compiler may translate transport to native fields exactly; selecting a modal reading or supplying a holder is not such a translation. Keep the original proposal ledger and a distinct derived graph after edge admission; evaluate the latter both against source meaning and as the input to assembly. The scoped R4–R7 research profiles do not supersede this proposed architecture or authorize production.

<a id="architecture-research-boundaries"></a>

### Where the recent experiments intervened

| Study | What was varied | What the comparison can show |
| --- | --- | --- |
| EXP‑26 | A directly presented versus a deterministically resolved view of the same complete, source-authored typed reference | Whether the presentation supported article realization. The two inputs covered 33/33 documentary obligations; neither produced a complete reconstruction. |
| EXP‑27 | One full article versus separately written fragments from purpose-specific, graph-grounded wholes of that same authored reference, then conservative copy-only assembly | Whether local realization and assembly preserve meaning at different boundaries; retention rose in one case, and the assembled articles were less coherent. |
| EXP‑28 | One global versus four grouped B2 tasks per document with the same full source and preliminary analysis; one identical C procedure per arm afterward | Whether scoped formalization delivers more meaning, before changing any writing procedure. No net strict gain; no natural emitted cross-group reference in this sample. |

B2 task grouping is not by itself a validated semantic link, and C fragment grouping does not define a fundamental atom form. None of these comparisons is a storage/materialization benchmark. The [research results](RESEARCH_TESTS_AND_RESULTS.md) give the denominators and scope; the [worked example](WORKED_KNOWLEDGE_EXAMPLE.md) follows the actual source-to-prose seam.

<a id="execution-protocol"></a>

## 8. End-to-end execution protocol

The linked code, frozen specifications and archives define the executable research interfaces. A model response, an authored example and a record that passed structural checks each document a different stage. None alone justifies a published claim.

### Semantic storage crosswalk

Use the [semantic roles specification](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#2-three-distinct-semantic-roles-sas-cin-spp), the frozen S1/F1 schema, stock S3 typed SQL and its frozen mapping together:

| Layer | Exact role in the inspected contract | Do not infer |
| --- | --- | --- |
| **SAS** (source assertion), anchored by `ass` | SAS is the semantic source-bound act/statement. Native `ass` is the record anchoring it: ID, `rep`, zero-based half-open code-point span, `quote_digest`, segments and optional context; `rep` points to the exact `SRC` representation. The DEV profile can also require exact UTF‑8 byte selectors. | SAS is not a physical `sas` table; an anchor alone is not a world fact, complete interpretation, or independent origin. |
| **CIN** (`cin`, `cin_ass`) | `cin` stores interpretation semantics and policy; `cin_ass` links CIN to its SAS anchor (`UNIQUE(cin,ass)`). Preserve roles, referents, polarity, time, attribution, modality and scope, or retain an explicit unresolved state. | No free equivalence from similar wording; the document issuer is not necessarily the embedded speaker. |
| **SPP** (`spp`) | Comparable proposition semantics and identity policy. Subject to exact semantic and source conditions, not sufficient to identify the occurrence or document lineage. | Equal normalized content, kind or a scalar value is not proof of the same event/occurrence or independent evidence. |
| **SUP** (`support`) | The support/link record has `spp`, `cin`, `stance` (`SUPPORTS`, `CONTRADICTS`, `REPORTS`) and `policy`. `support_lineage` exposes its route toward the SAS anchor via CIN. | SUP is not a quote/span, a synonym for SAS, a model confidence score, or a truth adjudication. |
| Output provenance | `selection` stores a version/policy-bounded selection; `obligation` names its SPP requirement; `output_binding` points to obligation + `support` + `ass` and requires `premise_kind='SRC'`. | CIN/SPP cannot be served as source bytes. The general logical atom, molecule, ranking or article view is not a new native record kind. |

<a id="exp13-handovers"></a>
<a id="exp14-handovers"></a>

### Experimental handoffs — EXP‑13 and EXP‑14

These trials separated source capture, proposal, semantic review, admission, and reader comparison. See the [reported outcomes](RESEARCH_TESTS_AND_RESULTS.md#am002-exp13). Operational instructions and runtime artifacts are not included here.

<a id="exp15-handovers"></a>

### EXP‑15 · keyless operational admission and separate evaluation

[Diagram · SVG](architecture/exp15-source-grounded.svg) · [Mermaid](architecture/exp15-source-grounded.mmd) · report (internal). This is an observed bounded DEV route, not a new fundamental form. `ROOT`/`EMBEDDED` are local level indicators, not a complete scope model. The EXP‑14 file and its `ProjectionLicense.key_gate()` retain their prior experimental status; the specific key and its derivatives do not enter the EXP‑15 worker.

| Boundary / FILE ID | Interface, permitted data and consumer |
|---|---|
| `exp15.sources` → `exp15.build` | `build15.load_corpus()` / `request()` reads the exact cut and mechanical CP/UTF‑8 catalog. The model sees the window, neutral topic, wire, and C2 also exact `CHECKED.json`; it does not see gold, REF or scoring. |
| `exp15.transport` → `exp15.wire` | `transport15.py` pins request/intent/original/receipt; `wire15.adapt()` returns raw emitted dispositions and ordered strict subset separately. The later C2 depends on C1. Even strict PASS does not establish source consistency. |
| `exp15.operate` → `exp15.isolate` → `exp15.admit` | `operate15.run()` passes `source`, `graph`, `task` from exact custody. `isolate15.run()` loads three permitted bootstrap files in a separate directory and prohibits worker filesystem and network system calls before ingesting the candidate. `admit15.run()` issues addressed reasons, `SUPPORTED`, `FALSIFIED`, `INSUFFICIENT`, `AMBIGUOUS`, `VERIFICATION_UNAVAILABLE`, `PARTIAL`; this is not release authority. |
| `exp15.operation` / `exp15.absence` | `OPERATIONAL.json` and the seal are fixed before opening `KEY.json`. `key_absence15.py` re-executes a clean copy without research files, with substituted and then deleted files. Output and loss map remain unchanged. |
| `exp15.evaluator` / `exp15.eval_prelock` | Sees the fixed operational SHA, then the previously sealed reference and separate research review decisions. Comparison is one-way; score is not admission and does not become operational input. The technical STOP timestamp is retained; the repeat has a separate metadata diagnosis. |
| `exp15.native` | PG16.15 in two fresh clusters: authored act‑first / content‑first, exact historical proof and standing/reuse separately. The native consumer **did not receive** a confirmed typed AUTO handoff; the common composer/response was not run. Do not mask this boundary with archived `KEY.json`, a comparison license or manual REF insertion. |

<a id="exp16-handovers"></a>

### EXP‑16 · aligned scope and native reading with source warrant

[Diagram · SVG](architecture/exp16-scope-warrant.svg) · [Mermaid](architecture/exp16-scope-warrant.mmd) · report (internal). Relation scope in this DEV profile inherits the **originating act**; target scope and position in the ordered path are checked separately. Contract mismatch is not source negation. Complex expressions and group addresses are tested separately; there is no general permission to merge, use AND/OR or substitute a speaker.

| Boundary / FILE ID | Input, interface, output and refusal |
|---|---|
| `exp16.lead` → `exp16.diagnostic` | `diagnose16.py` reads the probe original and exact EXP‑15. It compares only the scope field on copies and builds a historical ports registry. 2 `FALSIFIED→PARTIAL`, not a new full relation. It neither executes embedded code nor rescores the historical outcome. |
| `exp16.scope` / `exp16.prompt` | `scope16.adapt()` and `prompt16.py` pin `SCOPED-WIRE/1`: `LINK_SCOPE_NOT_SUBJECT_SCOPE` or `CONTENT_TARGET_NOT_EMBEDDED` before semantic evaluation. The model DIRECT_ASSERTED example fully matches the isolated check and full native readout. |
| `exp16.isolation` → `exp16.handoff` | `isolated16.run()` receives `SCOPED-WORKER/1`, exact source+spans+strict graph without KEY/REF/scorer. `scope16.native_inputs()` verifies the complete closed path. `handoff16.scope_plan()` creates only a bounded mapping from reverified source, exact witnesses, qualifiers, dependencies and version. A standalone `SUPPORTED`/checksum does not authorize issuance. |
| `exp16.native` | `native16.sh` starts a separate PostgreSQL 16.15 and `native16_core.Case`. Exact SAS/CIN/SPP/SUP, separate SPEAKER/CONTENT receipts and typed path; act-only does not produce P or speaker. Three independent SPP withdrawals: act, content, separate CONTENT warrant. `HISTORICAL_ONLY`, stale/foreign/tamper/rule drift; the separate SAS anchor was not withdrawn. |
| `exp16.gate` → `exp16.transport` | `gate16.verify()` checks preflight and the actual `DIRECT_ASSERTED` PG read (not a candidate flag); only after PASS does `transport16.py` authorize exactly one technical and six scientific A/S0, serial, without fallback. Experiment closed; review is replay only. |
| `exp16.operation` → `exp16.evaluator` | `operate16.py` imports exact closure/adapter, repeats keyless verification and fixes the operational SHA. `evaluator16.py` first obtains/verifies the external SHA seal, then reads the reference sealed before the request. Native constructive B is not substituted into C. |

<a id="exp17-handovers"></a>

### EXP‑17 · one graph, two questions, composition in LAB

[Flow diagram](architecture/exp17-molecules.svg) · [DART graph](architecture/exp17-dart-trace.svg) / [Mermaid](architecture/exp17-dart-trace.mmd) · report (internal). Neither a new atom type, nor infrastructure, nor production. Archived native reading is the input; comparison, scope mask and text are offline.

| FILE ID / interface | Actual transition and refusal |
|---|---|
| `exp17.basis` → `exp17.common` | `basis17.read(archives)` verifies CRC/43+138+6 pins, 290 rows, `READBACK_PIN`, SPP/CIN/SUP/SAS and builds `inputs/COMMON.json` (39 SPP, 39 locators) through exact RC2 `project()`. It does not read previous articles as knowledge. |
| `exp17.compose` | Pin `QUESTIONS.json` defines roles/goal. `compose17.b0` is recursive typed SQL over all available data; `b1` is dynamic traversal with explicit arguments and warrant. `selection` → `whole` with directed relations and inclusion/exclusion reasons. Identical results from the same inputs for five `view×Q`. |
| `exp17.compose` → `exp17.observed` | `materialize` / `use`: B0-M and B2 are byte-identical in the same scope. Changing the goal to Q2 produces only partiality on prior Q1; the new view digest refuses the old current result, `AUDIT_ONLY` does not authorize issuance. `altered` masks 3 ORIGIN decisions of R05, not SAS anchors or native standing. |
| `exp17.renderer` | `compose17.packet()` → allowlisted roles/values/basis (without original prose, prior articles or scores) → `render17.render()` returns new text, claim maps SPP/relationship/SUP/CIN/SAS/CP/UTF‑8. Same process for B0/B1/B0-M/B2. |
| `exp17.p1` / `exp17.p2` | Pins and rubrics are locked before comparison. P1 compares the exact source to text. P2 checks only packet↔text in a separate stdin process; not complete NL entailment. Actual Q2 transfer partiality is visible in the external receipt but not stated in the body. |

<a id="exp18-handovers"></a>

### EXP‑18 · separate observed A, B and C transitions

| Transition | What crosses the boundary and what does not follow from the result |
| --- | --- |
| `exp18.a_prepare` → `exp18.transport` → `exp18.a_audit` | Strict upstream EXP‑17: 5 captures and 13 ranges, including Pinatubo. A yields 15 blind windows with exact originals and labeled authored variants (classification in separate map). One per-slot prompt, raw receipt, exact quote audit. Meaning and additional knowledge are assessed separately. |
| `exp18.a_manual` | AM001 BLOB and existing EXP‑02 readback/addresses are verified on a manual representation independently of raw. A field in BLOB does not guarantee that `ATOM`/`EXPRESSION` gives the required typed projection; the closed verifier does not become universal. |
| `exp18.b` | From a specific archived CONTRACT N1: scoped role/basis, branches, full query and two guarded incremental reads. Shared `INSERTS_INTO` is reused after rechecking, old duration is excluded, new orbit dimension is retrieved. When warrant is unavailable both answer identically and do not issue the relation. This is not live withdrawal or a latency promise. |
| `exp18.c_input` → `exp18.transport` → `exp18.c_export` | Exact C packet is taken from EXP‑17 OBSERVED without original wording or previous answer, plus question and explicit status. The same packet is used by J58 and the template control, but role/metadata handoff differs. After transport seal, source+text and packet+text are presented separately; STOP is not semantic refusal. |

[N1 semantic branches](architecture/exp18-reuse.svg) · [DART two assemblers](architecture/exp18-text.svg) · [end-to-end trace](WORKED_KNOWLEDGE_EXAMPLE.md#actual-exp18). All three tracks `OPEN DEV`; none provides a new product contract, AUTO issuance, native standing or release.

<a id="exp19-handovers"></a>

### EXP‑19 · raw, readable candidate and composition fidelity are distinct transitions

[Diagram](architecture/exp19-handoff.svg) · [Mermaid](architecture/exp19-handoff.mmd) · [actual trace](WORKED_KNOWLEDGE_EXAMPLE.md#actual-exp19). A19 and B are **not connected**: A19 retests five windows; B uses 31 immutable A18 atoms. `exp19.b` separates exact encoding from scoped normalization; BLOB readback, typed root proof, field/role surface and documentary authority are checked separately. Two documentary `condition_link` and three directed field frames provide partial reading with explicit refusals, without new SPP and SAS. EXP13 typed OR operands are a separate profile; this is not an automatic read of the complete predictive construction (antecedent, force, attributed scope and ordered operands).

C receives exact packet+question+standing, not the original source's words. P1 source→text and P2 packet→text assess different relations. In `rv33` source‑true R08 appears in text after removing R08 from the accessible packet; this is loss of a constraint, not repair of the packet. In the current DEV contract, partial standing must be realized in text and at the level of issued relations; metadata alone does not ensure it. Data and limits (internal). Neither stock nor formal gates changed.

<a id="exp20-typed-contracts"></a>

### EXP‑20 · domain typing, addressable condition and text boundary

[Predicate and condition](architecture/exp20-contracts.svg) · [Composition](architecture/exp20-composition.svg) · [end-to-end trace](WORKED_KNOWLEDGE_EXAMPLE.md#actual-exp20). Form defines how knowledge is organized; a domain predicate defines argument roles within the form. An addressable object is not a name string, a qualifier is not a new predicate, and V01–V23 link atoms rather than acting as a dictionary of domain relations. `PREDICATE_VOCAB`, staging candidate and license for a particular read are three distinct surfaces. An unknown term with a verified local signature can be retained as a candidate; this is not automatic permission for canon, inference, world fact or release.

In the LAB contract `CONDITIONAL→antecedent[1]` and `CONDITIONAL→consequent[1]→COMPOUND→operand[n]` check type, order, role warrant and exact address. Polarity, force, attribution and scope are preserved independently; operand time does not become the time of all branches; dependent components stay `EXPRESSION_ONLY`. Logical AND in an authored input is not attributed to the publisher of a natural source. Neither EXP‑02/1 nor REF-oriented EXP‑13 was updated; experimental ports do not imply native S3 compatibility.

Semantic plan C is selection from the same packet and standing, not a new knowledge source, a prediction of a specific model's quality or a repeat of R8. R08 mask removes a particular edge and its proof, not QUALIFIER `revised_reported_shortening` or values. A neutral question does not itself assert the relation; a broad or partial answer states the limitations. Local D difference of central values and `34 ± 15 s` are distinct readouts: arithmetic does not transfer independence, uncertainty or original-source authority. Evidence and limits (internal).

<a id="exp21-evidence-bound"></a>

### EXP‑21 · actual composition boundary

The same [EXP‑20 diagram](architecture/exp20-composition.svg), files unchanged: DIRECT and PLAN (index, not source) start from the same packet and standing. EXP‑21 cut (internal) confirms preservation of input boundaries but does not guarantee text entitlement. Neither arm passed strict `BASE keeps R08 ∧ MASK withholds exact predecessor ∧ keeps revised-33 role` (0/2 vs 0/2); both correctly conveyed both opposing synthetic directions. In BASE the index helped R12, but PLAN lost available roles in other cells; no overall gain. A partiality qualification must name the material unavailable relation, not merely display status. Masks are changes to observable readout, not runtime revocation. P1 source-consistency and P2 packet-entitlement operated on different materials; independence was not certified. [DART example](WORKED_KNOWLEDGE_EXAMPLE.md#actual-exp21).

<a id="exp22-full-content"></a>

### EXP‑22 · complete content and a new article

EXP‑22 (internal) starts with the entire selected text, not a query-shaped packet. `corpus22.project` fixes bounds/version; `run22.returned` preserves raw E; `project22.inspect_atom` and `project22.project` separately yield local typed records, numeric locators and digest-bound expression/role paths. The same adapter reads authored REF without substitution into AUTO. E opacity and BLOB presence do not establish semantic access. The six C requests contain only actual candidate roles and relations, without source sentences, key or plan. This is diagnostic `DEV_LAB_CANDIDATES`, not existing native issuance, a new type registry or universal verifier.

[Actual trace of complete V](WORKED_KNOWLEDGE_EXAMPLE.md#actual-exp22) shows that the correct raw `time` field does not reach the composer with an inaccurate Unicode locator; a string antecedent/consequent preserves some semantic text but does not supply an addressable rule. REF expresses condition and observational likelihood in the same five forms, yet the new article does not automatically exhaust the packet. The relationship between research claims and text is split into prior raw, typed, linked, accessible, realized and unsupported. Separate P1/P2 and map (internal) do not substitute for authority, approval or retained source truth. The [existing diagram](architecture/knowledge-pipeline.svg) is for orientation; the PG/native branch was not run and diagram bytes were unchanged.

<a id="exp23-full-coverage"></a>

### EXP‑23 · addressable parts, connection and reconstruction

[Route diagram](architecture/exp23-coverage.svg) · interfaces/refusals · data. `ranges23.corpus/select` partitions the unchanged selected source into 43/11/12 technical exact ranges; A2 returns CP/UTF‑8 and preserves gaps, the model selects IDs. `run23.extraction` uses a shared contract for A0 (whole) and A1 (4/2/2). Adjacent-range context is read-only, not part of evidence slots. `project23.project` uses the prior five forms, admits unique unordered role pairs and exact `content.arguments.evidence` refs, and does not normalize standing or ambiguous scope. Raw, derived form, locators, refusal and visibility condition are distinct diagnostic objects, not a new store.

`run23.from_a/from_b` distinguishes A1PRE append-only union and B added rows. `pNN__id` identifiers belong to the specific output; `link__…` do not replace earlier ones or merge candidates. In V, two directed refs connect p01/p02 records to digest-bound `event`/`reason`, but `Accordingly` in the source does not become a uniquely proven cause. Of 15 added records, 13 concern resources/contacts. E A0 malformed JSON was not repaired and did not receive its C. `handoff/packet/` contains shadow A1PRE and actual A0/A1; `lan/C` contains only structure and common COMPOSE. `readouts23` and `join23` distinguish full raw, first loss of form/role/access, source-full/packet-not-full and P2. This is DEV, not issuance/semantic identity, native, publication or a new verifier.

<a id="exp24-decomposition"></a>

### EXP‑24 · preliminary identification of semantic units

[Route diagram](architecture/exp24-decomposition.svg) · interfaces and refusals. `ranges24.corpus/public` provides identical whole-source payloads A/B1/B2: retained H, new NTSB X, new Census Y, neutral exact A2 IDs 11/10/20. A supplied range may be used together with others without treating its boundary as a knowledge unit. The separate EXP‑23 lead probe on copies 82→87 does not change historical AUTO, scope or warrant.

`project24.decode1` addresses `id / meaning / evidence` without immediately selecting a form. `run24.specification('B2')` supplies this exact message and source text; `project24.project` reuses the isolated EXP‑23 five-form adapter. `project24.lineage` records declared B1 IDs and accessibility but does not infer knowledge equivalence or replace the original semantic trace. No new store or atom form; the packet contains only current local candidates/roles/locators. A/B2 use the same simple schema envelope after one synthetic check. `readouts24` separates Trace/P1/P2 and `join24` does not count new B2 content as preserved from B1. `lan/C` contains only the packet and prior COMPOSE. The structural audit (internal) proves byte-level handovers, not accuracy, native standing or publication.

<a id="exp25-preservation"></a>

### EXP‑25 · preserve meaning in formalization without weakening admission

At the fork after B1 from [EXP‑24](#exp24-decomposition), both branches `run25.compile_b2` receive exact retained B1 (**57** units) and the same H/X/Y source; BASE repeats the previous request body, PRESERVE changes only system instruction (including seven verified offline synthetic examples). `run25.projected` invokes prior `project24.decode_atoms/project/lineage` and isolated EXP‑23 lowering; raw addresses, refusal, typed roles, locators and declared lineage are retained separately. Presence of `whole__id` does not establish common measure, speaker, modality scope or sufficient warrant. Semantic structure is built from the source, not from matching values or carrier strings.

`run25.specification('C')` seals only the actual packet and old COMPOSE. `evaluate25.views/article_views/compare` separately show B1-source status, fields/roles, carried/absent/inherited meanings, actual packet and citations of the new article. Report: strict source-FULL B1 article 20→23/52, whole-key article 15→15/54 and 6→12 source additions; a new structural path may remain incomplete or be distorted in prose. This describes an observed DEV route, not a new store, universal verifier or native issuance. Lead probe on copies (53→60) and Y13 are separate from operational branches; no diagnostic allowlist enters B2/C or rescales EXP‑24.

<a id="exp26-realization"></a>

### EXP‑26 · representing linked knowledge and realizing it in an article

Unlike [EXP‑25](#exp25-preservation), EXP‑26 does not compare atomization instructions. From full frozen X/Y, the author writes REF in the prior five forms; unchanged projection separates authored wire, typed records, refusals and actual packet. **DIRECT** is this packet; **RESOLVED** reorganizes it into a view with explicit owners, endpoints and embedded expressions. It preserves identity, direction, standing and role without consulting source or B1. In particular, two shares refer to the same addressable denominator and counterfactual likelihood remains conditional. Pinning a name and even the correct target does not make it an admitted predicate or executable scope.

Rules separate source-relative premodel assessment of all 33 and role→endpoint parity from C. The two model input compositions differ in interface, not instruction or granted authority: actual packet vs its disclosure. Conditional/embedded content does not become an independent fact. P1 checks new text against source; P2 against the actual supplied packet. The outcome connects stages, does not infer entailment from addressability or attribute measured understanding to the model. Separate lead replay shows that correct and incorrect interpretations can have equally admissible form; this is not automatic admission or rescoring historical AUTO. No new form, persistent store, native standing or publication.

Observed EXP‑26 outcome (internal): 33/33 in both actual inputs, four C → strict 27→28/33, 3→3 distortions and 4→5 unsupported additions. No full realization or clear RESOLVED gain. Linked denominator and scoped likelihood worked in both arms; the second supervisor's qualifier was lost, and explicit disclosure of editorial notation did not prevent unsupported date normalization. This is an observation about DEV consumption, not a change to the architectural/native contract.

<a id="exp28-semantic-whole-atomization"></a>

### EXP‑28 · semantic whole as a unit of B2 formalization

EXP‑28 (internal) moves the treatment upstream of C. Frozen historical Census B1 and one fresh full USDA B1 are separately judged against their complete documentary meanings. Each arm sees exactly the same primary source/ranges and literal B1. LOCAL assigns candidate-meaning ownership and context without trimming evidence; it does not prescribe that a unit maps to one atom or that a group becomes a form. Repeated context does not create independent evidence.

One scoped projector gives raw records separate slot namespaces; only an explicit cross-slot reference with an exact owned-unit export and matching lineage can bind. Refusal and dependency closure remain observable; none of the B2 messages actually exercised that external reference path. Whole or merged typed knowledge then becomes one packet per arm, consumed by the same frozen single-article C. Report (internal) separates semantic preservation, formal/literal addressability, and realization; no string/value join, canonical vocabulary, storage policy, verified native issuance or publication follows.

<a id="exp27-narrative-composition"></a>

### EXP‑27 · semantic whole as a unit of article realization

EXP‑27 interfaces (internal) preserve EXP‑26's factual typed inputs but use their exact role endpoints and discourse boundaries to compile four local wholes per source. Documentary root ownership gives editorial placement; cross-owned exact referenced roots retain their original standing as support. `EXEC27/paths` shows overlap and interwhole dependency; union exactly reconstructs the full input. Grouping by discourse function is not a new warrant or inferred edge. A distinct premodel source review assesses whether each of 33 complete obligations is accessible without cutting its required co-referential roles.

GLOBAL realizes the unpartitioned packet; LOCAL realizes planned wholes individually. A deterministic merger records exact copied or suppressed bytes, preserving unknown formatting and adding only neutral headings, with no prose rewrite. Read the actual fragment and stitched article separately to locate the first loss. This is a staged DEV consumption study, not a molecule store, native authority or a new type system. The EXP‑27 scope clarification (internal) keeps frozen AM001 for replay and leaves the evolving set of forms/operators/relations open to an evidence-based extension. A downstream defect is not evidence that a sixth form is required.

Observed EXP‑27 (internal): 29/33 strict in assembled LOCAL vs 27/33 in GLOBAL, with fewer unsupported additions but more repetition in NTSB and worse coherence ratings on both documents. Four LOCAL losses were already present in emitted fragments, none added by this copy-only merge. No full reconstruction, no storage result and no isolated grouping effect.

<a id="render-architecture-diagrams"></a>
<a id="9-generate-and-verify-the-diagrams"></a>

## 9. Diagrams and evidence

The [diagram index](FILE_MAP.md#architecture-diagrams) pairs each source with its published SVG. The rendering environment and historical replay records remain separate.

<a id="8-technical-foundations-and-source-material"></a>

## 10. Technical foundations and source material

- [Technical Foundations](TECHNICAL_FOUNDATIONS.md) — the proposed processing contracts and their evidence boundaries, without historical milestone labels.
- [Documentation Scope](DOCUMENTATION_SCOPE.md) — how to distinguish concept, design, experiments, and verified implementation.
