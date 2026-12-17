# Sources

ORIGIN is an original synthesis. It is not a validated benchmark and not an official standard, and no source below shows that it removes hallucination or sycophancy. These are the documents the design and the packaging rest on, read on 17 December 2026.

## The skill format and where each agent reads it

The format is the open Agent Skills standard: a folder holding a `SKILL.md` whose front matter names the skill and describes when it applies.

- Agent Skills: https://agentskills.io/
- Agent Skills specification: https://github.com/agentskills/agentskills
- Claude Code: https://code.claude.com/docs/en/skills
- Codex: https://learn.chatgpt.com/docs/build-skills
- Cursor: https://cursor.com/docs/context/skills
- GitHub Copilot: https://docs.github.com/en/copilot/concepts/agents/about-agent-skills
- VS Code: https://code.visualstudio.com/docs/copilot/customization/agent-skills
- Gemini CLI: https://geminicli.com/docs/cli/skills/
- DeepSeek Harness: https://github.com/deepseek-ai/deepseek-harness/tree/master/packages/skill/skill-filesystem
- opencode: https://opencode.ai/docs/skills
- Cline: https://docs.cline.bot/features/skills
- Windsurf: https://docs.windsurf.com/windsurf/cascade/skills
- Kiro: https://kiro.dev/docs/skills/
- Roo Code: https://docs.roocode.com/features/skills
- Zed: https://zed.dev/docs/ai/skills
- Qwen Code: https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/
- Kilo Code: https://kilocode.ai/docs/features/skills
- Amp: https://ampcode.com/docs/customize/skills
- Citation File Format: https://citation-file-format.github.io/

## Sycophancy

The UK AI Security Institute's "Ask Don't Tell" tests reframing an assertion as a question, which informs the neutral-reframing step. Its results hold for the models and settings it tested, and no prompt removes sycophancy everywhere.

- https://www.aisi.gov.uk/research/ask-dont-tell-reducing-sycophancy-in-large-language-models
- https://www.aisi.gov.uk/blog/ask-dont-tell-reducing-sycophancy-in-large-language-models-2

## Grounding

Retrieval, verification, calibrated uncertainty, and abstention are studied mitigations. Prompting alone cannot guarantee correctness.

- https://arxiv.org/abs/2311.05232
- https://link.springer.com/article/10.1007/s10462-026-11609-3

## Prompt injection

- OWASP LLM01:2025: https://genai.owasp.org/llmrisk/llm01-prompt-injection/
- OWASP Top 10 for LLM applications: https://owasp.org/www-project-top-10-for-large-language-model-applications/
- Simon Willison, the lethal trifecta: https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/
