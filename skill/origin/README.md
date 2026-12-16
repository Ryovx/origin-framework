# ORIGIN

Six stages for AI agents: Observe, Reason, Inspect, Ground, Integrate, Navigate.

Copy this folder into the directory your host reads for skills, and keep the folder name `origin`, because the folder name is the command name.

| Host | Directory |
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

Use the project directory instead of your home directory to install it for one project.

## What is here

| Path | Contents |
|---|---|
| `SKILL.md` | The protocol and the `/origin` command |
| `references/` | The detail `SKILL.md` points to, plus the behavioural cases in `evals.json` |
| `agents/openai.yaml` | Interface metadata for hosts that read an OpenAI-style manifest |
| `LICENSE` | Apache License 2.0 |

Nothing here runs. There is no server, no API call, and no telemetry.

## Using it

Invoke `/origin`. With no mode it asks which one: `full`, `plan`, `create`, `validate`, the six stages, or `challenge`. A host that does not register slash commands invokes the skill by name, and the mode arrives in words.

## License

Apache License 2.0. See `LICENSE`.

## Author

Authored and supervised by AbdulRahman Muhammad Rabie Ahmed, Founder, Chairman and Chief Executive Officer of Ryovx, and developed within the AI Research department of Ryovx Moonifier, a division of Ryovx.
