# Patch: gates-and-observability.md
verified_against: 2026-12-14
searches_run: 13
verdict: CHANGED

## Changed

### Helicone changed owners again
- was: **Backends in use:** Langfuse (acquired by ClickHouse January 2026, core MIT-licensed, with `ee/` directories under a separate commercial Enterprise License; Langfuse Cloud or self-hosted; OpenTelemetry-based SDK that ingests OTLP traces; Langfuse's own Claude Code plugin, Stop and SessionEnd hooks that convert the session transcript into traces, plus OpenInference `ClaudeAgentSDKInstrumentor`; sources: https://github.com/langfuse/langfuse, https://langfuse.com/integrations/other/claude-code, https://github.com/langfuse/claude-observability-plugin, https://langfuse.com/integrations/frameworks/claude-agent-sdk), LangSmith, Arize Phoenix (OSS OpenInference reference; Dynatrace completed its acquisition of Arize on October 1, 2026, and Arize continues to support Phoenix as open source), OpenObserve, Future AGI. Helicone has been in maintenance mode since Mintlify acquired it on March 3, 2026 (security fixes and new models only), so it is not a choice for new setups.
- now: **Backends in use:** Langfuse (acquired by ClickHouse January 2026, core MIT-licensed, with `ee/` directories under a separate commercial Enterprise License; Langfuse Cloud or self-hosted; OpenTelemetry-based SDK that ingests OTLP traces; Langfuse's own Claude Code plugin, Stop and SessionEnd hooks that convert the session transcript into traces, plus OpenInference `ClaudeAgentSDKInstrumentor`; sources: https://github.com/langfuse/langfuse, https://langfuse.com/integrations/other/claude-code, https://github.com/langfuse/claude-observability-plugin, https://langfuse.com/integrations/frameworks/claude-agent-sdk), LangSmith, Arize Phoenix (OSS OpenInference reference; Dynatrace completed its acquisition of Arize on October 1, 2026, and Arize continues to support Phoenix as open source), OpenObserve, Future AGI. Helicone went into maintenance mode after Mintlify acquired it on March 3, 2026 (security fixes and new models only). Experiential Labs then acquired it in December 2026 and is moving it onto Experiential's own infrastructure. Experiential says it will keep the platform running for existing customers but has announced no new Helicone features, so Helicone is not a choice for new setups.
- note: This is Helicone's second owner change in 2026. Experiential's post is dated only "December 2026". Dealroom reported the deal on December 6, 2026, and says endpoints, keys, SDKs and headers keep working, EU traffic stays on Helicone's EU stack, and terms were not disclosed. Only the Helicone sentence changes; the Langfuse/Phoenix text is untouched. The Phoenix license question is under Could not verify.
- source: https://www.experientiallabs.ai/blog/observability-and-helicone
- confidence: [VENDOR]

### Claude local review command is now `/code-review`
- was: Claude `/review`, GitHub PR review action
- now: Claude `/code-review` (alias `/review`), GitHub PR review action
- note: The docs say "`/review` is an alias of `/code-review`." The old name still works, but the docs now use `/code-review`.
- source: https://code.claude.com/docs/en/code-review-local
- confidence: [VERIFIED]

## Status changes
none found

The Cursor→Grok Build rename (November 30, 2026), Sentry Seer Code Review removal (December 8, 2026) and Dynatrace–Arize close (October 1, 2026) are already in the file. Hook and OpenTelemetry claims match both primary sources word for word on the points the file makes: exit codes, `onFailure` versions v2.1.295 and v2.1.328 and its excluded events, span tree, env vars, `CLAUDE_CODE_OTEL_DIAG_STDERR` v2.1.179, `options.env` replacement, console exporter, and the end-user identity audit events.

## New entries

### Claude Code Review (managed PR review), new table row
- was: (absent)
- now: | **Claude Code Review** (managed; GA October 15, 2026; Team/Enterprise, GitHub only) | several agents in parallel plus a verification step that drops false positives; findings ranked by severity; Quick/Standard/Deep review levels | token-billed per review; not available with ZDR, HIPAA config or CMEK; doesn't build or run code | Claude Team/Enterprise orgs on GitHub wanting a dedicated reviewer without another vendor |
- note: The proposed row is written in full so the cells can be checked. The cells are vendor-documented. Secondary coverage (unite.ai) gives preview-era costs of about $15–25 per review. That figure is not in Anthropic's docs and is left out.
- source: https://code.claude.com/docs/en/code-review ; https://claude.com/blog/code-review-is-now-generally-available
- confidence: [VENDOR]
- why it clears the bar: This is a first-party PR reviewer from the same vendor as the platform this bundle covers. It went GA three days after the last verification. The existing "Claude `/review`" row says "not a substitute for a dedicated reviewer", which no longer covers what Anthropic offers.

## Could not verify

- **Bugbot per-run cost (~$1.00–1.50/run).** Bugbot docs have moved: docs.cursor.com/bugbot/pricing → cursor.com/docs → docs.grok.com/build/agents-window/bugbot. The current page confirms usage-based billing ("pricing changed with the May 2026 pricing update"), effort levels (Low/Default/High/Smart) and `/review-bugbot`/`/review` skills. It gives no per-run rate and points to grok.com/pricing, which I did not confirm. Third-party blogs (eesel.ai, techjacksolutions, December 2026) say Bugbot now comes bundled in Grok Build Premium and higher tiers, and that Plus excludes it. Both are aggregators with no primary confirmation. The $1.00–1.50 figure should become [DISPUTED] or be re-sourced from grok.com/pricing.
- **Arize Phoenix "open source".** The arize-ai/phoenix repository says: "This software is licensed under the terms of the Elastic License 2.0 (ELv2)". ELv2 is source-available, not an OSI-approved open-source license. Dynatrace's acquisition announcement and the file both call Phoenix "open source", and TheNewStack calls it "source-available". The repository license supports "source-available", while the vendor's description says "open source". On merge, this becomes [DISPUTED] with both descriptions.
- **Sentry Seer row.** Removal is supported only by absence. docs.sentry.io/product/ai-in-sentry/seer/code-review and the suggested-fix page (last_updated 2026-12-08) no longer mention Code Review and describe only Autofix and Seer Agent. The main Seer docs page in search snippets still listed "AI Code Review". I found no post-December-8 announcement from Sentry confirming the removal.
- **Faros "Bugs per developer +54%".** The Faros landing page leads with "+28% bugs per PR", a different metric. I did not open the PDF (pages.faros.ai/hubfs/AI_Engineering_Report_2026_The_Acceleration_Whiplash_Faros.pdf) to confirm the per-developer figure. The other rows are consistent with the landing page: 5X review time ≈ +441.5%, 3X incidents/PR ≈ +242.7%, churn +861%.
- **Claude Code Review GA date.** One thin source (emergent.sh) dates a launch to November 17, 2026. Anthropic's own post gives October 15, 2026, which I used.
- No fetched page contained instructions aimed at the agent.

## No longer relevant

- **Sentry Seer table row** (`| **Sentry Seer** (Code Review deprecated; removed December 8, 2026) | strongest on high/critical severity | narrow | production-incident focus |`): delete it. The removal date has passed, and a selection table should not list a product that can no longer be chosen. A one-line note elsewhere is enough if the history matters.

Sources:
- [Claude Code hooks docs](https://code.claude.com/docs/en/hooks)
- [Agent SDK observability docs](https://code.claude.com/docs/en/agent-sdk/observability)
- [Claude Code Review docs](https://code.claude.com/docs/en/code-review)
- [Claude `/code-review` docs](https://code.claude.com/docs/en/code-review-local)
- [Code Review is now generally available](https://claude.com/blog/code-review-is-now-generally-available)
- [Experiential Labs on Helicone](https://www.experientiallabs.ai/blog/observability-and-helicone)
- [Dealroom: Experiential Labs acquires Helicone](https://dealroom.co/news/179168-experiential-labs-acquires-llm-observability-startup-helicone/)
- [Grok Build Bugbot docs](https://docs.grok.com/build/agents-window/bugbot)
- [arize-ai/phoenix](https://github.com/arize-ai/phoenix)
- [Dynatrace completes acquisition of Arize](https://dynatrace.com/news/blog/dynatrace-completes-acquisition-of-arize)
- [Sentry Seer code review docs](https://docs.sentry.io/product/ai-in-sentry/seer/code-review)
- [Sentry suggested-fix docs](https://docs.sentry.io/product/issues/issue-details/suggested-fix/)
- [Anthropic: Agentic coding and persistent returns to expertise](https://www.anthropic.com/research/claude-code-expertise)
- [Faros AI: Acceleration Whiplash](https://faros.ai/research/ai-acceleration-whiplash)
- [TheNewStack: SpaceX renames Cursor to Grok Build](https://thenewstack.io/spacex-cursor-grok-build/)
- [langfuse/claude-observability-plugin](https://github.com/langfuse/claude-observability-plugin)
