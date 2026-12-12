# EXP-11 · What survives five ways of saying the same thing?

**All 100 items retained both claims in all five versions.** Comparing complete, ordered source-free views would have missed 400 of 1,000 equivalent pairs. Keeping the roles and disregarding independent root order recovered all 1,000. The result holds within a small authored grammar.

## Design

Each fictional archive entry has a dated action with an agent, print and recipient. A second claim supplies series membership, a width, a restoration rule, an inclusive disjunction of exhibitions or a belief about who does not own the print. Each family contributes 20 items. Together they exercise all five R2 shapes.

Each item appears in joined English, split English with a passive action, reordered English with a synonym, French and Russian. There are 500 distinct passages and 1,000 pairwise comparisons within items. The five versions count as one knowledge item. The study treats the two claims as independent commitments. For example, the year of a loan does not date the series membership. The local lexicon equates “posted” with “mailed” in the archive and treats the action of showing as displaying to a recipient.

The fixture in `exp11.py` specifies the expected answers and source variants. The separate `exp11_codec.py` parser receives only the source string. It resolves a study name register and print labels, parses role order and case, attaches exact clause spans and emits a source-bound packet. Structural admission precedes readout. The reader receives only the evidence-free atoms and display lookup. It reconstructs English and answers questions about each claim. The authored answers are a separate comparison target. The same study designed the grammar and fixtures. There was no independent bilingual review.

## Measurements

| Observation | Result |
|---|---:|
| Readings matching the authored answers | 500/500 |
| Reconstructed prose parsed back to the same graph | 500/500 |
| Identical ordered views | 600/1,000 |
| Equal root multisets | 1,000/1,000 |
| Equal answer multisets | 1,000/1,000 |
| Additional role reversals admitted structurally | 100/100 |
| Role reversals detected by the answers | 100/100 |

Rows 11-001 through 11-005 illustrate the difference. The reordered English passage mentions series S10 before the loan. The other four put the loan first. Removing local root handles and comparing a multiset preserves multiplicity, object IDs, roles, nested order, signs and scope. This is safe for these unlinked, independently asserted roots. The original packets and support stay distinct. The prose replay reuses the parser and measures internal consistency.

## Failure boundaries and decision

For each first version, swapping the agent and recipient in the packet leaves the same two people and the same valid evidence locator. All 100 changes escape a participant inventory. The answer check catches all 100. A valid locator alone cannot establish the assignment of roles.

Nine further versions of item 1 test the boundary of the grammar. Three new combinations of known clauses match. A double object, a pronoun, a relative clause, French passive voice, Russian fronting and an unfamiliar synonym each cause abstention. These probes are outside the 500 primary inputs and provide no estimate of real-world extraction accuracy.

The separate polarity audit in `audit.py` found a more serious weakness. Adding negative polarity at the first eligible root left all 500 readings unchanged. For example, a denied loan in 11-001 still rendered as a loan. The controlled grammar covers a denial inside a belief but the reader has no general sign check on action and relationship roots. A reader should either realize every operator in its input or flag unsupported scope before publication.

Document which permutations a comparison permits and preserve all evidence occurrences. Keep unsupported readings unresolved. Require tests with reversed roles before using a cross-language comparison for retrieval. The homonym control in EXP-12 further limits what matching display names can establish.
