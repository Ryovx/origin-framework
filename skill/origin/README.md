# ORIGIN

Six stages for AI agents: Observe, Reason, Inspect, Ground, Integrate, Navigate.

This folder is the skill. Keep its name, `origin`: the folder name is the command name.

## Install it

From the repository root, the installer copies this folder to the directories the agents on the machine read:

```bash
sh -c "$(curl -fsSL https://raw.githubusercontent.com/Ryovx/origin-framework/main/install.sh)"
```

By hand, copy it to `~/.agents/skills/origin` and `~/.claude/skills/origin`, or to the same paths inside one project. `~/.agents/skills` is documented by Codex, Cursor, Gemini CLI, GitHub Copilot, VS Code, opencode, goose, and Amp. `~/.claude/skills` is read by Claude Code, and by the others for compatibility.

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
