# Noopedia

<a id="about-noopedia"></a>
<a id="the-guiding-question"></a>

[Noopedia](https://noopedia.org) studies how to represent knowledge so that people can reuse a finding, examine its evidence and correct it without losing earlier interpretations. The central research problem is whether a representation preserves the distinctions needed to answer a question after the source text has been decomposed and the knowledge combined with other accounts.

**Knowledge → Atomization → Accumulation → Retrieval → Reconstruction**

<a id="knowledge-and-its-representation"></a>

## A worked example

Suppose a gazetteer calls a city *Norven*. In the [R2 working specification](docs/ATOM_SPECIFICATION.md), one source-bound atom can record this name:

```json
{"id":"a1","form":"ATTRIBUTE","p":"name","roles":{"subject":{"ref":"city_7"}},"v":"Norven","e":["s1"]}
```

`city_7` identifies the city. The name is knowledge about it. `s1` locates supporting material in a particular source version; `a1` identifies the expression in this view. The example assumes these bindings and is not a standalone database record.

A [population history](docs/ATOM_WORKED_EXAMPLES.md#population) illustrates a harder boundary. One atom can hold several individually addressable observations. A second report of the same count can add support, but a copy of the first report is not an independent observation. Two counts for the same year may refer to different city limits. A reconstruction should explain the difference or preserve the disagreement, rather than silently choosing the last value stored.

<a id="documentation"></a>
<a id="architecture-and-research"></a>

## Specification and evidence

| Question | Where to start |
| --- | --- |
| What determines an atom's boundary? | [Structural model](docs/KNOWLEDGE_ATOMS_AND_STRUCTURAL_MODEL.md) and [meaning preservation](docs/research/meaning-preservation.md) |
| How are values, qualifications and sources written? | [Five forms](docs/ATOM_SPECIFICATION.md) · [value constructors](docs/ATOM_VALUE_CONSTRUCTORS.md) · [scope](docs/ATOM_SCOPE_AND_QUALIFICATIONS.md) · [evidence and retrieval](docs/ATOM_EVIDENCE_AND_RETRIEVAL.md) |
| Which choices are established or provisional? | [Decision record](docs/DOCUMENTATION_STATUS_AND_DECISIONS.md#atom-specification-review) · [project status](docs/PROJECT_STATUS.md) |
| What has been measured? | [R2 studies](docs/RESEARCH_TESTS_AND_RESULTS.md#r2-studies) · [AM002 worked example](docs/WORKED_KNOWLEDGE_EXAMPLE.md) · [research notes](docs/research/README.md) |

## Reproduction and limits

The [R2 EXP-09–20 package](research/NOOPEDIA-R2-EXP-09-20/README.md) implements deterministic studies with task-specific readers, controlled mutations and SQLite readback. With Python 3.12 and its standard library, run from the repository root:

```sh
cd research/NOOPEDIA-R2-EXP-09-20
sha256sum -c SHA256SUMS
python3 -B -S run.py --verify
```

The replay compares 15 regenerated result files with the originals. In one polarity test the reader changed its structured answer but produced the same sentence. [Inspect the four readings](docs/ATOM_WORKED_EXAMPLES.md#modal-ownership). Reproducing the result establishes the behavior of that reader on those inputs, not general language-model interoperability. The [earlier AM002 work](docs/RESEARCH_TESTS_AND_RESULTS.md#am002-exp26-ext) separately tested authored and automatic representations. A production encyclopedia with reliable automatic reconstruction remains a research objective.

<a id="registered-research-direction-ts001"></a>

The [TS001 cross-source assembly study](docs/research/ts001-planned-study.md) is a separate proposal. Its ten planned tests have no reported results.

<a id="intellectual-roots-and-an-open-future"></a>
<a id="concept-and-philosophy"></a>

## Intellectual background

The project draws on V. I. Vernadsky's account of scientific thought as a planetary phenomenon. Its [principles of unity, continuity and commonality](docs/VERNADSKY_NOOSPHERE_AND_SCIENTIFIC_APPARATUS.md#3-three-foundational-principles) motivate an architecture in which evidence and competing interpretations remain available for further inquiry.

[Plain-language introduction](docs/START_HERE.md) · [Project description and philosophy](docs/PROJECT_DESCRIPTION_AND_PHILOSOPHY.md) · [Documentation guide](docs/README.md) · [File index](docs/FILE_INDEX.md)

## Authors

- Philosophical foundation: Vernadsky V. I.
- Idea: Koriakin A. N.
