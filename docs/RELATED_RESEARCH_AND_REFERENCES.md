# Noopedia — Related research and references

**Literature inventory and comparative research basis.** Initial inventory: 25 November 2026. The purpose is to relate Noopedia's research to existing work, discover transferable methods, and specify falsifiable comparisons. This is not a systematic review, a claim of priority or novelty, an implementation inventory, or a list of formal dependencies.

**Working entry points.** [Current per-source register](#living-register) · [reading queue](#reading-queue) · [scientific programme](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#project-wide-research-agenda). Earlier access notes below are dated records.

## Evidence and reference status

- The bibliography combines historical annotations, a staged literature review, and a publication metadata check. A citation in this inventory is not necessarily a source read in full. The literature motivates **research questions**, not evidence of implemented Noopedia mechanisms.
- `STANDARD_SECTIONS` / `PUBLISHER_SECTIONS`: relevant sections available and inspected; `ABSTRACT` / `PUBLISHER_ABSTRACT`: abstract or preview inspected; `BIBLIOGRAPHIC_RECORD`, `DATASET_CATALOG`, `AUTHOR_PROJECT_AND_METADATA`: bibliographic/project-level evidence only. None of these labels asserts reproduction. Full-text analysis, redistribution rights and experimental reproduction are separate claims. See the [results registry](RESEARCH_TESTS_AND_RESULTS.md) for the experiments that actually ran; a paper's measurements are never Noopedia results.
- In the original staged inventory LR01–LR62 are stable local bibliography IDs, not experiment IDs. The earlier W01–W56/E11–E26 bibliography has not been fully reconciled by DOI and title. This inventory is not exhaustive.
- Noopedia atoms are not identical to independent fact-checking claims, OpenIE tuples, AMR nodes or LegalRuleML rules. Noopedia needs source assertions, contextual interpretation, normalized propositions, explicit dependencies, provenance and multiple compositions; each mapping must be checked.

**AM002-LIT-01 S00 access note (2026-11-25).** The 34 existing LR IDs and cited URLs were inventoried from this document. No external primary source was opened during this preparation step; entries are `TO_READ` for the staged study and actual access is `NOT_ACCESSED`, with the earlier evidence labels retained as historical records. Source versions, licenses and external links will be verified when the relevant sources are read. The source index (internal) in the full research archive records this distinction. At that stage the W/E ledger was absent from the `docs/`-only input, so historical deduplication remains incomplete. UMR LR14/LR15 and AnCast++ LR34 have priority.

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

<a id="living-register"></a>
## Living literature register

**2026-11-28 · Use in AM002 R13 stage 1.** R13 crosswalk in the exact delivery (workspace: `docs_work/tests/AM002/RUN_STATE.md#r13-offline`) routes LR63/64/66 to binding and supported unknowns, LR67/68/77/86 to joint grounds and exact versioned evidence, and LR91 to the boundary between repeated and independent evidence. These are uses of the recorded extracts / partial readings; no new primary-publication verification, literature rating or parallel register.

A record describes a particular work, release, specification or edition and the question for which it was inspected. A source can have several questions with different outcomes. Append dated changes, identify which earlier assessment they qualify and keep the historical source notes. The following axes are independent.

| Axis | Values and evidence required |
|---|---|
| Discovery and identity | **Located** captures a candidate with a recoverable reference. **Metadata checked** identifies the verified title, authors or responsible organization, edition/date and primary locator. A working URL alone leaves the record at located. A preprint, release and journal version may need separate treatment. |
| Reading | **Uninspected**, **record**, **abstract**, **partial**, **full**. Full identifies the named object, including a single guide page or directory when applicable. Access to a PDF does not establish that it was read. Record the precise sections inspected. |
| Comparison | **Lead** identifies a question; **compared** requires a stated mechanism, point of correspondence and limit. For an annex versus a missing standalone file, keep separate judgments. |
| Applicability | **Unconfirmed**, **reusable in stated scope**, or **inapplicable for this question** with reason. Reusable may describe a definition, benchmark design or negative witness. Empirical transfer to Noopedia requires its own justification. |
| Next action | **Read**, **compare**, **experiment needed**, **defer**, or **no further study for this question** with a reason. Several actions can coexist. Closing a lookup never closes the linked scientific direction. |

**Ledger consolidation date: 28 November 2026.** Original study dates and sections are given in the dated notes. The initial ledger below consolidates the historical publication check, staged S01–S08 and LIT-C access notes and the project-wide reading cards. It introduces no new access claims for LR01–LR91. “Located” deliberately leaves bibliographic fields open where a qualified identity check is not specifically documented. “Full (resource)” covers only the page/listing/guide named in that row. A reading of a companion cannot upgrade a parent article. A source's next action is a proposed research decision. For old unexecuted leads a future experiment is conditional on a useful comparison.

<a id="reading-queue"></a>
### Priority reading by expected change to a scientific decision

| Order | Sources and specific reading | Decision or stopping rule |
|---|---|---|
| 1 | LR64 accessibility and binding, LR63 formation/conversion; LR69 revision postulates and LR85 original chapter; LR91 copying assumptions | Resolve which guarantees have a countermodel and whether independence is observable. Reuse exact prior results first. A new theorem about the general model stays coordinated with published ASTRA-R1/R2 work. |
| 2 | LR67 positive-query derivations, LR68 selectors, LR92 cell/row semantics and LR93 canvas/annotation; LR14/15/34 and exact LR43/44 release only for an unresolved UMR endpoint | Draft one typed evidence or relation comparison. Stop if the necessary element is absent or the existing crosswalk answers the question. |
| 3 | LR01 and LR53–57 for unresolved standalone rule interchange; LR77/78 scoring, LR75 assessment criteria, LR76 annotation and LR88 historical time | Pin a control for CR-09 or TS001 without repeating S07, R12 or C1. Record inaccessible files separately from annex evidence. |
| 4 | LR79 validator, LR74 assessor disagreement, LR90 access conditions, LR80 and LR82/83 time splits and baselines, LR87 actual comparison workflow | Determine whether independence, reader benefit or novelty can be evaluated fairly. Extend reading when a concrete claim depends on an unstated assumption. |

### Continuous discovery and update procedure

Start from a missing distinction in any project area. A researcher records the route, reader question and a discriminating example. Search relevant primary publication indexes and standards, then check references and forward citations from the closest work. Record search date, terms, inclusion reason, edition and access limits. Deduplicate by identifier, title and version, and look for existing LR/W/E identifiers before assigning a new one. When new versions or contrary evidence arrive, repeat the search for that question.

At protocol design, at scientific closeout and when a contrary source is reported, the researcher responsible for the question checks the ledger for duplicates, stale versions and unread decision-critical sections. On handoff, record the review date, researcher, search scope and next trigger. A no-hit search or inaccessible item remains visible with the query and route tried.

For each admitted source, record the fields above, selected sections, external result and assumptions, the corresponding Noopedia layer, what transfers, what fails to transfer and a dated next action. Read until the decision can be justified. Route reusable knowledge or a proposed minimum comparison to the [scientific programme](COMPARATIVE_SEMANTIC_RESEARCH_PROGRAM.md#project-wide-research-agenda); record an actual run and its status only in the results registry. Retain negative and deferred assessments. No fixed search schedule, invocation of a model, or blanket re-reading of completed studies is implied.

**Record for the next update.** Date and contributor · stable reference and version · owning route and question · discovery terms or source of referral · primary locator · identity status · sections actually read and reading depth · comparison to a named Noopedia layer · reusable result and assumptions · unresolved transfer and any required control · next action or reason to stop · earlier record qualified. Put this entry in the existing source record or add a new LR entry after checking aliases.

### Per-source status and research question

| ID | Identity | Reading depth | Comparison | Reusable element or applicability | Next action | Linked Noopedia question |
| --- | --- | --- | --- | --- | --- | --- |
| LR01 | Located | Partial | Compared | norm/context distinctions | Read residual; test transfer if needed | CR-09 · scope and authority of a norm |
| LR02 | Located | Abstract | Compared | Unconfirmed | Read residual; test transfer if needed | CR-09 · does rule translation preserve defeasibility? |
| LR03 | Checked | Record; prior access disputed | Lead | Unconfirmed | Read; compare before testing | CR-09 · what changes between the source and an interchange language? |
| LR04 | Located | Abstract (historical) | Lead | Unconfirmed | Read; compare before testing | CR-01 · what context licenses a stand-alone reading? |
| LR05 | Located | Partial | Compared | uncertainty and decontextualization controls | Read residual; test transfer if needed | CR-01 · does abstraction preserve unresolved alternatives? |
| LR06 | Located | Abstract (historical) | Lead | Unconfirmed | Read; compare before testing | CR-01/06 · which content is target, which is context? |
| LR07 | Located | Abstract (historical) | Lead | Unconfirmed | Read; compare before testing | CR-06 · supported output versus omitted source obligations |
| LR08 | Located | Abstract (historical) | Lead | Unconfirmed | Read; compare before testing | CR-07 · evidence retrieval versus pinned-source fidelity |
| LR09 | Located | Full (paper) | Compared | operator-preservation control | Read residual; test transfer if needed | CR-02 · can a moved operator change a claim? |
| LR10 | Located | Record or project page | Lead | Unconfirmed | Read; compare before testing | CR-01 · how much meaning can clause splitting retain? |
| LR11 | Located | Partial | Compared | core/context baseline | Read residual; test transfer if needed | CR-05 · can rhetorical group structure aid selection? |
| LR12 | Located | Record or project page | Lead | Unconfirmed | Read; compare before testing | CR-03 · when is a graph node an assertion? |
| LR13 | Located | Abstract (historical) | Lead | Unconfirmed | Read; compare before testing | CR-08 · how stable are semantic units across languages? |
| LR14 | Checked | Partial | Compared | sentence/document distinction | Read residual; test transfer if needed | CR-03 · document-level links versus atom endpoints |
| LR15 | Checked | Full (paper) | Compared | pipeline comparison | Read residual; test transfer if needed | CR-03 · when does node misalignment propagate to the edge? |
| LR16 | Located | Abstract (historical) | Lead | Unconfirmed | Read; compare before testing | CR-08 · bilingual meaning comparison under fixed readings |
| LR17 | Located | Record or project page | Lead | Unconfirmed | Read; compare before testing | CR-03 · can two labels preserve the same role signature? |
| LR18 | Located | Record or project page | Lead | Unconfirmed | Read; compare before testing | CR-03 · whose commitment to the embedded event is recorded? |
| LR19 | Located | Full (paper) | Compared | start-point ordering cases | Read residual; test transfer if needed | CR-04 · which event points does an order compare? |
| LR20 | Located | Abstract (historical) | Lead | Unconfirmed | Read; compare before testing | CR-05 · what may discourse structure license in a molecule? |
| LR21 | Located | Record or project page | Lead | Unconfirmed | Read; compare before testing | CR-02 · which expressions fall under negation? |
| LR22 | Located | Abstract (historical) | Lead | Unconfirmed | Read; compare before testing | CR-06 · what does a QA consistency check omit? |
| LR23 | Located | Abstract (historical) | Lead | Unconfirmed | Read; compare before testing | CR-02/06 · does the whole entail its decomposed parts? |
| LR24 | Checked | Abstract (historical) | Lead | Unconfirmed | Read; compare before testing | CR-06 · does conditioning preserve what the source licenses? |
| LR25 | Checked | Abstract (historical) | Lead | Unconfirmed | Read; compare before testing | CR-07 · when can one evidence segment serve several claims? |
| LR26 | Checked | Abstract (historical) | Lead | Unconfirmed | Read; compare before testing | CR-02/06 · which element carries the qualifier? |
| LR27 | Checked | Abstract (historical) | Lead | Unconfirmed | Read; compare before testing | CR-06 · how should source recall be scored? |
| LR28 | Checked | Abstract (historical) | Lead | Unconfirmed | Read; compare before testing | CR-07 · which multi-hop candidates bring their dependencies? |
| LR29 | Checked | Abstract (historical) | Lead | Unconfirmed | Read; compare before testing | CR-06 · does verification transfer to a reconstructed compound? |
| LR30 | Located | Partial | Compared | graph realization task | Read residual; test transfer if needed | CR-06 · what meaning survives graph realization? |
| LR31 | Located | Partial (dated versions) | Compared | point/interval vocabulary | Read residual; test transfer if needed | CR-04 · does a time point determine an interval? |
| LR32 | Located | Partial (§ on derivation) | Compared | derivation terminology | Read residual; test transfer if needed | CR-07 · can a derivation path explain source dependence? |
| LR33 | Checked | Abstract (historical) | Lead | Unconfirmed | Read; compare before testing | CR-02 · do two negation conventions select the same operand? |
| LR34 | Checked | Full (paper) | Compared | relation-specific evaluation | Read residual; test transfer if needed | CR-03 · which relation-specific errors evade aggregate agreement? |
| LR35 | Located | Partial | Compared | Unconfirmed | Read residual; test transfer if needed | CR-03 · which UMR constructs map to a typed endpoint? |
| LR36 | Located | Full (resource) | Compared | document dependencies | Read residual; test transfer if needed | CR-03 · which document-level dependencies require context? |
| LR37 | Located | Full (resource) | Compared | serialization notation | Read residual; test transfer if needed | CR-03 · what survives UMR serialization? |
| LR38 | Located | Partial | Compared | Unconfirmed | Read residual; test transfer if needed | CR-03 · how do reified roles bind? |
| LR39 | Located | Full (resource) | Compared | aspect terminology | Read residual; test transfer if needed | CR-04 · when does aspect distinguish phase? |
| LR40 | Located | Full (resource) | Compared | modal holder distinction | Read residual; test transfer if needed | CR-02/03 · who owns modal scope? |
| LR41 | Located | Partial | Compared | Unconfirmed | Read residual; test transfer if needed | CR-05 · when does a discourse relation affect grouping? |
| LR42 | Located | Full (resource) | Compared | release discovery | Closed here — release-directory locator already identified; inspect a selected release separately | CR-03 · which UMR data release contains the needed construction? |
| LR43 | Located | Uninspected | Lead | Unconfirmed | Obtain object; read, then compare | CR-03 · can a pinned UMR 1.0 example support the comparison? |
| LR44 | Located | Uninspected | Lead | Unconfirmed | Obtain object; read, then compare | CR-03 · does UMR 2.0 cover the same residual? |
| LR45 | Located | Partial | Compared | Unconfirmed | Read residual; test transfer if needed | CR-03 · which alignment assumptions affect scores? |
| LR46 | Located | Partial | Compared | Unconfirmed | Read residual; test transfer if needed | CR-02 · what does a MinIE implementation preserve? |
| LR47 | Located | Full (resource) | Compared | published labelling rules | Read residual; test transfer if needed | CR-02 · which annotations retain scope in a shortened tuple? |
| LR48 | Located | Full (resource) | Compared | artifact location | Closed here — resource page already located; any implementation question belongs to LR46 | CR-02 · where is the relevant MinIE artifact? |
| LR49 | Located | Partial | Compared | appendix distinctions | Read residual; test transfer if needed | CR-04 · what did the MATRES appendix actually label? |
| LR50 | Located | Partial | Compared | Unconfirmed | Read residual; test transfer if needed | CR-04 · which released pairs compare starts? |
| LR51 | Located | Partial | Compared | Unconfirmed | Read residual; test transfer if needed | CR-04 · where are temporal annotation instructions? |
| LR52 | Located | Full (resource) | Compared | directory inventory | Closed here — directory inventory sufficient; individual XML content is a separate question | CR-09 · which official normalized examples are listed? |
| LR53 | Located | Uninspected | Lead | Unconfirmed | Obtain object; read, then compare | CR-09 · how is deontic force encoded in the standalone file? |
| LR54 | Located | Uninspected | Lead | Unconfirmed | Obtain object; read, then compare | CR-09 · how is time attached in the standalone file? |
| LR55 | Located | Uninspected | Lead | Unconfirmed | Obtain object; read, then compare | CR-09 · how is priority recorded in the standalone file? |
| LR56 | Located | Uninspected | Lead | Unconfirmed | Obtain object; read, then compare | CR-09 · what keeps alternatives distinct in the standalone file? |
| LR57 | Located | Uninspected | Lead | Unconfirmed | Obtain object; read, then compare | CR-09 · which context qualifies the norm in the standalone file? |
| LR58 | Located | Partial | Compared | simplification hierarchy | Read residual; test transfer if needed | CR-05 · is a simplification hierarchy usable as membership? |
| LR59 | Located | Partial | Compared | matched discourse contrasts | Read residual; test transfer if needed | CR-05 · does a matched discourse label preserve joint context? |
| LR60 | Located | Partial | Compared | bidirectional evaluation setup | Read residual; test transfer if needed | CR-06 · how does the reverse graph task change evaluation? |
| LR61 | Located | Partial | Compared | project locator | Closed here — project locator established; pin code only for a new execution question | CR-05 · where can the DisSim baseline be pinned? |
| LR62 | Located | Partial | Compared | task locator | Closed here — challenge locator established; evaluation details belong to LR60 | CR-06 · which public task direction is comparable? |
| V61 | Checked | Partial (§61) | Compared | Historical framing of common inquiry | Closed for §61; read adjacent text if extending attribution | CR-10 · which reader task makes common inquiry observable? |
| LR63 | Checked | Partial (extract) | Compared | Unconfirmed | Read indicated residual; test local transfer if needed | CR-02 · may a bound operand be substituted? |
| LR64 | Checked | Partial | Compared | bound-reference counterexamples | Read indicated residual; test local transfer if needed | CR-01/02 · which referent remains accessible after decomposition? |
| LR65 | Checked | Abstract | Compared | Unconfirmed | Read indicated residual; test local transfer if needed | CR-03/08 · which ontology commitments survive translation? |
| LR66 | Checked | Partial (standard) | Compared | open-world distinction | Read indicated residual; test local transfer if needed | CR-02 · absent or explicitly false? |
| LR67 | Checked | Partial | Compared | positive derivation algebra | Read indicated residual; test local transfer if needed | CR-07 · joint or alternative derivation? |
| LR68 | Checked | Partial (standard) | Compared | selector definitions | Read indicated residual; test local transfer if needed | CR-07 · what coordinate system pins a cited occurrence? |
| LR69 | Checked | Partial | Compared | bounded revision baseline | Read indicated residual; test local transfer if needed | CR-11 · which accepted view changes on withdrawal? |
| LR70 | Checked | Partial | Compared | admissibility definitions | Read indicated residual; test local transfer if needed | CR-11 · attack on what, with which defence? |
| LR71 | Checked | Partial | Compared | agent-relative observation | Read indicated residual; test local transfer if needed | TS001.07 · reporting versus knowing versus collective availability |
| LR72 | Checked | Partial | Compared | intervention/observation distinction | Read indicated residual; test local transfer if needed | CR-04 · attributed cause versus identifiable intervention |
| LR73 | Checked | Abstract + companion sections | Compared | unknown versus no value (companion) | Read indicated residual; test local transfer if needed | CR-03 · which qualifier survives statement exchange? |
| LR74 | Checked | Abstract | Compared | retain dissent as an annotation option | Read indicated residual; test local transfer if needed | TS001.07 · when does disagreement convey a perspective? |
| LR75 | Checked | Partial | Compared | oppositional retrieval setup | Read indicated residual; test local transfer if needed | TS001.07 · compatible emphasis beyond opposed positions |
| LR76 | Checked | Abstract | Compared | reason-coverage question | Read indicated residual; test local transfer if needed | CR-11 · can reasons be covered without premature resolution? |
| LR77 | Checked | Partial | Compared | rationale/distractor task design | Read indicated residual; test local transfer if needed | CR-07 · does a rationale support this exact claim? |
| LR78 | Checked | Partial | Compared | citation precision/recall split | Read indicated residual; test local transfer if needed | TS001.05/.08 · how much of an answer has actual evidential support? |
| LR79 | Checked | Partial | Compared | replication structure | Read indicated residual; test local transfer if needed | Volunteer §11 · is an extra executor independently informative? |
| LR80 | Checked | Abstract | Compared | historical conceptual precedent | Read indicated residual; test local transfer if needed | CR-12 · can separated premises yield a testable link? |
| LR81 | Checked | Abstract | Compared | generate/test distinction | Read indicated residual; test local transfer if needed | CR-12 · when has a proposed hypothesis been tested? |
| LR82 | Checked | Abstract | Compared | benchmark task separation | Read indicated residual; test local transfer if needed | CR-12 · does the data justify the proposed relationship? |
| LR83 | Checked | Partial | Compared | retrieval/composition/ranking split | Read indicated residual; test local transfer if needed | CR-12 · which failure belongs to retrieval, composition or ranking? |
| LR84 | Checked | Abstract | Compared | Unconfirmed | Read indicated residual; test local transfer if needed | CR-03/06 · does a learned role change a typed readout? |
| LR85 | Located | Record | Lead | Unconfirmed | Read primary text; compare | CR-11 · can conflict be distinguished from lack of evidence? |
| LR86 | Checked | Partial | Compared | statement-plus-annotation example | Read indicated residual; test local transfer if needed | CR-07 · can an assertion travel with its source and scope? |
| LR87 | Checked | Abstract | Compared | Unconfirmed | Read indicated residual; test local transfer if needed | CR-10/12 · can contributions be compared across papers? |
| LR88 | Checked | Partial | Compared | valid/transaction time distinction | Read indicated residual; test local transfer if needed | TS001.07/.09 · when was the change valid and recorded? |
| LR89 | Checked | Record | Lead | Unconfirmed | Read primary text; compare | TS001.07 · who held this view at the earlier date? |
| LR90 | Checked | Record + companion sections | Compared | access conditions (companion) | Read indicated residual; test local transfer if needed | CR-10 / volunteer §11 · what remains inspectable if access is restricted? |
| LR91 | Checked | Partial | Compared | copying as alternative explanation | Read indicated residual; test local transfer if needed | CR-07 · can dependence vary from claim to claim? |
| LR92 | Checked | Partial (standard) | Compared | row/source-row distinction | Experiment needed for multimodal claim fidelity | CR-07 · does a cell retain the relevant row key, heading and unit? |
| LR93 | Checked | Partial (standard) | Compared | spatial or temporal canvas target | Experiment needed for multimodal claim fidelity | CR-07/13 · which canvas region or time selection anchors the evidence? |

<a id="project-wide-reading"></a>
### Project-wide reading notes and transferable results

The following source cards carry forward the passages inspected, specific contribution, Noopedia comparison, limit and remaining reading. V61 is an existing historical-source label. LR63–LR91 continue the earlier LR sequence. Historical LR01–LR62 annotations and subsequent reading corrections above remain part of this register.

#### V61 · Scientific Thought as a Planetary Phenomenon

V. I. Vernadsky, 1991 edition, Moscow, Nauka (USSR Academy of Sciences). [Russian source text](https://infoliolib.ru/philos/vernadsky/nmysl3.html).

**Access — SECTIONS.** Chapter 3, §61, including the paragraph after the description of a common scientific apparatus. Edition separately checked in the Russian State Library catalogue.

**Contribution.** Observations from many investigators become available in a common form for criticism and further work. The freedom and social conditions of inquiry matter in the same passage.

**Use in Noopedia.** Unity motivates common access to evidence. Test continuity through recoverable changes of interpretation and commonality through another investigator’s ability to challenge a claim.

**Limit.** This is a historical and philosophical source. The three named project principles and its data structures are Noopedia’s formulation.

**Further reading and test.** Read adjacent chapters before extending the historical attribution. CR-10 and TS001.09.

#### LR63 · A formulation of the simple theory of types

Alonzo Church, 1940, Journal of Symbolic Logic. [Primary source or identified edition](https://doi.org/10.2307/2266170).

**Access — EXTRACT.** Publisher extract and citation, not the development of the calculus.

**Contribution.** The paper formulates simple type theory with lambda conversion.

**Use in Noopedia.** Type the distinction between an individual, a predicate and an expression denoting a proposition. Ask whether substituting a coextensional description under attribution preserves the claim.

**Limit.** The existence of typed terms supplies neither a decidable equivalence algorithm for arbitrary prose nor a source anchor.

**Further reading and test.** Read formation and conversion rules before defining a restricted fragment in CR-02/08.

#### LR64 · A Theory of Truth and Semantic Representation

Hans Kamp, 1981, Formal Methods in the Study of Language, Mathematisch Centrum, Amsterdam. [Primary source or identified edition](https://brill.com/edcollchap-oa/book/9789004252882/BP000014.pdf).

**Access — SECTIONS.** Original bibliographic record at Stuttgart and the reprinted text, worked examples (14), (15), and the donkey sentence following them.

**Contribution.** A conditional or quantified sentence can introduce referents accessible in a subordinate discourse representation. The embedding condition determines what follows.

**Use in Noopedia.** Give the same entity label to two scoped occurrences, then change which antecedent binds a pronoun. A correct atom consumer must recover the binding under reordering.

**Limit.** The fragment addresses specific readings. A discourse referent is neither an object identity decision nor a published assertion.

**Further reading and test.** Read the accessibility construction in full. Use CR-01/02 foils before enlarging a schema.

#### LR65 · A Translation Approach to Portable Ontology Specifications

Thomas R. Gruber, 1993, Knowledge Acquisition. [Primary source or identified edition](https://tomgruber.org/writing/ontolingua-kaj-1993/).

**Access — ABSTRACT.** Author’s article page, abstract and account of Ontolingua.

**Contribution.** An explicit vocabulary of commitments can be translated into target representations with different expressive power.

**Use in Noopedia.** For every proposed predicate alias document role signature, inversion rules and what a target loses. Two labels in one bilingual dictionary cannot certify identity.

**Limit.** Portability of declarations gives no extraction or round-trip guarantee.

**Further reading and test.** Read translation constraints and frame ontology examples. CR-03 and CR-08.

#### LR66 · OWL 2 Web Ontology Language Primer (Second Edition)

W3C OWL Working Group, 2012, W3C Recommendation. [Primary source or identified edition](https://www.w3.org/TR/owl2-primer/).

**Access — STANDARD_SECTIONS.** Introduction and passage contrasting open-world inference with database constraints.

**Contribution.** Absence of an assertion need not settle its negation. Constraint checking and entailment answer different questions.

**Use in Noopedia.** Construct a pair with a missing role filler and an explicitly excluded filler. Decide what each permits the reader to answer.

**Limit.** OWL axioms alone cannot encode the editorial authority, rights, or historical evidence for making the assertion.

**Further reading and test.** Read class expressions and individual equality before CR-02/R12 H-P interoperability work.

#### LR67 · Provenance Semirings

Todd J. Green, Grigoris Karvounarakis and Val Tannen, 2007, ACM PODS. [Primary source or identified edition](https://www.cs.ucdavis.edu/~green/papers/pods07.pdf).

**Access — SECTIONS.** Abstract and §3 construction of tagged tuples, union and join.

**Contribution.** For positive relational queries, input annotations compose across alternative and joint derivations. The operation depends on how an output was derived.

**Use in Noopedia.** Preserve separate expressions for “one of two sources suffices” and “both observations jointly support a report”. Reuse the algebra as an explicit derivation baseline.

**Limit.** Database derivability does not imply probabilistic independence, joint logical sufficiency in natural language, or world truth.

**Further reading and test.** Read treatment of recursion only if the first CR-07 comparison needs it.

#### LR68 · Web Annotation Data Model

Robert Sanderson, Paolo Ciccarese and Benjamin Young (eds.), 2017, W3C Recommendation. [Primary source or identified edition](https://www.w3.org/TR/annotation-model/).

**Access — STANDARD_SECTIONS.** Selector definitions, especially Text Quote, Text Position and Data Position, and Example 24.

**Contribution.** Text position uses a normalized character stream and half-open bounds. Position selectors require care across versions.

**Use in Noopedia.** Compare each source representation, normalization, coordinate convention and exact extracted bytes before interchanging an anchor.

**Limit.** Agreement on two integers leaves encoding and target version unspecified. The Recommendation cannot certify entailment.

**Further reading and test.** Use CR-07 multibyte and repeated-quote controls. Read state and selector refinements before an adapter. The [exact-expression design](EXACT_SOURCE_EXPRESSIONS_AND_ASSEMBLY.md#4-versioned-addressability-and-selectors) uses this already recorded reading as a locator comparison: byte, decoded code-point, typed region and rendition remain different pinned targets. It does not import W3C selector semantics into S1 or upgrade the recorded literature access.

#### LR69 · On the logic of theory change: Partial meet contraction and revision functions

Carlos E. Alchourrón, Peter Gärdenfors and David Makinson, 1985, Journal of Symbolic Logic. [Primary source or identified edition](https://www.cs.huji.ac.il/w~lehmann/nonmon/AGM_JSL.pdf).

**Access — SECTIONS.** Introduction, selection-function construction and selected finite-theory observations in §§4–5. Proofs not reconstructed.

**Contribution.** Contraction can retain the intersection of selected maximal remainders. Selection assumptions affect the resulting belief set.

**Use in Noopedia.** Study revision of a particular accepted view alongside immutable source statements. Specify what is to be withdrawn, by whom, and which support survives.

**Limit.** A set of attributed, possibly conflicting observations is not one deductively closed belief set. Recovery postulates need an explicit scope.

**Further reading and test.** Compare view-local revision with retaining alternatives. CR-11 and TS001.09.

#### LR70 · On the acceptability of arguments and its fundamental role in nonmonotonic reasoning, logic programming and n-person games

Phan Minh Dung, 1995, Artificial Intelligence. [Primary source or identified edition](https://cse-robotics.engr.tamu.edu/dshell/cs631/papers/dung95acceptability.pdf).

**Access — SECTIONS.** Abstract, definitions of acceptability and admissibility, and Lemma 10/Theorem 11 passages.

**Contribution.** In a framework with arguments and attacks, admissibility depends on conflict-freeness and defence. Distinct extensions can coexist.

**Use in Noopedia.** Separate attack on a conclusion, attack on the reliability of its evidence, and disagreement about which source meant what before constructing an attack graph.

**Limit.** An abstract framework does not tell the system which pair of source claims constitutes an attack. Admissible need not mean true.

**Further reading and test.** Compare symmetric disagreement and a defeated objection against manually specified attacks. CR-11.

#### LR71 · Knowledge and Common Knowledge in a Distributed Environment

Joseph Y. Halpern and Yoram Moses, 1990, Journal of the ACM. [Primary source or identified edition](https://groups.csail.mit.edu/tds/papers/Halpern/JACM90.pdf).

**Access — SECTIONS.** Opening and semantics of local views and indistinguishable points.

**Contribution.** Knowledge can be formalized over the states an agent cannot distinguish. Shared belief about a statement and access to it are different conditions.

**Use in Noopedia.** Compare “the curator reported p”, “the curator knows p” and “p is publicly visible”. An MPOV projection can expose the first while leaving the other two open.

**Limit.** Literal epistemic knowledge in this model is stronger than quotation, interpretation or a participant’s self-report.

**Further reading and test.** Read assumptions about communication before applying any theorem to community review. CR-11 and TS001.07.

#### LR72 · Causal inference in statistics: An overview

Judea Pearl, 2009, Statistics Surveys. [Primary source or identified edition](https://ftp.cs.ucla.edu/pub/stat_ser/SS-2009-57-Sup.pdf).

**Access — SECTIONS.** Opening and the structural-causal-model discussion on explicit causal questions and assumptions.

**Contribution.** A causal question requires a model and assumptions beyond an observational association.

**Use in Noopedia.** Offer separate readouts for a source asserting a cause, an observed temporal order and an identified intervention effect. A faithful account can preserve the first while withholding the third.

**Limit.** The article does not evaluate text extraction. A causal verb in a source supplies no intervention design.

**Further reading and test.** Read identification examples before a causal-discovery claim. CR-03/04; report R6 directional failures separately.

#### LR73 · Wikidata: A Free Collaborative Knowledgebase

Denny Vrandečić and Markus Krötzsch, 2014, Communications of the ACM. [Primary source or identified edition](https://doi.org/10.1145/2629489).

**Access — ABSTRACT_AND_COMPANION.** Author publication page and abstract; current Wikidata data-model documentation on unknown/no value and ordering.

**Contribution.** Collaborative structured statements are a practical precedent for a shared, multilingual substrate. The companion distinguishes no value and unknown value and explains how semantic order can be expressed.

**Use in Noopedia.** Map an item statement with a qualifier and reference to a candidate atom and its source interpretation. Identify which evidence span or embedding role cannot be recovered on reverse translation.

**Limit.** References and rank alone do not encode entailment or the independence of sources. Current software documentation is a different source from the 2014 paper.

**Further reading and test.** Read paper and extract a pinned small item history for CR-03/10/11.

#### LR74 · Dealing with Disagreements: Looking Beyond the Majority Vote in Subjective Annotations

Aida Mostafazadeh Davani, Mark Díaz and Vinodkumar Prabhakaran, 2022, TACL. [Primary source or identified edition](https://aclanthology.org/2022.tacl-1.6/).

**Access — ABSTRACT.** ACL abstract and bibliographic entry.

**Contribution.** Subjective annotation can contain systematic disagreement. Collapsing labels to a majority removes information about annotators.

**Use in Noopedia.** Retain individual labels and reasons for disagreement. Adjudicate factual support separately from acceptable differences in emphasis.

**Limit.** Results on subjective tasks cannot justify treating equally weighted votes as equal evidence for contradictory factual claims.

**Further reading and test.** Read evaluation and task selection before defining MPOV human measures. TS001.07.

#### LR75 · PerSphere: A Comprehensive Framework for Multi-Faceted Perspective Retrieval and Summarization

Yun Luo, Yingjie Li, Xiangkun Hu, Qinglin Qi, Fang Guo, Qipeng Guo, Zheng Zhang and Yue Zhang, 2025, ACL. [Primary source or identified edition](https://aclanthology.org/2025.acl-long.1057/).

**Access — SECTIONS.** ACL abstract and proceedings PDF §§3.3–3.5, corpus construction, subsets and evaluation setup.

**Contribution.** The benchmark pairs opposing claims with perspectives and evidence. Its two subsets differ in the number of evidence documents associated with a perspective.

**Use in Noopedia.** Use its retrieval-versus-realization split for MPOV. Add a matched Noopedia case where two institutions emphasize different supported facts without making incompatible claims.

**Limit.** Opposition is built into the task. Better performance there cannot establish historical representativeness or coverage of non-opposing views.

**Further reading and test.** Read evaluator and error-analysis sections before adopting metrics. TS001.07.

#### LR76 · Benchmarking LLM’s Capability in Reasoning over Conflicting Web References

Yizhen Yuan, Rui Kong, Dongze Li, Yuanchun Li and Yunxin Liu, 2026, ACL. [Primary source or identified edition](https://aclanthology.org/2026.acl-long.11/).

**Access — ABSTRACT.** Proceedings abstract, author list and citation.

**Contribution.** ConfRAG reports 1,814 questions and separates clustering of answers, coverage of answers and coverage of reasons. In the authors’ collection 57.2% of questions exhibited explicit contradictions.

**Use in Noopedia.** Use answer/reason coverage on an intentionally conflicting subset. Keep disagreements about time, definition and origin identifiable outside the contradiction category.

**Limit.** Those frequencies describe the benchmark construction. They do not estimate how much project knowledge conflicts.

**Further reading and test.** Read sampling and annotation guidelines before transferring labels. CR-11 and TS001.10.

#### LR77 · Fact or Fiction: Verifying Scientific Claims

David Wadden, Shanchuan Lin, Kyle Lo, Lucy Lu Wang, Madeleine van Zuylen, Arman Cohan and Hannaneh Hajishirzi, 2020, EMNLP. [Primary source or identified edition](https://aclanthology.org/2020.emnlp-main.609/).

**Access — SECTIONS.** Abstract and PDF §§3.1–3.2 on seed abstracts, co-citation, distractors and claims.

**Contribution.** SciFact links scientific claims to evidence and rationale sentences. Co-cited distractors make topical similarity an insufficient retrieval rule.

**Use in Noopedia.** Reuse annotated rationale selection as a retrieval/support baseline. Include an exact quote whose context reverses the claim and a mixture of individually insufficient observations.

**Limit.** An abstract corpus with adjudicated labels does not establish world truth, completeness of a whole paper or independence among papers.

**Further reading and test.** Read scoring rules and inspect licences before using an evaluation slice. CR-07; TS001.05.

#### LR78 · Enabling Large Language Models to Generate Text with Citations

Tianyu Gao, Howard Yen, Jiatong Yu and Danqi Chen, 2023, EMNLP. [Primary source or identified edition](https://aclanthology.org/2023.emnlp-main.398/).

**Access — SECTIONS.** Abstract and PDF §3 passages on correctness, dataset-specific measures, citation recall and precision.

**Contribution.** ALCE operationalizes answer quality and the coverage and relevance of citations on retrieval-and-generation tasks.

**Use in Noopedia.** Carry the separation into TS001. Score unsupported output against output claims and omissions against an independent source inventory. A fluent partial answer can do well on only one axis.

**Limit.** Citation metrics may use an entailment model. An answer benchmark has different obligations from an intellectual history.

**Further reading and test.** Read human evaluation and failure analysis; calibrate judges on Noopedia counterexamples. TS001.05/.08.

#### LR79 · BOINC: A Platform for Volunteer Computing

David P. Anderson, 2020 issue (online 2019), Journal of Grid Computing. [Primary source or identified edition](https://doi.org/10.1007/s10723-019-09497-9).

**Access — SECTIONS.** Publisher metadata and author preprint arXiv:1903.01699, replication-based validation and adaptive replication, p. 9 of PDF.

**Contribution.** BOINC uses redundant computation and can vary replication based on the history of a host and application version.

**Use in Noopedia.** Compare contributor, host, execution route and shared model family as distinct dependence factors. Estimate the effect of replicating a judgment when its failure is common to a model.

**Limit.** Agreement on deterministic numerical work does not determine whether a text interpretation is right. Preprint describes platform behavior, not Noopedia deployment.

**Further reading and test.** Read validator design and compare with the two project contribution modes. Distributed volunteer processing §11.

#### LR80 · Undiscovered Public Knowledge

Don R. Swanson, 1986, The Library Quarterly. [Primary source or identified edition](https://doi.org/10.1086/601720).

**Access — ABSTRACT.** Publisher abstract and record, pp. 103–118.

**Contribution.** Separately published fragments can have an informative relation that remains unnoticed until someone retrieves and interprets them together.

**Use in Noopedia.** Use as a direct antecedent for discovery from organized knowledge. Ask whether a human can substantiate a previously hidden connection using the retrieved evidence.

**Limit.** A conceptual precedent gives no estimate of the rate of useful or genuinely new findings in an open corpus.

**Further reading and test.** Read historical case methods; separate retrospective rediscovery from prospective novelty. CR-12.

#### LR81 · The automation of science

Ross D. King and colleagues, 2009, Science 324, 85–89. [Primary source or identified edition](https://doi.org/10.1126/science.1165620).

**Access — ABSTRACT.** Warwick institutional repository abstract and publication record; journal version marked restricted.

**Contribution.** The authors describe a system that generated hypotheses, tested them experimentally, and represented its investigation.

**Use in Noopedia.** The appropriate analogy is a trace from proposed connection through a discriminating test to a recorded outcome. Register null and inconclusive inquiry outcomes as well.

**Limit.** A bounded experimental system offers no demonstration of a universal discovery engine, source synthesis or a new empirical result from Noopedia.

**Further reading and test.** Read the representation and evaluation methods before planning a prospective external validation. CR-12.

#### LR82 · DiscoveryBench: Towards Data-Driven Discovery with Large Language Models

Bodhisattwa Prasad Majumder and colleagues, 2025, ICLR. [Primary source or identified edition](https://proceedings.iclr.cc/paper_files/paper/2025/hash/0d70af566e69f1dfb687791ecf955e28-Abstract-Conference.html).

**Access — ABSTRACT.** Proceedings abstract, author list and description of real versus synthetic tasks.

**Contribution.** The benchmark reports 264 tasks derived from six domains, plus 903 synthetic tasks. Its formalization distinguishes multiple facets of a discovery workflow.

**Use in Noopedia.** Use questions about a data set as a comparison for an inference from observations. Separate the work of linking documents from the work of analysing data.

**Limit.** Recovering a task-specific result is weaker than establishing a novel scientific discovery. Published scores concern their systems and split.

**Further reading and test.** Read facets, leakage controls and evaluation code before selecting a comparable task. CR-12.

#### LR83 · ResearchBench: Benchmarking LLMs in Scientific Discovery via Inspiration-Based Task Decomposition

Yujie Liu, Zonglin Yang, Tong Xie, Jinjie Ni, Ben Gao, Yuqiang Li, Shixiang Tang, Wanli Ouyang, Erik Cambria and Dongzhan Zhou, 2026, Findings of ACL. [Primary source or identified edition](https://aclanthology.org/2026.findings-acl.644/).

**Access — SECTIONS.** Abstract and PDF passages around Fig. 1 on inspiration selection, sufficiency checks and pairwise ranking.

**Contribution.** The authors separate retrieval, composition and ranking of hypotheses grounded in prior papers. Their decomposition makes a failure to find an input separately observable.

**Use in Noopedia.** Mask the later solution and compare retrieval and hypothesis formation on identical evidence, then ask reviewers to evaluate falsifiability and alternative explanations.

**Limit.** Reconstructing a published result and an agent’s judgment that inputs are sufficient do not prove novelty or causal support.

**Further reading and test.** Read cross-discipline validation and audit time-split leakage before CR-12.

#### LR84 · DeepProbLog: Neural Probabilistic Logic Programming

Robin Manhaeve, Sebastijan Dumančić, Angelika Kimmig, Thomas Demeester and Luc De Raedt, 2018, NeurIPS. [Primary source or identified edition](https://proceedings.neurips.cc/paper_files/paper/2018/hash/dc5d637ed5e62c36ecb73b654b05ba2a-Abstract.html).

**Access — ABSTRACT.** Proceedings abstract and author list.

**Contribution.** Neural predicates can participate in a probabilistic logic program trained end to end. The paper reports demonstrations combining learned and symbolic components.

**Use in Noopedia.** Use a typed symbolic consumer and compare its output on manual versus learned role assignments. Observe which stage first loses the obligation.

**Limit.** A learned predicate’s probability is neither the reliability of a source nor an acceptance threshold for publication.

**Further reading and test.** Read the inference/training contract only if a learned selector is proposed. CR-03/06.

#### LR85 · A Useful Four-Valued Logic

Nuel D. Belnap Jr., 1977, Modern Uses of Multiple-Valued Logic, Springer. [Primary source or identified edition](https://doi.org/10.1007/978-94-010-1161-7_2).

**Access — RECORD_ONLY.** Title, attribution and chapter identifier located. Full chapter was not retrieved.

**Contribution.** A historical lead for analysing incomplete and conflicting information. The theorem statements and their hypotheses were not verified in this pass.

**Use in Noopedia.** Investigate separate support-for and support-against observations with four possible evidence configurations. This suggested fixture is the auditor’s construction.

**Limit.** Do not adopt a four-valued truth enum or attribute its operational interpretation to this chapter from the record alone.

**Further reading and test.** Obtain the chapter and compare information and truth orders before using a consequence relation. CR-11.

#### LR86 · The anatomy of a nanopublication

Paul Groth, Andrew Gibson and Jan Velterop, 2010, Information Services & Use. [Primary source or identified edition](https://doi.org/10.3233/ISU-2010-0613).

**Access — SECTIONS.** Publisher PDF pp. 51–54, definitions of statement, annotation and nanopublication and discussion of named graphs.

**Contribution.** A scientific statement can travel with annotations for provenance and attribution. Communities can require different annotations.

**Use in Noopedia.** This is a close prior analogue for a citable scientific assertion. Compare quotation, contextual interpretation and normalized proposition on an assertion cited with two different scopes.

**Limit.** The paper’s publication unit need not coincide with an addressable non-asserted operand or a task-dependent molecule. Do not retroject later nanopublication conventions onto the 2010 definition.

**Further reading and test.** Read subsequent nanopublication specifications and run a round-trip only on unresolved distinctions. CR-03/07.

#### LR87 · Open Research Knowledge Graph: Next Generation Infrastructure for Semantic Scholarly Knowledge

Mohamad Yaser Jaradeh, Allard Oelen, Kheir Eddine Farfar, Manuel Prinz, Jennifer D’Souza, Gábor Kismihók, Markus Stocker and Sören Auer, 2019, K-CAP; arXiv:1901.10816. [Primary source or identified edition](https://arxiv.org/abs/1901.10816).

**Access — ABSTRACT.** Author preprint abstract and citation metadata.

**Contribution.** The ORKG work describes acquiring and organizing scholarly contributions in machine-processable form for comparison across papers.

**Use in Noopedia.** Use a comparison of methods, data and outcomes as a baseline project task. Record if the evidence required for a comparison is missing from an original paper.

**Limit.** A graph of research contributions does not by itself preserve literary sequence, competing historical interpretations or extraction recall.

**Further reading and test.** Inspect an actual ORKG comparison and its underlying sources before testing CR-10/12.

#### LR88 · A Taxonomy of Time in Databases

Richard Snodgrass and Ilsoo Ahn, 1985, ACM SIGMOD. [Primary source or identified edition](https://www2.cs.arizona.edu/~rts/pubs/SIGMOD85.pdf).

**Access — SECTIONS.** Abstract, introductory taxonomy and discussion of the time dimensions; scanned PDF has imperfect OCR.

**Contribution.** The taxonomy distinguishes valid, transaction and user-defined time. A later database update can record something that was already the case.

**Use in Noopedia.** Use a backdated correction to distinguish event time, time of scientific acceptance and the time the knowledge store learned about it. Ask two different as-of questions.

**Limit.** A database timestamp cannot supply missing historical evidence about what an institution believed on a given date.

**Further reading and test.** Read examples of time-varying relations in full before TS001.07/.09.

#### LR89 · The Structure of Scientific Revolutions

Thomas S. Kuhn, 1962, University of Chicago Press; publisher’s 50th-anniversary edition consulted. [Primary source or identified edition](https://press.uchicago.edu/ucp/books/book/chicago/S/bo13179781.html).

**Access — PUBLISHER_RECORD.** Publisher’s edition description and contents. The attempted course-copy PDF was unavailable.

**Contribution.** Historiographical lead for comparison of changing problems, standards and interpretations in scientific communities.

**Use in Noopedia.** For a historical article distinguish a later reconstruction of an earlier episode from a contemporaneous source expressing a view.

**Limit.** No passage-level exegesis, universal historical sequence, or claim that all scientific change is revolutionary is supported by this access.

**Further reading and test.** Read the introductory historical argument and a relevant case with a historian. TS001.07.

#### LR90 · The FAIR Guiding Principles for scientific data management and stewardship

Mark D. Wilkinson and colleagues, 2016, Scientific Data 3, 160018. [Primary source or identified edition](https://doi.org/10.1038/sdata.2016.18).

**Access — RECORD_AND_COMPANION.** Publication metadata plus the GO FAIR principles, notably accessibility with authentication/authorization and retrievable metadata.

**Contribution.** A reusable evidence description can retain identifiers and access conditions when the underlying object has restricted access.

**Use in Noopedia.** Use a restricted-source test where a lawful public locator survives but its text cannot be sent to a particular reviewer. Require an explicit unassessed status.

**Limit.** FAIR principles do not grant permission to redistribute or settle the underlying rights.

**Further reading and test.** Read the original article and determine rights case by case before community testing. CR-10 and volunteer §11.

#### LR91 · Integrating Conflicting Data: The Role of Source Dependence

Xin Luna Dong, Laure Berti-Équille and Divesh Srivastava, 2009, Proceedings of the VLDB Endowment. [Primary source or identified edition](https://www.vldb.org/pvldb/vol2/vldb09-pvldb47.pdf).

**Access — SECTIONS.** Abstract and introduction on copying, misleading agreement and distinguishing dependence from accidental overlap.

**Contribution.** The work models source dependence when combining conflicting values. Agreement alone can have more than one explanation.

**Use in Noopedia.** Compare duplicates of one origin, independent observations, and an unresolved lineage. Require evidence for a dependence ruling; estimated similarity can prioritize inspection.

**Limit.** A copying model for data values does not resolve layered quotation or dependence that differs by claim within a document.

**Further reading and test.** Read assumptions, evaluation and calibration before scoring a lineage detector. CR-07 and TS001.01.

#### LR92 · Model for Tabular Data and Metadata on the Web

W3C CSV on the Web Working Group, W3C Recommendation, 17 December 2015. Read the model and worked rows/cells example explaining the difference between a model row number and the source row number when an input contains a header. A citation to row 2 needs its table version and numbering convention. Reuse the distinction when annotating a cell and its context. Whether the cell, unit and footnote jointly support a Noopedia claim requires the CR-07 multimodal control. [Dated Recommendation](https://www.w3.org/TR/2015/REC-tabular-data-model-20151217/).

#### LR93 · IIIF Presentation API 3.0

International Image Interoperability Framework Consortium, version 3.0, 3 June 2020 (Appendix E). Read §5.3 Canvas and the associated annotation example. A canvas can locate a spatial region or temporal segment and associate rendered content via an annotation. Reuse these targeting conventions when describing a derived view. A resolvable region does not identify the semantic role of a legend, a measurement or a speaker. Try the CR-07 joint-locus control before proposing interchange. [Official specification](https://iiif.io/api/presentation/3.0/#53-canvas).

## ASTRA-R2 external comparison (28 November 2026)

The external R2 study reports 34 sources (32 relevant-section readings, two abstract/card readings) and 19 comparison rows; the annotated bibliography (workspace: `research/ASTRA-R2/LITERATURE_REVIEW.md`), bibliographic registry (workspace: `research/ASTRA-R2/BIBLIOGRAPHY.tsv`) and comparison matrix (workspace: `research/ASTRA-R2/COMPARATIVE_MODEL_MATRIX.tsv`) retain its local citation IDs, version and access scope. This is an attributed reading record, not a claim that the current editor independently reread the 34 works; the pre-existing LR IDs/statuses are not overwritten. The principal transferable distinctions are:

| Research family and R2 local IDs | Transfer to Noopedia and limitation |
|---|---|
| [DET](https://lsv.ens-paris-saclay.fr/Publis/PAPERS/PDF/NSV-tods10.pdf), [FAG](https://www.comp.nus.edu.sg/~lingtw/papers/fagin.pdf), JOIN | Query determinacy, lossless relational decomposition and joint constraints. General mathematical results require stated classes and assumptions; no universal knowledge preservation follows. |
| FOL, HOL, EV, W3CN, DRT, MRS, DB, FRAME, CG | Types, event-instance roles, binding, capture-free substitution, compatible readings and missing roles; require explicit signature and semantics. |
| AMR, SMATCH, UMR, UMRP | Graph alignment and real multilingual annotations; similarity or schema-specific scores do not certify source ownership, warrant or joint meaning. |
| QUINE, AWARE, MCC | Referential equality does not imply substitutability under attitude or quotation; context and awareness must be grounded. |
| RDF, OWL, KG | Typed relations, graph naming and subsumption; navigation, world claims and formal consequence remain distinct. |
| TMS, ATMS, SEM, DUNG, PROV | Grouped grounds, withdrawal, actual activity and argument attacks; positive polynomials do not establish historical proof execution or probability. |
| RST, MOD, VIEW | Task-specific composition, preservation of obligations and invalidation on query changes; no unique universal molecule. |
| WA, CHART, ALLEN, PEARL | Versioned selectors/scale, interval semantics, causal effects under assumptions; conditional formal relations cannot be imported as generic V-ID inference. |

R2 reports a prepared-table comparison of 22 cells from UMR, UMRP and ChartQA; see [recorded results](RESEARCH_TESTS_AND_RESULTS.md#astra-r2-results) and the tabular protocol (workspace: `research/ASTRA-R2/PUBLISHED_TABLE_EXPERIMENT.md`). The study did not repeat the publications' training or automatic PDF extraction. Use the original R2 local IDs in citations; do not confuse them with the project's LR register.
