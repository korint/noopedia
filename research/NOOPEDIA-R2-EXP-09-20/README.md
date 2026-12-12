# Noopedia R2 · Offline research package 09–20

**12 December 2026.** Start with [the owner review](NOOPEDIA_EXP_09_20_REVIEW.md). Open [the casebook](NOOPEDIA_EXP_09_20_CASEBOOK.html) locally in a current browser with JavaScript and `DecompressionStream`. It includes 1,425 case rows, the original inputs, typed packets, recovered readings, questions, controls and selected audit displays. Search e.g. `12-141` to compare four modal readings, `14-001` for a twenty-pass timeline or `20-001` to inspect the qualification alternative. No web server is required.

## Reproduce

Extract the ZIP, enter this directory and use CPython 3.12 with its standard library, including SQLite. No external package, provider endpoint, network connection or API key is needed. The reference run used a UTF-8 environment. From the package directory run

```sh
python3 -B -S run.py --verify
```

This generates the ten document suites with up to five workers, then the corpus and removal studies, database readback, polarity challenges and scope repair. It uses a temporary output directory and compares all 15 result files byte for byte, plus the hashes of the packaged inputs, scripts, reports and outputs recorded in `SHA256SUMS`. It exits with an error on a discrepancy. Use `--jobs 1` for serial study scheduling. The suite also uses short-lived interpreter processes for selected readers. For a separate copy of the results run

```sh
python3 -B -S run.py --out ../fresh-r2-results
```

The destination must be absent or empty. The frozen inputs are local. Study numbers here belong to the Noopedia **R2 language series** and do not identify similarly numbered AM002 projects.

## Contents and provenance

- `exp09.md` through `exp20.md` document the designs and scores. The matching `.py` modules and helpers generate each result. `results/expNN.json` holds rows, summary statistics and study-specific controls. `results/summary.json` combines the summaries. Every count retains its own denominator.
- `lab.py` packages a source version, declarations in a supplied catalog, local evidence and a semantic view. It uses the unchanged R2 research probe `probe.py` from EXP-01–08. The probe checks the studied subset and does not determine source entailment. Content-derived local handles identify fixture inputs, with explicit version pairs in the history studies.
- The views contain semantic content and necessary object and unit labels. Labels can provide cues and must be checked against IDs. The corpus stores no user credentials or external model calls. The default marker `s1` identifies the prepared carrier when no finer marker map is supplied. Whole-carrier markers do not certify every statement.
- `exp09_inputs.json` lists prior public selections, locators and URLs. The other input fixtures are embedded in their generators or retained in the output rows. No live publisher page is required. The initial question draw and hashes are fixed. Replay checks the commitments before selecting the questions.
- `baseline.json` contains 710 earlier R2 packets and views, plus input digests. `QC` marks nonempty passing syntax controls, `QM` meaning examples, `QX` wrapped documentation examples and `RC` earlier public-source cases. For the first three groups technical names serve as display placeholders. The eight numbered groups retain their earlier views. `corpus.py` adds the new primary packets, per-case cycle states, test glossary and both original removal witnesses. The definition and exclusions appear in [EXP-19](exp19.md).
- To check the cache against earlier materials optionally run `python3 -B -S verify_baseline.py /path/to/parent`. That directory must contain the three extracted packages `NOOPEDIA_ATOM_R2_OFFLINE_TESTS`, `NOOPEDIA_R2_REAL_KNOWLEDGE_CYCLE` and `NOOPEDIA_R2_EXP_01_08`. This optional comparison has already been performed. The ordinary replay needs none of these directories.
- `audit.py` reconstructs stored roots after reopening a temporary SQLite database in read-only mode. It checks projection and inspects object-map reversal and all single eligible root negations in EXP-09–18. Reinspection uses source pairs and referenced units from the fixtures. It supplies no independent registry authentication. `guard.py` is a retrospective, deliberately restricted capability check. `repair_scope.py` verifies a different, narrow four-scope reader. The original vulnerable readers are preserved for measurement. See `results/audit.json` and `results/scope_trial.json`.
- `casebook.py` and `casebook_template.html` rebuild the offline viewer from recorded results. The casebook uses the bundled experimental texts. It is an inspection aid, with no case evaluation in the browser. Run `python3 -B -S casebook.py` in a disposable copy to rebuild it.
- `documentation_changes.json` contains the companion ZIP digest, baseline, affected paths, old and new hashes and seven registry updates. The ZIP is distributed separately. It contains only the 14 changed documentation files under `docs/`.

## Documentation overlay

The supplied baseline is the original documentation with `NOOPEDIA_ATOM_DOCUMENTATION_REVIEW_2026-12-12_R2.zip` applied. On that exact edition the companion ZIP can be overlaid from the project root. Retain all other pages. It is not a full tree. On a working tree with later registry maintenance, avoid replacing the registry wholesale.

The optional checker accepts a project root containing `docs` and the original companion ZIP. It only reads the project. With `--out` it writes a **new ZIP outside the project** containing only pending pages, keeping unrelated local registry changes. Without `--out` it lists the pending files.

```sh
python3 -B -S prepare_docs.py /path/to/project /path/to/NOOPEDIA_DOCS_EXP_09_20_DELTA.zip --out /tmp/pending-r2-docs.zip
```

It checks old and new page hashes and registry bindings. It stops on conflicting page edits, conflicting current hashes or ambiguous replacements. It cannot resolve semantic merge conflicts. Checks on the provided R2 edition yielded 14 pending files, zero on the overlaid edition, preservation of a simulated historical registry path correction and rejection of an unrelated edit on an affected page.

The overlay was verified against all 138 supplied tree files. The 1,176 registry IDs and declared dependency references were checked separately, as were current documentation hashes, frozen hashes against their original cut and local Markdown links. The supplied stock validator still stops on the underscore in the existing scope `auto_recon_owner_release`. A separate local repair or Git tag could not be inspected. This package neither repairs nor replaces the validator.

## Interpretation

All runtime code here is disposable experimental apparatus. Inputs, interventions and eligibility rules are controlled. Successful deterministic readings, the syntax probe, explicit abstentions, negative controls and dictionary transformations answer different questions. None establishes general linguistic accuracy, automatic semantic equivalence, real source independence, cross-model transfer or production readiness.
