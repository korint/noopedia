# Value constructors in a Noopedia atom

**R2 value profile · 12 December 2026.** The [atom specification](ATOM_SPECIFICATION.md) defines the expression forms and where values can occur.

A constructor determines how to read a value; its position determines what the value describes. In a city’s population record, the quantity 25,000 supplies the count, the applicability condition supplies the year 1950 and the evidence marker identifies the supporting occurrence. An event can use the same quantity constructor for a pressure argument. The predicate, role and unit distinguish the two readings.

| Status in this revision | Coverage |
|---|---|
| Supported design direction | One ATTRIBUTE content field `v`, a closed set of constructor keys, distinct object and component references, named `record` and `collection`, stable local keys, optional asserted order, decimal strings that preserve the written magnitude, direct Boolean values and restricted plain sequences |
| Under consideration | `quantity`, `range`, `date`, `time`, `unknown`, the `exactness` modifier, calendar granularity inferred from spelling, approximate calendar values and the whole-root reference `atom`. See [scope and qualifications](ATOM_SCOPE_AND_QUALIFICATIONS.md) for annotation placement |
| Historical evidence | RC1/R3 used scalar `type` tags and ATTRIBUTE `parts`. The 11 December consolidation proposed keyed groups and kept seven scalar tags. Its 176 checks covered that earlier proposal |

Interpret each packet under the profile in which it was written. Preserving the digits of a reported quantity does not establish that the quantity is exact.

## 1. Dispatch, contents and nesting

