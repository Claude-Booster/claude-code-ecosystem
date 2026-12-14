I found no sourced corrections of substance, so the verdict is CHANGED only because of two star-count refreshes and one claim that should become `[DISPUTED]`. Conductor's shutdown terms, the API-credit amounts and the subscription-billing wording all match current sources.

# Patch: orchestration.md
verified_against: 2026-12-14
searches_run: 9
verdict: CHANGED

## Changed

### GitHub Spec Kit star count
- was: ~153k
- now: ~155k
- note: The repo page shows 155.5k stars, no archive notice and no release listed. Other star counts have drifted only slightly and are still within the "~" approximation: OpenSpec 77.0k (file says ~76k), BMAD-METHOD 56.7k (~56k), GSD 12.2k (~12.1k), SuperClaude 24.0k (~24.0k). None is archived.
- source: https://github.com/github/spec-kit
- confidence: [REPORTED]

### Ruflo star count
- was: **Ruflo** — formerly **Claude Flow**, by Reuven Cohen (rUv). `[VERIFIED]` Renamed January 2026 to avoid Anthropic trademark conflict. SPARC methodology, hive-mind topology, rewritten toward Rust/WASM. ~83k stars `[REPORTED]`.
- now: **Ruflo** — formerly **Claude Flow**, by Reuven Cohen (rUv). `[VERIFIED]` Renamed January 2026 to avoid Anthropic trademark conflict. SPARC methodology, hive-mind topology, rewritten toward Rust/WASM. ~84k stars `[REPORTED]`.
- note: Only the star count changes here; the repo page shows 84.3k stars and is not archived. The rename date and the trademark reason are disputed separately under Could not verify. The current README makes no SWE-bench claim; its only benchmark comparison is against LangGraph, AutoGen and CrewAI. The `[DISPUTED]` paragraph about the fabricated SWE-bench figure is still worth keeping as a warning.
- source: https://github.com/ruvnet/ruflo
- confidence: [REPORTED]

## Status changes
none found

Checked and still accurate:
- **Conductor:** Meta acquisition 2026-11-04, sign-ups stopped, Cloud read-only 2026-11-13 and shut down 2026-11-20, Mac app gets fixes until early 2027 and then user data is deleted. Sources: [TechCrunch](https://techcrunch.com/2026/11/04/meta-acquires-ai-coding-startup-conductor/), [TechRepublic](https://www.techrepublic.com/article/news-meta-conductor-cloud-shutdown-export-projects/).
- **Crystal:** the README still says deprecated in Feb 2026 and replaced by Nimbalyst.
- **Vibe Kanban:** the README says "sunsetting"; the 2026-04-10 shutdown post says it continues as a community-maintained project.
- **Omnara:** the repo describes itself as a self-hostable managed-agent platform, Apache-2.0, with no mobile remote for Claude Code.
- **Still active, not archived:** Claude Squad (last commit around 2026-11-13), Sculptor (MIT, "research preview"), Happy (MIT, E2EE, iOS/Android), Task Master (MIT + Commons Clause), Agent OS (MIT).

## New entries
none found. One search for worktree or parallel-agent managers launched after 2026-10-12 found Worktrunk, Parallel Code, SwarmGit and cctakt. None has a confirmed launch date after the last verification, and none clearly clears the bar.

## Could not verify

### Ruflo rename date and reason
The file says "`[VERIFIED]` Renamed January 2026 to avoid Anthropic trademark conflict."
- **January 2026 plus trademark reason:** one secondary guide says this (https://pasqualepillitteri.it/en/news/774/claude-flow-ruflo-multi-agent-orchestration-guide).
- **February 2026 (v3.5, repo moved 2026-02-27):** this came from a search-result summary that I could not trace to a specific page.
- **Primary sources:** the repo README (https://github.com/ruvnet/ruflo) says only "Claude Flow is now Ruflo," "named by rUv." It gives no date and no trademark reason. https://rywalker.com/research/claude-flow gives no date either.

No primary source supports the `[VERIFIED]` tag on either the date or the motive. Recommend `[DISPUTED]`: "January 2026" vs "February 2026 (v3.5)", with the trademark motive reported only by secondary sources.

### Subscription policy paragraph (checked, holds as written)
The live Agent SDK support article (https://support.claude.com/en/articles/15036540) now has an October 7, 2026 update. It says that when signed in with a plan, "the Claude Agent SDK and `claude -p` still draw from your subscription limits." That update does not mention third-party apps. The June 15 note, which does include third-party apps, is still on the page.

The plan-credit figures match the official page (https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers):
- Max $100, Ultra $200.
- Team $20 per Standard seat and $100 per Premium seat, pooled and capped at $500.
- The credits do not cover Claude Code.
- Free, Pro and Enterprise plans are not eligible.

The existing `[DISPUTED]` tag still fits, so no change is needed. One detail is missing from the file: new subscribers can claim credits only after 7 days on an eligible plan.

### Agent OS "publicly downsized" `[REPORTED]`
The repo page has no notice about downsizing. I did not run a dedicated search for the original report, so the tag stays as it is.

## No longer relevant
- **Terragon row:** it shut down in January 2026, and only an unmaintained snapshot remains. Recommend deleting the row, since the warning has been in place for almost a year.
- **Crystal row:** it was deprecated in February 2026. Recommend reducing it to a one-line pointer to Nimbalyst.
