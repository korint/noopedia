# Noopedia — Natural Language as Semantic Syntax: The English Example

**Research note.** “The wind started blowing” identifies an onset. “The wind was blowing” describes an ongoing process. A representation that retains only the participants and the verb loses a distinction that matters to a reader asking when the wind began. The [R2 working specification](ATOM_SPECIFICATION.md) defines expression structure; the examples here test what an interpretation needs to preserve.

The [bilingual water trials of 9 December 2026](research/atomic-input-and-unit-objects-review-2026-12-09.md) recovered some typed values across languages but differed in qualification structure and missed role bindings. Short English keys are a possible notation, not identifiers for the things named. A source attesting a name or usage supplies knowledge about language. A translation produced solely for display supplies no independent attestation.

**Related:** [Atom Types, Properties, Links, and Vectors](ATOM_TYPES_PROPERTIES_LINKS_AND_VECTORS.md), [Comprehensive Atom Model](ATOM_MODEL_COMPREHENSIVE_DESIGN.md), [Original Sources and Narrative Assembly](SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md).

## 1. The analogy: English can be read as if it were a programming language

The compiler analogy concerns the separation of source notation, intermediate representation and output. An interpreter uses grammatical cues to recover roles, dependencies and scope; an assembler can then express those meanings in different words. Unlike a formal program, a passage may support several readings even after its syntax has been resolved. Atomic boundaries follow the knowledge expressed, not the words or clauses.

[CR-08](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md) compares equivalent English, Russian and French expressions with superficially similar expressions that differ in meaning. A common graph shape alone cannot establish equivalence. In [R10 DEV](RESEARCH_TESTS_AND_RESULTS.md#cr-08--am002-autonomous-r10), a relative event time appeared in raw output but could fail the earlier qualifier check. Nested attribution and the certainty of the focal claim posed separate problems of representation and interpretation. Success on two fixed graphs leaves automatic transfer across languages unresolved.

```text
Immutable source bytes + language + context
    -> surface analysis (expressions, grammatical cues, ambiguity)
    -> semantic interpretation (SAS -> CIN; keep alternatives/unknowns)
    -> five existing atom forms + roles + scoped operators + evidence
    -> content planning (direct use of atoms, optionally via molecules)
    -> new text, without access to the original wording
    -> semantic fidelity / source entailment / world warrant: distinct checks
```

For text, a [source map](SOURCE_REGISTRY_AND_TEXT_SPAN_REFERENCES.md) can associate a source version with a half-open UTF-8 byte interval `[start_byte, end_byte)`. Locating the quotation and checking whether it supports the interpretation are separate tests.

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

The table inventories distinctions a source can express. The [common writing profile](ATOM_SPECIFICATION.md) uses named roles, `ctx`, `mode`, `by` and `polarity` at their supported sites. Analysis of English aspect or tense introduces no mandatory field. For example, “A believed the gates had not closed” and “A did not believe the gates had closed” require different placement of negation. [Worked scope rules](ATOM_SCOPE_AND_QUALIFICATIONS.md)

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

The five expression forms are `ATTRIBUTE`, `RELATION`, `EVENT`, `CONDITIONAL` and `COMPOUND`. Their adequacy for a particular contrast is an empirical question. A reproducible representation gap requires two readings that differ in meaning and an account of why the available vocabulary, roles and scope cannot distinguish them. The analytical labels in the table are not additional R2 fields.

## 4. The statement “English is like a programming language” as an atom

A comparison on one dimension does not entail class membership. The earlier synthetic sketch below separates the dimension of comparison from attribution and evidence. Its YAML keys illustrate the analysis, not the R2 grammar.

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

Here English itself is the subject of the comparison. In an English report on the weather, English is the language of the source; the event under discussion is meteorological.

### Context can determine the semantic parse

The same surface form may receive different interpretations when its surrounding text changes. In Russian, *V 2019 godu muzei byl otkryt* can describe a state or an opening event. Information about prior operation supports the former; an explicit statement of the first official opening supports the latter. Neither establishes unsupported exact transition dates or the duration of a state. The source fragment, not the isolated string, determines the legitimate parse. If ambiguity remains, record it as such. In multilingual research, compare meanings rather than demanding identical surface grammar or treating translations as independently originating evidence.

See [external references](RELATED_RESEARCH_AND_REFERENCES.md) LR04–LR06 (decontextualization and claim extraction), LR14–LR16 (document and multilingual meaning representations), and [comparative directions](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md).

## 5. Minimal experimental method and boundaries

The proposed experiment begins with minimal contrasts and then adds two- or three-sentence contexts. Compare an authored or corrected representation with the unchanged automatic route. Reconstruct from each without giving the assembler the source wording. Grade the result twice (`Correct`, `Partial`, `Incorrect`): against the intended interpretation and against what the assembler actually received. A faithful rendering of deficient input can pass the second test and fail the first. DEV evaluation uses AI reviewers and deterministic structural checks for individual distinctions. Lexical matches alone cannot establish semantic fidelity; human reader evaluation remains a separate study.

For diagnostics, distinguish:

1. **Representation gap:** no approved expressive means was found in the actual schema/catalog.
2. **Extraction loss:** a distinction exists in the source but is absent from the extracted atoms; test whether the same knowledge can be entered or corrected using the existing structure.
3. **Readback/availability loss:** a faithful construction exists but an actual storage, normalization, admission or consumer projection loses a necessary distinction.
4. **Reconstruction loss:** the actual supplied atoms contain it, but the generated text drops or changes it.
5. **Unsupported addition:** an agent, cause, attribution, date or other claim was added without source support.
6. **Unresolved ambiguity:** the source does not determine a unique interpretation.

The AM002 MINI-01/MINI-02 exploratory reports motivate the tests of possession, phase, tense, onset, attribution and unsupported causal links. They did not validate the proposed inventory or change the frozen AM001 contract.


## S05 research note — lexical reduction versus semantic operator relocation (2026-11-25)

MinIE (LR09) separates the surface predicate from annotations for negation, possibility, attribution and quantity. Its “safe” mode is heuristic. Shortening a phrase preserves meaning only when the representation retains the relevant restriction and its scope. For example, “not all” cannot be reduced to a negative predicate on every member of the class. LR47 evaluates local clauses and may omit an enclosing condition or negation. A local match therefore cannot establish fidelity to the full passage. The internal proposal on operators and granularity concerns this evaluation problem.
