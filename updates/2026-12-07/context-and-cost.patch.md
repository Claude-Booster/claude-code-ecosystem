# Patch: context-and-cost.md
verified_against: 2026-12-07
searches_run: 6
verdict: CHANGED

## Changed

### Fable allowance on Max/Ultra, and Pro access
- was: `[VERIFIED]` Two overlapping windows: a **5-hour rolling session cap** and a **weekly cap**, shared across Claude Code, Claude.ai chat, and Cowork. Plans are defined by multiplier — Pro baseline, Max ($100, 5× Pro per 5 hours and per week), Ultra ($200, formerly Max 20×, 10× Pro per week) — not by published token counts. Verified Ultra accounts have no 5-hour cap; unverified ones keep a temporary one. Max and Ultra also have a separate weekly Fable limit.
- now: `[VERIFIED]` Two overlapping windows: a **5-hour rolling session cap** and a **weekly cap**, shared across Claude Code, Claude.ai chat, and Cowork. Plans are defined by multiplier — Pro baseline, Max ($100, 5× Pro per 5 hours and per week), Ultra ($200, formerly Max 20×, 10× Pro per week) — not by published token counts. Verified Ultra accounts have no 5-hour cap; unverified ones keep a temporary one. On Max and Ultra, Fable is included but capped at half of the weekly limit; on Pro, Fable is available only through usage credits.
- note: claude.com/pricing still matches the file on prices, multipliers and the verified-Ultra 5-hour exemption. The new detail is how big the Fable allowance is (half of the weekly limit) and that Pro reaches Fable only through usage credits. The old support article URL (11014257, Max plan usage) now returns 404. The pricing page doesn't say whether unverified Ultra accounts keep a temporary 5-hour cap, so that part stays as written from the earlier verification.
- source: https://claude.com/pricing
- confidence: [VERIFIED]

### Model routing guidance now conflicts between two Anthropic pages
- was: Model routing — Haiku for fan-out, Sonnet daily, Opus for genuinely hard reasoning
- now: Model routing — Haiku for simple subagent fan-out. `[DISPUTED]` Anthropic's cost docs say "Sonnet handles most coding tasks well… Reserve Opus for complex architectural decisions", but the best-practices guide says Opus 5.5 is the default model on most plans, "handles most coding well", and that Sonnet costs less on routine work
- note: Both pages are primary Anthropic docs and both are live. Best practices: "It runs Claude Opus 5.5 at medium effort on most plans and providers" and "the default Opus 5.5 handles most coding well and Sonnet costs less on routine work." Costs page: https://code.claude.com/docs/en/costs ("Choose the right model" section). Per the rules, a conflict like this is tagged DISPUTED, not settled by judgment.
- source: https://code.claude.com/docs/en/best-practices
- confidence: [DISPUTED]

### /usage fix shortcut
- was: Built-ins first: `/usage` (`/cost` and `/stats` are now aliases), `/status`, `/context`. On Pro, Max, Ultra, Team and Enterprise plans, `/usage` also breaks recent usage down by skill, subagent, plugin and MCP server and recommends fixes. Most users asking about spend need `/context` habits, not a new tool.
- now: Built-ins first: `/usage` (`/cost` and `/stats` are now aliases), `/status`, `/context`. On Pro, Max, Ultra, Team and Enterprise plans, `/usage` also breaks recent usage down by skill, subagent, plugin and MCP server and recommends fixes; pressing `f` (v2.1.305+) has Claude Code apply the recommendations it can, showing each change first. Most users asking about spend need `/context` habits, not a new tool.
- note: The costs page doesn't mention the `/cost` and `/stats` aliases either way, so that clause is left as it was. I couldn't date v2.1.305 against 2026-10-12 because the changelog fetch was truncated (v2.1.277 shipped 2026-09-18, so v2.1.305 is probably later).
- source: https://code.claude.com/docs/en/costs
- confidence: [VERIFIED]

## Status changes

### CCSeva moving to a native app
- was: macOS menu bar
- now: macOS menu bar (native Swift app; the Electron build is being phased out)
- note: The repo is not archived. The README says the Electron app is "being phased out" in favour of the native Swift app. This isn't breaking, but it changes which build users should install.
- source: https://github.com/Iamshankhadeep/ccseva
- confidence: [VENDOR]

