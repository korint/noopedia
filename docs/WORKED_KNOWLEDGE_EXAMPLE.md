# A worked Noopedia example: who contributed to public pensions?

**The question:** In the Census Bureau’s 2024 breakdown, who contributed what share of which total? This example follows one answer from a published source to a new article. It compares three scoped research runs, not three stages of one run.

## 1. Read the source and identify the meaning

**Published source:** U.S. Census Bureau, [*Census Bureau Releases 2024 Annual Survey of Public Pensions*](https://www.census.gov/newsroom/press-releases/2025/2024-annual-survey-public-pensions.html), tip sheet CB25-TPS.39, issued May 29, 2025; revision with footer “Page Last Revised - July 7, 2026,” captured December 2, 2026 (UTC). The locus is the contributions bullet under **Highlights**. This is the tip sheet, not the underlying survey. The live URL can change.

**Paraphrase of the source:** Of the $305.79 billion invested in state and local government retirement plans in 2024, employees contributed 24.2% and the government contributed 75.8% on employees’ behalf. The bullet carries the literal note “(Updated 7.6.26)”. The reporting year, the page revision date and the local printed note are different things. The amount is not a total for all pension assets or for benefit payments.

The source assertion records *where the Bureau says it*. The interpretation identifies *what is being reported*: two contributors, two shares of **one** total, a beneficiary role distinct from the payer, and a reporting scope. The structured candidates make those bindings inspectable rather than leaving the reader to infer them from adjacent numbers.

<a id="actual-exp26"></a>

## 2. Bind the roles in atoms — EXP‑26 authored reference (REF)

| Actual record, shortened for reading | Meaning and required link |
| --- | --- |
| `contribution_total` · attribute | $305.79 billion of total contributions invested; state and local government retirement plans, 2024. |
| `employee_contribution_share` · relation | Contributor = employees; share = 24.2%; `whole` → **that total**. |
| `government_contribution_share` · relation | Contributor = government; share = 75.8%; `on_behalf_of` = employees; `whole` → **the same total**. |
| `contribution_breakdown` · compound | `AND` of the two addressed share relations. It adds no time order or inference of additional payers. |
| `breakdown_editorial_notation` · attribute | Printed note as a literal, attached to the breakdown. It is not a normalized event date. |

A flat list of three numbers and two names cannot answer which total the shares divide or who paid on whose behalf. These links can; no new atom form or separate molecule row is needed. The authored reference was checked against the exact captured source before generation. Both ways of presenting it to the writer realized the breakdown. The endpoint-resolved article nevertheless expanded the literal note to “July 6, 2026,” which the exact packet did not warrant. Across the two source documents, 33/33 scoped meanings were available in the authored inputs; only 27/33 and 28/33 were fully realized in the respective articles. Authored coverage was not complete reconstruction.

<a id="actual-exp27"></a>

## 3. Use the semantic whole in a new article — EXP‑27 LOCAL

EXP‑27 reused the authored basis; its global input was byte-identical to EXP‑26 DIRECT. The LOCAL **Assets and Contributions** portion (`y3`) presented the two linked share relations and their exact total, the compound and its note, alongside a **separate** asset comparison. The breakdown is meaningful because of its role links; putting it next to the asset comparison is an editorial choice, not another semantic link. The writer received the structured portion, not the tip-sheet prose. A deterministic assembly copied the local fragments under neutral headings without rewriting them.

**Generated article excerpt (EXP‑27 LOCAL; not Census wording):**

> This total is composed of two distinct shares: employees contributed 24.2 percent of the total, while the government contributed 75.8 percent on behalf of employees [whole__contribution_breakdown].

The preceding generated sentence supplies the $305.79 billion total and the paragraph retains the literal update note. This was a real but **partial** article reconstruction: elsewhere the local article described the printed bulletin number as a generic document identifier, and did not explicitly give the 2024 observation time for the national pension headline. The Census article fully realized 16 of 19 scoped source obligations; no additional loss was detected when the local fragments were copied into the article. That is not evidence that arbitrary rewriting or deduplication would be safe.

<a id="actual-exp28"></a>

## 4. Contrast a separate automatic route — EXP‑28 B1/B2

On the **same captured tip sheet**, EXP‑28 reused a separately obtained automatic B1 reading and varied **B2 formalization**: one whole-document task (GLOBAL) versus grouped meaning tasks (LOCAL), each with the full source and the same B1. One C writer per arm received its actual projected packet, with neither source prose nor B1. These were **not** the authored records or the local article assembly above.

- **GLOBAL:** Raw B2 stated both shares with a common denominator; the two carrying records were refused during projection. The article did not deliver the breakdown.
- **LOCAL:** The packet exposed the total and the separate shares and payer roles, but neither share had a verified link to that exact denominator. The article nevertheless put them over the source-correct total. That is correct against the source, not evidence that the binding came through the packet.

Across the Census and a separate USDA case, source-correct full obligations in the articles went from 20 to 23 of 28, while strictly preserved through all stages and correctly realized stayed at **18 of 28**. The cases moved in opposite directions on that strict measure. Grouping B2 may change where a binding survives; it is not a demonstrated general improvement, a new knowledge form, or proof of end-to-end native reconstruction.

For the design distinction, see [Knowledge Molecules and the Composition Model](KNOWLEDGE_MOLECULES_AND_COMPOSITION_MODEL.md) and [Sources, Atomization, and Narrative Assembly](SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md).

<details>
<summary>Optional teaching example: a reservoir, an observation and an explanation</summary>

**Teaching example — invented material, not a real source, experiment, schema, or test result.** The teaching example illustrates the distinctions in the [structural model](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md), [source registry](SOURCE_REGISTRY_AND_TEXT_SPAN_REFERENCES.md), [composition model](KNOWLEDGE_MOLECULES_AND_COMPOSITION_MODEL.md) and [ASTRA-R2 review](research/astra-r2-review.md). Identifiers are pedagogical labels only.

## 1. Begin with the sources, not a supposed fact

Assume these four complete miniature documents with fixed versions, and known relationships between them. The example uses explicit labeled paragraphs as locators; real records use the declared version/selector convention. There is no implicit source beyond the text below.

| Source / version / locus | Exact illustrative text | Known provenance |
|---|---|---|
| S1/v1/¶1 | “On 10 May 2025, the team measured reservoir A's water level as 120 ± 5 cm above benchmark B, using sensor M. The team hypothesizes that recent rainfall contributed to this level.” | Original measurement report and stated hypothesis. |
| S2/v1/¶1 | “According to the team's 10 May report, reservoir A's level was 120 ± 5 cm above benchmark B.” | Explicitly repeats S1; not a new measurement. |
| S3/v1/¶1 | “On 11 May 2025, team N measured reservoir A's water level as 118 ± 4 cm above benchmark B, using gauge G.” | Separate observation activity; shared calibration or other dependence is not established by this text. |
| S1/v2/¶1 | “The 10 May value in our previous report is withdrawn because sensor M's calibration could not be verified. No replacement value is established here.” | Later notice explicitly retracts support for S1/v1's measurement. Does not erase the old document. |

Dates are observation dates unless the source explicitly states otherwise. Publication and capture dates are not supplied. The meaning of ± (confidence interval, instrument bound, etc.) is not supplied. Rainfall amount, rainfall date and a causal effect size are not supplied.

## 2. What SAS, CIN and SPP do

| Source assertion (SAS) | Contextual interpretation (CIN) | Comparable content (SPP, conceptual) |
|---|---|---|
| S1/v1/¶1, first sentence | Team reports one observation e1 on 10 May; target A; relative to B; value 120 cm, uncertainty notation ±5 cm; method M. | `level-observation(e1, A, B, 2025-05-10, 120 cm, ±5 cm, M)` |
| S1/v1/¶1, second sentence | Team holds a hypothesis of contribution by rainfall to e1's level. | `hypothesizes(team, contributes(rainfall, level-of(e1)))` |
| S2/v1/¶1 | Reports the same e1 value as stated by S1, explicitly dependent on S1. It does not claim a new instrument reading. | Comparable value content may match e1; distinct reporting act and origin relationship remain. |
| S3/v1/¶1 | Team N reports e2, a distinct observation on 11 May. | `level-observation(e2, A, B, 2025-05-11, 118 cm, ±4 cm, G)` |
| S1/v2/¶1 | Source author withdraws support for e1's reported value and supplies a calibration reason, no new value. | `withdraws-support(S1/v2, S1/v1/e1-value, reason=calibration-unverified)` |

These are conceptual expressions, not exact live field names. The occurrence of a source report, the proposition it expresses, a measurement activity, and acceptance of the measurement are distinct. Matching normalized value content cannot replace SAS or provenance. The statement of a hypothesis must not become an asserted causal fact. Do not silently interpret ±5 as a specific statistical confidence interval.

## 3. Preserve the bindings, not just the vocabulary

One event-like unit can carry its roles; another representation could use several linked units. Either must preserve the observation date, measured object, benchmark, value, uncertainty and instrument *together* for each observation. If a reader sees all numbers but swaps the two uncertainty values, it will answer with the wrong measurement. The same issue arises if the hypothesis is attached to e2 instead of e1.

| Required question | Answer before withdrawal, based on the stated material |
|---|---|
| What value was reported on 10 May? | 120 ± 5 cm above B, instrument M. |
| What value was reported on 11 May? | 118 ± 4 cm above B, gauge G. |
| How many distinct reported observation activities are described? | Two (e1 and e2), not three. S2 reports e1 again. |
| How many additional independent corroborating origins are certified for the 10 May value? | Zero certified additional origins; one stated measurement origin (S1). S2 adds no independent measurement. |
| Did rainfall cause the reported level? | Not established; a contribution hypothesis was attributed to the team. |
| Is the level definitely falling? | Not established by these two reports alone; uncertainty interpretation, comparability and measurement quality are not sufficiently established. |

Now consider a second invented situation that exchanges the uncertainty assignments while retaining all other values. If an atomizer projects uncertainty as the unordered set {4,5}, it makes the two situations equal at that boundary, yet answers the first two questions differently. This is a concrete determinacy failure. The [formal criterion](research/meaning-preservation.md#astra-r2-determinacy) explains why no decoder confined to that representation can recover both cases correctly.

## 4. Assemble two useful but different outputs

**Question A — What was reported about the water level?** Select e1, e2, their complete measurement bindings, and the source-lineage relation. A pre-withdrawal example narrative: “On 10 May the team reported 120 ± 5 cm above B using M [S1/v1/¶1]. On 11 May team N reported 118 ± 4 cm above B using G [S3/v1/¶1]. A second document repeated the first report [S2/v1/¶1].” This is a report of the source claims, not validation of either instrument.

**Question B — What explanation was proposed?** Select the hypothesis, its holder, its target e1 and status, and enough measurement context to understand it. An example narrative: “The team hypothesized that recent rainfall contributed to the level measured on 10 May [S1/v1/¶1]. The supplied material does not establish the causal contribution.” It need not include the unrelated e2 measurement. An output policy may require more context for other audiences.

Both answers can use overlapping knowledge. A molecule can make those selections and dependencies inspectable; a dynamic query with the same obligations is another possible implementation. A thematic cluster containing rainfall and the reservoir alone does not supply the causal relation. Neither narrative is an independent evidence origin.

## 5. What changes after a withdrawal?

Use a new current slice including S1/v2. For this example, the declared eligibility policy withdraws the 10 May value from current accepted-value candidates and prevents a dependent repeat from restoring it. The 11 May report remains available, subject to its own assessment. The example makes no claim that any value was independently verified before withdrawal.

| Question | Correct answer after withdrawal |
|---|---|
| What did S1/v1 originally report? | 120 ± 5 cm above B, still historically attributable. |
| Does S1/v1 still supply active support for that value under the declared policy? | No; S1/v2 withdraws it. |
| Does S2 independently establish the withdrawn value? | No; it repeats S1. |
| Did the measurement activity cease to have happened? | Not implied by the withdrawal. |
| Is there a verified replacement value for 10 May? | Not established by the material. The 11 May value is not a replacement for another date. |

A historical output can be reproduced from its pinned earlier slice and policy. A current output must include the withdrawal and avoid presenting the value as an eligible current result. The report of the historical hypothesis is not itself withdrawn by the specified notice; its factual warrant must not be inferred from the old value. This distinguishes history of understanding from changes in the active knowledge view. A stored composition depending on the value must be reconsidered; a stored search for all eligible measurements also needs to notice future newly qualifying records.

## 6. Check the first boundary at which knowledge was lost

| Check | What it can establish | What it cannot establish alone |
|---|---|---|
| Exact source locator | The source text is reachable and matches the stated version. | Correct interpretation or world truth. |
| Source-to-CIN/SPP | The interpreted claim is licensed by the actual source and retains its roles. | That a consumer can read all of it. |
| Representation-to-consumer | Typed roles, addresses and joint conditions are recoverable from what is actually delivered. | That extraction from the source was correct. |
| Consumer-to-output | The selected obligations are accurately expressed or appropriately withheld. | Independent confirmation of the original claims. |
| Current/history policy | Withdrawal, revision and historical reconstruction follow the declared policy. | Universal truth of every retained statement. |

If a generated article says “120 ± 4 cm”, locate the first stage containing that wrong pairing. If the pairing is already wrong in the input, perfect transfer is still a source-relative failure. If the input contains the correct pairing and the article changes it, it is a realization failure. If the intended role is not exposed to the consumer, mark the availability boundary separately. An absent input item guessed correctly in prose is not proof of successful reconstruction.

**Try a counterexample:** replace the explicit S2 dependence with an unknown relationship, or make the date an uncertain alternative. The correct answer may become UNKNOWN rather than zero, false, or a confident date. This is not a failure of a truthful reader. [Follow-up research and test design](research/astra-r2-followup-tests.md).

</details>
