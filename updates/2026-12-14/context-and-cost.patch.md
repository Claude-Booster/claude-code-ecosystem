I've finished checking sources and am now writing the patch.

# Patch: context-and-cost.md
verified_against: 2026-12-14
searches_run: 10
verdict: CHANGED

## Changed

### Context-crowding claim vs. current best-practices guidance
- was: `[VERIFIED]` Every retrieval source competes for the same finite window. Layering without disclosure discipline crowds out the actual task. This is the mechanism behind most "Claude got worse partway through" reports.
- now: `[VERIFIED]` Every retrieval source competes for the same window. Anthropic's large-codebase guide says unrelated instructions and file reads cost tokens and degrade Claude's performance, and its best-practices guide says every CLAUDE.md line takes a little of Claude's attention on every task. With a 1M-token window on most current models and auto-compaction, running out of context is now rare; the cost is paying for, and attending to, context the task doesn't need.
- note: The best-practices guide's "What you can stop doing" table now lists "The context window is your main constraint, manage it aggressively" as outdated advice. The "most reports" attribution has no source and is listed under Could not verify.
- source: https://code.claude.com/docs/en/best-practices
- confidence: [VERIFIED]

### Monorepo /init guidance no longer matches the large-codebase doc
- was: **Initialize in subdirectories, not repo root**, for large monorepos — `/init` in the directory you're working in
- now: **Layer CLAUDE.md by directory** in large monorepos: a lean root file for repo-wide rules plus one file per package or subsystem; start Claude in the package for scoped work and at the repo root for cross-package tasks
- note: The current "Set up Claude Code in a monorepo or large codebase" page doesn't tell you to run /init in a subdirectory. It shows a table for choosing where to start: root for tasks that span packages, subdirectory for scoped work. It also recommends per-directory CLAUDE.md files, `claudeMdExcludes`, and path-scoped rules.
- source: https://code.claude.com/docs/en/large-codebases
- confidence: [VERIFIED]

### AGENTS.md fallback condition is narrower and now configurable
- was: `[VERIFIED]` **Claude Code v2.1.277 (2026-09-18) added native AGENTS.md fallback** — read when no CLAUDE.md is present.
- now: `[VERIFIED]` **Claude Code v2.1.277 (2026-09-18) added native AGENTS.md fallback** — read when no `CLAUDE.md`, `.claude/CLAUDE.md` or `CLAUDE.local.md` exists in the working directory or above it. The **Project instructions** setting in `/config` can switch to reading both files (`claude-md-and-agents-md`), CLAUDE.md only, or managed-only.
- note: The docs warn that adding a personal CLAUDE.md.local file (CLAUDE.local.md) turns off AGENTS.md reading under the default setting. The v2.1.277 version is confirmed in the docs. The 2026-09-18 date is not on that page and is kept from the original.
- source: https://code.claude.com/docs/en/memory
- confidence: [VERIFIED]

### LiteLLM framed as "the right answer" for team spend control
- was: `[VERIFIED]` **LiteLLM** enforces org-wide hard budgets at the gateway — the right answer for team-level spend control.
- now: `[VERIFIED]` For team-level spend caps, Anthropic's cost docs list spend limits in the claude.ai admin console (Teams/Enterprise), workspace spend limits in the Claude Console (API), and, on Bedrock, Google Cloud's Agent Platform and Microsoft Foundry, a self-hosted Claude apps gateway with per-user, per-group or org-default daily, weekly or monthly caps. **LiteLLM** is the LLM gateway the docs name for tracking spend by key, and they note it is unaffiliated with Anthropic and not security-audited.
- note: The Claude apps gateway went GA on 2026-06-29, before the last verification, but the file didn't mention it. It is first-party and enforces caps with a 429 response. The "enforces org-wide hard budgets" wording for LiteLLM was dropped because I couldn't re-source it this run (see Could not verify).
- source: https://code.claude.com/docs/en/costs
- confidence: [VERIFIED]

