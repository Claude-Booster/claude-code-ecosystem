# Patch: context-and-cost.md
verified_against: 2026-11-30
searches_run: 14
verdict: CHANGED

## Changed

### Plan tiers: Max 20× renamed to Ultra, and verified Ultra accounts have no 5-hour cap
- was: `[VERIFIED]` Two overlapping windows: a **5-hour rolling session cap** and a **weekly cap**, shared across Claude Code, Claude.ai chat, and Cowork. Plans are defined by multiplier — Pro baseline, Max 5×, Max 20× — not by published token counts.
- now: `[VERIFIED]` Since 2026-10-30 the individual plans are Pro (the baseline), **Max** at $100/mo (formerly "Max 5x"; "five times the Pro plan's usage every five hours and every week") and **Ultra** at $200/mo (formerly "Max 20x"; existing subscribers moved over automatically). Ultra gives "10 times the Pro plan's usage every week" and has **no 5-hour session limit once the account is verified**. Unverified accounts keep a temporary 5-hour limit. All plans keep a weekly limit across all models, and there is also a separate weekly limit for Fable. On Team and Enterprise, each seat's allowance still resets on a rolling 5-hour window and a weekly window, is shared with chat and Cowork, and depends on seat tier (Standard or Premium).
- source: https://support.claude.com/en/articles/17728952-what-is-the-ultra-plan ; https://support.claude.com/en/articles/11049741-what-is-the-max-plan ; https://support.claude.com/en/articles/9797557-usage-limit-best-practices ; https://code.claude.com/docs/en/costs
- confidence: [VERIFIED]

### `/cost` is now an alias
- was: Built-ins first: `/usage`, `/status`, `/cost`, `/context`. Most users asking about spend need `/context` habits, not a new tool.
- now: `[VERIFIED]` Built-ins first: `/usage` (session cost, plan limits, and on Pro/Max/Ultra/Team/Enterprise a breakdown by skill, subagent, plugin and MCP server) and `/context`. `/cost` and `/stats` are now aliases for `/usage`, and `/status` shows version, model and account, not spend. `/insights` gives a report on how you work.
- source: https://code.claude.com/docs/en/commands ; https://code.claude.com/docs/en/costs
- confidence: [VERIFIED]

### `.claude/rules/` path-scoped rules are now documented by Anthropic
- was: `[REPORTED]` Splitting instructions into rule files under `.claude/rules/`, each scoped to a path glob, is still community practice.
- now: `[VERIFIED]` Anthropic's docs now recommend `.claude/rules/*.md` with a `paths:` frontmatter glob, which loads only when Claude reads, writes or edits a matching file. `paths` is the only frontmatter field Claude Code reads. Anthropic's memory guide says to "target under 200 lines per CLAUDE.md file" and to move part-of-codebase instructions into path-scoped rules.
- source: https://code.claude.com/docs/en/memory ; https://code.claude.com/docs/en/best-practices
- confidence: [VERIFIED]

### The "Claude tends to over-engineer" claim now contradicts Anthropic's guidance
- was: `[VERIFIED]` Anthropic notes Claude tends to over-engineer. Adding an explicit "use the simplest possible approach" line to CLAUDE.md is standard mitigation.
- now: `[VERIFIED]` Anthropic's current best-practices page says the opposite for current models: "Claude tends to read a request conservatively and build the smallest thing that satisfies it." It recommends saying `be ambitious` when you want the fuller version. It also lists "Add IMPORTANT or ALL CAPS" and "Describe your architecture and file layout in CLAUDE.md" as old advice to drop. A blanket "simplest possible approach" line should no longer be described as standard mitigation.
- source: https://code.claude.com/docs/en/best-practices
- confidence: [VERIFIED]

### Monorepo `/init` and start-directory guidance has been refined
- was: **Initialize in subdirectories, not repo root**, for large monorepos — `/init` in the directory you're working in
- now: `[VERIFIED]` Anthropic's large-codebase guide says to start Claude from the repo root when a task spans packages, and from a subdirectory when work stays in one package. It recommends layering a root `CLAUDE.md` (repo-wide rules) with per-package `CLAUDE.md` files, which load on demand. `claudeMdExcludes` skips other teams' files. `/doctor prompt-audit` (v2.1.283+) flags stale or conflicting instructions.
- source: https://code.claude.com/docs/en/large-codebases ; https://code.claude.com/docs/en/memory
- confidence: [VERIFIED]

