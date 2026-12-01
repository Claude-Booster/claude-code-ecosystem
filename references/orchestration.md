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
| **GSD** | deep execution orchestration | | |
Agent OS shipped **v3** (repositioned Jan 2026): Builder Methods deliberately stripped ~70% of the framework and now defers spec-writing to Plan Mode, keeping a thin standards-injection layer (`/shape-spec`, profiles, mission/roadmap/tech-stack files). It is **actively maintained**, not stagnant or defunct. The "publicly downsized" observation is correct, but "Do not recommend as current" is wrong — it is current, just leaner. (The repositioning predates the 2026-09-22 snapshot, so this is a standing mischaracterization rather than fresh drift, but it is a live-tool-painted-as-dead error and worth correcting.) This also softens the related claim in "The prior question" that lists Agent OS as a casualty of frontier models absorbing scaffolding — the direction is right, the "downsized out of relevance" implication is not.
| **SuperClaude** | | | |

**Default recommendation:** plan mode first; OpenSpec when features regularly cross many files; Spec Kit when the organization needs the audit trail.

## Swarm orchestrators

**Ruflo** — formerly **Claude Flow**, by Reuven Cohen (rUv). `[VERIFIED]` Renamed January 2026 to avoid Anthropic trademark conflict. SPARC methodology, hive-mind topology, rewritten toward Rust/WASM. ~83k stars `[REPORTED]`.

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
| **Sculptor** | Imbue | active | container isolation instead of worktrees — stronger boundary |
| **Vibe Kanban** | agent-agnostic kanban, Apache-2.0 | `[VERIFIED]` **BloopAI shut down 2026-04-10**; community-maintained since | Flag the maintenance status if recommending |
| Abralo, Superset, Emdash, VibeTree | various | | |

Recommend the lightest option that fits: Claude Squad if they live in the terminal, Nimbalyst if they want a GUI on any platform.

## Remote control planes

`[VERIFIED]` **Check first-party first.** Anthropic's Remote Control, Channels (Telegram/Discord/iMessage), and Dispatch now cover most of what these were built for. See `core-surfaces.md`.

Community options if first-party doesn't fit:

| Tool | Model | Caveat |
|---|---|---|
| **Happy Coder** | free, E2EE, native mobile | |
| **Omnara** | YC S25, voice via LiveKit, `[REPORTED]` ~$9–20/mo | relay sees your code — disqualifying for many enterprise contexts |
| **Terragon** | cloud VM | **Shut down January 2026**; only an unmaintained open-source snapshot (terragon-labs/terragon-oss) remains. Do not recommend. |
| **Grass** | cloud VM, laptop-off operation | |
| **CCGram / CCBot** | Telegram bridges | |
| DIY | Termius + tmux + Tailscale | most private, most setup |

## The subscription policy change

`[VERIFIED]` **2026-04-04: Anthropic blocked Pro/Max subscribers from using their subscriptions with most third-party agent frameworks.** `[REPORTED]` From 2026-06-15 this was restructured: programmatic use (Agent SDK, `claude -p` headless, third-party tools) draws from a separate monthly credit equal to the subscription fee, with overflow billed at API rates through extra usage; subscription limits are reserved for interactive use.

This reshaped the orchestration market and is the single most important practical fact in this file. Consequences:

- Third-party and headless usage is capped by a separate programmatic credit equal to the plan fee; heavy orchestration users exceed it quickly and pay API rates through extra usage
- Some tools listed above may not work on a subscription plan — verify before recommending
- The economics of swarm orchestrators changed materially, since they were often justified by flat-rate subscription pricing

Always ask which plan the user is on before recommending a third-party framework.
