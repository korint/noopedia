# EXP-14 · Repeated reconstruction

**A stable reconstruction can preserve an earlier error indefinitely.** One scripted omission per set on the first pass left 30 scoped claims missing at pass 20. The following 19 clean passes introduced no further changes and restored none.

## Method

Thirty authored English sets contain 210 commitments across five R2 forms. They cover dated counts, interval endpoints, attributed and potentially negated moves, conditional permission, inclusive alternatives, unknown codes, ordered visits and location. The controlled grammar reads “may accept” as permission and “may have moved” as possibility.

Initial parsing is checked against separately authored semantic keys. Each of three arms starts from that same admitted view. In every cycle the writer receives only the previous evidence-free view and display names. A fresh parser reads the resulting English, assigns sentence evidence and submits a new packet. All 1,800 transitions ran, including repeated identical texts. No answer key, source marker or preceding packet enters the parser.

The clean arm uses canonical wording. The isolated fault arm applies one scripted text edit on pass one. The repeated fault arm applies the first remaining applicable edit on every pass. Edits can erase approximation, attribution, a condition, possibility, negation, a date or an unknown, close an interval, turn OR into AND or collapse repeated visits. These are imposed stress tests. Their frequency and order come from the script.

| Arm | Pass | Retained | Missing | Unmatched output | Sets exact | Text unchanged since prior pass |
|---|---:|---:|---:|---:|---:|---:|
| Clean | 1 | 210 | 0 | 0 | 30 | 0 |
| Clean | 20 | 210 | 0 | 0 | 30 | 30 |
| One edit | 1 | 180 | 30 | 30 | 0 | 0 |
| One edit | 20 | 180 | 30 | 30 | 0 | 30 |
| Repeated edits | 3 | 122 | 88 | 88 | 0 | 0 |
| Repeated edits | 7 | 51 | 159 | 140 | 0 | 0 |
| Repeated edits | 9 | 38 | 172 | 150 | 0 | 23 |
| Repeated edits | 20 | 38 | 172 | 150 | 0 | 30 |

Scores compare multisets of complete scoped claims against the originals. A changed condition yields one missing claim and one unmatched output. The trace calls unmatched claims `invented` under this strict identity rule. This count includes changed specificity and does not establish falsity. Omitting all 22 explicit unknowns produced 22 losses without replacements. All locations and eight tours without repetitions survived the repeated edits.

**Decision.** Keep original commitments available for comparison even after text stabilizes. Distinguish change against the previous pass from cumulative drift against the initial source. The clean result demonstrates a closed grammar's round trip. Open prose and model error rates remain unmeasured.

[Case data](results/exp14.json) includes a hash chain for each arm. Follow each output packet hash into the row's `states` map for its text, packet, markers, display and semantic differences. Identical states share storage, yielding 268 entries across 30 rows. The [implementation](exp14.py) hashes compact UTF-8 JSON, including JSON string delimiters for text.
