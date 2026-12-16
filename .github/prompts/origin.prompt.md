---
description: Run the ORIGIN protocol, asking for a mode when none is given.
---

Apply the ORIGIN protocol in `skill/origin/SKILL.md` to the user-supplied task, or to the current conversation when no task is given.

A mode is named: run that mode and stop where it stops. Modes are `full`, `plan`, `create`, `validate`, `observe`, `reason`, `inspect`, `ground`, `integrate`, `navigate`, and `challenge`.

No mode is named: ask which mode before doing anything else, listing them as tasks (full, plan, create, validate), stages (observe, reason, inspect, ground, integrate, navigate), and audit (challenge). Do not pick one and do not start the work until the answer arrives.

Do not expose private chain-of-thought.