First choose by JSON kind. At an object in a **value slot**, require exactly one constructor key from the [single constructor table](ATOM_SPECIFICATION.md#2-values). Check its required fields, optional fields, and annotations permitted at that position. A missing, additional or malformed constructor or field fails validation. There is no recovery branch selected by predicate, label, order of keys or registry contents.

| JSON kind | Interpretation | Scope and address |
|---|---|---|
| String | Nonblank literal, preserved verbatim. `"2026"` is text | Whole binding. Use an annotated plain wrapper when needed |
| Boolean | Explicit Boolean-valued knowledge. A positive property can have value false | Whole binding. Wrap to annotate |
| Array | One ordered sequence. Empty is permitted when expressly empty. Nonempty contains either solely literal texts or solely bare object references. Repetitions survive | Whole sequence. Use `collection` for member addresses, annotations or nested observations |
| Object | One closed constructor | The constructor governs child slots. Annotations attach to the value or binding within its permitted scope |
| Number | Excluded from semantic value slots in this profile. Submit magnitudes as strings | No valid binding |
| Null | Excluded throughout this candidate wire | No valid binding |

### Why three reference keys?

An object and an ATTRIBUTE root can both have the local spelling `a1`. The constructor determines the target: `{"ref":"a1"}` names the object, `{"part":["a1"]}` selects the entire ATTRIBUTE value and `{"atom":"a1"}` refers to the complete assertion at the pinned revision. Reinterpreting a one-element `part` as a claim would break whole-value references. A reference to a commission document would also be insufficient: one edition may contain several [decisions](ATOM_WORKED_EXAMPLES.md#committee).

The proposed `atom` key extends the earlier ten-key profile using the same snapshot lookup, without a version field at each occurrence. It names the root without expanding it. Annotations on the reference govern this use; the target retains its own evidence and stance. Positions restricted to objects still require bare `ref` values, including each member of a joint ATTRIBUTE subject or plain reference sequence.

### Position and recursion

The [scope table](ATOM_SCOPE_AND_QUALIFICATIONS.md) defines the annotations permitted at each site. A wrapper with just `v` fails. Put annotations beside a constructor where permitted. Reject `{"v":{"quantity":"15","unit":"1"},"e":["s1"]}`. Positional syntax distinguishes a role named `part`, a predicate `"p":"type"`, a field named `e` inside a record and actual structural keys. In this profile the historical shape `{"type":"reported","v":"15","unit":"1"}` fails at a value slot.

For example, `{"ref":"earth"}` resolves a referent. In `{"record":{"ref":"earth","quantity":"2026","e":"annotation in the manuscript"}}` the three fields contain text. A projection removing documentary annotations preserves all three. `{"quantity":"2","ref":"earth","unit":"1"}` has competing constructors and fails.

Recurse into record fields and collection members. Structural arrays for `part`, `args`, `e`, `on`, `order` and `range` each have their own production. Plain sequence restrictions apply only to plain values. A record function uses a standardized semantic name when one fits. Fresh repeated members use `v1`, `v2`, … in source appearance order. Growth preserves existing keys. Traversal descends only through group members. Keep the two coordinates of each same-time observation in the same record. A selected latitude retains its observation identity and stated reference frame. Retrieve longitude too when the question or an applicable joint qualification requires the pair. An asserted order can change from `["v1","v2"]` to `["v3","v1","v2"]` after insertion without renaming either original binding. A chronological display sort supplies no asserted order.

If `a1` has a direct non-group value, `["a1","v1"]` identifies that singleton. `["a1"]` selects the whole value in the pinned revision. For grouped observations `["a1","v2","latitude"]` selects an actual field. The name `v2` identifies the member. A question about ordinal position requires an independently established `order`. Array offsets, `unit`, numerical endpoints, evidence and scalar payload keys are outside the component path grammar.

## 2. Quantities, ranges and exact expressions

| Source commitment | Candidate binding | Reconstruction |
|---|---|---|
| A count of 25,000 people | `{"quantity":"25000","unit":"1"}` when the demographic scope establishes a human population | 25,000 people |
| Explicitly exact | `{"quantity":"25000","unit":"1","exactness":"exact"}` | Exactly 25,000 people |
| Explicitly approximate | `{"quantity":"25000","unit":"1","exactness":"approximate"}` | About 25,000 people |
| Uncertain claim about a stated temperature | `{"quantity":"300","unit":"kelvin","mode":"uncertain"}` at a stance-bearing site | The source expresses doubt about the 300 K reading |
| Stated uncertainty and resolution | `{"quantity":"300.0","unit":"kelvin","uncertainty":"0.2","precision":"nearest 0.1 K"}` | 300.0 K with a stated symmetric uncertainty of 0.2 K and resolution of 0.1 K |
| Statistical estimation method | A numerical binding with `ctx.method` describing the stated method | A statistical estimate can be stated confidently. Preserve any independently stated doubt |

An absent `exactness` makes no claim about the magnitude’s exactness. Counts, integer digits and decimal places alone do not establish it. Retain the decimal lexeme, including significant formatting, and the source notation. A single modifier avoids the contradictory state possible with separate Boolean flags for exact and approximate.

`precision` preserves explicitly stated, nonblank precision or resolution text. `uncertainty` gives a symmetric, nonnegative absolute measurement uncertainty in the same unit, or its associated increment for a point scale. An explicitly exact magnitude permits only zero uncertainty if supplied. Relative errors, asymmetric bounds, confidence intervals, distributions and error qualifiers require their own stated interpretation.

The SI fixes the Planck constant at 6.62607015 × 10⁻³⁴ J s. The magnitude binding can use `"quantity":"6.62607015e-34"` and `"exactness":"exact"` when the selected registry supplies the corresponding action unit ID. The historical experiment's selected units were celsius, kelvin and pascal. Preserve the published unit until an approved alignment is available. [BIPM, SI defining constants](https://www.bipm.org/en/measurement-units/si-defining-constants)

The value of `unit` is an admitted measurement-unit object identifier or the reserved dimensionless token `"1"`. Use the separate unit-registration process for a missing unit. Preserve what is counted in the subject, predicate, roles and context, with `counted_entity` when needed. For any explicitly stated quantity kind, compare its registered unit applicability at the actual scalar binding, including a scalar reached through a component link. Temperature and temperature difference may both have kelvin as their unit. Never spread a kind by inference from a predicate.

**Decimal profile.** Ungrouped ASCII decimal syntax, optional sign and exponent, retains an exact finite decimal on parsing. The RC1-compatible test domain uses the following full match, an absolute effective exponent (written exponent or zero, less the number of fractional digits) at most 256, and up to 48 integer and 48 fractional digits again after exact fixed expansion and removal of insignificant fractional zeros. These are execution-profile bounds. Keep values outside them recoverable for a profile with appropriate support.

```text
[+-]?(0|[1-9][0-9]{0,47})(\.[0-9]{1,48})?([eE][+-]?[0-9]{1,3})?
```

Quantitative comparisons require exact decimal arithmetic. The integer strings `9007199254740992` and `9007199254740993` remain distinguishable. Both convert to the same binary64 number in the offline control. For machine comparisons signed zero and fractional trailing zeros may normalize mechanically. Preserve the submitted lexeme, including `-0.00`, for reconstruction and review. A source sign can carry meaning independently of mathematical equality.

Check expanded decimal width without arithmetic rounding. Count digit positions from the coefficient and exponent or use an exact expansion that preserves the coefficient. Test values just inside and outside both limits under multiple decimal contexts. Rounding before counting can reject a valid 48-digit integer or admit a 49-place fraction. The [R2 baseline numeric checks](RESEARCH_TESTS_AND_RESULTS.md#r2-studies) distinguish these cases.

**Ranges.** `{"range":["80","120"],"unit":"pascal","bounds":"[)"}` includes 80 Pa and excludes 120 Pa. Bounds are precisely `[]`, `[)`, `(]`, `()`. When endpoints are equal, only `[]` yields a nonempty interval. Refuse reversed endpoints or an absent inclusion rule in the scalar profile. When the source leaves inclusion unspecified, preserve its endpoint descriptions in a record and retain the uncertainty about inclusion. An unknown endpoint, an unbounded interval and an endpoint excluded from an otherwise bounded interval have different meanings. Temporal intervals can occupy a record's `start` and `end` functions with stated inclusion flags or explicit unknown endpoints. Reserve `range` for the quantitative case until uses share validation and comparison rules.

**Exact mathematics.** A finite decimal cannot equal 1/3 or π. Preserve 1/3 as notation with addressable numerator and denominator when operative, e.g. `{"record":{"notation":"1/3","numerator":{"quantity":"1","unit":"1","exactness":"exact"},"denominator":{"quantity":"3","unit":"1","exactness":"exact"}}}`. Preserve the scalar kind of each operand, units when relevant, and the interpretation of the formula. Use a resolved ordinary object reference for π where the registry establishes its identity. A rational or symbolic evaluation constructor would require a task needing interoperable evaluation of those expressions.

## 3. Calendar and clock values

Granularity follows from a validated payload. The inspectable initial domain uses Gregorian YYYY from 0001–9999, YYYY-MM with legal month, and YYYY-MM-DD with legal day. Clock values use 00–23 hours and 00–59 minutes in HH or HH:MM. `1900-02-29` fails the day check. `2000-02-29` passes. Strings such as `"1900"` remain literal outside a date constructor. Treat packet dimensions and these year, calendar and clock bounds as declared capabilities of the tested profile.

When a source gives seconds, retain the full reading. The prior public-source trial preserved `19:11:20` as a literal clock field alongside the date and UTC scale in a record. A search restricted to typed clocks must report unresolved coverage for such records. An extension to ordinary `HH:MM:SS` remains under consideration. It would require explicit boundaries, search support and reader tests. The R2 clock domain above is unchanged.

| Passage or condition | Candidate interpretation |
|---|---|
| In 1984 | `{"date":"1984"}`. Year granularity |
| During May 1984 | `{"date":"1984-05"}`. Month granularity |
| Around 1984 | Proposed `{"date":"1984","exactness":"approximate"}`. Preserve the circa qualification without choosing a width |
| The source is unsure whether it was in 1984 | Keep uncertainty on the binding whose calendar year is at issue. A claim denying the event requires different scope |
| 12 and 12:00 | `{"time":"12"}` and `{"time":"12:00"}` retain hour and minute granularity respectively |
| A dated observation at 12:30 in a supplied zone | A record with date, time and a zone binding for the same observation. Emit a normalized instant only when the zone/offset, calendar and disambiguation support it |
| Historical era or unsupported finer clock notation | Preserve original notation, calendar, era or time scale where specified, using named record constituents or source text. Defer arithmetic pending a capable profile |

A duration measured in seconds can be an ordinary quantity when the unit is registered. A calendar month in a dated span requires a calendar and an anchor to determine elapsed days. Preserve the month as stated and any supplied endpoints. A local civil time with a repeated clock hour needs the actual offset or another disambiguating binding to yield a unique instant. A composite date-and-time record can retain what the source supplies while leaving an ambiguous instant unresolved.

The Library of Congress gives a useful real-world representational distinction between the year 1984, approximately 1984, and uncertainty that 1984 is correct. The proposed `exactness:"approximate"` addresses the second of these at the stated granularity. Its application to dates and times is **under consideration**. This option gives no additional exact-calendar flag and no estimate of a tolerance. If a source expressly asserts exact timing at a given resolution, preserve that qualification independently. [Library of Congress, EDTF background](https://www.loc.gov/standards/datetime/background.html)

A validated historical date/time with matching `precision` can recover that old precision from the payload shape. A mismatch such as a month value marked “day” must be held before conversion. Discarding the redundant field without validating it first hides an error. A new approximate temporal value has additional meaning that RC1's calendar scalar alone cannot carry.

## 4. Explicit unknown and other absence cases

| Input | Meaning |
|---|---|
| No binding | The packet supplies no assertion at that location |
| `{"unknown":true}` | The source states that the value is unknown |
| `{"unknown":true,"unit":"kelvin"}` | Explicitly unknown numerical value for which the unit is established |
| `false` | Boolean false as the asserted content |
| `[]` | One explicitly empty sequence |
| Negative scoped binding | A specified assertion is denied |
| Local object declaration with unresolved global alignment | A locally identified referent has an unresolved relation to the global registry |
| Null, `{"unknown":false}`, `{"unknown":1}` | Malformed in this candidate |

## 5. Rechecking the proposal

**Historical data.** The four `ACCUM-02-R3-REVIEW.zip` members `ACCUM-02/R3/results/atom-{qwen,luna,terra,sol}/original-assistant.txt` each contain three roots. Every source marker, unit, year, magnitude, subject and predicate survived the fixture-specific round trip. Migrate the name and classification to direct singleton bindings. Retain the two original population keys externally and map the population values in their source order to `v1` and `v2`. Replace each `reported` quantity with `quantity`. Validate the year before deriving and removing its historical granularity field. Reverse those steps and compare the parsed original. This comparison checks the historical image only. Its address correspondence is specific to these files.

| Writer | R3 | 11 December keyed groups with earlier scalars | Same bindings with named scalar candidates |
|---|---:|---:|---:|
| Qwen | 655 | 636 | 554 |
| Luna | 671 | 636 | 554 |
| Terra | 677 | 636 | 554 |
| Sol | 657 | 636 | 554 |

The measure counts UTF-8 bytes after sorting object keys and serializing with compact separators and literal Unicode. The named scalar change saves 82 bytes per packet against the 636-byte comparator. Two ordinary quantities save 11 bytes each and two year dates save 30 bytes each. The same three-field explicitly exact quantity costs **12 more bytes** (`10000` and `"1"`, 39 → 51). Approximate costs 45 → 57. A quantitative interval with endpoints 80 and 120, pascal and closed bounds costs 63 → 52. An unknown marker costs 18 → 16. The selection exchanges different costs depending on content. R3's four archived writers saw a different grammar and the measurements concern serialized packets only.

**Parsing and historical comparison.** Named constructors replace the second dispatch on scalar `type` with checks specific to each constructor, including where `exactness` is legal. Writers specify exactness only with source support and express date granularity in the date itself. Reproducing the historical comparison still requires the original decoder and address map; this does not impose legacy compatibility on R2.

The archived R3 `results/read-luna/original-reconstruction.txt` says “Its reported population” where the source stated the population directly. The new spelling removes the lexical cue `reported`. Its effect on generated prose has not been tested.

**First ten-constructor review.** A disposable Python probe exercised 28 positive and 35 malformed examples, all 45 unordered pairs of distinct constructor heads in one value object, one decoded duplicate, one binary64 comparison, 11 historical scalar inverses and the four R3 packet inverses. It used the archived RC1 decimal parser, independent calendar/granularity checks and the signatures above. The focused probe covers value structure and known-unit examples. Evidence localization, production admission, semantic entailment, reader quality and arbitrary scope equivalence need other tests. The earlier 176 checks have their own denominator.

**Second review.** The eleven-key profile has 55 unordered pairs of different keys, ten involving `atom`. The [new controls](RESEARCH_TESTS_AND_RESULTS.md#atom-language-review) exercise those combinations separately from the original 45.

The following reproduction cases distinguish the proposals even on a manual implementation of the table.

| Input or operation | Expected observation |
|---|---|
| Feed any two of the eleven distinct constructor names in one object at a value slot | Competing heads detected before examining payloads |
| Submit keys `quantity` and `qu\u0061ntity` in the same JSON object | Duplicate decoded key |
| Compare `"2026"`, `{"quantity":"2026","unit":"1"}` and `{"date":"2026"}` | Text, dimensionless magnitude and calendar year |
| Round-trip old `exact`, `reported` and `approximate` quantities | Decimal spelling, unit, metadata and original status preserved |
| Test `unknown` with integer 1, then Boolean true | First fails, second succeeds |
| Validate [1,1) and [1,1] under the same registered unit | First fails, second is a singleton |
| Test 1984~, 24:00, 1900-02-29, and 12:30:45 in the initial date or clock profile | Each requires rejection or explicitly supported alternative representation |
| Give the record field `quantity` a literal string, or the field `e` a literal description | Both remain ordinary named constituents |
| Migrate a decimal string equal to an exact constant, then an exact rational without finite decimal expansion | The first can round-trip through the decimal grammar. The second requires another faithful expression |
