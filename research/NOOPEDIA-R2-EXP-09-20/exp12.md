# EXP-12 · Does one change in meaning stay local?

**All 200 controlled pairs changed the intended answer and preserved every other scored answer.** A separate identity test exposed a limitation. Ten different person IDs disappeared into ten identical readings when their display names matched.

## Design

The fictional print archive supplies two English passages per pair. Each contains the edited proposition and a fixed statement of series membership. The intended change, direction and complete answers for both passages are specified in `exp12.py` before parsing. The shared parser in `exp11_codec.py` sees only each passage. After structural admission, the reader receives only atoms and display labels. It reconstructs English and reports typed answers.

| Ten pairs per distinction | Pairs |
|---|---:|
| Agent, recipient, theme, year, predicate, role reversal | 60 |
| Polarity, epistemic mode, phase, holder, deontic mode | 50 |
| Unit, magnitude, exactness | 30 |
| Connective, premise, consequence agent, consequence polarity | 40 |
| Negation scope, temporal direction | 20 |

The test compares both endpoints to the authored values. It requires the exact set of changed answer positions and checks all other positions at both endpoints, including the witness. A reversal changes two named roles in a single semantic operation. Moving negation changes one scope answer even when it restructures the graph. Plain “or” means inclusive disjunction in this study.

## Findings

- All 400 readings matched the authored answers. All 400 English renderings parsed back to the same root multiset. The replay uses the same parser and measures consistency.
- All 200 pairs yielded distinct graphs. The reader preserved the intended changes and 1,530 other answer positions, counted once per pair and checked at both ends. These include frame labels and empty optional answers.
- Lowercased word-token edit distance was one for 180 pairs, two for ten role reversals and six for ten shifts of negation scope. The 10 role reversals kept the same bag of words.
- In rows 12-341 and 12-342 the holder first believes a denial, then lacks a positive belief. R2 places negative polarity inside the belief in A and wraps the entire belief in `NOT` in B. Neither reading warrants a conclusion about actual ownership.

## Adverse controls

For each B passage a second source edit changed the series in the fixed witness. All 200 still passed the target check. All 200 failed the full comparison. Target accuracy by itself would miss this collateral damage.

Ten additional agent cases supplied an externally disambiguated namesake with a distinct ID and the same display name. The two packets in each comparison identify different people. The rendered prose and name-based answers coincide in every pair. The identity difference was deliberately supplied through the study register. The text alone cannot resolve it.

Seven further construction pairs produced one distinction and six unknowns. The grammar could handle belief scope. It could not compare denial of completion, outer negation of possibility, a temporal cutoff, a necessary condition, an exclusive choice or an interrupted process. An unsupported side keeps the pair unresolved, even if both sides fail.

The separate `audit.py` mutation test adds negative polarity at the first eligible root of each input. Only 10 of 400 renderings changed. In 20 cases the answer changed but the prose did not, including possible and probable ownership. In 370 cases neither changed. The reader handles the planned polarity pairs but fails silently on many other placements allowed by the structural profile.

## Decision

Compare resolved identities and scoped roles before conversion to prose. When identity matters, supply a disambiguating label or expose the ambiguity. Reject unsupported operators before rendering. Test both the intended change and preservation of surrounding claims. These are authored scenarios using a common finite grammar, with no external model or independent linguistic adjudication. The measurements support regression tests for this profile.
