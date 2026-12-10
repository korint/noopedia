# Noopedia — Natural Language as Semantic Syntax: The English Example

**Language boundary — 9 December 2026.** A shared atom structure should represent the same knowledge independently of source or output language. Short English machine keys are a candidate convention, not a requirement to translate every original claim or treat English labels as identity. Names, usage and language-specific expressions that are themselves knowledge belong in attributed atoms; generated translations are display representations unless independently grounded. The bilingual water trials retain useful shared typed values but also demonstrate missing role bindings and differing qualification structures. [Evidence](research/atomic-input-and-unit-objects-review-2026-12-09.md).

**Status:** RESEARCH/DESIGN NOTE — NOT A CANONICAL SCHEMA, NOT A PRODUCTION FEATURE.\
**Scope:** meaning-preserving atomization and reconstruction; an English-language worked example, with principles that should be evaluated for other languages.\
**Related:** [Atom Types, Properties, Links, and Vectors](ATOM_TYPES_PROPERTIES_LINKS_AND_VECTORS.md), [Comprehensive Atom Model](ATOM_MODEL_COMPREHENSIVE_DESIGN.md), [Original Sources and Narrative Assembly](SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md).

## 1. The analogy: English can be read as if it were a programming language

Natural-language sentences have syntax that carries instructions for **how a proposition must be interpreted**. In English, negation, conditionals, word order, possessives, tense, aspect, phrasal verbs, quantifiers and reference to earlier expressions can change what a sentence asserts. In that limited sense, English may be analyzed **like a program**: the words and grammatical constructions are a source notation; the atomizer is an interpretive parser; atom forms, roles and qualified expressions are a proposed semantic intermediate representation; the assembler generates an alternative rendering.

