# Scope, attribution and qualifications in an atom

**R2 scope profile · 12 December 2026 · second review.** The [atom specification](ATOM_SPECIFICATION.md) preserves local commitments, logical scope and separately addressable bindings. A reader must distinguish who holds a view, what the view concerns and which conditions apply. `qual.on` identifies the bindings targeted by a local claim. The rules for shared and unnamed holders and role annotations remain under consideration. Historical RC1/R3 packets retain their original admission rules.

<a id="terms"></a>

## Shared semantic vocabulary

Use the same terms when writing and reading. Extend the vocabulary only when an existing term would change the meaning. Keep original spellings of literal content. Terms never introduce new structural fields.

| Function | Terms and distinctions |
|---|---|
| Identity and description | `name`, `official_name`, `alternate_name`, `identifier` with its scheme, `symbol`, `definition`, `description` and `status`. Preserve the stated authority, usage and language |
| Classification | `template` is broad and `type` is specific. Preserve a resolved class reference or the stated class text. Assign both on admission with support. During extraction preserve whichever the source establishes |
| Measures | `population`, `count`, `area`, `length`, `height`, `mass`, `volume`, `temperature` and `pressure`. A count can use `counted_entity` for its population of interest. Preserve the measurement basis |
| Relations and roles | `located_in` uses `located_entity` and `container`. `part_of` uses `part` and `whole`. `precedes` can bind `earlier_event` to `later_event`. Use `uses` for actual use. Other functions include `subject`, `agent`, `patient`, `theme`, `recipient`, `beneficiary`, `instrument`, `participant`, `location`, `origin`, `destination`, `observer`, `sample`, `trigger` and `outcome` |
| Fields of one value | `latitude` and `longitude`, `notation` and `operands`, `start`, `end`, `start_inclusive` and `end_inclusive` when warranted |
| Time | `applies` for validity, `event_time` for an occurrence, `observation_time` for observing, `assertion_time` for a statement or stance. `publication_time` and `revision_time` concern documentary history |
| Other conditions | `language`, `method`, `jurisdiction`, `scheme`, `reference_frame` and `quantity_kind`. Use a resolved kind reference only where the kind is known |

This vocabulary draws on the common R3 terms and the later review. The examples introduce additional semantic terms in context. Their use illustrates the open vocabulary without establishing a domain ontology.

### Reviewing proposed terms

Compare the proposed definition, its allowed position, participants and boundary examples with existing meanings. The spelling `stop` has been used both for a visit on an itinerary and for an event of cessation. Give distinct meanings explicit definitions and distinct terms where an exchange would confuse them. A controlled alias can recover a spelling. The inverse alone cannot certify equivalence. In particular `roles.subject` remains mandatory on an ATTRIBUTE. Preserve a revision mapping for any changed record function that participates in references.

