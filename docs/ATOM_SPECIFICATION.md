# Noopedia atom specification

**R2 working specification · 12 December 2026 · second review.** Use this profile to write and interpret the examples in this edition. Its requirements apply within the profile. The [decision record](DOCUMENTATION_STATUS_AND_DECISIONS.md#atom-specification-review) distinguishes established principles from proposals: the named scalar spellings, `exactness`, shared attribution, local role annotations and the whole-atom reference `atom` remain under consideration. RC1 retains its separate supervised experimental contract.

**Knowledge → Atomization → Accumulation → Retrieval → Reconstruction**

An atom represents a meaningful unit of knowledge. A series of observations can form one atom if each observation remains separately addressable with its context and support. Several articles can reuse that atom. Contextual objects can have atoms of their own; molecules are optional groupings. The five expression forms are fixed, while predicates, roles and other semantic terms can extend to new domains.

```json
{"id":"a1","form":"ATTRIBUTE","p":"name","roles":{"subject":{"ref":"city_7"}},"v":"Norven","e":["s1"]}
```

In this root expression, `city_7` identifies the city, `name` identifies the property, `"Norven"` supplies its value and `s1` locates support in the supplied document version. The name is a sourced assertion even if a lookup already displays it. The same distinction applies to symbols, classifications and descriptions: technical identifiers locate objects and display labels present selected knowledge. The [ten templates and fourteen layers](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#atomic-object-identity-and-classification) organize inquiry and presentation across the five forms.

## 1. Five fixed shapes

Every expression requires `form`. Every root also requires a unique `id`. In a source packet include `e` at a non-ATTRIBUTE root and cover every ATTRIBUTE binding with its applicable evidence. The table lists every other **required structural field**. The permitted annotations and evidence rules follow below. Reject extra structural fields. Only a root ATTRIBUTE can additionally have `qual`.

| Form | Fields | Meaning and constraints |
|---|---|---|
| `ATTRIBUTE` | `p`, `roles`, `v` | A property or state. `roles.subject` is a bare object reference or a nonempty array of bare object references considered together. Other arguments can distinguish the property’s participants. Exactly one content field `v`. |
| `RELATION` | `p`, `roles` | A relation with at least two named functions. One genuinely symmetric function may instead take an array of bare object references with at least two distinct participants. |
| `EVENT` | `p`, `roles` | An occurrence with at least one named function. A denied occurrence differs from an occurrence with an unsuccessful outcome. |
| `CONDITIONAL` | `if`, `then` | Two nested expressions. The commitment concerns the dependency. Neither branch is thereby established independently. |
| `COMPOUND` | `op`, `args` | `args` is an array of nested expressions. `AND` and inclusive `OR` require at least two operands. `NOT` takes one entire expression. |

Nested expressions omit `id` and `qual`. A rule can be a complete atom. Keep the condition and consequence together. A later objection is another atom if it is independently asserted. A phrase inside a conditional acquires no independent commitment merely because someone wants to quote it.

`p` names the predicate. `roles` maps semantic terms to argument values. Maps of roles and semantic functions must be nonempty and have unique keys. Reuse terms for equivalent meanings, for example `located_in` with `located_entity` and `container`. Neither the article topic, the storage owner nor the grammatical subject substitutes for a missing semantic argument.

## 2. Values

A plain value is nonblank text, a Boolean, or an ordered sequence. An empty sequence must be stated. A nonempty plain sequence contains only text items or only bare object references. Repetitions survive. A position in this sequence has no separate address. Use a collection when members need their own bindings.

For an object in a value position, select **exactly one** of the following keys. A malformed object fails in that shape. Predicate spelling, key order and domain knowledge never select a parser. Additional fields are limited to the constructor’s listed modifiers and annotations permitted at its position.

| Key | Payload and additional fields |
|---|---|
| `ref` | Resolved object identifier |
| `part` | Array containing the root handle and zero or more component keys |
| `atom` | One root handle for a complete expression at a fixed revision. Proposed addition for claims about claims |
| `record` | Nonempty map from distinct semantic functions to values, such as latitude and longitude of one observation |
| `collection` | Nonempty map from `v1`, `v2`, … to repeated values of one function. Optional `order` lists every existing member key exactly once |
| `v` | A plain value with at least one annotation. A structured value accepts its annotations directly |
| `quantity` | Decimal string and required `unit`. Optional `exactness` equal to `exact` or `approximate`, stated `precision` and absolute `uncertainty` |
| `range` | Two decimal strings, required `unit` and `bounds`. Optional stated `precision` |
| `date` | Calendar string. Optional `exactness:"approximate"` |
| `time` | Clock string. Optional `exactness:"approximate"` |
| `unknown` | Literal `true`. Optional `unit` when independently established |

The five final rows use the scalar proposal **under consideration**. The [value rules](ATOM_VALUE_CONSTRUCTORS.md) define allowed lexemes, comparisons, exactness and calendar limits. Numeric tokens and null are excluded. `"2026"`, `{"date":"2026"}` and `{"quantity":"2026","unit":"1"}` preserve three different readings.

Within value content only records and collections recurse into value children. Annotations can separately carry references or context operands at the permitted sites. Maps of functions are separate positions. In `{"record":{"ref":"earth"}}` the field `ref` contains text. In `{"ref":"earth"}` the same key introduces a reference. A sequence, group, address, role list or set of qualifications supplies no implicit logical operator. Use `OR` for an asserted inclusive disjunction. Competing observations can coexist without any source asserting a disjunction.

## 3. Annotations and local qualifications

| Field | Content and target |
|---|---|
| `ctx` | Nonempty map of semantic functions to condition values. A condition constrains the binding at its site |
| `e` | Nonempty list of distinct supplied evidence markers or exact requests of the form `{"at":"s1","text":"Norven"}` |
| `by` | One bare object reference identifying the holder of a commitment |
| `mode` | A semantic term for the holder’s stance or modality, such as `possible`, `believed` or `permitted` |
| `polarity` | `positive` or `negative`. Omission gives the positive reading within the enclosing frame |

Read a single stance as `by(mode(polarity(content)))`, skipping absent operators. Keep it together at one site. Use an outer `NOT` to negate the entire stance. Conditions accumulate along a binding path. Reject implicit overrides. Preserve the frame of a logical operand when retrieving it.

- Expressions and ATTRIBUTE bindings can carry the five annotations subject to the [placement table](ATOM_SCOPE_AND_QUALIFICATIONS.md#1-what-an-annotation-qualifies). Ordinary role arguments can carry `ctx` and `e`. Context arguments can carry `e` alone. Keep the object references in `by`, ATTRIBUTE `subject` and a single symmetric participant list bare. Annotate a plain sequence only as a whole.
- A collection in an ATTRIBUTE groups separate bindings. Give it only genuinely shared conditions and support. A proposed common `by` on the collection applies to each member’s commitment. Put individual modes and signs on the respective members. State a joint proposition explicitly. Use an ATTRIBUTE with a direct collection only as a root in this working profile. Express the intended logical operand explicitly, for instance with `AND` applied to two individual claims. A group inside a role remains an argument of its proposition.
- Optional `qual` is a nonempty array of local assertions on a root ATTRIBUTE. Each has `on`, `p` and its own `e` in a source-bearing view. Optional `roles`, `ctx`, `by`, `mode` and `polarity` belong to the qualification itself. `on` is a nonempty list of distinct relative paths, taken together. Use `[[]]` alone for a whole group and `[["v1"]]` for a direct singleton. Other paths must be nonempty and traverse the actual value. No order of targets assigns roles.
- An independently meaningful decision, event, comparison or rule has its own form and evidence. Use existing references to point to its inputs. Keep `qual` for a local claim about selected bindings. The [committee example](ATOM_WORKED_EXAMPLES.md#committee) uses no `qual`.

## 4. References and history

| Expression | Target |
|---|---|
| `{"ref":"commission"}` | An identified object |
| `{"part":["a1"]}` | The entire **value** of an ATTRIBUTE at the selected revision |
| `{"part":["a1","v2","latitude"]}` | One binding within that value, with its governing context |
| `{"atom":"a2"}` | The whole **root expression**, including its subject or participants, logical structure and stance, at the selected revision. Proposed spelling |

A root handle such as `a2` is short and local to the supplied view. The system resolves it to one root at one fixed revision. A source-bound writer can use roots in its own packet and explicitly supplied historical handles. Those sets must be disjoint. Bind all handles before resolving uses, including forward uses. Resolve a historical reference in its original revision context. A later view can assign fresh handles to the same pinned targets. Two revisions displayed together require distinct handles. Never resolve a reference by looking up the current meaning of an old local name.

`atom` denotes the target expression even when the target is denied, conditional or disputed. It supplies no assertion that the target is true. Separately attached qualifications, support records, document versions and arbitrary subexpressions are distinct targets. An objection to one part of a decision must preserve its stated aspect. A material embedded commitment that cannot stand alone stays in its enclosing scope. A whole-root reference to a series preserves the collection as recorded, with separate member scopes. To discuss just one of its readings use `part`.

`part` traverses actual keys in the ATTRIBUTE value. A direct non-group singleton has an implicit `v1`. A record begins with its real field names. Roles, scalar modifiers, plain-array indices and evidence have no component paths. Reject missing targets and circular value expansion. A link to an assertion names its target without expanding it into the referring value.

Collection keys match `v[1-9][0-9]*`. Allocate `v1`, `v2`, … in source appearance order for fresh repeated bindings. Preserve keys and gaps across later edits. Never recycle retired keys. When a direct value grows into a collection, materialize its original `v1` with all binding-specific context, evidence and stance. Keep only genuinely shared annotations above it. A reference to the old whole remains pinned. Recheck paths after grouping, correction and splitting. Preserve the old reading and record the reviewed correspondence to successors.

## 5. Writing, admission and reading

A single-version candidate contains `source:[DOC,VER]`, an array `atoms` and optionally a nonempty `objects` map. A fresh local object declaration has a `label`, `scope:"local"` and `e`. Declaration-only `ref:"unknown"` can mark unresolved global identity. A mention of a registered object has `label` and `e`. Prevent shadowing. Empty `atoms` means zero represented roots. Assess extraction completeness separately.

Use strict UTF-8 JSON with unique decoded keys and valid Unicode scalar values. Text is nonblank after trimming Unicode whitespace for this test only. Preserve the submitted string. Root handles match `a[1-9][0-9]*`. Semantic terms match `[a-z][a-z0-9]*(_[a-z0-9]+)*`. Apply the case-sensitive ASCII limit `[A-Za-z0-9][A-Za-z0-9_.-]{0,95}` to object IDs, map keys, source IDs, root handles and aliases. The narrower patterns for handles, semantic terms and member keys also apply at their respective positions. Reserve `unknown` as an object-ID sentinel for unresolved declarations. A profile limit failure requires explicit treatment and preservation of the input.

A non-ATTRIBUTE root, declaration and qualification each require their own evidence in a source-bearing representation. Nested expressions may use enclosing support. An ATTRIBUTE needs warrant for every binding, through local or applicable enclosing evidence. Check each explicit marker separately. Keep the original request when localization fails. A reviewed multi-source view uses `atoms`, necessary declarations and an externally supplied support catalog. [Evidence, accumulation and retrieval](ATOM_EVIDENCE_AND_RETRIEVAL.md)

For a source-free prose view provide `atoms` and a `display` lookup for the objects and units in use. Each lookup entry has a display `name` and optional `symbol`. A local referent can have `scope:"local"` and, where established, `global_identity:"unresolved"`. Omit documentary fields only at their structural sites. Unwrap `v` when its last annotation disappears. Preserve semantic fields named `e`. Keep the version, question, coverage and support trail available to the system. Dispatch an excerpt only to a reader that understands its bounds.

Writers and readers use the same [semantic terms](ATOM_SCOPE_AND_QUALIFICATIONS.md#terms). Editors check identity, scope, documentary support and continuity across revisions. They select existing units from the derived UNITS view, filtered by the established quantity kind; registering a new unit is a separate operation. Readers need the meaning of each binding and the coverage of the supplied view. The surrounding system resolves persistent addresses and registry data.

<a id="reading-contract"></a>

## 6. Reading and checking a commitment

**Working clarification from [R2 EXP-01–20](RESEARCH_TESTS_AND_RESULTS.md#r2-studies).** These are obligations on a reading or review. They add no fields to an atom.

1. Establish the task and revision. Resolve each relevant object, expression, component and qualification with its actual function, roles, membership and scope. Check identifiers before display. If two people share a name, preserve their supported distinguishing context or say that the labels alone cannot distinguish them.
2. Recover the complete binding. Read enclosing conditions, stance, logical parents, asserted order and material co-targets. Follow a value reference to its selected endpoint before deciding whether collection restrictions apply. Never transfer a sibling’s conditions or a referenced claim’s truth to the caller.
3. Check what the selected reader can express. When a material combination falls outside its tested scope, provide a more capable reading or withhold the affected answer with a reason. Keep the candidate and original evidence. Silence about a sign, role or condition can invert a valid assertion.
4. Distinguish what the source states, what follows under an identified rule, what is unresolved and what a supported counterexample contradicts. A missing match licenses no negative claim. A count over an excerpt needs an explicit coverage limit. Keep the derivation and the evidence for its premises available separately.
5. Check the final text or other output against the recovered commitments. For an edited assertion test the intended change and everything meant to remain fixed. A system can recognize an inner denial in its data and still print a positive sentence. [Four controlled readings](ATOM_WORKED_EXAMPLES.md#modal-ownership)

Coverage, implementation capability, editorial grouping of possible interpretations and test outcomes stay outside the atom. The [support and retrieval contract](ATOM_EVIDENCE_AND_RETRIEVAL.md) describes the scope of a selective answer.

[Worked packets](ATOM_WORKED_EXAMPLES.md) · [Findings and verification](RESEARCH_TESTS_AND_RESULTS.md#atom-language-review) · [Disposition of the earlier question](ATOM_OPEN_QUESTIONS.md)
