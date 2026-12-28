---
last_verified: 2026-10-12
volatility: medium
verify_horizon_days: 7
primary_sources:
  - https://code.claude.com/docs/en/sub-agents
---

# Orchestration

Snapshot 2026-10-12.

## Contents
- The prior question
- Spec-driven development
- Swarm orchestrators
- Worktree and session managers
- Remote control planes
- The subscription policy change

## The prior question

Before recommending anything here: **does the user need orchestration, or do they need context discipline?**

`[VERIFIED]` Claude Code's built-in plan mode now covers most daily work, and Anthropic's own guidance favors simple control loops over complex multi-agent systems. Several 2025-era frameworks visibly lost ground in 2026 as frontier models absorbed their scaffolding — Agent OS was publicly downsized for exactly this reason `[REPORTED]`.

Orchestration earns its token multiplier only when the task has an obvious fan-out shape *and* verification is automatable. Otherwise it is overhead.

## Spec-driven development

The biggest genuine methodology shift of 2026. All of these converge on specify → plan → execute → verify; they differ in weight.

| Framework | Shape | `[REPORTED]` stars | Fit |
|---|---|---|---|
| **GitHub Spec Kit** | governance layer, `/speckit.*` commands, a "constitution" doc | ~153k | Teams needing auditable process. Criticized as slow in the planning phase. |
| **OpenSpec** | lightweight TypeScript; per-change propose/apply/archive as a continuity layer | ~76k | Fastest-growing. Best fit for brownfield and solo/small-team work. |
| **BMAD-METHOD** | role agents — PO, architect, SM, dev, QA | ~56k | Heavy. Suits users who want simulated team process. |
| **Task Master AI** | PRD → dependency-aware task graph | growth stalled, `[REPORTED]` ~+18% | Cursor-centric. MIT + Commons Clause — check licensing for commercial use. |
| **GSD** (`open-gsd/gsd-core`) | context-engineering and spec-driven phase loop; research, planning and execution run in fresh-context subagents | ~12.1k | `[VERIFIED]` Active (not archived; last push 2026-12-04). MIT; works with Claude Code and other agent CLIs. Continues the archived `gsd-build/get-shit-done`. Source: https://github.com/open-gsd/gsd-core |
| **Agent OS** (Builder Methods) | v3: discovers and documents your coding standards and injects the relevant ones into context; spec shaping runs in Plan Mode | | `[VENDOR]` Free and open source. Suits users who mainly want codified coding standards. |
| **SuperClaude** | configuration framework: slash commands, agent personas and behavioral modes installed into Claude Code (`pipx install superclaude`) | ~24.0k | `[VERIFIED]` Active (not archived; v4.3.1 released 2026-11-27, last push 2026-12-03). MIT. Source: https://github.com/SuperClaude-Org/SuperClaude_Framework |

**Default recommendation:** plan mode first; OpenSpec when features regularly cross many files; Spec Kit when the organization needs the audit trail.

## Swarm orchestrators

**Ruflo** — formerly **Claude Flow**, by Reuven Cohen (rUv). `[DISPUTED]` Renamed in early 2026: some guides say January 2026, while the changelog's first Ruflo-branded release is v3.5.0 (2026-02-27). The trademark motive is only reported; the README gives no reason beyond the name's origin. The npm package and CLI still use the `claude-flow` name. SPARC methodology, hive-mind topology, rewritten toward Rust/WASM. ~83k stars `[REPORTED]`.

`[DISPUTED]` Ruflo claims 84.8% SWE-bench and 75% cost savings; an independent audit found the figure is produced by `simulate_benchmarks.py`, which adds `random.uniform(-0.05, 0.05)` to hardcoded base rates rather than running the suite, and Ruflo does not appear on the official SWE-bench leaderboard. Do not cite the number as a benchmark result; if mentioned at all, mark it as fabricated/synthetic.

**ECC / Everything Claude Code** — agent-harness optimization system spanning skills, instincts, memory, and security across Claude Code, Codex, and Cursor.

Community sentiment tracks Anthropic's guidance here: high star counts, lower real-world retention than the numbers suggest.

## Worktree and session managers

Very active category. All solve the same problem — running N agents on one repo without them colliding — with different surfaces.

