# Noopedia — Research Notes

Independent, source-traceable notes on what Noopedia's experiments have actually demonstrated, what failed, and what remains an open question. Each note stands on its own, keeps the original study IDs and negative results, and states precisely what its evidence does and does not support.

These notes summarize historical research runs. They are **not** a claim of production readiness, and a scoped pass in one note is never an aggregate success rate. Where an experiment has not been run, the note says so.

**Read next:** [Worked source-to-article example](../WORKED_KNOWLEDGE_EXAMPLE.md) (real Census results, with a separate invented teaching case), [AM002 findings through EXP-28](../RESEARCH_TESTS_AND_RESULTS.md#am002-exp24-exp28), or [ASTRA-R2 follow-up tests](astra-r2-followup-tests.md) (proposed, not executed).

## Notes

- [Meaning preservation](meaning-preservation.md) — what must stay bound through atomization and prose, and how to tell source correctness from packet-grounded continuity.
- [ASTRA-R2 external model review](astra-r2-review.md) — integrated formal criterion, finite experimental controls and limits. Its exact external companion was supplied with a private delivery, not as a public download. Distinguish this review from internal AM002 rounds R1/R2.

| Note | Studies | What it covers |
|---|---|---|
| [Measuring Semantic Completeness, One Frozen Paragraph at a Time](semantic-completeness.md) | D14–D17; AM002 measurement follow-up | One frozen paragraph: 5/26 full round trip at the raw layer, 13/13 held claims restored with evidence context, 0/9 final gate on negative controls. Later studies distinguish meaning-unit coverage, atomic retention, packet availability and article realization. |
| [A Verbatim Quote Is Not a Proven Claim](quotes-versus-entailment.md) | INT-05 A04, D15 N03, D16, D17, INT-06 | Two real cases where an exact source span did not entail the extracted claim, what the later deterministic gates prevent, and the conservatism cost they carry. |
| [Distinct Source IDs Are Not Independent Origins](source-independence.md) | Stage 7 WP4, D12-F1 | A deterministic provenance framework that certified 0 independent origins on a real 9-document corpus — because independence there is UNKNOWN, not proven dependent — and two falsified working hypotheses. |
| [From Atoms Back to an Article: One-Source Round-Trips, Measured](articles-from-atoms.md) | A4 line; AM002 EXP-26–28 comparisons | A4 selected inventories: 565/565 and 320/320 claim accounting and a 50/50 blinded FAITHFUL sample. Later one-source comparisons locate observed losses; they do not establish a general grouping advantage or validate cross-source assembly. |
| [Replaying LLM Work Without Calling the Model](replaying-llm-work.md) | Stage 7 WP6, V4 closure | Portable, zero-live-call replay of 11 of 19 manifest members against an out-of-band pin; tamper detection that never heals; and the 16 of 68 upstream runs that remain reported-but-not-independently-repeated. |
| [What Verification Actually Costs](cost-of-verification.md) | INT-05 D8, INT-06, SCALE-1 | The measured O(n²) verification cost, a 10.33× bounded-batching improvement with identical canonical state, and the evidence that the bottleneck moved to the update path — without extrapolating to unlimited scaling. |
| [TS001: The Cross-Source Assembly Experiment That Has Not Been Run](ts001-planned-study.md) | TS001.01–.10 | A research plan, not a result: the question, the ten subtests, and the preconditions that are currently unmet. |

## How to read these notes

**Evidence availability:** The repository contains the methods and findings described here, not the original captures, gold tables, evaluation ledgers, or run packages. An archived independent review remains independent within its recorded scope; it does not make the study publicly reproducible. See the [evidence availability table](../RESEARCH_TESTS_AND_RESULTS.md#evidence-availability).

- **Scoped results are narrow.** A `PASS_SCOPED` means "this measured behavior held on this corpus with these denominators" — not a general capability.
- **Negative results are findings.** Zero certified origins, 5/26 full recall, 1/9 judge false positives, and 16 un-replayed runs are reported with the same care as successes.
- **Evidence status is stated per note.** Primary reports exist in the project's internal evidence archive; the notes name them and say what a public reader can and cannot reproduce.
- **Planned work is labeled.** TS001 is `NOT_RUN`; a plan is not evidence.
- **Model results are setup-specific.** LLM behavior is reported for the documented local model setup only.

Related public documentation: [Research Tests and Recorded Results](../RESEARCH_TESTS_AND_RESULTS.md) (canonical registry), [Knowledge Atoms and Structural Model](../KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md), [Original Sources, Atomization, and Narrative Assembly](../SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md).

## Related research and planned comparisons

See [Related Research and References](../RELATED_RESEARCH_AND_REFERENCES.md) for external work, and [Comparative Semantic Research Program](../COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md) for proposed experiments in context-aware decomposition, semantic graphs, molecular grouping, reconstruction and legal rules. These are distinct from the historical results summarized above.

**Exact-expression brief (architecture only).** [Evidence, literal storage and deterministic realization](../EXACT_SOURCE_EXPRESSIONS_AND_ASSEMBLY.md): independent byte/visual/semantic observables, collision limits and the DART rendering counterexample. Routed through CR‑07/06/13; not a run and not an AM002 execution gate.

## Project-wide scientific programme

The [research agenda](../COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#project-wide-research-agenda) routes open questions to existing directions and distinguishes proposals, protocols and actual runs. The [literature inventory](../RELATED_RESEARCH_AND_REFERENCES.md#living-register) records reading depth, applicability and next actions. The [meaning-preservation method](meaning-preservation.md) gives the definitions and separating observations used by CR-02 and CR-08. The five briefs for independent studies are linked from the [programme](../COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#five-unexecuted-preparation-tasks-suitable-for-independent-research-chats).
