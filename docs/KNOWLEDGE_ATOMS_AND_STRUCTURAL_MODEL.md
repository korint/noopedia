# Noopedia — Knowledge Atoms and Their Structural Model

A **knowledge atom** is a reusable unit of meaning, not a unit of text or storage. Keep the roles and qualifications that make the meaning distinguishable; do not make a new atom for every phrase, encoding, or repetition. A source may warrant recording that someone made a claim without warranting the claim as a fact about the world.

Start with [what an atom is](#1-what-an-atom-is), [its logical anatomy](#3-logical-anatomy), and [how to choose its boundary](#5-atomization-boundary-and-stopping-rule). The [example](#4-a-non-normative-logical-example) shows the difference between reported possibility and an actual outcome.

## Scope and status

This is a conceptual model, not an API, storage schema, or production admission contract. AM001 froze five reference forms: `ATTRIBUTE`, `RELATION`, `EVENT`, `CONDITIONAL`, and `COMPOUND`. The freeze is a reproducibility boundary, not a limit on the scientific model. Five forms are a working hypothesis; their sufficiency across arbitrary sources is not established. Later work may add, combine, or simplify forms only where a distinguishing case shows that the resulting model preserves necessary meaning better or with less machinery. See the [verification boundary](#12-verification-program).

The object-contained compressed JSON BLOB and stable `(object_id, local_atom_id)` address are storage design candidates. An address locates a representation; it does not identify a proposition across objects or sources, establish referent identity, or make a claim true.

## 1. What an atom is

A grounded atom carries a distinguishable commitment that can be inspected or reused without unrelated content. The unit may span multiple sentences or depend on an exactly identified expression elsewhere. One sentence can express several units. Source wording and order are not the semantic boundary; the context needed to interpret them remains part of the evidence.

For example, “Ivan bought an apple for EUR 5; Peter bought a pear for EUR 3” keeps buyer, item, and price bound for each purchase. Unconnected lists of those values cannot distinguish it from a swap between the buyers. Preserve the joint roles or exact, recoverable dependencies; do not force a separate atom for each value or combine the two purchases just because they share a sentence.

### Non-examples

- A mentioned name does not prove that the named entity took part in an event.
- An unanswered template question does not assert that the answer is unknown or false.
- A generated article or a duplicated extraction is not an independent source for the material it reuses.
- A record, hash, embedding, or link is not itself the meaning it locates, describes, or relates.

## 2. Three distinct semantic roles: SAS, CIN, SPP

These are roles in the evidence and interpretation chain, not three names for an atom or a definition of formal identity, a code, or a storage format.

| Role | Question it answers | Boundary |
| --- | --- | --- |
| **SAS — Source Assertion** | What does this source version state, and where is the evidence? | A source-bound assertion is not world truth. |
| **CIN — Contextual Interpretation** | What does it mean in context, with which referents, roles, and scope? | There can be unresolved or alternative readings. Preserve their dependencies; do not assert them jointly. |
| **SPP — Normalized Proposition** | Can the supported meaning be represented for comparison without changing it? | Normalization is policy-qualified. Equal normalized content does not establish a shared report act, event occurrence, or independent origin. |

Do not promote a candidate merely because its syntax, address, or normalization is valid. Separate fidelity to the intended reading, support by the inspected source, and warrant for a world claim. Multiple attestations can support one meaning while retaining their separate readings, exact selectors, and common lineage where applicable. Keep literal-as-content distinct from quotation-as-evidence; access to a permitted exact quotation does not require successful formal interpretation.

## 3. Logical anatomy

This is an inventory of distinctions to preserve when applicable, not a mandatory flat record. A typed predicate says what is asserted and declares the roles of its arguments. Values, referents, and precisely identified expressions can occupy different roles; resolving an address does not establish that it is the intended operand.

| Concern | Preserve when material |
| --- | --- |
| Claim and roles | Predicate meaning, direction or symmetry, typed arguments, role binding, referents, and unresolved alternatives. |
| Values | Type, unit, precision, quantity kind, spatial frame, and the bound basis of comparison or denominator. |
| Scope | The operand and reach of negation, modality, conditions, exceptions, and quantifiers; attribution and its content; event, validity, and reporting times where distinct. |
| Evidence and lineage | Exact source version, evidence selectors, source vs. speaker, sufficient vs. jointly required evidence, and origin or derivation dependencies. |
| Review and change | Source support, world warrant, admission and publication eligibility as separate assessments; revisions and what they affect. |

Rank, output order, and molecule membership are not permanent properties of meaning. A language-specific cue may be evidence for a distinction; it is not itself a universal semantic rule.

## 4. A non-normative logical example

Suppose a fictional report says: “On 12 May 2040, the council announced that the library might reopen in June.” The reporting act is positive; possibility qualifies the reopening, not whether the announcement occurred. The reporting date is not the date of the reopening. Nothing here warrants an actual reopening.

```yaml
# Illustrative TS001 fixture envelope — NOT a live Noopedia schema
fixture_atom_id: ATOM-001
meaning:
  predicate: announce
  roles:
    speaker: {ref: 'synthetic:council'}
    content:
      predicate: reopen
      roles: {patient: {ref: 'synthetic:library'}}
      modality: possible
      possible_period: 2040-06
  statement_date: 2040-05-12
  polarity: positive
provenance:
  document_ref: SYNTH-DOC-1
  version_ref: SYNTH-VER-1
  evidence_refs: [SYNTH-SPAN-1]
  sas_refs: [SYNTH-SAS-1]
  cin_refs: [SYNTH-CIN-1]
  spp_refs: []
assessment:
  source_support: not_yet_reviewed
  world_warrant: not_assessed
  admission: candidate
```

This notation illustrates scoped roles, not a required payload. A later source that attests an actual reopening on a particular date supplies a distinct claim; it does not overwrite the earlier announcement or retroactively make its content unconditional.

## 5. Atomization: boundary and stopping rule

Use the smallest **semantically sufficient** construction for the declared scope. Do not prescribe atoms per sentence, per article, or per record. Split independently reusable commitments if the necessary links survive; keep a joint expression or recoverable binding if splitting would change an answer or imply an unsupported claim. Keep distinct scope or provenance rather than deleting it as duplication. Reusing the same meaning or warrant does not multiply independent claims.

Test two directions: equivalent rewordings should preserve the scoped meaning, and a minimal change in a role, referent, scope, or warrant should remain distinguishable. Use the actual representation seen by its consumer. If two admissible cases collapse despite requiring different answers, determine whether the loss is in extraction, role binding, scope, qualification, projection, or realization before changing fundamental forms. A simplification must pass the same checks as an addition.

Seek distinct supported commitments within the declared source scope, including claims about secondary entities; document unresolved candidates rather than guessing to reach a quota. Direct expression and strict contextual entailment can be reviewed as source support; hypotheses and outside knowledge are not facts extracted from the source.

## 6. Relations among atoms

A **semantic vector** is a typed, oriented relation between precisely identified endpoints, not an embedding, a numeric coordinate, or an arbitrary connection. A type may be symmetric or declare an inverse; use the declared meaning and endpoint roles. A reverse lookup does not supply independent evidence. A link needs its own warrant or a declared inference with its dependencies; text adjacency is not causation.

Distinguish domain relations, proposition relations, source/evidence links, interpretation links, and composition-only links. The same atom can participate in several molecules without changing its meaning or making new attestations. In the BLOB design candidate, an explicit cross-object atom link can have reciprocal records for navigation and repair; they represent one logical relation, not two facts.

## 7. Time, history and changing understanding

Keep event or validity time, the time of a report or belief, publication or capture time, and editorial assessment time separate when material. An influential false belief can be recorded as an attributed historical belief without asserting it as present truth. Retain the difference between the history of the subject, the history of understanding it, and the history of the record.

## 8. Original documents and citation linkage

Atomization does not replace the authored original or promise verbatim reconstruction. Retain edition, exact version, evidence selectors, and permitted access. A URL alone does not establish that an original was inspected. A compiled sentence must remain traceable to eligible claims and their supporting versions, including any jointly required dependencies.

**Design candidate:** `[source_id, start, end]` denotes a zero-based half-open UTF-8 byte range in a pinned source rendition. Translate any code-point selectors only against the same rendition. Proposed reverse links live at document–object granularity (`object_id`), not per atom; `MENTIONS` and `PROVIDES_EVIDENCE` are different from one another and from a truth judgment.

## 9. Missing knowledge and open questions

Missing from a checked passage, missing from a defined corpus, contested, not applicable, and not assessed are distinct. An unanswered question does not create a negative claim. A derived result needs its formula or inference and dependencies; it is not a new independent attestation.

## 10. Atom-to-text composition

Select eligible meanings for the requested output, plan coverage and dependencies, optionally group related material, then realize and audit the prose. An output template chooses relevance and order, not a permanent position on each atom. The new exposition need not copy the source's sequence, but cannot drop sequence or dependency that is itself meaningful.

Check source fidelity and fidelity to the actual input package separately. A well-formed package can yield incomplete prose, and correct-looking prose can recover a source detail absent from its package without proving that detail survived the chain. Grouping and repetition alone are neither evidence nor new meaning.

## 11. Open structural questions to test before implementation

- Can existing roles, scoped operators, and exact addresses distinguish the observed cases at the consuming boundary?
- Can the same subject and event be followed across reporting acts, revisions, and changes of evidence without merging distinct commitments?
- Can selection and realization preserve cross-group dependencies and provenance without duplicating meaning or concealing gaps?

These questions do not require new tables, enums, or a universal semantic engine. A representation change needs a distinguishing counterexample, checks of equivalence and contrast, and a scope-specific account of compatibility and replay.

## 12. Verification program

AM001 is a frozen, bounded prototype result, not a validation of arbitrary prose, live extraction, or production publication. Later AM002 development studies distinguished authored expressibility from automatic extraction, formal projection, and prose realization. In EXP-26 the baseline could express all 33 authored obligations on two sources, but no article recovered all of them. EXP-27 found a local realization gain on that pair (27/33 to 29/33) without complete reconstruction or an isolated grouping effect. EXP-28 changed the scope of formalization tasks rather than local prose realization; strict continuity showed no net gain (20/28 to 20/28 at package, 18/28 to 18/28 at article). This is not a general result about grouping or an established need for a new form. TS001 is a separate, unexecuted integrated narrative test, not a name for these AM002 studies.

## Comparative research on contextual meaning

**Internal evidence notes (not part of public sync).** AM001 freeze; EXP-26 report; EXP-27 mandate and report; EXP-28 report; [TS001 scope](PROJECT_STATUS.md#ts001-cross-source-knowledge-to-narrative-assembly).

MINI-04/05 distinguish state, independently asserted duration, opening event, and exact report-content attachment. Earlier DEV cases separate instance addresses, epistemic states and explicit negatives; a correctly typed address to a sibling does not carry the source witness for the intended occurrence. The [real-text DEV series](RESEARCH_TESTS_AND_RESULTS.md#am002-autonomous-r1r7) likewise separates exact representability, automatic extraction and realization; high input fidelity can reproduce a wrong input attribution. These observations neither add to nor close the form vocabulary.