Checked and still live and unarchived: ccusage (github.com/ccusage/ccusage; the 20-source table matches, including every tool the file names), claude-mem (v17.2.4; README wording on sign-in, the 30-day trial with a payment method, opt-in cloud sync, $CMEM, and `--provider host` all still match), Serena (now advertises "Serena v2" with a REPL-based agent interface; not a breaking rename), Claude-Code-Usage-Monitor (v4.0.0, package still `claude-monitor`), ccflare (no successor notice), ccstatusline (v2.2.3x). The cmem.ai pricing page still matches the file exactly (Pro $30, Heavy $70, CMEM Max $100 with no trial; Cloud Sync $12/mo with a 30-day trial, or $99/yr). The Terse page is unchanged ($4.99/mo after a 30-day trial, macOS/Windows, still no independent review cited).

## New entries

### Claude apps gateway (team spend control on cloud providers)
- was: `[VERIFIED]` **LiteLLM** enforces org-wide hard budgets at the gateway — the right answer for team-level spend control.
- now: `[VERIFIED]` **LiteLLM** enforces org-wide hard budgets at the gateway — the right answer for team-level spend control. Anthropic's docs list it as unaffiliated and not audited for security. `[VERIFIED]` For Bedrock, Google Cloud's Agent Platform or Foundry, Anthropic's own **Claude apps gateway** (built into the `claude` binary, run with `claude gateway`, self-hosted) adds SSO sign-in, per-user cost attribution over OTLP, and daily/weekly/monthly spend caps per organization, group or user.
- note: The gateway went GA on 2026-06-29, so it already existed at the last verification. The file left it out rather than it being new. The reviewer may prefer to treat this as a missed entry rather than a refresh finding.
- argument: It is the first-party answer to the exact team-spend question this section sends to LiteLLM, and Anthropic's costs page now lists both side by side.
- source: https://code.claude.com/docs/en/claude-apps-gateway
- confidence: [VERIFIED]

No usage monitor newer than 2026-10-12 cleared the bar. The candidates I found (phuryn/claude-usage, about 5 days old; the CodeZeno Windows taskbar widget, about 5 weeks old) have no adoption signal yet.

## Could not verify

- **cc-budget** (Usage monitors table, row "claude-token-lens, cc-budget"): searching for "claude-token-lens OR cc-budget Claude Code usage tool github" found no project called cc-budget. Similar-sounding tools turned up instead (bouncei/tokenlens, cc-guard, cc-lens). claude-token-lens does exist on PyPI, but it is a set of prompt-compression and output-trimming hooks with a stats CLI, not really a usage monitor.
- **Claude Code v2.1.277 AGENTS.md fallback**: the claude.com changelog (2026-09-18) confirms it is still in place. Secondary sources disagree on whether cloud providers need v2.1.281 or later and whether the feature is gated behind telemetry/feature flags. I couldn't settle this from a primary source. The file's claim itself still holds.
- **Microsoft licence cancellation `[REPORTED]`**: coverage from May–June 2026 is consistent (Experiences and Devices division, 2026-06-30 deadline, move to GitHub Copilot CLI). I found no reporting after June 30 confirming it actually took effect. The REPORTED tag stays appropriate.
- **support.claude.com Max plan usage article** (11014257): returns 404. The plan claims above were re-sourced to claude.com/pricing instead.
- None of the fetched pages contained instructions aimed at agents.

## No longer relevant

- `[VERIFIED]` **The v2.1.89 release (March 2026) caused widely-reported 3–50× faster rate-limit consumption**…: this is about a CLI version roughly 250 releases old (current is v2.1.337, 2026-12-04). "Check their CLI version" is still sound, but the specific incident probably isn't worth the space anymore.

Sources:
- https://code.claude.com/docs/en/best-practices
- https://code.claude.com/docs/en/costs
- https://claude.com/pricing
- https://code.claude.com/docs/en/claude-apps-gateway
- https://claude.com/changelog/claude-code-reads-agents-md
- https://github.com/ccusage/ccusage
- https://github.com/thedotmack/claude-mem
- https://cmem.ai/pricing
- https://www.terseai.org/claude-code-cost-tracker
- https://github.com/Iamshankhadeep/ccseva
- https://github.com/oraios/serena
- https://github.com/Maciek-roboblog/Claude-Code-Usage-Monitor
- https://github.com/snipeship/ccflare
- https://github.com/sirmalloc/ccstatusline
- https://pypi.org/project/claude-token-lens/
- https://www.windowscentral.com/microsoft/microsoft-cancels-claude-code-licenses-shifting-developers-to-github-copilot-cli-a-move-likely-driven-by-financial-motives
