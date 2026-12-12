# EXP-10 · Where should an inventory atom end?

**The preferred boundary changed with the reader and the question.** A section per atom minimized total selective transfer on all 30 documents. A complete-root reader favored one observation per atom in 22 documents and separate facts in eight. Both readers favored separate facts for every single-capacity lookup.

## Comparison

Thirty synthetic reports describe five kinds of facilities. Each has two to four sections. Survey reports count and capacity by day. Later observations identify the opening count as a benchmark. Audit also reports on the last day in East. The author supplies the expected facts separately from the English parser. One observation per facility, item, section, day and reporter makes the split representation unambiguous. Counts and capacities can be read separately.

Each report is parsed four times. Fact roots carry individual fields. Observation roots group one reporter's fields in a record. Topic roots collect observations within a section. A document root collects every observation. Each source line has its own marker. A source-free reader resolves shared scope, reporters and benchmark targets before comparison. The score applies to the recovered bindings. Prose illustrates the reading.

| Boundary | Roots | Packet bytes | Selective bytes | Whole-root bytes | Other fields sharing edited roots | Rewritten root bytes |
|---|---:|---:|---:|---:|---:|---:|
| Fact | 939 | 224,621 | 168,397 | 168,397 | 0 | 7,035 |
| Observation | 343 | 114,528 | 124,798 | 155,358 | 30 | 8,995 |
| Topic | 90 | 84,713 | 110,659 | 183,926 | 327 | 30,590 |
| Document | 30 | 80,290 | 112,522 | 417,952 | 909 | 78,400 |

Totals cover 30 reports per row. All four representations recovered 939 fields, including 253 benchmark links. All kept 20 disagreements and ten agreements independently attributable. Redirecting one link per packet to the opening capacity passed the structural probe in all 120 cases. The answer key caught all 120 substitutions.

## Retrieval and change

Four East questions request Survey's final capacity, both final counts, the final Survey observation with its benchmark, and the complete section. Each path search closes over exposed links, including any extra roots exposed by fallback. All 960 reads matched the requested answers. Compact UTF-8 transfer includes the view, snapshot, task, matches, context paths and partial-owner flags. It excludes catalogs, search costs and storage overhead. The same envelope accompanies both modes. Raw view sizes are also recorded.

The 253 links cross root boundaries in the first two arms. They remain internal in the others. Across each four-question workload, repeated uses of complete roots without surplus fields totaled 210, 30, zero and zero respectively. Internal addressing still permits reuse of individual bindings.

The table covers one opening-count correction per report. The resulting packets are preserved as verified replacement-root deltas. All boundaries required 99 dependent benchmark rechecks. Editing capacity instead required zero. Sharing a rewritten root measures physical exposure under whole-root replacement. It does not imply semantic change to every neighbor.

**Decision.** Preserve benchmark targets and local evidence under every partition. Choose granularity against the expected read and edit workload. One inventory grammar with separable fields cannot establish a universal boundary for logical or jointly qualified claims. See [case data](results/exp10.json) and [implementation](exp10.py).
