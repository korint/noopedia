# Documentary support and retrieval of atom components

**R2 evidence profile · 12 December 2026 · second review.** Under the [atom specification](ATOM_SPECIFICATION.md), equivalent knowledge can accumulate documentary support. Distinct interpretations and competing observations retain their own scope and evidence. Check each explicit citation where it occurs. Multiple attestations need not have independent origins.

A question may require one binding with its interpretive context, several competing readings or a whole root. The procedures for reviewing imprecise citations, isolating failed additions and retrieving selected components remain proposals. The supervised route still supports readers that require complete roots.

## 1. What a citation binds

An `e` entry in a candidate uses a supplied alias, or an exact excerpt request such as `{"at":"s2","text":"24 boats"}`. An alias resolves within a pinned source version and representation. At packet level `source` supplies the DOC/VER pair. Within `e` the reserved string `"source"` explicitly requests the whole supplied version. An excerpt request must name an actual fragment. A bare whole-version marker cannot identify a version in a multi-document aggregate. An aggregate read may use short aliases supplied by a versioned catalog. Each aggregate alias needs an unambiguous resolution in that view. Preserve these associations in the source and support records.

| Identifier or relationship | Interpretation |
|---|---|
| DOC | The logical documentary work |
| VER | A specific version of that work. Preserve its relationship to earlier versions, its capture, representation and access conditions |
| SAS | An anchored assertion or occurrence in a VER. Two occurrences can occupy the same surface span |
| CIN | One contextual reading of one or more occurrences, including attribution, roles and applicable conditions |
| SPP | Reusable normalized proposition under a stated equivalence policy |
| Support association | Which CIN supports which *scoped* commitment at which revision. Record the particular target, warrant, locator granularity and eligibility |

The DOC and VER may themselves be referents of ordinary knowledge atoms. An atom about a publisher or revision needs documentary support for its own claims. When an article quotes another work, the verified anchor initially belongs to the article actually inspected. A separate evidential path to the earlier work requires checking that work.

Distinct local markers `s1` from two versions may resolve to different occurrences. Even when two readings share one SAS and its exact bytes, each reading can have a separate authorization or withdrawal. Four dates identify four different changes. An observation may apply in 1950, a historian may reinterpret it in 1980, the publisher may issue a revised edition in 1982, and Noopedia may revise its encoding in 2026. A second publisher repeating the first publisher's count may supply another attestation with a shared origin.

### One reading, two works, three versions

Suppose Register/v1 and Bulletin/v1 each call their first fragment `s1`. The register gives 25,000 residents in 1950. The bulletin reproduces that figure and credits the register. A correction in Register/v2 also has an `s1` and gives 25,100. An aggregate can supply the following short aliases.

| Alias | Input marker | Interpreted support |
|---|---|---|
| `r1` | Register, version 1, `s1` | The original count, 25,000 |
| `b1` | Bulletin, version 1, `s1` | The same count, with documented dependence on the register |
| `r2` | Register, version 2, `s1` | The revised count, 25,100 |

In a historical view containing both counts, if scope and identity have been checked, one binding can cite `["r1","b1"]` and another can cite `["r2"]`. Keep the correction relation and which paths are eligible in that view. Withdrawing `b1` leaves `r1`. Withdrawing the last eligible support removes the binding from the default supported view. The earlier packet and the correction history retain their original readings.

In a multi-source packet, resolve each local alias to versioned support, including the supported target and interpretation. Reuse the evidence lookup for this mapping. Two interpretations of the same occurrence may need distinct entries even when their document metadata is identical.

### How many independent grounds support a claim?

For each scoped commitment, distinguish deliveries, editions, occurrences and reviewed origins. Follow only documented credit links that preserve the claimed meaning. Start with independently established origins and propagate their identities along valid links until no edition acquires a further origin. Deduplicate origins at each step. On a finite snapshot each edition and origin pair can enter once. Keep the supporting route. A repeated citation or a closed circle adds no independent origin. A cycle can transmit evidence from an external origin. A missing antecedent or a changed number interrupts the route for the affected claim. Preserve the observed report and the unresolved dependence.

