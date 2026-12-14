---
last_verified: 2026-10-12
volatility: high
verify_horizon_days: 7
primary_sources:
  - https://code.claude.com/docs/en/overview
---

# Competitive Landscape

Snapshot 2026-10-12. `[VOLATILE]` — this table dates faster than anything else in the bundle.

## Contents
- Status check before recommending
- The field
- 2026 shifts

## Status check before recommending

These entries changed status in 2026. Check this list before naming any tool:

| Tool | Status | Correct reference |
|---|---|---|
| **Roo Code** | `[VERIFIED]` archived May 2026 | successor is Roomote; migration target is Kilo Code |
| **Gemini CLI** | `[VERIFIED]` free/individual access retired 2026-06-18 | enterprise (Code Assist Standard/Enterprise) and paid Gemini API keys only; Antigravity CLI is the successor |
| **Continue** | v2.0 is final | unmaintained; repo is read-only, no further fixes |
| **Claude Flow** | renamed | Ruflo — see `orchestration.md` |

## The field

| Tool | Category | Position relative to Claude Code |
|---|---|---|
| **OpenAI Codex CLI** | terminal agent | The autonomy champion — unattended multi-hour runs. `[VERIFIED]` native Windows support and its own sandbox as of March 2026. `[VERIFIED]` Default GPT-6.2 Sol since CLI 0.171.0 (2026-11-20). Best choice if already on a ChatGPT plan. |
| **Gemini CLI** | terminal agent | Enterprise and paid-API-key only now. 1M context is the differentiator. |
| **Google Antigravity / Jules** | agent platform / async | Antigravity is Gemini CLI's successor; Jules is shutting down: read-only since 2026-11-11, closes 2026-12-31, with its learnings going into Antigravity |
| **Grok Build** (formerly Cursor) | AI IDE | Renamed Grok Build 2026-11-30 after SpaceX's acquisition closed 2026-08-14; IDE features, agent sessions and third-party models carry over. Background agents in cloud VMs, `[REPORTED]` up to 8 parallel jobs. Acquired Graphite. `[REPORTED]` OpenAI dropped its planned cutoff on 2026-12-02: a new agreement with SpaceX keeps OpenAI models (GPT-6 family, including Astra and Sol 6.2) in Grok Build. No term or end date has been published. `[VOLATILE]` |
| **Cline** | OSS IDE extension | Governance and approval workflow focus |
| **Kilo Code** | OSS IDE + CLI | `[REPORTED]` the Cline→Roo→Kilo fork tree's resolution point; acquired by Anaconda (announced 2026-07-15), with existing products and plans unchanged so far. Rebuilt on OpenCode, 500+ models, worktree Agent Manager. `[VENDOR]` 5M+ users; Kilo Desktop GA since 2026-11-17. |
| **OpenCode** | OSS terminal | `[VERIFIED]` ~230k stars (2026-12-01), `[REPORTED]` 75+ providers, multi-session, privacy-first |
| **Amp** | agentic (Amp, Inc.; spun out of Sourcegraph Dec 2025) | Semantic code graph, cross-repo reasoning. Shipped a desktop app Sept 2026. |
| **Factory Droid** | agent | `[VERIFIED]` raised $200M at $5B valuation 2026-09-15 |
| **Augment** | enterprise context | Whole-codebase Context Engine plus Slack and git history. Harness bought select assets (Context Engine, Auggie CLI, Cosmos) on 2026-10-08 and the founding team joined Harness; Augment-branded products are still sold for now. `[VENDOR]` claims #1 on SWE-Bench Pro. Most expensive in the field. |
| **Aider** | OSS terminal | Git-native pair programmer, model-agnostic. Still the cleanest mental model for small changes. |
| **Pi** | terminal | Zechner/Ronacher. Sub-1k-token system prompt, "lazy skills." `[VERIFIED]` ~125k stars (2026-12-01). Interesting as a minimalism argument. |
| **Crush** (Charm), **Forge**, **Goose**, **Devin**, **Zed**, **Warp**, **Kiro** (AWS; replaces Amazon Q Developer, whose IDE plugins lose support 2027-04-30) | various | adjacent niches |

## 2026 shifts

Four things an experienced Claude Code user may not have tracked:

**The terminal became the battleground.** 2025's competition was IDE-shaped; 2026's is CLI-shaped. Claude Code, Codex CLI, and Gemini CLI/Antigravity are the serious entrants.

**Cross-tool standards emerged.** AGENTS.md and Agent Skills now work across vendors. This makes multi-tool setups genuinely practical for the first time and reduces lock-in in both directions — worth mentioning to anyone worried about committing.

**Consolidation and capital.** Factory at $5B, SpaceX buying Cursor (now Grok Build), Harness taking Augment's assets, Anaconda buying Kilo Code, Cursor absorbing Graphite, Google closing Jules, Continue going unmaintained, Bloop shutting down, Roo archiving. The long tail is thinning.

**The fork tree resolved.** Cline → Roo Code → Kilo Code ended with Kilo as the live branch. Anyone still on Roo should be told it's archived.

## How to answer "should I switch?"

Usually: no, and the question is misframed. The differentiators are narrow and most practitioners run two tools rather than switching:

- Need unattended multi-hour autonomy → add Codex CLI
- Need a very large context window → Gemini via paid API key or Code Assist Standard/Enterprise; `[DISPUTED]` Antigravity documents up to 512K tokens for Gemini 4 Neon, while 1M is cited for the Gemini API and for Gemini 4 Hydrogen
- Need cross-repo semantic search → Amp or Augment
- Want IDE-native background agents → Grok Build (formerly Cursor)
- Want fully open-source and provider-agnostic → OpenCode or Kilo
- Want minimal surface area → Aider or Pi

Ask what specifically is failing before recommending a switch. Most "Claude Code isn't working" complaints resolve to context or gate problems covered in the other reference files, and survive a tool change intact.
