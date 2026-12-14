# Patch: gates-and-observability.md
verified_against: 2026-12-14
searches_run: 15
verdict: CHANGED

## Changed

### Claude's built-in review options
- was: Claude `/review`, GitHub PR review action
- now: Claude `/code-review` (`/review` is an alias), managed Code Review for Team and Enterprise on GitHub, Claude in your own CI via GitHub Actions
- note: According to the docs, `/code-review` is now the main command and `/review` is an alias. Anthropic's managed multi-agent Code Review service launched March 9, 2026, which is before the last verification, but the file never mentioned it. It runs on Anthropic infrastructure. It is not available to organizations using ZDR, HIPAA or CMEK. One secondary source (unite.ai) says it went generally available on October 15, 2026. A second source could not confirm that date, so it is left out.
- source: https://code.claude.com/docs/en/code-review-local
- confidence: [VERIFIED]

## Status changes

### Sentry Seer Code Review was removed
- was: **Sentry Seer** (Code Review deprecated; removed December 8, 2026)
- now: **Sentry Seer** (Code Review removed December 8, 2026; Seer now offers only Autofix and Seer Agent, not PR review)
- note: The removal date has now passed. Sentry's notice says "On December 8th, 2026, we will no longer offer AI Code Review" and tells users to take it out of CI. The old docs page for Seer Code Review now shows only Autofix and Seer Agent. A tool that no longer exists still has a row in the selection table, so this row should be deleted. See "No longer relevant".
- source: https://www.sentry.help/en/articles/18300945-seer-pricing-changes-code-review-deprecation-december-8-2026
- confidence: [VERIFIED]