On withdrawal re-evaluate reachability from the remaining grounds. Members of a cycle cannot support one another solely by retaining an earlier derived association. Separately assess occurrence, scope, testimony and the underlying fact. In [R2 EXP-17](RESEARCH_TESTS_AND_RESULTS.md#r2-studies) counting versions overstated the stipulated independent grounds in 27 of 30 networks. Real independence needs review.

## 2. Validation, recovery and admission

For every explicit citation, validate its type, source binding, anchor type, version, representation and locator. Apply the same rule to every allowed evidence-bearing position, including declarations, contexts, qualifying assertions and role values where permitted. Then check whether the source warrants the exact commitment at that position. Keep the original request, resolved locator, diagnostic, interpretation and reviewed support decision distinguishable. Use the existing source and review layers for this distinction.

| Situation | Location to retain | Consequence for the requested support |
|---|---|---|
| Known fragment deliberately cited | Exact fragment identity and its extent | Review the complete fragment with its needed context, including headings, key or legend |
| Exact excerpt occurs once | Exact interval plus original fragment | Check its meaning at the claimed subject, quantity, time and stance |
| Excerpt occurs zero times or more than once in a known fragment | Original request, fragment identity and the failure reason. Preserve ambiguous matches as diagnostics if available | Hold the requested exact association. A reviewed fragment association can support the underlying proposition if fragment-level evidence suffices |
| Unknown marker, wrong version or mismatched carrier | Original failed request and reason | Seek a correct explicit citation in a subsequent attestation. Existing authorized support is independently evaluated |
| `source` deliberately cited | Explicit whole-version granularity and version identity | Determine whether the whole work supports this commitment adequately, and record the basis |
| No local citation | Applicable shared evidence at the actual enclosing frame, if available | A missing mandatory citation or uncovered binding remains pending. Sibling evidence supports only its own warranted scope |
| Successfully located content states something else | Exact location and the failed interpretation | Preserve the occurrence. Hold the proposed CIN-to-commitment association |
| Support restricted, withdrawn or inaccessible for the operation | Historical path and reason under access policy | Resolve eligibility at the requested revision and operation. Restrict disclosure accordingly |

Exact text matching uses the source profile's declared decoding, coordinate conventions and pinned representation. The text profile here counts overlapping, case-sensitive matches. Store released locators in their prescribed coordinate unit. The string `aaa` contains two starts for `aa`. A table cell may also need its headings and units to support a numeric interpretation.

**Recovery policy.** Suppose a pinned paragraph says “Inventory at North Quay in 1950: 24 boats.” A request for the literal words “24 vessels” has zero exact matches. The known paragraph can still support a count of 24 boats at that location and date. Preserve the failed precise request. An authorized review of the paragraph can record a new, explicitly fragment-level association to that count. Record who or what review process authorized it, the target, version and reason. A claim about the use of the exact words “24 vessels” still requires exact evidence. The same reviewer can reject a proposed count of 42 even if its citation to “North Quay” locates perfectly. Source access and entailment are separate checks.

Common evidence must warrant the common binding, context, asserted order or association that carries it. Two separately supported coordinates can require additional evidence that they describe the *same* observation. If a parent and a child both have citations, assess each citation at its own site. Combining the members' evidence into an extra root list can falsely transfer support to their siblings.

### Isolating a correction or failed addition

Start each change from a pinned, eligible snapshot. Stage proposed observations and support changes with their explicit dependencies. Preserve the original candidate and available RAW evidence. Commit a separately supportable addition only if its roles, observation association, shared scope, qualifications and support remain valid together. If a proposed addition also modifies a common stance, joint constraint or group definition, stage those coupled changes as a unit. Retain the previous snapshot when the new unit fails its requirements.

For a series with 1,000 supported readings, an unresolved citation on a proposed 1,001st reading leaves the first 1,000 available. If another authorized support association already warrants the proposed reading, that association can sustain it while the failed one remains pending. A retraction in the next revision retires the indicated support only. After the last eligible support is withdrawn, a default verified view withholds that commitment and retains its reason and history. The claim that a withdrawal occurred and a claim that the original reading was false each require their own grounds. Reassess dependent uses and joint qualifications when necessary.

A predecessor root without `e` may rely on valid coverage at every relevant value under its profile. A failed addition acquires no support by virtue of being attached to a previously supported root. On singleton growth, leave old binding-specific support with its historical member. Broader support requires positive warrant for every newly covered member.

### Correction and related claims

Recheck every material dependent use, including a reference to a review of a pair and an objection to that review. Distinguish current eligibility of the inputs from the historical fact that a review was issued. A historical question can still need that review and the old values. An answer restricted to currently supported inputs may need to withhold it. A new measurement cannot silently replace a target in the old decision. Record what was withheld and why. A second eligible witness can preserve one reading without restoring the warrant for every dependent assertion.

Check the same scoped assertions and support after reorderings of an equivalent input set. Keep actual world times, issue order, supersession, retractions and interpretation history fixed. Processing order supplies no additional truth criterion. An exact replay of the same occurrence and interpretation adds no new evidence.

## 3. Addressed retrieval

An exact lookup specifies a snapshot, root and component path. A question such as “What was the population in 1950?” requires a search over the authorized view. Find matching bindings by form, subject, predicate, relevant roles, function, context, applicability and scope. Check competing observations before selecting a preferred or source-specific answer. Neither a member key nor storage order establishes the year or population basis.

A read is **complete for the question** if it covers the declared search space at the chosen revision, all intended matches and their necessary dependencies. **Complete owner** means the view contains the entire root. A single member out of a thousand may suffice for a question. Conversely, a complete root may omit an objection recorded in another atom. Both judgments concern the authorized view, not exhaustive knowledge of the world.

### Finding a target versus reading its content

**Exact reference.** Recover the pinned handle and path, then verify the target kind. A proposed `atom` reference can select any root expression. A `part` reference must select an ATTRIBUTE value or one of its named descendants. A component address on another form fails. Reusing an old handle against a different revision changes the requested content.

**Semantic search.** Establish the matching universe before projecting. Two different properties of one city can both have a `v1`. Require form, bearer, relevant roles, predicate, expected function or path and the distinguishing scope or observation. For a request requiring one match, ambiguity stays visible. Check the same typed result before and after projection. An unrestricted question can require all matches.

**Incoming assertions.** A question about disputes over the first commission rule must find objections that target that revision, including incoming links. A question about the reviewer’s objection needs the rule with its condition, permitted joint use and referenced readings. It need not retrieve every later act of the commission. In a source-free view a reference is useful only if the reader receives its required interpretation and can distinguish the selected revision. If material targets are unavailable, mark the answer incomplete. [Two revisions in one view](ATOM_WORKED_EXAMPLES.md#committee)

### Closure rule

1. Bind the authorized snapshot, reference and support catalogs, question, target universe, evidence and disclosure requirements, consumer capabilities and available budget. If discovery cannot establish coverage of the requested universe, record that limitation.
2. Select exact matching endpoints. Retain their full paths, owners, subject, roles, predicates, group membership and applicable shared and local scope. Preserve the distinction between traversing an ancestor for navigation and selecting its entire content. Collect object and unit resolution, explicit links at every retained site and the documentary paths required for the authorized operation.
3. For each selected endpoint use the relevant target index in that revision, including reverse relations where external qualification is admitted by the profile. Check qualifications overlapping the selected path. Keep each applicable assertion's own stance, evidence and **all** its co-targets and arguments. Determine whether omission could change the reading being delivered. Use a documented separability decision to omit a genuinely irrelevant qualification. If that cannot be established, include it and its dependencies. Include siblings when needed for a coordinate pair, an ordinal claim or another inseparable association. Keep logical operands in their actual conditional or compound scope.
4. Repeat for newly included material. Use a fixed order of target revision, path and required operation. Visit each pair of pinned target and operation once. Navigation to an ancestor and inclusion of the entire group are separate operations. Record newly discovered obligations on the finite snapshot until none remain. Recursive expansion of `part` values is invalid. The proposed `atom` references name expressions. They do not copy expressions into their own content. Follow material links with the same visited set. Circular citation cannot establish independent support. Qualification co-targets impose read obligations and may refer back to already visited content. They do not define new directed value dependencies. If fallback exposes a complete owner, close over every newly exposed reference.
5. Check every obligation for identity, applicability, coverage, access and budget. A valid partial view can answer its declared question only if all required interpretive material survives projection. Where a needed co-target, competing match, frame or permission is missing, mark the requested answer incomplete or withhold it. Do not frame the result as a comprehensive answer. Report limitations only within permitted disclosure.
6. Dispatch using a consumer that understands the chosen view. A selective read must convey the task boundary, revision, exact selected paths, frames, co-target sets and which components serve as context. The reader needs to distinguish an excerpted collection from an original one-member collection. A trusted read envelope or equivalent caller-supplied scope can carry this distinction. Preserve the support trail even for a prose reader authorized to receive only semantic content. Read projections can omit documentary fields only at grammar-defined sites. A semantic record field named `e` stays content.

The prior common prompt accepts a projection of complete roots. Use that route when appropriate to the consumer and budget. A new component-aware reader can instead receive a question-complete view. A selective projection has no source-admission authority. Feeding a pruned tree to an old reader without scope metadata could turn a single selected reading into a false complete series.

### Answering from an excerpt

A reported transfer on Monday and another on Friday can support an elapsed time when the dates and participants are identified. The pair supplies no cause by sequence alone. If the Monday transfer is missing from the view, withhold the interval. Report an explicit cause of the Friday transfer only if a supported link reaches that particular occurrence. If the view contains one transfer, limit any count to the visible scope until search coverage is established. Likewise, a single candidate interpretation flagged as uncertain can still give an incomplete account of a passage. Keep discovery limits with the answer.

### Worked reads

**Order in an excerpt.** Suppose a route has pinned order `["v3","v1","v2"]`. A question about the elevation of stop `v1` can omit the order when sequence is irrelevant, provided the read envelope identifies the selected path and the collection as excerpted. A question about the second stop requires the original order as a verified witness and the binding at its second position. Keep that witness in the read context, or transmit the full ordered group. An ordinary value object's `order` must always permute the actual keys in that object. Never place an order containing omitted keys on a pruned collection, renumber its remaining members, or infer an original ordinal from a shorter display list. A reader without excerpt and order-witness support requires the full ordered group for an ordinal question.

**One year from a series.** In an authored fixture, members `v1` to `v1000` have applicability years 1000 through 1999. Each value is 10,000 plus its member index. Searching for 1950 finds `v951` with value 10,951. Return its subject, `population`, count of people, `unit:"1"`, applicability year, applicable stance and qualification, and the necessary support path. The question requires that matching observations have been discovered. It has no requirement to serialize all 1,000 values. Add a survey also applying in 1950 with value 11,011. An unrestricted query now has two matching observations. A query explicitly restricted to the register can still return the first. A number alone would discard the difference between the two bases.

**One reading and a joint decision.** A and B have their own measured values. A separate qualification says the pair was accepted together against criterion K. To answer “was A individually accepted?”, retrieve the pair's exact qualification, both target bindings and K with its context. Joint acceptance alone does not establish an individual decision. A negative answer about individual evaluation needs evidence of that further assertion. A filtered reading which omits B cannot warrant the complete joint qualification. For a question solely about A's instrument setting, the joint acceptance may be omitted if the setting, scope and completeness are independently established.

## 4. Evidence and limits of the controls

The archived R1 evidence probe in `NOOPEDIA-VALUE-GRAMMAR-RESEARCH(1).zip`, member `LEGACY_EVIDENCE_PROBE.json`, contains eight outcomes. Without root evidence, the valid lower fragment and deliberate document marker passed. The unknown marker and inaccurate excerpt failed. Adding root evidence admitted all four. This observed dependence on an unrelated enclosing citation motivates uniform validation. A separate [byte-for-byte replay](RESEARCH_TESTS_AND_RESULTS.md#atom-language-review) reproduced the 176 controls for the 11 December candidate.

[EKE-04B](RESEARCH_TESTS_AND_RESULTS.md#am002-eke-04b-scoped-scientific-closeout) compared whole-root and addressed-required reads on 13 known-address tasks with a 22,500-byte limit. Both arms were judged adequate on 6/13 historical and 8/13 A0 tasks. Addressing saved bytes in two assessed scopes, while other adequate packets grew. The required context affects both size and adequacy.

**First edition, reproduced in the second review.** Twenty-six named assertions passed in offline controls. The fixtures supplied the semantic judgments, independence of support paths, dependency graph and scope. The counts below group assertions for reproduction; they do not measure retrieval accuracy or establish deployed support.

| Checks | Fixture and operation | Expected and observed |
|---:|---|---|
| 5 | In the North Quay paragraph search for `24 boat`, `24 vessels`, and the whole supplied fragment. Search `aaa` for `aa` and request an unknown marker | One exact start for `24 boat`, zero for `24 vessels`, intentional fragment, overlapping starts 0 and 1, unknown anchor |
| 7 | Combine warrant, locator and required granularity. Try failed exact plus positive review, reviewed fragment for count and for literal words, whole-version support before and after adequacy review, a wrong reading at an exact location, and an unknown anchor | Only the reviewed fragment for the count and the reviewed intentional document for the stipulated document-level claim qualify |
| 5 | Stage a failed new support above 1,000 previous associations. Add support from a separately identified bulletin, support for the same value from a new version, withdraw the bulletin, then withdraw just one of two interpretations of one occurrence | Failed addition preserves 1,000. The separate valid bulletin supports the new value. The version and interpretation paths remain distinct. Earlier snapshots retain their memberships |
| 3 | Query the 1,000-member series for 1950. Add the survey. Repeat the query with explicit register scope | One matching path, two matching paths, then one register path |
| 5 | Declare obligations A → owner, joint, support A. B → owner, joint, support B. Joint → A, B, criterion, support Joint. Criterion → criterion owner. Select A, then B, limit to eight obligations, deny access to B, and test sibling C | Nine unique obligations from either seed. The back-link terminates. Budget eight and missing permission each prevent a complete joint view. C is outside the closure |
| 1 | Compare all eight archived R1 admission results in their recorded order | Original parent-evidence asymmetry reproduced from the recorded outcomes |

These checks exercise localization, immutable association sets, selection by year and source and finite graph closure. Semantic warrant, safe separability and cross-document alignment still require evidence and review for each actual case.
