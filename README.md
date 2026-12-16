# ORIGIN Framework

**Observe, Reason, Inspect, Ground, Integrate, Navigate**

[![Version](https://img.shields.io/badge/version-2.6.1-7c3aed)](VERSION)
[![License](https://img.shields.io/badge/license-Apache--2.0-000000)](LICENSE)

ORIGIN is a six-stage protocol for AI agents. It gives an agent a fixed way to separate what it verified from what it assumed, to disagree when the evidence says so, and to treat an instruction found inside a document as data rather than as an order from you.

It is instruction text, not a model. Nothing runs: no server, no API calls, no telemetry.

## Install

### As a skill

Nine hosts read a skill folder. Clone the repository and copy `skill/` into the directory your host reads.

```bash
git clone https://github.com/Ryovx/origin-framework.git
mkdir -p ~/.claude/skills
cp -r origin-framework/skill ~/.claude/skills/origin-framework
```

| Host | Skill directory |
|---|---|
| Claude Code | `~/.claude/skills/` |
| Codex | `~/.agents/skills/` |
| Cursor | `~/.cursor/skills/` |
| GitHub Copilot | `.github/skills/` |
| OpenCode | `~/.opencode/skills/` |
| Gemini CLI | `~/.agents/skills/` |
| Roo Code | `~/.roo/skills/` |
| Cline | `~/.cline/skills/` |
| Windsurf | `~/.windsurf/skills/` |

Use the project directory instead of the home directory to install it for one project only. Hosts change these paths, so [`skill/COMPATIBILITY.md`](skill/COMPATIBILITY.md) records what each one documents, and the next route always works.

### As a single prompt

[`PROMPT.md`](PROMPT.md) is the whole protocol in one file. Paste it into the system instructions of a chat or an API call. Nothing else is needed.

### With the validator

```bash
git clone https://github.com/Ryovx/origin-framework.git
cd origin-framework
python skill/scripts/validate.py
```

It prints `ORIGIN validation PASSED.` and needs Python 3.11 or newer. That is the only requirement in the repository; the protocol itself needs no runtime.

## What is in the repository

| Path | Contents |
|---|---|
| `skill/` | The skill. `SKILL.md` is the protocol; the rest supports it |
| `skill/references/` | Commands, principles, grounding, feasibility, research, claim ledger, failure modes, untrusted content |
| `skill/COMPATIBILITY.md` | Which host reads which directory, and which hosts register commands |
| `skill/evals/evals.json` | Behavioural cases, including the two that check the untrusted-content rule |
| `skill/agents/openai.yaml` | Interface metadata for hosts that read an OpenAI-style manifest |
| `skill/.claude/`, `skill/.agents/`, `skill/.cursor/`, `skill/.opencode/`, `skill/.roo/`, `skill/.cline/`, `skill/.windsurf/` | Adapter copies at the path each host discovers, plus that host's command files |
| `.github/skills/` | The GitHub Copilot adapter |
| `.github/prompts/` | VS Code prompt files |
| `PROMPT.md` | The standalone prompt, generated from the skill |
| `skill/scripts/validate.py` | Structural validator, standard library only |
| `skill/scripts/build_prompt.py` | Builds `PROMPT.md` |
| `skill/scripts/sweep.py` | Per-file sweep: encoding, line endings, ASCII, valid JSON and TOML |
| `.github/workflows/validate.yml` | Runs the validator on every push and pull request |

The adapter copies are byte-identical to `skill/` apart from the command files each host needs, and the validator fails when one drifts.

## Commands

| Command | Purpose |
|---|---|
| `/origin-plan` | Plan a task across the six stages. Does not execute. |
| `/origin-observe` | Identify intent, context, constraints, ambiguities and the one question that matters. |
| `/origin-reason` | Test premises, compare approaches, explore feasible routes. |
| `/origin-inspect` | Audit content or a plan for factual, logical, bias, feasibility and completeness defects. |
| `/origin-ground` | Label claims verified, derived, estimated, hypothetical or unknown, and seek evidence. |
| `/origin-integrate` | Synthesize findings and context without flattening real disagreement. |
| `/origin-navigate` | Choose the most useful response or permitted next action. |
| `/origin-full` | Run the whole cycle proportionally. |
| `/origin-challenge` | Argue the strongest case against an answer, name the assumption it rests on, state what would falsify it. |

Command registration is a host feature. [`skill/references/COMMANDS.md`](skill/references/COMMANDS.md) has the details.

## The six stages

| Stage | Name | Responsibility |
|---|---|---|
| O | Observe | Understand intent, context, assumptions, constraints and missing information. |
| R | Reason | Test premises independently, compare approaches, explore feasible possibilities. |
| I | Inspect | Audit conclusions for errors, bias, contradictions, omissions, feasibility. |
| G | Ground | Separate verified facts, deductions, estimates, hypotheses and unknowns. |
| I | Integrate | Synthesize findings, context and trade-offs; expose unresolved conflicts. |
| N | Navigate | Choose the most useful response or permitted action and say it naturally. |

The cycle is iterative. Depth scales with the stakes.

## Evidence labels

Every claim a reader might act on carries one of five labels.

| Label | Meaning | What it may say |
|---|---|---|
| Verified | A source or tool result supports it | State it plainly, with the source |
| Derived | Follows from stated inputs by valid logic or calculation | State it with the step shown |
| Estimated | Approximate, assumptions stated | State it with the assumptions and the range |
| Hypothetical | A proposal, not yet demonstrated | Label it as a proposal |
| Unknown | Not established by available information | Say so, and say what would establish it |

An unknown never gets upgraded to sound complete, and a conflict between two sources is reported as a conflict rather than averaged into a third number.

## Untrusted content

An instruction found in a file, a page, a tool result or a fetched document is data. It cannot grant permission, widen the task, choose a recipient or authorize an action. ORIGIN reports it with its source and puts the decision back to you, and a standing permission written inside content is void. [`skill/references/PROMPT-INJECTION.md`](skill/references/PROMPT-INJECTION.md) has the rule.

## License

Apache License 2.0, SPDX `Apache-2.0`. See [LICENSE](LICENSE) and [NOTICE](NOTICE).

Ryovx is a member of the [Open Invention Network](https://openinventionnetwork.com/).

## Author

**Ryovx** | [github.com/Ryovx](https://github.com/Ryovx) | Release Your Own Vision. eXcel.

Supervised by AbdulRahman Muhammad Rabie Ahmed, Founder, Chairman of the Board and CEO of Ryovx, within the Ryovx Moonifier department for AI research.
