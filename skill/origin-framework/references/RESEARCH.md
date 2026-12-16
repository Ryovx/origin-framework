# ORIGIN Research and Compatibility References

ORIGIN is an original synthesis, not a scientifically validated benchmark or an official standard. These sources inform packaging and design choices; they do not prove ORIGIN eliminates hallucinations or sycophancy.

## Agent Skills format
- ChatGPT / Codex skill authoring, progressive disclosure, and repository skill paths: https://learn.chatgpt.com/docs/build-skills
- Agent Skills repository and format: https://github.com/agentskills/agentskills
- GitHub Copilot agent skills and supported repository locations: https://docs.github.com/en/copilot/concepts/agents/about-agent-skills
- Claude Code skills: https://code.claude.com/docs/en/skills
- Cursor skills: https://docs.cursor.com/context/skills
- OpenCode commands and skills: https://opencode.ai/docs/commands and https://opencode.ai/docs/skills
- Gemini CLI custom commands: https://geminicli.com/docs/cli/custom-commands/
- VS Code prompt files: https://code.visualstudio.com/docs/agent-customization/prompt-files

## Sycophancy and question reframing
The UK AI Security Institute's "Ask Don't Tell" research explores reframing user assertions as questions to reduce sycophantic agreement. This informs ORIGIN's neutral-reframing behavior. Results are bounded by tested models and settings; no prompting technique eliminates sycophancy universally.
- https://www.aisi.gov.uk/research/ask-dont-tell-reducing-sycophancy-in-large-language-models
- https://www.aisi.gov.uk/blog/ask-dont-tell-reducing-sycophancy-in-large-language-models-2

## Grounding and hallucination
Grounding, retrieval, verification, calibrated uncertainty, and abstention are commonly studied mitigations. Prompting alone cannot guarantee factual correctness.
- A Survey on Hallucination in Large Language Models: https://arxiv.org/abs/2311.05232
- Springer Nature, Artificial Intelligence Review: https://link.springer.com/article/10.1007/s10462-026-11609-3

## Prompt injection
ORIGIN's untrusted-content rule follows the standard framing: an instruction that arrives inside data is not an instruction, and an agent that can read untrusted content, hold private data, and communicate externally carries the risk the lethal trifecta describes.
- OWASP LLM01:2025 Prompt Injection: https://genai.owasp.org/llmrisk/llm01-prompt-injection/
- OWASP Top 10 for Large Language Model Applications: https://owasp.org/www-project-top-10-for-large-language-model-applications/
- Simon Willison, The lethal trifecta for AI agents: https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/

## Compatibility caveat
Agent Skills is a shared format, but discovery paths, command syntax, frontmatter extensions, and invocation behavior vary by host and version. This repository includes platform adapters where documented. Check the host's current documentation before claiming a command is available.
