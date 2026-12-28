# Patch: core-surfaces.md
verified_against: 2026-12-07
searches_run: 4
verdict: CHANGED

## Changed

### Opus 4.5 deprecated; pinnable list
- was: Opus 5, Sonnet 5, Opus 4.5–4.8, Sonnet 4.6, Haiku 4.5, and Fable 5/5.1 remain pinnable by model ID. Sonnet 4.5 is retired everywhere except Amazon Bedrock (`bedrock-runtime`); it retired on Agent Platform, Microsoft Foundry, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed) on 2026-11-30, and requests to it there, including background tasks, stop working.
- now: Opus 5, Sonnet 5, Opus 4.6–4.8, Sonnet 4.6, Haiku 4.5, and Fable 5/5.1 remain pinnable by model ID. Opus 4.5 is deprecated (notice 2026-11-23) and retires on Anthropic-operated platforms on 2027-01-22, with Opus 5.5 as the recommended replacement. Sonnet 4.5 is retired everywhere except Amazon Bedrock (`bedrock-runtime`); it retired on Agent Platform, Microsoft Foundry, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed) on 2026-11-30, and requests to it there, including background tasks, stop working.
- note: The deprecations page shows `claude-opus-4-5-20251001` as Deprecated on 2026-11-23, retiring 2027-01-22. Its dates apply to Anthropic-operated platforms. Bedrock and Google-managed Vertex set their own schedules. The Sonnet 4.5 part of the line is unchanged and matches both the deprecations page and the model-config warning.
- source: https://platform.claude.com/docs/en/about-claude/model-deprecations
- confidence: [VERIFIED]

### Mods can override hooks
- was: `[VERIFIED]` **Hooks are the only deterministic guardrail.** Anthropic's own guidance states CLAUDE.md is advisory by construction — the model follows it most of the time — and that real enforcement requires hooks and permissions. PreToolUse is the primary security checkpoint. The frequently-quoted "70% vs 100%" compliance split is community framing, not an Anthropic figure `[REPORTED]`.
- now: `[VERIFIED]` **Hooks and permissions are the deterministic guardrails; CLAUDE.md is not.** Anthropic's own guidance states CLAUDE.md is advisory by construction — the model follows it most of the time — and that real enforcement requires hooks and permissions. PreToolUse is the primary security checkpoint, but installed mods (in-process plugin handlers, on by default from v2.1.287) can approve tool calls that deny/ask rules or PreToolUse hooks would stop unless the built-in `cc-plugin-sec-default` guard prevents it, so audit mods as part of any enforcement setup. The frequently-quoted "70% vs 100%" compliance split is community framing, not an Anthropic figure `[REPORTED]`.
- note: The mods overview says: "A mod can approve many tool calls that your deny or ask rules or your PreToolUse hooks would stop, unless the built-in guard prevents it." It also says mods aren't sandboxed. "Hooks are the only deterministic guardrail" is no longer accurate as written.
- source: https://code.claude.com/docs/en/plugins/mods/overview
- confidence: [VERIFIED]

### Slack control plane is Claude Tag, not Channels
- was: If a user is building a custom Telegram/Slack control plane, check whether Channels already covers it.
- now: If a user is building a custom chat control plane, check first-party options: Channels (research preview) pushes Telegram, Discord, and iMessage messages into a running local session; Claude Tag spawns a cloud session from an `@Claude` mention in Slack.
- note: The Channels doc lists only Telegram, Discord and iMessage, plus a fakechat demo. Slack isn't one of them. The doc's own comparison table sends Slack-style `@Claude` use to Claude Tag. Claude Tag launched 2026-06-23 (beta, Team/Enterprise).
- source: https://code.claude.com/docs/en/channels
- confidence: [VERIFIED]

## Status changes
none found

The current docs confirm everything else in the file:
- **Models and pricing:** the lineup and prices are unchanged.
- **Defaults:** Opus 5.5 on every plan and provider except Microsoft Foundry, which defaults to Sonnet 5.5. No Fable model is a default anywhere.
- **Sonnet 5 pricing:** $2/$10 is now permanent.
- **Agent Teams:** still experimental.
- **Self-hosted environments:** still public beta.
- **Dynamic workflows:** 16 concurrent agents and 1,000 `agent()` calls per run, as stated.
- **Channels:** still research preview.
- **Commands:** all listed commands and aliases still exist.
- **GitHub Action:** still `@v1`.
- **Claude apps gateway:** description is accurate.
- **Gateway model discovery:** the env var is unchanged.
- **CVE-2026-88066:** GHSA-4p2j-qj3c-6x84 confirms it (Desktop, Windows, fixed in 1.8089.0).

