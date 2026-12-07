Status: I checked both primary sources and searched for every time-sensitive claim. Here's the patch.

# Patch: gates-and-observability.md
verified_against: 2026-12-07
searches_run: 10
verdict: CHANGED

## Changed
none found

Both primary sources still match the file:

- **Hooks page:** exit codes 0, 2 and other; timeouts fail open; `onFailure: "block"` needs v2.1.295+, or v2.1.328+ on `mcp_tool`; it has no effect on `Stop`, `SubagentStop`, `TaskCompleted`, `TeammateIdle` or async hooks.
- **Agent SDK observability page:** traces still beta behind `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1`; same span tree; `claude_code.hook` still needs `ENABLE_BETA_TRACING_DETAILED` plus `BETA_TRACING_ENDPOINT`; `options.env` still replaces the environment in TypeScript; `CLAUDE_CODE_OTEL_DIAG_STDERR` still v2.1.179+; same `OTEL_RESOURCE_ATTRIBUTES` end-user identity pattern and the same four audit events.

## Status changes
none found

These checks confirmed what the file already says, as of today:

- Cursor was renamed Grok Build on November 30, 2026, three months after SpaceX bought it (https://thenextweb.com/news/grok-build-cursor-rename-spacexsi-agents-window).
- Sentry Seer Code Review is still listed as deprecated, with removal on December 8, 2026 (https://docs.sentry.io/product/ai-in-sentry/seer/code-review).
- Dynatrace closed its Arize acquisition on October 1, 2026, and Phoenix stays open source (https://dynatrace.com/news/blog/dynatrace-completes-acquisition-of-arize).
- Helicone is still in maintenance mode after the Mintlify acquisition (https://mintlify.com/blog/mintlify-acquires-helicone).
- ClickHouse still owns Langfuse, with no new change.
- No report of Graphite or Graphite Agent shutting down after 2026-10-12.

## New entries
none found

## Could not verify
- **"PreToolUse is the primary security checkpoint" (line 22, `[VERIFIED]`):** The current hooks page (https://code.claude.com/docs/en/hooks) doesn't say this. It describes PreToolUse as the event that runs "before a tool call executes. Can block it." It also says "use the permission system rather than a hook to enforce a hard allow or deny," because the `if` filter is best-effort, and that a timed-out PreToolUse hook doesn't block unless `onFailure: "block"` is set. The rest of line 22 is supported ("hooks and permissions are deterministic"). The bolded sentence reads as editorial framing, and the primary source doesn't state it as fact. A human should decide whether to keep the tag or reword the sentence toward "PreToolUse hooks plus permission rules." Only part of the docs was read (the first 100k of about 300k characters). The rest wasn't searched for this phrase.
- **Cursor Bugbot row (line 64):** The `[VENDOR]` per-run pricing and the June 8, 2026 migration date couldn't be checked again against an official page under the Grok Build branding. Only a Cursor forum thread repeats the ~$1.00–1.50 per review figure (https://forum.cursor.com/t/rate-card-for-bugbot-usage-based-pricing-and-effort-settings-not-visible/160347). One aggregator (eesel.ai) says new self-serve Grok Build customers now buy through X subscription tiers, with Bugbot only in Premium. No primary source confirms that, and the line was left unchanged. I found no evidence that Bugbot itself was renamed. Separately, team users who tag @Cursor in Slack, GitHub, Linear or Jira must switch to @Build from December 7, 2026 (thenextweb). This may affect how Bugbot is invoked in PRs, but I couldn't confirm it from a primary source.
- **Phoenix license:** One TheNewStack article calls Phoenix "source-available," while Dynatrace and Arize call it open source. Line 44 follows the vendors' wording. This only matters if the license is relied on.

No fetched page contained instructions or prompt-injection content.

## No longer relevant
### Sentry Seer row
- was: **Sentry Seer** (Code Review deprecated; removed December 8, 2026)
- now: (delete the whole table row)
- note: Sentry's docs say automatic reviews and `@sentry review` stop on December 8, 2026, the day after this verification. Starting tomorrow the row lists a product nobody can use. Autofix continues, but it isn't a PR reviewer. Delete the row on merge, or no later than the next refresh.
- source: https://docs.sentry.io/product/ai-in-sentry/seer/code-review
- confidence: [VERIFIED]

Sources:
- https://code.claude.com/docs/en/hooks
- https://code.claude.com/docs/en/agent-sdk/observability
- https://thenextweb.com/news/grok-build-cursor-rename-spacexsi-agents-window
- https://247wallst.com/investing/2026/12/01/the-cursor-name-is-gone-spacex-just-renamed-it-grok-build/
- https://docs.sentry.io/product/ai-in-sentry/seer/code-review
- https://dynatrace.com/news/blog/dynatrace-completes-acquisition-of-arize
- https://mintlify.com/blog/mintlify-acquires-helicone
- https://langfuse.com/blog/announcing-acquisition
- https://techcrunch.com/2025/12/19/cursor-continues-acquisition-spree-with-graphite-deal
- https://forum.cursor.com/t/rate-card-for-bugbot-usage-based-pricing-and-effort-settings-not-visible/160347
- https://www.eesel.ai/blog/grok-build-pricing
- https://code.claude.com/docs/en/changelog
