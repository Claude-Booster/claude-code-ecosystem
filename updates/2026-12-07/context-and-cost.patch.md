# Patch: context-and-cost.md
verified_against: 2026-12-07
searches_run: 10
verdict: CHANGED

## Changed

### Fable limit wording on Max/Ultra conflicts across Anthropic help articles; Pro Fable billing missing
- was: `[VERIFIED]` Two overlapping windows: a **5-hour rolling session cap** and a **weekly cap**, shared across Claude Code, Claude.ai chat, and Cowork. Plans are defined by multiplier — Pro baseline, Max ($100, 5× Pro per 5 hours and per week), Ultra ($200, formerly Max 20×, 10× Pro per week) — not by published token counts. Verified Ultra accounts have no 5-hour cap; unverified ones keep a temporary one. Max and Ultra also have a separate weekly Fable limit.
- now: `[VERIFIED]` Two overlapping windows: a **5-hour rolling session cap** and a **weekly cap**, shared across Claude Code, Claude.ai chat, and Cowork. Plans are defined by multiplier — Pro baseline, Max ($100, 5× Pro per 5 hours and per week), Ultra ($200, formerly Max 20×, 10× Pro per week) — not by published token counts. Verified Ultra accounts have no 5-hour cap; unverified ones keep a temporary one. `[DISPUTED]` Fable on Max and Ultra: Anthropic's Max and Ultra help articles describe a separate weekly Fable limit, but its Fable plan article says Fable can use up to 50% of the same weekly limit and is not a separate limit. `[VERIFIED]` On Pro plans and standard Team seats, Fable is not included in plan limits and runs on usage credits.
- note: The price, multiplier and Ultra-verification facts all re-check against the Max and Ultra articles (Max article dated 2026-10-30). Anthropic's own pages disagree on the Fable limit, so both readings are given. The Pro/standard-seat usage-credits fact is new. Other sources: https://support.claude.com/en/articles/11049741-what-is-the-max-plan and https://support.claude.com/en/articles/17728952-what-is-the-ultra-plan
- source: https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan
- confidence: [DISPUTED]

### AGENTS.md fallback: minimum version for some setups and the /config switch
- was: `[VERIFIED]` **Claude Code v2.1.277 (2026-09-18) added native AGENTS.md fallback** — read when no CLAUDE.md is present.
- now: `[VERIFIED]` **Claude Code v2.1.277 (2026-09-18) added native AGENTS.md fallback** — read when no CLAUDE.md is present. Some setups, including Amazon Bedrock and sessions with telemetry off, need v2.1.281 or later; which file wins is set under "Project instructions" in `/config`.
- source: https://claude.com/changelog/claude-code-reads-agents-md
- confidence: [VERIFIED]

### /usage can now apply its own recommendations
- was: Built-ins first: `/usage` (`/cost` and `/stats` are now aliases), `/status`, `/context`. On Pro, Max, Ultra, Team and Enterprise plans, `/usage` also breaks recent usage down by skill, subagent, plugin and MCP server and recommends fixes. Most users asking about spend need `/context` habits, not a new tool.
- now: Built-ins first: `/usage` (`/cost` and `/stats` are now aliases), `/status`, `/context`. On Pro, Max, Ultra, Team and Enterprise plans, `/usage` also breaks recent usage down by skill, subagent, plugin and MCP server and recommends fixes; on v2.1.305 or later, pressing `f` applies the recommendations Claude Code can act on. Most users asking about spend need `/context` habits, not a new tool.
- note: The costs page doesn't confirm the alias claim (`/cost`, `/stats`) either way, so it is left unchanged.
- source: https://code.claude.com/docs/en/costs
- confidence: [VERIFIED]

## Status changes
none found

Checked with no change: claude-mem (not archived, README badge 17.2.4; the installer, trial, opt-in Cloud Sync, $CMEM and `--provider host` text all still match; cmem.ai prices match the file exactly), ccusage (`ccusage/ccusage`, "MIT © @ryoppippi", 20 Supported Sources rows including all the named ones), ccflare (`snipeship/ccflare` not archived), CCSeva (active, now a native Swift app), Claude-Code-Usage-Monitor, ccstatusline, Serena (active releases), and Terse (page still matches: 30-day trial then $4.99/mo, macOS/Windows, SIGSTOP/SIGTERM, no independent review cited).

## New entries

### Claude apps gateway per-developer spend limits
- was: (absent)
- now: `[VERIFIED]` Anthropic's self-hosted **Claude apps gateway** enforces per-developer, per-group or org-default spend caps (daily, weekly or monthly) on every request, returning `429` once a cap is passed, and works on Bedrock, Google Cloud and Foundry. It is a first-party alternative to LiteLLM for team spend control.
- note: Version references on the page (v2.1.218+) suggest it may have existed before 2026-10-12. If so, this is an omission rather than something new since the last check. The costs page also now describes LiteLLM as "unaffiliated with Anthropic and has not been audited for security", which the reviewer may want to add to the LiteLLM line.
- source: https://code.claude.com/docs/en/claude-apps-gateway-spend-limits
- confidence: [VERIFIED]
- argument: This is a first-party, hard-enforced team spend cap with `/usage` and status-line integration. It speaks directly to the file's "right answer for team-level spend control" line.

## Could not verify
- AGENTS.md telemetry claim: third-party reports (digg.com, devops.com) say the AGENTS.md loader sits behind a remote feature flag and is skipped when telemetry is off. Anthropic's changelog mentions no feature flag and says only that telemetry-off setups need v2.1.281+. I treated the official entry as authoritative and did not add the flag claim.
- November 2026 limit changes: aggregator guides report Fable 5.2 launch resets (2026-11-09) and a free full reset (2026-11-10) whose expiry dates disagree (Nov 16 vs Dec 10). These are one-off promotions from low-quality sources, so they weren't added. A tracker (reason.bot, checked 2026-11-20) found no change to the standing 5-hour or weekly limits.
- Not re-searched this run, and no contradicting evidence seen: the v2.1.89 rate-limit regression (March 2026) and the Microsoft license cancellation (2026-06-30). These are historical claims and should keep their current tags.

## No longer relevant
none

Sources:
- https://code.claude.com/docs/en/best-practices
- https://code.claude.com/docs/en/costs
- https://code.claude.com/docs/en/claude-apps-gateway-spend-limits
- https://support.claude.com/en/articles/17728952-what-is-the-ultra-plan
- https://support.claude.com/en/articles/11049741-what-is-the-max-plan
- https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan
- https://claude.com/changelog/claude-code-reads-agents-md
- https://github.com/thedotmack/claude-mem
- https://cmem.ai/pricing
- https://github.com/ccusage/ccusage
- https://github.com/snipeship/ccflare
- https://github.com/Iamshankhadeep/ccseva
- https://www.terseai.org/claude-code-cost-tracker
- https://reason.bot/guides/claude-usage-limit-changes
