# Patch: gates-and-observability.md
verified_against: 2026-11-30
searches_run: 13
verdict: CHANGED

## Changed

### Hook span needs a separate detailed-tracing flag
- was: `**Traces are beta** and also need `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1`. … The span tree is `claude_code.interaction` → `llm_request` / `tool` (→ `tool.blocked_on_user`, `tool.execution`) / `hook`.`
- now: `[VERIFIED]` Traces are still beta and still need `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1`. That flag only produces `interaction`, `llm_request` and `tool`, with `tool.blocked_on_user` and `tool.execution` under `tool`. The `claude_code.hook` span appears only with detailed beta tracing, which needs both `ENABLE_BETA_TRACING_DETAILED=1` and `BETA_TRACING_ENDPOINT`. The docs say `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA` "alone doesn't produce it." The pair is ignored in project and local settings. In interactive CLI sessions the organization must also be allowlisted; Agent SDK and `-p` sessions don't need that. Anthropic says to set `ENABLE_BETA_TRACING_DETAILED` "only for debugging, not in production" because of export volume and unstable content attributes. The pair also changes where logs and traces go.
- source: https://code.claude.com/docs/en/monitoring-usage ; https://code.claude.com/docs/en/agent-sdk/observability
- confidence: [VERIFIED]

### The hook exit-code contract has three outcomes, not two
- was: `**Deterministic exit codes.** The hook contract is binary; ambiguity defeats the purpose.`
- now: `[VERIFIED]` The contract has three outcomes. Exit 0 means success, and any JSON fields the hook printed are applied. Exit 2 blocks the action on events that can block. Any other exit code is a non-blocking error and the action goes ahead. The docs warn that exit 1 does not block even though it is the usual Unix failure code: "If your hook is meant to enforce a policy, use `exit 2`." For PreToolUse, a hook that exits 0 with no output makes no decision, so the call goes through the normal permission flow. A timed-out hook does not block unless it sets `"onFailure": "block"`. That option needs v2.1.295 or later for command and HTTP hooks, and v2.1.328 or later for `mcp_tool` hooks. Design note: gate scripts should exit 2 to enforce, and should set `onFailure: "block"` so that a crash or timeout fails closed.
- source: https://code.claude.com/docs/en/hooks
- confidence: [VERIFIED]

## Status changes

### Sentry Seer Code Review is deprecated and will be removed on December 8, 2026
- was: `| **Sentry Seer** | strongest on high/critical severity | narrow | production-incident focus |`
- now: `[VERIFIED]` Sentry's docs say "Seer Code Review is deprecated and will be removed on December 8, 2026." Automatic reviews and `@sentry review` stop on that date. Seer Autofix continues. On the same date Seer moves from active-contributor pricing to usage-based credits through a "Seer Wallet." Remove the row from the review-tool table, or mark it as shut down from 2026-12-08. A dead tool presented as live is the highest-severity error for this bundle, and the removal date is 8 days after this verification.
- source: https://docs.sentry.io/product/ai-in-sentry/seer/
- confidence: [VERIFIED] (the vendor's own docs are the primary source for its product's lifecycle)

### Helicone was acquired by Mintlify and is in maintenance mode
- was: `**Backends in use:** Langfuse (…), LangSmith, Helicone, Arize Phoenix (…), OpenObserve, Future AGI.`
- now: `[VERIFIED]` Mintlify acquired Helicone, announced March 3, 2026. Mintlify says Helicone "will continue operating in maintenance mode—security updates, bug fixes, and new models will keep shipping," and that it will "support a smooth migration to another platform." No new features are coming. Drop Helicone from "in use", or annotate it as maintenance-only and not for new deployments. This happened before the 2026-10-12 verification and was missed then.
- source: https://www.mintlify.com/blog/mintlify-acquires-helicone
- confidence: [VERIFIED]

### Langfuse is now owned by ClickHouse; the plugin is still live
- was: `Langfuse (official Claude Code plugin plus OpenInference `ClaudeAgentSDKInstrumentation`)`
- now: `[VENDOR]` ClickHouse acquired Langfuse, announced January 16, 2026. The team joined ClickHouse and is still building Langfuse. The Claude Code plugin is live at `langfuse/Claude-Observability-Plugin` and is the integration Langfuse recommends. Langfuse also offers a beta AI Gateway route that uses Claude Code's OTel telemetry. Langfuse stays in the list; it needs only the ownership note.
- source: https://langfuse.com/blog/joining-clickhouse ; https://langfuse.com/integrations/developer-tools/claude-code ; https://github.com/langfuse/Claude-Observability-Plugin
- confidence: [VENDOR]

