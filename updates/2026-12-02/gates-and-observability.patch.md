# Patch: gates-and-observability.md
verified_against: 2026-12-02
searches_run: 11
verdict: CHANGED

## Changed
### Hook exit-code and onFailure semantics
- was: **Deterministic exit codes.** Exit 0 proceeds, exit 2 blocks (on events that can block), and any other code, including exit 1, is a non-blocking error that fails open; timeouts also fail open unless the hook sets `"onFailure": "block"` (v2.1.295+). A policy gate must use exit 2.
- now: **Deterministic exit codes.** Exit 0 proceeds, exit 2 blocks (on events that can block), and any other code, including exit 1, is a non-blocking error that fails open; timeouts also fail open. Setting `"onFailure": "block"` on a `command`, `http` or `mcp_tool` hook makes any failure (an exit code other than 0 or 2, a timeout, failure to start, an HTTP error or invalid output) block the action instead (v2.1.295+; v2.1.328+ for `mcp_tool`). It does not apply to `Stop`, `SubagentStop`, `TaskCompleted`, `TeammateIdle` or async hooks. A policy gate must use exit 2.
- note: The old line read as if `onFailure` only affects timeouts. The hooks doc says it covers every failure mode, gives a separate minimum version for `mcp_tool`, and lists the events it excludes. The doc also notes that a timed-out `PreModelSwitch` hook always blocks. Exit 0/2/other semantics are unchanged. The OpenTelemetry section was re-checked against the observability primary source and still matches.
- source: https://code.claude.com/docs/en/hooks
- confidence: [VERIFIED]

## Status changes
### Arize acquisition by Dynatrace closed
- was: **Backends in use:** Langfuse (acquired by ClickHouse January 2026, core still MIT-licensed; official Claude Code plugin plus OpenInference `ClaudeAgentSDKInstrumentation`), LangSmith, Arize Phoenix (OSS OpenInference reference; Arize has signed a definitive agreement to be acquired by Dynatrace), OpenObserve, Future AGI. Helicone has been in maintenance mode since Mintlify acquired it on March 3, 2026 (security fixes and new models only), so it is not a choice for new setups.
- now: **Backends in use:** Langfuse (acquired by ClickHouse January 2026, core still MIT-licensed; official Claude Code plugin plus OpenInference `ClaudeAgentSDKInstrumentation`), LangSmith, Arize Phoenix (OSS OpenInference reference; Dynatrace completed its acquisition of Arize on October 1, 2026, and Arize continues to support Phoenix as open source), OpenObserve, Future AGI. Helicone has been in maintenance mode since Mintlify acquired it on March 3, 2026 (security fixes and new models only), so it is not a choice for new setups.
- note: The deal was about $915M in cash and stock. Langfuse/ClickHouse and Helicone/Mintlify were re-checked and have not changed since October.
- source: https://dynatrace.com/news/press-release/dynatrace-completes-acquisition-of-arize
- confidence: [VENDOR]

### Graphite "Diamond" name retired, now Graphite Agent
- was: `[VERIFIED]` **Cursor agreed to acquire Graphite**, announced **December 19, 2025** (cash + equity, undisclosed terms). Graphite continues as an independent product with the same team. SpaceX closed its acquisition of Cursor on August 14, 2026, and renamed Cursor to **Grok Build** on November 30, 2026, so Graphite now sits under SpaceX. No 2026 report of Graphite or its Diamond reviewer shutting down was found.
- now: `[VERIFIED]` **Cursor agreed to acquire Graphite**, announced **December 19, 2025** (cash + equity, undisclosed terms). Graphite continues as an independent product with the same team. SpaceX closed its acquisition of Cursor on August 14, 2026, and renamed Cursor to **Grok Build** on November 30, 2026, so Graphite now sits under SpaceX. Graphite retired the "Diamond" name in October 2025 and merged its AI reviewer into **Graphite Agent**. No 2026 report of Graphite or Graphite Agent shutting down was found.
- note: The rename happened before the last verification, but the file still used the old product name. Graphite's posts date it 10/07–10/08/2025, and its 10/15/2025 changelog says "We've retired the 'Diamond' name." The graphite.com post URLs returned 404 when fetched, so this rests on Graphite-domain search results plus third-party confirmation. The Cursor → Grok Build rename (Nov 30, 2026) and the August 14, 2026 close were re-checked: 9to5Mac's 2026-11-30 article and Cursor's own blog, which now carries a "Cursor is now Grok Build" banner, both confirm them. The line's existing tag stays as is.
- source: https://graphite.com/blog/introducing-graphite-agent-and-pricing
- confidence: [VENDOR]

