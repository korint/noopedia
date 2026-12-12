# Worked examples for the atom specification

The commission and scientific examples use the [R2 working grammar](ATOM_SPECIFICATION.md), including the proposed scalar spellings and whole-atom reference. The population case compares a teaching packet with historical R3 outputs. The final case tests an experimental reader. Resolve each handle in its own packet and snapshot: `a1` in another packet need not identify the same assertion.

<a id="committee"></a>

## A decision and an objection

**Authored case.** The log gives two readings of gauge 7, A at 119 Pa and B at 121 Pa. The commission permits use of the two readings together for a calculation if the gauge passed calibration. A reviewer accepts both observations and disputes the sufficiency of calibration alone. The commission later revises its rule to require a repeat measurement as well.

The following reviewed view combines several sources. The supplied object catalog resolves `gauge_7`, `commission`, `reviewer` and the admitted unit `pascal`. The source markers in this illustration have these bindings. The example uses short names for readability. Persistent identities and revision bindings are supplied by the system.

| Alias | Work and version | Warranted content |
|---|---|---|
| `log_a`, `log_b` | Laboratory log, version 1, distinct entries A and B | The two readings and their designations |
| `rule_1` | Commission minutes, version 1, item 7 | The attributed conditional decision, including use as a pair |
| `reply_1` | Review, version 1, first sentence | Acceptance of each observation |
| `reply_2` | Review, version 1, second sentence, identifying item 7 in the first edition | The objection, its target and its stated ground |

```json
{
  "atoms": [
    {
      "id": "a1", "form": "ATTRIBUTE", "p": "pressure_reading",
      "roles": {"subject": {"ref": "gauge_7"}},
      "v": {"collection": {
        "v1": {"quantity":"119","unit":"pascal","ctx":{"designation":"A"},"e":["log_a"]},
        "v2": {"quantity":"121","unit":"pascal","ctx":{"designation":"B"},"e":["log_b"]}
      }}
    },
    {
      "id": "a2", "form": "CONDITIONAL", "by": {"ref":"commission"},
      "if": {
        "form":"EVENT","p":"passed_calibration",
        "roles":{"instrument":{"ref":"gauge_7"}}
      },
      "then": {
        "form":"EVENT","p":"use_jointly_for_calculation","mode":"permitted",
        "roles":{"readings":{"collection":{
          "v1":{"part":["a1","v1"]},
          "v2":{"part":["a1","v2"]}
        }}}
      },
      "e": ["rule_1"]
    },
    {
      "id":"a3","form":"EVENT","p":"accepted_individually",
      "roles":{
        "agent":{"ref":"reviewer"},
        "readings":{"collection":{
          "v1":{"part":["a1","v1"]},
          "v2":{"part":["a1","v2"]}
        }}
      },
      "e":["reply_1"]
    },
    {
      "id":"a4","form":"EVENT","p":"challenged",
      "roles":{
        "agent":{"ref":"reviewer"},
        "target":{"atom":"a2"},
        "reason":"Calibration alone is insufficient for joint use of the readings."
      },
      "e":["reply_2"]
    }
  ]
}
```

**Expected reconstruction.** Gauge 7 gave readings of 119 and 121 Pa. Under the commission’s first decision, a successful calibration would allow the pair to be used together. The reviewer accepted each reading and disputed whether calibration alone sufficed. The log provides no calibration outcome. The calculation itself has no asserted occurrence here.

The predicates distinguish permission to use the readings together from acceptance of each reading separately. The collection identifies the inputs; it does not determine the scope of either judgment. A separate sentence supports `a3`. If the reviewer had stated only the objection, `a3` would be unwarranted. The literal `reason` records the grounds for the objection. Treating those grounds as a separate rule would require a supported logical formulation.

### Reading after revision

Here is the later decision as an additional root in a view that can also show the old one. `rule_2` identifies the revised minutes, version 2, item 7. The system records the documented succession of the two decisions and their sources. The new condition concerns a repeat measurement with the same gauge.

```json
{
  "id":"a5","form":"CONDITIONAL","by":{"ref":"commission"},
  "if":{
    "form":"COMPOUND","op":"AND","args":[
      {"form":"EVENT","p":"passed_calibration","roles":{"instrument":{"ref":"gauge_7"}}},
      {"form":"EVENT","p":"repeat_measurement","roles":{"instrument":{"ref":"gauge_7"}}}
    ]
  },
  "then":{
    "form":"EVENT","p":"use_jointly_for_calculation","mode":"permitted",
    "roles":{"readings":{"collection":{
      "v1":{"part":["a1","v1"]},
      "v2":{"part":["a1","v2"]}
    }}}
  },
  "e":["rule_2"]
}
```

