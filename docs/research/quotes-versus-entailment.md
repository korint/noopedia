# A Verbatim Quote Is Not a Proven Claim

**Study IDs:** INT-05 (case class A04), D15 (control N03), D16, D17, INT-06 (antecedent screen)
**Execution status:** COMPLETED
**Result:** two distinct failure cases (one human-flagged partial support case, one model-judge false positive); the two measured patterns are held by deterministic screens; 0/9 final false admissions on D16's saved controls
**Scope:** 48 sampled propositions in the INT-05 human evaluation; 9 saved negative controls; one 12-document canary in INT-06

## Question

Noopedia's admission path is: extract a claim, bind it to an exact verbatim source span, and let an entailment judge decide whether that span supports the claim. This study asks what happens when the span is genuinely verbatim but still does **not** entail the claim — and what the later gates did, and did not, prevent.

## Method

Two failures were found in real runs and then used as frozen, named cases.

1. **A04 (INT-05 pilot, 2026-10-23/24).** In a held-out human evaluation of 48 sampled propositions against source bytes, 47 were rated SUPPORTED and 1 PARTIAL (support rate 0.979). The one major case: the cited span — a verbatim 1925-newspaper-usage phrase about a historical name — is word-for-word in the source, but the extracted claim about the meaning of that name depends on an antecedent that sits **outside** the cited span. The span verifier accepted the unit; the human evaluator flagged it. Class name: acceptance-gate A04 (antecedent-dependent quotation).
2. **N03 (D15, 2026-11-11).** Among 9 negative semantic controls measured live with the documented local 27B model, one claim — that a named person "was a citizen of" a country — was judged ENTAILED by the model on the strength of the source phrase "of Hungary". A geographic qualifier is not a legal citizenship statement. That is 1/9: one judge false positive on a real source span, recorded with the model's raw verdict and reasoning.

The two cases were followed up on separate tracks: D16 (2026-11-11) added a deterministic citizenship-evidence guard; INT-06 (2026-10-24) added a deterministic antecedent-dependence screen for A04. D17 replayed the D15/D16 controls through the integrated offline chain, not the separate INT-06 canary.

## Observations

- **A04 class:** in INT-06 the exact INT-05 unit now routes to REVIEW_REQUIRED **deterministically, with no judge call** — verified by a live regression test in the canary.
- **N03 class:** D16's guard holds the citizenship claim before the judge is ever consulted. On the 9 saved controls, the final gate false admission is **0/9**, while the historical judge verdict (1/9) is preserved untouched as history. 13/13 explicitly positive citizenship sentences (asserted "is/was a citizen of" forms with literal name and country) still pass the deterministic screen, so the guard is not a blanket hold.
- **Conservatism cost:** the deterministic screens over-hold. In the INT-06 canary, roughly 38% of the 78-unit review queue were screen false positives — units a human reviewer confirmed were entailed in context. The screens err on the safe side; human review remains the designed remediation.

## What failed or remained unresolved

- The two gates held the documented examples under their tested conditions. The citizenship guard covers an explicitly bounded grammar (asserted positive forms, literal labels); it is not a general English/legal parser, and the entailment judge itself is unchanged. Other relation classes with the same "verbatim span, missing antecedent" shape are not covered by a dedicated screen; they rely on the judge, whose false-positive rate beyond these 9 controls is unmeasured.
- In D15, N03 was accepted as *model-supported local* — a local candidate status. It was never a native admission and never reached a published output. The distinction matters: a judge false positive is a signal failure; final admission is a gate decision. The later gates are what changed the admission behavior.
- The ~38% over-hold rate means the screens trade recall for precision; no threshold retuning was validated in these studies.

## What this establishes — and what it does not

Established: on two real, named cases, verbatim span identity did not entail the claim, and a cheap deterministic pre-screen catches each measured class before the judge spends a call, with no weakening of the other screens.

Not established: that the entailment judge is generally reliable, that no other antecedent-shaped failure classes exist, or that the screens have acceptable precision. The 9-control set is small by design; it documents failure modes, it does not measure their prevalence.

## Next experiment

Build the small human-annotated gold corpus (2–3 independent source paragraphs) and add a negative-control battery across relation classes — not just citizenship — then measure the judge's false-positive rate per class with named denominators. Pass criterion: a per-class FP table plus confirmation that the A04/N03 classes stay 0/9. Prerequisite: the annotated gold, which does not exist yet.

## Evidence and reproducibility

Primary reports: the INT-05 pilot report and defect register, the INT-05 human-evaluation workbook and disposition log (the A04 unit is recorded there with its exact reason), the D15 recovery results (N03 row with the raw model verdict), the D16 safety results, and the INT-06 limited-production report. All are retained in the project's internal evidence archive. The note describes the cases and gives only the short linguistic example needed to distinguish geographic association from citizenship; it does not include the source captures or grant permission to redistribute them. The model is the documented local 27B deployment; findings are not generalizable to other models. The public note does not include the workbook, saved verdicts, gate traces, and exact runtime needed to reproduce these observations.
