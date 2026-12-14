# Patch: core-surfaces.md
verified_against: 2026-12-14
searches_run: 4
verdict: CHANGED

## Changed
### Opus 4.5 deprecated, no longer simply "pinnable"
- was: Opus 5, Sonnet 5, Opus 4.5–4.8, Sonnet 4.6, Haiku 4.5, and Fable 5/5.1 remain pinnable by model ID. Sonnet 4.5 is retired everywhere except Amazon Bedrock (`bedrock-runtime`); it retired on Agent Platform, Microsoft Foundry, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed) on 2026-11-30, and requests to it there, including background tasks, stop working.
- now: Opus 5, Sonnet 5, Opus 4.6–4.8, Sonnet 4.6, Haiku 4.5, and Fable 5/5.1 remain pinnable by model ID. Opus 4.5 (`claude-opus-4-5-20251101`) was deprecated 2026-11-23 and retires on Anthropic-operated platforms on 2027-01-22, with Opus 5.5 as the recommended replacement. Sonnet 4.5 is retired everywhere except Amazon Bedrock (`bedrock-runtime`); it retired on Agent Platform, Microsoft Foundry, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed) on 2026-11-30, and requests to it there, including background tasks, stop working.
- note: The deprecations page says Opus 4.5 is still callable until 2027-01-22, so the old line is not yet wrong. It will be wrong in about 5 weeks, which is why it's flagged now. The retirement date covers the Claude API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed) and Microsoft Foundry. Bedrock and Google-managed Google Cloud set their own dates. I left the Sonnet 4.5 half of the line unchanged: model-config and the deprecations page both confirm it.
- source: https://platform.claude.com/docs/en/about-claude/model-deprecations
- confidence: [VERIFIED]

## Status changes
none found

## New entries
none found

## Could not verify
- **GHSA-5xjx-9qx6-jcrv publication date (2026-10-26).** I did not fetch the GitHub advisory directly. GitLab still gives CVSS 3.1 8.8 and publication 2026-11-09. OSV gives CVSS 4.0 7.7, publication 2026-11-03, and last modified 2026-12-08. The sources still disagree, so the existing `[DISPUTED]` tag stays. I found no source resolving the conflict.
- **Cowork Audit Log and Data Export coverage.** Anthropic's Compliance API post (published 2026-08-11, updated 2026-08-26) confirms Compliance API GA for Cowork on desktop, web and mobile, with one transcript per session. It does not mention Audit Logs or Data Exports. The file already calls this coverage "unconfirmed", which still holds. I found no newer primary source. Source: https://claude.com/blog/compliance-api-cowork-and-claude-code
- **`claude self-hosted-runner` command name.** The self-hosted environments overview I fetched confirms everything else in that line: public beta, Team/Enterprise, off by default with an Owner enabling it, ZDR/HIPAA excluded, Code Review and Claude Security sessions not routed yet, and session content going to Anthropic. It does not show the runner launch command. I did not fetch the quickstart or reference subpages.
- **Newer Claude Code advisories.** A search for Claude Code advisories from November–December 2026 turned up only third-party trackers. None showed an advisory published after 2026-10-12 that names Claude Code or Claude Desktop, and I did not check Anthropic's GitHub security advisories page directly. Some trackers list CVE-2026-86063 (plugin hash-pin bypass, dated 2026-10-15), but only on aggregator sites, so I did not add it.
- **Untitled 2026-12-14 newsroom item.** anthropic.com/news shows an item dated today with no title or description. Searches did not find what it is. It may be a model or product announcement that affects this file, so re-check it within the 7-day horizon.

## No longer relevant
none found

Sources:
- https://code.claude.com/docs/en/model-config
- https://code.claude.com/docs/en/github-actions
- https://www.anthropic.com/news
- https://platform.claude.com/docs/en/about-claude/model-deprecations
- https://platform.claude.com/docs/en/about-claude/pricing
- https://code.claude.com/docs/en/agent-teams
- https://code.claude.com/docs/en/self-hosted-environments
- https://code.claude.com/docs/en/workflows
- https://code.claude.com/docs/en/changelog
- https://code.claude.com/docs/en/commands
- https://code.claude.com/docs/en/channels
- https://code.claude.com/docs/en/claude-apps-gateway
- https://code.claude.com/docs/en/llm-gateway
- https://advisories.gitlab.com/npm/@anthropic-ai/claude-code/CVE-2026-88968/
- https://osv.dev/vulnerability/CVE-2026-88968
- https://claude.com/blog/compliance-api-cowork-and-claude-code
