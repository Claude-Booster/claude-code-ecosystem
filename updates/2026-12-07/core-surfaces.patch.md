# Patch: core-surfaces.md
verified_against: 2026-12-07
searches_run: 4
verdict: CHANGED

## Changed

### Opus 4.5 deprecated; retirement scheduled
- was: Opus 5, Sonnet 5, Opus 4.5–4.8, Sonnet 4.6, Haiku 4.5, and Fable 5/5.1 remain pinnable by model ID. Sonnet 4.5 is retired everywhere except Amazon Bedrock (`bedrock-runtime`); it retired on Agent Platform, Microsoft Foundry, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed) on 2026-11-30, and requests to it there, including background tasks, stop working.
- now: Opus 5, Sonnet 5, Opus 4.6–4.8, Sonnet 4.6, Haiku 4.5, and Fable 5/5.1 remain pinnable by model ID. Opus 4.5 is deprecated (announced 2026-11-23) and retires on Anthropic-operated platforms on 2027-01-22, with Opus 5.5 as the recommended replacement; Amazon Bedrock and Claude Models on Google Cloud (Google managed) set their own dates. Sonnet 4.5 is retired everywhere except Amazon Bedrock (`bedrock-runtime`); it retired on Agent Platform, Microsoft Foundry, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed) on 2026-11-30, and requests to it there, including background tasks, stop working.
- note: The deprecations table lists `claude-opus-4-5-20251101` as "Deprecated" with retirement on January 22, 2027. The undated `claude-opus-4-5` ID retires on the same date. Opus 4.5 still works today, so "pinnable" is technically still true, but the bundle shouldn't list it next to active models without a warning. The Sonnet 4.5 part of the line is unchanged and matches both the deprecations page and model-config.
- source: https://platform.claude.com/docs/en/about-claude/model-deprecations
- confidence: [VERIFIED]

## Status changes
none found

## New entries
none found

## Could not verify

- **Cowork Audit Log and Data Export coverage.** The file already says this is unconfirmed, and it still is. The Compliance API coverage for Cowork is confirmed: https://claude.com/blog/compliance-api-cowork-and-claude-code says it is generally available for desktop, web and mobile, so the `[VENDOR]` tag stands. The audit-log support article (https://support.claude.com/en/articles/9970975-access-audit-logs) doesn't mention Cowork at all. Its event and entity lists include no Cowork activity, and nothing says Cowork is included or excluded. Keep the existing "unconfirmed" wording.
- **CVE-2026-88066 (`[VENDOR]`).** Anthropic's advisory GHSA-4p2j-qj3c-6x84 ("Uncontrolled Search Path Enables Arbitrary Code Execution via Malicious Git Executable", High, published 2026-10-13) matches the file. I found no independent reproduction or NVD/MITRE record, so the tag stays `[VENDOR]`.
- **CVE-2026-88968 (`[DISPUTED]`).** The conflicting dates are still in conflict. Anthropic's advisory says Oct 26, the NVD/MITRE CVE record says Nov 3, and GitLab says Nov 9; Mend also shows Oct 26. OpenCVE agrees with the CVSS 4.0 score of 7.7. Nothing has settled the conflict, so `[DISPUTED]` stays.
- **New Claude Code advisories after 2026-10-12.** Page 1 of https://github.com/anthropics/claude-code/security/advisories shows nothing newer than Oct 26, 2026. I didn't check pages 2–4, but the list appears to be sorted newest first, so nothing is apparently missing.
- **Fetched and found unchanged, so no patch:** the model defaults, aliases and pricing for all four listed models (Fable 5.2 at $8/$40, Opus 5.5 at $4/$20, Sonnet 5.5 at $2/$10, Haiku 5.5 with two price tiers). Also unchanged: Sonnet 5 pricing staying permanent; GitHub Action v1, its two modes and `/install-github-app`; Agent Teams (still experimental, same environment variable, no `/team` command); self-hosted environments (still public beta with the same exclusions); dynamic workflows (16 concurrent agents and 1,000 calls per run; same plans and providers); Channels (still Telegram, Discord and iMessage, research preview).
- **Agent Skills donated to the Agentic AI Foundation.** Anthropic announced this on 2026-10-22 (https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation). The post covers governance only. It announces no change to the SKILL.md format, file location or loading, so the Skills row stays as is. It might deserve a one-line mention, but that's a human call.
- No fetched page contained instructions aimed at the agent.

## No longer relevant
none

Sources:
- https://code.claude.com/docs/en/model-config
- https://code.claude.com/docs/en/github-actions
- https://www.anthropic.com/news
- https://platform.claude.com/docs/en/about-claude/model-deprecations
- https://platform.claude.com/docs/en/about-claude/pricing
- https://github.com/anthropics/claude-code/security/advisories
- https://advisories.gitlab.com/npm/@anthropic-ai/claude-code/CVE-2026-88968/
- https://app.opencve.io/cve/CVE-2026-88968
- https://claude.com/blog/compliance-api-cowork-and-claude-code
- https://support.claude.com/en/articles/9970975-access-audit-logs
- https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation
- https://code.claude.com/docs/en/agent-teams
- https://code.claude.com/docs/en/self-hosted-environments
- https://code.claude.com/docs/en/workflows
- https://code.claude.com/docs/en/channels
