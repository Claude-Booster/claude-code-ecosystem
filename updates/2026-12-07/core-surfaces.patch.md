No dead or renamed tools turned up, and one line needs updating: Opus 4.5 was deprecated on 2026-11-23 and retires on 2027-01-22. I ran 7 searches plus fetches of all three primary sources and the model deprecation, pricing, changelog, commands, workflows, agent teams, channels and self-hosted environment docs. The models table, defaults, CVE details and multi-agent claims all still hold.

```markdown
# Patch: core-surfaces.md
verified_against: 2026-12-07
searches_run: 7
verdict: CHANGED

## Changed
### Opus 4.5 deprecated, retirement scheduled
- was: Opus 5, Sonnet 5, Opus 4.5–4.8, Sonnet 4.6, Haiku 4.5, and Fable 5/5.1 remain pinnable by model ID. Sonnet 4.5 is retired everywhere except Amazon Bedrock (`bedrock-runtime`); it retired on Agent Platform, Microsoft Foundry, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed) on 2026-11-30, and requests to it there, including background tasks, stop working.
- now: Opus 5, Sonnet 5, Opus 4.6–4.8, Sonnet 4.6, Haiku 4.5, and Fable 5/5.1 remain pinnable by model ID. Opus 4.5 (`claude-opus-4-5-20251101`) was deprecated 2026-11-23 and retires on Anthropic-operated platforms on 2027-01-22, with Opus 5.5 as the recommended replacement; Amazon Bedrock and Claude Models on Google Cloud (Google managed) set their own dates. Sonnet 4.5 is retired everywhere except Amazon Bedrock (`bedrock-runtime`); it retired on Agent Platform, Microsoft Foundry, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed) on 2026-11-30, and requests to it there, including background tasks, stop working.
- note: The deprecation was announced 2026-11-23, after the last verification. The Sonnet 4.5 half of the line is unchanged and confirmed by the deprecations page and the model-config warning block. Haiku 4.5 is still listed as Active even though its "not sooner than" date (2026-10-15) has passed, so it stays in the pinnable list.
- source: https://platform.claude.com/docs/en/about-claude/model-deprecations
- confidence: [VERIFIED]

## Status changes
none found

## New entries
### Agent Skills standard handed to the Agentic AI Foundation
- was: Built-in commands worth knowing: `/init`, `/compact`, `/context`, `/code-review` (alias `/review`; `/code-review ultra` runs a multi-agent cloud review), `/security-review`, `/usage` (aliases `/cost`, `/stats`), `/status`, `/rewind` (also Esc-Esc for checkpoints), `/workflows`.
- now: Built-in commands worth knowing: `/init`, `/compact`, `/context`, `/code-review` (alias `/review`; `/code-review ultra` runs a multi-agent cloud review), `/security-review`, `/usage` (aliases `/cost`, `/stats`), `/status`, `/rewind` (also Esc-Esc for checkpoints), `/workflows`. `[VENDOR]` The Agent Skills format behind `SKILL.md` was donated to the Agentic AI Foundation (Linux Foundation) on 2026-10-22, the same body that governs MCP; Anthropic says more than 70 agent platforms have integrated it.
- note: Added at the end of the existing commands paragraph, because the template allows only whole-line replacements. A human may prefer to put it on its own line under the primitives table.
- source: https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation
- confidence: [VENDOR]
- argument: It happened after the last verification, it changes who governs one of the eight listed primitives, and it tells users that `SKILL.md` skills carry over to other agent platforms.

## Could not verify
- **GitHub Action "Supports `/review` and `/fix`"** (inside the `[VERIFIED]` GitHub Action bullet): the current official GitHub Actions page does not mention `/review` or `/fix` as action features. It describes interactive mode (`@claude` mentions) and automation mode with a `prompt` input, and runs review as the `code-review` plugin skill (`/code-review:code-review --comment`). In the CLI, `/review` is an alias of `/code-review`, and `--fix` is a flag of that command, not a separate `/fix`. The rest of the bullet (`@v1`, two auto-detected modes, `/install-github-app`) is confirmed. The phrase may refer to an older action README, but I found no current primary source for it. Recommend marking just that phrase [DISPUTED] or rewording it to the plugin-skill form.
- **CVE-2026-115563**: one aggregator search result listed it as a GitHub advisory alias dated 2026-11-16 with no details. A direct search found nothing, and page 1 of the anthropics/claude-code advisories (10 of about 36 entries) showed no advisory published after 2026-10-26. Pages 2–4 were not checked. It is not in the file and was not added; listed here only so a human can follow up.
- **Cowork Audit Log / Data Export coverage**: still unconfirmed. The current audit-log help article does not mention Cowork either way. The file already says "unconfirmed", so no change.
- No fetched page contained instructions aimed at the agent.

## No longer relevant
none
```

Sources:
- [Model configuration](https://code.claude.com/docs/en/model-config)
- [GitHub Actions](https://code.claude.com/docs/en/github-actions)
- [Anthropic news](https://www.anthropic.com/news)
- [Model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations)
- [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- [GHSA-5xjx-9qx6-jcrv](https://github.com/anthropics/claude-code/security/advisories/GHSA-5xjx-9qx6-jcrv)
- [GHSA-4p2j-qj3c-6x84](https://github.com/anthropics/claude-code/security/advisories/GHSA-4p2j-qj3c-6x84)
- [Advisories list](https://github.com/anthropics/claude-code/security/advisories)
- [Changelog](https://code.claude.com/docs/en/changelog)
- [Commands](https://code.claude.com/docs/en/commands)
- [Workflows](https://code.claude.com/docs/en/workflows)
- [Agent teams](https://code.claude.com/docs/en/agent-teams)
- [Channels](https://code.claude.com/docs/en/channels)
- [Self-hosted environments](https://code.claude.com/docs/en/self-hosted-environments)
- [Audit logs help article](https://support.claude.com/en/articles/9970975-access-audit-logs)
- [Agent Skills donation](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)
- [GitLab advisory for CVE-2026-88968](https://advisories.gitlab.com/npm/@anthropic-ai/claude-code/CVE-2026-88968/)
- [Strix CVE-2026-88968 entry](https://www.strix.ai/cve/CVE-2026-88968)
- [Claude Tag announcement](https://www.anthropic.com/news/introducing-claude-tag)
