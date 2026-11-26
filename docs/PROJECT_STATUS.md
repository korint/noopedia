# Noopedia — Project Status

**Status as of 26 November 2026:** Noopedia is at the research and prototype stage. Source-linked extraction, review, and assembly have been exercised on bounded examples. The integrated design is not validated as a production system. This page reports the scope of the recorded studies; it does not provide the underlying run artifacts or claim that a reader can reproduce the studies from this repository alone.

## What has been tested

| Work | Observation | Limit |
| --- | --- | --- |
| One-source reconstruction (A4) | Two selected source excerpts were decomposed and recompiled with complete claim accounting. A post-repair blinded model review rated 50/50 sampled sentences faithful. | Not a full-document or population-wide fidelity measure. Each article used its own source; no cross-source synthesis was tested. |
| Semantic completeness and traceability (D14–D17) | In one frozen paragraph, raw extraction recovered the core of 19/26 annotated obligations and the full meaning of 5/26. A later offline prototype linked 17 generated clauses to exact source traces in a single-document slice. | Trace integrity is not semantic completeness, world verification, or source independence. The later prototype did not rerun extraction or restore all omitted meanings. |
| Atom and relation representation (AM001, AM002 MINI-04/05) | AM001 provides a frozen experimental baseline. AM002 contrast cases exposed context-dependent state/event distinctions and a gap candidate for binding a proposition to a specific report by the same speaker. | These are studies of bounded cases, not a validated general schema, an autonomous semantic gate, or human gold. |
| Fixed molecular membership (AM002 MINI-06) | In two small primary development cases, adding fixed membership to the same graph did not improve targeted contextual coverage: both conditions were already at 6/6 in all four paired repetitions. | A ceiling-limited observation, not an equivalence result or a test of automatic molecule discovery. Some other evaluations were incomplete. |
| Historical real-text representation audit (AM002 REAL-TEXT DEV, R2) | The frozen profile could not address part of a diagnostic conclusion or the individual observations supporting a joint claim. Neither full source window passed the representation prerequisite under that profile. | The historical disposition remains `R_BLOCKED / NOT_RUN`. It is not a measured grouping effect or proof of general inexpressibility. |
| Addressable-expression profile (AM002-EXP-02) and separate real-text review | The isolated profile was accepted for its tested scope. A later independent semantic review of an exact projection under the profile reported 45/45 fully represented obligations across the two source windows. | This tests representation, not generated answers, general expressivity, or readiness to run. The reconstruction experiment remains `NOT_RUN`; the frozen profile and canonical architecture did not change. |

See the [detailed results registry](RESEARCH_TESTS_AND_RESULTS.md) for methods, denominators, and evidence availability.

## TS001: Cross-Source Knowledge-to-Narrative Assembly

**`NOT_RUN`.** The planned study asks whether an unordered pool of source-grounded atoms can yield coherent, traceable narratives across sources without obscuring contradictions, changing meaning, or introducing unsupported claims. A single-source round trip or an offline representation audit does not answer this question.

The ten planned checks are: (1) corpus and input integrity, (2) order independence, (3) template sensitivity, (4) cross-source assembly, (5) provenance and citation, (6) preservation of semantic constraints, (7) multiple perspectives and the evolution of understanding, (8) blinded comparison with a source-direct baseline, (9) update handling and reproducibility, and (10) negative and adversarial controls. Any concluded run must report each check, measured denominators, limitations, and failed or inconclusive results in the main documentation. A defined protocol is not an outcome.

## How the design changes

Identify the meaning or evidence that is at risk, compare relevant methods, then reuse suitable evidence or run a small controlled comparison. Separate errors in extraction, representation, relation linking, and reconstruction. Judge coverage, faithfulness, source support, and usefulness independently; fluent output or a matching quotation is not enough. Keep counterexamples and negative results. Change the model only when the evidence identifies a gap and supports the proposed change.

For the proposed design, read [Knowledge Lifecycle and Architecture](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md); for the limits of these claims, read [Documentation Scope and Evidence Boundaries](DOCUMENTATION_SCOPE.md).
