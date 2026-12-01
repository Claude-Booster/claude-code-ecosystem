# Patch: gates-and-observability.md
verified_against: 2026-12-01
searches_run: 17
verdict: CHANGED

## Changed

### Hook exit codes are three-way, not binary
- was: **Deterministic exit codes.** The hook contract is binary; ambiguity defeats the purpose.
- now: **Deterministic exit codes.** Exit 0 proceeds, exit 2 blocks (on events that can block), and any other code, including exit 1, is a non-blocking error that fails open; timeouts also fail open unless the hook sets `"onFailure": "block"` (v2.1.295+). A policy gate must use exit 2.
- note: The hooks doc says outright: "Exit code 1 without valid JSON output is a non-blocking error... If your hook is meant to enforce a policy, use `exit 2`." It also says a stalled hook does not block by default ("don't count on a stalled hook to act as a gate"). The old line suggested any non-zero exit blocks, which is a real fail-open trap.
- source: https://code.claude.com/docs/en/hooks
- confidence: [VERIFIED]

### The hook span needs detailed beta tracing
- was: `[VERIFIED]` Built into the Claude Code CLI. The Agent SDK emits no telemetry of its own. It passes env config through to the CLI child process, and the CLI does the exporting. Metrics, log events and traces go over OTLP to any backend, and each signal has its own switch. Everything is off until `CLAUDE_CODE_ENABLE_TELEMETRY=1` is set. **Traces are beta** and also need `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1`. Span names and attributes "may change between releases." The span tree is `claude_code.interaction` → `llm_request` / `tool` (→ `tool.blocked_on_user`, `tool.execution`) / `hook`. Subagent spans nest under the parent's `claude_code.tool` span. Spans carry `session.id` by default. `prompt.id` is an **event-only** attribute that ties log events to a prompt. It is not on spans or metrics. In traces, the `claude_code.interaction` root span does that job.
- now: `[VERIFIED]` Built into the Claude Code CLI. The Agent SDK emits no telemetry of its own. It passes env config through to the CLI child process, and the CLI does the exporting. Metrics, log events and traces go over OTLP to any backend, and each signal has its own switch. Everything is off until `CLAUDE_CODE_ENABLE_TELEMETRY=1` is set. **Traces are beta** and also need `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1`. Span names and attributes "may change between releases." The span tree is `claude_code.interaction` → `llm_request` / `tool` (→ `tool.blocked_on_user`, `tool.execution`) / `hook`. The `claude_code.hook` span is emitted only under detailed beta tracing (`ENABLE_BETA_TRACING_DETAILED=1` plus `BETA_TRACING_ENDPOINT`), and that pair also changes where logs and traces are sent. Subagent spans nest under the parent's `claude_code.tool` span. Spans carry `session.id` by default (omitted if `OTEL_METRICS_INCLUDE_SESSION_ID` is falsy). `prompt.id` is an **event-only** attribute that ties log events to a prompt. It is not on spans or metrics. In traces, the `claude_code.interaction` root span does that job.
- note: All other claims in this line still match the observability page word for word. The `prompt.id` claim was not re-checked against the Monitoring page, but nothing contradicts it.
- source: https://code.claude.com/docs/en/agent-sdk/observability
- confidence: [VERIFIED]

### Wording of the Anthropic abandonment stat
- was: **Novices abandon 19% of troubled sessions** versus 5–7% for everyone else
- now: **Novices abandon 19% of sessions** versus 5–7% for everyone else
- note: The source says "19% of sessions where the user appears to be a novice end abandoned, against 5-7% for everyone else." It does not restrict this to "troubled" sessions. The other figures (400k sessions, 235k users, Oct 2025–Apr 2026, 28–33%, 15%) all re-confirmed.
- source: https://www.anthropic.com/research/claude-code-expertise
- confidence: [VERIFIED]

## Status changes

### Cursor acquired by SpaceX and renamed Grok Build (Graphite paragraph)
- was: `[VERIFIED]` **Cursor agreed to acquire Graphite**, announced **December 19, 2025** (cash + equity, undisclosed terms). Graphite continues as an independent product with the same team. No 2026 report of Graphite or its Diamond reviewer shutting down was found. (The line as written never names the acquirer or the target, so it is unreadable out of context.)
- now: `[VERIFIED]` **Cursor agreed to acquire Graphite**, announced **December 19, 2025** (cash + equity, undisclosed terms). Graphite continues as an independent product with the same team. SpaceX closed its acquisition of Cursor on August 14, 2026, and renamed Cursor to **Grok Build** on November 30, 2026, so Graphite now sits under SpaceX. No 2026 report of Graphite or its Diamond reviewer shutting down was found.
- note: The SpaceX close comes from Cursor's own announcement ("Cursor is now part of @SpaceX. Today, we have officially closed our acquisition"), corroborated by Techzine. Cursor's own pages now carry the banner "Cursor is now Grok Build" and its help-center URLs 308-redirect to docs.grok.com. Press reports @Cursor mentions in Slack, GitHub, Linear and Jira move to @Build from December 7. I found nothing on Graphite's or Diamond's fate after the rename. This also drops the leftover reviewer note at the end of the line.
- source: https://x.com/cursor_ai/status/2088249881718919393
- confidence: [VERIFIED]