| Tool | Surface | Status | Note |
|---|---|---|---|
| **Conductor** | native macOS app (Melty Labs, YC S24) | **acquired by Meta 2026-11-04**; new sign-ups and downloads halted, Conductor Cloud shut down 2026-11-20 | Existing Mac installs get only new models and critical fixes until early 2027, then user data is deleted. Do not recommend for new setups. |
| **Crystal** | open-source desktop (Stravu) | **deprecated Feb 2026**; final release v0.3.5 | Replaced by Nimbalyst, from the same team. Still runs but gets no updates. Do not recommend. |
| **Claude Squad** | terminal (tmux + worktrees) | active | leanest option; no GUI dependency |
| **Nimbalyst** | cross-platform visual workspace + iOS app, MIT | active | |
| **Sculptor** | Imbue | active | each workspace is an isolated git worktree with its own branch, terminal and diff view; free, open source, MIT |
| **Vibe Kanban** | agent-agnostic kanban, Apache-2.0 | `[VERIFIED]` **BloopAI shut down 2026-04-10**; community-maintained since | Flag the maintenance status if recommending |
| Abralo, Superset, Emdash, VibeTree | various | | |

Recommend the lightest option that fits: Claude Squad if they live in the terminal, Nimbalyst if they want a GUI on any platform.

## Remote control planes

`[VERIFIED]` **Check first-party first.** Anthropic's Remote Control, Channels (Telegram/Discord/iMessage), and Dispatch now cover most of what these were built for. See `core-surfaces.md`.

Community options if first-party doesn't fit:

| Tool | Model | Caveat |
|---|---|---|
| **Happy Coder** | free, E2EE, native mobile | |
| **Omnara** | `[VENDOR]` relaunched as an open-source (Apache-2.0), self-hostable managed agent platform, and still actively developed; its site and docs no longer mention a mobile/voice remote for Claude Code | Not a remote control for Claude Code any more — do not recommend for this use. Self-hosting is free; Omnara Cloud has a $0 platform fee, bills models at provider token rates and machines by active time, and credits carry a 5% service fee. The first changelog entry is dated 2026-09-09 and says the relaunch was on September 2. Sources: https://github.com/omnara-ai/omnara, https://www.omnara.com, https://docs.omnara.com/changelog |
| **Terragon** | cloud VM | **Shut down January 2026**; only an unmaintained open-source snapshot (terragon-labs/terragon-oss) remains. Do not recommend. |
| **Grass** | cloud VM, laptop-off operation | |
| **CCGram / CCBot** | Telegram bridges | |
| DIY | Termius + tmux + Tailscale | most private, most setup |

## The subscription policy change

`[REPORTED]` **2026-04-04: Anthropic told subscribers that Claude subscription limits no longer cover third-party harnesses, starting with OpenClaw, with pay-as-you-go extra usage as the alternative** (TechCrunch, quoting Anthropic's email to subscribers). `[DISPUTED]` Anthropic's current support articles do not agree on where such use is billed: the Agent SDK article says third-party app usage "still draw[s] from your subscription limits," while the login article says Anthropic may allow certain third-party tools for subscribers with usage credits enabled but reserves the right to draw that use from usage credits rather than subscription limits. `[VERIFIED]` A restructure announced 2026-05-13 would have moved programmatic use (Agent SDK, `claude -p`, third-party apps) onto a separate monthly credit from 2026-06-15. Anthropic paused it before it took effect, and its support article says this usage "still draw[s] from your subscription limits." Separately, since 2026-10-07 Max ($100/mo), Ultra ($200/mo) and Team ($20 Standard / $100 Premium per seat, pooled, capped at $500/mo) plans include monthly API credits. These apply only with an API key from a linked Claude Console organization, do not cover interactive Claude Code, expire each billing cycle, and are not available on Free, Pro or Enterprise.

This changed what third-party orchestrators cost subscribers in April 2026, but the current terms are disputed (above), so check them before recommending a tool. Consequences:

- When signed in with a subscription, third-party and headless usage (Agent SDK, `claude -p`) currently draws from the plan's regular usage limits; the separate programmatic credit announced for 2026-06-15 was paused
- Some tools listed above may not work on a subscription plan — verify before recommending
- If third-party harness use is billed as extra usage rather than drawn from subscription limits, swarm orchestrators cost pay-as-you-go rates, so confirm the current terms before assuming flat-rate pricing

Always ask which plan the user is on before recommending a third-party framework.
