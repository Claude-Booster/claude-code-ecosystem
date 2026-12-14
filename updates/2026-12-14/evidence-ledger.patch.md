# Patch: evidence-ledger.md
verified_against: 2026-12-14
searches_run: 12
verdict: CHANGED

## Changed

### Augment SWE-Bench Pro claim: benchmark now rated flawed
- was: **Augment:** #1 on SWE-Bench Pro (Auggie 51.8% on the 731-task public set, February 2026, all top agents on Opus 4.5). Self-reported; current standing not re-confirmed.
- now: **Augment:** #1 on SWE-Bench Pro (Auggie 51.8% on the 731-task public set, February 2026, all top agents on Opus 4.5). Self-reported; current standing not re-confirmed. Epoch AI's review (2026-09-01) rates SWE-Bench Pro itself "Flawed," citing an OpenAI audit (2026-07-08) estimating ~30% or more of tasks are broken `[REPORTED]`.
- note: The review is dated before the last verification, but the ledger doesn't mention it yet. It weakens any ranking based on SWE-Bench Pro, not just Augment's. No newer self-reported Augment result was found. Augment's 2026-02-04 post (augmentcode.com/blog/auggie-tops-swe-bench-pro) is still the latest one.
- source: https://epoch.ai/benchmarks/swe-bench-pro/review
- confidence: [REPORTED]

## Status changes

### Factory acquisitions (HumanLayer, Typedef)
- was: **Dated status changes:** Claude Code v2.1.277 AGENTS.md support (2026-09-18); v2.1.89 rate-limit consumption regression (March 2026); BloopAI shutdown (2026-04-10); Gemini CLI individual retirement (2026-06-18); Roo Code archived (May 2026); Factory $200M at $5B (2026-09-15); Cursor acquires Graphite (Dec 2025); Cowork GA (2026-04-09); Channels (2026-03-20, iMessage 2026-03-26); Sonnet 4.5 retired on Anthropic-operated platforms (2026-11-30, still available deprecated on Bedrock `bedrock-runtime`); Opus 4.5 deprecated 2026-11-23, retiring 2027-01-22.
- now: **Dated status changes:** Claude Code v2.1.277 AGENTS.md support (2026-09-18); v2.1.89 rate-limit consumption regression (March 2026); BloopAI shutdown (2026-04-10); Gemini CLI individual retirement (2026-06-18); Roo Code archived (May 2026); Factory $200M at $5B (2026-09-15); Factory acquires Typedef (2026-10-30) and HumanLayer (2026-11-04) `[VENDOR]`; Cursor acquires Graphite (Dec 2025); Cowork GA (2026-04-09); Channels (2026-03-20, iMessage 2026-03-26); Sonnet 4.5 retired on Anthropic-operated platforms (2026-11-30, still available deprecated on Bedrock `bedrock-runtime`); Opus 4.5 deprecated 2026-11-23, retiring 2027-01-22.
- note: The post titles and dates come from Factory's own news index ("HumanLayer is joining Factory," 04 NOV 2026; "Factory Acquires Typedef," 30 OCT 2026), so the tag is [VENDOR]. Secondary coverage also reports two things I didn't check against a primary source: HumanLayer's hosted service gets at least a 30-day transition, and the product is being open-sourced. The New Stack's article returned HTTP 403. factory.ai now redirects (308) to factory.com. The rest of this line checked out: Sonnet 4.5 and Opus 4.5 dates match the deprecations page, and Gemini CLI and Roo Code status match current sources.
- source: https://factory.com/news
- confidence: [VENDOR]

## New entries
none found

## Could not verify

### Official plugin marketplace size ("~100 curated")
The ledger row says "~100 curated; 'thousands' third-party" and calls the ~100 figure "firmer." I couldn't find a primary count:
- The `anthropics/claude-plugins-official` repo page doesn't state a plugin count, and the directory listings couldn't be expanded.
- Third-party counts disagree and are all older than this refresh: ~101 (May 2026 talk-prep page), 144 (tracker dated 2026-04-21) and "200+" (designrevision.com, July 2026).

None of these is a primary source, so I made no change. The "~100 curated is firmer" wording is probably stale. Someone should count the entries in the repo's `plugins/` and `external_plugins/` directories, or check the `/plugin` Discover tab.

## No longer relevant
none
