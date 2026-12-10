# A worked Noopedia example: who contributed to public pensions?

**Reading scope:** these teaching and historical examples illustrate [extraction and reconstruction of knowledge](PROJECT_DESCRIPTION_AND_PHILOSOPHY.md#knowledge-not-text), not the conversion of every meaningful source sentence into an atom. Fictional teaching fixtures are controlled examples, not evidence that literary narration must be atomized. The actual historical traces remain unchanged.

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

**Additional current teaching/research example (separate study, 9 December 2026).** The [water and units review](research/atomic-input-and-unit-objects-review-2026-12-09.md) includes complete worked structured attributes and BIPM examples. An object for pure water contains temperature knowledge with addressable components; `unit: "celsius"` refers to an object whose classification is `TECH / measurement_unit` under the project decision. Names and definitions are atoms. The same object knowledge can support localized articles and a derived UNITS selector. The new studies do not alter the Census examples or their scores.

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

<a id="actual-exp26-ext"></a>

## 5. Transfer the distinction — Darwin, CC0 and Triton

These are explanatory summaries of [EXP‑26‑EXT](RESEARCH_TESTS_AND_RESULTS.md#am002-exp26-ext), not primary passages, published study packets or new test results.

- **Darwin, *On the Origin of Species* (1859), Introduction — possible conclusion, not an asserted proof.** A named dependent expression combines the negation of independent creation with descent from other species. The quantifier binds the same species role in **both** operands; it is not negation of a universal claim. That expression is the content a naturalist might conclude, and also the target of Darwin's criticism that the conclusion alone is insufficient. A card can show this scope without executing the quantifier. In the later free article, the possible, very limited concession was retained, but Darwin's commitment to explain it later was already weakened in the packet. This is a source loss, not a clean writing-only loss.
- **Creative Commons, CC0 1.0, §§2–3 — two different invalidity conditions.** One shared trigger concerns partial invalidity or ineffectiveness of the **waiver**. It supports both preserving the waiver as far as law permits and a fallback grant limited to the affected extent and persons. The fallback license's effective-date anchor is application of CC0, not adjudication. A separate trigger concerns a part of the **license** and has different consequences: the remainder survives and the stated forbearance is limited by the instrument's purpose. A card exposes the separate triggers and the shared dependence; the later free article preserved them on the reviewed groups. A more explicit exercise-of-rights role would help legal reading. The model is recording the instrument, not applying law.
- **Bland, Martin and Patthoff, Triton image processing (2024, DOI `10.3847/PSJ/ad33ca`) — the visited object, its description and measurements are different roles.** The visited target is Triton, not a statement classifying it. An early graph passed projection with the description in the target role; controlled rendering reproduced the mistake. Separate the nominal target from the description link without inventing a form or equating labels. The final packet also binds positional RMS uncertainties of **0.50, 0.52 and 0.51 pixels** to latitude, longitude and radius respectively; signed extrema belong to the separate residual measure. The free article retained those roles but weakened reported surface-position errors of up to **200 km** into possible errors. That is a loss against both the source and the actual packet, despite preserving the number.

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

<!-- BEGIN WORKSPACE-ONLY NOTES -->
<details>
<summary>Workspace-only experiment history and exact evidence pointers (omit from public edition)</summary>

- **Census source and rights:** captured tip sheet (internal), exact selected text (internal), R013/version and locators (internal), Census citation policy capture (internal), 17 USC §105 capture (internal). Source version ID `c54af2c6238704dd3a1346fa15876c170d9e33a89cc1f8e66a53d9411d1e074e`; selected UTF-8 SHA-256 `23ba2fd3a278cba2040ea2d22c6fe50963cebebf42282cdfdf3e77aefddd27e5`. R013 is `[1096,1298)` in that selection, not in the live HTML. The public text above uses a paraphrase apart from the short literal identifying the note and version metadata.
- **EXP‑26:** report (internal), DIRECT role packet (internal), RESOLVED role packet (internal), DIRECT article (internal), RESOLVED article (internal).
- **EXP‑27:** report (internal), y3 graph (internal), y3 fragment (internal), assembled LOCAL article (internal), assembly ledger (internal).
- **EXP‑28:** report (internal), obligation trace (internal), GLOBAL packet (internal), LOCAL packet (internal), GLOBAL article (internal), LOCAL article (internal).

In the separate USDA case, Z03 and Z08 were present in both raw B2 outputs, refused as carriers in GLOBAL, preserved by LOCAL typed roles and read into C. They do not identify a new atom primitive. For the earlier end-to-end trace, see [Phobos, EXP‑12‑R2 AUTO vs separate REF and EXP‑13 withdrawal](#actual-phobos-trace).

## EXP‑27: one investigation, several narrative roles

`EXEC27/paths/X.json` (internal): `whole__accident_investigation` is owned by x1 and reused under exact references in x2–x4, with the accident endpoint. The call's origin, findings context, six-recommendation issuance and final report/docket referents are distinct roles, not duplicate edges. `x2` (internal) keeps the joint effects (including the second supervisor) and the qualified retrospective together. `x3` (internal) says issuance came “following” the investigation, losing the explicit result relation even though its exact endpoint remained in the input. The stitched article (internal) repeats the case background but does not restore that relation. The ledger (internal) confirms byte retention; P1/P2 (internal) assess meaning and discourse independently of bytes. No new atom primitive is implied.

## EXP‑26: two presentations, the same denominator

Authored Census packet (internal): both `whole__employee_contribution_share` and `whole__government_contribution_share` bind `content.arguments.whole.ref` to `whole__contribution_total`. Distinct contributors, a separate `on_behalf_of: employees` role, values 24.2% and 75.8%, common $305.79 billion and observation year 2024. The numerator facts do not share an identity merely because they occur together. The REF representation uses one identified denominator record with scoped source provenance.

RESOLVED (internal) presents `/items/13/content/arguments/whole/endpoint` and `/items/14/content/arguments/whole/endpoint` with the **same target identity and digest**; `/items/10` supplies the exact denominator value and scope. No new monetary value or relation is derived. The literal `(Updated 7.6.26)` points to the specific breakdown, not a calendar interpretation or update of reported values. Separate source review (internal) warrants that local reading; arithmetic consistency of reported figures is another question. Both DIRECT article (internal) and RESOLVED article (internal) correctly combine the contributor roles, period and common whole. The distinction is observable in neighboring Y13: DIRECT keeps `Updated 7.6.26`; RESOLVED expands it to `July 6, 2026` without warrant. An explicitly resolved endpoint enables reading the link but does not secure faithful prose. See separate P1/P2 and trace (internal).

<a id="actual-exp25"></a>

### EXP‑25: two shares really do address a single denominator

Retained Census B1 (internal) `u14/u15` preserve the 24.2%/75.8% shares of the 2024 total. New PRESERVE raw (internal) → two records `contrib_emp_2024`/`contrib_gov_2024` refer from `content.arguments.whole.ref` to one `contrib_total_2024` ($305.79 billion). Graph (internal) → both ATOM ports point to `whole__contrib_total_2024` in the actual packet (internal). All three have exact locus `R013`. Article (internal): “This total was composed of government contributions made on behalf of employees, which accounted for 75.8% of the total, and employee contributions, which made up the remaining 24.2%.” In PRESERVE `on behalf of employees` remains part of the contributor label, not a separate role. BASE (internal) also gives correct numbers and source-true prose (internal), but lacks shared explicit references to `a16`; this is not the same as a carried relation. The complete chain and Y11 refusal contrast (internal) are separate from the old lead probe (internal).

<a id="actual-exp24"></a>

### EXP‑24: NOAA analysis distinguishes two roles but loses some qualifiers

Same NOAA section (internal) → 11 ranges (internal) → actual B1 (internal) → B2 (internal). B1 `u2` and `u3–u6` describe the forecast explanation and four factors; B2 `whole__a2` points to the forecast, `whole__a8` uses the same four separate roles for the tendency toward storm formation. These are two relations, not one causal arrow. `u5` → `whole__a5` preserves specifically the forecast *weak wind shear* (H05); it is not identical to *weaker winds* associated with storm development (H12). But `u3` says *continued ENSO-neutral*, while `whole__a3` loses *continued*. The presence of two resolvable relations therefore does not recover the complete combined meaning (H02/H08). `u17/u19` have references in lineage (internal), but the corresponding B2 `a17/a19` did not reach the packet (`PROSE_CARRIER`).

The actual B packet (internal) and new B article (internal) do not carry B1; they are compared with A (internal) against the complete obligation map (internal). See [actual interfaces](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#exp24-decomposition). Do not insert the source quotation into the packet or regard formal ID matching as preservation of meaning.

<a id="actual-exp23"></a>

### EXP‑23: two addressable transitions, one probabilistic interpretation

Same 2024/H166 notice (internal) → 43 ranges, 4 parts (internal) → A1PRE union (internal), where `p01__unrest_interpretation` distinguishes the indication from two observations and the likelihood of magma movement, while `p02__alert_level_change` and `p02__aviation_code_change` retain distinct roles for each transition. Retained B (internal) → `link__alert_change_reason` / `link__aviation_change_reason` in the actual C packet (internal) with separate exact target digests. R005/R015 are not joined into one quotation. Formal accessibility of the relation neither makes the intermediate “likely magma” an observed event nor proves that `Accordingly` refers exclusively to this interpretation.

The new A1 article (internal) is compared with new A0 (internal) against one key and all stages (internal), not by size or number of relations. H/E added no new records during B; partitioning, link and prose are different measurements. E A0 remained readable only by manual raw inspection; its C was not called.

<a id="actual-exp22"></a>

### Kīlauea: trace of the complete EXP‑22 bulletin

Original 2024/H166 notice (internal) → `run22.returned` raw Qwen (20 atom proposals (internal)) or 49 authored REF atoms (internal) → `project22.project` typed/link graph AUTO (internal) / REF (internal) → AUTO packet (internal) / REF (internal) → new AUTO article (internal) / REF (internal). Packets do not contain the original prose.

Summit signals around 12:00 HST are present in `unrest_onset` but lost before C (`NO_EXACT_LOCUS`); they must not be replaced by the retained further increase after 17:00. In REF `r10` is addressed from `r11` as warrant, and the interpretation of likely magma movement is a dependent EVENT. `r19` links significant activity change to a new publication through `antecedent`/`consequent`: the REF article preserves the condition without asserting two events that occurred. In raw AUTO `monitoring_protocol` consists of two strings, retained but without ports, so the rule is not presented. The complete visual V trace (internal) and per-obligation map (internal) show both retained knowledge and losses; this is neither a native run nor a conclusion about current volcanic status.

<a id="actual-exp21"></a>

### DART in EXP‑21: two routes from one packet to text

Comparison of eight pairs (internal): each request contains the same packet/standing; PLAN adds only an explicit index. Under R08 mask the two records `32 ±2 мин` (32 ±2 min) and role `33 мин — пересмотр после дополнительных наблюдений` (33 min — revision after further observations) remain. In PLAN N2 `t6426ad00` described that role but asserted an unavailable exact predecessor with the final 32→33 arrow; DIRECT `t425d820b` turned the same semantic boundary into an explicit revision of that 32. P1 agrees with the original NASA clarification; P2 finds no warrant for that relation in the mask. BASE permits it, not a physical step. The separate R12 physical sequence `11.377±0.004 h` / `34±15 s` over several weeks / `11.3674±0.0004 h` does not issue the sign from K06, as DIRECT `te315c8dd` added. Matching nominal values does not unlock R05 or establish independence. All texts, explanations and first loss are in EXP‑21 (internal), with the prior composition diagram (internal).

<a id="actual-exp20"></a>

## EXP‑20 · from domain roles to an accessible relation, not merely text

**Domain candidate.** `ORBITS` in track A (internal) distinguishes directed `orbiter`/`orbited_body` and its own before-impact warrant. Head noun or literal notation does not establish canonical identity, inverse, period attachment or V-edge. In Yosemite as-cited authored ALL/ANY both staged roots are linked by an actual local `condition_link` and their own goal; this is a rule, not an occupancy fact. The natural passage does not receive this authored edge.

**Addressable condition.** In track B (internal), retained Phobos EXP18 `pq4h9s/a3` provides LAB `IF → antecedent[1]` with rate ref and `consequent[1] → OR → operand[1,2]`. Only crash has the 50-million-year horizon; ring does not receive it; removing one required operand makes the expression incomplete but does not remove an independent candidate. Textual OR EXP19 and separate authored AND as forecast EVENT receive no new raw ports, only separately labeled reviewed readings.

**Selection for text.** In C (internal), under the neutral question, `revised_reported_shortening` and 33 min may be retained, but the directed assertion “this 32-minute estimate was revised” requires R08 and proof. No new text generation was run. D (internal) computes exactly 34.56 **s** from R12 nominal values; this is not a replacement for `34 ± 15 s` or an inference about uncertainty. [Diagrams and limits](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#exp20-typed-contracts).

<a id="actual-exp19"></a>

## EXP‑19 · documentary reading of a condition and DART negative control

**Track B, Yosemite.** Historical A18 `mb9f5a/a3` and `gr2v6k/a3` retain distinct ALL / AT LEAST ONE conditions, goal and `NORMATIVE_RULE`. The separate linked readout (internal) is recovered from exact `condition_link` in AM001 BLOB and pin-bound fields. Change or loss of scope/role → refusal, not an inference that campsites are occupied. No independent positive assertions were obtained from the partial packet. 31 first boundaries (internal). New A19 `ud7x3q/a3` is also readable as ALL, but **was not** an input to this chain.

**Track C, DART.** Pair rx71/rv33 (internal) retains 32±2/33 and R12; in the second packet lineage (internal) records the absence of R08. The new statement of a completed revision is true according to the source but is not entailed by the packet. The same refusal class applies to transfer to a broader question: missing purpose warrant cannot be replaced with a familiar answer; qualification must appear in the text. [Three tracks and limits](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#exp19-handovers).

<a id="actual-exp18"></a>

## EXP‑18 · reuse of part of Apollo 16 and two DART text assemblers

**B. Shared branch with verifiable warrant.** Diagram (internal) · observations (internal). In the second actual dossier `EXP09/REF/N1`, Q1 asks about reported orbit insertion and engine burn duration `374.9 s`; Q2 asks about insertion and the first stated orbit size `170.3 n mi`. Branch `INSERTS_INTO` in both follows `ISSUED_STATEMENT → content[1] → AND/EXPRESSION_ONLY → ordered operand(ENGINE_FIRING, LUNAR_ORBIT)` and requires a separate episode address and exact proof locators. Duration and size are not interchangeable. On Q2 both warm tracks recheck selector population, typed edges, scope/standing, exact hashes and SPP→SUP→CIN→CIN_ASS→SAS anchor for the shared branch; discard the previous duration and select the missing size. Node selections `7→2` in both, proof checks remain, hashing increases. Identical packets do not establish a speed advantage.

**B. Counterexample to transfer by ID.** In a separate offline view `SUP:EXP08:N1:E_LINK_1` is unavailable at the same ID: `SUPPORT_OFFLINE_UNAVAILABLE`, both questions lose `INSERTS_INTO` but retain their values. If exact basis changes without an ID change — `EXACT_SOURCE_LOCUS_BASIS`. In the late frame diagnosis (internal) the branch is actually extracted from embedded `whole`, not the sidecar; substituted cached result is rejected for both typed and whole. This is neither live standing nor a change in Apollo truth.

**C. One packet, two assemblers.** Diagram (internal): template Q1 (internal) and new J58 (internal) are obtained from the same packet SHA `e312e9b9…`. Qwen additionally receives the question and declared status, not original windows or template sentences. The text preserved R08 directions, R12 time series and main numbers, but `ORIGIN:rc1:D03-K02` as reuse license was lost **in prose**: nominal agreement does not negate the attested shared reporting family. P1 (internal) compares words with D01/D02/D03, P2 (internal) with the actual packet; presence of `ORIGIN` in the reference list does not repair negation in the body. R05‑mask timeout and three unsent requests are not semantic errors. Q2 transfer was not observed for this model.

<a id="actual-dart-exp17"></a>

## Actual DART molecule: the boundary changes with question and warrant

Q1/Q2/mask graph (internal) · [interfaces](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#exp17-handovers) · main output (internal). Archived `head 3b21d5bc…`, outside stock PG; local `BASE 393a342219…`.

1. **Q1, early estimate → refined estimate:** `SPP:rc1:R08` links early role `D03-K02` (32±2 min) and refined `D03-K03` (33 min). `SUP:rc1:R08 → CIN:rc1:R08` with `ASS:rc1:D03:245-434` and `ASS:rc1:D03:435-487`, `VER:rc1-window:D03`, window SHA `281e82f3…`; CP `[241,426)` and `[427,479)`, UTF‑8 `[245,434)` and `[435,487)`. Separate `ORIGIN:rc1:D03-K02` is directed to D01-K04 as the same **reporting episode**, not an independent measurement. R12 from D02 provides another axis: `initial→additional→settled`. In the Q1 text (internal), refinement does not become a contradiction or physical phase.
2. **Q1 boundary:** 8 addresses/10 locators, thematically close D01-K09 outside Q1/Q2; missing goal operator is not reconstructed. Q1 map (internal) links each assertion to exact kind/role, atoms, relations, SAS anchors and version. Full typed B0 gives the same boundary and warrant — no advantage created by weakening the query.
3. **Changing the task to Q2:** the same 8 SPP remain, 7 more are required for two additional family pairs and cited R16 line. `B2` and `B0‑M` both yield `PARTIAL_AT_NEW_PURPOSE`; full Q2 requires fresh selection. In the partial text (internal) the incompleteness warning is not embedded, only in external status. Full new Q2 (internal) presents new evidence; Thomas is not the primary source of this assembly.
4. **One group warrant is lost:** in `R05_MASK de47695377…` three ORIGIN decisions are unavailable. Q2 in the copy (internal) still contains 15 SPP, but instead of three proven dependencies there are three nominal matches of unknown dependence. Independent R08/R12/R16 remain. The old snapshot refuses current use (`STALE_OFFLINE_VIEW`), permits audit-only; this is not native withdrawal. If R08 is independently removed, both numbers remain, but the revision statement disappears (internal).

<a id="actual-scope-exp16"></a>

## Verified EXP‑16 trace · assertion act and its content

[Diagram and interfaces](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#exp16-handovers) · native output (internal) · actual C stops (internal).

1. **Exact input bytes, constructive control (not model-generated).** `DIRECT_ASSERTED` in S_cases (internal): `North Agency stated that the gate was open.`; `S01` CP/UTF‑8 `[0,43)`, SHA `9266de4e…`; `S03` `[25,42)`, SHA `a114028e…`, literal `the gate was open`. Version `VER:EXP16:DIRECT_ASSERTED`, representation `REP:EXP16:DIRECT_ASSERTED`. Act `A1` ROOT/POS/ASSERTED; `E1` EMBEDDED/POS/ASSERTED. `LC1=CONTENT(A1,E1)` and `LS1=SPEAKER(A1,P1)` are both ROOT (like A1), but E1 remains EMBEDDED. Changing relation scope to EMBEDDED would cause refusal **before** semantic verification.
2. **Isolated warrant and native.** Exact `SCOPED-WORKER/1` hash `c2527511…`; recomputed source witnesses, not KEY or echoed strings. `SPP:EXP16:DIRECT_ASSERTED:E1 → SUP:EXP16:DIRECT_ASSERTED:E1 → CIN:EXP16:DIRECT_ASSERTED:E1 → CINASS:EXP16:DIRECT_ASSERTED:E1:1 → ASS:EXP16:DIRECT_ASSERTED:E1:1` points to S03, `EXPRESSION_ONLY`, not a world fact. A separate RELATION SPP for `LC1`; typed `SPEECH.content` position 1 resolves to E1, SPEAKER is proven by separate LS1 with addressed mention, not stock `speaker` port. Read head `1/0cecd04c…`, native read `780764e3…`, `FULL_DOCUMENTARY`.
3. **Withdrawal/history.** In the separate arm `SPP:EXP16:DIRECT_ASSERTED:LC1` (`SUP:EXP16:DIRECT_ASSERTED:LC1`) WITHHELD. A1/E1/LS1 remain readable, but `position 1` refuses `TARGET_WITHHELD`, full current answer withdrawn. The previous chain is `HISTORICAL_ONLY` only; old read capability is unsuitable for reuse. Retained SAS anchors do not restore the relation. A1 and E1 withdrawal tests are separate.
4. **Actual W3, two distinct generations of evidence.** Repeated isolated approval of historical EXP‑15 A/B S04 raises one bare W3 act `A4` to `CURRENT_ACT_ONLY` without attributing speaker/content. **New** W3 NOAA A/S0 (not the same document) provides `A1 SUPPORTED` and `NO_NAME_IN_DECLARED_BASIS` for a speaker candidate; E1 modality is coarsened. C stops at source closure; no PG runs or native issue for these six windows. See separate evaluation (internal) and the unchanged historical trace below.

<a id="actual-fomc-exp15"></a>

## Actual stopped EXP‑15 trace · FOMC report

1. W3 is the exact fragment (internal) of the FOMC minutes of July 30–31, 2024, page version 2024‑08‑21. `S04` in the captured textual representation: CP `[22814,22962)`, UTF‑8 `[22838,22986)`, SHA `f8b22e6a594b8dc2d21fa6b9857546bad3f3fd315a76b4d7a4d379f00643484e`. “Several participants said that their District contacts reported …”: the direct publisher identity FOMC does not identify those speakers.
2. A and C1→C2 preserve different original requests/responses and verifiable nodes, but the same subcase. `A4` (`ISSUED_STATEMENT`, ROOT, POS, ASSERTED, S04) is admitted in the narrow class **as a described act**. This is not a categorical fact about hiring. In the exact operational output (internal) `A/W3` `E4` has `PARTIAL / SURFACE_WITHOUT_SCOPED_WARRANT`, and `L8` to it is `FALSIFIED / EXPLICIT_ROLE_SCOPE_MISMATCH`. Strict ref does not make the relation true; duration and role are not filled from the closed key.
3. The isolated worker fixed output SHA; the evaluator opened assessment inputs later. Native normalization, current issue, composition and answer for this AUTO **were not issued**. The [diagram](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#exp15-handovers) shows the operational stop, not a nonexistent successful route. A/P withdrawal on authored B07 was a separate actual PG test (internal), not a continuation of W3.

<a id="actual-phobos-trace"></a>

## Actual end-to-end example: NASA on Phobos

**System entry:** [architecture and protocol](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#architecture-start) · file map (internal) · EXP‑13 experiment (internal). Two distinct tracks follow: **R2 C2/F AUTO stopped at wire.** REF is an independently authored packet from the same source, not a repair of AUTO. PG operations took place in disposable DEV, not production.

### 1–4 · Exact bytes and actual request

1. [NASA Science, Phobos](https://science.nasa.gov/mars/moons/phobos/): “It orbits Mars three times a day” (S02); “It's nearing Mars at a rate of six feet (1.8 meters) every hundred years” (S05); S08 separately: “It may be a captured asteroid, but some scientists show evidence that contradicts this theory.” The last sentence does not assert an origin class; the collision prediction later in S05 is not an observation of current rate. Complete retained cut (internal); manifest F (internal); primary gateway bytes `sources/gateway/F.json` inside the exact EXP‑12 ZIP. This is a captured UTF‑8 rendered representation, not original HTML. `representation_sha256=bbeacc934a8e8caa7f4384c7d51ec290e83918a1c6d1d843de55896762b477bc`, `fragment_sha256=196404a7a453ef8c98ba1b5cadafe4bdef87f0baaa36c553059c501de7239a90`.
2. Window F in the full representation `CP[6088,8283)`, `UTF‑8[6135,8330)`. CORPUS F (internal), `corpus12.build`: within the cut S02 `[107,239)` with digest `2e5254a9a60c46c92457fff0c9f037a3ec4ec745b38fd0f4d2e3628cd3640d87`, S05 `[382,553)` `ffc4457a22c8b6c9adb3610939c3c1d130083fcf9b83d2d5bf22e9d16ca43f44`, S08 `[2101,2195)` `1be47da0755f7057096b49b67a64f7b03612a9025db23c1c1a1ce022f814394d` (CP and bytes coincide within the cut; offsets differ outside it). `anchors.view` and `EpisodeRead.source_range` verify the SAS link to the exact version, not the current web.
3. Actual C1/F request (internal) `fbe87aabf2b4b3dbce5dceb97d4c17ed9a7c37bba55fcf6bf77f4ec8f33cc611`; actual C2/F request (internal) `8be17225202667a3e17203cc02f10c8e7f9ccf71fa3ec0d0f311e288809e95cf`. `transport_r2._dispatch` → archived generator/checks; only source, task, vocab + C1 checked inventory; no golden key, SAS anchors, PostgreSQL data or other responses supplied. In EXP‑13 `P0S0/F` repeats the request bytes; this is a new POST, not reuse of an old answer.
4. C1/F original (internal) `7751ec2e49c30be3424db64cf9d25a69d026d6e4bca8541508e732f7372a866b` and C2/F original (internal) `59962094eb1cc1f1b01fa7e473746f7dd6ab731d7cb20c9982ebb3647745ae99`. C1/F FROZEN (internal) inventory `a1dbf9a0845abeccdd7a9fea4713356844bcc8f9dc757df2dfdd0fafa0a86253` was written before C2. Intent/receipt accompany both originals; R2 CUSTODY (internal) gives exact timestamps, usage and fingerprint. HTTP200 and parse OK do not license rows.

### 5–8 · Separate raw and derived; first actual loss

5. C1/F exact objects — `OBJ_PHOBOS/PHOBOS/MOON`, `OBJ_MARS/MARS/PLANET`, `OBJ_CAPTURED_ASTEROID/CAPTURED_ASTEROID/ORIGIN_CLASS`. They differ by object occurrence + kind, not automatic membership or asserted event.
6. R2 C2/F `F01` outer `OBJ_PHOBOS` → raw `target_ref:OBJ_MARS` encodes ORBITS intent; `F02` number 3 rev/day, `F03` 1.8 m/century, `F04` raw qualified POSSIBLE/S08. All payloads marked `variant`; all lack required `attribution`. Additionally `F01/F04` use internal `target_ref` instead of `target`. None of the four was admitted. Do not treat plausible-looking text as structure or substitute “NASA” solely from a heading.
7. `wire12.adapt(entry, raw, 'C2', locked=...)` → `ROW_SCHEMA_REFUSED` before semantic comparison: R2 AUDIT, C/F (internal) and boundaries (internal). `NATIVE_NOT_RUN_NO_ADMISSIBLE_ROW` for AUTO. The model row had no normalized or admitted counterpart. EXP‑13 lead reconstruction (internal) changes only diagnostic copies and **does not replace this AUTO**.
8. Switch to separate REF track: R2 PACKETS, F/REF (internal), `score12.authored/resolve/packet`, frozen `normalize11.compare_claims`. `R2` here is **the local ID of the PHOBOS object** (not the experiment name), `R1=MARS`; `L1` directed `R2→R1`; `F1` 3 rev/day + `OBSERVED_ORBIT_RATE`, `F2` 1.8 m/century + `CURRENT_APPROACH_RATE`. Joint bases S02/S05 respectively. Exact derived normalization pins `F1=e216b19d5f61342212d6a8ea2caed5d947444fde52fb02752a7a9197eeeac491`, `F2=a8c1fee68df3088eaa83d028fed2df5db54d8e848a0b1d9587d76a06a36b1f82`; underlying packet raw `5ed6f5a7d21304c2815abc8bd13ba0c7c641ad14166a88298373459dec691819`, view `45f3540153b39be471caa3ad1d561016ad5079fdd4a8746eb182649d136ffd7e`. F1 depends on L1 at precisely the same occurrence; F2 is independent. Normalization is comparison, not source evidence.

### AUTO continuation: EXP‑13 actually reached PG

Same source/C1, but actual new P1S0/F request (internal) `a4b4c92644efbab53085d9348a64d8f935f67e60900519f394e3d590b63b7570`, original (internal) `568a260144f3d134ffd3e54d0966b9c860a5c25194745b36035ca48383da212d`. `FACT_ORBIT_REL`, `FACT_ORBIT_COUNT`, `FACT_APPROACH_DIST` now survive row, address, and frozen documentary checks. `FACT_ORIGIN_CLASS` separately `POSSIBLE`, not issued. PACKETS_P1S0, F/C (internal): raw `fab26931601619011b9f7f2a1eb20a35ee2c5e647951a8f9031bc6529cb23322`, derived view `14721823923f9bfd0346218c1b2bb50fd031114f3d2be381ee35b8c0d6212594`; link normalization view `a73ba8466ef82377824254b32d1065ef45a1902955134dd65685cb83bf1a6801`. This is **not** a full native response: frozen A, F (internal), EXP‑11 `dev11.row_origin` gates raw relation `precision=NA`, original is `AS_WRITTEN`. `RAW_LINK_SIGN_MODE_ATTRIBUTION_OR_PRECISION_CHANGED` then `REQUIRED_NATIVE_RELATION_UNAVAILABLE` for orbit count. Actual `PARTIAL_DOCUMENTARY`, 1.8 m/century with `ASS:EXP08:F:2:1` in this AUTO fixture (different local row IDs than REF). P1S1/F repeats the two downstream losses. No recode or A-on-B repair. See boundary ledger (internal).

### 9–14 · Actual record, proof, response and REF reuse

9. NATIVE_R2, F/REF (internal), `dev12_projection.stage` → `Frozen.lane('lifecycle')` → `dev_runtime.EpisodeRead` (from exact frozen archives). S3 commit/verify in disposable PG; `DOC:EXP08-F`, `VER:EXP08-F`, `REP:EXP08-F`; scoped input authority seq `1`, snapshot digest `6c3e1dfd52b4da78d601d5d9723e545ef9f98d6037671c9bb9dbfdd1c116a6c0`. Native Phobos address `ATOM(object_id=1258, local_atom_id=2, record_sha256=4880add5f8154c827054f81537e1a03bd56f48ec84cfdf25a07b1d12472923d2)`.
10. `role_path`: `content` from `SPP:EXP08:F:6` via `SUP:EXP08:F:6`, `CIN:EXP08:F:6`, `CIN:EXP08:F:6:1`, `ASS:EXP08:F:6:1` reaches `SPP:EXP08:F:E_LINK_1` (`AND`, `EXPRESSION_ONLY`); `operand[1]=SPP:EXP08:F:2` and `[2]=SPP:EXP08:F:1`. `result_of` gives exact scalar occurrence, not any other moon with 3. View scope and frontier are checked at the same authority; ordered AND alone does not assert ORBITS. Relation is licensed by actual S02 evidence and role policy.
11. `EpisodeRead.compose` joins role rules, proof/witness minima, and same-subject dependency. `compose` may withhold a role while retaining independently supported values. This differs from verification of bytes and from comparison of mode/sign.
12. Frozen `F/REF` `FULL_DOCUMENTARY` (English translation of the original Russian output): “In the specified NASA text, Phobos orbits Mars three times a day and approaches it by 1.8 m per century.” No statement that disputed origin is established. This is documentary read under pinned policy, not world truth or public release.
13. Exact answer proofs on `ASS:EXP08:F:4:1` from S02 for orbit count, `ASS:EXP08:F:5:1` from S05 for approach distance; `ASS:EXP08:F:6:1` anchors the relation, ordered operands independently checked. See `query.{facet_paths,relation_paths,answer}` and `proof_checks` in F/REF.
14. `EpisodeRead.materialize/reuse`, R2 F REF `receipt.materialized.trusted_digest=fee748f8b2f555d5a876396b1823437f9e5d8fa7c4671696554376eaf9c5e8cd`. Exact subject, E/type/norm/witness/profile/registry/current pins plus externally pinned body; 5 primary role reads → 0 on checked reuse, **not latency**. Trust pins from caller, not from receipt itself.

### 15 · What happened after actual withdrawal

EXP‑13 native B (internal), primary record (internal): separate repetition of F on experimental profile and actual scratch withdrawal of ORBITS license (not editing NASA). `SPP:EXP08:F:6` / `ASS:EXP08:F:6:1`, head seq 1→2. Relational proof unavailable → `REQUIRED_CURRENT_EXACT_LINK_NOT_AVAILABLE_FOR_OCCURRENCE` for `ORBIT_COUNT_PER_DAY`; independent 1.8 m/century remains with the same `SPP:EXP08:F:5` / `ASS:EXP08:F:5:1`. Old head — `STALE_SNAPSHOT`, old seal under current head — `STALE_OR_FOREIGN_AUTHORITY`; new `PARTIAL_DOCUMENTARY` demonstrates current separation of roles, not redefinition of original text. R2 statuses unchanged; do not join R2 AUTO with EXP‑13 REF into an imagined successful chain. Artifact verification and differences between ordinary replay and a new experiment (internal).

<a id="actual-phobos-exp14"></a>

### 16 · EXP‑14: same AUTO, different verified operation

Comparison performed in PostgreSQL 16.15, without new C1/C2. Same exact P1S0/F request, original and C1 (internal); raw `FACT_ORBIT_REL` still contains `AS_WRITTEN`. `FROZEN` and `EXTENDED_ONLY` issued only 1.8; `LICENSED` and `BOTH` issued `FULL_DOCUMENTARY`. This is a new read of prior evidence, not correction of a prior result. Table of all boundaries (internal).

1. `proof14.issue`/`verify` (internal) confirm exact directed nonnumeric row, `ASSERTED/POS/NASA`, `ORBIT_RELATION`, CP/UTF‑8 and S02. Primary proof `e9152b818b20c1d7c695aac93d1104554010eaf096e97a3a6f595b7afddf92f1`; it is not equivalent to comparison `VALUE_READ` and does not replace exact raw. Only the precision value for the second adapter check is `NA`; other guards unchanged. C2 original payload and witness are not borrowed from REF.
2. Exact native C record (internal), `cells.P1S0.BOTH["C/F"]`: ORBITS by actual ordered content/operands; `result_of` of both values points to **one** Phobos `ATOM(1257, 2, 3f63d40521599deb3b6739bc42ddb5a55c8dd9b791107f7e1b5b7acf592e0bc5)`. 3 rev/day — `ASS:EXP08:F:4:1` (S02; depends_on exact `FACT_ORBIT_REL`), 1.8 m/century — `ASS:EXP08:F:5:1` (S05; independently licensed). Native local numbers differ from the frozen AUTO's shorter inventory; original occurrence/witness match, no claim that generated SAS anchors are identical across profiles with different inventories. Origin S08 was not issued.
3. Current `BOTH` head `1/3311252a…`, receipt `58ee92d67cb2a9174ae297896e2efcb4c61b736c39651c22101bdc049688bc60`. Actual withdrawal `SPP:EXP08:F:6` / `SUP:EXP08:F:6` advances to `2/64fd4c79…`. Old head — `STALE_SNAPSHOT`, old receipt under new head — `STALE_OR_FOREIGN_AUTHORITY`. Fresh exact read — partial, only 1.8 with the same ASS:EXP08:F:5:1 and native target/`result_of`. New receipt `527d78b9e3c0b7fd2228390c6af1a93653a2a1b39b7cda5fc7b64deab2780693` reverified. A receipt without proof, even recomputed, and the old uncovered frozen receipt are not accepted in the licensed profile. This is documentary accessibility and invalidation under current authority, not publication or a latency result.

See C: four profiles and separate REF (internal) and [operational route](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#exp14-handovers).

</details>
<!-- END WORKSPACE-ONLY NOTES -->
