# Patch: gates-and-observability.md
verified_against: 2026-12-07
searches_run: 11
verdict: CHANGED

## Changed
### Bugbot mention handle moves to @Build
- was: Grok Build-native (Cursor was renamed Grok Build on November 30, 2026); `[VENDOR]` Usage-based pricing (~$1.00–1.50/run per the vendor's help center) was **announced May 11, 2026**, with existing customers migrating at their next renewal **on/after June 8, 2026**; no independent reproduction of the per-run cost. A June 2026 update also made Bugbot ~22% cheaper per run and added a `/review` command and effort levels.
- now: Grok Build-native (Cursor was renamed Grok Build on November 30, 2026; `[REPORTED]` from December 7, 2026, mentions in GitHub and Slack move from @Cursor to @Build); `[VENDOR]` Usage-based pricing (~$1.00–1.50/run per the vendor's help center, now hosted at docs.grok.com) was **announced May 11, 2026**, with existing customers migrating at their next renewal **on/after June 8, 2026**; no independent reproduction of the per-run cost. A June 2026 update also made Bugbot ~22% cheaper per run and added a `/review` command and effort levels.
- note: The handle change matters to anyone who triggers Bugbot by mentioning @cursor in PR comments. The pricing terms are unchanged. The old cursor.com help URL now returns a 308 redirect to docs.grok.com, and that page still says $1.00–$1.50 per run and gives the June 8, 2026 migration date.
- source: https://thenextweb.com/news/grok-build-cursor-rename-spacexsi-agents-window ; https://docs.grok.com/build/agents-window/help/account-and-billing/bugbot-usage-based-billing
- confidence: [REPORTED]

## Status changes
none found

(Statuses I checked and confirmed as already correct in the file: the Cursor → Grok Build rename on Nov 30, 2026 after the SpaceX acquisition; Sentry Seer Code Review being retired Dec 8, 2026, with Autofix continuing; Dynatrace closing its Arize acquisition Oct 1, 2026, with Phoenix staying open source; Helicone in maintenance mode under Mintlify; Langfuse under ClickHouse with an MIT core. I found no 2026 report that Graphite or Graphite Agent has shut down.)

## New entries
### Anthropic OTel export for the Claude API and Managed Agents (beta)
- was: (absent; would follow the `[VERIFIED]` "No application code is required…" paragraph in the OpenTelemetry section)
- now: `[VERIFIED]` Separately from the CLI's built-in telemetry, Anthropic shipped OpenTelemetry export (beta) on October 14, 2026 for the Claude API and Claude Managed Agents. It produces spans for Messages API requests and Managed Agents sessions. They come either from the Claude SDKs (Python, TypeScript, C#, Go, Java, PHP, Ruby) or from the API itself once you add an OTLP destination in the Claude Console. Claude Code and the Agent SDK still use the CLI's env-var telemetry described above.
- note: The Agent SDK observability page (a primary source) now links to this with: "For the Claude API or Managed Agents, see OpenTelemetry for the Claude API."
- source: https://claude.com/changelog/opentelemetry-export-beta ; https://code.claude.com/docs/en/agent-sdk/observability
- confidence: [VERIFIED]
- why include: It shipped two days after the last verification. It is a first-party OTLP path, and the primary source now points readers to it, so without it users will mix up the two telemetry systems.

## Could not verify
- `prompt.id` as an event-only attribute: the Agent SDK observability page no longer mentions `prompt.id`; it defers attribute details to the Monitoring reference, which I did not fetch. Nothing I found contradicts the claim, so I did not change it.
- Phoenix licence wording: Dynatrace calls Phoenix "open source", but The New Stack's coverage of the deal (seen only in a search summary; I did not fetch the article) reportedly calls it "source-available". The file follows Dynatrace's wording. A reviewer may want to check the licence in the Phoenix repo.
- Third-party claims that Helicone has closed new signups (OpenObserve's blog) do not appear in the official Helicone or Mintlify posts. I did not add them.
- The Greptile July 2025 benchmark and the Signal65 March 2026 study: I found no newer independent reproduction. Their tags stay as they are.
- Fetched content contained no embedded instructions.

## No longer relevant
- I recommend deleting the **Sentry Seer** table row ("Sentry Seer (Code Review deprecated; removed December 8, 2026)…") after December 8, 2026. Sentry's docs say automatic reviews and `@sentry review` stop on that date, so the row would list a tool that no longer exists. Source: https://docs.sentry.io/product/ai-in-sentry/seer/code-review

Sources:
- [Claude Code hooks docs](https://code.claude.com/docs/en/hooks)
- [Agent SDK observability docs](https://code.claude.com/docs/en/agent-sdk/observability)
- [Claude changelog: OpenTelemetry export beta](https://claude.com/changelog/opentelemetry-export-beta)
- [The Next Web: Grok Build rename](https://thenextweb.com/news/grok-build-cursor-rename-spacexsi-agents-window)
- [Bugbot usage-based billing (docs.grok.com)](https://docs.grok.com/build/agents-window/help/account-and-billing/bugbot-usage-based-billing)
- [Sentry Seer Code Review docs](https://docs.sentry.io/product/ai-in-sentry/seer/code-review)
- [Dynatrace completes acquisition of Arize](https://dynatrace.com/news/press-release/dynatrace-completes-acquisition-of-arize)
- [Helicone joins Mintlify](https://www.helicone.ai/blog/joining-mintlify)
- [Langfuse joins ClickHouse](https://langfuse.com/blog/announcing-acquisition)
- [Anthropic: Agentic coding and persistent returns to expertise](https://www.anthropic.com/research/claude-code-expertise)
- [Faros AI: Acceleration Whiplash](https://faros.ai/research/ai-acceleration-whiplash)
- [Faros AI: Speed Trap takeaways](https://www.faros.ai/blog/ai-speed-trap-takeaways)