### Model routing reversed: Opus is now the default
- was: Model routing — Haiku for fan-out, Sonnet daily, Opus for genuinely hard reasoning
- now: Model routing — Opus (the default) for most coding and multi-step work, Sonnet for lighter well-scoped tasks, `model: haiku` for simple subagent jobs; tune `/effort` before switching models
- note: The costs page says "Start with Opus for most coding and other complex, multi-step work, and switch to Sonnet… for lighter, well-scoped tasks." Best-practices says new sessions run Opus 5.5 at medium effort and that effort "is the main control for how long Claude thinks."
- source: https://code.claude.com/docs/en/costs
- confidence: [VERIFIED]

## Status changes

### CCSeva moving to a native app
- was: macOS menu bar
- now: macOS menu bar (native Swift app; the Electron app is being phased out)
- note: The repo isn't archived or renamed. Its README says "The Electron app is being phased out" and that new development targets the Swift app.
- source: https://github.com/Iamshankhadeep/ccseva
- confidence: [VERIFIED]

## New entries

none found

No new tool in this category since 2026-10-12 cleared the bar. The search found several small budget-cap tools: cc-guard, budgetclaw, claude-session-budget and Redline. None had dated launches after 2026-10-12 or independent coverage. The first-party Claude apps gateway is folded into the LiteLLM change above rather than added as its own entry.

## Could not verify

- **"Mechanism behind most 'Claude got worse partway through' reports"** (line 31): no primary or independent source attributes most such reports to context crowding. The best-practices guide now says running out of context is rare. The sourced part of the line is kept in Changed above. The attribution should become `[DISPUTED]` if a reviewer wants to keep it.
- **LiteLLM "enforces org-wide hard budgets"**: Anthropic's cost docs only say LiteLLM "tracks spend by key." The LiteLLM budgets docs page (docs.litellm.ai/docs/proxy/users) returned empty when fetched. Separately, there is a run of 2026 LiteLLM CVEs: CVE-2026-42271 RCE, CVE-2026-42208 SQL injection, and auth bypasses fixed in about 1.84.0. All are dated before 2026-10-12. Aggregator entries dated after that (stack.watch: Nov 24 and Dec 6, 2026) give fix versions that conflict with other sources, and I couldn't confirm them against GitHub advisories or NVD. Worth a human check before recommending LiteLLM for a security-sensitive rollout.
- **cc-budget**: no repo or package with this exact name was found. The closest matches are claude-budget/claude-burnrate (PyPI), cc-guard and budgetclaw. It may be dead or renamed. Recommend `[DISPUTED]` or removal.
- **claude-token-lens**: two unrelated packages use this name, a PyPI one (Yaminie-Hsu/claude-token-lens) and an npm one. I couldn't tell which one the file means.
- **claude-mem trial `[DISPUTED]`**: still unresolved. The README now says the claude-mem observer "starts its 30 Day Free Trial on a checkout page that asks for a payment method" and that "Default is CMEM Pro, the hosted memory." cmem.ai/pricing still says "Every hosted-token plan is paid from day one, with no trial," with a 30-day trial only on Cloud Sync monthly ($12/mo, or $99/yr). Pricing figures ($30/$70/$100) are unchanged. The repo isn't archived (version badge 17.4.1). The `[DISPUTED]` tag stays.
- **v2.1.89 rate-limit regression**: still supported by GitHub issue #41788 and contemporaneous coverage (MacRumors, DevClass). There is still no Anthropic statement tying it specifically to v2.1.89. No change since 2026-10-12.
- **Smart Connections**: active, Core v4.7, now split between a free core and paid Pro plugins. A third-party review says the license moved from GPLv3 to source-available in early 2026, but I didn't confirm that from the repo. The file makes no license claim, so nothing changes.
- No fetched page contained instructions aimed at the agent.

## No longer relevant

### v2.1.89 rate-limit history
- was: `[VERIFIED]` **The v2.1.89 release (March 2026) caused widely-reported 3–50× faster rate-limit consumption**, with some Max 20× users exhausting quota within ~70 minutes of reset. If a user reports sudden limit problems, check their CLI version.
- note: Recommend deletion. The incident is nine months old, the related issues are closed, and current builds are around v2.1.34x. Telling users to "check their CLI version" for v2.1.89 is no longer useful. "Max 20×" is also an outdated plan name (now Ultra). For sudden-limit questions, the `/usage` breakdown (attribution plus recommendations) is the better current pointer.
- source: https://code.claude.com/docs/en/costs