When the only difference among counts is the class counted, prefer `count` plus `ctx.counted_entity` where that class would otherwise be absent. A specific established predicate may already convey it. In [R2 EXP-19](RESEARCH_TESTS_AND_RESULTS.md#r2-studies) this convention handled twenty local count predicates while adding 19 bytes per tested packet. The experiment used an explicit equivalence table. A suffix such as `_count` does not authorize an automatic rewrite.

## 1. What an annotation qualifies

A binding assigns a value to a semantic function in a particular claim. A stance concerns the claim made at that site. A role argument supplies a participant or an operand to another claim. A source attestation grounds the recorded reading. Binding, stance, argument and attestation each have distinct identities.

| Site | Context `ctx` | Documentary `e` | Holder `by`, stance `mode`, sign `polarity` |
|---|---|---|---|
| Expression | Scope of this expression | Expressed proposition, including its material links | On its proposition. For an ATTRIBUTE whose direct value is a collection, use the collection rules below |
| ATTRIBUTE leaf or record | Applicability or conditions of this binding | This value in this binding, or the structured association | Allowed. On a record the target is its structured association |
| ATTRIBUTE collection | Shared conditions | Shared support for the included bindings, only where actually warranted | Optional distributive `by` on the collection constructor. Reject collection `mode` or `polarity` and expression-level stance directly over the collection |
| Ordinary role argument, recursively | Local conditions and metadata of this particular operand | Local support for the operand | Stance belongs on a proposition about the event, relation or alternative binding |
| ATTRIBUTE `subject` or one-role symmetric RELATION participant list | Use the containing expression for any applicable conditions | Use the applicable expression or declaration | Retain bare resolved object references here |
| Context operand, recursively | No further `ctx` inside a context value | May ground that condition | No local stance |
| Root ATTRIBUTE qualification | Its own conditions | Required on each qualification in a source-bearing representation | Independent commitment about the complete target set |

On a simple or record-valued ATTRIBUTE, place the immediate binding’s stance at one site: the expression or its direct value. Splitting `by` and `mode` across these sites obscures which commitment belongs to the holder.

Each operand, role and qualification starts a local frame within the enclosing record or logical scope. A condition on a reference constrains that use while preserving the original context at the target. Reject a duplicate or conflicting context key already effective on the same binding path. If event time and observation time both matter, name the functions separately. Preserve the provenance of each condition during readback. Where combining conditions is unsupported or incompatible, retain separate readings or refer the case for review.

At one stance site interpret `by(mode(polarity(content)))`, omitting absent operators. A missing polarity contributes the ordinary positive reading within the frame. A missing mode supplies no additional stance. A citation never supplies the holder by default.

| Reading | Encoding rule |
|---|---|
| A believes the lamp did not light | On the lamp-lighting EVENT put `by:{"ref":"a"}`, `mode:"believed"`, `polarity:"negative"` |
| A does not believe the lamp lit | COMPOUND NOT around the positive EVENT carrying `by:{"ref":"a"}` and `mode:"believed"` |
| The lamp possibly did not light | EVENT with `mode:"possible"` and `polarity:"negative"` |
| The lamp could not have lit | NOT around the positive possible EVENT |
| One witness denies a reading of 300 K | Negative stance and the witness on that particular value binding. Keep the property and any other readings addressable |
| The reading was about 300 K and the witness doubts its correctness | Candidate `exactness:"approximate"` describes the magnitude. `mode:"uncertain"` with the identified holder describes the commitment |

## 2. Shared attribution on collections

**Under consideration.** One `by` on a collection of ATTRIBUTE values abbreviates identical attribution on each member in the pinned membership. Expand through nested collections. Stop at a leaf or record. Attribute the **whole record binding** to that holder and keep all constituent scopes intact. The holder wraps each member's local mode and polarity. Preserve the shared attribution site for provenance and editing. Never distribute through a component link into its historical target, a role, a qualification, or a separately scoped field inside a record.

Consider a source saying “The curator calls the object Amber and considers Ochre a possible name.” With a resolved and identified curator, the ATTRIBUTE value can be written as follows.

```json
{"collection":{"v1":"Amber","v2":{"v":"Ochre","mode":"possible"}},"by":{"ref":"curator"}}
```

The first reading is the curator's positive naming. The second is the curator's assessment of a possibility. A further `by` at either effective binding, even the same holder, makes the shared shorthand invalid for this candidate. Different member holders require attribution at the members or in different subcollections. A local holder **inside** a record field occupies a different stance site and retains its nested meaning. A report that someone *quoted* another speaker requires evidence and separate scope for that relationship.

If A issued all 100 readings, the collection can name A once. To add a reading issued by B, move A’s attribution to the original bindings or restructure the collection with a verified correspondence between paths. Attribute a new member to A only when its source warrants that reading. Expanding the shorthand in an excerpt must retain the original holder, evidence and pinned membership. Authorship, membership and citation count alone do not establish attribution.

A collection that lists alternatives remains a group of bindings. To deny names P and Q separately, attach a negative sign to each selected member. To deny a joint proposition use NOT(AND(P,Q)). If P holds and Q does not, the latter denial holds, while both individual denials cannot hold together. A joint acceptance or a judgment about the list as a whole requires its own predicate. The same issue arises for possibility and for group probability. Keep `mode` on its exact proposition.

**Scope check.** Wrapping an ATTRIBUTE whose direct value is a collection in a single `NOT` leaves the same ambiguity as a common negative sign. In this profile a repeated-binding ATTRIBUTE occupies a root. For a premise, consequence or logical operand, express the actual proposition, for example two simple ATTRIBUTEs connected by `AND`. A collection as one argument of a review EVENT is different. The proposition concerns that one review and the collection supplies its participants.

### Indirection and unresolved interpretations

**Proposed scope check.** When a direct ATTRIBUTE value uses `part`, follow the value links in the pinned view. If the endpoint is a whole collection, apply the same scope test as for a collection written there directly. Hold a grouped negative, modal or logical operand whose intended commitment remains unclear. A reference selecting one member preserves that binding. A group passed as an argument can participate in one review event. An `atom` reference stops at the expression and retains its frame.

A reader may consider two interpretations of one passage. Keep the competing CINs linked to their occurrence. Distinguish editorial uncertainty about a pronoun from a source explicitly claiming that one of two people acted. Only the latter supplies a source-level disjunction. R2 EXP-13 used a local `candidate_reading` convention for one ambiguity per view. This term has no general status in the shared mode vocabulary. With multiple ambiguities, track which readings compete, which are linked and which remain unavailable in the interpretation record. A single retrieved reading cannot establish that alternatives have been excluded.

## 3. Modality, estimates and unspecified holders

Use `possible` for possibility, `probable` for judged likelihood, `uncertain` for expressed doubt, `hypothetical` for supposition, `counterfactual` for a contrary-to-fact supposition, `predicted` for a forecast, `required` for an obligation, `permitted` for permission, `alleged` for an allegation, `believed` for belief and `intended` for intention. Use the existing polarity, conditional, attribution and quantity syntax for those functions. Reserve `asserted`, `positive`, `negative`, `denied`, `conditional`, `reported` and `approximate` outside the modality list. A prediction differs from a requirement. A counterfactual assumes a premise understood as contrary to fact. An allegation can be documented without endorsement. Use ordinary EVENT or RELATION forms if who made the prediction, intention or allegation and when are themselves asserted.

**Under consideration.** A known identified holder belongs in `by`. An expressly impersonal belief or intention may omit `by`. The verb or passive construction supplies the attitude. Omission introduces neither a named individual nor a universal quantifier. Where the source describes the holder population or prevalence, place the semantic context term `holder_scope` **at the site of the attitude**. It qualifies the holder or distribution of that stance. Preserve the source's qualitative wording, numerical denominator or group reference at the precision given. Omit the term when the source gives no such description. Use a reviewed alignment or a genuinely identified local referent when applicable.

For “It was widely believed among residents that the gates had closed,” the following source-bearing root uses an ordinary EVENT as the embedded content. Assume a resolved `gates` object and a supplied marker `s1` for that sentence.

```json
{"id":"a1","form":"EVENT","p":"close","roles":{"theme":{"ref":"gates"}},"mode":"believed","ctx":{"holder_scope":"widely held among residents"},"e":["s1"]}
```

This records a widespread belief among the named population. No percentage, consensus or particular believer follows. NOT around the entire expression would deny widespread belief and would still allow some believers. For “The hall was intended to serve as a library,” keep the intended use and omit the planner when unnamed. A hypothetical scenario in which a planner merely considers that use has different scope. If prevalence becomes a separately counted and evidenced statistic about a proposition, it may exceed the capacity of this context shortcut.

**Estimation.** Use `ctx.method` when the source specifies how the value was derived. A broad description “statistical estimate” can be preserved as the stated basis of a result without inventing a particular estimation procedure. Retain `mode:"estimated"` as a candidate term for an explicitly attributed judgment such as “the panel estimates that the project will finish in May,” when the estimating stance itself matters. Its mere occurrence in a historical packet warrants reading it with the original profile. It does not imply a decimal tolerance or a lack of confidence. Preserve an expressly stated approximation and an expressly stated doubt independently.

For a real methodological example, the US Census Bureau describes producing successive vintages of population estimates using a census base and evidence about births, deaths and migration. A value obtained that way can carry its estimation basis and vintage even when its author states it without a confidence judgment. Revision of the estimate belongs to a different history from the year when the population lived there. [US Census Bureau, About Population and Housing Unit Estimates](https://www.census.gov/programs-surveys/popest/about.html)

## 4. Conditions local to a role argument

**Under consideration.** In ordinary roles admit `ctx` and `e` at the argument and at its constituent values. Apply each to the exact argument site. In an ordinary role record, shared descriptive conditions on the record constrain its association. A collection can share actual applicability and evidence as above. Validate each explicit documentary locator using the same policy as in an ATTRIBUTE. Role-local evidence for a single quantity cannot establish the enclosing relation. Leave bare role references unwrapped when they serve the constrained subject or symmetric participant function.

`ctx.quantity_kind` belongs on a unit-bearing quantitative leaf, including a quantitative interval or explicitly unknown unit-bearing value, or on a link terminating at such a leaf. Check the admitted unit against the explicit kind and check consistency along each scalar link. Reject a kind applied to a group. A relation with multiple quantities has no common kind by default.

An authored calibration note says “The comparison used a thermodynamic temperature of 300 K and a temperature difference of 2 K.” Assume each kind and unit is registered and `s1` supports the comparison. The following candidate uses one RELATION.

```json
{"id":"a1","form":"RELATION","p":"compared_with","roles":{"reference_point":{"quantity":"300","unit":"kelvin","ctx":{"quantity_kind":{"ref":"thermodynamic_temperature"}}},"increment":{"quantity":"2","unit":"kelvin","ctx":{"quantity_kind":{"ref":"temperature_difference"}}}},"e":["s1"]}
```

Kelvin is compatible with both arguments. Their roles distinguish which magnitude fills which function. A comparison that explicitly gives point and difference the same kind fails the intended reading even if the registry mechanically allows that other kind for kelvin. A discontinuity in explicit kinds along a scalar link fails the link check. A possible attribution of an event to a participant, e.g. “possibly B was the observer,” requires a scoped proposition about participation. Attaching `mode:"possible"` to a bare observer argument would leave event occurrence and participant identity underspecified.

## 5. The meaning and limits of a qualification

A condition on a reading belongs in `ctx`. A further claim about one or more bindings in the same root ATTRIBUTE can use `qual`. An independently supported decision can have its own root. In the [commission example](ATOM_WORKED_EXAMPLES.md#committee), the proposed `atom` reference identifies the whole rule disputed by the reviewer.

Working `qual` is optional on root ATTRIBUTE. Each entry requires a predicate, one nonempty list `on` of distinct relative binding paths and its own documentary `e` at source intake. Additional `roles`, `ctx`, `by`, `mode` and `polarity` are optional. Targets are unordered within `on`. The qualification asserts its predicate once about the entire set of **scoped binding occurrences**. Use `[[]]` alone for the whole value of a group and `[["v1"]]` for a direct non-group singleton. Pin the owner version. Preserve the qualifier's independent provenance and holder.

The archived RC1 pressure source distinguishes the pair A+B, accepted together while neither was evaluated separately, from C and D, each accepted individually with no joint decision. The archived Sol candidate already used separate assertions. Roots `a16–a18` represent joint acceptance and two denied individual evaluations. Its readings have object identities. This is direct evidence for one organization of the case.

For a **different, authored layout** with A and B as bindings of one ATTRIBUTE, a qualification for acceptance alone can be written as below. Assume `v1` and `v2` identify A and B in that revision, and `s3` supports this hypothetical claim.

```json
{"on":[["v1"],["v2"]],"p":"jointly_accepted","mode":"hypothetical","e":["s3"]}
```

Recording the additional statement that neither was evaluated individually requires separate negative evaluation claims. Use the holder and hypothetical frame wherever the source requires them. The scoped qualification remains independently grounded. This example expresses one of the source commitments. See `NOOPEDIA-ATOM-RECON-RC1.zip/fixtures/source.txt`.

| Claim to preserve | Suitable representation and consequence |
|---|---|
| Reading taken for sample A | Sample applicability on that reading. A separately attested assertion “valid **only** for A” requires preserving exclusivity, e.g. qualification `p:"valid_only_for"` with sample role, own `e` |
| A and B passed together | One local qualification with two targets. Withdrawing it leaves the readings intact |
| A reviewer examined readings from different atoms together | An EVENT with a collection of `part` references as the reviewed items and the reviewer as agent when stated. Distinguish review, acceptance and rejection |
| If calibration succeeds, A and B are accepted together | CONDITIONAL with calibrated premise and a complete consequent expressing that decision, e.g. acceptance EVENT with the pair in one role when the source states an occurrence. Preserve a state/criterion as a state or relation when the source states one |
| Is the earlier qualification itself reliable? | This concerns an assertion identity with its own scope and history. A Part endpoint for a numeric reading cannot identify that assertion. If independently asserted, represent the judgment as an ordinary root and target that expression. For an existing local qualifier keep the occurrence and its frame until a reviewed correspondence exists |

In this EVENT the two readings must resolve in the same pinned view. The predicate relates one review to both readings. The collection only lists the inputs; it asserts neither review nor individual acceptance.

```json
{"id":"a3","form":"EVENT","p":"jointly_reviewed","roles":{"reviewed":{"collection":{"v1":{"part":["a1","v1"]},"v2":{"part":["a2","v1"]}}}},"e":["s4"]}
```

**Alternative outside the working grammar.** A proposed `roles.subject:{"part":["a1","v1"]}` would allow a property of an addressed binding. But “valid only for A” would still require an exclusive restriction, sample argument, original frame, separate support and reverse lookup. A joint judgment would also need a way to identify a set of targets. The same scalar, “119 Pa”, can occur in several readings. The object, scalar, particular binding and complete proposition are different targets. The examples use `qual` for local claims and ordinary relations or events for comparisons and reviews across atoms. A more general subject grammar remains under consideration.

Retrieving a qualified reading requires its frame and every applicable qualification material to the question. A joint qualifier introduces one read obligation for all its co-targets and referenced criteria, their scope, and support. Preserve the joint set during partial readback. To find reviews represented by separate EVENT atoms, follow incoming references to the specific occurrence under review. Track each visited target and obligation kind in a pinned snapshot. Co-target membership alone creates no directed value alias or justification. Classify a view as incomplete when necessary context or authorization is missing.

## 6. Evidence level

The 176 earlier controls concern the preceding candidate and historical material. The first edition tested five illustrative fragments with 34 named assertions. The [second review](RESEARCH_TESTS_AND_RESULTS.md#atom-language-review) checked the revised examples separately, including the explicit hypothetical status of the local qualification. The first edition tested expansion of a single holder over 100 members, adding a 101st member attributed to a different person, stopping distribution at a nested record, rejecting duplicate and conflicting holders, checking a linked kelvin argument for a conflicting kind, and comparing joint targets with two separate judgments. A two-world construction distinguishes belief in non-occurrence from the absence of belief in occurrence. A four-row truth table distinguishes group negation from distributed negation. These finite controls exercise the indicated rules and examples. RC1 storage, automatic holder alignment and model reconstruction require separate evidence.