### AGENTS.md fallback: `CLAUDE.local.md` also suppresses it, and a setting can load both
- was: `[VERIFIED]` **Claude Code v2.1.277 (2026-09-18) added native AGENTS.md fallback** — read when no CLAUDE.md is present.
- now: `[VERIFIED]` Claude Code v2.1.277+ reads `AGENTS.md` only when there is no `CLAUDE.md`, `.claude/CLAUDE.md` **or `CLAUDE.local.md`** in the working directory or above it. So adding a personal `CLAUDE.local.md` silently stops `AGENTS.md` from loading. Setting **Project instructions** to `claude-md-and-agents-md` loads both. `~/.claude/CLAUDE.md`, the managed `CLAUDE.md` and `.claude/rules/` don't count and keep loading alongside it. `AGENTS.local.md`, `AGENTS.override.md` and `.agents/` are not read.
- source: https://code.claude.com/docs/en/memory
- confidence: [VERIFIED]

### Model routing: the default model changed, and two Anthropic pages differ in emphasis
- was: 2. Model routing — Haiku for fan-out, Sonnet daily, Opus for genuinely hard reasoning
- now: `[DISPUTED]` New sessions now default to **Opus 5.5 at medium effort** on most plans. Anthropic's best-practices page says "the default Opus 5.5 handles most coding well and Sonnet costs less on routine work". Its cost page says "Sonnet handles most coding tasks well and costs less than Opus. Reserve Opus for complex architectural decisions." Both pages agree on Haiku for simple subagents (`model: haiku`). Effort level (`/effort`) is now the main cost lever next to model choice.
- source: https://code.claude.com/docs/en/best-practices ; https://code.claude.com/docs/en/costs
- confidence: [DISPUTED]

### claude-mem: version, trial terms and sync defaults
- was: `[VERIFIED]` Still active and not archived (v13.x). The installer now asks for a browser sign-in and offers a 30-day trial of the hosted "CMEM Pro" observer. Cloud sync to cmem.ai is available. The README endorses a third-party crypto token ($CMEM). For a privacy-sensitive repo, warn the user that the default setup may sync session memory to a cloud service, and point to the local observer (`--provider host`).
- now: `[VERIFIED]` **claude-mem** (thedotmack/claude-mem). Still active and not archived; the README badge shows **v17.1.1**. The installer asks for a browser sign-in (email magic link). Choosing the claude-mem observer starts a 30-day CMEM Pro trial "on a checkout page that asks for a payment method". When the trial ends, memory "automatically falls back to your Anthropic plan unless you subscribe". The README says "Cloud sync is opt-in". It also says "Default is CMEM Pro, the hosted memory", with the local observer opt-in via `--provider host`. You can skip sign-in with an explicit `--provider` flag or `CLAUDE_MEM_ONLINE_OPTIN=false`. The README still endorses the third-party $CMEM token. Privacy warning, reworded: the hosted observer is the default path, so for a sensitive repo use `--provider host`, and warn that the trial needs a card on file.
- source: https://github.com/thedotmack/claude-mem ; https://raw.githubusercontent.com/thedotmack/claude-mem/main/README.md
- confidence: [VERIFIED]

### ccusage: supported-source count
- was: `[VERIFIED]` The README's "Supported Sources" table lists 18 tools, including Claude Code, Codex, OpenCode, Amp, Gemini CLI, Copilot CLI and Goose.
- now: `[VERIFIED]` The README's "Supported Sources" table now lists **20** tools, including Claude Code, Codex, OpenCode, Amp, Droid, Cline, Goose, GitHub Copilot CLI, Gemini CLI, Antigravity, Grok Build CLI and DeepSeek Harness. The repo is still at `github.com/ccusage/ccusage`, MIT © @ryoppippi, and not archived. `[REPORTED]` The v20 line moved to a Rust core, and Homebrew listed 20.0.50 stable as of 2026-11-12.
- source: https://github.com/ccusage/ccusage ; https://formulae.brew.sh/formula/ccusage ; https://newreleases.io/project/github/ryoppippi/ccusage/release/v20.0.0
- confidence: [VERIFIED]

### ccflare is a proxy, not just a dashboard
- was: | **ccflare** | web dashboard | |
- now: | **ccflare** | proxy with web dashboard | `[VERIFIED]` The README calls it "The ultimate CC proxy … A multi-provider native proxy for Anthropic and OpenAI". It sits in the request path rather than reading logs. Not archived. `[REPORTED]` A fork, better-ccflare (tombii), exists. |
- source: https://github.com/snipeship/ccflare ; https://project-awesome.org/r/tombii-better-ccflare
- confidence: [VERIFIED]

