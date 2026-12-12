# EXP-16 · What survives correction or withdrawal?

**All 220 snapshots matched the expected answers and scoped evidence.** Ten authored edit scripts crossed with five layouts yielded 50 scenarios. A filter that retained every individually eligible assertion without checking its targets would have left dangling references in 108 snapshots.

## Design

Each scenario has three source packets. A two-year report supplies two counts, a joint check, a board assessment of one or both counts and a comment on that assessment. A second work repeats the count later amended. A new edition of the first work gives the replacement. Locations, years, numbers, publication relationships and policy decisions are simulated. The second work's separate eligibility is stipulated.

The controlled English writer builds a collection with one local marker per count, a separately cited joint `qual`, an assessment EVENT with `part` inputs and a comment EVENT with an `atom` target. A temporary support table maps each versioned occurrence to its scoped target. A corrected count gets a fresh aggregate key `v3`. Its source-local key remains `v1`. Earlier keys keep their meanings and can leave gaps.

| Symbol | Role in the edit scripts |
|---|---|
| X, Y | Original count subject to amendment and its sibling |
| B, C | Additional warrant for X and replacement count |
| Q | Joint check requiring both original counts |
| E | Assessment requiring its own original inputs |
| H | Comment requiring the particular assessment |

Each script supplies the intended eligible associations after each change. A separate truth table predicts the counts, exact assessed values, joint targets and comment. The simulation follows the actual links, includes a dependent assertion only when all required targets survive and checks the resulting review packet. The reader receives only its semantic view. Every historical snapshot is reconstructed again after the last edit and checked against its earlier digest. The row-level reading shows the final answer. The full sequence remains in `revision_history`.

## Observations

In 16-001 a report listed 63 trees at Ash Grove in 1970 and 75 in 1971. The amendment changes 63 to 67. The second witness still warrants 63. Both readings survive until that witness is withdrawn. The old joint check and assessment then lose their original input. The comment depends on that assessment. Neither the assessment nor the joint check transfers to 67.

- A second witness alone sustained the old count in 45 snapshots. In 40 of them the replacement was also available.
- The dependency review withheld 85 joint checks, 73 assessment events and 89 comments. These overlap across the 108 affected snapshots. Ten snapshots had no supported counts left.
- Each amendment was tried first with `s2`, a marker present only in the older edition. All 50 attempts were held and the preceding answers stayed unchanged. Resolving the old `a1/v1` in the later edition returned a different reading in all 50 scenarios.
- All 220 saved states, including the final ones, replayed correctly. The tests used 150 primary packets and preserved the original versions.

## Actor audit added after review

The original structured score covered counts, target values, the presence of the auditor's comment and the support paths. A review uncovered a gap. Changing the board's display name to “Another panel” changed the sentence in all 122 assessment-bearing views, while the original scored data remained correct. A replay digest can flag a change to an archived payload, but cannot establish whether the actor was correct when first recorded.

A separate check now compares the event's agent reference against the expected identity and the complete event sentences against the expected actors and targets. It also checks that no event appears when its dependencies are missing. The original fields and scores remain unchanged. The additional check matched all 220 unmodified views.

| Mutation applied once per active actor | Board | Auditor | Detection |
|---|---:|---:|---|
| Different display name, same agent reference | 122 | 111 | The sentence check caught all 233 changes |
| Different agent reference, same display name | 122 | 111 | The identity check caught all 233 substitutions even though the prose stayed identical |

All 466 mutations passed the original structured answer comparison. These paired controls reuse the same snapshots. The sentence check is specific to the controlled English templates. Actor identity assumes stable object identifiers within each case. Each snapshot preserves the detailed outcomes under `actor_audit`.

## Decision and limits

Pin references, check exact targets after every edit and retain old readings. The question here asks for current claims with all their supporting dependencies available. An audit of what was once said can have a different answer. A hold establishes neither falsity nor a publisher's retraction. The examples exercise an acyclic dependency policy under explicit review decisions. They supply no concurrency, access-control or production storage guarantees.
