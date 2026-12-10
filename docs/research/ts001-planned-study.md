# TS001: The Cross-Source Assembly Experiment That Has Not Been Run

**Study IDs:** TS001.01 – TS001.10
**Execution status:** PLANNED
**Result:** NOT_RUN — a protocol and result-recording contract exist; no trial results exist
**Scope:** planned initial controlled study; corpus, templates, and evaluators to be frozen at run time

## Question

The cited A4 reconstruction work is **one-source**: a frozen article was decomposed into atoms and recompiled (see [articles from atoms](articles-from-atoms.md)). Earlier work and the AM002 pilots do not satisfy the TS001 protocol. The central, still-untested claim is stronger: can the system build a coherent, substantively accurate, traceable text from **unordered atoms that come from different sources** — without reconstructing some original article, without flattening contradictions, and without importing meaning the sources do not contain? TS001 is designed to test that question. This page describes the plan only. **It is a research plan, not a completed experiment, and it contains no results.**

## Method (as planned)

The protocol defines ten subtests, each with its own pass/fail outcome:

| Subtest | What it will test |
|---|---|
| TS001.01 | Corpus and input integrity: source versions, atom candidates, semantic gold, and source-independence status recorded and verifiable |
| TS001.02 | Order independence: does shuffling the atom pool change factual content, or only acceptable composition? |
| TS001.03 | Template sensitivity: can the same atom pool yield distinct, valid narrative forms and coverage choices? |
| TS001.04 | Cross-source assembly: can a synthesis use relevant claims from different sources without relying on a pre-existing article? |
| TS001.05 | Provenance and citation: are generated claims actually supported by exact, independently inspectable source evidence? |
| TS001.06 | Semantic-constraint preservation: negation, modality, time, causality, attribution, conditions, referents |
| TS001.07 | Multiple perspectives and changing understanding represented without flattening disagreement |
| TS001.08 | Blind comparison: atom-based writing vs. a source-direct baseline under independent evaluation |
| TS001.09 | Updates and reproducibility: a changed source affects the right outputs without losing earlier evidence |
| TS001.10 | Negative and adversarial controls: rejection of misleading combinations, missing evidence, false causal/temporal links |

The protocol requires, for every run: a frozen source/corpus manifest with licenses and version IDs; an execution manifest (code, models, prompts, parameters, templates, shuffle seeds, input hashes); claim-level support traced through the general atom and CIN to exact SAS, VER, DOC and the original evidence constituent, with unsupported claims explicitly recorded; named fidelity-error classes; at least two separately assessed outputs per required template with blinded evaluators and adjudication records; and a per-subtest status of `PASS_SCOPED` / `PARTIAL` / `FAIL` / `INCONCLUSIVE` / `NOT_RUN`, with the global disposition stated separately. A completed run — even a failed one — must be written into the main public registry, not only into working notes.

## Prospective multi-source and version coverage

Within the existing ten subtests, keep both within-source and cross-source disagreement and separate it from changed world states or unresolved interpretation (TS001.06/.07/.10). Distinguish equivalent attestations, complementary and partially overlapping commitments, and independently warranted versus derivative or unknown origins (TS001.01/.04/.05). Check each claim through CIN to the exact version-owned SAS and original constituent; a quote in a secondary source is not proof that its cited original was inspected (TS001.05).

Use successive versions with independently evaluated assertion correspondence: preserved, refined, corrected, superseded, added, removed and unresolved (TS001.09/.10). Distinguish the world, understanding, source and Noopedia-edit histories (TS001.06/.07/.09). Add new evidence or correct only the affected representations in an existing pool; replay the old snapshot, inspect unchanged knowledge, and check that previously accumulated knowledge was not re-atomized (TS001.09). Reuse each assessed snapshot across templates and shuffled inputs; do not make a molecule or a single source narrative a prerequisite (TS001.02/.03/.04).

