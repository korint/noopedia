# Meaning preservation across decomposition and composition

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

## Candidate preservation laws

1. **Adequacy for the selected obligations.** For required q in Q, compare A(q,S) with A(q,C(D(S),t)). Record loss, an added answer, narrowing of a genuinely ambiguous reading, a wrong owner and inability to measure separately. If several readings must remain jointly coherent, compare their joint answer tuples; equal marginal answer sets can conceal a wrong binding.
2. **Licensed presentation.** A template may omit optional content or reorder statements. A selected proposition must retain the operator, holder, time and required evidence. Test closure by removing a dependent context node and observing the effect. Record the denominator before selection to detect easy omissions.
3. **Invariance and sensitivity.** A permitted reordering of exposition or bound-variable renaming should preserve the reference answer. A minimal swap in polarity, quantifier scope, authority or content target must change its designated answer. Keep one unaltered negative-control dimension to detect gratuitous changes.
4. **Provenance preservation.** Two renderings can be semantically equivalent on Q yet differ in evidential warrant. Verify W separately, including the exact version, locator units and origin dependencies. One copied assertion with two paths still has one known origin if the copying is documented.
5. **Localizing failure.** Compare source → manual representation → automatic representation → projected input → output on the same obligations. If two different reference readings collapse to identical consumer inputs, a deterministic decoder cannot recover the distinction. A stochastic decoder has no identifying information from that input alone. This establishes loss for that projection and consumer.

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