| Question | Required result |
|---|---|
| What did the reviewer dispute? | Follow `a4 → a2`. The first decision cites calibration alone. The second requirement came later |
| Which decision refers to the same readings? | Both `a2` and `a5`. Sharing the two targets does not make the decision revisions equivalent |
| What if a new packet uses `a2` for the revised rule? | Rebind the historical target to its own handle in that packet and rewrite the local reference accordingly. If it cannot be resolved, report an incomplete historical read |
| What if the source only names the commission document? | Bind the identifiable document version as an object when warranted. Leave selection of a particular item unresolved |
| Does the objection prove that the reviewer read the original minutes? | It identifies the decision challenged. A claim about personal access to the document requires its own evidence |
| What if a later author quotes only the consequence? | Keep the original conditional frame. For the exact words use the source locator. Neither operation asserts the consequence on its own |

The reviewer challenges the rule, not the two pressure readings. A local `qual` on those readings would miss the target. The proposed `{"atom":"a2"}` uses the same pinned lookup as `part` but selects the entire rule. `decision_17_r1` can label the mapping in commentary; the packet uses `a2`. The revision comes from the mapping, not from parsing an object name. A claim about the decision *document* instead refers to that registered document.

### A smaller, local case

Suppose the log itself says only that the values were checked together. It supplies neither a named decision nor a condition. One local qualification on `a1` can preserve that independent assertion. This is a field excerpt, with `log_pair` pointing to that statement in the log.

```json
{"qual":[{"on":[["v1"],["v2"]],"p":"checked_together","e":["log_pair"]}]}
```

Two separate checks would require two assertions. If a separate verification event matters, an ordinary EVENT with both inputs can represent it. For a unary qualification such as “valid only for sample S”, `on` can identify one binding and a sample role can supply S. Replacing it by a bare condition would lose the asserted restriction. A proposed ATTRIBUTE with a component as its subject would change the current subject grammar. For this case, `qual` preserves the restriction without extending the subject grammar.

<a id="population"></a>

## What all four R3 writers preserved

This teaching packet recodes the two sentences from the actual ACCUM-02/R3 fixture in the **under-consideration** scalar syntax. The original source fixes the city's name and class in the first sentence. `s1` supports the 1900 binding and `s2` the 1950 binding. `accum01.fixture.norven` is the supplied controlled ID. The admitted dimensionless count convention is `unit:"1"` and here the demographic population identifies the counted entities.

```json
{
  "source": ["S1", "v1"],
  "atoms": [
    {"id":"a1","form":"ATTRIBUTE","p":"name","roles":{"subject":{"ref":"accum01.fixture.norven"}},"v":"Norven","e":["s1"]},
    {"id":"a2","form":"ATTRIBUTE","p":"type","roles":{"subject":{"ref":"accum01.fixture.norven"}},"v":"city","e":["s1"]},
    {
      "id":"a3","form":"ATTRIBUTE","p":"population",
      "roles":{"subject":{"ref":"accum01.fixture.norven"}},
      "v":{"collection":{
        "v1":{"quantity":"10000","unit":"1","ctx":{"applies":{"date":"1900"}},"e":["s1"]},
        "v2":{"quantity":"25000","unit":"1","ctx":{"applies":{"date":"1950"}},"e":["s2"]}
      }}
    }
  ]
}
```

A request for the city’s population in 1950 can read `a3/v2` with its subject, population basis, date, marker and applicable qualifications and alternatives. It can say “Norven had 25,000 inhabitants in 1950.” The names of historical population components differed across all four writers. Keep the correspondence from `1900`, `reading_1900`, `population_1900` or `p1900` to this view's `v1` for the respective inputs. The date comes from `ctx.applies`. The inverse control retains the original keys separately. Historical R3 used `parts` and tagged scalar cells.

### Two observations made at the same time

In this authored example a survey log lists two positions in a shared coordinate frame at 12:30. Assume an admitted degree unit called `degree`. Here `s1` and `s2` each support one complete pair, including its time and frame. The following is the value of the survey's position ATTRIBUTE.

```json
{
  "collection": {
    "v1": {"record": {
      "latitude": {"quantity":"55.75","unit":"degree"},
      "longitude":{"quantity":"37.62","unit":"degree"}
    }, "e":["s1"]},
    "v2": {"record": {
      "latitude": {"quantity":"56.12","unit":"degree"},
      "longitude":{"quantity":"38.41","unit":"degree"}
    }, "e":["s2"]}
  },
  "ctx":{"observation_time":{"time":"12:30"},"reference_frame":"WGS 84"}
}
```

