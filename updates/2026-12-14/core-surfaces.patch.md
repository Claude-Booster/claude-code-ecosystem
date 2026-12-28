# Patch: core-surfaces.md
verified_against: 2026-12-14
searches_run: 9
verdict: CHANGED

## Changed

### Opus 4.5 deprecated; Sonnet 4.5 Bedrock status clarified
- was: Opus 5, Sonnet 5, Opus 4.5–4.8, Sonnet 4.6, Haiku 4.5, and Fable 5/5.1 remain pinnable by model ID. Sonnet 4.5 is retired everywhere except Amazon Bedrock (`bedrock-runtime`); it retired on Agent Platform, Microsoft Foundry, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed) on 2026-11-30, and requests to it there, including background tasks, stop working.
- now: Opus 5, Sonnet 5, Opus 4.5–4.8, Sonnet 4.6, Haiku 4.5, and Fable 5/5.1 remain pinnable by model ID, but Opus 4.5 is deprecated and retires on Anthropic-operated platforms on 2027-01-22 (recommended replacement: Opus 5.5). Sonnet 4.5 is retired everywhere except Amazon Bedrock (`bedrock-runtime`), where it remains as a deprecated model; it retired on Agent Platform, Microsoft Foundry, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed) on 2026-11-30, and requests to it there, including background tasks, stop working.
- note: Anthropic announced the Opus 4.5 deprecation on 2026-11-23. The model ID is `claude-opus-4-5-20251101`, and the undated `claude-opus-4-5` is included. The deprecations page says these dates apply to Anthropic-operated platforms; Bedrock and Google-managed Google Cloud set their own schedules. Everything else in this line still checks out.
- source: https://platform.claude.com/docs/en/about-claude/model-deprecations
- confidence: [VERIFIED]

### Channels doesn't cover Slack
- was: If a user is building a custom Telegram/Slack control plane, check whether Channels already covers it.
- now: If a user is building a custom Telegram/Discord/iMessage or Slack control plane, check first whether Channels (Telegram, Discord, iMessage; research preview) or Claude Tag (Slack `@Claude` mentions that spawn cloud sessions) already covers it.
- note: This was already wrong at the last verification. The Channels docs list only Telegram, Discord and iMessage as supported plugins. In the docs' own comparison table, the Slack route is Claude Tag.
- source: https://code.claude.com/docs/en/channels
- confidence: [VERIFIED]

## Status changes

### Dispatch retired
- was: message a task from phone, spawns a Desktop session
- now: retired 2026-12-11; previously messaged a task from phone to spawn a Desktop session; Anthropic now points users to Cowork in the cloud
- note: This is the "What it does" cell of the Dispatch row in the Remote control table. A reviewer may prefer to delete the row and add a one-line retirement note under the table. The changelog says new Dispatch messages can't be sent, Dispatch schedules no longer run, and data can be exported from Settings > Desktop app for at least 30 days after the notice. A dead feature shown as live is the highest-severity error class for this bundle.
- source: https://claude.com/changelog/dispatch-is-now-retired
- confidence: [VERIFIED]

## New entries
none found

Claude Mythos 5.2 launched alongside Fable 5.2 on 2026-11-09. It's only available to vetted organizations (Cyber Verification Program and similar), and it isn't a Claude Code model alias. The file also left out Mythos 5 and 5.1 at the last verification, so I didn't propose adding it. Sources: https://www.anthropic.com/news, https://platform.claude.com/docs/en/about-claude/pricing, https://www.anthropic.com/claude/mythos

## Could not verify

- **Cowork Compliance API status (line 76, `[VENDOR]` "generally available 2026-08-26").** Anthropic's article https://claude.com/blog/compliance-api-cowork-and-claude-code contradicts itself. An update note dated 2026-08-26 says Cowork and Claude Code coverage is "now generally available", but the body says "Coverage is in beta for Claude Enterprise customers". The 2026-08-11 changelog entry (https://claude.com/changelog/compliance-api-local-sessions-beta) also calls it beta. Neither page says anything about Cowork coverage in Audit Logs or Data Exports, so "unconfirmed" still stands. Suggest marking the GA claim `[DISPUTED]` (GA per the update note vs beta per the body and changelog).
- **CVE-2026-88968 dates.** These are still in conflict, and the existing `[DISPUTED]` tag still fits. The GitHub advisory GHSA-5xjx-9qx6-jcrv still gives 2026-10-26 and CVSS 4.0 7.7, fixed in 2.1.251, macOS. Aggregators (Mend, OpenCVE, stack.watch) give 2026-10-26 or 2026-11-03, and one tracker dates the fix to 11-09. I didn't recheck the GitLab entry's CVSS 3.1 8.8 score.
- **CVE-2026-88066.** The GitHub advisory list shows GHSA-4p2j-qj3c-6x84 published 2026-10-13, which matches the file. Aggregators show the CVE record published 2026-11-03, with NVD at CVSS 4.0 7.5 and analysis still pending. I couldn't open the advisory page itself, so the "fixed in Claude Desktop 1.8089.0" detail rests only on aggregators. Keep `[VENDOR]`.
- **Newer advisories.** I only saw the first of four pages of https://github.com/anthropics/claude-code/security/advisories. It lists nothing after 2026-10-26, and a search for November and December 2026 advisories found no new Anthropic-published ones. A third-party tracker mentions an unpatched report from 2026-11-11 about the VS Code approval dialog and symlinks, with no CVE and no vendor confirmation.
- **Bun Zig-to-Rust claim (`[REPORTED]`).** I didn't search it again because it isn't time-sensitive.
- **Instructions embedded in fetched pages.** The front matter of the code.claude.com docs pages tells agents to use a site search API instead of crawling. I ignored it, as the task rules require.

## No longer relevant
none

Everything else I checked against primary sources still holds:
- **Models and pricing:** the model table and pricing (Fable 5.2 $8/$40, Opus 5.5 $4/$20, Sonnet 5.5 $2/$10, both Haiku 5.5 price tiers), the Sonnet 5 permanent pricing, and the defaults per plan and provider, including Foundry on Sonnet 5.5 and no Fable default anywhere.
- **GitHub Action:** `@v1`, the interactive and automation modes, and `/install-github-app`.
- **Self-hosted environments:** all the terms and limitations listed in the file.
- **Multi-agent:** agent teams are still experimental behind the same env var, with no `/team` command. Dynamic workflow limits are still 16 concurrent agents and 1,000 per run, with `ultracode` and `/deep-research`.
- **Built-in commands and aliases**, and the Claude apps gateway description.

Sources:
- https://code.claude.com/docs/en/model-config
- https://code.claude.com/docs/en/github-actions
- https://www.anthropic.com/news
- https://platform.claude.com/docs/en/about-claude/pricing
- https://platform.claude.com/docs/en/about-claude/model-deprecations
- https://code.claude.com/docs/en/self-hosted-environments
- https://code.claude.com/docs/en/agent-teams
- https://code.claude.com/docs/en/workflows
- https://code.claude.com/docs/en/commands
- https://code.claude.com/docs/en/channels
- https://code.claude.com/docs/en/claude-apps-gateway
- https://claude.com/changelog/dispatch-is-now-retired
- https://claude.com/blog/compliance-api-cowork-and-claude-code
- https://github.com/anthropics/claude-code/security/advisories
- https://github.com/anthropics/claude-code/security/advisories/GHSA-5xjx-9qx6-jcrv
- https://advisories.gitlab.com/npm/@anthropic-ai/claude-code/CVE-2026-88968/
- https://stack.watch/vuln/CVE-2026-88066/
- https://www.anthropic.com/claude/mythos
