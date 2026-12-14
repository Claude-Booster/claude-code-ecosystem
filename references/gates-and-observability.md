---
last_verified: 2026-10-12
volatility: low
verify_horizon_days: 7
primary_sources:
  - https://code.claude.com/docs/en/hooks
  - https://code.claude.com/docs/en/agent-sdk/observability
---

# Gates and Observability

Snapshot 2026-10-12.

## Contents
- Hooks as the enforcement layer
- OpenTelemetry
- AI code review tool selection
- The productivity evidence

## Hooks as the enforcement layer

`[VERIFIED]` CLAUDE.md is advisory; hooks and permissions are deterministic. **PreToolUse is the primary security checkpoint.**

Base layer every serious setup should have, wired to hooks:

- lint
- typecheck
- test
- security scan (Snyk, Semgrep, or CodeQL)

Design notes that hold up in practice:

- **Stdlib-only gate scripts.** A gate that fails because a dependency drifted is worse than no gate.
- **Deterministic exit codes.** Exit 0 proceeds, exit 2 blocks (on events that can block), and any other code, including exit 1, is a non-blocking error that fails open; timeouts also fail open. Setting `"onFailure": "block"` on a `command`, `http` or `mcp_tool` hook makes any failure (an exit code other than 0 or 2, a timeout, failure to start, an HTTP error or invalid output) block the action instead (v2.1.295+; v2.1.328+ for `mcp_tool`). It does not apply to `Stop`, `SubagentStop`, `TaskCompleted`, `TeammateIdle` or async hooks. A policy gate must use exit 2.
- **Gate on the smallest unit that can fail.** PostToolUse per-edit catches problems while the agent still has context to fix them; end-of-session gates catch them after the reasoning is gone.
- **Prohibitions belong here, not in prose.** "Never touch `migrations/`" as a PreToolUse deny is enforcement; the same sentence in CLAUDE.md is a suggestion.

## OpenTelemetry

`[VERIFIED]` Built into the Claude Code CLI. The Agent SDK emits no telemetry of its own. It passes env config through to the CLI child process, and the CLI does the exporting. Metrics, log events and traces go over OTLP to any backend, and each signal has its own switch. Everything is off until `CLAUDE_CODE_ENABLE_TELEMETRY=1` is set. **Traces are beta** and also need `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1`. Span names and attributes "may change between releases." The span tree is `claude_code.interaction` → `llm_request` / `tool` (→ `tool.blocked_on_user`, `tool.execution`) / `hook`. The `claude_code.hook` span is emitted only under detailed beta tracing (`ENABLE_BETA_TRACING_DETAILED=1` plus `BETA_TRACING_ENDPOINT`), and that pair also changes where logs and traces are sent. Subagent spans nest under the parent's `claude_code.tool` span. Spans carry `session.id` by default (omitted if `OTEL_METRICS_INCLUDE_SESSION_ID` is falsy). `prompt.id` is an **event-only** attribute that ties log events to a prompt. It is not on spans or metrics. In traces, the `claude_code.interaction` root span does that job.

`[VERIFIED]` No application code is required, only environment variables, set either in the process environment or per call via `options.env`. In TypeScript, `options.env` *replaces* the inherited environment, so spread `...process.env` into it. Do not use the `console` exporter under the SDK, because stdout is the SDK's message channel. Export errors fail silently unless `CLAUDE_CODE_OTEL_DIAG_STDERR=1` is set (v2.1.179+). This is still the recommended production default.

