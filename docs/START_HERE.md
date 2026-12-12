# Noopedia in plain language

[Documentation guide](README.md) · [A first atom](ATOM_SPECIFICATION.md) · [Research results](RESEARCH_TESTS_AND_RESULTS.md#r2-studies)

## Why organize knowledge differently?

Imagine that three research papers discuss the same experiment. One reports an observation, another repeats that report, and a third offers a different explanation. A conventional article tells a useful story, but the observation, who reported it, the proposed explanation, and the strength of the evidence can become difficult to separate. Changing the article for a different audience often requires reading the papers again.

Noopedia investigates a different organization: record knowledge and its evidence in a reusable structure, keep disagreements and revisions visible, and assemble different explanations from it. The goal is not only better articles. Inspired by Vernadsky's conception of a common scientific apparatus, the project asks whether the structure of accumulated knowledge can help people find unanswered questions and carry out new investigations. This remains a scientific ambition, not a demonstrated result.

A first extraction can attach a date to the wrong observation. A contributor should be able to correct that association once, with its evidence, while retaining the original source and the earlier reading. An article and a timeline can then draw on the corrected observation.

**We atomize knowledge, not text.** An encyclopedia article describes knowledge; its paragraphs are not atoms. A diary or poem may contain knowledge, but the artistic expression need not be represented. For example, “But the day is past” alone does not establish a date. In the context of dated diary entries it can help identify an event's date: the atom should represent the supported date or relationship, not repeat the phrase. Likewise, “the leaf is green on both sides” in isolation does not establish knowledge about an identifiable leaf or defined class. If the context supplies that information, extract the supported property; do not turn an unidentified leaf into a claim about all leaves. Some sources legitimately yield no atoms. See the [knowledge-first principle](PROJECT_DESCRIPTION_AND_PHILOSOPHY.md#knowledge-not-text).

## Six distinctions that make the idea work

| In ordinary words | In Noopedia |
|---|---|
| A work, one version of it, and an exact piece of evidence | DOC identifies the work; VER identifies the version; the evidence locator identifies the exact constituent. |
| What somebody actually wrote or reported | SAS (source assertion). This is a source occurrence, not proof of truth. |
| What the statement means in its context | CIN (contextual interpretation); keep uncertainty and alternatives when necessary. |
| Meaning that can be compared and reused across sources | SPP (normalized proposition); equivalence is scoped and does not erase individual evidence. |
| A unit of knowledge with correctly attached roles and qualifiers | A knowledge atom is a reusable unit of knowledge, not a sentence fragment or any arbitrary meaningful expression. The [working specification](ATOM_SPECIFICATION.md) uses five forms. An atom may contain several addressable observations. |
| Related meanings that naturally belong together | A semantic whole can emerge from linked atoms; an intrinsic knowledge molecule is one possible organization of them. A question may select all or part of such a whole, or use atoms directly. Neither a molecule nor a task grouping is another atom or independent evidence. |

A semantic vector is a typed relation between addressable units, not an embedding or a proof that a path is valid. An output template chooses what a reader needs. MPOV (multiple points of view) lets one inspect different attributed perspectives without treating them as equally justified. Noo-View and Noo Atlas are exploratory presentation instruments. See the [glossary](reference/GLOSSARY.md).

The same [object](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md#atomic-object-identity-and-classification) can be examined from different perspectives. The unit Celsius has a broad classification (`TECH`) and a specific type (`measurement_unit`). Its relationship to metrology supports [navigation by discipline](OBJECT_TYPES_AND_KNOWLEDGE_TREE.md). The [ten templates and fourteen layers](PROJECT_DESCRIPTION_AND_PHILOSOPHY.md#unity-without-loss-of-organization) organize such questions without requiring a different expression language for each field.

## From a source to a new explanation

Suppose two books give the same population for a city in 1950. If they use the same boundary and counting basis, one observation can carry both sources. A survey counting a larger area in the same year deserves its own binding. A question about 1950 may need both answers with their definitions. Other years can stay in the same atom without appearing in this answer. This is how accumulation and retrieval fit between atomization and reconstruction. [Worked population example](ATOM_WORKED_EXAMPLES.md#population)

```text
Original source/version + evidence
        ↓  extract knowledge in context (or authored contribution)
        ├─ no extractable knowledge → retain source; no new atoms
        ↓  supported knowledge candidates
SAS (what was said) → CIN (what it means) → SPP (comparable knowledge)
        ↓  separate assessment of warrant and eligibility
Reusable, versioned atoms, roles, evidence and typed links
        ↕  inspect, correct, supplement (people and AI)
Corrected and accumulated atomic knowledge
        ↓  choose a question, template and required context
Direct atom/graph selection; use natural groupings if helpful
        ↓
Article, answer, timeline, theory explanation, graph or another view
        ↓
Check the output against its actual input and, separately, against the sources
```

This is a proposed logical flow, not mandatory storage stages or a claim that the whole flow is implemented. A justified zero-atom result is not the same as a failed or incomplete extraction. Keep the actual knowledge payload compact and distinguish necessary source links from storage and audit overhead. One meaning can retain exact evidence from several occurrences, but competing claims can coexist even within one source. A knowledge edit does not change the historical source, the world or what people then believed. Evidence may be unavailable, ambiguous or rights-restricted; an honest answer can be “not determined by this material”. See [atomic provenance](SOURCE_REGISTRY_AND_TEXT_SPAN_REFERENCES.md#first-class-sources-and-atomic-provenance) and [the four histories](EVOLUTION_OF_UNDERSTANDING_IN_ARTICLES.md#2-four-distinct-kinds-of-history).

The stored order of atoms is not an article outline. For example, a timeline reads explicit event-time relationships; a theory explanation reads observations, hypotheses and their supported relationships. Both can use the same knowledge version. A molecule need not be a fixed record or a required stage of either composition.

## How do we know that splitting has not destroyed meaning?

“Ivan bought an apple for EUR 5; Peter bought a pear for EUR 3.” Swap the two buyers. A collection of buyer names, objects and prices is unchanged, but the answer to “who bought the apple?” changes. A record must retain the association between the buyer, item, price and purchase instance, or keep the joint expression. Saving the words and numbers is not enough.

The mathematical rule is simple: if two admissible situations become indistinguishable after decomposition, they must also have identical required answers. A counterexample reveals the missing distinction. Adequacy depends on which questions, contexts and updates are required; the rule does not prove that the present model can preserve all knowledge or prescribe the number of atoms. Read the [plain-language demonstration and formal proof](research/meaning-preservation.md#plain-language-determinacy).

The [EXP-33 and ARCH-01 synthesis](research/am002-exp33-arch01-consolidated-findings.md) shows this distinction in actual research. Differently shaped graphs preserved the same answers to a fixed set of questions in one verified comparison. In another study, moving a dependent expression made it easier to address without turning it into an independent assertion. Both findings have limited scope; neither changes the production atom model.

## What can I do with this?

Read the [worked example](WORKED_KNOWLEDGE_EXAMPLE.md). The teaching case introduces attribution and withdrawal. Then follow real source-authored atoms into a new article and compare that path with an automatic one. The examples show what each path preserved and what it lost.

| If you are interested in… | Read next |
|---|---|
| The idea and its intellectual roots | [Philosophy](PROJECT_DESCRIPTION_AND_PHILOSOPHY.md), then [Vernadsky](VERNADSKY_NOOSPHERE_AND_SCIENTIFIC_APPARATUS.md). |
| How people would read and explore it | [Worked example](WORKED_KNOWLEDGE_EXAMPLE.md), [MPOV](MPOV_MULTIPLE_PERSPECTIVES.md), [history of understanding](EVOLUTION_OF_UNDERSTANDING_IN_ARTICLES.md). |
| How to develop a prototype | [Lifecycle](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md), [structural model](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md), [atom specification](ATOM_SPECIFICATION.md), [earlier design alternatives](ATOM_MODEL_COMPREHENSIVE_DESIGN.md), [decision authority](DOCUMENTATION_STATUS_AND_DECISIONS.md). |
| How to test the science | [Meaning preservation](research/meaning-preservation.md), [results](RESEARCH_TESTS_AND_RESULTS.md), [ASTRA-R2 follow-up test plan](research/astra-r2-followup-tests.md), [standing programme](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md). |
| What has actually been achieved | [Project status](PROJECT_STATUS.md), [evidence availability](RESEARCH_TESTS_AND_RESULTS.md#evidence-availability). |

**Five different statuses matter:** idea/hypothesis; design proposal; experimental implementation; verified scoped finding; explicitly adopted decision. Even an adopted design does not establish a deployed or scientifically validated system. See [documentation scope](DOCUMENTATION_SCOPE.md).

**What is established?** In the [eight-text constructive baseline](RESEARCH_TESTS_AND_RESULTS.md#am002-exp26-ext), authors represented the selected meanings and the extension exposed them in knowledge cards. A later free recomposition produced connected articles with residual losses, as read by one reviewer. This differs from automatic atomization: it can lose meanings before writing begins, and grouped formalization showed no aggregate gain in strict retention in the two texts tested. [Knowledge decomposition and recomposition](SOURCES_ATOMIZATION_AND_NARRATIVE_ASSEMBLY.md#knowledge-decomposition-and-recomposition) explains what each stage does and does not establish.
