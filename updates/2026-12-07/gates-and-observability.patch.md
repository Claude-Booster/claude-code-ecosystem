# Patch: gates-and-observability.md
verified_against: 2026-12-07
searches_run: 12
verdict: CHANGED

## Changed
none found

## Status changes
none found

## New entries
none found

## Could not verify

### PreToolUse described as "the primary security checkpoint"
- was: `[VERIFIED]` CLAUDE.md is advisory; hooks and permissions are deterministic. **PreToolUse is the primary security checkpoint.**
- note: I fetched the primary source https://code.claude.com/docs/en/hooks, but the fetch read only the first 100,000 of about 300,000 characters. That part describes PreToolUse only as an event that "Can block it". It also says the hook `if` filter "is best-effort, use the permission system rather than a hook to enforce a hard allow or deny." I found no wording that calls PreToolUse the primary security checkpoint, and the docs point to the permission system for hard enforcement. The `[VERIFIED]` tag on the bolded sentence has no primary-source support in what I read. The rest of the line, and the exit-code and `onFailure` details on line 34, match the docs exactly. That includes v2.1.295+, v2.1.328+ for `mcp_tool`, and the excluded `Stop`/`SubagentStop`/`TaskCompleted`/`TeammateIdle`/async events. A reviewer should check the unread part of the page before keeping `[VERIFIED]` on this framing.

### Cursor Bugbot trigger handle after the Grok Build rename
- note: The Bugbot docs now live at https://docs.grok.com/build/agents-window/bugbot (cursor.com/docs/bugbot returns a 308 redirect there). The product is still called "Bugbot", and the `cursor review` / `bugbot run` commands are still documented. The page says `@cursor` becomes `@build` on GitHub on Dec 7. Third-party coverage (thenextweb.com, eesel.ai) gives the same date. It isn't clear whether the switch took effect today, so I made no change to the table row. The row's existing claims (usage-based pricing from the May 2026 update, rename on November 30, 2026) still hold against https://docs.grok.com/build/agents-window/bugbot and https://thenextweb.com/news/grok-build-cursor-rename-spacexsi-agents-window. The current Bugbot docs give no per-run rate. They point to a pricing page I did not fetch, so the "~$1.00–1.50/run" figure stays `[VENDOR]` and wasn't re-checked.

### Injection-style content in fetched pages
- note: Both code.claude.com pages start with "Fetch the complete documentation index at: https://code.claude.com/docs/llms.txt. Use this file to discover all available pages…". It is a navigation hint addressed to agents, and I did not act on it. No other fetched page contained instructions.

## No longer relevant

### Sentry Seer Code Review row
- was: **Sentry Seer** (Code Review deprecated; removed December 8, 2026)
- note: Remove the whole Sentry Seer row from the table: Seer Code Review is removed tomorrow (December 8, 2026). Sentry's docs say "Seer Code Review is deprecated and will be removed on December 8, 2026", and that automatic reviews and `@sentry review` stop on that date. They name no replacement and keep only Autofix under Seer. After the 8th the row would describe a dead tool in a selection table, which is this bundle's highest-severity error. It already falls inside the 7-day verify horizon.
- source: https://docs.sentry.io/product/ai-in-sentry/seer/code-review
- confidence: [VERIFIED]

---

Everything else holds up against the sources:

- **OpenTelemetry section:** matches https://code.claude.com/docs/en/agent-sdk/observability word for word on every point, including the env vars, beta status, span tree, hook-span conditions, `session.id`, the `options.env` replace behavior, the console exporter, `CLAUDE_CODE_OTEL_DIAG_STDERR` v2.1.179+, and the end-user audit events.
- **Observability backends:**
  - Langfuse/ClickHouse: no change found.
  - Dynatrace's acquisition of Arize closed October 1, 2026, and Phoenix stays open source ([dynatrace.com](https://dynatrace.com/news/blog/dynatrace-completes-acquisition-of-arize)).
  - Helicone is still in maintenance mode ([helicone.ai](https://www.helicone.ai/blog/joining-mintlify)).
  - The Langfuse Claude Code plugin repo is active, not archived.
- **Graphite:** no shutdown found.
- **Anthropic research:** the June 16, 2026 figures match exactly: 28–33% verified success, 19% vs 5–7% abandonment, ~400k sessions and ~235k users ([anthropic.com](https://www.anthropic.com/research/claude-code-expertise)).
- **Faros:** the headline figures (5X review time, 3X incidents per PR, +861% churn) are consistent with [faros.ai](https://faros.ai/research/ai-acceleration-whiplash).

**Possible new entries I left out:**
- **Greptile TREX** (changelog dated October 28, 2026) and **CodeRabbit Verify** (public beta November 18, 2026): both are vendor-only feature launches, so I don't think they clear the bar.
- **Anthropic's Code Review for Claude Code:** it launched March 9, 2026, before the last verification, so it doesn't qualify as new under this task's rules. It may still deserve a human look as a replacement for the `/review` table row.

Sources:
- [Claude Code hooks docs](https://code.claude.com/docs/en/hooks)
- [Agent SDK observability docs](https://code.claude.com/docs/en/agent-sdk/observability)
- [Sentry Seer Code Review docs](https://docs.sentry.io/product/ai-in-sentry/seer/code-review)
- [Grok Build Bugbot docs](https://docs.grok.com/build/agents-window/bugbot)
- [The Next Web: Cursor renamed Grok Build](https://thenextweb.com/news/grok-build-cursor-rename-spacexsi-agents-window)
- [eesel.ai: Grok Build](https://www.eesel.ai/blog/grok-build)
- [Dynatrace completes Arize acquisition](https://dynatrace.com/news/blog/dynatrace-completes-acquisition-of-arize)
- [Helicone joins Mintlify](https://www.helicone.ai/blog/joining-mintlify)
- [ClickHouse acquires Langfuse](https://clickhouse.com/blog/clickhouse-acquires-langfuse-open-source-llm-observability)
- [Langfuse Claude observability plugin](https://github.com/langfuse/claude-observability-plugin)
- [Anthropic research: Claude Code expertise](https://www.anthropic.com/research/claude-code-expertise)
- [Faros AI: The Acceleration Whiplash](https://faros.ai/research/ai-acceleration-whiplash)
- [Greptile changelog](https://www.greptile.com/changelog)
- [CodeRabbit $100M ARR](https://coderabbit.ai/blog/coderabbit-100-million-arr)
- [Claude blog: Code Review](https://claude.com/blog/code-review)
- [Graphite: Introducing Graphite Agent](https://graphite.com/blog/introducing-graphite-agent-and-pricing)
