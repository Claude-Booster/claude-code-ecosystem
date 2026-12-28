---
last_verified: 2026-10-12
volatility: high
verify_horizon_days: 7
primary_sources:
  - https://code.claude.com/docs/en/best-practices
  - https://support.claude.com
---

# Context and Cost

Snapshot 2026-10-12.

## Contents
- The four-layer context stack
- CLAUDE.md conventions
- AGENTS.md convergence
- Memory and retrieval tools
- Usage monitors
- Rate limits and spend

## The four-layer context stack

Clean separation, each layer with one job:

1. **AGENTS.md** — durable repo rules shared across agent tools
2. **Session context** — ephemeral, task-specific
3. **CLAUDE.md** — accumulated project memory, Claude-specific
4. **Skills** — reusable capabilities, loaded on match

`[VERIFIED]` Every retrieval source competes for the same window. Anthropic's large-codebase guide says unrelated instructions and file reads cost tokens and degrade Claude's performance, and its best-practices guide says every CLAUDE.md line takes a little of Claude's attention on every task. With a 1M-token window on most current models and auto-compaction, running out of context is now rare; the cost is paying for, and attending to, context the task doesn't need.

## CLAUDE.md conventions

`[VERIFIED]` Anthropic's large-codebase guidance:

- Keep it **lean and layered** — root file is pointers and gotchas, not documentation
- **Layer CLAUDE.md by directory** in large monorepos: a lean root file for repo-wide rules plus one file per package or subsystem; start Claude in the package for scoped work and at the repo root for cross-package tasks
- Give each task the smallest useful context

`[VERIFIED]` Anthropic's cost docs now say "Aim to keep CLAUDE.md under 200 lines by including only essentials," and recommend moving workflow-specific instructions into skills that load on demand. `[VERIFIED]` Splitting instructions into rule files under `.claude/rules/`, each scoped with a `paths:` glob in frontmatter, is now documented by Anthropic; a path-scoped rule loads only when Claude reads or edits a matching file.

`[VERIFIED]` Anthropic's best-practices guide now says the opposite: Claude tends to read a request conservatively and build the smallest thing that satisfies it, so add "be ambitious" to a prompt when you want edge cases and natural follow-ons handled. Over-building now mostly comes from acting on every review finding; the guide's review prompts end with "skip style".

**Encode prohibitions explicitly rather than as advisory prose.** "Never modify files in `generated/`" outperforms "be careful with generated files." But remember the ceiling: CLAUDE.md is advisory regardless of phrasing. Anything that genuinely must not happen belongs in a PreToolUse hook — see `gates-and-observability.md`.

## AGENTS.md convergence

`[VERIFIED]` **Claude Code v2.1.277 (2026-09-18) added native AGENTS.md fallback** — read when no `CLAUDE.md`, `.claude/CLAUDE.md` or `CLAUDE.local.md` exists in the working directory or above it. The **Project instructions** setting in `/config` can switch to reading both files (`claude-md-and-agents-md`), CLAUDE.md only, or managed-only.

History worth knowing: this followed a 4,000+ upvote GitHub issue, and the long-standing workaround was `ln -s AGENTS.md CLAUDE.md`. If a user still has that symlink, it's now redundant.

AGENTS.md is governed by the Agentic AI Foundation (Linux Foundation, MIT). Recommend it for any repo where more than one agent tool is in use.

## Memory and retrieval tools

| Tool | What it does | Note |
|---|---|---|
| **claude-mem** | auto-captures sessions, compresses, injects into future sessions | `[VERIFIED]` Still active and not archived (v17.x). The installer asks for a browser sign-in and offers a 30-day trial, on a checkout page that asks for a payment method. The README calls cloud sync to cmem.ai opt-in. The README endorses a third-party crypto token ($CMEM). For a privacy-sensitive repo, warn the user that the install flow pushes toward hosted services, and point to the local observer (`--provider host`). `[DISPUTED]` Which plan the installer trial is for: the README ties it to the hosted "CMEM Pro" observer, but cmem.ai's pricing page says hosted-token plans have no trial and only Cloud Sync does. `[VENDOR]` cmem.ai's pricing page lists hosted-token plans Pro $30/mo, Heavy $70/mo and CMEM Max $100/mo, all paid from day one with no trial. Cloud Sync is a separate plan at $12/mo with a 30-day trial, or $99/yr. The page lists no $20/mo or $199/yr option. |
| **Serena** | symbol-level code memory plus persistent project memory across sessions | Also the top MCP pick — see `mcp-servers.md` |
| Smart Connections | semantic layer over an Obsidian vault | For users who keep notes there |

