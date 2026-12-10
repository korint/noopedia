# Meaning preservation across decomposition and composition

**Read next:** [the determinacy example](#plain-language-determinacy) explains why all components can survive while the meaning is lost. For the pipeline observation, see [atomic bindings and article continuity](#atomic-bindings-and-article-continuity). The [results registry](../RESEARCH_TESTS_AND_RESULTS.md#evidence-availability) distinguishes public summaries from internal evidence.

**Research question under CR-02 and CR-08. Proposed, P0.** CR-02 owns the scope, binding and substitution semantics. CR-08 owns the observations under which different expressions can count as equivalent. CR-06 consumes the resulting controls for reconstruction. See the [comparative programme](../COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#preservation-route) for ownership and dependencies and the [results registry](../RESEARCH_TESTS_AND_RESULTS.md) for completed studies.

## What would have to be preserved?

Suppose two reports were made by the same person on the same day. One attributes proposition *p* to the morning report and *q* to the evening report. A second account swaps the assignments. Both answer “which propositions were mentioned?” alike. They give different answers to “which report contains *p*?” A representation storing just the speaker, dates and unordered contents can satisfy the first question in both cases. No reader of that representation has evidence for the second answer. This is the significance of the historical M05 collision. The separate EXP-02 sidecar supplied a scoped positive binding witness on manual representations.

## Objects of comparison

| Symbol | Operational meaning |
|---|---|
| S, c, v | A source, the context needed for this interpretation and its pinned version. A target can be text, a table or a defined media region. |
| I | The set of source-licensed interpretations under declared assumptions. Preserve alternatives if ambiguity remains. Contradictory attestations retain their owners. |
| Q | A predeclared family of typed observation questions. Examples ask for a report-to-content binding, a quantifier’s scope, a time carrier or the origin of evidence. Q is chosen before looking at outputs. |
| D, C, t | Decomposition, composition, and the query or template governing selection. A fixed template specifies the obligations it must carry, may omit or must withhold. |
| A(q,x) | The answers licensed by x for q, including constraint and scope. Report presence of support on each side and the evidence role. A blocked or unscorable readout is measurement status, distinct from a source whose content underdetermines the answer. |
| W | A trace relation from an answer to source version, locus, interpretation and any derivation. Alternative grounds and jointly required premises have different witness structures. |
| Q-equivalence | Equality of the licensed observation signatures over the declared Q and context. Verify coverage separately. Two unavailable measurements do not establish equivalence. |

On a domain on which the observation function is defined, equality of its signatures is reflexive, symmetric and transitive. Adding a question can separate an old equivalence class. This is a fact about equality of the specified signatures. Whether Q includes all distinctions that matter to a reader is an empirical and formal question in its own right. Equality of answers on a *selection* of obligations does not imply a general inverse of D. For repeated or multilingual assertions, compare aligned roles under an explicit admissible renaming of referents and variables, with the identity and attribution constraints retained.

## Bounded composition from the same substrate (EXP-34A)

[Scoped EXP-34A evidence](am002-exp34a-composition-synthesis.md) distinguishes preservation under different presentations from equality of alternative graphs. A reference table and a documentary brief can preserve different template obligations on the same substrate. Resolved roles and locators alone do not ensure faithful text: purpose can replace an asserted outcome, or a separately carried reporting agent can be lost when a subordinate proposition remains. Verify joint role bindings, occurrence, host scope and claim warrant; keep source fidelity, organization and technical availability distinct. The n-ary/linked control establishes only a fixed-query observation, not general equivalence of realization.

<a id="astra-r2-determinacy"></a>
## Bounded readout under an occurrence-preserving rewrite

[EXP‑32](../RESEARCH_TESTS_AND_RESULTS.md#am002-exp32) compared fixed Q (typed roles/values, logical application, scope, standing, reference occurrences and origin) independently of a structural inverse. An unchanged child is insufficient if its original condition or use is lost. No finite Q here licenses universal semantic equivalence, interpretation of opaque qualifiers or source truth.

## Determinacy of observations under decomposition (ASTRA-R2, 28 November 2026)

<a id="plain-language-determinacy"></a>
### The idea in plain language: when splitting becomes loss

**A decomposition is adequate for its intended uses if it keeps enough information to answer every question required by those uses, including their declared contexts and updates.** It does not have to preserve every detail of the original wording, but it must not discard a distinction on which a required answer depends.

Consider two invented source situations (not claims about real people). Assume for this example that each describes exactly two distinct purchases, that the amounts are prices paid, and that the questions concern only those purchases.

| Situation x | Situation y |
|---|---|
| Ivan bought an apple for EUR 5. | Ivan bought a pear for EUR 3. |
| Peter bought a pear for EUR 3. | Peter bought an apple for EUR 5. |

Suppose a lossy atomizer keeps only these independent collections, without any links between the roles:

- Buyers: Ivan, Peter.
- Items: apple, pear.
- Prices: EUR 5, EUR 3.
- Actions: two purchases.

The collections are identical for both situations, even though the buyer-to-item-to-price assignments differ. Let `D(x)` and `D(y)` denote these two available decompositions. Then `D(x) = D(y)`.

| Question | Correct answer in x | Correct answer in y |
|---|---|---|
| How many purchases were made? | 2 | 2 |
| How much was paid in total? | EUR 8 | EUR 8 |
| Who bought the apple? | Ivan | Peter |
| How much did Ivan pay? | EUR 5 | EUR 3 |

Let `F(x)` and `F(y)` denote the respective families of required answers, indexed by question. If all four questions are required, `F(x) ≠ F(y)`. This is a **collision witness**: identical available representations require different answers. All the individual names, items and amounts survived, but knowledge of which values belong together did not. A decoder with only those collections cannot guarantee the right answer in both cases. Guessing, even correctly in one case, is not guaranteed recovery. If only the first two questions were required, this pair would not be a counterexample; adequacy for those questions over the whole declared domain still needs to be established.

One possible repair is to keep the roles together within each purchase instance (here shown as a conceptual tuple, not a prescribed JSON or database format):

| Situation x | Situation y |
|---|---|
| `purchase(e1, buyer=Ivan, item=apple, price=5 EUR)` | `purchase(e1, buyer=Ivan, item=pear, price=3 EUR)` |
| `purchase(e2, buyer=Peter, item=pear, price=3 EUR)` | `purchase(e2, buyer=Peter, item=apple, price=5 EUR)` |

The event labels are local to each situation. The four answers can now be read from the tuples by counting instances, summing prices and selecting the corresponding roles. Equivalent linked components are also possible if the same bindings and multiplicity can be recovered. The repair addresses these questions under the stated assumptions; it does not establish the adequacy of the actual Noopedia schema for every source or every future observation. If a reader must also identify a source, a time, uncertainty or the effect of withdrawal of support, those are additional obligations and may demand additional bindings.

In symbols, the preservation condition says `D(x) = D(y) ⇒ F(x) = F(y)` for **every** admissible pair: whenever decomposition makes two situations indistinguishable, their required answers must also be indistinguishable. A single counterexample disproves adequacy for the declared contract. Conversely, if no such pair exists, each available representation has a unique required answer signature, so a mathematical recovery function can be defined. This does not yet show that the function is computable or efficient; the formal statement and proof follow.

### Formal statement and proof

The general mathematical principle is **query determinacy by views**, not a new Noopedia theorem. See Nash, Segoufin and Vianu (2010), [Views and Queries: Determinacy and Rewriting](https://lsv.ens-paris-saclay.fr/Publis/PAPERS/PDF/NSV-tods10.pdf), and the R2 criterion (internal) (private research companion). Use the following local notation; `K` denotes contexts here, not the composition operator `C` above.

- `X`: declared class of admissible interpreted states, including source versions, event instances, assertion acts, roles, ambiguity and evidence when those distinctions are relevant.
- `D: X → R`: decomposition into the **actually available** representation (atoms, addresses, vectors, interpretations, evidence and declared context); `R` is the representation space, not an unrestricted original-source archive.
- `Q`: predeclared typed observation questions; `K`: allowed contexts of use; `U`: allowed update sequences, including the empty sequence. `F(x)` is the family of answer-equivalence classes `q(k(u(x)))` over `Q × K × U`, with definedness of partial operations recorded. `UNKNOWN`, sets of jointly admissible readings and justified refusal are meaningful outcomes; an unmeasured result is not an answer.

For total `D` and `F` on the declared domain, the necessary and sufficient condition for set-theoretic determination is:

```text
∀ x,y ∈ X: D(x) = D(y) ⇒ F(x) = F(y).
Equivalently, ∃ g: image(D) → image(F) with F = g ∘ D.
```

Proof: equal representations give equal values of any function `g`. Conversely define `g(d)` using any preimage of `d`; the condition makes that choice immaterial. If internal key renaming is allowed, compare representation isomorphisms that preserve externally observable addresses, roles, scope and source links. **Operational adequacy** additionally requires a realizable decoder in a declared language, its input contract and, where relevant, resource bounds. A finite lookup table exists on a fully enumerated finite domain; a successful finite experiment is not a decoder for unrestricted material.

For an update `u` performed directly on the compressed representation, require the stronger congruence `D(x)=D(y) ⇒ D(u(x))=D(u(y))` on its admissible domain (including definedness), not merely equality of today's answers. A reproducible historical result also requires the old data slice and policy. Canonicalization (`F(x)=F(y) ⇒ D(x)=D(y)`, in addition to determinacy), exact reconstruction of the interpreted state, exact original bytes, and source warrant are different contracts; do not infer one from another.

**A stopping rule for atomization.** Split a unit only if its required observations remain determinable from the resulting components plus their explicit bindings. Otherwise keep a joint expression, or supply an equivalent recoverable structure; do not automatically add a new atom form, physical table or durable ID. A collision witness is two admissible states with equal available representations and different required answers. Record which observation distinguishes them and the missing binding or assumption. An observation family must be fixed before inspecting evaluated outputs; deliberately narrow `Q` can hide losses, and unrestricted `Q` can demand the original artifact.

**Minimal witnesses.** Two events `(0,0,0)` and `(1,0,1)` yield the same AB/BC projections as the four recombined triples. Natural join is exact precisely when each B-slice is rectangular (the corresponding multivalued dependency); R2 checks 256 binary ternary relations, with 100 exact and 156 lossy joins. Locally supported pair constraints can still have no globally compatible triple. A shared event-instance key, role bindings and multiplicity may repair the particular loss. Likewise jointly possible readings `{(0,0),(1,1)}` and `{(0,1),(1,0)}` have identical marginals but opposite equality answers. A complete joint reading ID or constraints, not just independent CIN candidate lists, is needed. Finally `{e1:s,e2:t}` versus `{e1:s+t,e2:t}` have equal counts and source unions; after retracting `s`, one versus two events survive under the declared support rule. This is a support-survival observation, not an assertion that the historical event ceased to exist.

The criterion applies to the actual projection read by a consumer, not to an idealized data model that might hold additional distinctions. Test carrier determinacy, realized prose and source warrant separately. [R2 summary and replay scope](astra-r2-review.md); [experimental registry](../RESEARCH_TESTS_AND_RESULTS.md#astra-r2-results).

## Literal preservation is a separate observation

In the [exact-expression design](../EXACT_SOURCE_EXPRESSIONS_AND_ASSEMBLY.md), `BYTE_IDENTICAL` is scoped to a retained representation; a visual or formal conversion is a separate comparison, and a copied result can fail semantic fidelity or rights. DART's retained `6.7 ± 0 2 day −1` is an exact damaged capture, not a verified original or a license to repair the symbols. A response that keeps the number but loses the kind of expression, scope or attribution may still fail its task. The proposed controls are not measured results.

## Candidate preservation laws

1. **Adequacy for the selected obligations.** For required q in Q, compare A(q,S) with A(q,C(D(S),t)). Record loss, an added answer, narrowing of a genuinely ambiguous reading, a wrong owner and inability to measure separately. If several readings must remain jointly coherent, compare their joint answer tuples; equal marginal answer sets can conceal a wrong binding.
2. **Licensed presentation.** A template may omit optional content or reorder statements. A selected proposition must retain the operator, holder, time and required evidence. Test closure by removing a dependent context node and observing the effect. Record the denominator before selection to detect easy omissions.
3. **Invariance and sensitivity.** A permitted reordering of exposition or bound-variable renaming should preserve the reference answer. A minimal swap in polarity, quantifier scope, authority or content target must change its designated answer. Keep one unaltered negative-control dimension to detect gratuitous changes.
4. **Provenance preservation.** Two renderings can be semantically equivalent on Q yet differ in evidential warrant. Verify W separately, including the exact version, locator units and origin dependencies. One copied assertion with two paths still has one known origin if the copying is documented.
5. **Localizing failure.** Compare source → manual representation → automatic representation → projected input → output on the same obligations. If two different reference readings collapse to identical consumer inputs, a deterministic decoder cannot recover the distinction. A stochastic decoder has no identifying information from that input alone. This establishes loss for that projection and consumer.

## Joint comparison does not replace either attestation

Cross-source preparation (internal) retained both source versions and exact lineages through INT‑03 S1/F1. A lab consumer derived incompatibility of two reports only under an explicit equality of referent and comparison conditions and a single-valued predicate; the out-of-scope negative control did not produce a conflict or consensus. A derivation about the reports is neither a world verdict nor a new source assertion; the reports remain individually readable. No native inference was measured.

In the real-dossier reconciliation (internal), the same role-bound orbit does not license substitution across measurement scope, method or uncertainty. A numerically preserved pair can still be unfaithful if an estimate revision over two propositions is rewritten as a physical transition, or if the source-supplied 34 ±15 seconds is replaced by a derived nominal difference. One Q/nine candidate OIDs, manually reconciled from exact evidence; runtime transfer not tested. The author-side source check (internal) also distinguishes an explicitly timed observation from an inferred timestamp for the resulting estimate, and direct evidence from nested attribution. The [separate RC1 run](../RESEARCH_TESTS_AND_RESULTS.md#real-cross-source-composition-rc1) retained those distinctions in a native SQL/CAS carrier and a scoped LAB readout, not in the standalone lineage artifact. Even when 34 ±15 s and both absolute periods survived, the removal of the warranted transition made the physical-history obligation partial. [RC2](../RESEARCH_TESTS_AND_RESULTS.md#real-cross-source-composition-rc2) preserves supplied semantic roles without source paragraphs, then analyzes one actual prose pair. Both keep the Goldstone observation time and the estimate-vs-physical axis; a possible unsigned-to-signed paraphrase in A is recorded separately from the unchanged same-model P1 ratings. Do not infer semantic independence from separate API contexts.

## Preserved comparison is not a derived comparison (28 November 2026)

The CR‑05/06 bounded observation (internal) gives equal local event/frame fields and equal derivable `BEFORE` with and without a source's `TIME_RELATION(EXPLICIT)` record. That difference is visible to full `READ_GRAPH` and actual `STANDALONE` closure, so it is not a full-consumer collision. Preserving the record means preserving exact role bindings and its source-level status; licensing a new derivation means carrying the scope and grounds of that derivation without promoting it to an explicit claim. R11 projection preserves the typed record but drops exact source paths; the packet keeps them separately. Capture-free local readdressing and order-independent records did not change answers in this fixture. A legitimate event-only view promises neither the comparison nor its proof, and cannot serve as a substitute for the joint view.

The acceptance record and separate diagnostic (internal): changing explicit `BEFORE` to `AFTER` while holding coordinates fixed reportedly triggered R11's one-source consistency guard. Preserving explicit meaning, deriving a licensed result, and validating consistency within a source scope are separate operations. This diagnostic is not a frozen variant or authority to suppress competing attestations in different source scopes.

## Typed composition through a shared referent (28 November 2026)

Scoped acceptance (internal) and later reported diagnostics (internal) are separate from frozen observations. Removing completeness can change a determinate local no-match to `UNKNOWN_COVERAGE`; losing the only evidence row for an item can remove it from enumeration altogether. Record the declared question population, available evidence population and population with determinate answers before calling a projection meaning-preserving. Neither an omitted row nor an unavailable operation is a negative answer. No native composition result was measured.

The bounded INT-01 S2 probe (internal) observes an existing carrier for joint role bindings and graph-pinned identity evidence. The lab, not the native consumer, queries the joined pair and then hides the shared role. A record's address or label is not the identity of its participant. A pinned same-referent decision can license an alias; an unbridged namespace remains `UNKNOWN_IDENTITY`. A distinct judgment yields a no-match only within the declared complete inventory. An inaccessible export or `EXPRESSION_ONLY` admission refusal is not a negative answer. Readdressing changed lineage addresses without changing the declared Q. Keep inferred answer, source claims, assertion status and projection contract distinct.

## Compositional substitution at an observed wire (28 November 2026)

The first wire stage was accepted in its observed scope (internal); its native compositional reply remains `NOT_MEASURED`.

The CR-02/CR-08 witness (internal) separates source distinctions, native storage, and consumer availability. Equal marginal Q need not survive a context that joins through an exported role. In the finite fragment, equality of jointly bound typed tuples, licensed referent identities, statuses and definedness on the declared interface suffices for contexts using only the same defined joins and projections. Hide a role after its last use, not before a licensed join; identical local labels do not establish identity. `EXPRESSION_ONLY` does not license a standalone fact. Structural equality, initial Q-equivalence, contextual equivalence, and whole-meaning equivalence remain separate judgments.

At the exact historical R10 compact→C1 boundary, qualified joint role strings remained visible. Different source couplings admitted through a deliberately under-specified label-only intake produced identical complete request bytes; differing pins persisted in an off-wire audit map. This is a checked input collision, not a model answer or an assertion that lossless transport failed. An unresolved binding under a future typed interface would require `UNKNOWN`; the native typed readout itself is `NOT_MEASURED`. No change to the canonical model follows.

## Bounded observation after the Astra snapshot (28 November 2026)

AM002 R13 stage 1 (internal) tests the separation on four prepared open DEV families, not universal meaning preservation. Exact source/version/quote and a validated lineage can coexist with an unsupported role value, condition status, timestamp bearer or quantity kind. A faithful CIN-to-SPP copy preserves an already wrong reading; a differing supplied SPP can be detected by a separate comparison. An answer that needs two supporting fragments is not licensed merely because one valid link survives. Keep the known residue and withhold only the dependent conclusion; a role can be required while its value is unknown. These findings qualify the candidate laws, without establishing autonomous adjudication, independence on fresh closed cases, or changes to the accepted representation.

**R13-B follow-up preflight (28 November 2026).** The separate R13-B record (internal) checked packet boundaries on one open, unscored fixture, not new judgments. Support over the full source (B), sufficiency over the declared grounds (W), retention of a complete alternative branch and evaluation of correct partial answers are still distinct, unmeasured questions. The separate R13-B-R1 attempt (internal) used an isolated corpus author but did not admit a closed corpus; its scoped acceptance (internal) adds no semantic observation. A minimal AND/OR B/W comparison remains only a proposal with separate channel and mandate requirements. No change to the candidate laws or their empirical status.

<a id="atomic-bindings-and-article-continuity"></a>

## Atomic bindings and article continuity

[AM002 EXP-24–28](../RESEARCH_TESTS_AND_RESULTS.md#am002-exp24-exp28) compare source meanings, atomic bindings, the actual composer packet and the resulting prose. Identification at B1 does not show that B2 kept the roles bound. In EXP-28 the LOCAL Census prose could correctly give two shares while the packet did not establish the binding to their shared denominator. A source-only reading (P1) can recognize correct wording without proving that the composer could recover it from the packet. A packet-only reading (P2) checks support from the presented material without reusing the source to fill gaps. Strict continuity needs every required handoff as well as a faithful realization, and even a full authored packet can be followed by incomplete prose (EXP-26/27).

Neither more grouping nor more endpoints is evidence of a new required primitive. Ask which roles, operators or grounds are actually distinguishable in the admitted view; keep failures of representation, projection and realization separate. EXP-27 changes local writing; EXP-28 changes local formalization. Their model comparisons do not establish an advantage from materializing a group or generalize across models.

## Source warrant, carrier and realized meaning are different observations

[RC2 final / RC3 offline](../RESEARCH_TESTS_AND_RESULTS.md#rc2-final-rc3-offline) gives both directions of separation. Daly’s nested attribution and source-specific D03 method are in B but not explicit in the article; some P1 FULL readings import a missing qualification from the source. Conversely the aim of improving precision is in the source and A-only reading, first absent at manual RC1 lowering, not lost by the RC2 projection, and reappears in B prose (mechanism unknown). A source-warranted answer can be an addition relative to its given carrier. Test reported/attributed purpose and actor/action/intended outcome separately from achieved outcome, inferred motive or bare absence; use existing roles and proposition references before proposing a new form.

[CR13-R1](../RESEARCH_TESTS_AND_RESULTS.md#am002-cr13-r1) tested the narrower goal/intention question offline. Identical component inventories allowed opposite action→outcome bindings; the equivalent reordered paraphrase retained its binding. Source, attribution, inferred attitude, possible consequence and achieved result are separable targets. The native/RC2 opaque carriage preserved even a broken inner ref, so byte-exact retention is not typed fidelity. No model or independent source judgments were produced in R1.

[AM002‑EXP‑03](../RESEARCH_TESTS_AND_RESULTS.md#am002-exp-03-carrier) shows why an address can be valid but the binding unwarranted: swapped endpoint and swapped evidence both admit structurally and differ from the fixed text. The provenance-bearing local type path preserves a signed dependence and its host, rather than guessing a negation from missing information. No native or unbounded compositional claim.

[CR13-R2 descriptive follow-up](../RESEARCH_TESTS_AND_RESULTS.md#cr13-r2-reconciliation) separates faithfulness to the presented graph from faithfulness to its source. A passive possessive leaves the personal actor defeasible, while the graph fixes it; correctly reading the graph is not an independent validation of that commitment. An explicit denial of forecast dependence is stronger than the absence of an encoded condition. Distinct readers and the pre-comparison lock were not attested.

[Separate post-R1 DEV counterexample](../RESEARCH_TESTS_AND_RESULTS.md#post-cr13-addressed-bindings): two occurrences share one predicate, but exchanging the aim/result target changes the join. R1 D itself can project the two graphs to identical output; time or predicate inventories do not recover the lost role. Test a known α-renaming and order perturbation separately from semantic equality, and use a dangling/masked target as an unavailable control. `selection_lineage` can show typed evidence joins without exposing nested role bindings.

Named and dictionary/column encodings preserve evidence groups and ordered operands for deterministic reading without the audit; an archived joint counterexample stays distinct. An inverse with an audit is a different test, and neither test establishes that an LLM can perform the joins in prose.

**EXP‑04 A1 example.** A version-pinned bridge (internal) returns the exact target with role and basis, or a precise unavailable state; two well-typed endpoints can still be swapped incorrectly. Exact tuple scopes distinguish explicit categorical negation, possible/likely negative witness and unknown. Scope-preservation and source coverage are independently observed.

**EXP‑05 native A1 test.** An addressed path at one verified read epoch (internal) can preserve body, scope and evidence together. An overstrong native interpretation bound to the same SAS anchor, or an admitted wrong role witness, is still unfaithful. Historical availability and current admissibility are separate; a proof from an in-flight precommit read cannot license later reuse without fresh authority.

**RC3 MODEL R1 first-loss case.** Source-to-lowering versus B-to-article (internal) shows why fidelity is indexed to a comparison: Moskovitz (2023) matches the presented B but not the retained D02 attribution (2024); changing the unit of the magnitude but not of its uncertainty first breaks an otherwise correct carried assertion in W. A syntactically legal or recoverable pointer cannot fix either binding. No new form or production rule follows.

**Retained primary trace D (no new model result).** Selected RC1→RC3 and R3 paths (internal) locate Moskovitz attribution and precision aim at manual lowering, numeric/role drift at B→W, and two raw automatic E cases ending at admission. The absence of raw E for manual DART or downstream output for rejected E is a missing link, not evidence of an extractor defect. Exact spans and semantic role binding are checked separately.

**EXP‑06 constructed composition (DEV).** Role-bound answer and lifecycle (internal) make a practical distinction: two witnesses with the same predicate/value need not be about the same event, and a surviving alternative cannot validate an old stored output against a changed authority. Comparing exact semantic projections does not certify scientific warrant or prove production readiness.

## First observable loss in a real-source pipeline (EXP‑07)

Boundary map (internal) and scope (internal). A numeric range and causal roles survived the raw E of one USGS window while the model's altered line breaks and spaces made exact evidence resolution impossible. The loss is observed in E; the anchor gate detects it. A measured automatic stop is not a proved storage or consumer failure, and downstream success on a separately labeled reference cannot fill that gap. Conversely, an exact source span can support an engine firing while an E role misnames that occurrence; a scoped composition can exclude it without denying the source statement.

**EXP‑08:** first-boundary matrix (internal) separates recovered exact bytes, scope-complete evidence, role signatures, and consumer access. Better addressability did not improve fully faithful answers in the four paired cases; both surfaces still misencoded a documented estimate. A successful direct experiment cannot erase the original `ROLE_RANGE` failure or retrofit the historical E.

**EXP‑09:** retained exact anchors, incorrect values/sign and separate guard (internal). Preserve source spelling, measurement origin, approximation, rounding, explicit uncertainty, modality and scope separately; one scalar difference is not comparability, and differing serialized precision is not entailment of conflict. Same-model verifier approval did not establish source fidelity. Exact bounds, role identity and conversion are decidable only within licensed profiles.

## Mathematical bases and minimum discriminating tests

| Method | Smallest comparison | What a result would establish |
|---|---|---|
| Finite relational semantics and variable binding (LR63, LR64) | Two investigators and two records. Test whether each checked some record and whether any one record was checked by all. | The archived enumeration of 16 relations already gives two separating cases, seven where both formulas hold and seven where neither holds. Reuse the witness; a new study must test a distinct consumer or constructor. |
| Observational equivalence and refinement (CR-08, R10) | Two manual graphs with a common fact and a swapped report target; apply a coarse Q and an extended Q with the exact target question. Then rename local addresses. | A countermodel can disprove adequacy of the coarse Q. A scoped positive requires an actual consumer-visible difference on the foil and stable answers on renamings. |
| Compositional semantics and accessibility (LR64; CR-02) | Embed an existential in a conditional or report, then move it outside while preserving the predicate words. Ask which assertion is licensed in the outer context. | Distinguishes a supported implication from promotion of an embedded proposition. A proof must specify the admitted constructors and substitution side conditions. |
| Provenance-sensitive readout (LR32, LR67; CR-07) | Give one conclusion two alternative supports, then require the same two jointly. Remove one input while leaving text and reference counts fixed. | Different survival behavior exposes a lost derivation role. No inference about real source independence follows without lineage. |
| Cross-language and reconstruction (CR-06/08) | Source-reviewed original, paraphrase and one minimal foil; manual and extracted representations assessed separately on required questions. | Count correct equivalences, correct distinctions, omissions, additions, technical blocks and indeterminate judgments per family. R10 does not estimate general multilingual invariance. |

First reuse existing controls. The offline finite scope calculation is kept at `research/scientific-program/methods/finite_scope_witness.py` inside the `NOOPEDIA_ASTRA_DOCS_02_UPDATED.zip` delivery archive, not in the public repository. For new formal work report assumptions, a proof or countermodel, the smallest distinguishing query and which stage lost it. For an empirical residual, freeze Q, reference choices and expected changes before observation. Use independent readings for source-defined obligations, report paired results by family, and retain failed/unknown cases. An unsuccessful encoding refutes that encoding on the tested fragment. Claiming impossibility for a class requires an argument quantifying over that class.

**Limits and coordination.** Arbitrary prose, unrestricted higher-order equivalence, omitted background assumptions, evolving ontology alignment and the applicability of a source claim in the world lie outside these finite demonstrations. ASTRA-R1/R2 is a separate line on foundations. This programme registers interfaces and existing witnesses; it requests no unpublished material. When a result is released, record its version, fragment and external assumptions in the bibliography or results register, then narrow or withdraw any redundant proposed task before assigning work.

## Historical measurement examples — EXP-10–14

The links in this section identify internal evidence, not public downloads.

**EXP‑14.** A projection witness (internal) licenses one nonnumeric native codec without modifying E, scope, force or typed direction. B authored controls (internal) demonstrate separate force of the reporting act and content. They do not prove that a model extracts either distinction or that a mention entails a speaker's commitment.

**EXP‑13.** Measured path (internal): exact numeric raw payload survives all parsed cells, but wrong force, missing joint basis, unavailable expression and native `NA` vs `AS_WRITTEN` lose distinct layers. A normalized comparison is not a license to rewrite output or promote embedded assertions.

**EXP‑12‑R2.** Actual readout (internal): usable subject paths and numeric tokens survived without usable fact shapes; none reached authorized semantic comparison. Original raw is retained, no automatic substitution of payload variants, qualifier modes, or evidence.

**EXP‑12.** Exact historical replay (internal) distinguishes borrowed approximate population scope from set inclusion; adding a neutral name alone does not change frozen historical scoring. Same peer class or scalar cannot transport evidence between instances. No empirical A/B/C effect measured after provider structured-output refusal.

**EXP‑11.** Distinguishing controls (internal) compare exact scalar spelling/unit differences and typed inapplicable qualifiers only when the operation permits; provenance, scope, denominator, uncertainty, time role, signed content and new/existing occasion remain meaningful distinctions. Alternative evidence cannot be substituted for joint evidence by sorting it. Separate historical diagnostics from score changes.

**EXP‑10.** Matched extraction and signed scope (internal): both lanes were locally valid JSON and had all eight primary typed endpoints, but only four versus five full payload matches. Separate semantic type, occurrence, target linkage and signed qualifiers. A negated proposition about another value does not contradict the presented content merely because the role and sign fields differ.
