# Host compatibility

Two different things are covered here: whether a host discovers the skill folder, and whether it registers `/origin-*` commands. Most hosts do the first and not the second.

| Host | Skill directory | Commands |
|---|---|---|
| Claude Code | `.claude/skills/` | Nine `/origin-*` skills, user-invocable |
| Codex | `.agents/skills/` | Skill entries; `$origin-plan` or the skill picker |
| Cursor | `.cursor/skills/` | Skill entries |
| GitHub Copilot | `.github/skills/` | Skill entries |
| OpenCode | `.opencode/skills/` | `.opencode/commands/*.md` |
| Gemini CLI | `.agents/skills/` and `.gemini/commands/` | TOML command files; run `/commands reload` after editing |
| Roo Code | `.roo/skills/` | Skill entries |
| Cline | `.cline/skills/` | Skill entries |
| Windsurf | `.windsurf/skills/` | Skill entries |
| VS Code prompt files | `.github/prompts/` | `.prompt.md` slash commands |

Every copy except GitHub Copilot's sits inside `skill/`, at `skill/<host>/skills/origin-framework/`; the Copilot copy and the VS Code prompt files sit under `.github/`. Install by copying `skill/` to the directory in the table.

Agent Skills standardizes the skill folder and `SKILL.md`. It does not standardize a command UI, so a host that does not document `/origin-*` does not have it. Claude Code, OpenCode and Gemini CLI are the ones with explicit command definitions here.

Host documentation, since these paths change between versions:

- Claude Code skills: https://code.claude.com/docs/en/skills
- Codex skills: https://learn.chatgpt.com/docs/build-skills
- GitHub Copilot skills: https://docs.github.com/en/copilot/concepts/agents/about-agent-skills
- OpenCode commands and skills: https://opencode.ai/docs/commands and https://opencode.ai/docs/skills
- Gemini CLI custom commands: https://geminicli.com/docs/cli/custom-commands/
- Roo Code skills: https://roocodeinc.github.io/Roo-Code/features/skills/
- Cline skills: https://github.com/cline/skills
- Windsurf: https://skillmd.com/agents/windsurf
- VS Code prompt files: https://code.visualstudio.com/docs/agent-customization/prompt-files
