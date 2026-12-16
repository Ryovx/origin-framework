# ORIGIN Claim Ledger

A claim ledger is the artifact Ground produces when an answer carries more than a couple of load-bearing claims. It turns "I checked" into something a reader can inspect and disagree with.

## When to build one

Build a ledger when any of these is true:

- The answer contains numbers, dates, names, prices, versions, or rules that a reader will act on.
- Two sources disagree and the disagreement is not resolved.
- The answer rests on an inference chain longer than one step.
- The user is about to spend money, publish something, or repeat the claim to someone else.
- You noticed yourself wanting to hedge with "probably" or "I believe".

Do not build one for a single obvious claim. A ledger around one row is theatre.

## Format

Keep it to five columns. Add a sixth only when a claim has a concrete disconfirming test.

| # | Claim (short) | Label | Evidence | Confidence |
|---|---|---|---|---|
| 1 | The license file is Apache 2.0 | Verified | `LICENSE` line 1, read in the working tree | High |
| 2 | The badge shows Apache 2.0 after the change | Derived | Badge URL in `README.md` edited in the same commit | High |
| 3 | Nine hosts discover the skill | Estimated | Adapter paths exist; host discovery rules not tested on a live host | Medium |
| 4 | Users on Python 3.10 can run the validator | Unknown | `tomllib` is 3.11+; 3.10 not tested | Low |

Rules that make the ledger worth reading:

1. **One row per claim a reader would check.** Not per sentence. Split a compound claim: "the key was deleted and the count is 13" is two rows, because one can be true while the other is false.
2. **Label and confidence are separate.** Verified means the evidence exists; confidence says how much weight it carries. A verified claim from a stale source is verified and low confidence, and the reader needs to see both.
3. **Evidence names the thing, not the feeling.** A file path, a command and its output, a URL, a message ID. "Documentation" is not evidence.
4. **Derived rows show the step.** If a reader cannot redo the derivation from the row, it is not derived, it is assumed.
5. **Unknown rows stay in the table.** Deleting them is how an answer ends up sounding complete when it is not.
6. **A disconfirming test beats a confidence adjective.** "Would flip if the page shows 12 keys" is more useful than "fairly confident".

## Presenting it

- In a chat answer: lead with the answer, then give the ledger only for rows that are estimated, hypothetical, or unknown. Verified rows can be summarised in one line.
- In a written deliverable: put the ledger in an appendix or a collapsed block. The reader who wants it will open it; the reader who does not should not have to scroll past it.
- In a code review or a report to a colleague: put it inline. It is the review.

## The failure this prevents

An answer that reads as uniformly confident because every claim was written in the same voice. The ledger breaks the voice into rows that carry different weight, and it makes the weakest row the one the reader can find.

## The failure a ledger can cause

Ledger theatre: labelling everything "verified" because the labels look thorough, or writing rows for claims nobody would question. Both make the artifact longer and less honest. If more than a third of the rows are verified trivia, cut the ledger down to the rows that matter.
