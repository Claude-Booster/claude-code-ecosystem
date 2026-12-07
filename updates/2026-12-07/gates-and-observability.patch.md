# Patch: gates-and-observability.md
verified_against: 2026-12-07
searches_run: 15
verdict: CHANGED

## Changed
### onFailure exclusion covers asyncRewake too
- was: **Deterministic exit codes.** Exit 0 proceeds, exit 2 blocks (on events that can block), and any other code, including exit 1, is a non-blocking error that fails open; timeouts also fail open. Setting `"onFailure": "block"` on a `command`, `http` or `mcp_tool` hook makes any failure (an exit code other than 0 or 2, a timeout, failure to start, an HTTP error or invalid output) block the action instead (v2.1.295+; v2.1.328+ for `mcp_tool`). It does not apply to `Stop`, `SubagentStop`, `TaskCompleted`, `TeammateIdle` or async hooks. A policy gate must use exit 2.
- now: **Deterministic exit codes.** Exit 0 proceeds, exit 2 blocks (on events that can block), and any other code, including exit 1, is a non-blocking error that fails open; timeouts also fail open. Setting `"onFailure": "block"` on a `command`, `http` or `mcp_tool` hook makes any failure (an exit code other than 0 or 2, a timeout, failure to start, an HTTP or MCP error, or invalid output) block the action instead, acting like exit 2 except on `PermissionRequest`, where it denies the request (v2.1.295+; v2.1.328+ for `mcp_tool`). It does not apply to `Stop`, `SubagentStop`, `TaskCompleted`, `TeammateIdle` or background hooks (`async` or `asyncRewake`). A policy gate must use exit 2.
- note: The docs now say the exclusion covers both `async` and `asyncRewake`, that MCP failures count, and how PermissionRequest behaves. Version numbers are unchanged.
- source: https://code.claude.com/docs/en/hooks
- confidence: [VERIFIED]

