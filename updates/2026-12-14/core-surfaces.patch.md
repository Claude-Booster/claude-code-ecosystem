# Patch: core-surfaces.md
verified_against: 2026-12-14
searches_run: 4
verdict: CHANGED

## Changed

### Opus 4.5 deprecated
- was: Opus 5, Sonnet 5, Opus 4.5–4.8, Sonnet 4.6, Haiku 4.5, and Fable 5/5.1 remain pinnable by model ID. Sonnet 4.5 is retired everywhere except Amazon Bedrock (`bedrock-runtime`); it retired on Agent Platform, Microsoft Foundry, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed) on 2026-11-30, and requests to it there, including background tasks, stop working.
- now: Opus 5, Sonnet 5, Opus 4.6–4.8, Sonnet 4.6, Haiku 4.5, and Fable 5/5.1 remain pinnable by model ID. Opus 4.5 is still pinnable but was deprecated 2026-11-23 and retires on Anthropic-operated platforms on 2027-01-22 (recommended replacement: Opus 5.5). Sonnet 4.5 is retired everywhere except Amazon Bedrock (`bedrock-runtime`); it retired on Agent Platform, Microsoft Foundry, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed) on 2026-11-30, and requests to it there, including background tasks, stop working.
- note: Anthropic notified developers of the Opus 4.5 retirement on 2026-11-23. The model-status table still lists `claude-haiku-4-5-20251001` as Active, with "Not sooner than October 15, 2026" as its retirement date. That date has passed and no deprecation has been announced, so the Haiku 4.5 entry stays as written. The Sonnet 4.5 text was re-checked and still holds.
- source: https://platform.claude.com/docs/en/about-claude/model-deprecations
- confidence: [VERIFIED]

### Channels description and status
- was: control sessions from Telegram/Discord; iMessage added 2026-03-26
- now: push chat messages and webhooks into a running local session (research preview; Team/Enterprise Owners must enable); Telegram/Discord plugins, iMessage added 2026-03-26
- note: The docs now describe Channels as MCP servers that push events into a running session, and they still call it a research preview. Telegram, Discord and iMessage are the bundled plugins. I did not re-check the iMessage date; it is carried over from the existing cell.
- source: https://code.claude.com/docs/en/channels
- confidence: [VERIFIED]

## Status changes

### Self-hosted runners: breaking changes in December releases
- was: `[VERIFIED]` **Self-hosted environments:** runners started with `claude self-hosted-runner` execute Claude Code cloud sessions on your own compute. Public beta for Team/Enterprise, off by default (an Owner enables it), unavailable with Zero Data Retention or the HIPAA configuration; Code Review and Claude Security sessions don't route to them yet. Session content still goes to Anthropic's API.
- now: `[VERIFIED]` **Self-hosted environments:** runners started with `claude self-hosted-runner` execute Claude Code cloud sessions on your own compute. Public beta for Team/Enterprise, off by default (an Owner enables it), unavailable with Zero Data Retention or the HIPAA configuration; Code Review and Claude Security sessions don't route to them yet. Session content still goes to Anthropic's API, including when a runner sends model requests to Bedrock or Agent Platform. Runner releases v2.1.339, v2.1.340 and v2.1.345 (Dec 2026) shipped breaking changes (`--trust-workspace false`, provider and sign-in now read from `managed-settings.json`, git invocation, `--base-dir` permissions); read the changelog before updating a fleet.
- note: The self-hosted environments page still confirms the beta status, plan gating, ZDR/HIPAA exclusion and the Code Review/Claude Security exclusion. The Bedrock/Agent Platform routing option is in the docs but missing from the current line.
- source: https://code.claude.com/docs/en/changelog
- confidence: [VERIFIED]

### Claude Tag in Slack reached GA
- was: (no line; Claude Tag is not in the file)
- now: **Claude Tag** — tag `@Claude` in a Slack channel, thread or DM to start work in an ephemeral cloud sandbox (it can open PRs through the Claude GitHub App). Team and Enterprise only, first-party only; channel work bills to an org usage balance under an Owner-set spend limit. Generally available as of Claude Code v2.1.345 (2026-12-10).
- note: This could go under "Remote control" or under "Web, desktop, mobile, Cowork". The channels docs list it next to Remote Control and cloud sessions.
- source: https://claude.com/docs/claude-tag/overview
- confidence: [VERIFIED]

## New entries

### Mods (extension primitive)
- was: (no row in the Extension primitives table)
- now: | Mods | plugin `hooks/register.js` (installs as a plugin) | session start; handlers fire on events (tool calls, prompts, UI render) | in-process JS/TS: panes, commands, rewriting or approving tool calls |
- note: Mods are on by default from v2.1.287. They are not sandboxed and run with the user's permissions. Some built-in features, such as `/diff` and `AGENTS.md` loading, are themselves mods. `disableAllHooks`, `--safe-mode` or managed `allowManagedModsOnly` turn installed mods off.
- source: https://code.claude.com/docs/en/plugins/mods/overview
- confidence: [VERIFIED]
- argument: This is a first-party extension primitive missing from a table that claims to list "all official" primitives. Mods can also approve tool calls that deny rules or `PreToolUse` hooks would stop (see Could not verify), so they matter for security.

