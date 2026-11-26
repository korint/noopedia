# Noopedia — Related research and references

**Literature inventory and comparative research basis.** Initial inventory: 25 November 2026. The purpose is to relate Noopedia's research to existing work, discover transferable methods, and specify falsifiable comparisons. This is not a systematic review, a claim of priority or novelty, an implementation inventory, or a list of formal dependencies.

## Evidence and reference status

- The bibliography combines historical annotations, a staged literature review, and a publication metadata check. A citation in this inventory is not necessarily a source read in full. The literature motivates **research questions**, not evidence of implemented Noopedia mechanisms.
- `STANDARD_SECTIONS` / `PUBLISHER_SECTIONS`: relevant sections available and inspected; `ABSTRACT` / `PUBLISHER_ABSTRACT`: abstract or preview inspected; `BIBLIOGRAPHIC_RECORD`, `DATASET_CATALOG`, `AUTHOR_PROJECT_AND_METADATA`: bibliographic/project-level evidence only. None of these labels asserts reproduction. Full-text analysis, redistribution rights and experimental reproduction are separate claims. See the [results registry](RESEARCH_TESTS_AND_RESULTS.md) for the experiments that actually ran; a paper's measurements are never Noopedia results.
- LR01–LR62 are stable local bibliography IDs, not experiment IDs. The earlier W01–W56/E11–E26 bibliography has not been fully reconciled by DOI and title. This inventory is not exhaustive.
- Noopedia atoms are not identical to independent fact-checking claims, OpenIE tuples, AMR nodes or LegalRuleML rules. Noopedia needs source assertions, contextual interpretation, normalized propositions, explicit dependencies, provenance and multiple compositions; each mapping must be checked.

**AM002-LIT-01 S00 access note (2026-11-25).** The 34 existing LR IDs and cited URLs were inventoried from this document. No external primary source was opened during this preparation step; entries are `TO_READ` for the staged study and actual access is `NOT_ACCESSED`, with the earlier evidence labels retained as historical records. Source versions, licenses and external links will be verified when the relevant sources are read. The source index (internal) in the full research archive records this distinction. The W/E ledger is not present in the supplied `docs/`-only archive, so historical deduplication remains incomplete. UMR LR14/LR15 and AnCast++ LR34 have priority.

### Publication citation check

