I found three things to update and no dead tools. The patch is below; I didn't modify any repo files.

# Patch: context-and-cost.md
verified_against: 2026-12-07
searches_run: 9
verdict: CHANGED

## Changed

### AGENTS.md is a fallback, not loaded alongside CLAUDE.md
- was: `[VERIFIED]` **Claude Code v2.1.277 (2026-09-18) added native AGENTS.md fallback** — read when no CLAUDE.md is present.
- now: `[VERIFIED]` **Claude Code v2.1.277 (2026-09-18) added native AGENTS.md fallback** — read when no CLAUDE.md is present. `[VERIFIED]` By default, a `CLAUDE.md`, `.claude/CLAUDE.md` or `CLAUDE.local.md` in the working directory or any directory above it stops Claude from reading AGENTS.md. To load both, set **Project instructions** in `/config` to `claude-md-and-agents-md`, or import AGENTS.md from CLAUDE.md with `@AGENTS.md`.
- note: This affects the "four-layer context stack" section. That section lists AGENTS.md and CLAUDE.md as layers that load together, but by default they don't. Adding a personal `CLAUDE.local.md` also turns off AGENTS.md loading. The memory docs also say AGENTS.md support can be missing in some sessions: versions before v2.1.277, when the built-in plugin is disabled, and sometimes the first session after an upgrade.
- source: https://code.claude.com/docs/en/memory
- confidence: [VERIFIED]

## Status changes
none found

All of these were checked and are live and not archived: claude-mem (README shows v17.2.4), ccusage (still `ccusage/ccusage`, still MIT © @ryoppippi, still 20 supported sources), Claude-Code-Usage-Monitor (v4.0.0), ccflare, CCSeva, ccstatusline (v2.2.34), Serena, Smart Connections and Terse (pricing and claims unchanged). CCSeva's README now calls its Electron app "legacy and being phased out in favor of this native Swift app". It is still a macOS menu bar app, so the table row is still correct.

## New entries

### /doctor prompt-audit for instruction files
- was: `[VERIFIED]` Anthropic's cost docs now say "Aim to keep CLAUDE.md under 200 lines by including only essentials," and recommend moving workflow-specific instructions into skills that load on demand. `[VERIFIED]` Splitting instructions into rule files under `.claude/rules/`, each scoped with a `paths:` glob in frontmatter, is now documented by Anthropic; a path-scoped rule loads only when Claude reads or edits a matching file.
- now: `[VERIFIED]` Anthropic's cost docs now say "Aim to keep CLAUDE.md under 200 lines by including only essentials," and recommend moving workflow-specific instructions into skills that load on demand. `[VERIFIED]` Splitting instructions into rule files under `.claude/rules/`, each scoped with a `paths:` glob in frontmatter, is now documented by Anthropic; a path-scoped rule loads only when Claude reads or edits a matching file. `[VERIFIED]` `/doctor prompt-audit` (v2.1.283+) checks CLAUDE.md, CLAUDE.local.md, AGENTS.md, rules and skills for instructions written for older models, references to missing files and contradictions between files, and proposes edits without applying them.
- source: https://code.claude.com/docs/en/memory
- confidence: [VERIFIED]
- why it belongs: It is Anthropic's own tool for the lean-CLAUDE.md rule in this section. The best-practices page and the memory docs both recommend it.

### /usage fix shortcut
- was: Built-ins first: `/usage` (`/cost` and `/stats` are now aliases), `/status`, `/context`. On Pro, Max, Ultra, Team and Enterprise plans, `/usage` also breaks recent usage down by skill, subagent, plugin and MCP server and recommends fixes. Most users asking about spend need `/context` habits, not a new tool.
- now: Built-ins first: `/usage` (`/cost` and `/stats` are now aliases), `/status`, `/context`. On Pro, Max, Ultra, Team and Enterprise plans, `/usage` also breaks recent usage down by skill, subagent, plugin and MCP server and recommends fixes; on v2.1.305+, pressing `f` runs the `/effort` recommendations and has Claude propose the rest, showing each change before making it. Most users asking about spend need `/context` habits, not a new tool.
- source: https://code.claude.com/docs/en/costs
- confidence: [VERIFIED]
- why it belongs: It turns the built-in recommendations this line already describes into changes Claude applies. That supports the file's "built-ins first" advice.

## Could not verify

- **cc-budget** (Usage monitors table, last row): A search for `"claude-token-lens" OR "cc-budget"` found claude-token-lens (PyPI `claude-token-lens`, source github.com/Yaminie-Hsu/claude-token-lens) but no project named cc-budget. The closest matches were cc-guard (github.com/DocJlm/cc-guard) and claude-code-tokenbudget (github.com/outbit/claude-code-tokenbudget). Unless someone can give the URL, mark cc-budget `[DISPUTED]` or remove it.
- **Line 31: "This is the mechanism behind most 'Claude got worse partway through' reports"**: No current Anthropic source supports this. The best-practices page (https://code.claude.com/docs/en/best-practices) now lists "The context window is your main constraint, manage it aggressively" as outdated advice. It says most current models have a 1M-token window with automatic compaction, so running out is rare, and the remaining reasons to `/clear` are answer quality and cost. The "competes for the same finite window" part is still true. The claim about the cause of most such reports should become `[DISPUTED]`.
- **Line 83: "shared across Claude Code, Claude.ai chat, and Cowork"**: The help-center articles fetched — "What is the Max plan?" (dated 2026-10-30), "What is the Ultra plan?" and "Usage limit best practices" (dated 2026-10-30) — don't say whether individual Pro, Max and Ultra plans share limits across these products. The costs doc says so only for Team and Enterprise seats. The multipliers, prices, the "formerly Max 20×" rename, Ultra's lack of a 5-hour cap for verified accounts and the separate weekly Fable limit all match Anthropic's pages. Searches turned up a free one-time usage reset for Pro, Max, Ultra and Team, open until 2026-12-10, after Fable 5.2 launched on 2026-11-09. This came only from secondary blogs, and it expires in days, so it isn't included.
- **Line 85, v2.1.89 rate-limit drain**: The issue is still widely reported (github.com/anthropics/claude-code/issues/41788, still open). Anthropic never published a root cause specific to v2.1.89; its public explanation pointed to peak-hour caps and growing context. The `[VERIFIED]` tag fits "widely-reported" but not a confirmed cause, so a reviewer may want `[REPORTED]`.
- **Line 89, Microsoft licences**: Reporting from May and June 2026 is consistent, mostly traced back to The Verge, and covers the Experiences + Devices division with a 2026-06-30 deadline. No report after the deadline confirms it happened. `[REPORTED]` is still the right tag.
- **claude-mem `--provider host`**: In the current README, "Local observer is opt-in: --provider host." appears next to the Grok Bot integration. Separately, it says "Prefer to skip the sign-in? Pass an explicit --provider flag…". It isn't clear whether `--provider host` is the general local option for Claude Code users. The existing `[DISPUTED]` about the trial still holds: the README's observer trial asks for a payment method, while cmem.ai/pricing lists the only trial as monthly Cloud Sync, with no card required, and no trial on hosted-token plans.
- **Serena** (owned by mcp-servers.md): The README now says Serena v2 has been released with "the new REPL-based agent interface". It also warns against installing through MCP or plugin marketplaces because those listings have outdated install commands. Whether it is still primarily an MCP server should be checked in mcp-servers.md.
- **Untrusted content**: The claude-mem README contains setup commands addressed to AI agents. I ignored them and acted on none.

## No longer relevant
none
