# Noopedia in plain language

This is a guide to the research, not a software manual. Start with what Noopedia is trying to preserve, then follow a real example before reading the detailed design.

## Why organize knowledge differently?

Imagine that three research papers discuss the same experiment. One reports an observation, another repeats that report, and a third offers a different explanation. A conventional article tells a useful story, but the observation, who reported it, the proposed explanation, and the strength of the evidence can become difficult to separate. Changing the article for a different audience often requires reading the papers again.

Noopedia investigates a different organization: record the meanings and their evidence in a reusable structure, keep disagreements and revisions visible, and assemble different explanations from it. The goal is not only better articles. Inspired by Vernadsky's conception of a common scientific apparatus, the project asks whether the structure of accumulated knowledge can help people find unanswered questions and carry out new investigations. This remains a scientific ambition, not a demonstrated result.

## Six distinctions that make the idea work

| In ordinary words | In Noopedia |
|---|---|
| A document at a particular version | Original source; retain an address to the relevant evidence. |
| What somebody actually wrote or reported | SAS (source assertion). This is a source occurrence, not proof of truth. |
| What the statement means in its context | CIN (contextual interpretation); keep uncertainty and alternatives when necessary. |
| Meaning that can be compared and reused across sources | SPP (normalized proposition); equivalence is scoped and does not erase individual evidence. |
| A meaningful unit with correctly attached roles and qualifiers | A knowledge atom is a unit of meaning, not a sentence fragment. Five frozen reference forms are a starting hypothesis, not a ceiling or a storage format. |
| A set of meanings needed to explain a particular question | A semantic whole (knowledge molecule) is a question-specific grouping of linked meanings and dependencies, not another atom or independent evidence. |

A semantic vector is a typed relation between addressable units, not an embedding or a proof that a path is valid. An output template chooses what a reader needs. MPOV (multiple points of view) lets one inspect different attributed perspectives without treating them as equally justified. Noo-View and Noo Atlas are exploratory presentation instruments. See the [glossary](reference/GLOSSARY.md).

## From a source to a new explanation

```text
Original source/version + evidence
        ↓
SAS (what was said) → CIN (what it means) → SPP (comparable meaning)
        ↓                         separate assessment of warrant and eligibility
Reusable atoms, roles, evidence and typed links
        ↓                         choose a question and its required context
Task-specific selection / molecule / dependency closure
        ↓
Article, answer, timeline, graph or another view
        ↓
Check the output against its actual input and, separately, against the sources
```

This describes the proposed logical flow, not mandatory storage stages or a claim that the whole flow is implemented. A correction can affect an interpretation, its evidence, or its eligibility without changing the historical source. A source may be unavailable, ambiguous, or rights-restricted; an honest answer can be “not determined by this material”.

## How do we know that splitting has not destroyed meaning?

“Ivan bought an apple for EUR 5; Peter bought a pear for EUR 3.” Swap the two buyers. A collection of buyer names, objects and prices is unchanged, but the answer to “who bought the apple?” changes. A record must retain the association between the buyer, item, price and purchase instance, or keep the joint expression. Saving the words and numbers is not enough.

The mathematical rule is simple: if two admissible situations become indistinguishable after decomposition, they must also have identical required answers. A counterexample reveals the missing distinction. Adequacy depends on which questions, contexts and updates are required; the rule does not prove that the present model can preserve all knowledge or prescribe the number of atoms. Read the [plain-language demonstration and formal proof](research/meaning-preservation.md#plain-language-determinacy).

## What can I do with this?

Read the [worked example](WORKED_KNOWLEDGE_EXAMPLE.md). The teaching case introduces attribution and withdrawal. Then follow real source-authored atoms into a new article and compare that path with an automatic one. The examples show what each path preserved and what it lost.

| If you are interested in… | Read next |
|---|---|
| The idea and its intellectual roots | [Philosophy](PROJECT_DESCRIPTION_AND_PHILOSOPHY.md), then [Vernadsky](VERNADSKY_NOOSPHERE_AND_SCIENTIFIC_APPARATUS.md). |
| How people would read and explore it | [Worked example](WORKED_KNOWLEDGE_EXAMPLE.md), [MPOV](MPOV_MULTIPLE_PERSPECTIVES.md), [history of understanding](EVOLUTION_OF_UNDERSTANDING_IN_ARTICLES.md). |
| How to develop a prototype | [Lifecycle](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md), [structural model](KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md), [detailed atom candidate](ATOM_MODEL_COMPREHENSIVE_DESIGN.md), [decision authority](DOCUMENTATION_STATUS_AND_DECISIONS.md). |
| How to test the science | [Meaning preservation](research/meaning-preservation.md), [results](RESEARCH_TESTS_AND_RESULTS.md), [ASTRA-R2 follow-up test plan](research/astra-r2-followup-tests.md), [standing programme](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md). |
| What has actually been achieved | [Project status](PROJECT_STATUS.md), [evidence availability](RESEARCH_TESTS_AND_RESULTS.md#evidence-availability). |

**Five different statuses matter:** idea/hypothesis; design proposal; experimental implementation; verified scoped finding; explicitly adopted decision. Even an adopted design does not establish a deployed or scientifically validated system. See [documentation scope](DOCUMENTATION_SCOPE.md).

**What is established?** High preliminary coverage is possible in the studied texts, but automatic formalization can still lose meaning. Complete source-authored inputs did not guarantee complete articles, and grouped formalization showed no aggregate gain in strict retention in the two texts tested. The [research results](RESEARCH_TESTS_AND_RESULTS.md) separate these findings from proposals and unresolved questions.