### Two table rows in the file are malformed
- was: the claude-mem row (line 59) and the ccusage row (line 69) have no tool name in the first column. Verification prose was pasted into the cells, so neither tool is named in the table.
- now: restore `| **claude-mem** | persistent session memory via hooks plus an observer | <note> |` and `| **ccusage** | CLI | <note> |`, and move the `[VERIFIED]` prose into the Note column.
- source: https://github.com/thedotmack/claude-mem ; https://github.com/ccusage/ccusage
- confidence: [VERIFIED]

## Status changes

### LiteLLM: compromised release on 2026-10-21
- was: `[VERIFIED]` **LiteLLM** enforces org-wide hard budgets at the gateway — the right answer for team-level spend control.
- now: `[VERIFIED]` LiteLLM's release pipeline was compromised on **2026-10-21**. `litellm==1.107.0` on PyPI (11:39–13:23 UTC) and the Docker Hub/GHCR tags `v1.107.0`, `latest`, `main-latest` and `main-stable` (until 13:51–14:20 UTC) shipped "compiled malware which steals credentials and loads remote-code execution tools". Anyone who ran it should treat the host as compromised: rebuild it and rotate the provider keys, master/virtual keys, `DATABASE_URL` and the IAM role. The maintainers have since added signed releases (keyless cosign from `v1.111.0-dev.3`) and a private registry. This follows a run of 2026 CVEs (for example CVE-2026-42208 SQLi and CVE-2026-42271 RCE, the latter added to CISA KEV). Anthropic's cost doc still names LiteLLM but adds: "unaffiliated with Anthropic and has not been audited for security." Recommend LiteLLM only with **pinned, signature-verified versions**, and mention Anthropic's own Claude apps gateway as the first-party alternative (see New entries).
- source: https://docs.litellm.ai/blog/security-incident-oct-21-2026 ; https://docs.litellm.ai/blog/tags/security ; https://code.claude.com/docs/en/costs
- confidence: [VERIFIED]

No archived, renamed or acquired tools were found. claude-mem, ccusage, Claude-Code-Usage-Monitor, ccflare, CCSeva and ccstatusline all show active, unarchived repos (checked on GitHub or through release trackers).

## New entries

### First-party spend caps: Claude apps gateway spend limits
- now: `[VERIFIED]` Anthropic's self-hosted **Claude apps gateway** enforces per-developer, per-group and org-default spend caps (daily, weekly or monthly; USD) on Bedrock, Google Cloud Agent Platform and Foundry. Over-cap requests get a `429`. Claude Code warns at 75% and 95% and shows a Spend limit bar in `/usage`. Enforcement fails open by default if Postgres is down; `enforcement.fail_closed_on_error: true` changes that.
- source: https://code.claude.com/docs/en/claude-apps-gateway-spend-limits ; https://code.claude.com/docs/en/costs
- confidence: [VERIFIED]
- why: it is a first-party answer to the "team-level spend control" question that the file currently gives only to LiteLLM, which shipped malware on 2026-10-21. Note: its docs cite gateway versions from v2.1.225, so it may have existed before 2026-10-12 and simply been missing from the file.

### `/usage` recommendations with the `f` fix shortcut
- now: `[VERIFIED]` On subscription plans, `/usage` attributes recent usage to skills, subagents, plugins and MCP servers. It flags any behaviour behind ≥10% of usage, for example "Trim ~/code/api/CLAUDE.md · 49k tokens per request", and has a Loops section for `/loop` tasks. From v2.1.305, pressing `f` applies the fixable recommendations. A `Prompt cache (main)` line (v2.1.251+) shows cache hit share, misses and the likely cause.
- source: https://code.claude.com/docs/en/costs
- confidence: [VERIFIED]
- why: it puts the file's practices #1–#4 (clear, routing, cache split, MCP trimming) into a built-in diagnostic, which supports "built-ins first".

### Headless spend ceiling: `--max-budget-usd`
- now: `[VERIFIED]` For batch work, pair `claude -p` with `--max-turns` and/or `--max-budget-usd`, plus `--allowedTools` and `--permission-mode dontAsk`. `--bare` skips the repo's and home directory's CLAUDE.md, hooks, MCP servers and plugins, which keeps per-run context small.
- source: https://code.claude.com/docs/en/best-practices ; https://code.claude.com/docs/en/costs
- confidence: [VERIFIED]
- why: it is a built-in hard ceiling that covers what the file credits to Terse, a commercial `[VENDOR]` tool I could not even find.

## Could not verify

