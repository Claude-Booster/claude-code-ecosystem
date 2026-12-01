# Patch: context-and-cost.md
verified_against: 2026-12-01
searches_run: 13
verdict: CHANGED

## Changed

### Path-scoped rules are now documented by Anthropic
- was: `[VERIFIED]` Anthropic's cost docs now say "Aim to keep CLAUDE.md under 200 lines by including only essentials," and recommend moving workflow-specific instructions into skills that load on demand. `[REPORTED]` Splitting instructions into rule files under `.claude/rules/`, each scoped to a path glob, is still community practice.
- now: `[VERIFIED]` Anthropic's cost docs now say "Aim to keep CLAUDE.md under 200 lines by including only essentials," and recommend moving workflow-specific instructions into skills that load on demand. `[VERIFIED]` Splitting instructions into rule files under `.claude/rules/`, each scoped with a `paths:` glob in frontmatter, is now documented by Anthropic; a path-scoped rule loads only when Claude reads or edits a matching file.
- note: The memory docs and the best-practices page both document `.claude/rules/` with `paths:` frontmatter. Because this is now a first-party docs page, the tag moves from REPORTED to VERIFIED. The 200-line guidance is still on the costs page and is repeated in the memory docs ("target under 200 lines per CLAUDE.md file").
- source: https://code.claude.com/docs/en/memory
- confidence: [VERIFIED]

### Over-engineering guidance has reversed
- was: `[VERIFIED]` Anthropic notes Claude tends to over-engineer. Adding an explicit "use the simplest possible approach" line to CLAUDE.md is standard mitigation.
- now: `[VERIFIED]` Anthropic's best-practices guide now says the opposite: Claude tends to read a request conservatively and build the smallest thing that satisfies it, so add "be ambitious" to a prompt when you want edge cases and natural follow-ons handled. Over-building now mostly comes from acting on every review finding; the guide's review prompts end with "skip style".
- note: The current best-practices page says: "Claude tends to read a request conservatively and build the smallest thing that satisfies it." It also warns that fixing every reviewer finding leads to "extra abstraction layers and tests for cases that can't happen." Nothing on the current page supports a "use the simplest possible approach" line in CLAUDE.md.
- source: https://code.claude.com/docs/en/best-practices
- confidence: [VERIFIED]

### claude-mem: major version, cloud sync wording, price evidence
- was: `[VERIFIED]` Still active and not archived (v13.x). The installer now asks for a browser sign-in and offers a 30-day trial of the hosted "CMEM Pro" observer. Cloud sync to cmem.ai is available. The README endorses a third-party crypto token ($CMEM). For a privacy-sensitive repo, warn the user that the default setup may sync session memory to a cloud service, and point to the local observer (`--provider host`). `[DISPUTED]` CMEM Pro price: $30/mo in the v13.14.0 release note, $20/mo or $199/yr on a third-party listing.
- now: `[VERIFIED]` Still active and not archived (v17.x). The installer asks for a browser sign-in and offers a 30-day trial of the hosted "CMEM Pro" observer, on a checkout page that asks for a payment method. The README calls cloud sync to cmem.ai opt-in. The README endorses a third-party crypto token ($CMEM). For a privacy-sensitive repo, warn the user that the install flow pushes toward hosted services, and point to the local observer (`--provider host`) or to skipping sign-in with `CLAUDE_MEM_ONLINE_OPTIN=false`. `[DISPUTED]` CMEM Pro price: $30/mo in the v13.14.0 release note (v17.0.2 notes also cite a "$30/month hosted plan"), $20/mo or $199/yr on a third-party listing.
- note: The releases page shows v17.0.1 to v17.1.2 published 26–30 Nov. The current README says "Cloud sync is opt-in." I could not tell whether sync was already opt-in when the file was last verified, so this may be a wording fix rather than a product change. Also, this row is malformed in the file: it has no leading `|` and no tool-name cell (it should name claude-mem). A human should repair the table row.
- source: https://github.com/thedotmack/claude-mem
- confidence: [VERIFIED]

### ccusage supported-source count
- was: **The default recommendation.** Reads local JSONL — no account, no API key. `[VERIFIED]` The README's "Supported Sources" table lists 18 tools, including Claude Code, Codex, OpenCode, Amp, Gemini CLI, Copilot CLI and Goose.
- now: **The default recommendation.** Reads local JSONL — no account, no API key. `[VERIFIED]` The README's "Supported Sources" table lists 20 tools, including Claude Code, Codex, OpenCode, Amp, Gemini CLI, Copilot CLI, Goose, Grok Build CLI and DeepSeek Harness.
- note: The repo is still not archived, and the license line is still "MIT © @ryoppippi". The first cell of this row also has the same problem as the claude-mem row: it holds a claim instead of the tool name.
- source: https://github.com/ccusage/ccusage
- confidence: [VERIFIED]

### `/cost` is now an alias of `/usage`
- was: Built-ins first: `/usage`, `/status`, `/cost`, `/context`. Most users asking about spend need `/context` habits, not a new tool.
- now: Built-ins first: `/usage` (`/cost` and `/stats` are now aliases), `/status`, `/context`. On Pro, Max, Ultra, Team and Enterprise plans, `/usage` also breaks recent usage down by skill, subagent, plugin and MCP server and recommends fixes. Most users asking about spend need `/context` habits, not a new tool.
- source: https://code.claude.com/docs/en/commands
- confidence: [VERIFIED]