### Cursor, which owns Bugbot and Graphite, is now owned by SpaceX, and OpenAI is cutting off model access
- was: `[VERIFIED] **Cursor agreed to acquire Graphite**, announced **December 19, 2025** … Graphite continues as an independent product with the same team.`
- now: `[REPORTED]` SpaceX signed a binding agreement to acquire Anysphere (Cursor) in an all-stock deal worth about $60B, announced June 16, 2026. On August 28, 2026 OpenAI said it would wind down its model contract with Cursor "following its acquisition by SpaceX." The proposed shutoff was November 12, 2026, and an update on the post says access was "temporarily extended … beyond November 12." Graphite co-founder Merrill Lutsky left Cursor in July 2026 (single trade-press source). Nothing found reports Graphite or Diamond shutting down.
- source: https://openai.com/blog/our-decision-on-cursor-following-its-acquisition-by-spacex ; https://thenextweb.com/news/spacex-cursor-acquisition-official-60-billion ; https://runtimewire.com/article/merrill-lutsky-leaves-cursor-after-6-5-years-building-graphite
- confidence: [REPORTED] (the OpenAI post is primary for the shutoff; the deal terms and the Lutsky departure come from press)

## New entries

### W3C trace-context propagation from the Agent SDK
- now: `[VERIFIED]` When `query()` is called inside an active OTel span, the SDK injects `TRACEPARENT` and `TRACESTATE` into the CLI child process. The CLI's `claude_code.interaction` span then nests under the application's span. Event log records carry matching `trace_id` and `span_id`; before v2.1.212, events emitted outside a span did not. The CLI also forwards `TRACEPARENT` to the Bash and PowerShell commands it runs. Auto-injection is skipped if `TRACEPARENT` is set explicitly in `options.env`. Interactive CLI sessions ignore an inbound `TRACEPARENT`.
- source: https://code.claude.com/docs/en/agent-sdk/observability
- confidence: [VERIFIED]
- why: The file currently describes agent traces as a standalone root. This is the documented way to join agent runs to application traces and to the per-user audit trail the file already recommends.

### Content-capture opt-ins are a compliance surface
- now: `[VERIFIED]` Telemetry is structural by default. Four opt-in variables add content to exports: `OTEL_LOG_USER_PROMPTS`, `OTEL_LOG_TOOL_DETAILS`, `OTEL_LOG_TOOL_CONTENT` (needs tracing; truncated at 60 KB) and `OTEL_LOG_RAW_API_BODIES` (full request and response JSON). The docs say to leave them unset "unless your observability pipeline is approved to store the data your agent handles."
- source: https://code.claude.com/docs/en/agent-sdk/observability
- confidence: [VERIFIED]
- why: The file sends audit events to a SIEM for compliance but does not say which variables turn that stream into stored prompt and code content.

## Could not verify

- **Faros "Acceleration Whiplash" figures.** The current Faros page (titled "AI Engineering Report Q2 2026", no publication date) confirms ~22K developers across ~4K teams, incidents per PR +242.7%, bugs per developer +54% and code churn +861%. It shows median review time only as "5X", with no "+441.5%" figure; 5X is broadly consistent with it. It does not state "PRs merged with no review at all +31.3%". Faros has since published a Q3 2026 follow-up ("Speed Trap"). Source: https://faros.ai/research/ai-acceleration-whiplash. The +441.5% and +31.3% figures could not be traced to the live page.
- **The Bugbot cell: "June 2026 update ~22% cheaper per run, `/review` command, effort levels".** Not re-checked this run. No pricing change after 2026-10-12 was found. A single Cursor forum post claims a ~135% token price increase from one user's account data, which is not enough to act on (https://forum.cursor.com/t/bugbot-price-hike-135/174859). I found no source on whether OpenAI's shutoff affects Bugbot's models.
- **Signal65 study (`[DISPUTED]` line).** Not re-searched this run. The existing tag stands.
- **Greptile benchmark context.** Greptile's July 2025 numbers are unchanged on https://greptile.com/benchmarks. A vendor-run Augment Code benchmark, seen only in a search snippet and not fetched, ranks them differently: Bugbot 49% F-score, Greptile 45%, CodeRabbit 39% (https://www.augmentcode.com/blog/we-benchmarked-7-ai-code-review-tools-on-real-world-prs-here-are-the-results). DeepSource also argues that "every vendor benchmarks itself, and wins" (https://deepsource.com/blog/ai-code-review-benchmarks). This supports the file's caveat that most numbers are vendor-run. It is not a sourced correction to the 82% figure.
- **Future AGI as a backend "in use".** The only sources are Future AGI's own blog and Substack. No independent confirmation of a Claude Code integration was found.
- **Anthropic study wording.** The page confirms 28–33%, 15%, 19% vs 5–7%, ~400K sessions, ~235K people and the June 16, 2026 publication date. My fetch quoted the abandonment line two ways: "19% of sessions where the user appears to be a novice end abandoned", and also as 19% of troubled sessions. The file's phrase "19% of troubled sessions" needs a human check against the page.
- No fetched page contained instructions aimed at the agent.

## No longer relevant

- The Graphite line's parenthetical "(The line as written never names the acquirer or the target, so it is unreadable out of context.)" is a leftover reviewer note, not reference content. Delete it.
- The Bugbot cell's meta-commentary ("so 'June 2026' is the rollout, not the announcement… no independent reproduction of the per-run cost") is a leftover reviewer note. Keep the facts and the `[VENDOR]` tag and delete the rest. The cell is already the largest in the table.
- The Sentry Seer table row should be deleted after December 8, 2026 (see Status changes). Until then it should be marked as deprecated.