### Code Mode (experimental)
- was: (none)
- now: **Code Mode** (experimental, off by default; `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1`, v2.1.323+): Claude writes JavaScript that makes several tool calls in one step. Interactive terminal only, Opus 5.5/Sonnet 5.5/Haiku 5.5/Fable 5.2 only, not via gateways, ZDR or HIPAA. In auto mode the classifier reviews the code, not each tool call, so keep `deny`/`ask` rules or `PreToolUse` hooks for calls you must control.
- source: https://code.claude.com/docs/en/code-mode
- confidence: [VERIFIED]
- argument: This is a new first-party execution mode (shipped 2026-11-12 per the changelog) that changes how permissions and hooks apply. It fits next to headless mode or the multi-agent section.

### Agent Skills standard moved to the Agentic AI Foundation
- was: (none)
- now: The Agent Skills standard (name, GitHub org, agentskills.io) was donated to the Agentic AI Foundation under the Linux Foundation on 2026-10-22, alongside MCP; `SKILL.md` skills keep working unchanged.
- source: https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation
- confidence: [VENDOR]
- argument: It changes who governs one of the eight primitives in the table and comes from a first-party announcement. It is a one-line addition and is low priority.

## Could not verify

- **"Hooks are the only deterministic guardrail" / "PreToolUse is the primary security checkpoint" (line 41).** I did not find Anthropic withdrawing this. However, the mods overview now says a mod "can approve many tool calls that your `deny` or `ask` rules or your `PreToolUse` hooks would stop, unless the built-in guard prevents it." That guard is `cc-plugin-sec-default`; per the docs, by default it stops a user-installed mod from doing this. Also, in Code Mode under auto mode, the classifier reviews the code and not each call. A human should decide whether to qualify this line with "…and mods, which can also override them". I did not rewrite it because no source gives replacement wording.
- **CVE-2026-88968.** Anthropic's advisory GHSA-5xjx-9qx6-jcrv is confirmed: published 2026-10-26, CVSS 4.0 score 7.7, fixed in 2.1.251, macOS Edit-tool TOCTOU. The cve.org record page did not render, and I did not reach the GitLab advisory entry, so I could not re-check the conflicting CVSS 3.1 8.8 / 2026-11-09 / 2026-11-03 values. Keep it `[DISPUTED]`.
- **CVE-2026-88066 (Claude Desktop, Windows `git.exe`).** The cve.org record did not render and no other primary source came up. It stays `[VENDOR]` as written.
- **Cowork Audit Log and Data Export coverage.** The audit-log help article (updated this week) never mentions Cowork. Anthropic's Compliance API post still dates Cowork Compliance API GA to 2026-08-26. Audit Log and Data Export coverage is still unconfirmed, which matches the file. Third-party pages saying Cowork is excluded predate that change.
- **Not re-checked this run (no source fetched):** Cowork research-preview and GA dates and its VM details, Dispatch, the Remote Control row, VS Code accessibility support, the Jarred Sumner/Bun `[REPORTED]` claim, and the "70% vs 100%" community framing. The search for new Claude Code advisories found none published after 2026-10-12 besides the two CVEs above. The index may lag.
- **Untrusted content note.** Several code.claude.com and claude.com pages carry a front-matter block telling agents to use a site search API. It is site metadata, not a task instruction, and I ignored it. No page asked me to run commands or change files.

## No longer relevant

- `[DISPUTED]` line 62 ("Opus 4.8 is the default…"). Still accurate, but defaults have been Opus 5.5 since v2.1.280 and the model table makes this clear. Consider deleting it to save context, or cutting it to one clause.

Sources:
- https://code.claude.com/docs/en/model-config
- https://code.claude.com/docs/en/github-actions
- https://www.anthropic.com/news
- https://platform.claude.com/docs/en/about-claude/model-deprecations
- https://platform.claude.com/docs/en/about-claude/pricing
- https://code.claude.com/docs/en/self-hosted-environments
- https://code.claude.com/docs/en/agent-teams
- https://code.claude.com/docs/en/workflows
- https://code.claude.com/docs/en/channels
- https://code.claude.com/docs/en/commands
- https://code.claude.com/docs/en/changelog
- https://code.claude.com/docs/en/plugins/mods/overview
- https://code.claude.com/docs/en/code-mode
- https://claude.com/docs/claude-tag/overview
- https://github.com/anthropics/claude-code/security/advisories/GHSA-5xjx-9qx6-jcrv
- https://support.claude.com/en/articles/9970975-access-audit-logs
- https://claude.com/blog/compliance-api-cowork-and-claude-code
- https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation
- https://github.com/advisories/GHSA-4vp2-6q8c-pvq2
