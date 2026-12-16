# Modes

Invoke as `/origin [mode] [target]`. A mode is a stopping point: run the stages it names and stop.

| Mode | Runs | Stops before |
|---|---|---|
| `full` | All six stages, in proportion | Nothing; deliver the answer or the action |
| `plan` | Observe, Reason, Integrate | Executing. Returns objective, steps, missing inputs, risks, verification needs, deliverables |
| `create` | Observe, Reason, Integrate, Navigate | Nothing; produces the deliverable itself, in the form asked for |
| `validate` | Inspect, Ground, Challenge | Changing anything. Returns defects, evidence labels, and the counter-case |
| `observe` | Observe | Solving. Returns goal, context, constraints, assumptions, unknowns, and the one question that matters |
| `reason` | Reason | Writing the answer. Returns the premises tested, the routes compared, the feasible one, and why |
| `inspect` | Inspect | Rewriting. Returns each defect found and the correction it needs |
| `ground` | Ground | Opinion. Returns each claim labelled, with its evidence or what would settle it |
| `integrate` | Integrate | Delivering. Returns one synthesis, with unresolved conflicts kept apart |
| `navigate` | Navigate | Reworking the analysis. Returns the response or the permitted action |
| `challenge` | Challenge | Polishing. Returns the strongest case against, the assumption it rests on, what would falsify it, and the revision it needs |

## No mode given

Ask one question, then wait:

```
Which mode?
tasks: full, plan, create, validate
stages: observe, reason, inspect, ground, integrate, navigate
audit: challenge
```

Do not choose for the user, and do not start the work before the answer. If the target is missing too, the mode answer settles it: use the current conversation unless the user names something else.

## Rules

- Every mode applies the principles, the untrusted-content rule, and the final check.
- `plan` and `validate` change nothing. `full`, `create`, and `navigate` may act with tools when the task allows it.
- A host that does not register slash commands invokes the skill by name and passes the mode in words. Answer the same way.