---

Re-checked and unchanged against primary sources:
- **Cost figures:** $13 per active day, $150–250 per month, 90% of users under $30.
- **CLAUDE.md 200-line guidance** and `.claude/rules/` `paths:` scoping.
- **"be ambitious" / "skip style":** both still in the best-practices guide.
- **MCP tool definitions** are still deferred by default.
- **`/usage`:** `/cost` and `/stats` are still aliases, and the per-skill, subagent, plugin and MCP breakdown is still available on Pro, Max, Ultra, Team and Enterprise.
- **Plans:** Max is $100 with 5× Pro per 5 hours and per week. Ultra is $200, renamed from Max 20×, with 10× Pro per week. Verified Ultra accounts have no 5-hour cap. Both plans have a separate weekly Fable limit.
- **Microsoft license cancellation:** still `[REPORTED]`.
- **ccusage:** canonical repo is ccusage/ccusage, still MIT © @ryoppippi, still 20 supported sources.
- **Terse:** pricing and claims unchanged, still no independent review.
- **Others:** Claude-Code-Usage-Monitor (v4.0.0), ccflare, ccstatusline and Serena are all active and not archived.

Sources:
- [Best practices](https://code.claude.com/docs/en/best-practices), [Costs](https://code.claude.com/docs/en/costs), [Memory](https://code.claude.com/docs/en/memory), [Commands](https://code.claude.com/docs/en/commands), [Large codebases](https://code.claude.com/docs/en/large-codebases), [Claude apps gateway spend limits](https://code.claude.com/docs/en/claude-apps-gateway-spend-limits)
- [Ultra plan](https://support.claude.com/en/articles/17728952-what-is-the-ultra-plan), [Max plan](https://support.claude.com/en/articles/11049741-what-is-the-max-plan)
- [claude-mem](https://github.com/thedotmack/claude-mem), [cmem.ai pricing](https://cmem.ai/pricing), [ccusage](https://github.com/ccusage/ccusage), [Terse](https://www.terseai.org/claude-code-cost-tracker), [Claude-Code-Usage-Monitor](https://github.com/Maciek-roboblog/Claude-Code-Usage-Monitor), [ccflare](https://github.com/snipeship/ccflare), [CCSeva](https://github.com/Iamshankhadeep/ccseva), [ccstatusline](https://github.com/sirmalloc/ccstatusline)
- [claude-token-lens (PyPI)](https://pypi.org/project/claude-token-lens/), [claude-burnrate](https://pypi.org/project/claude-burnrate), [cc-guard](https://github.com/DocJlm/cc-guard), [budgetclaw](https://pkg.go.dev/github.com/RoninForge/budgetclaw)
- [Serena](https://github.com/oraios/serena), [Smart Connections](https://www.obsidianstats.com/plugins/smart-connections), [Smart Connections review](https://www.promptquorum.com/power-local-llm/smart-connections-review)
- [TechRadar on Microsoft](https://www.techradar.com/pro/microsoft-may-discontinue-claude-code-internally-as-it-looks-to-push-users-towards-github-copilot)
- [GitHub issue #41788](https://github.com/anthropics/claude-code/issues/41788), [DevClass](https://www.devclass.com/ai-ml/2026/04/01/anthropic-admits-claude-code-users-hitting-usage-limits-way-faster-than-expected/5213575), [MacRumors](https://macrumors.com/2026/03/26/claude-code-users-rapid-rate-limit-drain-bug)
- [Claude apps gateway announcement](https://claude.com/blog/introducing-the-claude-apps-gateway), [InfoQ](https://infoq.com/news/2026/07/claude-apps-gateway-aws)
- [LiteLLM CVE-2026-42208](https://docs.litellm.ai/blog/cve-2026-42208-litellm-proxy-sql-injection), [AhnLab CVE-2026-42271](https://asec.ahnlab.com/en/94063/), [stack.watch LiteLLM](https://stack.watch/product/litellm/litellm/)
- [Linux Foundation AAIF](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation)