A request for observation `v2` retrieves 56.12° and 38.41° with their functions, frame, time and support. This member key conveys no ranking or temporal order. A request for its latitude can select `v2/latitude` while keeping the observation frame. A query for **all** latitudes at 12:30 finds both observations. Matching fields solely by time would also allow the pair 55.75° and 38.41°, which the source never stated. Shared time can constrain both observations without defining their identity. When a survey station or individual instrument has a continuing identity across observations, register that object separately and bind its reference at the appropriate site.

## Scientific values and source notation

The JSON blocks below occupy the value field of an ATTRIBUTE. The outer property, subject and documentary binding are described for each case. The named scalar spellings, `exactness` and removal of repeated calendar precision are **under consideration**. The first three cases use published primary material. The last case uses an authored sentence so that the intended mathematical reading can be checked exactly.

### 1. An exact value fixed by a definition

The 26th CGPM's Resolution 1 of 2018 fixes the numerical value of the unperturbed ground-state hyperfine transition frequency of caesium-133 in hertz. The revised definitions took effect on 20 May 2019. The source locator is the first item of the operative decision, together with the passage giving its effective date. BIPM also identifies the value as exact in the first row and accompanying explanation of its defining-constants table. [CGPM Resolution 1](https://www.bipm.org/en/committees/cg/cgpm/26-2018/resolution-1) · [BIPM defining constants](https://www.bipm.org/en/measurement-units/si-defining-constants)

```json
{"quantity":"9192631770","unit":"hertz","exactness":"exact"}
```

In this example the controlled reference context supplies an admitted unit identified by `hertz`. The assertion concerns the defined SI value for that particular transition. In an evidence-backed packet a supplied marker would resolve to the definition in the cited version. The 2018 decision, the 2019 start of applicability and a particular clock's observation time occupy three different bindings. A query about an individual clock reading requires evidence of the measurement.

### 2. A dimensionless value with published standard uncertainty

