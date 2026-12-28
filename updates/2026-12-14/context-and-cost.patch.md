# Patch: context-and-cost.md
verified_against: 2026-12-14
searches_run: 6
verdict: CHANGED

## Changed

### Model routing guidance reversed in Anthropic's cost docs
- was: Model routing — Haiku for fan-out, Sonnet daily, Opus for genuinely hard reasoning
- now: Model routing — Opus (the default) for most coding and multi-step work, Sonnet for lighter well-scoped tasks, Haiku (`model: haiku`) for simple subagent jobs
- note: The cost docs now say "Start with Opus for most coding and other complex, multi-step work, and switch to Sonnet, which costs less than Opus, for lighter, well-scoped tasks", with `model: haiku` for simple subagent tasks. The best-practices page agrees: a new session defaults to Opus 5.5 at medium effort, and "the default Opus 5.5 handles most coding well and Sonnet costs less on routine work". The old order (Sonnet daily, Opus only for hard problems) now contradicts the vendor's guidance.
- source: https://code.claude.com/docs/en/costs
- confidence: [VERIFIED]

### `/usage` recommendations can now be applied in place
- was: Built-ins first: `/usage` (`/cost` and `/stats` are now aliases), `/status`, `/context`. On Pro, Max, Ultra, Team and Enterprise plans, `/usage` also breaks recent usage down by skill, subagent, plugin and MCP server and recommends fixes. Most users asking about spend need `/context` habits, not a new tool.
- now: Built-ins first: `/usage` (`/cost` and `/stats` are now aliases), `/status`, `/context`. On Pro, Max, Ultra, Team and Enterprise plans, `/usage` also breaks recent usage down by skill, subagent, plugin and MCP server and recommends fixes for any pattern behind at least 10% of recent usage; on v2.1.305 or later, pressing `f` applies the ones Claude Code can act on. Most users asking about spend need `/context` habits, not a new tool.
- note: I confirmed the aliases on the commands page. The `f` shortcut needs v2.1.305, which is later than the v2.1.277 build from 2026-09-18, so it probably shipped after the last verification. I could not confirm its release date.
- source: https://code.claude.com/docs/en/costs
- confidence: [VERIFIED]

### LiteLLM's place in Anthropic's spend-control guidance
- was: `[VERIFIED]` **LiteLLM** enforces org-wide hard budgets at the gateway — the right answer for team-level spend control.
- now: `[VERIFIED]` **LiteLLM** tracks spend per key at the gateway. Anthropic's cost docs list it as one per-user attribution option on Bedrock, Google Cloud's Agent Platform and Microsoft Foundry, and say it is unaffiliated with Anthropic and not audited for security. On Team and Enterprise plans, spend limits are set in claude.ai admin settings; on the Console, use workspace spend limits.
- note: Anthropic's docs no longer present LiteLLM as "the right answer for team-level spend control". They say only that "several large enterprises reported using" it, and they list first-party caps for each setup. They describe LiteLLM as tracking spend, not enforcing hard budgets. LiteLLM's budget feature may still exist, but the vendor's docs don't back the "enforces hard budgets" wording.
- source: https://code.claude.com/docs/en/costs
- confidence: [VERIFIED]

## Status changes
none found

All of these are live, with no archive banner: claude-mem (README badge v17.4.1), ccusage (still at github.com/ccusage/ccusage, MIT © @ryoppippi, 20 supported sources including every one the file names), Claude-Code-Usage-Monitor (v4.0.0, Python, burn-rate view), ccflare (snipeship/ccflare, no successor mentioned), CCSeva (now a native SwiftUI menu-bar app; the Electron version is legacy), ccstatusline (sirmalloc/ccstatusline, v2.2.3x, "Maintained: yes"), Serena (releases through v1.7.0) and Smart Connections (v4.7.x). The cmem.ai pricing page and the Terse page still match what the file says.

## New entries

### Claude apps gateway as a first-party spend-cap option
- was: (absent)
- now: `[VERIFIED]` A self-hosted **Claude apps gateway** gives per-user usage attribution, OTLP metrics and per-user spend limits on Bedrock, Google Cloud's Agent Platform and Microsoft Foundry, and `/usage` shows spend through the gateway when it tracks spend.
- note: I could not confirm this was absent on 2026-10-12, so it may predate the last verification. It belongs here because it is the vendor's own answer to the per-user spend question the LiteLLM line covers.
- source: https://code.claude.com/docs/en/costs
- confidence: [VERIFIED]
- argument: It is the only first-party per-user spend cap for cloud-provider deployments, and it sits in exactly the spot the LiteLLM line fills now.

## Could not verify

- **AGENTS.md fallback version gating.** The official changelog confirms v2.1.277 on 2026-09-18. It adds that some setups need 2.1.281 or later (Amazon Bedrock, telemetry off) and that the behaviour can be changed under "Project instructions" in `/config`. The file's line is still accurate, but a reviewer may want to add that caveat (source: https://claude.com/changelog/claude-code-reads-agents-md). I did not re-verify the "4,000+ upvote" figure.
- **Microsoft licence cancellation (2026-06-30) and v2.1.89 rate-limit burn.** These are historical claims and I did not re-search them in this run. Nothing I came across contradicted them.
- **Plan terms.** The Max article (updated 2026-10-30) and the Ultra article both match the file: Max is $100 with 5× Pro per 5 hours and per week, Ultra is $200 (formerly Max 20×) with 10× Pro per week, verified Ultra accounts have no 5-hour cap, and both have a separate weekly Fable limit. Neither article explicitly says the limits are shared with Claude.ai chat and Cowork. That wording comes only from the cost docs and covers Team and Enterprise seats. Third-party trackers mention a permanent +25% to weekly Claude Code limits from 2026-09-14, but I found no primary source for it, so I did not add it.

## No longer relevant
none

---

**Summary:** Three lines in the file are now out of date. The biggest is the model-routing advice, which Anthropic's docs have reversed: Opus is now the default for most coding work. The other two are smaller: the new `f` fix shortcut in `/usage`, and how the docs now position LiteLLM. No tool in the file has died, been renamed or been archived. Plan prices and multipliers still match the support articles.

Sources:
- [Best practices](https://code.claude.com/docs/en/best-practices)
- [Manage costs](https://code.claude.com/docs/en/costs)
- [Commands](https://code.claude.com/docs/en/commands)
- [Ultra plan](https://support.claude.com/en/articles/17728952-what-is-the-ultra-plan)
- [Max plan](https://support.claude.com/en/articles/11049741-what-is-the-max-plan)
- [AGENTS.md changelog](https://claude.com/changelog/claude-code-reads-agents-md)
- [claude-mem](https://github.com/thedotmack/claude-mem)
- [cmem.ai pricing](https://cmem.ai/pricing)
- [ccusage](https://github.com/ccusage/ccusage)
- [ccflare](https://github.com/snipeship/ccflare)
- [Claude-Code-Usage-Monitor](https://github.com/Maciek-roboblog/Claude-Code-Usage-Monitor)
- [CCSeva](https://github.com/Iamshankhadeep/ccseva)
- [ccstatusline](https://github.com/sirmalloc/ccstatusline)
- [Terse](https://www.terseai.org/claude-code-cost-tracker)
- [Serena releases](https://github.com/oraios/serena/releases)
- [Smart Connections](https://community.obsidian.md/plugins/smart-connections)
