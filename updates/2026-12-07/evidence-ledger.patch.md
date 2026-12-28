I checked the primary sources and tool status. Here is the patch.

# Patch: evidence-ledger.md
verified_against: 2026-12-07
searches_run: 13
verdict: CHANGED

## Changed
none found

## Status changes

### Augment / Auggie assets sold to Harness
- was: **Augment:** #1 on SWE-Bench Pro (Auggie 51.8% on the 731-task public set, February 2026, all top agents on Opus 4.5). Self-reported; current standing not re-confirmed.
- now: **Augment:** #1 on SWE-Bench Pro (Auggie 51.8% on the 731-task public set, February 2026, all top agents on Opus 4.5). Self-reported; current standing not re-confirmed. Auggie CLI, Cosmos and the Code Context Engine were sold to Harness on 2026-10-08, and their team moved to Harness, so this claim describes a product Augment no longer owns.
- note: Augment's post calls this a sale of "select assets", not an acquisition of the company. It doesn't say what happens to Augment's remaining products. Harness plans to rebrand Cosmos as the "Harness Cosmos Software Factory Agent" (SD Times). I found no newer SWE-Bench Pro standing for Auggie. The only 2026 leaderboard figures I found are on a third-party page that contradicts itself, so the standing stays unconfirmed.
- source: https://augmentcode.com/blog/augment-code-next-chapter ; https://sdtimes.com/software-factory/harness-acquires-augment-code-assets-to-advanced-autonomous-sdlc/
- confidence: [VENDOR]

### Dated status changes: add Augment → Harness
- was: **Dated status changes:** Claude Code v2.1.277 AGENTS.md support (2026-09-18); v2.1.89 rate-limit consumption regression (March 2026); BloopAI shutdown (2026-04-10); Gemini CLI individual retirement (2026-06-18); Roo Code archived (May 2026); Factory $200M at $5B (2026-09-15); Cursor acquires Graphite (Dec 2025); Cowork GA (2026-04-09); Channels (2026-03-20, iMessage 2026-03-26); Sonnet 4.5 retired on Anthropic-operated platforms (2026-11-30, still available deprecated on Bedrock `bedrock-runtime`); Opus 4.5 deprecated 2026-11-23, retiring 2027-01-22.
- now: **Dated status changes:** Claude Code v2.1.277 AGENTS.md support (2026-09-18); v2.1.89 rate-limit consumption regression (March 2026); BloopAI shutdown (2026-04-10); Gemini CLI individual retirement (2026-06-18); Roo Code archived (May 2026); Factory $200M at $5B (2026-09-15); Harness acquires Augment's Auggie CLI, Cosmos and Code Context Engine (2026-10-08); Cursor acquires Graphite (Dec 2025); Cowork GA (2026-04-09); Channels (2026-03-20, iMessage 2026-03-26); Sonnet 4.5 retired on Anthropic-operated platforms (2026-11-30, still available deprecated on Bedrock `bedrock-runtime`); Opus 4.5 deprecated 2026-11-23, retiring 2027-01-22.
- note: The Sonnet 4.5 and Opus 4.5 dates on this line match the deprecations page exactly. The Roo Code entry is still correct: shutdown 2026-05-15, repo archived.
- source: https://augmentcode.com/blog/augment-code-next-chapter
- confidence: [VENDOR]

## New entries