Caution the user: auto-injecting memory is the fastest way to reintroduce the context problem you just solved. Injected memory should be small and high-signal or it is net negative.

## Usage monitors

| Tool | Type | Note |
|---|---|---|
| **ccusage** | free npm CLI (ryoppippi) | **The default recommendation.** Reads local JSONL — no account, no API key. `[VERIFIED]` The canonical repo is now `github.com/ccusage/ccusage`; the npm package is still `ccusage`, and the license is still "MIT © @ryoppippi". `[VERIFIED]` The README's "Supported Sources" table lists 20 tools, including Claude Code, Codex, OpenCode, Amp, Gemini CLI, Copilot CLI, Goose, Grok Build CLI and DeepSeek Harness. |
| **Claude-Code-Usage-Monitor** | Python TUI | burn-rate prediction |
| **ccflare** | web dashboard | |
| **CCSeva** | macOS menu bar (native Swift app; the Electron app is being phased out) | |
| **ccstatusline** | status-line metrics | in-session visibility |
| **Terse** | commercial (macOS/Windows, trial then $4.99/mo) | `[VENDOR]` The vendor says it escalates from a notification to pausing (SIGSTOP) or killing (SIGTERM) the agent process at a burn-rate, token or dollar ceiling before the next API call, and calls its 40-70% prompt-compression figures "reproducible". The only evidence is the vendor's own open-source benchmark harness; no independent review or test was found, and the page itself cites none (https://www.terseai.org/claude-code-cost-tracker). |
| claude-token-lens, cc-budget | | |

Built-ins first: `/usage` (`/cost` and `/stats` are now aliases), `/status`, `/context`. On Pro, Max, Ultra, Team and Enterprise plans, `/usage` also breaks recent usage down by skill, subagent, plugin and MCP server and recommends fixes. Most users asking about spend need `/context` habits, not a new tool.

`[VERIFIED]` For team-level spend caps, Anthropic's cost docs list spend limits in the claude.ai admin console (Teams/Enterprise), workspace spend limits in the Claude Console (API), and, on Bedrock, Google Cloud's Agent Platform and Microsoft Foundry, a self-hosted Claude apps gateway with per-user, per-group or org-default daily, weekly or monthly caps. **LiteLLM** is the LLM gateway the docs name for tracking spend by key, and they note it is unaffiliated with Anthropic and not security-audited.

## Rate limits and spend

`[VERIFIED]` Two overlapping windows: a **5-hour rolling session cap** and a **weekly cap**, shared across Claude Code, Claude.ai chat, and Cowork. Plans are defined by multiplier — Pro baseline, Max ($100, 5× Pro per 5 hours and per week), Ultra ($200, formerly Max 20×, 10× Pro per week) — not by published token counts. Verified Ultra accounts have no 5-hour cap; unverified ones keep a temporary one. Max and Ultra also have a separate weekly Fable limit.

`[VERIFIED]` **The v2.1.89 release (March 2026) caused widely-reported 3–50× faster rate-limit consumption**, with some Max 20× users exhausting quota within ~70 minutes of reset. If a user reports sudden limit problems, check their CLI version.

`[VERIFIED]` Anthropic's own cost documentation cites roughly **$13/developer/active-day** and **$150–250/developer/month**, with 90% of users below $30/active-day.

`[REPORTED]` Microsoft cancelled most internal Claude Code licenses in one division effective 2026-06-30 — a signal that at organizational scale the bill becomes a defended line item.

**Efficiency practices, highest leverage first:**

1. Aggressive `/clear` between unrelated tasks
2. Model routing — Opus (the default) for most coding and multi-step work, Sonnet for lighter well-scoped tasks, `model: haiku` for simple subagent jobs; tune `/effort` before switching models
3. Prompt caching — watch cache-creation vs cache-read token split
4. Minimize MCP servers. `[VERIFIED]` MCP tool definitions are now deferred by default, so only tool names and server instructions enter context until a tool is used. The per-server context cost is smaller than it was, but still not zero. CLI tools (`gh`, `aws`, `gcloud`) are still more context-efficient, and turning off unused servers through `/mcp` is still the guidance.
5. Scope requests before sending rather than letting the agent explore
6. Headless `claude -p` with `--allowedTools` for batch work
