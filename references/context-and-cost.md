---
last_verified: 2026-11-30
volatility: high
verify_horizon_days: 7
primary_sources:
  - https://code.claude.com/docs/en/best-practices
  - https://support.claude.com
---

# Context and Cost

Snapshot 2026-11-30.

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

`[VERIFIED]` Every retrieval source competes for the same finite window. Layering without disclosure discipline crowds out the actual task. This is the mechanism behind most "Claude got worse partway through" reports.

## CLAUDE.md conventions

`[VERIFIED]` Anthropic's large-codebase guidance:

- Keep it **lean and layered** — root file is pointers and gotchas, not documentation
- `[VERIFIED]` Anthropic's large-codebase guide says to start Claude from the repo root when a task spans packages, and from a subdirectory when work stays in one package. It recommends layering a root `CLAUDE.md` (repo-wide rules) with per-package `CLAUDE.md` files, which load on demand. `claudeMdExcludes` skips other teams' files. `/doctor prompt-audit` (v2.1.283+) flags stale or conflicting instructions.
- Give each task the smallest useful context

`[VERIFIED]` Anthropic's cost docs now say "Aim to keep CLAUDE.md under 200 lines by including only essentials," and recommend moving workflow-specific instructions into skills that load on demand. `[VERIFIED]` Anthropic's docs now recommend `.claude/rules/*.md` with a `paths:` frontmatter glob, which loads only when Claude reads, writes or edits a matching file. `paths` is the only frontmatter field Claude Code reads. Anthropic's memory guide says to "target under 200 lines per CLAUDE.md file" and to move part-of-codebase instructions into path-scoped rules.

`[VERIFIED]` Anthropic's current best-practices page says the opposite for current models: "Claude tends to read a request conservatively and build the smallest thing that satisfies it." It recommends saying `be ambitious` when you want the fuller version. It also lists "Add IMPORTANT or ALL CAPS" and "Describe your architecture and file layout in CLAUDE.md" as old advice to drop. A blanket "simplest possible approach" line should no longer be described as standard mitigation.

**Encode prohibitions explicitly rather than as advisory prose.** "Never modify files in `generated/`" outperforms "be careful with generated files." But remember the ceiling: CLAUDE.md is advisory regardless of phrasing. Anything that genuinely must not happen belongs in a PreToolUse hook — see `gates-and-observability.md`.

## AGENTS.md convergence

`[VERIFIED]` Claude Code v2.1.277+ reads `AGENTS.md` only when there is no `CLAUDE.md`, `.claude/CLAUDE.md` **or `CLAUDE.local.md`** in the working directory or above it. So adding a personal `CLAUDE.local.md` silently stops `AGENTS.md` from loading. Setting **Project instructions** to `claude-md-and-agents-md` loads both. `~/.claude/CLAUDE.md`, the managed `CLAUDE.md` and `.claude/rules/` don't count and keep loading alongside it. `AGENTS.local.md`, `AGENTS.override.md` and `.agents/` are not read.

History worth knowing: this followed a 4,000+ upvote GitHub issue, and the long-standing workaround was `ln -s AGENTS.md CLAUDE.md`. If a user still has that symlink, it's now redundant.

AGENTS.md is governed by the Agentic AI Foundation (Linux Foundation, MIT). Recommend it for any repo where more than one agent tool is in use.

## Memory and retrieval tools

| Tool | What it does | Note |
|---|---|---|
`[VERIFIED]` **claude-mem** (thedotmack/claude-mem). Still active and not archived; the README badge shows **v17.1.1**. The installer asks for a browser sign-in (email magic link). Choosing the claude-mem observer starts a 30-day CMEM Pro trial "on a checkout page that asks for a payment method". When the trial ends, memory "automatically falls back to your Anthropic plan unless you subscribe". The README says "Cloud sync is opt-in". It also says "Default is CMEM Pro, the hosted memory", with the local observer opt-in via `--provider host`. You can skip sign-in with an explicit `--provider` flag or `CLAUDE_MEM_ONLINE_OPTIN=false`. The README still endorses the third-party $CMEM token. Privacy warning, reworded: the hosted observer is the default path, so for a sensitive repo use `--provider host`, and warn that the trial needs a card on file. `[DISPUTED]` CMEM Pro price: $30/mo in the v13.14.0 release note, $20/mo or $199/yr on a third-party listing.
| **Serena** | symbol-level code memory plus persistent project memory across sessions | Also the top MCP pick — see `mcp-servers.md` |
| Smart Connections | semantic layer over an Obsidian vault | For users who keep notes there |

Caution the user: auto-injecting memory is the fastest way to reintroduce the context problem you just solved. Injected memory should be small and high-signal or it is net negative.

## Usage monitors