In the 2022 CODATA adjustment the fine-structure constant has the numerical value 7.2973525643 × 10⁻³. NIST SP 961, May 2024, gives a parenthesized uncertainty of 11 in the last displayed places. Its header specifies a one-standard-deviation convention. One unit in the last displayed place is 10⁻¹³ after applying the exponent, giving an absolute standard uncertainty of 1.1 × 10⁻¹². The locator includes both the fine-structure-constant row and the uncertainty convention in the header. [NIST SP 961, 2022 adjustment](https://physics.nist.gov/cuu/pdf/wall_2022.pdf)

```json
{"quantity":"7.2973525643e-3","unit":"1","uncertainty":"1.1e-12","ctx":{"uncertainty_basis":"one standard deviation"}}
```

The enclosing binding identifies the fine-structure constant. The term `uncertainty_basis` records what the uncertainty number measures. Unit `"1"` carries the dimensionless magnitude. Noopedia can use the same unit token for a count when the property and its arguments identify counted entities. A reconstruction should preserve the stated numerical uncertainty. Adding `mode:"uncertain"` would introduce a separate claim about epistemic stance. An experimental confidence interval would additionally require its stated coverage and construction.

### 3. Calendar detail, approximation and incomplete endpoints

The Library of Congress EDTF specification illustrates three readings in Level 1, “Qualification of a date (complete)”. Its second example `2004-06~` denotes approximately June 2004. The year-month lexeme identifies the calendar detail. The tilde supplies the additional approximation. This attests to the meaning of the notation in the specification. It supplies no historical event that occurred in that month. [EDTF specification, 2019-10-08 edition, Level 1](https://www.loc.gov/standards/datetime/edtf.html)

```json
{"date":"2004-06","exactness":"approximate"}
```

Other locators on the same page test the boundary of this encoding.

| Published example | What a reader must recover | Candidate handling |
|---|---|---|
| Level 1, “Extended Interval”, examples 1 and 7, `1985-04-12/..` and `1985-04-12/` | The first leaves the end open. The second explicitly gives an unknown end. Both begin on the same stated date | Bind the start once per interval. A record can carry `end_status:"open"` in the first reading or `end:{"unknown":true}` in the second. Preserve the source notation. In particular, an open specification does not establish that an event lasts forever |
| Level 2, “Qualification”, group example 2, `2004-06~-11` | Approximation qualifies the year and month, while the day-of-month remains 11 | A whole-date approximation would change scope. Retain the scheme and notation together when constituent-level semantics lack a reviewed encoding |

```json
{"record":{"scheme":"EDTF Level 2","notation":"2004-06~-11"}}
```

This last value preserves the expression for a reader familiar with the named scheme. Automatic date comparisons require an interpretation capable of respecting the component qualifier. A generic quantitative `range` would lose both calendar detail and the distinction between an open and an unknown endpoint.

### 4. An exact fraction and a symbolic constant

**Authored source.** “The assigned share is exactly one third. The second coefficient is π, the ratio of a circle's circumference to its diameter in Euclidean geometry.” The two coefficients have different bindings.

```json
{"record":{"notation":"1/3","numerator":{"quantity":"1","unit":"1","exactness":"exact"},"denominator":{"quantity":"3","unit":"1","exactness":"exact"}}}
```

The numerator and denominator are independently addressable. This example's fraction reading comes from the source notation and the meanings of those two field names. The general record parser preserves the association. An arithmetic consumer needs the corresponding fraction interpretation and a nonzero denominator.

```json
{"record":{"notation":"π","definition":"ratio of circumference to diameter for a circle in Euclidean geometry"}}
```

A pre-existing, aligned object for π could also be used as a referent. The exact coefficient survives without rounding it to a finite decimal. Equality testing across different symbolic expressions would require additional mathematical semantics. These two examples support retaining structured notation while evaluating any future exact-arithmetic requirement separately.

### Reproducible checks on these six fragments

The six JSON blocks were decoded with duplicate-key rejection and checked offline against their expected constructor, payload fields, decimal lexemes and associations. The following comparisons make the scope of the checks explicit.

| Check | Expected observation |
|---|---|
| Value and unit | The SI block contains the integer 9192631770, unit ID `hertz` and explicit exactness. The CODATA block contains the distinct dimensionless unit token |
| Last-place uncertainty | `Decimal("11") × Decimal("1e-13")` equals the encoded uncertainty. The coefficient's original mantissa and exponent survive JSON readback |
| Date scope | The calendar block retains 2004, month 06 and whole-date approximation. The EDTF Level 2 record preserves the exact tilde position |
| Exact fraction | Constructing a fraction from the two integer constituents yields 1/3. Multiplying a finite decimal approximation 0.3333333333 by three yields 0.9999999999 |
| Symbol | The π block preserves the Unicode character and its source-specified definition together |

These are checks of illustrative values and exact arithmetic. End-to-end evidence admission, registry resolution and reader quality require separate measurements.

<a id="modal-ownership"></a>

## What did the source deny?

A print archive illustrates how to check the scope of a denial. The following **controlled variants** use the same object bindings. Each belongs to a different authored source. In each source a second sentence also assigns another print to a series. That sentence must survive the change unchanged.

| Content of the first sentence | Required interpretation |
|---|---|
| It is possible that Vera owns print P371. | Possible ownership |
| It is possible that Vera does not own print P371. | Possible non-ownership |
| It is not possible that Vera owns print P371. | Denial of possible ownership |
| It is not possible that Vera does not own print P371. | Denial of possible non-ownership |

The two excerpts below are first roots from different packets. The references denote Vera and print P371. The local marker `s1` belongs to the corresponding source version. Here is the second variant in the table, with a sign inside possibility.

```json
{
  "id": "a1",
  "form": "RELATION",
  "p": "owns",
  "roles": {
    "owner": {
      "ref": "re4ace1dfe147e6"
    },
    "property": {
      "ref": "r3de8ab000c5469"
    }
  },
  "mode": "possible",
  "polarity": "negative",
  "e": [
    {
      "at": "s1",
      "text": "It is possible that Vera does not own print P371"
    }
  ]
}
```

Here is the third variant. The complete possibility is the operand of `NOT`.

```json
{
  "id": "a1",
  "form": "COMPOUND",
  "op": "NOT",
  "args": [
    {
      "form": "RELATION",
      "p": "owns",
      "roles": {
        "owner": {
          "ref": "re4ace1dfe147e6"
        },
        "property": {
          "ref": "r3de8ab000c5469"
        }
      },
      "mode": "possible"
    }
  ],
  "e": [
    {
      "at": "s1",
      "text": "It is not possible that Vera owns print P371"
    }
  ]
}
```

The original experimental reader recorded the inner denial but still generated the positive sentence. After a targeted repair it distinguished all four readings for each of twenty inputs. `results/scope_trial.json` in the [R2 experiment package](RESEARCH_TESTS_AND_RESULTS.md#r2-studies) records the source, packet and output. The result concerns this reader on these inputs; the grammar is unchanged.
