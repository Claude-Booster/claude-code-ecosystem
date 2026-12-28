---
last_verified: 2026-10-12
volatility: medium
verify_horizon_days: 7
primary_sources:
  - https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
  - https://code.claude.com/docs/en/discover-plugins
---

# Skills and Plugins

Snapshot 2026-10-12.

## Contents
- Why Skills displaced MCP
- Authoring conventions
- Notable skill collections
- Plugin mechanics
- Marketplaces and notable plugins

## Why Skills displaced MCP

`[VERIFIED]` Anthropic launched Agent Skills on 2025-10-16 and published the format as an open standard on 2025-12-18 (hosted at agentskills.io). `[VENDOR]` On 2026-10-22 Anthropic donated the standard, its name and logo, the GitHub organization, and the agentskills.io domain to the Agentic AI Foundation (a Linux Foundation project); David Soria Parra and Mahesh Murag are lead maintainers. By 2026 they are the recommended packaging for repeatable workflows, because of **progressive disclosure**:

1. Name + description only — always in context, ~100 tokens per skill
2. SKILL.md body — loads when the description matches
3. Bundled `references/`, `scripts/`, `assets/` — load on demand; scripts execute without loading

MCP servers pay their full token cost every turn. Skills pay almost nothing until needed. So: **MCP for reaching external systems, Skills for everything else.**

Skills are portable across Claude Code, Codex, Cursor, and other agents — the format is an open standard, not Claude-specific. `[VENDOR]` On 2026-10-22 Anthropic said more than 70 agent platforms, including ChatGPT, Cursor, GitHub Copilot and VS Code, had integrated the standard since December 2025, with about 1 million skills published and nearly 280 million installs.

## Authoring conventions

Community consensus, largely converged:

**Description is a routing rule, not a summary.** It is the only thing always in context and the sole trigger mechanism. Write it to fire at the right moment and not otherwise. Claude under-triggers skills by default, so lean slightly pushy: name the contexts and phrasings explicitly.

**Deterministic work goes in scripts, not prose.** "Be careful to validate X" is advisory. A `validate.py` the skill invokes is enforcement. This is the same principle as hooks-over-CLAUDE.md.

**Keep SKILL.md lean, push detail to reference files.** Under ~500 lines. Past that, add a hierarchy layer with explicit pointers to where the model should go next. Reference files over ~300 lines get their own table of contents.

**One clear job per skill.** Multi-purpose skills trigger unpredictably.

**Concrete worked examples beat abstract rules.** Imperative voice throughout.

**Organize by variant when a skill spans domains** — `references/aws.md`, `references/gcp.md`, etc., so only the relevant one loads.

## Notable skill collections

| Repo | What it is | Signal |
|---|---|---|
| `anthropics/skills` | Official. Skill Creator plus document skills. | `[VERIFIED]` The pre-built PowerPoint/Excel/Word/PDF skills are **not** available in Claude Code; the open-source Claude API skill is bundled with it (Agent Skills overview). Sessions signed in to claude.ai can sync Anthropic's `pdf` and `xlsx` skills from there. |
| `obra/superpowers` | Jesse Vincent's flagship framework — reframes Claude Code as a small dev team: brainstorming, subagent-driven dev, systematic debugging, red/green TDD, skill authoring. MIT. Accepted into Anthropic's marketplace. | `[VERIFIED]` ~337k GitHub stars (337,444 from the GitHub API on 2026-12-14; repo not archived, last push 2026-12-12, MIT). Quote the figure with its date. The official catalog lists Superpowers at `[VENDOR]` 1,009,371 installs (the same figure on 2026-10-12 and 2026-12-14). `[VENDOR]` Its detail page showed the "Anthropic verified" badge on 2026-12-01, 2026-12-02 and 2026-12-14; it was absent on 2026-10-12. |
| `awesome-claude-skills`, `ComposioHQ/awesome-claude-skills` | curated lists | |
| `open-gsd/gsd-core`, `garrytan/gstack` | GSD (moved from the archived `gsd-build/get-shit-done`) and gstack | `[VERIFIED]` `gsd-build/get-shit-done` was archived by its owner on 2026-06-26 and is read-only. Its README ("GSD Has Moved") names **open-gsd/gsd-core** as the active home. That repo is live: created 2026-05-22, last push 2026-12-13, about 12.2k stars (12,241 on 2026-12-14). gstack (`garrytan/gstack`) is live: not archived, last push 2026-12-14, about 144k stars (143,919 on 2026-12-14). |
| Vendor skills | Vercel React best-practices, Supabase, Sentry, Trail of Bits static-analysis, n8n, Hookdeck | Usually the highest signal-to-noise — maintained by people who own the API |

## Plugin mechanics

Plugins bundle skills, commands, subagents, hooks, and MCP servers into one versioned installable unit. `[VERIFIED]` Launched 2025-10-09.

```
/plugin marketplace add owner/repo
/plugin install <name>@<marketplace>
```

Installed to `~/.claude/plugins/`. Toggle on and off without touching project config. Orgs can sync plugin sets from claude.ai.

## Marketplaces and notable plugins

**Official** (`claude-plugins-official`): `[VENDOR]` The web catalog header shows **690 plugins** (claude.com/marketplace/plugins, 2026-12-14; 575 on 2026-12-02, 554 on 2026-12-01 with the "Works with" filter set to Claude and Claude Code, and 342 on 2026-10-12). Treat the number as drifting. Anthropic's docs say most official-marketplace plugins "come from partners and other authors rather than from Anthropic" and that the catalog "changes often, so this page doesn't list it." The plugins the docs name as Anthropic's own are `commit-commands`, `code-review`, `feature-dev`, and the language-server plugins.

**Community marketplaces:** buildwithclaude.com, claudemarketplaces.com, aitmpl.com, Agensi. `[REPORTED]` third-party plugin count reached the thousands by mid-2026.

**Standouts:**

- **Frontend Design** — `[REPORTED]` Anthropic's most-installed plugin. `[VENDOR]` Its catalog detail page showed **1,134,112 installs** on both 2026-10-12 and 2026-12-14, more than every other detail page checked (Superpowers 1,009,371 on both dates; Code Review 438,525 and Context7 417,801 on 2026-10-12), and marks it "Anthropic verified." Install counts appear on each plugin's detail page, not on the /marketplace/plugins grid, and have not moved since 2026-10-12, so they may be a stale snapshot rather than a live counter. Anchors UI output to design tokens and patterns so results don't read as generic. Relevant to anyone complaining that AI-generated interfaces look templated.
- **pr-review-toolkit** — specialized review subagents
- **security-guidance**
- **LSP plugins** (pyright, etc.) — cheap, high-value; give the agent real symbol resolution
- **Langfuse-observability** — a tracing plugin made by Langfuse and listed in the official marketplace. `[VENDOR]` Its detail page showed the "Anthropic verified" badge on 2026-12-02 (absent on 2026-10-12), so the badge does not mean Anthropic made it. `[VENDOR]` 575 installs (unchanged since 2026-10-12). "Official" should mean "in the official marketplace," not "made by Anthropic."

**Caution:** installing plugins re-creates the MCP bloat problem one level up, since plugins can carry MCP servers. Check what a plugin bundles before installing. The `/plugin` details pane lists what it **Will install** (commands, agents, skills, hooks, and MCP and LSP servers). For official-marketplace plugins opened from the **Marketplaces** tab in `/plugin`, it also shows **Every turn** and **When invoked** token estimates. After install, `claude plugin details <name>` reports the plugin's **Always-on** token cost.
