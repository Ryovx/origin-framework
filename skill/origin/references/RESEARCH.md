# Sources

ORIGIN is an original synthesis. It is not a validated benchmark and not an official standard, and no source below shows that it removes hallucination or sycophancy. These are the documents the design and the packaging rest on.

## Agent Skills format

- Codex skills: https://learn.chatgpt.com/docs/build-skills
- Agent Skills: https://github.com/agentskills/agentskills
- GitHub Copilot agent skills: https://docs.github.com/en/copilot/concepts/agents/about-agent-skills
- Claude Code skills: https://code.claude.com/docs/en/skills
- Claude Code plugin manifest: https://code.claude.com/docs/en/plugins-reference
- Cursor agent skills: https://cursor.com/docs/context/skills
- OpenCode commands and skills: https://opencode.ai/docs/commands and https://opencode.ai/docs/skills
- Gemini CLI custom commands: https://geminicli.com/docs/cli/custom-commands/
- VS Code prompt files: https://code.visualstudio.com/docs/agent-customization/prompt-files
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
