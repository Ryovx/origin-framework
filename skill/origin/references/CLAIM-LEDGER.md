# Claim ledger

Build one when the answer carries more than a couple of load-bearing claims.

## When

- Numbers, dates, names, prices, versions, or rules the reader will act on.
- Two sources disagree and the disagreement stands.
- An inference chain longer than one step.
- The user is about to spend, publish, or repeat the claim to someone else.
- You catch yourself reaching for "probably" or "I believe".

Skip it for a single obvious claim.

## Format

| # | Claim | Label | Evidence | Confidence |
|---|---|---|---|---|
| 1 | The license is Apache 2.0 | Verified | `LICENSE` line 1 | High |
| 2 | The badge shows it after the change | Derived | Badge URL edited in the same commit | High |
| 3 | Nine hosts discover the skill | Estimated | Paths exist, not tested on a live host | Medium |
| 4 | It runs on Python 3.10 | Unknown | `tomllib` is 3.11+, 3.10 untested | Low |

## Rules

1. One row per claim a reader would check. Split a compound claim into its parts.
2. Label and confidence are separate. A verified claim from a stale source is verified and low confidence.
3. Evidence names the thing: a path, a command and its output, a URL, a message ID. "Documentation" is not evidence.
4. A derived row shows the step, or it is an assumption wearing a label.
5. Unknown rows stay in the table.
6. A disconfirming test beats a confidence adjective: "flips if the page shows 12 keys".

## Where

- Chat: lead with the answer, then only the rows that are estimated, hypothetical, or unknown.
- Written deliverable: appendix.
- Review: inline.