### Max 20× renamed to Ultra; Ultra drops the 5-hour cap
- was: `[VERIFIED]` Two overlapping windows: a **5-hour rolling session cap** and a **weekly cap**, shared across Claude Code, Claude.ai chat, and Cowork. Plans are defined by multiplier — Pro baseline, Max 5×, Max 20× — not by published token counts.
- now: `[VERIFIED]` Two overlapping windows: a **5-hour rolling session cap** and a **weekly cap**, shared across Claude Code, Claude.ai chat, and Cowork. Plans are defined by multiplier — Pro baseline, Max ($100, 5× Pro per 5 hours and per week), Ultra ($200, formerly Max 20×, 10× Pro per week) — not by published token counts. Verified Ultra accounts have no 5-hour cap; unverified ones keep a temporary one. Max and Ultra also have a separate weekly Fable limit.
- note: The pricing page and the support article agree. Some users read the rename as a cut, but the numbers don't conflict. Per secondary reporting (vanja.io, quoting Anthropic's subscriptions product lead), "20×" always referred to the 5-hour window and the weekly limit was already 10× Pro. Secondary sources (The Next Web) date the rename to 2026-10-30. "Max 20×" on line 85 is still correct as historical context.
- source: https://support.claude.com/en/articles/17728952-what-is-the-ultra-plan
- confidence: [VERIFIED]

## Status changes
none found

## New entries

### `/usage` plan breakdown with a one-key fix
- was: none (insert after the "Built-ins first" line in Usage monitors)
- now: `[VERIFIED]` On subscription plans, `/usage` attributes recent usage to skills, subagents, plugins, MCP servers and `/loop` tasks, and lists recommendations (for example, trimming an oversized CLAUDE.md) for any behavior behind 10% or more of usage. Pressing `f` applies the ones it can (v2.1.305+). Try this before installing a third-party monitor.
- source: https://code.claude.com/docs/en/costs
- confidence: [VERIFIED]
- why include: This built-in covers the same per-source attribution the third-party monitors in this section offer. The `f` fix needs v2.1.305, which is later than v2.1.277 (2026-09-18), so at least that part shipped after the last verification. I could not date the attribution view itself.

## Could not verify

- **Terse** (`[VENDOR]`, spend-ceiling claim, $4.99/mo): two searches, one specific to name, platform and price, found nothing about this product. The only $4.99 hit was an unrelated macOS app (TokenBar). I couldn't find the product's own page, so I can't confirm it still exists or what it costs. Recommend `[DISPUTED]` until someone checks the vendor page directly.
- **"Initialize in subdirectories, not repo root, for large monorepos — `/init` in the directory you're working in"**: the current large-codebases guide doesn't say this. It offers a choice: start from the repo root when tasks span packages, or from a subdirectory when work is scoped to one. It recommends a lean root CLAUDE.md plus per-directory CLAUDE.md files. It doesn't say to avoid running `/init` at the root. (https://code.claude.com/docs/en/large-codebases)
- **Microsoft license cancellation** (`[REPORTED]`): all coverage (TechRadar, Windows Central, The Decoder, and others) predates the 2026-06-30 deadline. I found no follow-up confirming it was carried out. The current wording ("cancelled … effective 2026-06-30") still matches the reports.
- **ccflare**: the snipeship/ccflare repo shows no archive notice and no releases, and its last-commit date wasn't visible. Aggregators call the fork tombii/better-ccflare the actively maintained one. I couldn't confirm upstream is dormant.
- **CCSeva**: the repo shows no archive notice, but the page showed no commit or release dates, so I couldn't judge whether it's maintained.
- **Ultra rename date (2026-10-30)**: only secondary outlets give the date. The support article states the rename but not when it happened.
- **Smart Connections**: a secondary review says the license changed from GPLv3 to source-available in early 2026. I found no primary source, and the file doesn't make a license claim, so I changed nothing.
- **Untrusted content**: the claude-mem GitHub README contains instructions addressed to AI agents (to run its installer). I ignored them.

## No longer relevant

- `[VERIFIED]` **The v2.1.89 release (March 2026) caused widely-reported 3–50× faster rate-limit consumption**, with some Max 20× users exhausting quota within ~70 minutes of reset. If a user reports sudden limit problems, check their CLI version. — Recommend deletion. The incident is eight months old, the CLI is now past v2.1.300, and `/usage` attribution is now the documented first step for sudden limit problems.

Sources:
- https://code.claude.com/docs/en/best-practices
- https://code.claude.com/docs/en/costs
- https://code.claude.com/docs/en/memory
- https://code.claude.com/docs/en/commands
- https://code.claude.com/docs/en/large-codebases
- https://support.claude.com/en/articles/17728952-what-is-the-ultra-plan
- https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work
- https://claude.com/pricing
- https://thenextweb.com/news/claude-ultra-max-plan-rename-five-hour-limit
- https://vanja.io/claude-ultra/
- https://github.com/thedotmack/claude-mem
- https://github.com/thedotmack/claude-mem/releases
- https://github.com/ccusage/ccusage
- https://github.com/snipeship/ccflare
- https://project-awesome.org/r/tombii-better-ccflare
- https://github.com/Iamshankhadeep/ccseva
- https://www.techradar.com/pro/microsoft-may-discontinue-claude-code-internally-as-it-looks-to-push-users-towards-github-copilot
- https://www.promptquorum.com/power-local-llm/smart-connections-review
