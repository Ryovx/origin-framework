# Agent Compatibility Matrix

This matrix distinguishes **skill discovery** from **native slash-command registration**. They are not the same feature. Paths below are project-level paths relative to the repository root.

| Host | Skill path included | Native command files included | Invocation / notes |
|---|---|---|---|
| Claude Code | `.claude/skills/` | Yes: nine user-invocable skill commands | `/origin-plan`, `/origin-observe`, `/origin-reason`, `/origin-inspect`, `/origin-challenge`, `/origin-ground`, `/origin-integrate`, `/origin-navigate`, `/origin-full` |
| OpenAI Codex | `.agents/skills/` | Focused skill entries, not arbitrary slash aliases | `$origin-plan` or skill picker / `/skills`, depending on client |
| Cursor | `.cursor/skills/` | Focused skill entries | Agent skill discovery and invocation; UI may vary by version |
| GitHub Copilot | `.github/skills/` | Focused skill entries | Automatic skill selection depends on Copilot product surface |
| OpenCode | `.opencode/skills/` | Yes: `.opencode/commands/*.md` | `/origin-plan` etc. |
| Gemini CLI | `.agents/skills/` plus `.gemini/commands/` | Yes: TOML command files | `/origin-plan` etc.; `/commands reload` after changes |
| Roo Code | `.roo/skills/` | Focused skill entries | Skill discovery / skill tool; mode and interface dependent |
| Cline | `.cline/skills/` | Focused skill entries | Skill discovery; also supports compatible Agent Skills packages |
| Windsurf | `.windsurf/skills/` | Focused skill entries | Community-documented path; confirm support in the installed Windsurf version |
| VS Code prompt-file clients (additional layer, not a tenth host) | `.github/prompts/` | Yes: `.prompt.md` templates | Prompt-file slash commands on supported clients; legacy Local harness is being deprecated |

## Important

- Nine hosts have adapters in this repository. The last row above is an extra prompt-file layer for clients that support it, not a tenth host.
- The Agent Skills format standardizes a skill folder and `SKILL.md`; it does **not** standardize every host's command UI.
- Claude Code, OpenCode, and Gemini CLI receive explicit native command definitions.
- Codex, Cursor, Copilot, Roo Code, Cline, and Windsurf receive skill packages. Their skill discovery and invocation UX is host-controlled; do not promise `/origin-*` aliases where the host does not document them.
- VS Code prompt files are an additional compatibility layer, not the canonical Copilot skill mechanism.
- The canonical package is `skill/origin-framework/`. Platform directories contain mirrors so agents can discover the skill in their expected locations without symlink support.
- Always check current host documentation and version before claiming compatibility with a specific release.

## Primary documentation

- Claude Code skills: https://code.claude.com/docs/en/skills
- ChatGPT / Codex skills: https://learn.chatgpt.com/docs/build-skills
- GitHub Copilot skills: https://docs.github.com/en/copilot/concepts/agents/about-agent-skills
- OpenCode commands: https://opencode.ai/docs/commands
- OpenCode skills: https://opencode.ai/docs/skills
- Gemini CLI custom commands: https://geminicli.com/docs/cli/custom-commands/
- Roo Code skills: https://roocodeinc.github.io/Roo-Code/features/skills/
- Cline skills: https://github.com/cline/skills
- Windsurf community path reference: https://skillmd.com/agents/windsurf
- VS Code prompt files: https://code.visualstudio.com/docs/agent-customization/prompt-files