### Helicone changed owners a second time (Experiential Labs, December 2026)
- was: **Backends in use:** Langfuse (acquired by ClickHouse January 2026, core MIT-licensed, with `ee/` directories under a separate commercial Enterprise License; Langfuse Cloud or self-hosted; OpenTelemetry-based SDK that ingests OTLP traces; Langfuse's own Claude Code plugin, Stop and SessionEnd hooks that convert the session transcript into traces, plus OpenInference `ClaudeAgentSDKInstrumentor`; sources: https://github.com/langfuse/langfuse, https://langfuse.com/integrations/other/claude-code, https://github.com/langfuse/claude-observability-plugin, https://langfuse.com/integrations/frameworks/claude-agent-sdk), LangSmith, Arize Phoenix (OSS OpenInference reference; Dynatrace completed its acquisition of Arize on October 1, 2026, and Arize continues to support Phoenix as open source), OpenObserve, Future AGI. Helicone has been in maintenance mode since Mintlify acquired it on March 3, 2026 (security fixes and new models only), so it is not a choice for new setups.
- now: **Backends in use:** Langfuse (acquired by ClickHouse January 2026, core MIT-licensed, with `ee/` directories under a separate commercial Enterprise License; Langfuse Cloud or self-hosted; OpenTelemetry-based SDK that ingests OTLP traces; Langfuse's own Claude Code plugin, Stop and SessionEnd hooks that convert the session transcript into traces, plus OpenInference `ClaudeAgentSDKInstrumentor`; sources: https://github.com/langfuse/langfuse, https://langfuse.com/integrations/other/claude-code, https://github.com/langfuse/claude-observability-plugin, https://langfuse.com/integrations/frameworks/claude-agent-sdk), LangSmith, Arize Phoenix (OSS OpenInference reference; Dynatrace completed its acquisition of Arize on October 1, 2026, and Arize continues to support Phoenix as open source), OpenObserve, Future AGI. Helicone went into maintenance mode after Mintlify acquired it on March 3, 2026. `[VENDOR]` Experiential Labs then acquired it in December 2026 and says it will maintain the platform for existing customers while moving it onto Experiential's own infrastructure, so it is still not a choice for new setups.
- note: The acquirer's own post says it will "continue to maintain the platform for existing customers" and migrate hostnames "over the next couple of months." Existing keys, SDKs and base URLs keep working. Dealroom dated its report December 6, 2026. The only sources are the acquirer's announcement and one aggregator, so the tag is [VENDOR]. Nothing indicates new feature work on Helicone itself. Experiential's own roadmap is a separate open-source gateway. All other parts of this line checked out: Arize/Dynatrace (Dynatrace's post was published October 1, 2026 and says Phoenix "remains available as an open-source project"), Langfuse/ClickHouse, and the Langfuse plugin repo, which is still active and not archived.
- source: https://experientiallabs.ai/blog/observability-and-helicone
- confidence: [VENDOR]

## New entries
none found. Claude Code Review is covered above under "Changed". Other November 2026 launches turned up, such as "Claude Ship", CodeRabbit Verify (beta) and Copilot code review GA for Azure Repos. Each had only a single secondary source, so none clears the bar. See "Could not verify".

## Could not verify

- **"PreToolUse is the primary security checkpoint" (tagged `[VERIFIED]`):** The hooks docs never use this phrase. They say PreToolUse fires "before a tool call executes. Can block it." They also warn that a hook's `if` filter is best-effort and that allow/deny enforcement should use the permission system. Nothing contradicts the claim, but it is the bundle's own framing and the primary source does not state it. A human should decide whether to keep the `[VERIFIED]` tag or soften the wording to "hooks plus permissions."
- **Bugbot per-run cost:** The help page now lives at docs.grok.com and still says "$1.00–$1.50" per run. It also confirms the June 8, 2026 renewal transition and four effort levels (Low/Default/High/Smart). A forum thread from October 15, 2026, titled "Bugbot price hike, +135%", reports the blended per-token rate going from $0.73 to $1.72. A reply that I could not confirm came from staff says per-review cost "has stayed in roughly the same range since June." No independent per-run figure exists, so the existing `[VENDOR]` tag stands. Source: https://forum.cursor.com/t/bugbot-price-hike-135/174859
- **Claude Code Review GA date:** Only unite.ai reports GA on October 15, 2026. TechCrunch (March 9, 2026) describes a research preview. The current docs page gives no status label.
- **"Claude Ship" (November 23, 2026), Copilot code review GA on Azure Repos (November 20, 2026), CodeRabbit Verify beta (November 18, 2026):** Each appeared only in secondary or aggregator results. I did not confirm any of them from a primary source.
- **Greptile / CodeRabbit / Graphite status:** I found no reports dated after 2026-10-12 of either company shutting down, being acquired or renaming. Funding reports for Greptile conflict ($50M Series B in October 2026 vs $40M in August 2026, both from aggregators), and the file does not cite either figure. Nothing found on Graphite since the Grok Build rename. The file's line "No 2026 report of Graphite or Graphite Agent shutting down was found" still holds.
- **Arize closing date:** Dynatrace's "completes acquisition" post is dated October 1, 2026 but gives no explicit closing date. An HPCwire copy of the release is dated October 2, 2026. This is consistent with the file, so no change.

Verified unchanged:
- Exit-code and `onFailure` semantics, including v2.1.295 and v2.1.328 and the excluded events.
- All OpenTelemetry claims, including v2.1.179 and `prompt.id` being event-only.
- The Cursor → Grok Build timeline (closed August 14, renamed November 30, 2026).
- Anthropic's June 16, 2026 study figures (28–33%, 19% vs 5–7%, ~400k sessions, ~235k users).
- All five Faros metrics (+441.5%, +242.7%, +54%, +861%, +31.3%; 22K developers / 4K teams).
- The Signal65 precision figures.

No fetched page contained instructions aimed at the agent.

## No longer relevant
- **The Sentry Seer table row** (`| **Sentry Seer** (Code Review deprecated; removed December 8, 2026) | strongest on high/critical severity | narrow | production-incident focus |`): delete it. The product it describes was removed on December 8, 2026, and a selection table should not list a tool nobody can pick anymore.