### CVE-2026-86063 (plugin commit-SHA pin bypass)
- was: **CVEs:** CVE-2025-59536 (malicious hooks via repo `.claude/settings.json`), CVE-2026-21852 (API key exfiltration via `ANTHROPIC_BASE_URL`), CVE-2026-88968 (macOS Edit-tool TOCTOU symlink race letting code inside the Bash sandbox write outside the workspace, fixed in v2.1.251; severity [DISPUTED]: CVSS v4.0 7.7 in Anthropic's GHSA-5xjx-9qx6-jcrv vs CVSS v3.1 8.8 in the GitLab advisory database; publication date [DISPUTED]: 2026-10-26 GHSA, 2026-11-03 CVE record, 2026-11-09 GitLab).
- now: **CVEs:** CVE-2025-59536 (malicious hooks via repo `.claude/settings.json`), CVE-2026-21852 (API key exfiltration via `ANTHROPIC_BASE_URL`), CVE-2026-86063 (plugin install checked out a marketplace's pinned commit SHA without verifying it, so a pinned plugin could install attacker-controlled code, fixed in v2.1.179; severity [DISPUTED]: CVSS v4.0 7.7 in Anthropic's GHSA-pq7j-f95f-qfcv vs CVSS v3.1 8.8 in the GitLab advisory database; publication date [DISPUTED]: 2026-10-09 GHSA, 2026-10-15 GitLab), CVE-2026-88968 (macOS Edit-tool TOCTOU symlink race letting code inside the Bash sandbox write outside the workspace, fixed in v2.1.251; severity [DISPUTED]: CVSS v4.0 7.7 in Anthropic's GHSA-5xjx-9qx6-jcrv vs CVSS v3.1 8.8 in the GitLab advisory database; publication date [DISPUTED]: 2026-10-26 GHSA, 2026-11-03 CVE record, 2026-11-09 GitLab).
- note: Why it belongs here: it's a High-severity Claude Code advisory published after 2026-10-12. It hits the plugin marketplace's supply-chain trust model directly, since SHA pinning is the documented defense. The bundle already lists the comparable CVE-2026-88968. Severity and date are tagged [DISPUTED] the same way that entry is.
- source: https://github.com/anthropics/claude-code/security/advisories/GHSA-pq7j-f95f-qfcv ; https://advisories.gitlab.com/npm/@anthropic-ai/claude-code/CVE-2026-86063/
- confidence: [VERIFIED]

## Could not verify

- **"since 2026-10-07" start date for the plan API credits (line 70).** The platform doc and the Help Center article both confirm the amounts ($100 Max, $200 Ultra, $20/$100 per Team seat, pooled and capped at $500), no rollover, and that Free, Pro and Enterprise aren't eligible. Neither page gives a start date; the Help Center only says "We're rolling out API credits over a few days." The `claude -p` coverage needs a note. The Help Center article supports the file's wording: covered only with an API key from the linked Console org, not when signed in with a plan. But the platform doc's summary table lists "Doesn't cover: Claude Code" with no `claude -p` exception. I read these as compatible, because `claude -p` with an API key is billed as Agent SDK usage. A reviewer may still want to word the line carefully. Sources: https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers, https://support.claude.com/en/articles/17154008-monthly-api-credits-for-max-ultra-and-team-plans
- **Augment SWE-Bench Pro standing (line 52).** Scale's leaderboard page in search results showed only the September 2025 launch snapshot. A morphllm.com page reports other 2026 leaders, but it has inconsistent dates and names models I can't verify, so I didn't use it.
- **Factory acquisitions after the funding round (HumanLayer, Typedef).** Only aggregator and tear-sheet sources, and they disagree on the date (October vs November 2026). These aren't in the file and I'm not proposing them.
- **Claude Code v2.1.333/v2.1.334 (around 2026-12-01) breaking change to multi-value `--allowedTools`/`--tools` arguments.** Only third-party changelogs, which disagree on the version number. I'm not proposing it. The official model-config page does confirm the 400K auto-compact default from v2.1.334, which belongs in a CLI-features file, not this ledger.
- No fetched page contained instructions aimed at the agent.

## No longer relevant
none found

**Checked and unchanged:**
- **Model lineup, defaults and pricing (lines 33–34, 61):** match the model-config docs, including the Foundry default moving to Sonnet 5.5 at v2.1.332. Pricing for every listed model, including both Haiku 5.5 tiers, matches the pricing page.
- **Retirements:** Sonnet 4.5 and Opus 4.5 dates match the deprecations page.
- **CVE-2026-88968:** details match.
- **obra/superpowers stars:** Star History shows 330.7k on 2026-12-03, consistent with the existing ~331k entry.
- **Tool status:** Serena is still active (no archive found), Ruflo is still active (latest coverage I found is July 2026), and there's no Greptile or CodeRabbit status change.

Sources:
- https://code.claude.com/docs/en/model-config
- https://platform.claude.com/docs/en/about-claude/model-deprecations
- https://platform.claude.com/docs/en/about-claude/pricing
- https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers
- https://support.claude.com/en/articles/17154008-monthly-api-credits-for-max-ultra-and-team-plans
- https://augmentcode.com/blog/augment-code-next-chapter
- https://sdtimes.com/software-factory/harness-acquires-augment-code-assets-to-advanced-autonomous-sdlc/
- https://github.com/anthropics/claude-code/security/advisories/GHSA-pq7j-f95f-qfcv
- https://advisories.gitlab.com/npm/@anthropic-ai/claude-code/CVE-2026-86063/
- https://advisories.gitlab.com/npm/@anthropic-ai/claude-code/CVE-2026-88968/
- https://www.star-history.com/obra/superpowers
- https://roocode.com/blog/sunsetting-roo-code-extension-cloud-and-router
- https://www.faros.ai/blog/ai-speed-trap-takeaways
