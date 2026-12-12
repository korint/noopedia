# Documentation files and checks

The [R2 EXP-01–08 summaries](RESEARCH_TESTS_AND_RESULTS.md#r2-studies) and the [AM002 research notes](research/README.md) use separate study identifiers. Cite the series as well as the number.

## Inventory check

The [registry validator](architecture/validate_registry.py) accepts underscore-separated scope names, enforces unique IDs and locations and distinguishes historical snapshots from living documents. The 10 December structural model and lifecycle pins resolve to two separate release snapshots in the full workspace. They do not refer to the current pages. The workspace inventory, private source locators, model traffic and earlier release snapshots are not distributed here. The validator's `--structure-only` mode requires that inventory; full validation additionally requires the registered materials.

The [regression tests](../tests/test_file_registry.py) use temporary files and a synthetic archive. Run them from the repository root:

```sh
python3 -B -m unittest discover -s tests -p test_file_registry.py -v
```

## Architecture diagrams

These diagrams describe the [lifecycle](KNOWLEDGE_LIFECYCLE_AND_ARCHITECTURE.md) and selected AM002 experiments. Read each with its dated evidence: a diagram can show a proposed connection or a test of a particular reader rather than a deployed service. The SVGs are presentation copies; the source files preserve the graph descriptions.

| Subject | Diagram | Source |
| --- | --- | --- |
| Routes from evidence to output | [SVG](architecture/knowledge-pipeline.svg) | [Mermaid](architecture/knowledge-pipeline.mmd) |
| Knowledge lifecycle | [SVG](architecture/knowledge-lifecycle.svg) | [Mermaid](architecture/knowledge-lifecycle.mmd) |
| Semantic model | [SVG](architecture/semantic-model.svg) | [Mermaid](architecture/semantic-model.mmd) |
| AM002 EXP-13 · Test environment | [SVG](architecture/exp13-stand.svg) | [Mermaid](architecture/exp13-stand.mmd) |
| EXP-14 · Integrated readout | [SVG](architecture/exp14-integrated-readout.svg) | [Mermaid](architecture/exp14-integrated-readout.mmd) |
| EXP-15 · Source grounding | [SVG](architecture/exp15-source-grounded.svg) | [Mermaid](architecture/exp15-source-grounded.mmd) |
| EXP-16 · Scope and warrant | [SVG](architecture/exp16-scope-warrant.svg) | [Mermaid](architecture/exp16-scope-warrant.mmd) |
| EXP-17 · Molecules | [SVG](architecture/exp17-molecules.svg) | [Mermaid](architecture/exp17-molecules.mmd) |
| EXP-17 · DART example | [SVG](architecture/exp17-dart-trace.svg) | [Mermaid](architecture/exp17-dart-trace.mmd) |
| EXP-18 · Reuse | [SVG](architecture/exp18-reuse.svg) | [Mermaid](architecture/exp18-reuse.mmd) |
| EXP-18 · Composition | [SVG](architecture/exp18-text.svg) | [Mermaid](architecture/exp18-text.mmd) |
| EXP-19 · Handoff | [SVG](architecture/exp19-handoff.svg) | [Mermaid](architecture/exp19-handoff.mmd) |
| EXP-20 · Contracts | [SVG](architecture/exp20-contracts.svg) | [Mermaid](architecture/exp20-contracts.mmd) |
| EXP-20 · Composition controls | [SVG](architecture/exp20-composition.svg) | [Mermaid](architecture/exp20-composition.mmd) |
| EXP-23 · Coverage | [SVG](architecture/exp23-coverage.svg) | [Mermaid](architecture/exp23-coverage.mmd) |
| EXP-24 · Decomposition | [SVG](architecture/exp24-decomposition.svg) | [Mermaid](architecture/exp24-decomposition.mmd) |
| EXP-25 · Preservation | [SVG](architecture/exp25-preservation.svg) | [Mermaid](architecture/exp25-preservation.mmd) |
| EXP-26 · Realization | [SVG](architecture/exp26-realization.svg) | [Mermaid](architecture/exp26-realization.mmd) |
