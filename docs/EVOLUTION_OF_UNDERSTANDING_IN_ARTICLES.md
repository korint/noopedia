# Noopedia — Evolution of Understanding in Encyclopedic Articles

**Editorial requirement for article reconstruction.** Automatic coverage of intellectual history has yet to be demonstrated.

## 1. Central requirement

An article should explain how interpretations of its subject changed when those changes matter to the account and identifiable sources document them. A brief entry may summarize the change and link to a fuller treatment. A separate timeline can supplement the article.

Evidence that a community once accepted an explanation supports an assertion about that community at that time. The explanation itself may since have been rejected. A reader must be able to recover the earlier position without mistaking it for the article’s present assessment.

## 2. Four distinct kinds of history

In the [commission example](ATOM_WORKED_EXAMPLES.md#committee), observation of the readings, a reviewer’s later assessment, a revision of the minutes and a migration of the encoded reference can have four different dates. A historical answer follows the decision actually identified by the reviewer. To describe a later rule, establish that revision separately. A difference between editions alone cannot establish that the earlier opinion changed.

A system must not substitute one of these histories for another:

| Kind | Question answered | Example |
| --- | --- | --- |
| **History of the world (the subject)** | What happened to entities, events, processes, properties or states, and when? | A city's population or boundaries change. |
| **History of human understanding** | Who proposed, adopted, refined, rejected or continued to hold an account, and when? | Two explanations of an event coexist; a school later revises its position. |
| **History of sources** | Which work and version was created, published, translated, revised, corrected or replaced, and when? | An erratum amends a paper while its earlier version remains identifiable. |
| **History of Noopedia representations** | Who or what extracted, added, reviewed, corrected, supplemented or withdrew which representation, and when? | A contributor repairs an incorrectly bound role, leaving the publisher's source untouched. |

```text
World          ── event/state interval ──→ changed world state
Understanding  ── proposal/acceptance ───→ coexisting or revised accounts
Source         ── documented VER lineage → revised carrier/content
Noopedia       ── evidence-linked edit ───→ new knowledge snapshot
```

A publication date may postdate both the event and the expressed view. Capture can occur later still. Correcting a database entry changes the stored account; evidence is needed to date a discovery or identify a revision of the source. See [source lineage](SOURCE_REGISTRY_AND_TEXT_SPAN_REFERENCES.md#version-lineage-and-assertion-correspondence) and [versioned knowledge editing](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md#correctable-knowledge-lifecycle).

## 3. Relationship to MPOV

Two comparisons can use the same evidence:

- **MPOV is a perspective-specific projection of shared knowledge**, not a catalog of conspiracy theories or alternative truth claims. It can compare different emphases and interpretations even when the underlying factual account is compatible. For example, USSR and US accounts of a Cold War or space-race episode can foreground different institutions, questions, and concerns while sharing evidence-linked event anchors.
- The evolution of understanding follows changes over time: the emergence of ideas, competing explanations, reinterpretations, revisions, shifts in evidence, and positions that became obsolete or remained disputed.
- The two dimensions intersect: multiple perspectives may coexist in one period; an older position may persist after a newer explanation appears; and views may vary by community or tradition rather than moving along one universal trajectory.

MPOV is described in [MPOV — Multiple Perspectives on Shared Knowledge](MPOV_MULTIPLE_PERSPECTIVES.md). Do not present intellectual history as an inevitable linear march toward consensus. A claim that one idea caused another to be abandoned requires its own evidence; chronological succession alone does not establish causation.

## 4. Evidence and representation rules

Historical assertions about understanding must preserve, as applicable:

1. **Who held or expressed the view:** person, author, school, institution, community, or a carefully qualified collective; do not infer universal belief from a single source.
2. **What was understood or argued:** the proposition, interpretation, hypothesis, explanation, or recorded belief, rather than an unqualified statement about the world.
3. **When and where it applied:** relevant interval, publication date, time of the described view, social or geographical context, and any uncertainty in dating.
4. **Why a change is asserted:** evidence for a new observation, experiment, criticism, conceptual framework, or transmission of ideas, when the sources establish the relationship.
5. **Its epistemic status:** distinguish a historical claim about a belief from whether that belief was or remains supported, disputed, superseded, or invalidated.
6. **Its provenance:** source passages, versions, dependence between sources, the context of quotation/attribution, and any review and publication restrictions.

The [SAS/CIN/SPP distinction](TECHNICAL_FOUNDATIONS.md) separates the recorded statement, its contextual reading and the proposition used for comparison. In the [R2 working profile](ATOM_SCOPE_AND_QUALIFICATIONS.md), attribution identifies the holder of a commitment, while conditions constrain the content at their site. A historical answer must recover both. A period, institution or explanatory model that has its own documented history can be an object with ordinary atoms.

## 5. Article assembly requirements

For an encyclopedia article where substantial source-supported history of understanding is available:

- Include a reader-visible account of **the main historical interpretations and meaningful changes of understanding** alongside the description of the subject itself.
- Distinguish historical belief, present evidence-based assessment, current uncertainty, and perspectives that remain contested.
- Select and group dated, attributed claims across relevant periods and sources; do not derive the history of understanding solely from changes in the subject's physical state or from article-version logs.
- Show major disagreements and enduring alternatives when they matter; avoid false balance and do not equate repeated dependent reports with corroboration.
- Where a shift or replacement is described, specify the supporting evidence or preserve uncertainty about the reason.
- Keep the assembled text traceable to the underlying atoms, their source passages, and the article's selected output template and versions.

The article template should consider intellectual history when selecting and ranking atoms, whether or not a molecular grouping is available. One contemporary account may document a change absent from many later summaries. If the sources examined cannot establish a history, identify the gap and the corpus examined. The absence of a record in that corpus says little about what other archives contain.

## 6. Illustrative example: Mars

An article on **Mars** might connect several kinds of evidence-backed content:

- What Mars is and what has been observed or measured about it.
- How particular ancient societies represented it; such claims require specific cultural and textual attribution.
- How 19th- and early 20th-century observers proposed and debated interpretations of apparent surface markings, including the historical idea of Martian canals.
- How subsequent observations and spacecraft exploration changed the evidence and scientific accounts, without implying that every earlier observer shared the same theory.
- Which questions remain scientifically unsettled, and why they remain open.

That is an **illustration of the intended article structure**, not a claim that these particular historical source records are presently available, validated, or automatically assembled in Noopedia.

## 7. Relationship to visualization

The same evidence-linked understanding history can be explored through:

- a prose article with sections or compact historical notes;
- a timeline of **views and their evidential contexts** (distinct from a timeline of real-world events);
- an MPOV comparison filtered by epoch, source, or perspective, including different societal or institutional projections over the same subject;
- a Noo-View graph or semantic sphere showing attributed views, supporting evidence, contradictions, and changes;
- a Geo-View/Noo Atlas projection where the historical positions have justified geographical anchors.

Visualization adds ways to navigate the same traceable knowledge; it does not replace the article-level requirement or turn spatial proximity into a semantic fact.

## 8. Verification criteria

Evaluate this article capability separately from ordinary article fluency and from version-history functionality:

1. **Distinction:** Does the article include genuine changes in *understanding*, not merely changes in the subject or the database?
2. **Temporal and actor fidelity:** Are periods, communities, authors, and viewpoints accurately attributed without anachronism?
3. **Semantic and epistemic fidelity:** Does it distinguish a belief's historical existence from the truth of its content, preserve modality and contestation, and avoid false equivalence?
4. **Coverage:** Are material turning points and meaningful coexisting or minority perspectives included at an appropriate level of detail?
5. **Support:** Are statements about changed interpretations, transitions, and causes traceable to permissible source evidence?
6. **Reproducibility:** Can one reconstruct which atoms, sources, template, and review decisions produced the account?
7. **Honest limits:** Are unsupported transitions withheld rather than filled in by model background knowledge?

For a pilot, compare at least one subject with well-documented changes of interpretation, one with competing views in the same period, and one with insufficient evidence. Test the resulting article content as well as any optional visual presentation. Passing a UI timeline or a source-revision test alone is **not** proof that this requirement is met.

## 9. Scope and implementation status

The proposed pilot uses the existing routes for atomization, provenance, temporal interpretation, selection and article compilation. If a distinction disappears, compare the stored interpretation with the retrieved evidence and the final text before attributing the failure to the data model. Any proposed extension should identify the failing case, the measured improvement and the maintenance cost.

See [Project Description and Philosophy](PROJECT_DESCRIPTION_AND_PHILOSOPHY.md), [Knowledge Lifecycle and Architecture](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md), and [Template-Driven Ranking and Molecular Assembly](TEMPLATE_DRIVEN_RANKING_AND_MOLECULAR_ASSEMBLY.md).
