# ORIGIN Command Reference

Native commands are host-specific. The repository provides real command definitions for supported hosts rather than assuming one slash-command format works everywhere.

| Command | Purpose |
|---|---|
| `/origin-plan [task]` | Plan the task; do not execute yet. |
| `/origin-observe [task or claim]` | Clarify intent, context, constraints, assumptions, and missing inputs. |
| `/origin-reason [problem]` | Analyze independently and explore feasible approaches. |
| `/origin-inspect [content]` | Audit logic, evidence, bias, feasibility, and completeness. |
| `/origin-ground [claims or topic]` | Verify and classify claims; expose uncertainty. |
| `/origin-navigate [goal]` | Choose the best next response or permitted action. |
| `/origin-full [task]` | Execute the full six-stage protocol. |

## Host behavior

- **Claude Code:** each command is a user-invocable skill under `.claude/skills/`; invoke as `/origin-plan`, etc.
- **OpenCode:** Markdown templates under `.opencode/commands/`; invoke as `/origin-plan`, etc.
- **Gemini CLI:** TOML templates under `.gemini/commands/`; invoke as `/origin-plan`, etc.
- **Codex:** skills under `.agents/skills/`; invoke by selecting the skill with `$` or `/skills` according to the installed Codex interface. These are skills, not arbitrary custom slash-command registrations.
- **Cursor:** project skills under `.cursor/skills/`; invoke through Agent skill discovery/menu where supported.
- **GitHub Copilot:** project skills under `.github/skills/`; automatic selection depends on Copilot surface and version. VS Code prompt-file adapters are included for surfaces that still support them; prompt files are not a substitute for skills in the Copilot harness.

Arguments are free-form text. With no argument, use conversation context or ask one essential question. Commands never override higher-priority instructions, safety, law, or permissions.
