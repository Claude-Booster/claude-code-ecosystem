# Patch: evidence-ledger.md
verified_against: 2026-12-14
searches_run: 12
verdict: CHANGED

## Changed

none found. Current primary sources still support the model lineup, defaults, minimum versions, per-token pricing, Haiku 5.5's long-prompt price tier, the Sonnet 4.5 retirement and Opus 4.5 deprecation dates, and the API-credit amounts. Sources checked: https://code.claude.com/docs/en/model-config, https://platform.claude.com/docs/en/about-claude/pricing, https://platform.claude.com/docs/en/about-claude/model-deprecations, https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers, https://support.claude.com/en/articles/17154008-monthly-api-credits-for-max-ultra-and-team-plans

## Status changes

### Cursor acquired by SpaceX and renamed Grok Build; Conductor acquired by Meta
- was: **Dated status changes:** Claude Code v2.1.277 AGENTS.md support (2026-09-18); v2.1.89 rate-limit consumption regression (March 2026); BloopAI shutdown (2026-04-10); Gemini CLI individual retirement (2026-06-18); Roo Code archived (May 2026); Factory $200M at $5B (2026-09-15); Cursor acquires Graphite (Dec 2025); Cowork GA (2026-04-09); Channels (2026-03-20, iMessage 2026-03-26); Sonnet 4.5 retired on Anthropic-operated platforms (2026-11-30, still available deprecated on Bedrock `bedrock-runtime`); Opus 4.5 deprecated 2026-11-23, retiring 2027-01-22.
- now: **Dated status changes:** Claude Code v2.1.277 AGENTS.md support (2026-09-18); v2.1.89 rate-limit consumption regression (March 2026); BloopAI shutdown (2026-04-10); Gemini CLI individual retirement (2026-06-18); Roo Code archived (May 2026); Factory $200M at $5B (2026-09-15); Cursor acquires Graphite (Dec 2025); SpaceX completes acquisition of Cursor (2026-08-14); Cursor renamed Grok Build, with the Cursor app becoming the Grok Build desktop app (2026-11-30; `@Cursor` mentions in integrations replaced by `@Build` from 2026-12-07); Meta acquires Conductor, Conductor Cloud shut down 2026-11-20, local app winding down in early 2027 [REPORTED]; Cowork GA (2026-04-09); Channels (2026-03-20, iMessage 2026-03-26); Sonnet 4.5 retired on Anthropic-operated platforms (2026-11-30, still available deprecated on Bedrock `bedrock-runtime`); Opus 4.5 deprecated 2026-11-23, retiring 2027-01-22.
- note: The bundle names Cursor as a live tool. The product still works, but anything that says "Cursor" now points to a brand that no longer exists. SpaceX's announcement says the IDE, agent sessions and third-party models work as before. Secondary coverage disagrees on whether OpenAI models stay available in Grok Build, so that was left out. The Conductor part comes only from trade press (Conductor's own post and TechCrunch were not fetched), so it carries an inline [REPORTED] tag. Other items on this line were rechecked and still hold. Roo Code was archived 2026-05-15. Factory's last reported round is still the 2026-09-15 one; an undated report says Factory bought HumanLayer, which is not added here. The Sonnet 4.5 and Opus 4.5 dates match the deprecations page. Other status checks: obra/superpowers is about 330.7k stars on Star History (2026-12-03), which matches the existing ~331k entry. Serena shows no sign of being archived.
- source: https://grok.com/news/cursor-is-now-grok-build ; https://cursor.com/blog/joining-spacex ; https://aibusiness.com/generative-ai/meta-s-conductor-deal-enterprise-ai-coding-workflows-deadline
- confidence: [VERIFIED]

## New entries

### Conductor (Meta acquisition, cloud shutdown)
- Included in the line-80 replacement under Status changes, so the same line doesn't get two competing edits. Tagged [REPORTED] inline; source: https://aibusiness.com/generative-ai/meta-s-conductor-deal-enterprise-ai-coding-workflows-deadline
- Why it belongs: Conductor is a widely used tool for running several Claude Code agents in parallel. Its hosted service shut down on a fixed date, which is the "dead tool presented as live" risk this file exists to prevent.

## Could not verify

- **Start date of the API credits (line 70, "since 2026-10-07"):** The current platform docs page and the support article confirm the amounts, the Team pooling and $500 cap, no rollover, and that Free, Pro and Enterprise are not eligible. Neither gives a start date; the support article only says "We're rolling out API credits over a few days." Only the date is unconfirmed; the rest of the clause holds.
- **Whether the API credits cover `claude -p`:** Two Anthropic pages read differently. The platform docs page's summary table lists "Doesn't cover: Claude Code" without mentioning `-p`. The support article (17154008) says credits cover "`claude -p` and the Claude Agent SDK when you run them yourself with an API key from your linked Claude Console organization." It also says runs started by the GitHub Action, an IDE extension or the desktop app don't count, even with `-p`. The support article is the more specific source and matches the ledger, so no edit is proposed. A reviewer may want to add the GitHub Action / IDE / desktop exclusion.
- **Augment's "#1 on SWE-Bench Pro" (line 52):** The current standing still can't be confirmed. Aggregator leaderboards disagree badly: llm-stats lists Fable 5.2 first at 0.930, llmlearner lists Opus 5 at 99.4% on a "V2" set, and Quesma's verified agent chart lists Blitzy at 66.5%. None of these is the official Scale leaderboard. The line already says "current standing not re-confirmed," so no edit.
- **No new Claude Code CVEs after CVE-2026-88968:** No Claude Code advisory dated after 2026-11-09 turned up. CVE-2026-88066 (CVSS 7.5) affects Claude Desktop on Windows, not Claude Code, and was found only on an aggregator (strix.ai), so it was not added. The GitLab advisory still shows CVSS 3.1 8.8, published 2026-11-09, so the existing [DISPUTED] severity and date entries for CVE-2026-88968 stay as written.
- No fetched page contained instructions aimed at the agent.

## No longer relevant

none found