### Phoenix is ELv2 (source-available), not OSS
- was: **Backends in use:** Langfuse (acquired by ClickHouse January 2026, core MIT-licensed, with `ee/` directories under a separate commercial Enterprise License; Langfuse Cloud or self-hosted; OpenTelemetry-based SDK that ingests OTLP traces; Langfuse's own Claude Code plugin, Stop and SessionEnd hooks that convert the session transcript into traces, plus OpenInference `ClaudeAgentSDKInstrumentor`; sources: https://github.com/langfuse/langfuse, https://langfuse.com/integrations/other/claude-code, https://github.com/langfuse/claude-observability-plugin, https://langfuse.com/integrations/frameworks/claude-agent-sdk), LangSmith, Arize Phoenix (OSS OpenInference reference; Dynatrace completed its acquisition of Arize on October 1, 2026, and Arize continues to support Phoenix as open source), OpenObserve, Future AGI. Helicone has been in maintenance mode since Mintlify acquired it on March 3, 2026 (security fixes and new models only), so it is not a choice for new setups.
- now: **Backends in use:** Langfuse (acquired by ClickHouse January 2026, core MIT-licensed, with `ee/` directories under a separate commercial Enterprise License; Langfuse Cloud or self-hosted; OpenTelemetry-based SDK that ingests OTLP traces; Langfuse's own Claude Code plugin, Stop and SessionEnd hooks that convert the session transcript into traces, plus OpenInference `ClaudeAgentSDKInstrumentor`; sources: https://github.com/langfuse/langfuse, https://langfuse.com/integrations/other/claude-code, https://github.com/langfuse/claude-observability-plugin, https://langfuse.com/integrations/frameworks/claude-agent-sdk), LangSmith, Arize Phoenix (OpenInference reference implementation, source-available under Elastic License 2.0 rather than an OSI license; Dynatrace completed its acquisition of Arize on October 1, 2026, and says Phoenix remains available and that it will support Phoenix and OpenInference stewardship), OpenObserve, Future AGI. Helicone has been in maintenance mode since Mintlify acquired it on March 3, 2026 (security fixes and new models only), so it is not a choice for new setups.
- note: The Phoenix repo states it is "licensed under the terms of the Elastic License 2.0 (ELv2)". Dynatrace and Arize call it "open source", and The New Stack calls it source-available. The license text in the repo is the authoritative fact. This error predates 2026-10-12 and is not a new change. No changes were found for Langfuse, LangSmith, OpenObserve, Future AGI or Helicone.
- source: https://github.com/Arize-ai/phoenix
- confidence: [VERIFIED]

### Claude review options: `/code-review` and managed Code Review
- was: Claude `/review`, GitHub PR review action
- now: Claude `/code-review` (local, any plan), managed Code Review (Team/Enterprise, GitHub only, `@claude review`, billed per token from usage credits), Claude in GitHub Actions or GitLab CI/CD
- note: Anthropic's docs now name the local command `/code-review`. They also list a managed multi-agent Code Review with Quick, Standard and Deep levels, a "Claude Code Review" check run and a monthly spend limit, which the row leaves out entirely. I couldn't confirm whether `/review` still works as an alias. Consider changing the row's Trade-off cell for managed Code Review, since it is a dedicated reviewer. That is a judgment call, so I left it out of the patch.
- source: https://code.claude.com/docs/en/code-review
- confidence: [VERIFIED]

## Status changes
### Bugbot: `@cursor` mention becomes `@build` on GitHub from Dec 7, 2026; docs moved to docs.grok.com
- was: Grok Build-native (Cursor was renamed Grok Build on November 30, 2026); `[VENDOR]` Usage-based pricing (~$1.00–1.50/run per the vendor's help center) was **announced May 11, 2026**, with existing customers migrating at their next renewal **on/after June 8, 2026**; no independent reproduction of the per-run cost. A June 2026 update also made Bugbot ~22% cheaper per run and added a `/review` command and effort levels.
- now: Grok Build-native (Cursor was renamed Grok Build on November 30, 2026; on GitHub the `@cursor` mention becomes `@build` from December 7, 2026, while the `cursor review` / `bugbot run` comment triggers and the "Cursor Bugbot" check name remain); `[VENDOR]` Usage-based pricing (~$1.00–1.50/run per the vendor's help center) was **announced May 11, 2026**, with existing customers migrating at their next renewal **on/after June 8, 2026**; no independent reproduction of the per-run cost. A June 2026 update also made Bugbot ~22% cheaper per run and added a `/review` command and effort levels (now Low, Default, High, Smart; usage-based plans only).
- note: Cursor's Bugbot docs URL now returns a 308 redirect to docs.grok.com. Coverage of the rename by The Next Web (Dec 1, 2026) also says Slack, Linear and Jira `@Cursor` tags switch to `@Build` from Dec 7. This is a breaking change for any automation that relies on `@cursor` mentions.
- source: https://docs.grok.com/build/agents-window/bugbot.md
- confidence: [VERIFIED]

## New entries
none found

## Could not verify
- **"PreToolUse is the primary security checkpoint."** The current hooks page doesn't use this phrase in the part I read (characters 0–100,000 of about 300,000). It says that because the hook `if` filter is best-effort, you should "use the permission system rather than a hook to enforce a hard allow or deny." That is close to contradicting the bolded claim. A human should decide whether to soften it to "hooks plus permissions".
- **Claude Code Review GA date.** One thin source (emergent.sh) says Code Review "officially launched" on November 17, 2026. TechCrunch and others date the research-preview launch to March 9, 2026. The current docs carry no preview label, but I couldn't find a primary GA announcement. I left the date out of the patch.
- **Graphite.** I found no November 2026 news. A Qodo article mentions a Graphite "Agentic Toolbox" (September 9, 2026) that no second source confirms. The Grok Build rename coverage doesn't mention Graphite. The existing line ("Graphite now sits under SpaceX"; no shutdown found) still holds by inference only.
- **Helicone.** An OpenObserve migration guide says new signups are closed. Helicone's and Mintlify's own announcements don't say this, and OpenObserve is a competitor, so I left it out.
- **CodeRabbit "most adopted".** Vendor-reported figures are $100M ARR (Nov 12, 2026) and 20k+ paying customers, which is consistent with the claim. There is no independent comparison of adoption.
- No fetched page contained instructions aimed at this task.

## No longer relevant
### Sentry Seer row
- Recommend deleting the `Sentry Seer` table row after December 8, 2026. Sentry's docs say "Seer Code Review is deprecated and will be removed on December 8, 2026" and that automatic reviews and `@sentry review` stop on that date. From tomorrow the row describes a product that no longer exists. Source: https://docs.sentry.io/product/ai-in-sentry/seer/code-review

Sources:
- [Claude Code hooks docs](https://code.claude.com/docs/en/hooks)
- [Agent SDK observability docs](https://code.claude.com/docs/en/agent-sdk/observability)
- [Claude Code Review docs](https://code.claude.com/docs/en/code-review)
- [Arize Phoenix repo](https://github.com/Arize-ai/phoenix)
- [Dynatrace completes acquisition of Arize](https://dynatrace.com/news/blog/dynatrace-completes-acquisition-of-arize)
- [Bugbot docs (docs.grok.com)](https://docs.grok.com/build/agents-window/bugbot.md)
- [The Next Web: SpaceX renames Cursor as Grok Build](https://thenextweb.com/news/grok-build-cursor-rename-spacexsi-agents-window)
- [Sentry Seer Code Review docs](https://docs.sentry.io/product/ai-in-sentry/seer/code-review)
- [Anthropic: Agentic coding and persistent returns to expertise](https://www.anthropic.com/research/claude-code-expertise)
- [Faros AI: Acceleration Whiplash takeaways](https://faros.ai/blog/ai-acceleration-whiplash-takeaways)
- [Helicone joins Mintlify](https://www.helicone.ai/blog/joining-mintlify)
- [Langfuse open-source handbook](https://langfuse.com/handbook/chapters/open-source.md)
- [CodeRabbit $100M ARR](https://coderabbit.ai/blog/coderabbit-100-million-arr)
- [Greptile changelog](https://www.greptile.com/changelog)
- [TechCrunch: Anthropic launches Code Review](https://techcrunch.com/2026/03/09/anthropic-launches-code-review-tool-to-check-flood-of-ai-generated-code/)
- [Emergent: Claude Code Review launch](https://emergent.sh/news/claude-code-review-launches-agentic-bug)