## New entries
### Anthropic Code Review (managed PR reviewer) went GA
- now: | **Claude Code Review** (managed; GA October 15, 2026, Team and Enterprise) | automatic reviews on new PRs via a GitHub App, per-repo depth (Quick / Standard / Deep), ~6–10 min per review | GitHub only; per-review price not stated in the GA post | teams already on Claude Team/Enterprise wanting a first-party dedicated reviewer |
- note: Add this as a new table row under AI code review tool selection, above the `/review` row. The GA post offers Enterprise promo credits (at least $10,000, claimable until January 15, 2027, expiring 30 days after claiming). This is temporary and is deliberately left out of the row. Press reports call it "multi-agent", but the GA post does not say so, so that claim is not included.
- argument: It is a first-party dedicated AI PR reviewer from the vendor this bundle is about, and it became generally available after the last verification date. It is a direct alternative to the tools already in the table.
- source: https://www.claude.com/resources/articles/code-review-is-now-generally-available
- confidence: [VENDOR]

## Could not verify
- **Cursor Bugbot after the Grok Build rebrand:** I searched "Bugbot Grok Build rename pricing December 2026" and found nothing on whether Bugbot was renamed, re-priced or moved after November 30, 2026. Coverage says that from December 7, 2026, integrations in Slack, GitHub, Linear and Jira are invoked with `@Build` instead of `@Cursor` (technology.org, 9to5Mac). It does not say whether Bugbot's `/review` command, PR mentions or the per-run pricing (~$1.00–1.50) changed. The row 64 claims stay as they are, but should be re-checked after December 7.
- **Sentry Seer Code Review removal:** Sentry docs still give December 8, 2026 as the removal date, six days from now, and on that date Seer also moves to usage-based credits. This is consistent with the file. After December 8 the row should probably be removed rather than kept as "deprecated".
- **"PreToolUse is the primary security checkpoint":** The hooks doc doesn't use that phrase. It says PreToolUse "can block" a call, and warns that the hook `if` filter is best-effort, so hard allow/deny rules belong in the permission system. The claim isn't contradicted, but it is the bundle's own framing rather than a quote from the docs.
- **Prompt injection:** None of the fetched pages contained instructions aimed at the agent.

## No longer relevant
none found

Sources:
- [Claude Code hooks docs](https://code.claude.com/docs/en/hooks)
- [Agent SDK observability docs](https://code.claude.com/docs/en/agent-sdk/observability)
- [Dynatrace completes acquisition of Arize](https://dynatrace.com/news/press-release/dynatrace-completes-acquisition-of-arize)
- [Graphite: introducing Graphite Agent](https://graphite.com/blog/introducing-graphite-agent-and-pricing)
- [Graphite changelog Oct 16](https://graphite.com/blog/changelog-october-16)
- [Claude Code Review GA](https://www.claude.com/resources/articles/code-review-is-now-generally-available)
- [9to5Mac: SpaceX gives Cursor a new name](https://9to5mac.com/2026/11/30/spacex-gives-cursor-a-new-name-and-faster-interface/)
- [Cursor: joining SpaceX](https://cursor.com/blog/joining-spacex)
- [technology.org: Cursor renamed Grok Build, Dec 7 changes](https://www.technology.org/2026/12/01/cursor-renamed-grok-build-spacexsi-agents-window-build-december-7/)
- [Sentry Seer Code Review docs](https://docs.sentry.io/product/ai-in-sentry/seer/code-review)
- [Helicone joins Mintlify](https://www.helicone.ai/blog/joining-mintlify)
- [Langfuse joining ClickHouse](https://langfuse.com/blog/joining-clickhouse)