### Bugbot: platform rename (Trade-off cell)
- was: Cursor-native; `[VENDOR]` Usage-based pricing (~$1.00–1.50/run per Cursor's help center) was **announced May 11, 2026**, with existing customers migrating at their next renewal **on/after June 8, 2026** — so "June 2026" is the rollout, not the announcement. Source is Cursor's own help center, which supports `[VENDOR]`, not `[VERIFIED]` (no independent reproduction of the per-run cost). A June 2026 update also made Bugbot ~22% cheaper per run and added a `/review` command and effort levels.
- now: Grok Build-native (Cursor was renamed Grok Build on November 30, 2026); `[VENDOR]` Usage-based pricing (~$1.00–1.50/run per the vendor's help center) was **announced May 11, 2026**, with existing customers migrating at their next renewal **on/after June 8, 2026** — so "June 2026" is the rollout, not the announcement. Source is the vendor's own help center, which supports `[VENDOR]`, not `[VERIFIED]` (no independent reproduction of the per-run cost). A June 2026 update also made Bugbot ~22% cheaper per run and added a `/review` command and effort levels.
- note: The pricing and dates re-confirmed on the help page, which now lives at docs.grok.com. Bugbot keeps its name there. One secondary source (StartupHub) says "after June 5th"; the vendor's page says June 8, so the vendor date stands.
- source: https://docs.grok.com/build/agents-window/help/account-and-billing/bugbot-usage-based-billing.md
- confidence: [VENDOR]

### Bugbot: platform rename (Fit cell)
- was: teams already on Cursor
- now: teams already on Grok Build (formerly Cursor)
- source: https://cursor.com/blog/may-2026-bugbot-changes
- confidence: [VERIFIED]

### Sentry Seer Code Review is being removed
- was: **Sentry Seer**
- now: **Sentry Seer** (Code Review deprecated; removed December 8, 2026)
- note: Sentry's docs say: "Seer Code Review is deprecated and will be removed on December 8, 2026. Automatic reviews and `@sentry review` stop on that date." Autofix stays, and Seer moves to usage-based credits on the same date. The removal is 7 days after this patch, so the reviewer may prefer to delete the whole row on merge.
- source: https://docs.sentry.io/product/ai-in-sentry/seer/
- confidence: [VERIFIED]

### Backends: Helicone in maintenance mode; Langfuse and Arize acquired
- was: **Backends in use:** Langfuse (official Claude Code plugin plus OpenInference `ClaudeAgentSDKInstrumentation`), LangSmith, Helicone, Arize Phoenix (OSS OpenInference reference), OpenObserve, Future AGI.
- now: **Backends in use:** Langfuse (acquired by ClickHouse January 2026, core still MIT-licensed; official Claude Code plugin plus OpenInference `ClaudeAgentSDKInstrumentation`), LangSmith, Arize Phoenix (OSS OpenInference reference; Arize has signed a definitive agreement to be acquired by Dynatrace), OpenObserve, Future AGI. Helicone has been in maintenance mode since Mintlify acquired it on March 3, 2026 (security fixes and new models only), so it is not a choice for new setups.
- note: Helicone source: Mintlify's post says Helicone "will continue operating in maintenance mode" and promises help with "a smooth migration to another platform". Langfuse: https://clickhouse.com/blog/clickhouse-acquires-langfuse-open-source-llm-observability. Arize: https://arize.com/blog/a-new-chapter-with-dynatrace/ (signed, not closed; Phoenix's future not addressed). Helicone was already in maintenance mode at the last verification and was missed then.
- source: https://www.mintlify.com/blog/mintlify-acquires-helicone
- confidence: [VERIFIED]

## New entries

### GitHub Copilot code review multi-agent tiers (new table row before the Claude `/review` row)
- now: | **GitHub Copilot code review** | multi-agent tiers (Lite / Balanced / Max) running several independent reviewers per PR; Max mixes GPT and Claude Opus 5.5 reviewers | `[VENDOR]` median cost per review $0.19 / $1.18 / $7.90 and median time 4 / 4 / 12 min per GitHub's own figures; Max in public preview since October 28, 2026 | teams already paying for Copilot |
- source: https://github.blog/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review/
- confidence: [VENDOR]
- argument: This is a native dedicated reviewer with published per-review costs from the largest code host. The table currently treats GitHub only as a first-pass "PR review action", which understates it.

### Faros follow-up report (line after the Faros table)
- now: `[REPORTED]` Faros's follow-up, "The Speed Trap" (September 2026, same ~22,000-developer scale, deeper high-adoption period): incidents per PR up only 14.5% (vs +242.7% in Acceleration Whiplash), but monthly incidents up 125.4%, time in QA up 300.6%, and average PR size up 71.8%. Per-change risk appears to stabilize while total incident volume and QA load keep climbing.
- note: These are different comparison windows, not conflicting measurements of the same thing, so I did not mark the +242.7% row `[DISPUTED]`. It still needs this context next to it. Published before the last verification but missing from the file.
- source: https://www.faros.ai/blog/ai-speed-trap-takeaways
- confidence: [REPORTED]
- argument: Without it, the file's headline +242.7% reads as current. The newer data refines the gates argument rather than contradicting it, since total incidents and QA time keep rising.

### W3C trace-context propagation (after the second OpenTelemetry paragraph)
- now: `[VERIFIED]` If an OTel span is active when `query()` is called, the SDK injects `TRACEPARENT`/`TRACESTATE` into the CLI child, so `claude_code.interaction` nests under the application's span. Event log records carry matching `trace_id`/`span_id` (outside an active span only from v2.1.212). The CLI forwards `TRACEPARENT` to Bash/PowerShell commands. An explicit `TRACEPARENT` in `options.env` disables auto-injection, and interactive CLI sessions ignore inbound `TRACEPARENT` (only the SDK and `claude -p` honor it).
- source: https://code.claude.com/docs/en/agent-sdk/observability
- confidence: [VERIFIED]
- argument: This is what joins agent traces to the calling app's trace and joins events to spans. That is the prerequisite for the per-user audit trail the file already recommends.

## Could not verify
- **Signal65 Bugbot precision 95.95%:** The Signal65 infographic shows CodeRabbit at 95.88%. In this run, the 95.95% Bugbot figure appeared only on a low-quality secondary page (freedom251.com), not in report text I retrieved. I did not fetch the full Signal65 PDF. The line is already `[DISPUTED]`; its claim that the number "checks out" should be re-checked against https://signal65.com/wp-content/uploads/2026/03/Signal65-Insights_Evaluating-AI-Code-Review-Tools.pdf.
- **Bugbot "June 2026 update ~22% cheaper, `/review` command":** Not re-checked. No contrary evidence found.
- **Bugbot naming after the Grok Build rename:** The vendor help page still says "Bugbot". No source describes a Bugbot rename, so the "**Cursor Bugbot**" Tool cell is unchanged. Re-check after the December 7 @Build switch.
- **Grok Build rename date (November 30, 2026):** Comes from press (Startup Fortune, Android Headlines, aggregators) and is supported by the banner on Cursor's own site. I found no dated first-party rename announcement.
- **Arize–Dynatrace deal date:** Arize's own post gives "August 2026". A secondary search summary (TheNewStack headline, ~$915M) said October 2026. The deal is signed, not confirmed closed. That is why the Changed line gives no date.
- **Faros "PRs merged without review 76.3%":** The page's wording is unclear about whether this is a share of PRs or a percentage increase, so it was left out of the new entry.
- **Greptile July 2025 benchmark (82% / 58% / 54% / 44% / 6%):** Not re-fetched. A secondary listing mentions a competing 2026 Macroscope benchmark (Macroscope 48% vs Greptile 24%), single-source and unverified. No change made.
- **Line 22 nuance:** The hooks doc says "Because the `if` filter is best-effort, use the permission system rather than a hook to enforce a hard allow or deny." That qualifies "PreToolUse is the primary security checkpoint" without contradicting it. Flagged for human judgment, no edit.
- No prompt-injection attempts were seen in the fetched content.

## No longer relevant
- The parenthetical at the end of the `[VERIFIED]` Anthropic research line, "(The underlying stats are confirmed: …)": it repeats the bullets directly below it and reads as a leftover reviewer note. Delete it.
- In the Bugbot Trade-off cell, the sentences "so "June 2026" is the rollout, not the announcement" and "Source is … which supports `[VENDOR]`, not `[VERIFIED]` …": these are reviewer notes about tagging, not reference content. Delete them on the next structural pass.
