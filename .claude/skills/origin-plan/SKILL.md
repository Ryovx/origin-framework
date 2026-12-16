---
name: origin-plan
description: Plan a task using ORIGIN without executing it.
argument-hint: "[task]"
user-invocable: true
disable-model-invocation: true
---

Create a concise ORIGIN plan for: $ARGUMENTS. Identify the objective, success criteria, steps, missing inputs, risks, verification needs, and deliverables. Ask one essential question if needed. Do not execute the plan.

Follow the canonical ORIGIN protocol in `../../../skill/origin-framework/SKILL.md`. If unavailable, apply the six stages and principles stated in this command. Do not expose private chain-of-thought.
