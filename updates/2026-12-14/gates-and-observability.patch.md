# Patch: gates-and-observability.md
verified_against: 2026-12-14
searches_run: 14
verdict: CHANGED

## Changed

### Phoenix license and Helicone maintenance scope
- was: **Backends in use:** Langfuse (acquired by ClickHouse January 2026, core MIT-licensed, with `ee/` directories under a separate commercial Enterprise License; Langfuse Cloud or self-hosted; OpenTelemetry-based SDK that ingests OTLP traces; Langfuse's own Claude Code plugin, Stop and SessionEnd hooks that convert the session transcript into traces, plus OpenInference `ClaudeAgentSDKInstrumentor`; sources: https://github.com/langfuse/langfuse, https://langfuse.com/integrations/other/claude-code, https://github.com/langfuse/claude-observability-plugin, https://langfuse.com/integrations/frameworks/claude-agent-sdk), LangSmith, Arize Phoenix (OSS OpenInference reference; Dynatrace completed its acquisition of Arize on October 1, 2026, and Arize continues to support Phoenix as open source), OpenObserve, Future AGI. Helicone has been in maintenance mode since Mintlify acquired it on March 3, 2026 (security fixes and new models only), so it is not a choice for new setups.
- now: **Backends in use:** Langfuse (acquired by ClickHouse January 2026, core MIT-licensed, with `ee/` directories under a separate commercial Enterprise License; Langfuse Cloud or self-hosted; OpenTelemetry-based SDK that ingests OTLP traces; Langfuse's own Claude Code plugin, Stop and SessionEnd hooks that convert the session transcript into traces, plus OpenInference `ClaudeAgentSDKInstrumentor`; sources: https://github.com/langfuse/langfuse, https://langfuse.com/integrations/other/claude-code, https://github.com/langfuse/claude-observability-plugin, https://langfuse.com/integrations/frameworks/claude-agent-sdk), LangSmith, Arize Phoenix (OpenInference reference; source-available under the Elastic License 2.0, which Dynatrace and Arize describe as "open source"; Dynatrace completed its acquisition of Arize on October 1, 2026 and says Phoenix "remains available as an open-source project"), OpenObserve, Future AGI. Helicone has been in maintenance mode since Mintlify acquired it on March 3, 2026 (security updates, bug fixes and new models only), so it is not a choice for new setups.
- note: The Phoenix repo README says "This software is licensed under the terms of the Elastic License 2.0 (ELv2)". ELv2 is not an OSI-approved license, so the old "OSS" label was wrong regardless of the acquisition. Mintlify's own announcement lists bug fixes as still shipping, in addition to security updates and new models. The Langfuse part of the line is unchanged.
- source: https://github.com/Arize-ai/phoenix, https://dynatrace.com/news/blog/dynatrace-completes-acquisition-of-arize, https://mintlify.com/blog/mintlify-acquires-helicone
- confidence: [VERIFIED]

### Claude review options: `/code-review` and managed Code Review
- was: Claude `/review`, GitHub PR review action
- now: Claude `/code-review` (alias `/review`, any plan), managed Claude Code Review (Team/Enterprise, GitHub only), GitHub PR review action
- note: The docs now name the local command `/code-review` and say "`/review` is an alias of `/code-review`". The managed Code Review runs on Anthropic infrastructure, posts inline findings plus a "Claude Code Review" check run, and does not approve or block PRs by itself. It is not available with ZDR, HIPAA or CMEK. The other cells in this row still apply.
- source: https://code.claude.com/docs/en/code-review-local, https://code.claude.com/docs/en/code-review
- confidence: [VERIFIED]

## Status changes

### Sentry Seer AI Code Review has been discontinued
- was: **Sentry Seer** (Code Review deprecated; removed December 8, 2026)
- now: **Sentry Seer** (AI Code Review discontinued December 8, 2026; Seer Autofix remains, now on usage-based pricing)
- note: Sentry's help center says "On December 8th, 2026, we will no longer offer AI Code Review." It also says Seer moved all customers to usage-based pricing on the same date, with $5/month of included credit on Sponsored, Team and Business plans. The removal date has now passed, so this row is a discontinued product sitting in a selection table. One getsentry/sentry PR (#127624/#130645 area) suggests some enterprise orgs keep access behind flags, but that is a single code-level source. See "No longer relevant" for the recommendation to delete the row.
- source: https://www.sentry.help/en/articles/18300945-seer-pricing-changes-code-review-deprecation-december-8-2026
- confidence: [VERIFIED]

## New entries
none found

## Could not verify

- **"PreToolUse is the primary security checkpoint" (`[VERIFIED]`, line 22).** I read the hooks primary source (https://code.claude.com/docs/en/hooks). It never calls PreToolUse a security checkpoint. It says a timed-out PreToolUse hook "doesn't block the tool call… so don't count on a stalled hook to act as a gate" (unless `onFailure: "block"`). It also says that because the `if` filter is best-effort, you should "use the permission system rather than a hook to enforce an allow or deny." The primary source doesn't support the bold claim as written, and arguably points to permissions as the primary enforcement layer. Recommend `[DISPUTED]` or rewording by a human. The rest of the hooks bullet (exit codes, `onFailure` versions v2.1.295 / v2.1.328, exempt events) matches the docs exactly.
- **Faros "PRs merged with no review at all +31.3%".** The Faros research page (https://faros.ai/research/ai-acceleration-whiplash) confirms 22K developers, 4K teams, +242.7% incidents per PR, +54% bugs per developer, +861% code churn and "5X" median review time, which is consistent with +441.5%. It does not show the no-review figure. The report PDF could not be text-extracted. Neither confirmed nor contradicted.
- **Bugbot "June 2026 update… ~22% cheaper per run and added a `/review` command and effort levels".** The current billing help page (cursor.com now 308-redirects to https://docs.grok.com/build/agents-window/help/account-and-billing/bugbot-usage-based-billing) and the May 11 blog post confirm the $1.00–1.50/run figure, the May 11 announcement, and migration at the "next billing renewal after June 8th, 2026". They mention neither the 22% reduction nor `/review`. Effort levels (Low/Default/High/Smart) appear in the help page and in the May 11 post itself, so they may not be a June addition.
- **Greptile pricing change.** One comparison site says Greptile switched to usage-based shared prepaid credits on October 22, 2026. I found no Greptile primary source, so it is not added. The file currently makes no Greptile pricing claim.
- No fetched page contained instructions aimed at the agent.

## No longer relevant

- The **Sentry Seer** row in the AI code review table: delete it. Its AI Code Review product was discontinued on 2026-12-08, so it is no longer a selectable reviewer. Seer Autofix is incident debugging, not PR review.
