# Noopedia — Open Object Types and the Knowledge Tree

**Design status · 9 December 2026 · R5.** The [structural model](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#atomic-object-identity-and-classification) retains five atom forms, ten [broad templates](reference/NOOPEDIA_2_TEMPLATE_SYSTEM_V2_UPDATED.md#templates-as-research-editor-and-display-profiles) and fourteen [conceptual layers](reference/NOOPEDIA_2_LAYER_MODEL_V2_UPDATED.md). It classifies the degree Celsius as `TECH / measurement_unit`. The remaining type assignments, the classification of knowledge domains, the example predicates and the navigation rules are proposals.

A type describes what an object is. A domain identifies a field in which it is studied. Representing domain membership as a relation between objects would allow the Knowledge Tree to reuse the same assertions, evidence and revision history as other views.

## 1. Complementary dimensions of organization

| Dimension | Question | Example for Celsius |
|---|---|---|
| Object identity | Which referent? | `id: 45654`, `lid: celsius` (illustrative identifiers) |
| Broad template | What broad subject of perception and inquiry? | `TECH` |
| Concrete object type | What specifically is the object? | `measurement_unit` |
| Knowledge domains | In which fields of knowledge is it studied? | Metrology; thermodynamics (illustrative links) |
| Atom form | How is an individual unit of knowledge structured? | ATTRIBUTE for a name; RELATION for unit magnitude |
| Fourteen layers | Along which dimensions is knowledge situated, interpreted, accessed and explored? | Temporal naming history; related units; scientific evidence; localized names |

A concrete type specializes a template without changing the grammar used to store knowledge. The Knowledge Tree supports cross-disciplinary navigation without adding a template or layer.

## 2. Preliminary open catalog of concrete object types

The seed catalog pairs possible types with default templates. Its English labels are candidate identifiers, distinct from localized display names. A default association does not establish the classification of any particular instance.

| Template | Preliminary concrete types |
|---|---|
| `BIO` | `person`, `fictional_character`, `mythological_character`, `individual_animal` |
| `CHRONOS` | `historical_event`, `battle`, `war`, `revolution`, `discovery`, `expedition`, `election`, `treaty_signing`, `historical_period`, `competition` |
| `TOPO` | `city`, `country`, `region`, `continent`, `ocean`, `sea`, `river`, `lake`, `mountain`, `island`, `building`, `planet`, `star`, `natural_satellite`, `asteroid`, `comet`, `galaxy` |
| `LOGOS` | `concept`, `scientific_theory`, `hypothesis`, `philosophy`, `religion`, `ideology`, `mathematical_concept`, `theorem`, `scientific_law`, `legal_norm`, `language`, `knowledge_domain`, `methodology` |
| `TECH` | `measurement_unit`, `measurement_scale`, `physical_constant`, `chemical_element`, `chemical_compound`, `material`, `species`, `biological_taxon`, `anatomical_structure`, `technology`, `mechanism`, `algorithm`, `software`, `protocol`, `standard`, `device_type`, `vehicle_type`, `currency` |
| `ART` | `novel`, `poem`, `short_story`, `painting`, `sculpture`, `film`, `musical_work`, `opera`, `theatrical_work`, `architectural_work`, `video_game`, `photographic_work` |
| `ORG` | `state`, `company`, `government`, `political_party`, `university`, `research_institute`, `military_organization`, `international_organization`, `religious_organization`, `association`, `museum` |
| `ETHNOS` | `ethnic_group`, `nation`, `culture`, `civilization`, `language_community`, `tribe`, `diaspora`, `subculture` |
| `PHENOMENON` | `physical_phenomenon`, `chemical_process`, `biological_process`, `astronomical_phenomenon`, `geological_process`, `weather_phenomenon`, `climate_phenomenon`, `disease`, `epidemic`, `economic_process`, `social_process`, `psychological_phenomenon` |
| `ARTIFACT` | `manuscript`, `historical_document`, `archaeological_find`, `historical_artifact`, `scientific_instrument`, `individual_vehicle`, `spacecraft`, `coin`, `relic`, `fossil`, `biological_specimen` |

The catalog is a starting point for research, not a mandate to populate every type or automatically register its instances. Several types are deliberately left as candidates for review: `country` as a geographic referent versus `state` as organized political agency; a `building` as a spatial referent versus an `architectural_work` or a particular material object; `species` versus `biological_taxon`; a disease as a class of phenomena versus a particular illness episode; a `fossil` or `biological_specimen` as an individual material evidence object, not necessarily a human-made artifact. Resolve identity and relevant classification from the actual referent and evidence, not from a word alone. Do not duplicate an object merely because it supports several views. Distinct referents, where established, can be separate linked objects. No final hierarchy or unique-parent constraint on concrete types is asserted here.

### 2.1 Classification and admission

[Object admission](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#atomic-object-identity-and-classification) requires separate classification atoms for the broad template and the specific type. A materialized `template` or `type` projects the selected admitted atoms; editing the projection would create a competing assertion. A packet-local declaration only makes a referent addressable within that scope.

Registered units are ordinary typed objects. Type objects can themselves have names, classifications, definitions and relationships expressed as atoms. How to register the initial types, select authoritative classifications and assign global identifiers remains open. The seed catalog records no registrations.

New concrete types may be registered when actual objects or research questions warrant them. Use the general object registration and typed-reference mechanism being investigated for UNITS; do not silently create a new type while editing an ordinary atom or accepting model output. Unresolved or ambiguous candidates retain their source and RAW representation. Adding a concrete type does not by itself require adding a template, layer, atom form, or domain-specific atom grammar.

### 2.2 Research questions and default profiles

The broad template preserves the general logic of inquiry. Its concrete type specializes the applicable questions, editor controls and default presentation. All profiles operate on the same knowledge atoms. A profile is a source of questions, not of unsupported answers or mandatory empty fields.

| Profile | Example research/editor controls | Default presentation |
|---|---|---|
| `TECH / measurement_unit` | Names, symbols, applicable quantities, definitions, unit relations and evidence; select existing compatible units from UNITS | Localized unit card, equations, related units and history |
| `TECH / chemical_element` | Atomic number, mass, isotopes, physical and chemical properties, conditions, evidence | Element card, periodic table, isotope table |
| `BIO / person` | Names, life events, roles, places, works, sources | Biography with timeline and relationships |
| `TOPO / city` | Names, coordinates, boundaries, population with dates, jurisdiction and evidence | Map, overview, dated statistics |
| `ART / painting` | Names, creator, date, technique, dimensions, subject and evidence | Artwork description, image, history and related objects |
| `LOGOS / knowledge_domain` (proposed) | Names, definition, subject of study, related disciplines, disciplinary classification and evidence | Domain overview and navigable relationships to fields and objects |

These are illustrative profiles, not implemented editors or required per-type field lists. Any supported knowledge outside the default profile remains admissible in the common grammar. A change of profile must not rewrite or discard unrelated knowledge.

### 2.3 Worked identity distinctions: Celsius and the thermometer

| Referent | Example profile |
|---|---|
| Degree Celsius, the unit | `TECH / measurement_unit` (established classification) |
| Celsius temperature scale | `TECH / measurement_scale` |
| Thermometer as a device kind | `TECH / device_type` |
| A particular historical thermometer | `ARTIFACT / scientific_instrument` |
| Anders Celsius, the individual | `BIO / person` |
| Thermal expansion as a phenomenon | `PHENOMENON / physical_phenomenon` |
| Metrology as a field of knowledge | `LOGOS / knowledge_domain` |

The example profiles other than the unit itself are provisional. Related facts may be reused across several views without duplicating their semantic content. The unit definition remains knowledge about the unit; a temperature value in an atom about water refers to that unit rather than copying the definition.

## 3. Knowledge Tree: domains as objects and domain links as atoms

The original architecture envisages a **14-Domain Knowledge Tree** for Noo-View, distinct from the **fourteen layers**. References survive in the [Core Architecture Brief](reference/NOOPEDIA_2_CORE_ARCHITECTURE_BRIEF_UPDATED.md) and [Template System](reference/NOOPEDIA_2_TEMPLATE_SYSTEM_V2_UPDATED.md). The complete original domain taxonomy is not present in the R4 documentation snapshot used for this revision. Preserve that historical reference and recover its actual domain list before deciding on a seed hierarchy. The number fourteen in the original Knowledge Tree is not evidence that the domains correspond to the fourteen layers, or that no further disciplines can be added.

Under the proposal a knowledge domain is an ordinary object, provisionally `LOGOS / knowledge_domain`. Its multilingual names, classification, definition, subject of study, history and relationships can be expressed as atoms. Objects of any template can refer to the same domain.

A RELATION atom can associate a referent with a domain or one domain with another. A navigation tree or index projects selected relations. The atoms remain authoritative for the underlying claims.

### 3.1 Illustrative worked atoms

These examples are individual roots in the [common profile](ATOM_SPECIFICATION.md). Assume the object identifiers used below resolve in the supplied context and each cited marker supports its own domain link. Classification predicates `template` and `type` have a separate function. `parent` below names the broader discipline in a particular taxonomy.

`s_domain_1`, `s_domain_2` and `s_domain_3` stand for illustrative evidence in a specified version. Mechanical checks here cover structure only. These illustrations confer no actual registration or admission.

**A relation from the Celsius object to a field of knowledge:**

```json
{
  "id": "a12",
  "form": "RELATION",
  "p": "studied_in",
  "roles": {
    "subject": {"ref": "celsius"},
    "domain": {"ref": "metrology"}
  },
  "e": ["s_domain_1"]
}
```

**A relation from the same object to another field, where supported:**

```json
{
  "id": "a13",
  "form": "RELATION",
  "p": "studied_in",
  "roles": {
    "subject": {"ref": "celsius"},
    "domain": {"ref": "thermodynamics"}
  },
  "e": ["s_domain_2"]
}
```

**An illustrative relation between knowledge domains:**

```json
{
  "id": "a14",
  "form": "RELATION",
  "p": "subdomain_of",
  "roles": {
    "subject": {"ref": "thermodynamics"},
    "parent": {"ref": "physics"}
  },
  "e": ["s_domain_3"]
}
```

The links express different knowledge: a field that studies a referent, and a disciplinary subdivision. Neither is identical to `instance_of` for the concrete object type. A connection to a subject does not automatically make that subject a knowledge domain. A generated topic recommendation is not yet a supported domain association. The domain predicates and the rules for accepting a domain assignment are under consideration. Every admitted object requires supported template and type atoms. Its domain assignment may be absent.

### 3.2 A graph with tree-shaped navigation

Disciplines may overlap or be interdisciplinary. A field may have several warranted parent links in different classifications, and an object may be associated with several domains. Do not force a single parent, merge disciplines on name similarity alone, or manufacture a root merely to satisfy the visual tree. Preserve the provenance, scope and history of competing disciplinary classifications.

Illustrative navigation, not a proposed replacement for the original 14-domain catalog:

```text
Physics
├── Mechanics
├── Thermodynamics
└── Optics

Metrology ─────┐
               ├── studies / is relevant to Celsius
Thermodynamics ┘

Biophysics ── interdisciplinary links to Biology and Physics
```

A tree view selects hierarchical relations from the graph. Related fields need not be parents. If a view infers membership through an ancestor, distinguish that inference from directly sourced membership. The view must accommodate multiple parents and cycles without rewriting the underlying claims. The relation semantics and traversal policy remain open.

### 3.3 Knowledge Tree across all ten templates

A field may be explored through subjects of all the existing broad templates. For example, a Physics view may include people (`BIO`), experiments or discoveries (`CHRONOS`), research locations (`TOPO`), theories (`LOGOS`), units and instruments as kinds (`TECH`), relevant creative works (`ART`), research organizations (`ORG`), relevant cultural contexts (`ETHNOS`), physical phenomena (`PHENOMENON`) and particular instruments or manuscripts (`ARTIFACT`). This is illustrative; relevance must be grounded and not inferred for every object merely because an adjacent graph node is relevant.

The original Noo-View concept emphasizes LOGOS and TECH. Exploring domain associations across all templates is a proposed extension of navigation, not a modification of the ten-template definitions or the four historical VIEW filters. Space, Time, Relations and the other layers continue to organize inquiry within and across domains. A Knowledge Tree view therefore preserves the original multidimensional concept rather than reducing knowledge to a flat list of tags.

## 4. Minimal next questions

- Recover the original 14-domain taxonomy; compare its actual concepts with the proposed domain-object model before selecting or extending a seed tree.
- Review the preliminary concrete types against a few real articles across the ten templates. Distinguish missing types, ambiguous referents and errors in classification. Do not build an exhaustive ontology in advance.
- Test a small set of ordinary classification and domain-relation atoms, typed reference validation, localized display, multi-parent navigation and preservation of contradictory or revised domain assignments. Establish a separate explicit basis for editorial classification where it is not a claim made by the extracted source.
- Decide whether domain assignment is mandatory, optional, or derived for particular uses. Do not treat a missing domain as a failed atomization or discard knowledge merely because the classification is unresolved.

These examples illustrate classification and navigation. They provide no empirical test of the taxonomy or of a deployed editor.
