# Noopedia — Open Object Types and the Knowledge Tree

**Status (9 December 2026, documentation revision R5):** conceptual development of the owner-approved ten-template and fourteen-layer framework. The owner requires a preliminary open set of concrete object types and asks that the Knowledge Tree be considered as knowledge represented by atoms linking objects to knowledge-domain objects. The catalog, example predicates, domain classification and navigation rules below are provisional design proposals, not a closed ontology, admitted dataset, executable schema, or newly tested result. `TECH / measurement_unit` for Celsius is an explicit project decision. The five reference atom forms, ten broad templates and fourteen layers are retained unchanged.

Read with [the structural model](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#atomic-object-identity-and-classification), [the template framework](reference/NOOPEDIA_2_TEMPLATE_SYSTEM_V2_UPDATED.md#templates-as-research-editor-and-display-profiles) and [the layer framework](reference/NOOPEDIA_2_LAYER_MODEL_V2_UPDATED.md). The primary research goal remains knowledge → atomization → reconstruction of knowledge, not the conversion of text or the construction of an exhaustive taxonomy.

## 1. Complementary dimensions of organization

| Dimension | Question | Example for Celsius |
|---|---|---|
| Object identity | Which referent? | `id: 45654`, `lid: celsius` (illustrative identifiers) |
| Broad template | What broad subject of perception and inquiry? | `TECH` |
| Concrete object type | What specifically is the object? | `measurement_unit` |
| Knowledge domains | In which fields of knowledge is it studied? | Metrology; thermodynamics (illustrative links) |
| Atom form | How is an individual unit of knowledge structured? | ATTRIBUTE for a name; RELATION for unit magnitude |
| Fourteen layers | Along which dimensions is knowledge situated, interpreted, accessed and explored? | Temporal naming history; related units; scientific evidence; localized names |

These are complementary, not competing classifications. The ten templates retain their conceptual logic as meaningful subjects of human inquiry; the fourteen layers retain their original roles. The open concrete types specialize the templates without creating separate storage grammars. The Knowledge Tree organizes cross-disciplinary exploration; it is not an eleventh template or a fifteenth layer.

## 2. Preliminary open catalog of concrete object types

The following seed catalog is deliberately non-exhaustive. Identifiers are proposed stable English logical labels, not display names. They illustrate possible types and their default broad-template association. Except for the owner-fixed Celsius classification, the list is not a set of approved assignments for all instances. A type is a classification of a referent, not an atom form, a property name, an article section, a domain, or a new storage schema.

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

An admitted knowledge object has mandatory broad-template and specific-type classification atoms under the [owner's existing decision](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#atomic-object-identity-and-classification). A materialized `template` or `type` is a projection of the selected admitted atoms, not a competing editable statement. Specific type objects may themselves carry ordinary naming, classification, definition and relationship atoms. A local declaration supports scoped reference, not complete canonical registration of an object or its type. Registered units are ordinary typed knowledge objects. For example, Celsius retains the separate template and type classifications TECH and measurement_unit. The exact type-object bootstrap, authoritative classification selection and global identifier policy remain open; the seed list is not proof that those objects have been registered.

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
| Degree Celsius, the unit | `TECH / measurement_unit` (owner-approved) |
| Celsius temperature scale | `TECH / measurement_scale` |
| Thermometer as a device kind | `TECH / device_type` |
| A particular historical thermometer | `ARTIFACT / scientific_instrument` |
| Anders Celsius, the individual | `BIO / person` |
| Thermal expansion as a phenomenon | `PHENOMENON / physical_phenomenon` |
| Metrology as a field of knowledge | `LOGOS / knowledge_domain` |

The example profiles other than the unit itself are provisional. Related facts may be reused across several views without duplicating their semantic content. The unit definition remains knowledge about the unit; a temperature value in an atom about water refers to that unit rather than copying the definition.

## 3. Knowledge Tree: domains as objects and domain links as atoms

The original architecture envisages a **14-Domain Knowledge Tree** for Noo-View, distinct from the **fourteen layers**. References survive in the [Core Architecture Brief](reference/NOOPEDIA_2_CORE_ARCHITECTURE_BRIEF_UPDATED.md) and [Template System](reference/NOOPEDIA_2_TEMPLATE_SYSTEM_V2_UPDATED.md). The complete original domain taxonomy is not present in the R4 documentation snapshot used for this revision. Preserve that historical reference and recover its actual domain list before deciding on a seed hierarchy. The number fourteen in the original Knowledge Tree is not evidence that the domains correspond to the fourteen layers, or that no further disciplines can be added.

The proposed development is to represent knowledge domains as ordinary knowledge objects, provisionally `LOGOS / knowledge_domain`. A domain can have its own atomic names in several languages, classification, definition, subject of study, history and relationships to other domains. The same domain identity can be used from all object templates. There is no separate authoritative editable tree of semantic facts alongside these atoms.

The association of a referent with a knowledge domain is itself a unit of knowledge and may be represented by an ordinary RELATION atom. The domain is an identified object, not an unrestricted text tag. Relations among domains are likewise atomic knowledge. A selected navigation tree or domain index may be generated from these relations. No separate atom form is needed.

### 3.1 Illustrative worked atoms

The following examples use the experimental `p`, `roles` and `e` notation for readability. All IDs, role/predicate labels and evidence selectors are illustrative; `s_domain_1`, `s_domain_2` and `s_domain_3` stand for evidence in a properly identified source version or documented classification basis. They are not actual source records or registered semantic signatures. The examples have not been admitted or run through a validator. No binding to a new canonical wire format is implied.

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
  "id": "d1",
  "form": "RELATION",
  "p": "subdomain_of",
  "roles": {
    "subject": {"ref": "thermodynamics"},
    "parent": {"ref": "physics"}
  },
  "e": ["s_domain_3"]
}
```

The links express different knowledge: a field that studies a referent, and a disciplinary subdivision. Neither is identical to `instance_of` for the concrete object type. A connection to a subject does not automatically make that subject a knowledge domain. A generated topic recommendation is not yet a supported domain association. The exact predicates, admission rules and whether classification should be required for every object remain to be tested. The mandatory template and type atoms do not depend on a domain assignment being available.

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

A selected hierarchy can be rendered as a tree; the underlying knowledge can remain a graph. Only hierarchical relations selected for a navigation view should determine parent/child placement. Related-field links are not automatically parent links. Whether and how ancestor membership is inferred is a separate, explicit projection policy; an inherited navigation membership is not necessarily a directly sourced assertion. A navigation view must handle multi-parent paths and cycles without deleting or rewriting the underlying knowledge. The precise relation semantics and traversal policy are open, not newly ratified.

### 3.3 Knowledge Tree across all ten templates

A field may be explored through subjects of all the existing broad templates. For example, a Physics view may include people (`BIO`), experiments or discoveries (`CHRONOS`), research locations (`TOPO`), theories (`LOGOS`), units and instruments as kinds (`TECH`), relevant creative works (`ART`), research organizations (`ORG`), relevant cultural contexts (`ETHNOS`), physical phenomena (`PHENOMENON`) and particular instruments or manuscripts (`ARTIFACT`). This is illustrative; relevance must be grounded and not inferred for every object merely because an adjacent graph node is relevant.

The original Noo-View concept emphasizes LOGOS and TECH. Exploring domain associations across all templates is a proposed extension of navigation, not a modification of the ten-template definitions or the four historical VIEW filters. Space, Time, Relations and the other layers continue to organize inquiry within and across domains. A Knowledge Tree view therefore preserves the original multidimensional concept rather than reducing knowledge to a flat list of tags.

## 4. Minimal next questions

- Recover the original 14-domain taxonomy; compare its actual concepts with the proposed domain-object model before selecting or extending a seed tree.
- Review the preliminary concrete types against a few real articles across the ten templates. Distinguish missing types, ambiguous referents and errors in classification. Do not build an exhaustive ontology in advance.
- Test a small set of ordinary classification and domain-relation atoms, typed reference validation, localized display, multi-parent navigation and preservation of contradictory or revised domain assignments. Establish a separate explicit basis for editorial classification where it is not a claim made by the extracted source.
- Decide whether domain assignment is mandatory, optional, or derived for particular uses. Do not treat a missing domain as a failed atomization or discard knowledge merely because the classification is unresolved.

No new tests, code, registry of live knowledge objects, production UI, ontology or wire contract are implemented by this documentation revision. Preserve the historical evidence and distinguish future empirical findings from the design examples above.