All 62 primary citation targets were reconciled against the staged source index. That checks continuity, not live reachability or bibliographic accuracy on its own. Publisher or DOI metadata was checked separately for LR03, LR14–15, LR24–29, LR33 and LR34. LR31 returned an access denial in the new check; the bibliographic version is retained as historical, not reported as live-verified. In the staged reading records, full **paper** text was accessed for LR09, LR15, LR19 and LR34; full **guide, page, or listing** access (not any linked data or code) was recorded for LR36–37, LR39–40, LR42, LR47–48 and LR52. LR02 was abstract-only. LR43–44 and the standalone files for LR53–57 were unavailable by the routes tried; LR01 Annex F excerpts are distinct evidence. Unless a reading entry says otherwise, other annotations are based on selected text, abstracts, or historical records, not a fresh full-text check. See [evidence availability](RESEARCH_TESTS_AND_RESULTS.md#evidence-availability) for what can be inspected from this repository.

## Existing intellectual and experimental basis

- V. I. Vernadsky, *Scientific Thought as a Planetary Phenomenon*, §61, chapter 3. [Russian text](https://infoliolib.ru/philos/vernadsky/nmysl3.html); [RAS archive](https://www.arran.ru/node/1369). See [philosophical foundation](VERNADSKY_NOOSPHERE_AND_SCIENTIFIC_APPARATUS.md) for the bibliography and scope of the project's use.
- R1 `01_IMPLEMENTATION_MAP.md`–`06_GAPS_AND_RECOMMENDATIONS.md`: existing field inventory, model comparison, initial typology, negative controls and proposed gaps; used in the [comprehensive design](ATOM_MODEL_COMPREHENSIVE_DESIGN.md). These internal source records were named in the supplied docs, not independently re-read here.
- Historical D14–D17, INT-05/06, SCALE-1, A4, D12-F1 and Stage 7 WP4/WP6 results: see [research notes](research/README.md). Their individual evidence scopes and negative findings remain unchanged.
- AM001 frozen experimental model and AM002 MINI/AUTOQA: see the [research results registry](RESEARCH_TESTS_AND_RESULTS.md) for the distinction between completed scoped studies and planned validation. MINI-04's final independent report and pair map were available in the supplied final review ZIP; MINI-05's final report and link expressivity map are now available in `AM002_MINI05_RESULT.zip` and summarized in the research results registry. The historical W01–W56 source files must be recovered/merged in the live workspace, not reconstructed from memory.

## Annotated external bibliography

### Legal norms, rules and scope

**LR01 — [Palmirani, M.; Governatori, G.; Athan, T.; Boley, H.; Paschke, A.; Wyner, A. (eds.). LegalRuleML Core Specification Version 1.0. OASIS Standard, 30 August 2021.](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/os/legalruleml-core-spec-v1.0-os.html)**\
Evidence reviewed: `STANDARD_SECTIONS`.\
Contribution: Associations and Context (§4.4), temporal metadata (Example 29), alternatives (§4.2.4), defeasibility (§4.2.1), normative statements, reparation and provenance.\
Noopedia research question: Test precise targets of qualifiers and links, alternatives, exceptions, and normative conditions. An XML-valid rule is not evidence of correct interpretation or legal applicability.

**LR02 — [Lam, H.-P.; Hashmi, M. (2019). Enabling reasoning with LegalRuleML. Theory and Practice of Logic Programming 19(1), 1–26; online 2018.](https://doi.org/10.1017/S1471068418000339)**\
Evidence reviewed: `ABSTRACT`.\
Contribution: Bidirectional translation between LegalRuleML and a variant of modal defeasible logic.\
Noopedia research question: Separate representation of rules from execution of rules; use only if explicit priority/exception semantics become a research need.

**LR03 — [Wu, P.; Malik, A.; Roop, P.; Amor, R. LLM-based Structured Intermediate Representation for building regulation encoding. Automation in Construction 193, 107295 (January 2027 issue).](https://doi.org/10.1016/j.autcon.2026.107295)**\
Evidence: journal metadata checked; an earlier inventory labels the annotation `PUBLISHER_SECTIONS`, but the publisher text was not accessible in the publication check. A [separately identified SSRN preprint](https://doi.org/10.2139/ssrn.6602381) has the same title and authors; equivalence of the texts was not checked.\
Historical contribution annotation (not reverified from the journal text): two-stage structured intermediate representation (SIR) followed by LegalRuleML encoding, evaluated on New Zealand building regulations. Token-level similarity can conceal errors in conditional structure.\
Noopedia research question: Compare source→atoms→rule with direct rule encoding and SIR-inspired encoding, on the same clauses and semantic obligations. The paper targets building regulation encoding, not universal reconstruction.

### Claim extraction, context and granularity

**LR04 — [Choi, E.; Palomaki, J.; Lamm, M.; Kwiatkowski, T.; Das, D.; Collins, M. (2021). Decontextualization: Making Sentences Stand-Alone. TACL 9, 447–461.](https://aclanthology.org/2021.tacl-1.27/)**\
Evidence reviewed: `ABSTRACT`.\
Contribution: Context-aware rewriting of a sentence so it is interpretable in isolation without changing its meaning.\
Noopedia research question: Compare sentence-only and context-aware extraction; retain spans supporting each supplied referent. Standalone prose is not yet a typed atom.

**LR05 — [Metropolitansky, D.; Larson, J. (2025). Towards Effective Extraction and Evaluation of Factual Claims. ACL, 6996–7045. (Claimify.)](https://aclanthology.org/2025.acl-long.348/)**\
Evidence reviewed: `ABSTRACT`.\
Contribution: Evaluates extraction quality including coverage and decontextualization; Claimify avoids committing to claims when interpretation is uncertain.\
Noopedia research question: Test ambiguity resolution and retention/holding of readings. Do not confuse abstention with comprehensive preservation; separately measure missed information.

**LR06 — [Wanner, M.; Van Durme, B.; Dredze, M. (2025). DnDScore: Decontextualization and Decomposition for Factuality Verification in Long-Form Text Generation. EMNLP, 23609–23626.](https://aclanthology.org/2025.emnlp-main.1205/)**\
Evidence reviewed: `ABSTRACT`.\
Contribution: Investigates the interaction of decomposition and contextual augmentation, and verification of the target claim in supplied context.\
Noopedia research question: Keep a target assertion distinct from contextual material. Compare faithful isolated atom vs contextualized atom plus explicit dependencies. Not an autonomous quality gate.

**LR07 — [Min, S. et al. (2023). FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation. EMNLP, 12076–12100.](https://aclanthology.org/2023.emnlp-main.741/)**\
Evidence reviewed: `ABSTRACT`.\
Contribution: Decomposes generated text into atomic facts and measures the share supported by a knowledge source.\
Noopedia research question: Useful precision baseline; does not itself measure source-to-atom recall, logical scope, or graph reconstruction. Compare against fixed source obligations.

**LR08 — [Wei, J. et al. (2024). Long-form factuality in large language models. NeurIPS 37. (SAFE / LongFact.)](https://proceedings.neurips.cc/paper_files/paper/2024/hash/937ae0e83eb08d2cb8627fe1def8c751-Abstract-Conference.html)**\
Evidence reviewed: `ABSTRACT`.\
Contribution: Search-augmented fact assessment and a precision/length-sensitive aggregate.\
Noopedia research question: Study claim verification and retrieval cost separately from pinned-source fidelity. Web-supported claims are not a replacement for the source obligation set.

**LR09 — [Gashteovski, K.; Gemulla, R.; del Corro, L. (2017). MinIE: Minimizing Facts in Open Information Extraction. EMNLP.](https://aclanthology.org/D17-1278/)**\
Evidence reviewed: `ABSTRACT`.\
Contribution: Compact open information extraction with annotations for polarity, modality, attribution and quantities.\
Noopedia research question: Compare semantic annotations with qualifiers in frozen atoms; test what minimization removes. Short triples alone need not preserve nested scope.

**LR10 — [Del Corro, L.; Gemulla, R. (2013). ClausIE: Clause-Based Open Information Extraction. WWW, 355–366.](https://doi.org/10.1145/2488388.2488420)**\
Evidence reviewed: `AUTHOR_PROJECT_AND_METADATA`.\
Contribution: Clause detection and proposition representation are separated; different arities can be emitted.\
Noopedia research question: Use clause-level decomposition as a limited baseline; test clauses dependent on an antecedent, reporting verb or operator rather than assuming independent truth.

**LR11 — [Niklaus, C.; Cetto, M.; Freitas, A.; Handschuh, S. (2019). DisSim: A Discourse-Aware Syntactic Text Simplification Framework for English and German. INLG, 504–507.](https://aclanthology.org/W19-8662/)**\
Evidence reviewed: `ABSTRACT`.\
Contribution: Splits complex sentences into core content and associated context with rhetorical links.\
Noopedia research question: Compare a flat set with context-aware groups on identical atom content; rhetorical relations are not automatically causal world relations.

**LR26 — [Wang, X. et al. (2026). ElementCheck: Complexity-Aware Long-Form Text Factuality Evaluation via Sentence Elements. Findings of EMNLP, 18336–18363.](https://aclanthology.org/2026.findings-emnlp.868/)**\
Evidence reviewed: `ABSTRACT`.\
Contribution: Uses graphs of linked elements and complexity-dependent verification granularity.\
Noopedia research question: Study when decomposition introduces errors and when a compound should be retained. Entity pairs are not sufficient for all Noopedia logical forms.

**LR29 — [Zheng, L. et al. (2026). Fact in fragments: Deconstructing complex claims via LLM-based atomic fact extraction and verification. Expert Systems with Applications 302 (March 2026), 130572.](https://doi.org/10.1016/j.eswa.2025.130572)**\
Evidence reviewed: `PUBLISHER_ABSTRACT`.\
Contribution: Iterative decomposition with evidence reranking and feedback-driven claim verification (AFEV).\
Noopedia research question: Consider targeted refinement when an observed extraction defect requires it; avoid using feedback to tune on a sealed transfer set.

### Semantic parsing, language and document graphs

**LR12 — [Banarescu, L. et al. (2013). Abstract Meaning Representation for Sembanking. LAW VII, 178–186.](https://aclanthology.org/W13-2322/)**\
Evidence reviewed: `BIBLIOGRAPHIC_RECORD`.\
Contribution: Sentence-level semantic graph formalism (AMR).\
Noopedia research question: Review predicate/argument graph mapping, reentrancy and scope using actual annotation guidelines before claiming equivalence.

**LR13 — [Abend, O.; Rappoport, A. (2013). Universal Conceptual Cognitive Annotation (UCCA). ACL, 228–238.](https://aclanthology.org/P13-1023/)**\
Evidence reviewed: `ABSTRACT`.\
Contribution: Layered semantic annotation designed to reduce sensitivity to syntax and language variation.\
Noopedia research question: Compare alternative verbalizations of the same meaning and event/participant structure; do not assume an annotation graph is a source-verification system.

**LR14 — [Bonn, J. et al. (2024). Building a Broad Infrastructure for Uniform Meaning Representations. LREC-COLING, 2537–2547.](https://aclanthology.org/2024.lrec-main.229/)**\
Evidence reviewed: `ABSTRACT`.\
Contribution: UMR uses sentence-level semantic graphs plus document-level coreference, modal and temporal relations.\
Noopedia research question: High-priority crosswalk for MINI-05: explicit endpoints, event identity, modal dependencies and temporal relations. Verify dataset language coverage; it does not directly establish RU/FR support.

**LR15 — [Chun, J.; Xue, N. (2024). Uniform Meaning Representation Parsing as a Pipelined Approach. TextGraphs-17, 40–52.](https://aclanthology.org/2024.textgraphs-1.3/)**\
Evidence reviewed: `ABSTRACT`.\
Contribution: Separate sentence-graph and document-graph processing in a UMR parsing pipeline.\
Noopedia research question: Motivates full extraction vs fixed-atom link extraction (MINI-05 L); compare error propagation, not merely number of links.

**LR34 — [Sun, H.; Chun, J.; Xue, N. (2025). AnCast++: Document-Level Evaluation of Graph-based Meaning Representations. Findings of ACL 2025, 19642–19654.](https://aclanthology.org/2025.findings-acl.1008/)**\
Evidence reviewed: `ABSTRACT`; DOI `10.18653/v1/2025.findings-acl.1008`.\
Contribution: Evaluation of UMR graphs by distinguishing local graph structure, modal and temporal dependencies, and coreference, with treatment of transitive properties in temporal and coreference relations.\
Noopedia research question: Priority companion to LR14/LR15. Compare typed vector endpoints and relation-family metrics, explicit vs derived edges, and graph fidelity independently of reconstruction. A graph score is not evidence of source support or a ready-made admission gate.

**LR16 — [Abzianidze, L. et al. (2017). The Parallel Meaning Bank: Towards a Multilingual Corpus of Translations Annotated with Compositional Meaning Representations. EACL.](https://aclanthology.org/E17-2039/)**\
Evidence reviewed: `ABSTRACT`.\
Contribution: Shared compositional representations for English, German, Italian and Dutch using Discourse Representation Theory.\
Noopedia research question: Study cross-language meaning equivalence, quantifiers and scope; create separately labeled RU/EN/FR controls, never imply PMB already contains those languages.

**LR17 — [Baker, C. F.; Fillmore, C. J.; Lowe, J. B. (1998). The Berkeley FrameNet Project. ACL/COLING, 86–90.](https://aclanthology.org/P98-1013/)**\
Evidence reviewed: `BIBLIOGRAPHIC_RECORD`.\
Contribution: Frame-based lexical semantic resource.\
Noopedia research question: Inspect frame definitions and participant roles before proposing new predicate signatures; compare role swaps and same-event descriptions.

### Time, factuality and discourse

**LR18 — [Sauri, R.; Pustejovsky, J. (2009). FactBank 1.0. Linguistic Data Consortium, LDC2009T23.](https://catalog.ldc.upenn.edu/LDC2009T23)**\
Evidence reviewed: `DATASET_CATALOG`.\
Contribution: Event factuality annotations in news material.\
Noopedia research question: Distinguish actual, reported, hypothetical and uncertain events. Check LDC access and license; use synthetic controls if source data cannot be redistributed.

**LR19 — [Ning, Q.; Wu, H.; Roth, D. (2018). A Multi-Axis Annotation Scheme for Event Temporal Relations. ACL, 1318–1328. (MATRES.)](https://aclanthology.org/P18-1122/)**\
Evidence reviewed: `ABSTRACT`.\
Contribution: Multi-axis temporal modeling and start-point relations to reduce ambiguity in event ordering annotation.\
Noopedia research question: Test separate temporal axes and known order despite equally granular dates; do not treat start order as full interval semantics.

**LR20 — [Prasad, R. et al. (2008). The Penn Discourse TreeBank 2.0. LREC.](https://aclanthology.org/L08-1093/)**\
Evidence reviewed: `ABSTRACT`.\
Contribution: Discourse relation arguments, senses and attribution.\
Noopedia research question: Compare explicit discourse signals, inferred coherence and actual asserted domain links. Check data license before using corpus.

**LR21 — [Szarvas, G.; Vincze, V.; Farkas, R.; Csirik, J. (2008). The BioScope corpus: annotation for negation, uncertainty and their scope in biomedical texts. BioNLP, 38–45.](https://aclanthology.org/W08-0606/)**\
Evidence reviewed: `BIBLIOGRAPHIC_RECORD`.\
Contribution: Biomedical annotation of negation, uncertainty and their scope.\
Noopedia research question: Study target spans of negation/uncertainty, then test operator scope on independent domains; annotations do not alone define formal truth conditions.

**LR31 — [W3C. Time Ontology in OWL (OWL-Time), Candidate Recommendation Draft, 15 November 2022 (2017 Recommendation lineage).](https://www.w3.org/TR/owl-time/)**\
Evidence reviewed: `STANDARD_SECTIONS`.\
Contribution: Temporal entities, positions, durations and interval relations.\
Noopedia research question: Check event occurrence vs state validity vs observation; preserve unknown endpoints and distinguish temporal reference systems. Temporal vocabulary does not define source interpretation.

**LR33 — [Yoshida, A.; Kato, Y.; Matsubara, S. (2024). Negation Scope Conversion: Towards a Unified Negation-Annotated Dataset. LREC-COLING, 12093–12099.](https://aclanthology.org/2024.lrec-main.1057/)**\
Evidence reviewed: `ABSTRACT`.\
Contribution: Compares differing scope annotation conventions and conversion between schemes.\
Noopedia research question: Test whether a shared scope contract is actually interpreted identically across validator, renderer and extractor; do not equate labels with operational semantics.

### Verification, provenance and reconstruction

**LR22 — [Fabbri, A.; Wu, C.-S.; Liu, W.; Xiong, C. (2022). QAFactEval: Improved QA-Based Factual Consistency Evaluation for Summarization. NAACL, 2587–2601.](https://aclanthology.org/2022.naacl-main.187/)**\
Evidence reviewed: `ABSTRACT`.\
Contribution: Question-answering and entailment signals for factual consistency.\
Noopedia research question: Potential complementary diagnostics for omissions and changes; not an authorization to reopen AUTOQA.

**LR23 — [Srikanth, N.; Rudinger, R. (2025). NLI under the Microscope: What Atomic Hypothesis Decomposition Reveals. NAACL.](https://aclanthology.org/2025.naacl-long.130/)**\
Evidence reviewed: `ABSTRACT`.\
Contribution: Atomic subproblems reveal logical inconsistencies in ordinary and defeasible natural-language inference.\
Noopedia research question: Test aggregate verdict vs component consistency, especially exception cases. Independently correct-looking components do not prove the complete expression.

**LR24 — [Wang, Y. et al. (2026). AFCS: Atomic-Fact-Conditioned Synthesis for Factual Knowledge Pretraining. Findings of EMNLP, 19268–19287.](https://aclanthology.org/2026.findings-emnlp.911/)**\
Evidence reviewed: `ABSTRACT`.\
Contribution: Source-grounded atomic extraction, local context expansion and generation of synthetic training text.\
Noopedia research question: Compare source coverage in paragraph-level vs atom-conditioned generation; secondary entities and time attributes matter. Training benchmark improvement does not demonstrate lossless reconstruction.

**LR25 — [Liao, J.; Wang, Y. (2026). Retrieve Few, Verify Many: Segment-Level Evidence Reuse for Long-Form Factuality Assessment. Findings of EMNLP, 33740–33753. (SegmentFact.)](https://aclanthology.org/2026.findings-emnlp.1584/)**\
Evidence reviewed: `ABSTRACT`.\
Contribution: Semantic segments and shared evidence pools reduce redundant retrieval across claims.\
Noopedia research question: Compare evidence reuse at molecule/segment level with independent per-atom retrieval, still check support of each target assertion. Optimize only after correctness is measured.

**LR27 — [Dejl, A.; Barry, J.; Pascale, A.; Carnerero-Cano, J. (2026). Comprehensiveness Metrics for Automatic Evaluation of Factual Recall in Text Generation. Findings of ACL, 34931–34966.](https://aclanthology.org/2026.findings-acl.1744/)**\
Evidence reviewed: `ABSTRACT`.\
Contribution: Compares NLI, QA and direct LLM approaches to missing information and underrepresented perspectives.\
Noopedia research question: Evaluate omissions and perspective coverage independently of unsupported additions; compare with frozen source obligations.

**LR28 — [Hwang, S. J.; Kim, S.; Kim, J.; Park, J.; Choi, Y. S. (2026). Atom-RAG: Atomic Fact-Centric Retrieval for Multi-Hop Reasoning. Findings of EMNLP.](https://aclanthology.org/2026.findings-emnlp.2323/)**\
Evidence reviewed: `ABSTRACT`.\
Contribution: Fact-granular indexing and decomposed queries for multi-hop evidence retrieval.\
Noopedia research question: Later compare atom retrieval with passage and molecule retrieval only when a real retrieval failure motivates it; retrieval relevance is not proof of entailment.

**LR30 — [Gardent, C.; Shimorina, A.; Narayan, S.; Perez-Beltrachini, L. (2017). The WebNLG Challenge: Generating Text from RDF Data. INLG, 124–133.](https://aclanthology.org/W17-3518/)**\
Evidence reviewed: `ABSTRACT`.\
Contribution: Text generation from sets of RDF triples, including content aggregation, lexicalization and reference generation.\
Noopedia research question: Study alternative output order and realization on identical semantic inputs; RDF triples do not capture all operators, source stance or epistemic requirements.

**LR32 — [W3C. PROV-O: The PROV Ontology. W3C Recommendation, 30 April 2013.](https://www.w3.org/TR/prov-o/)**\
Evidence reviewed: `STANDARD_SECTIONS`.\
Contribution: Interoperable provenance vocabulary based on entities, activities and agents.\
Noopedia research question: Compare provenance of source, extraction, interpretation and transformation, without conflating source support or origin independence with provenance metadata.

## Reading order and boundaries

1. Give particular priority to LR14–LR15 and LR34 (UMR and AnCast++) for atom vectorization and cross-sentence links. Read LR04–LR06, LR09, LR01 and LR19 alongside the completed MINI-04 and MINI-05 evidence. They address the currently demonstrated context, attachment and operator problems.
2. Then examine LR11, LR20, LR24 and LR30 for molecules and meaning-preserving composition; LR07, LR22, LR23, LR26 and LR27 for complementary error analysis, not a new autonomous verifier project.
3. Read LR02–LR03 and official [LegalRuleML examples](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/os/examples/normalized/) for a domain-specific comparison after core semantics. LR03 also has a [2026 preprint](https://doi.org/10.2139/ssrn.6602381); version-specific numerical results must not be combined with the later journal version.
4. Review multilingual semantic representations, frame roles, temporal/provenance vocabulary and retrieval optimization only where a test question motivates them. A standard or citation is not by itself a reason for implementation.

The [comparative research program](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md) groups these references by research question rather than prescribing one experiment per paper. The research coordinator maintains the current executable plan in the existing AM002 roadmap, with a separate legal-domain line if authorized.

## AM002-LIT-01 S01 — verified reading update (2026-11-25)

The original evidence labels above remain historical. **LR14 actual access in S01: `PARTIAL_TEXT`** (full [PDF](https://aclanthology.org/2024.lrec-main.229.pdf) accessible; abstract, §§1–2, selected §§3–6, §7, Figures 1–2 and Tables 1–2 inspected). Corpus annotation distinguishes sentence graphs and document-level coreference, temporal and modal dependencies; these are not atom-to-atom links by definition. Table 1 reports 2,202 sentence-level and 1,525 document-level annotated sentences; the Arapaho row and prose differ (406 vs 408). Table 2 describes conversion input (87,038 sentences), not a verified corpus of that size. No Noopedia accuracy or runtime conclusion. PDF CC BY-NC 4.0; [ELRA metadata](https://lrec.elra.info/lrec2024-main-0229) lists DOI 10.63317/4ev9m3z4e23n (ACL DOI field empty; resolution not separately tested).

New source-local references (IDs appended without renumbering; historical W/E deduplication incomplete):
- **LR35** — [UMR project. Uniform Meaning Representation (UMR) 0.9 Specification (heading dated 8 August 2022).](https://github.com/umr4nlp/umr-guidelines/blob/master/guidelines.md) 0.9 header; mutable master; commit NOT_VERIFIED; `PARTIAL_TEXT`. License: UNKNOWN.
- **LR36** — [UMR project. Document-Level Annotation, UMR Schema reference pages.](https://umr4nlp.github.io/web/UMRSchemaPages/Document-Level-Graph.html) tables current as of June 2025; live HTML; `FULL_TEXT`. License: UNKNOWN.
- **LR37** — [ÚFAL (Charles University). UMR File Format.](https://ufal.mff.cuni.cz/umr-parsing/umr-file-format) live format page, footer 2026; no numbered spec version; `FULL_TEXT`. License: UNKNOWN.
- **LR38** — [UMR project. UMR Relations & Rolesets (Roles and Reifications).](https://umr4nlp.github.io/web/UMRSchemaPages/Roles-and-Reifications.html) June 2025 reference page; `PARTIAL_TEXT`. License: UNKNOWN.
- **LR39** — [UMR project. Aspect Annotation.](https://umr4nlp.github.io/web/UMRSchemaPages/Aspect.html) June 2025 reference page; `FULL_TEXT`. License: UNKNOWN.
- **LR40** — [UMR project. Modal Annotation.](https://umr4nlp.github.io/web/UMRSchemaPages/Modal-Annotation.html) June 2025 reference page; `FULL_TEXT`. License: UNKNOWN.
- **LR41** — [UMR project. Discourse Relations.](https://umr4nlp.github.io/web/UMRSchemaPages/Discourse-Relations.html) June 2025 reference page; `PARTIAL_TEXT`. License: UNKNOWN.
- **LR42** — [UMR project. UMR data sets (official release links).](https://umr4nlp.github.io/web/data.html) live index; 1.0 and 2.0 listed; `FULL_TEXT`. License: UNKNOWN.
- **LR43** — [UMR 1.0 dataset, LINDAT/CLARIAH-CZ. Handle 11234/1-5198.](https://lindat.mff.cuni.cz/repository/xmlui/handle/11234/1-5198) 1.0, release 2023 (LR14 §4); `UNAVAILABLE`. License: Reported by LR14 §4.7: EN CC BY-SA 4.0; other languages CC BY-NC-ND 4.0; package not verified.
- **LR44** — [UMR 2.0 dataset, LINDAT/CLARIAH-CZ. Handle 11234/1-5902.](https://hdl.handle.net/11234/1-5902) 2.0, linked by LR42; no schema equivalence assumed; `UNAVAILABLE`. License: UNKNOWN.

The June 2025 reference pages and the 0.9-header mutable guideline are not an immutable common ruleset. Neither linked corpus was accessible; no corpus audit. LR15 and LR34 remain `TO_READ`. Details and exact locators: S01 source notes (internal), report (internal), cumulative source index (internal).


## AM002-LIT-01 S02 — LR15 reading and CR-03/LIT-B mapping (2026-11-25)

**LR15 actual access: `FULL_TEXT`** (all substantive sections and Appendix A; figures/tables visually checked; references not independently audited). [Chun & Xue 2024 PDF, pp. 40–52](https://aclanthology.org/2024.textgraphs-1.3.pdf). The parser builds sentence graphs and token-level document relations separately, then aligns them; missing events and incorrect alignment propagate downstream (§§3,6). Table 7 reports 61.5 comprehensive macro F1 on five English UMR 1.0 documents, not Noopedia accuracy. It does not provide an oracle fixed-node versus predicted-node comparison; its parentheses refer to reference preprocessing. Preserve this distinction when discussing MINI-05 E/L. LR35, LR36 and LR40 were rechecked in their respective versions; directional subset serialization remains version/example dependent. No new LR IDs; LR34 remains TO_READ for S03. See source notes (internal) and pipeline comparison (internal). This update supersedes earlier access labels for LR15 only, not other historical evidence.


## AM002-LIT-01 S03 — LR34 and the evaluation of document-level relations (2026-11-25)

**LR34 actual access: `FULL_TEXT`** — [Sun, Chun and Xue 2025, proceedings PDF](https://aclanthology.org/2025.findings-acl.1008.pdf), pp. 19642–19654, §§1–5, Limitations and Appendices A–C; formulas, figures and tables checked. AnCast++ aligns nodes, scores local and modal relations and evaluates temporal/coreference links after rule-constrained closure, with component-specific weights. The reported aggregate F1 is 51.9 for five English UMR 1.0 documents and 39.7 for seven Chinese documents (Tables 4–5; sentence-count-weighted macro). These are parser scores against annotation, not Noopedia accuracy. The lack of a Chinese temporal parser and a Table 6 count inconsistency are recorded; the article warns about cascading alignment errors and UMR-specific applicability. Use the method as a comparison reference, not as source verification or an admission gate. This dated note supersedes the LR34 TO_READ label in earlier snapshots only.

**LR45 — [umr4nlp/ancast, official repository](https://github.com/umr4nlp/ancast).** `PARTIAL_TEXT`: README/interface and MIT license label inspected, mutable main not pinned. Linked from LR34 footnote 1. No code audit, package installation or run. Historical W/E deduplication incomplete. Source notes (internal), report (internal), evaluation method (internal).


## S04 — LR05 Claimify (2026-11-25)
Actual access `PARTIAL_TEXT` (ACL PDF available; substantive sections, selected appendices and prompts reviewed; see source notes (internal)). DOI 10.18653/v1/2025.acl-long.348. Claimify separates verifiability selection, ambiguity handling and decomposition; its factual-claim coverage and retrieval-based context evaluation are not universal semantic fidelity criteria. Noopedia retains attributed nonfactual content and unresolved source readings. Report (internal). LR04/LR06 not newly read; no IDs added.


## S05 — MinIE and operator preservation (2026-11-25)

**LR09 reading update** (supersedes historical ABSTRACT access, not its original entry): `FULL_TEXT`, EMNLP 2017, pp. 2630–2640, DOI [10.18653/v1/D17-1278](https://doi.org/10.18653/v1/D17-1278), [PDF](https://aclanthology.org/D17-1278.pdf), §§1–8, tables 1–4 and Fig. 1. The study compares annotated triple minimization modes, not preservation of all source obligations. Its evaluation counts correct triples and uses word count as a compactness proxy. General negation scope and nested representations are not established; temporal/spatial annotations are future work. Noopedia comparison: S05 report (internal), operator and granularity proposal (internal), source notes (internal).

**LR46 — [uma-pi1/minie](https://github.com/uma-pi1/minie), official repository.** `PARTIAL_TEXT` (README/interface, version note and GPL-3.0 label; current master not pinned). Original 2017 snapshot linked by README but inaccessible; code not audited/run.

**LR47 — [MinIE labeling guide](https://www.uni-mannheim.de/media/Einrichtungen/dws/Files_Research/Software/MinIE/minie-labeling-guide.pdf).** `FULL_TEXT`, 6 pages, version/license unknown. F2/F7 evaluate local clauses independently of enclosing condition/negation; F3 permits some omission, F11 ignores coreference. This does not authorize world-claim promotion in Noopedia.

**LR48 — [University of Mannheim MinIE project resources](https://www.uni-mannheim.de/dws/research/resources/minie/).** `FULL_TEXT` (resource page); datasets and dictionary linked, raw files not inspected. Access 2026-11-25. Prior W/E deduplication remains incomplete because the historical working registers are absent.


## S06 — MATRES and temporal comparison (2026-11-25)

**LR19 reading update** (supersedes historical ABSTRACT access, not the original entry): `FULL_TEXT` of the ACL main paper, Ning, Wu & Roth, ACL 2018, pp. 1318–1328, [DOI](https://doi.org/10.18653/v1/P18-1122), [PDF](https://aclanthology.org/P18-1122.pdf), §§1–7, Tables 1–6, Figs. 1–3. MATRES separates comparable semantic axes and start-point relations; it is not a universal interval, factuality or temporal-provenance model. The expert pilot agreement (κ .84) and baseline (events/axes given) concern this narrower task, not full-source fidelity. ACL PDF omits the cited appendices.

**LR49 — [arXiv:1804.07828v2](https://arxiv.org/abs/1804.07828v2), same authors/title (14 May 2018).** `PARTIAL_TEXT`, alternate version of LR19, not independent evidence. Appendices A–C, Table 7 and Figs. 4–7 reviewed; anchorability vs actuality and separate ordering questions. License UNKNOWN.

**LR50 — [MATRES dataset page](https://cogcomp.github.io/MATRES/) and [CogComp official repository](https://github.com/CogComp/MATRES).** `PARTIAL_TEXT`, mutable master, commit not pinned. README, rawdata README and selected platinum rows establish release scope, axis subsets and eiid format, not full corpus validation. License UNKNOWN.

**LR51 — [authors' publication page](https://cogcomp.seas.upenn.edu/page/publication_view/834).** `PARTIAL_TEXT`; indexed description names separate annotation guidelines, but the direct dynamic page did not expose their URLs. Separate guideline documents `UNAVAILABLE` in this reading; paper and appendices provide the rules used here. License UNKNOWN.

LR36 temporal/modal tables (June 2025) revisited; LR31 not newly read. Report (internal), source access and locators (internal), temporal crosswalk (internal). W/E deduplication remains limited by absent historical registers.


## S07 access update — LR01 and LR02 (2026-11-25)

- **LR01** [OASIS OS 1.0 HTML](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/os/legalruleml-core-spec-v1.0-os.html), [PDF](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/os/legalruleml-core-spec-v1.0-os.pdf): `PARTIAL_TEXT`, selected §§2–3, 4.1–4.4, 5.6–5.7, 7 and Annex F; printed pp.22,23,29,38,42,78,80,81,86,88 visually checked. Normative conformance differs from source/semantic fidelity, logic execution and legal applicability. Exact context/operand targets and defeasible priority are useful comparisons. Notices/OASIS copyright conditions apply; no external copies distributed. Source notes (internal).
- **LR02** Lam & Hashmi [DOI](https://doi.org/10.1017/S1471068418000339): `ABSTRACT_ONLY` (online 2018, journal 2019), translation to modal defeasible logic; no verified 2021 engine implementation. LR03 unchanged, not read.
- **LR52** [Official normalized example index](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/os/examples/normalized/): `FULL_TEXT` for directory listing only, OS 1.0, date 2021-08-30.
- **LR53** [ex3-deontic-normal.lrml](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/os/examples/normalized/ex3-deontic-normal.lrml): standalone `UNAVAILABLE`; LR01 Annex F Ex8–10 pp.80–81 fn46–48 read as excerpts.
- **LR54** [ex6-temporal-normal.lrml](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/os/examples/normalized/ex6-temporal-normal.lrml): standalone `UNAVAILABLE`; LR01 Ex27–29 pp.86–87 fn65–67 excerpts.
- **LR55** [ex8-defeasible-normal.lrml](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/os/examples/normalized/ex8-defeasible-normal.lrml): standalone `UNAVAILABLE`; LR01 Ex1–4 p.78 fn40–43 excerpts.
- **LR56** [ex9-alternatives-normal.lrml](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/os/examples/normalized/ex9-alternatives-normal.lrml): standalone `UNAVAILABLE`; LR01 Ex11–12 p.81 fn49–50 excerpts.
- **LR57** [ex12-USC_17_504_context-normal.lrml](https://docs.oasis-open.org/legalruleml/legalruleml-core-spec/v1.0/os/examples/normalized/ex12-USC_17_504_context-normal.lrml): standalone `UNAVAILABLE`; LR01 Ex37–38 p.88 fn75–76 excerpts; prose/XML target discrepancy documented. Not a verified current-law reference.

No change to prior IDs or historical access labels. Separate example file bytes and schemas not inspected. S07 report (internal).


## S08 — synthesis and primary-source recheck (2026-11-25)
The six approaches (seven reading stages) have a scoped comparison in S08 synthesis (internal). LR14 and LR36 structural/temporal rules, LR15 p.47 error analysis and Table 7, LR34 §2.4–2.5 including Fig.3/Tables 2–3, LR05 §3.3/§5.1/§9, LR09 §5/§6.4, LR19 §3–4 and LR01 §4.4 were revisited; see exact recheck locators (internal). Cumulative access levels are unchanged: LR14/LR05/LR01 PARTIAL_TEXT, LR15/LR34/LR09/LR19 FULL_TEXT; companion resources retain their individual statuses. No corpus or code run, no new LR identifiers, no claim all LR01–57 were read. LR11 DisSim and LR30 WebNLG remain NOT_ACCESSED; targeted reading is proposed before finalizing CR-05/06 and LIT-C, along with selective additional LIT-C sources only if needed. Prior access labels/history preserved. The W/E ledger is absent; no complete historical bibliographic deduplication claim.


## LIT-C targeted reading update (2026-11-26; research only)

LR11 DisSim (INLG 2019, §§2–6; DOI 10.18653/v1/W19-8662) and LR30 WebNLG (INLG 2017, §§1–6 selected; DOI 10.18653/v1/W17-3518) are now `READ_SCOPED / PARTIAL_TEXT`, superseding the historical NOT_ACCESSED snapshot for these two IDs. DisSim motivates local context hierarchies but its discourse labels and syntactic split do not establish exact operator scope or source support; WebNLG distinguishes microplanning from content selection and surface form from meaning. See report (internal) and access ledger (internal).

Companion IDs (deduplicated within supplied LR01–57, not against the unavailable complete historical W/E ledger):
- **LR58** Niklaus et al. (2019), [Transforming Complex Sentences into a Semantic Hierarchy](https://aclanthology.org/P19-1333/), ACL 3415–3427, DOI 10.18653/v1/P19-1333. PARTIAL_TEXT; Fig.1 and Fig.3, Tables 3–5. Scope-preserving decomposition is not guaranteed; joint quantity in Fig.1 is a useful analytical warning.
- **LR59** Niklaus, Freitas & Handschuh (2022), [Shallow Discourse Parsing for Open Information Extraction and Text Simplification](https://aclanthology.org/2022.codi-1.9/), CODI 64–76. PARTIAL_TEXT; §3, Tables 1–3. Distinguish conditional precision on aligned pairs from coverage, and rhetorical classification from semantic support.
- **LR60** Castro Ferreira et al. (2020), [The 2020 Bilingual, Bi-Directional WebNLG+ Shared Task: Overview and Evaluation Results](https://aclanthology.org/2020.webnlg-1.7/), 55–76. PARTIAL_TEXT; human evaluation criteria, §6–7; EN/RU generation and parsing, not a universal language-independent knowledge model.
- **LR61** [DisSim project repository](https://github.com/Lambda-3/DiscourseSimplification), PARTIAL_TEXT, unpinned project-page access only, no code audit.
- **LR62** [WebNLG Challenge 2020 official description](https://synalp.gitlabpages.inria.fr/webnlg-challenge/challenge_2020/), PARTIAL_TEXT, task and evaluation description only; corpus not downloaded.

No LR06/LR20/LR24–26 status change, no new experiment or runtime validation; no claim the entire LIT-C package or AM002 is closed.