**Backends in use:** Langfuse (acquired by ClickHouse January 2026, core MIT-licensed, with `ee/` directories under a separate commercial Enterprise License; Langfuse Cloud or self-hosted; OpenTelemetry-based SDK that ingests OTLP traces; Langfuse's own Claude Code plugin, Stop and SessionEnd hooks that convert the session transcript into traces, plus OpenInference `ClaudeAgentSDKInstrumentor`; sources: https://github.com/langfuse/langfuse, https://langfuse.com/integrations/other/claude-code, https://github.com/langfuse/claude-observability-plugin, https://langfuse.com/integrations/frameworks/claude-agent-sdk), LangSmith, Arize Phoenix (OSS OpenInference reference; Dynatrace completed its acquisition of Arize on October 1, 2026, and Arize continues to support Phoenix as open source), OpenObserve, Future AGI. Helicone went into maintenance mode after Mintlify acquired it on March 3, 2026. `[VENDOR]` Experiential Labs then acquired it in December 2026 and says it will maintain the platform for existing customers while moving it onto Experiential's own infrastructure, so it is still not a choice for new setups.

`[VERIFIED]` Attach end-user identity as `OTEL_RESOURCE_ATTRIBUTES` (e.g. `enduser.id=…,tenant.id=…`, percent-encoded) on each `query()` call. The built-in identity attributes identify the *credential*, not the end user. With end-user identity attached, `tool_decision`, `tool_result`, `mcp_server_connection` and `permission_mode_changed` events become a per-user audit trail you can send to a SIEM. This is the usual prerequisite for chargeback.

**Threshold:** turn this on past ~5 engineers, or immediately if there's any chargeback or compliance requirement.

## AI code review tool selection

Read the benchmark caveat before using these numbers: **most are vendor-run.**

`[VENDOR]` Greptile's own July 2025 benchmark (50 real-world PRs, 5 repos): Greptile caught **82%** of bugs, Cursor Bugbot 58%, Copilot 54%, CodeRabbit 44%, Graphite 6%. The same benchmark logged ~11 false positives per run for Greptile vs ~2 for CodeRabbit.

`[DISPUTED]` The Signal65 "Evaluating AI Code Review Tools" study (March 2026) is heavily CodeRabbit-branded/-promoted (the widely circulated infographic is published as "CodeRabbit — Evaluating AI Code Review Tools") with no independent-sponsorship disclosure. It reports **95.95%** precision for Cursor Bugbot and **95.88%** for CodeRabbit, a 0.07-point gap, and its own conclusion names CodeRabbit the overall winner.

Both can be true — they measure recall and precision respectively. Translate for the user rather than quoting either as "best":

| Tool | Strength | Trade-off | Fit |
|---|---|---|---|
| **CodeRabbit** | broadest coverage, lowest noise, most adopted; GitHub/GitLab/Bitbucket/Azure DevOps | middling depth | small teams wanting one tool |
| **Greptile** | deepest bug-catching via full-codebase indexing | accept more false positives | growth-stage teams that can absorb noise |
| **Cursor Bugbot** | highest precision, leanest | Grok Build-native (Cursor was renamed Grok Build on November 30, 2026); `[VENDOR]` Usage-based pricing (~$1.00–1.50/run per the vendor's help center) was **announced May 11, 2026**, with existing customers migrating at their next renewal **on/after June 8, 2026**; no independent reproduction of the per-run cost. A June 2026 update also made Bugbot ~22% cheaper per run and added a `/review` command and effort levels. | teams already on Grok Build (formerly Cursor) |
| **Sentry Seer** (Code Review removed December 8, 2026; Seer now offers only Autofix and Seer Agent, not PR review) | strongest on high/critical severity | narrow | production-incident focus |
| Claude `/code-review` (`/review` is an alias), managed Code Review for Team and Enterprise on GitHub, Claude in your own CI via GitHub Actions | in-loop, no extra vendor | not a substitute for a dedicated reviewer | everyone, as a first pass |

`[VERIFIED]` **Cursor agreed to acquire Graphite**, announced **December 19, 2025** (cash + equity, undisclosed terms). Graphite continues as an independent product with the same team. SpaceX closed its acquisition of Cursor on August 14, 2026, and renamed Cursor to **Grok Build** on November 30, 2026, so Graphite now sits under SpaceX. Graphite retired the "Diamond" name in October 2025 and merged its AI reviewer into **Graphite Agent**. No 2026 report of Graphite or Graphite Agent shutting down was found.

`[REPORTED]` Consensus growth-stage setup: Greptile plus a bug-focused tool. Small teams: CodeRabbit alone.

**Deterministic gates remain the non-negotiable base layer regardless.** An AI reviewer is a second opinion, not a replacement for tests that pass or fail.

## The productivity evidence

Cite this when a user is scaling agent usage without scaling review.

`[VERIFIED]` Anthropic's June 2026 research, **"Agentic coding and persistent returns to expertise"** (published June 16, 2026) — ~400,000 sessions across 235,000 users, Oct 2025–Apr 2026.

- A session rated intermediate or above reaches **verified success only 28–33% of the time**
- **Novices abandon 19% of sessions** versus 5–7% for everyone else

The delta is scaffolding and expertise, not prompt quality. This is the strongest available argument for the gate-and-context discipline in this reference.

`[REPORTED]` Faros AI, "The Acceleration Whiplash" — telemetry from ~22,000 developers across 4,000+ teams:

| Metric | Change |
|---|---|
| Median time in PR review | +441.5% |
| Incidents per PR | +242.7% |
| Bugs per developer | +54% |
| Code churn | +861% |
| PRs merged with no review at all | +31.3% |

Read this as: agentic speed shifts cost downstream onto review and incidents unless gate discipline keeps pace. **Rising incidents mean tighten gates, not loosen them** — the opposite of the intuitive response.

## Common anti-patterns

Named by the community, in rough order of frequency:

1. **Context rot** — the primary failure mode; degraded quality as the window fills
2. Over-stuffed CLAUDE.md
3. MCP server bloat
4. Unreviewed diffs
5. Runaway token spend from subagent fan-out and autocompact cascades
6. Approval fatigue — broad permissions plus reflexive click-through defeats the permission model entirely
7. "Vibe coding" anything beyond a throwaway MVP
