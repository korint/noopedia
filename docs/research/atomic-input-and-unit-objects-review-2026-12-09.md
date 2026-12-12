# Noopedia — Fundamental Atom Review, Atomic Input and Unit Objects (8–9 December 2026)

**Status, 8–9 December 2026.** The studies and offline checks reported here were conducted in isolation. They constitute neither a numbered AM002 campaign nor a formal Stage B decision. AM001 remains frozen and AM002 open. The [object model](../KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#atomic-object-identity-and-classification) and [template and type profiles](../reference/NOOPEDIA_2_TEMPLATE_SYSTEM_V2_UPDATED.md#templates-as-research-editor-and-display-profiles) are design decisions. The supplied implementations test selected properties under the original protocols; they establish no canonical serialization or production migration. For the later R2 working profile, see the [atom specification](../ATOM_SPECIFICATION.md).

## 1. Evidence and reproducibility

The review covers four bodies of evidence: inspection of historical AM001/A1/RT05 records, bilingual water examples and reader judgments, an isolated atomic-input prototype, and an isolated unit-object extension. Original archives and replay commands are not included in this edition.

The original core inspection reports the historical RT05 requirement of at least one B1 unit and one A1 root; the prompt also says not to silently drop source content. This explains a real mismatch with the knowledge-first rule: an isolated “But the day is past” became an ATTRIBUTE of an unspecified day. It may help establish a date with adequate context, but no freestanding atom is required. Likewise an unidentified green leaf supplies no determinate standalone knowledge; identify the referent and applicable context first. Literary expression is not an atomic target. Historical results remain valid only under their original denominators and contracts. A source may legitimately yield zero atoms; do not make B1 or molecular formation a prerequisite.

## 2. Natural atomic boundaries and compactness

The authored water example uses three roots: one structured ATTRIBUTE for approximate boiling (100 °C) and freezing (0 °C) temperatures of pure water under reported standard atmospheric pressure 101.325 kPa, a CONDITIONAL for boiling when saturated vapour pressure becomes equal to external pressure, and a RELATION for decreasing boiling temperature with decreasing external pressure. The limitation on aqueous solutions qualifies both values. Keep individual evidence and shared context addressable. This is a legitimate grouping, not a universal mandate or proof of a unique partition. The earlier independent EN/RU extractions used five and six roots respectively; the compact three-root version was authored by the reviewing model. Five fresh readers each received one representation and wrote both languages; the main temperature, pressure, mechanism, dependency and solution qualification survived in all ten outputs. Some readers restored implied semantics from background knowledge: the RU `=` lost the transition to equality, and the EN dependency left the common liquid implicit. Reader fluency does not prove that the bindings were represented.

For the real botanical `B2/a46`, the source supplies general leaf-side terminology (`adaxial surface`/`adaxis`, `abaxial surface`/`abaxis`), attributed to botanists; it establishes no colour, season or species. The report favors a structured ATTRIBUTE of terminology (or separate relations if warranted), rather than using COMPOUND merely for two properties. A genuine COMPOUND can preserve `NOT(AND(A,B))`, which is not equivalent to separately denying A and B. In a separate synthetic specimen example, one attribute can describe surfaces and seasons while keeping source grounding and conditions per component. Unspecified autumn colour on the lower surface is not filled in.

### Measured water packet sizes (UTF-8 compact JSON)

English source 427 bytes; Russian source 791 bytes. Complete packages and actual reconstruction inputs are distinct from source text, atom-only sizes and tool/LLM message envelopes. The baseline prototype comparison reuses the supplied source maps; figures are not a general corpus compression result.

| Representation | Complete comparable package (B) | Actual reader JSON (B) |
|---|---:|---:|
| AM001 EN | 2,178 | 1,842 |
| A1 EN | 4,256 | 2,990 |
| Authored compact water EN | 1,143 | 807 |
| Earlier independent EN | 1,565 | 1,229 |
| Earlier independent RU | 4,063 | 2,699 |
| New common-profile independent EN | 1,749 | 1,413 |
| New common-profile independent RU | 1,833 | 1,497 |
| New EN after separate semantic correction | 1,704 | 1,368 |

The authored water reader input is 73.0% smaller than A1, but 1.89 times the English source. The new independent EN reader input is 52.7% smaller than A1 and 75.1% larger than the specialized authored compact candidate. The same comparison includes evidence/structure as specified in the respective report; no historical SQLite reader run for the first water review is implied. Measure real reader inputs, not merely pretty JSON or repeated hashes. No minimum atom count or mandatory smaller-than-source condition follows. A compact common profile is promising, not the final format.

## 3. Input prototype and validation

The Python/SQLite prototype uses one packet grammar (`SPEC.md`) with `source`, `atoms`, optional local object declarations, five form-specific shapes, named components, evidence, scoped context and logical structure. It reuses historical exact-decimal and normalization functions rather than replacing them; AM001 schema replay validated five water atoms, and the earlier A1 graph replay validated five roots and resolved three exact uses. Missing binding and normalized decimal comma controls were rejected. A canonical magnitude is a decimal string (`"101.325"`, not `"101,325"`); preserve approximation, source precision, unit, unknown and conditions independently. JSON duplicate keys, malformed values/references, cycles and evidence ranges have mechanical tests. `invalid_format` is not an atom form. Raw capture precedes validation, stores exact bytes and context, and can be retried without erasing the original. The 85-byte truncated candidate was preserved; an unsupported claim changing 100 to 800 passed structural validation, demonstrating the semantic boundary.

Independent EN/RU atomizers produced structurally valid new-profile packets on the first attempt under instructions explicitly asking them to group the temperatures. Their numeric cells matched and the criterion preserved transition to equality. Both left the common liquid implicit in the pressure-decrease rule. A separate authored correction encoded that binding using existing roles and passed the same validator. This supports expressibility, not autonomous stable boundary choice or general semantic equivalence.

A partial freezing-point reader recovered pure water, approximate 0 °C, 101.325 kPa, the applicability qualification and evidence from the selected Russian record, without receiving the boiling value. In the synthetic leaf specimen L7, partial reading recovered yellow on the mature upper leaf surface in autumn. A second version changed that observation to copper colour; old version/snapshot selection returned the old yellow observation while unchanged summer observations and evidence matched. No autumn observation was invented for the lower surface. The five forms were exercised across physical quantities, botanical observations/terminology, dated event, geographical relation and scoped logical negation. Native cross-source identity, human editor behavior and final object-contained address format were not tested.

**Replay in this documentation revision:** water verification (internal) passed and reproduced the size table; input verification (internal) passed all 49 tests, 7 admissions, 12 exact readback views and the size table. SQLite connection ResourceWarnings on the local Python 3.13 replay are noted, without repair or changed test status. No fresh model call was made.

## 4. Units as ordinary knowledge objects

The study represents five unit definitions (degree Celsius, kelvin, pascal, metre and second) with the existing ATTRIBUTE and RELATION forms. The archive pins selected definitions from the BIPM SI Brochure, 9th edition v4.01, and Russian naming evidence from GOST 8.417–2024. The design assigns the degree Celsius the stable identifier `celsius` and the classification `TECH / measurement_unit`. The experiment selected `measurement_unit`. It did not test the broad template `TECH` or the requirement to record both classifications.

| Knowledge | Recovered from worked atoms |
|---|---|
| Celsius | Equal unit magnitude to kelvin; Celsius temperature origin corresponds exactly to 273.15 K; exactly 1 °C as a point = 274.15 K, whereas a rise of 1 °C = 1 K. |
| Kelvin | Fixed Boltzmann constant exactly 1.380649 × 10⁻²³ J/K. |
| Pascal | Pressure and stress; 1 Pa = 1 N/m² = 1 kg·m⁻¹·s⁻² with each exponent bound to its factor. |
| Metre | Fixed speed of light in vacuum exactly 299,792,458 m/s; relation to the second. |
| Second | Fixed frequency of the unperturbed ground-state hyperfine transition of caesium-133 exactly 9,192,631,770 Hz; Hz = s⁻¹. |

A single fresh reader recovered all five definitions and correctly distinguished the Celsius point and difference. The deterministic check verified exact defining magnitudes, ordered operands, two pascal decompositions, 67 scientific roots, 13 selected unit objects (including supporting units) and all 20 typed unit occurrences in the BIPM packet. The unit resolver can select one unambiguous correctly typed object from pinned identity/naming atoms. `celsius`, `Celsius` (approved input alias), `°C`, `градус Цельсия` normalize to `celsius`. `celsium` is rejected with a path and retained original bytes; `K` resolves to kelvin whereas `k` in the selected data denotes the Boltzmann constant and fails a measurement-unit check. Ambiguous tokens, wrong type, conflicting classifications and unselected aliases fail. Do not globally case-fold unit symbols or conflate Cyrillic and Latin lookalikes. Unit definitions and names remain atomic, with a derived selected lookup rather than a hardcoded scientific ontology.

**Additional offline verification:** resolver replay (internal), 10 tests (internal) passed. The previous report's independent source-PDF verification is reported in its archive; the optional original-PDF verification was not repeated here. The selected dictionary version is recorded externally in the demonstration, not yet in every historical snapshot receipt. The unit resolver does not itself establish whether a magnitude is a point or a difference, calculate arbitrary conversions, infer dimensional algebra or resolve global cross-source identity.

**Negative applicability diagnostic (separate documentation replay):** actual result (internal). The ordinary hook accepts `pascal` as a known measurement-unit object in `freezing_point`; an explicit `resolve_unit_for` check rejects that pair for `celsius_temperature`. Reuse the latter check wherever quantity kind is explicitly established. Do not infer quantity kind merely from a free property name. Unit existence/type, applicability and scientific truth are distinct. No code change was made.

<a id="5-owner-decisions-and-remaining-experiments"></a>
<a id="5-project-decisions-and-remaining-experiments"></a>

## 5. Design decisions and remaining experiments

Each object has a technical identity. Atoms express names, symbols and the two required classifications: broad template and specific type. The [ten templates](../reference/NOOPEDIA_2_TEMPLATE_SYSTEM_V2_UPDATED.md) and [fourteen layers](../reference/NOOPEDIA_2_LAYER_MODEL_V2_UPDATED.md) organize inquiry across domains without imposing ten storage schemas. See [unity without loss of organization](../PROJECT_DESCRIPTION_AND_PHILOSOPHY.md#unity-without-loss-of-organization).

In the proposed editor, `TECH / measurement_unit` guides the default controls and display. `UNITS` is a lookup derived from selected atoms. Selecting a unit differs from registering a new object or alias. Technical indexes, receipts, version logs, access controls and source custody serve the infrastructure. These [design decisions](../DOCUMENTATION_STATUS_AND_DECISIONS.md) do not imply that the interface was tested or deployed.

A proposed study would extract knowledge independently from full encyclopedia articles on the degree Celsius in different languages. It would test subject identity, distinguish equivalent, complementary and conflicting knowledge, and reconstruct accounts in each language from one selected set of accumulated atoms. Test mandatory classification/name atoms, a minimal bootstrap/registration policy for types and units, alias authority with receipt pinning, and quantity-applicability checks on explicit roles. Check that the editor and display derive from selected atoms without introducing parallel authoritative properties or restricting extraction to predefined slots. The supplied studies did not perform complete multilingual atomization of the Celsius articles. This proposal does not authorize a new study.

### Source-version coverage (exploratory)

A future source-level assessment might estimate the fraction of independently identified extractable knowledge that is extracted, valid and grounded, retained only in RAW or missed. Separately assess whether a source adds new knowledge, confirms, refines or contradicts what already exists, allowing overlapping categories as appropriate. Source contribution to an atom need not sum to 100% across sources, since independent sources can each support it fully. Do not confuse byte/text coverage, number of atoms, density of literary meaning or number of citations with knowledge completeness. A source with no extractable knowledge has no nonzero denominator; do not mark it a failure. Record estimates as estimates and measured fractions only against a justified obligation set. Prefer source-version or derived assessment metadata over mandatory duplicated atom fields. This is a question for research, not a new schema/measurement subsystem.

**Limits:** these small, partly familiar, prompted or authored examples do not demonstrate general stable atomization, global entity identity, correctness of automatic semantic extraction, complete scientific definitions, universal unit conversion, UI operation, or native deployment. The five forms and compact candidate used in these trials provided a reference for further testing. The trials did not settle the serialization.