- **"Most 'Claude got worse partway through' reports" mechanism (line 31, tagged `[VERIFIED]`).** Anthropic still says every always-loaded line "takes a little of Claude's attention on every task". But its best-practices page now lists "The context window is your main constraint, manage it aggressively" as superseded advice: "Most current models have a 1M-token window and compaction happens on its own." I found no primary source for the causal claim that crowding explains *most* degradation reports. Recommend `[DISPUTED]`.
- **CMEM Pro price (already `[DISPUTED]`).** The README gives no price and points to a Pricing page. Third-party sites say $30/mo base after the trial, plus "Heavy" $70/mo and "Max" $100/mo tiers, and one warns that auto-upgrade can move users between tiers (mindstudio.ai, aisotools.com). Another guide says the official page renders prices client-side. No primary source, so keep `[DISPUTED]`: $30/mo (v13.14.0 release note and third-party sites) vs $20/mo or $199/yr (older third-party listing), with unverified $70 and $100 tiers.
- **Terse** (`[VENDOR]`, commercial, $4.99/mo). The search "Terse app Claude Code spend ceiling macOS Windows $4.99" returned nothing under that name. The nearest matches were Peras (€4.99 one-time, macOS) and tokenkarma (session/day/week caps). I can't confirm the product exists, so it may be defunct or renamed. Recommend `[DISPUTED]`, or removal if nobody can find a URL.
- **cc-budget.** No package or repo by this exact name turned up. Similar tools exist (cc-guard, cc-lens, the cco-budget skill). `claude-token-lens` does exist on PyPI ("token monitoring and compression hooks for Claude Code"). Flag cc-budget `[DISPUTED]` pending a URL.
- **Smart Connections.** Secondary sources conflict: one reports a v4.x restructure with a paid Pro tier and a license change from GPLv3 to source-available in early 2026, while the GitHub releases page shows 2.x numbering. Unresolved without the repo or smartconnections.app.
- **Serena.** I found no November 2026 release information. I didn't fetch the oraios/serena repo, so active status is unconfirmed here (it is covered in `mcp-servers.md`).
- No fetched page contained instructions aimed at the agent.

## No longer relevant

- **v2.1.89 rate-limit regression (March 2026).** Delete it. That was over 200 releases ago, and `/usage` attribution now diagnoses sudden consumption directly, so "check their CLI version" for this specific bug no longer earns its space.
- **"ln -s AGENTS.md CLAUDE.md" history.** Cut it to one clause. Native support has shipped (v2.1.277), and the `claude-md-and-agents-md` setting now covers the "want both" case better.

Sources:
- [Max 20x → Ultra rename coverage (The Next Web)](https://thenextweb.com/news/claude-ultra-max-plan-rename-five-hour-limit)
- [Ultra plan help article](https://support.claude.com/en/articles/17728952-what-is-the-ultra-plan)
- [Max plan help article](https://support.claude.com/en/articles/11049741-what-is-the-max-plan)
- [Usage limit best practices](https://support.claude.com/en/articles/9797557-usage-limit-best-practices)
- [Claude Code best practices](https://code.claude.com/docs/en/best-practices)
- [Claude Code costs](https://code.claude.com/docs/en/costs)
- [Claude Code memory](https://code.claude.com/docs/en/memory)
- [Claude Code commands](https://code.claude.com/docs/en/commands)
- [Large codebases guide](https://code.claude.com/docs/en/large-codebases)
- [Claude apps gateway spend limits](https://code.claude.com/docs/en/claude-apps-gateway-spend-limits)
- [LiteLLM Oct 21 2026 incident](https://docs.litellm.ai/blog/security-incident-oct-21-2026)
- [LiteLLM security blog tag](https://docs.litellm.ai/blog/tags/security)
- [claude-mem repo](https://github.com/thedotmack/claude-mem)
- [ccusage repo](https://github.com/ccusage/ccusage)
- [ccusage Homebrew](https://formulae.brew.sh/formula/ccusage)
- [ccusage v20.0.0 release notes](https://newreleases.io/project/github/ryoppippi/ccusage/release/v20.0.0)
- [ccflare repo](https://github.com/snipeship/ccflare)
- [better-ccflare listing](https://project-awesome.org/r/tombii-better-ccflare)
- [CMEM pricing (third-party, mindstudio)](https://www.mindstudio.ai/blog/claude-mem-pricing-plans)
- [Microsoft Claude Code licenses (TechRadar)](https://www.techradar.com/pro/microsoft-may-discontinue-claude-code-internally-as-it-looks-to-push-users-towards-github-copilot)