| Tool | Type | Note |
|---|---|---|
| `[VERIFIED]` The canonical repo is now `github.com/ccusage/ccusage`. The npm package is still `ccusage`, and the license is still "MIT © @ryoppippi". The project is active and the recommendation stands; only the URL changed. | **The default recommendation.** Reads local JSONL — no account, no API key. `[VERIFIED]` The README's "Supported Sources" table now lists **20** tools, including Claude Code, Codex, OpenCode, Amp, Droid, Cline, Goose, GitHub Copilot CLI, Gemini CLI, Antigravity, Grok Build CLI and DeepSeek Harness. The repo is still at `github.com/ccusage/ccusage`, MIT © @ryoppippi, and not archived. `[REPORTED]` The v20 line moved to a Rust core, and Homebrew listed 20.0.50 stable as of 2026-11-12. |
| **Claude-Code-Usage-Monitor** | Python TUI | burn-rate prediction |
| **ccflare** | proxy with web dashboard | `[VERIFIED]` The README calls it "The ultimate CC proxy … A multi-provider native proxy for Anthropic and OpenAI". It sits in the request path rather than reading logs. Not archived. `[REPORTED]` A fork, better-ccflare (tombii), exists. |
| **CCSeva** | macOS menu bar | |
| **ccstatusline** | status-line metrics | in-session visibility |
| **Terse** | commercial (macOS/Windows, trial then $4.99/mo) | `[VENDOR]` Says it pauses or ends the agent process at a spend ceiling before the next call. I found no independent check of this. |
| claude-token-lens, cc-budget | | |

`[VERIFIED]` Built-ins first: `/usage` (session cost, plan limits, and on Pro/Max/Ultra/Team/Enterprise a breakdown by skill, subagent, plugin and MCP server) and `/context`. `/cost` and `/stats` are now aliases for `/usage`, and `/status` shows version, model and account, not spend. `/insights` gives a report on how you work.

`[VERIFIED]` LiteLLM's release pipeline was compromised on **2026-10-21**. `litellm==1.107.0` on PyPI (11:39–13:23 UTC) and the Docker Hub/GHCR tags `v1.107.0`, `latest`, `main-latest` and `main-stable` (until 13:51–14:20 UTC) shipped "compiled malware which steals credentials and loads remote-code execution tools". Anyone who ran it should treat the host as compromised: rebuild it and rotate the provider keys, master/virtual keys, `DATABASE_URL` and the IAM role. The maintainers have since added signed releases (keyless cosign from `v1.111.0-dev.3`) and a private registry. This follows a run of 2026 CVEs (for example CVE-2026-42208 SQLi and CVE-2026-42271 RCE, the latter added to CISA KEV). Anthropic's cost doc still names LiteLLM but adds: "unaffiliated with Anthropic and has not been audited for security." Recommend LiteLLM only with **pinned, signature-verified versions**, and mention Anthropic's own Claude apps gateway as the first-party alternative (see New entries).

## Rate limits and spend

`[VERIFIED]` Since 2026-10-30 the individual plans are Pro (the baseline), **Max** at $100/mo (formerly "Max 5x"; "five times the Pro plan's usage every five hours and every week") and **Ultra** at $200/mo (formerly "Max 20x"; existing subscribers moved over automatically). Ultra gives "10 times the Pro plan's usage every week" and has **no 5-hour session limit once the account is verified**. Unverified accounts keep a temporary 5-hour limit. All plans keep a weekly limit across all models, and there is also a separate weekly limit for Fable. On Team and Enterprise, each seat's allowance still resets on a rolling 5-hour window and a weekly window, is shared with chat and Cowork, and depends on seat tier (Standard or Premium).

`[VERIFIED]` **The v2.1.89 release (March 2026) caused widely-reported 3–50× faster rate-limit consumption**, with some Max 20× users exhausting quota within ~70 minutes of reset. If a user reports sudden limit problems, check their CLI version.

`[VERIFIED]` Anthropic's own cost documentation cites roughly **$13/developer/active-day** and **$150–250/developer/month**, with 90% of users below $30/active-day.

`[REPORTED]` Microsoft cancelled most internal Claude Code licenses in one division effective 2026-06-30 — a signal that at organizational scale the bill becomes a defended line item.

**Efficiency practices, highest leverage first:**

1. Aggressive `/clear` between unrelated tasks
`[DISPUTED]` New sessions now default to **Opus 5.5 at medium effort** on most plans. Anthropic's best-practices page says "the default Opus 5.5 handles most coding well and Sonnet costs less on routine work". Its cost page says "Sonnet handles most coding tasks well and costs less than Opus. Reserve Opus for complex architectural decisions." Both pages agree on Haiku for simple subagents (`model: haiku`). Effort level (`/effort`) is now the main cost lever next to model choice.
3. Prompt caching — watch cache-creation vs cache-read token split
4. Minimize MCP servers. `[VERIFIED]` MCP tool definitions are now deferred by default, so only tool names and server instructions enter context until a tool is used. The per-server context cost is smaller than it was, but still not zero. CLI tools (`gh`, `aws`, `gcloud`) are still more context-efficient, and turning off unused servers through `/mcp` is still the guidance.
5. Scope requests before sending rather than letting the agent explore
6. Headless `claude -p` with `--allowedTools` for batch work