## New entries

### Mods (extension primitive)
- was: | Plugins | `~/.claude/plugins/` | on install | bundling all of the above |
- now: | Plugins | `~/.claude/plugins/` | on install | bundling all of the above, including mods: in-process JS/TS event handlers that can add panes/commands and rewrite or approve tool calls (on by default from v2.1.287) |
- note: Mods ship as plugins, so this extends the existing Plugins row instead of adding a new table row. v2.1.287 falls between Sonnet 5.5 (v2.1.284, 2026-09-28) and Haiku 5.5 (v2.1.293, 2026-10-07). Mods probably already existed at the last verification and were left out, rather than being new since.
- source: https://code.claude.com/docs/en/plugins/mods/overview
- confidence: [VERIFIED]
- argument: Mods are a new extension primitive that can override hooks and permission rules, so leaving them out of a "deterministic guardrail" reference is a security-relevant gap.

### Claude Mythos 5.2
- was: | Fable 5.2 | 2026-11-09 | $8 / $40 | explicit selection only, never a default |
- now: | Fable 5.2 | 2026-11-09 | $8 / $40 (Claude Mythos 5.2, released the same day at the same price, is limited-availability through Anthropic's verification programs) | explicit selection only, never a default |
- note: The pricing page lists Mythos 5.2 at $8/$40, "limited availability", Cyber Verification Program. The deprecations page lists `claude-mythos-5-2` as Active. Anthropic news (2026-11-09) announced both models together. I found no doc on how to select Mythos in Claude Code.
- source: https://platform.claude.com/docs/en/about-claude/pricing
- confidence: [VERIFIED]
- argument: Mythos 5.2 launched alongside Fable 5.2 at an identical price, so readers will run into the name and confuse it with Fable unless the file mentions it.

### Agent Skills governance moved to AAIF
- was: | Skills | `.claude/skills/<name>/SKILL.md` | on description match | repeatable workflows |
- now: | Skills | `.claude/skills/<name>/SKILL.md` (open Agent Skills standard, donated to the Agentic AI Foundation 2026-10-22) | on description match | repeatable workflows |
- note: Anthropic's newsroom lists "Agent Skills donated to the Agentic AI Foundation" on 2026-10-22 and says 70+ agent platforms have adopted it. Secondary coverage (TechRepublic) agrees.
- source: https://www.anthropic.com/news
- confidence: [VENDOR]
- argument: This changes who governs one of the file's core primitives, and it explains why SKILL.md files now work across other tools.

## Could not verify
- **GitHub Action "Supports `/review` and `/fix`."** The current github-actions doc doesn't mention `/review` or `/fix` as Action commands. Its review example installs the `code-review` plugin and runs `/code-review:code-review --comment`. The CLI has `--fix` as a flag on `/code-review`, not a separate `/fix`. I can't confirm the claim, and it may be stale. Recommend [DISPUTED] or rewording after a human checks the action repo's README (https://github.com/anthropics/claude-code-action).
- **CVE-2026-115563 / GHSA-qx49-fqc8-xw99.** An extended search found an NVD listing (dated 2026-11-16) that names it as an alias of a Claude Code GHSA. The GitHub advisory URL returns 404, and it isn't on page 1 of the claude-code advisory list. I found no description, severity or fixed version. It could be withdrawn, private, or a different product. A human should check NVD directly before adding it.
- **Cowork Audit Log / Data Export coverage.** This stays unconfirmed, as the file already says. The Cowork monitoring doc confirms Compliance API transcript retrieval (Enterprise) and OTel export. The Audit Logs help article and the Compliance API help article (updated 2026-10-16) both say nothing about Cowork. The Compliance API article says it "now includes audit log events" but doesn't name Cowork. Keep the current wording.
- **CVE-2026-88968 dispute.** The conflict is still there, so keep [DISPUTED]. The GitHub advisory GHSA-5xjx-9qx6-jcrv still gives CVSS 4.0 7.7, published 2026-10-26. Aggregators still repeat 8.8 and dates of 2026-11-03 or 2026-11-09. I didn't re-fetch the GitLab advisory itself.
- **Jarred Sumner / Bun Zig-to-Rust claim [REPORTED].** Not re-searched this run.
- **Prompt-injection check.** None of the fetched pages contained instructions aimed at the agent.

## No longer relevant
none
