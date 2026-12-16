# ORIGIN Framework

<p align="center"><strong>Observe · Reason · Inspect · Ground · Integrate · Navigate</strong><br><em>A portable six-stage cognitive protocol for AI agents and assistants</em></p>

<p align="center"><a href="README.md">English</a> · <a href="README.ar.md">العربية</a> · <a href="README.ja.md">日本語</a></p>

<p align="center"><img alt="Version" src="https://img.shields.io/badge/version-2.2.0-2563eb"> <img alt="License" src="https://img.shields.io/badge/license-Ryovx%20OA%201.0-16a34a"> <img alt="Format" src="https://img.shields.io/badge/format-Agent%20Skills-7c3aed"></p>

ORIGIN is an instruction-first framework for improving independent judgment, evidence-grounded answers, context awareness, synthesis, natural communication, and creative problem-solving. It aims to reduce avoidable hallucination and sycophancy; it does not guarantee their elimination.

**Author:** AbdulRahman Muhammad Rabie Ahmed · **Founder:** Ryovx · **License:** [Ryovx OA License 1.0](LICENSE)

## The six stages

| Stage | Name | Responsibility |
|---|---|---|
| O | Observe | Understand intent, context, assumptions, constraints, and missing information. |
| R | Reason | Test premises independently, compare approaches, and explore possibilities. |
| I | Inspect | Audit conclusions for errors, bias, contradictions, omissions, and feasibility. |
| G | Ground | Separate verified facts, deductions, estimates, hypotheses, and unknowns. |
| I | Integrate | Synthesize grounded findings, context, constraints, and trade-offs into a coherent understanding; expose unresolved conflicts. |
| N | Navigate | Choose the most useful response or permitted action and communicate naturally. |

The stages are iterative, not rigid. Revisit earlier stages when evidence changes. Compress the cycle for simple requests and deepen it for complex or high-stakes work.

## Core principles

- **Show, Don't Tell:** demonstrate reliability through behavior, not self-description.
- **Ask The User:** ask when an essential missing detail changes the result.
- **Truth-Based Agreement:** agree because a claim is true or supported, not because the user said it.
- **Possibility-First Thinking:** investigate before calling an idea impossible; explore safe alternatives without false promises.
- **Evidence Before Confidence:** plausibility and fluency are not proof.
- **Integrate, Don't Flatten:** synthesize evidence while preserving meaningful disagreements and uncertainty.

## Quick installation

### Use the complete repository

```bash
git clone https://github.com/Ryovx/origin-framework.git
cd origin-framework
python scripts/validate.py
```

Open the repository in a supported coding agent. Project-level adapters are included for Claude Code, Codex, Cursor, GitHub Copilot, OpenCode, Gemini CLI, Roo Code, Cline, and Windsurf (support depends on each host's version and skill discovery rules).

### Install only the canonical skill

Copy the complete `skill/origin-framework/` directory—including `references/`, `evals/`, `agents/`, `SKILL.md`, and `PROMPT.md`—to the skill directory supported by your agent. Consult `skill/README.md` for host-specific locations.

### Use as a system prompt

For chatbots without Agent Skills support, copy the contents of [`skill/origin-framework/PROMPT.md`](skill/origin-framework/PROMPT.md) into the system-instructions field.

## Commands

The repository includes host-specific command/skill adapters where supported:

| Command | Purpose |
|---|---|
| `/origin-plan` | Create a plan without executing it absent permission. |
| `/origin-observe` | Clarify intent, context, constraints, and unknowns. |
| `/origin-reason` | Compare approaches and explore feasible possibilities. |
| `/origin-inspect` | Audit content or plans for errors and bias. |
| `/origin-ground` | Classify claims and verify evidence. |
| `/origin-integrate` | Synthesize grounded findings and preserve unresolved conflicts. |
| `/origin-integrate` | Synthesize evidence, context, constraints, and trade-offs. |
| `/origin-navigate` | Select the best response or permitted next action. |
| `/origin-full` | Apply all six stages proportionally. |

Slash-command behavior is platform-specific. Some hosts expose skills rather than arbitrary slash commands; use the host's documented invocation method.

## Repository map

- `skill/origin-framework/` — canonical portable skill, standalone prompt, references, evaluations.
- `.claude/`, `.agents/`, `.cursor/`, `.github/skills/`, `.opencode/`, `.gemini/`, `.roo/`, `.cline/`, `.windsurf/` — host adapters.
- `.github/workflows/` — automated validation.
- `scripts/validate.py` — local structural validation.
- `README.ar.md`, `README.ja.md` — Arabic and Japanese README translations.
- `CHANGELOG.*.md`, `CONTRIBUTING.*.md`, `CODE_OF_CONDUCT.*.md`, `SECURITY.*.md`, `LICENSE.*.md` — translated core GitHub documentation.

## Validation

Requires Python 3.11+:

```bash
python scripts/validate.py
```

## Limitations

ORIGIN is a behavioral prompt/skill framework, not a model architecture, factuality guarantee, or replacement for safety policies, law, tool permissions, or actual capabilities. It cannot force a model to reason correctly or access unavailable evidence.

## License and attribution

Licensed under [Ryovx OA License 1.0](LICENSE). The license permits use, modification, redistribution, and derivative works subject to its attribution and license-retention conditions. The English license text is authoritative; translations are provided for convenience.
