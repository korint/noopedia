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

The protocol requires, for every run: a frozen source/corpus manifest with licenses and version IDs; an execution manifest (code, models, prompts, parameters, templates, shuffle seeds, input hashes); claim-level support with full claim→atom→SAS/CIN/SPP→source traces, **including** unsupported claims; named fidelity-error classes; at least two separately assessed outputs per required template with blinded evaluators and adjudication records; and a per-subtest status of `PASS_SCOPED` / `PARTIAL` / `FAIL` / `INCONCLUSIVE` / `NOT_RUN`, with the global disposition stated separately. A completed run — even a failed one — must be written into the main public registry, not only into working notes.

## Observations

None. No TS001 subtest has been executed. No corpus has been assembled under this protocol, no outputs generated, no evaluations performed. The earlier one-source round-trip studies are a **different experiment** and do not count as TS001 evidence.

## What failed or remained unresolved

Nothing has failed — nothing has been run. What remains unresolved is the entire empirical question: whether atom-based cross-source assembly preserves order-independence, semantic constraints, provenance, and perspective at all, and how it compares with writing directly from sources. Two known preconditions are currently unmet: there is no human-annotated gold corpus for the study, and there is no certified source-independence status for any planned input set (see [source independence](source-independence.md)) — so TS001.04 inputs cannot yet be labeled as genuinely independently corroborated.

## What this establishes — and what it does not

This page establishes only the existence of a project-registered protocol with proposed acceptance criteria and an honest `NOT_RUN` status recorded in the public registry. It establishes nothing about system capability. In particular, it must not be read as evidence that cross-source narrative assembly works — the whole point of the test is that this is an open question.

## Next experiment

The smallest useful first step, in dependency order:
1. **Freeze a small human-annotated gold corpus v1** (2–3 independent source documents or paragraphs with explicit provenance) — prerequisite for every other step.
2. From a frozen atom pool, run **TS001.02/.03**: multiple deterministic shuffle seeds and two or three narrative templates, recording order sensitivity, semantic integrity, and coverage.
3. Only with origin-family status explicitly known (or UNKNOWN) prepare the cross-source set and run **TS001.04**.
4. Keep full provenance for **TS001.05**, and use the same frozen corpus for the blind direct-vs-atom comparison of **TS001.08**.

Until step 1 exists, TS001 stays `NOT_RUN`, and the public registry will say so.

## Evidence and reproducibility

The [TS001 registry entry](../RESEARCH_TESTS_AND_RESULTS.md#ts001--cross-source-knowledge-to-narrative-assembly) gives the status, subtests, and result contract. The full working protocol, case-design requirements, and result template exist in the project's internal working documents, which are not published here; a working template is not a test result, and no run artifacts exist. There is therefore nothing to reproduce — and, when a run does happen, its full manifest, outputs, and blind-review records will be required for the result to count.