This is a **methodological analogy, not a classification**. English is a natural language, **not** a formal programming language. It is often ambiguous, context-dependent and underspecified. Noopedia cannot simply execute it under fixed rules, infer an unmentioned cause, or treat one automatic parse as certified truth. The same proposal applies to other natural languages, whose grammatical systems may encode distinctions differently. English is a worked example, not a privileged ontology or required source language. Atomization targets units of knowledge, not lexical or grammatical units. Treat a language-specific cue as evidence about the instance, and a named experimental predicate as a scoped convention unless the rule can be justified by semantic roles, scope and typed dependencies. The [CR-08 study](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md) checks both equivalent EN/RU/FR forms and similar-looking non-equivalent contrasts; a grammar rule or same-shaped graph alone cannot license a merge. In [the R10 DEV study](RESEARCH_TESTS_AND_RESULTS.md#cr-08--am002-autonomous-r10), supported relative event time could be readable in raw output yet rejected by its legacy qualifier path; nested attribution and focal certainty raised distinct representation or reading issues. The observed successes on two fixed graphs demonstrate neither automatic cross-language invariance nor a universal contract.

```text
Immutable source bytes + language + context
    -> surface analysis (expressions, grammatical cues, ambiguity)
    -> semantic interpretation (SAS -> CIN; keep alternatives/unknowns)
    -> five existing atom forms + roles + scoped operators + evidence
    -> content planning (molecules AND eligible standalone atoms)
    -> new text, without access to the original wording
    -> semantic fidelity / source entailment / world warrant: distinct checks
```

A *source map* analogous to a compiler's source-location mapping is useful: every source-derived atom should point to an **immutable source version and UTF-8 byte span** `[source_id, start_byte, end_byte)`, when such an anchor exists. A located quotation is not, by itself, proof that the atom is entailed by the passage.

## 2. English constructions that carry semantic instructions

| English source expression | Distinction to preserve in atomization | Failure to prevent |
| --- | --- | --- |
| “Mary's blouse was getting wet.” | Possessor = Mary; change-of-state process underway; no stated cause | Omit Mary or turn an ongoing process into the completed `got wet` |
| “Mary's blouse got wet.” | Transition into a wet state, not merely `is_wet` | Flatten change into a static attribute |
| “The wind started blowing.” / “The wind was blowing.” | Onset of event versus an ongoing process | Treat both as the same `wind` fact |
| “They finished reading the book.” / “They were reading the book.” | Completion of reading versus ongoing reading | Lose the completion/ongoing distinction |
| “People recommend this book.” / “People recommended this book.” | Present/general reading versus past event or habit, depending on context | Guess tense from a neutral predicate |
| “If strong wind begins, the bridge will close.” | Conditional scope; **strong**, event onset, predicted consequence; neither event is asserted to have happened | Assert actual wind/closure or omit `strong` |
| “Not all bridges are closed.” | Negated universal quantification, not `none are closed` | Flip quantifier or negation scope |
| “Mary went outside. Her blouse was getting wet.” | Anaphoric `her` may resolve to Mary when supported; possession is separate from causation | Invent `CAUSE_TO` just because the sequence is plausible |
| “According to the committee, the bridge is safe.” | Attributed assertion, not automatically a world-true safety claim | Promote the committee's claim into an unqualified fact |

An English verb's surface form and the claim's **actual temporal reference** are not identical. English future reference frequently uses modal or periphrastic constructions; English simple past does not by itself specify a calendar day. Likewise, grammatical progressive/perfect marking and lexical **event phase** (onset, continuation, completion, transition) are related but not identical. Do not encode `past` as a `DATE` with fabricated day precision or assume every simple-past clause proves completion.

## 3. Candidate meaning-preserving atomic properties

The following is a **conceptual inventory**, not a new JSON contract. Existing `arguments`, `qualifiers`, roles, `polarity`, `modality`, `time`, source metadata and unresolved-reference mechanisms should be used first. New field names below are **candidates to test**, and their presence in this document does not authorize schema migrations or new canonical predicates.

| Semantic concern | Candidate representation / carrier | Acceptance constraint |
| --- | --- | --- |
| Original linguistic expression | Source-version reference, source span, `surface_text`, `language_tag` (e.g., `en`) | Keep the literal source separate from normalized meaning |
| Grammatical cues | Interpretation annotations for voice, tense form, aspect form and clause structure | A grammatical label must not automatically become a world fact |
| Event phase / change of state | Event/state type, explicit predicate plus roles, scoped qualifier; optional candidate `phase` / `change_of_state` only if existing contracts cannot express it | `starts`, `continues`, `finishes`, `becomes` must survive if entailed |
| Temporal reference | Event/valid/statement time plus relative time and unresolved precision | Never invent a date, timestamp or precision |
| Possession and anaphora | Typed possession relation or possessor argument and source-backed mention/coreference resolution | “Her” remains unresolved if the referent is ambiguous; possession is not causation |
| Logical operators | Condition, negation, quantifier, modality and attribution with explicit scope | No flattening of `if`, `not all`, `might` or reported speech |
| Inter-sentence links | Accepted evidence-backed link; otherwise explicit/unresolved/inferred **presentation** relation with provenance | No `CAUSE_TO` from mere temporal or topical adjacency |
| Recovery and evaluation | Original expression, unresolved alternatives, normalized interpretation, source support and output fidelity checked separately | Word-level match is neither semantic fidelity nor factual truth |

The five existing logical forms—`ATTRIBUTE`, `RELATION`, `EVENT`, `CONDITIONAL`, `COMPOUND`—remain sufficient as the **starting hypothesis**, not a demonstrated universal guarantee. Avoid adding a sixth form merely to encode English aspect or possession. If a contrast cannot be represented without losing truth conditions, record a reproducible **representation gap** and propose only the smallest scoped change, separately from a production decision.

## 4. The statement “English is like a programming language” as an atom

If a source makes this analogy, it must not be normalized into `English IS_A programming_language`. A defensible interpretation is a **qualified, attributed comparison**, for example:

```yaml
# CONCEPTUAL SYNTHETIC EXAMPLE — NOT CURRENT SCHEMA OR ESTABLISHED WORLD TRUTH
form: RELATION
subject: {entity: English_language, category: natural_language}
predicate_surface: "is analogous to"
object: {category: programming_language}
qualifiers:
  - {comparison_scope: "syntax can encode meaning-changing operations"}
  - {comparison_limit: "not a formal executable language"}
attribution: "author of the stated analogy, if known"
source: {source_version_ref: "required for a source-derived claim", byte_span: "required when available"}
status: INTERPRETATION_CANDIDATE
```

This preserves the **analogy's scope** instead of falsely classifying English as software. Here an English sentence is also an object of knowledge; elsewhere English is a *source language* through which statements about other objects are expressed. These roles must not be conflated.

### Context can determine the semantic parse

The same surface form may receive different interpretations when its surrounding text changes. In Russian, *V 2019 godu muzei byl otkryt* can describe a state or an opening event. Information about prior operation supports the former; an explicit statement of the first official opening supports the latter. Neither establishes unsupported exact transition dates or the duration of a state. The source fragment, not the isolated string, determines the legitimate parse. If ambiguity remains, record it as such. In multilingual research, compare meanings rather than demanding identical surface grammar or treating translations as independently originating evidence.

See [external references](RELATED_RESEARCH_AND_REFERENCES.md) LR04–LR06 (decontextualization and claim extraction), LR14–LR16 (document and multilingual meaning representations), and [comparative directions](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md).

## 5. Minimal experimental method and boundaries

Use a few **short contrast pairs first**, then two- or three-sentence paragraphs. Compare a faithful authored or corrected representation with the unchanged automatic route, and reconstruct **without original source text**. Evaluate **Correct / Partial / Incorrect** against the intended meaning and actual input separately; use qualified AI reviewers and deterministic structural checks for current DEV work. Human reader evaluation is a later activity, not a prerequisite for these studies. Maintain a separate structural checker for each loss-prone distinction, but never report a lexical-marker PASS as complete semantic support.

For diagnostics, distinguish:

1. **Representation gap:** no approved expressive means was found in the actual schema/catalog.
2. **Extraction loss:** a distinction exists in the source but is absent from the extracted atoms; test whether the same knowledge can be entered or corrected using the existing structure.
3. **Readback/availability loss:** a faithful construction exists but an actual storage, normalization, admission or consumer projection loses a necessary distinction.
4. **Reconstruction loss:** the actual supplied atoms contain it, but the generated text drops or changes it.
5. **Unsupported addition:** an agent, cause, attribution, date or other claim was added without source support.
6. **Unresolved ambiguity:** the source does not determine a unique interpretation.

The AM002 MINI-01/MINI-02 exploratory reports motivate these questions (possession, phase, tense, onset, attribution and unsupported causal links); they do **not** by themselves validate this proposed property inventory. Keep frozen AM001 and historical results unchanged. This document records a design perspective to test—not an instruction to deploy or silently expand the canon.


## S05 research note — lexical reduction versus semantic operator relocation (2026-11-25)

MinIE (LR09) provides an example of separating the surface predicate from negation, possibility, attribution and quantity annotations. Its “safe” mode is a heuristic, not a universal semantic-preservation proof. Natural-language syntax can encode an essential modifier (e.g. a restricted class, event phase, a joint condition or negation of a quantifier); a shorter surface expression is acceptable only if the same meaning is carried by the existing scoped roles/operators and resolvable dependencies. Treat source spelling/grammar and immutable byte evidence separately from the interpreted obligation. The English-as-program analogy is methodological: ambiguity and context prevent assuming a deterministic operator parse. LR47 evaluates local clauses and may ignore enclosing condition/negation; do not use that local rule for full-source fidelity. operator and granularity proposal (internal). No new grammatical fields, prompts or gates.