The working protocol (internal) and case construction (internal) give planning details. RT-RECON-03 (internal) is a separately issued bounded DEV study; neither study executes or satisfies the other by analogy. In current research, qualified AI agents and deterministic software may perform evaluation and editing with recorded independence limits. Human involvement remains an operational objective; formal human review and usability studies are future work.

## Separate preparation, not a TS001 result

AM002 cross-source preparation (internal) is a one-family offline test of versioned attestations, scope and provenance availability, with a Q-specific lab comparison. No real corpus or independent semantic evaluation was admitted at that stage. Separate preparation (internal) and post-reading reconciliation (internal) for one real dossier provide three versions, two fixed readings (10↔32 obligations, 29 studied relations) and one nine-OID candidate. They do not replace the authoritative plan, full source cohort, independently reviewed gold, blind prose readers or baseline. The separate [RC1 DEV run](../RESEARCH_TESTS_AND_RESULTS.md#real-cross-source-composition-rc1) used the same three versions and nine obligations, with structured LAB readout and scoped carrier controls, not blind prose or a source-direct baseline. It executes neither TS001.07 nor any other TS001 case and does not qualify a replacement cohort. [RC2](../RESEARCH_TESTS_AND_RESULTS.md#real-cross-source-composition-rc2) adds a single source-direct/held-packet article pair and separated same-model readings. The [final RC2 reconciliation and RC3 offline preparation](../RESEARCH_TESTS_AND_RESULTS.md#rc2-final-rc3-offline) add externally submitted readings (independence not certified) and two smaller encodings of one B, not fresh prose or new source population. Neither is the authoritative TS001 baseline, independent-reader ensemble, multi-profile experiment or corpus gate.

## Observations

None. No TS001 subtest has been executed. No corpus has been assembled under this protocol, no outputs generated, no evaluations performed. The earlier one-source round-trip studies are a **different experiment** and do not count as TS001 evidence.

## What failed or remained unresolved

Nothing has failed — nothing has been run. What remains unresolved is the entire empirical question: whether atom-based cross-source assembly preserves order-independence, semantic constraints, provenance, and perspective at all, and how it compares with writing directly from sources. No independently reviewed, frozen study corpus with gold semantic obligations exists, and no planned input set has certified claim-origin independence (see [source independence](source-independence.md)). TS001.04 inputs cannot yet be labeled as independently corroborated. The gap is validated evidence, not the absence of a human annotator as such.

## What this establishes — and what it does not

This page establishes only the existence of a project-registered protocol with proposed acceptance criteria and an honest `NOT_RUN` status recorded in the public registry. It establishes nothing about system capability. In particular, it must not be read as evidence that cross-source narrative assembly works — the whole point of the test is that this is an open question.

## Next experiment

The smallest useful first step, in dependency order:
1. **Prepare and freeze the gold semantic obligations and inspectable source corpus** under the working protocol, starting with the controlled fixture before the declared real-source cohort. Independently validate the gold and document evidence access and claim origin; a single extraction or model verdict is not gold.
2. From a frozen atom pool, run **TS001.02** and **TS001.03** with multiple deterministic shuffle seeds and the three registered narrative profiles, recording order sensitivity, semantic integrity and coverage.
3. For **TS001.04**, record claim-origin status for the cross-source set, including unknown cases without independent-support credit.
4. Keep full provenance for **TS001.05**, and use the same frozen corpus for the blind direct-vs-atom comparison of **TS001.08**.

Preparation alone does not change `NOT_RUN`; a separately authorized and documented execution is needed for a result.

## Evidence and reproducibility

The [TS001 registry entry](../RESEARCH_TESTS_AND_RESULTS.md#ts001--cross-source-knowledge-to-narrative-assembly) gives the status, subtests, and result contract. The full working protocol, case-design requirements, and result template are indexed in the working documentation (internal); a working template is not a test result, and no run artifacts exist. There is therefore nothing to reproduce — and, when a run does happen, its full manifest, outputs, and blind-review records will be required for the result to count.
