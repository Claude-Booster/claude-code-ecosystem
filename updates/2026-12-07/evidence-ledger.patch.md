# Patch: evidence-ledger.md
verified_against: 2026-12-07
searches_run: 11
verdict: CHANGED

## Changed
### Anthropic usage study: wrong title and misread metrics
- was: **Anthropic research, June 2026 — "How Claude Code is used in practice"** (~400,000 sessions, 235,000 users, Oct 2025–Apr 2026): 28–33% verified success rate at intermediate+ difficulty; 19% novice abandonment vs 5–7% for others. This is the best-powered study available on the question and is worth citing by name.
- now: **Anthropic research, 2026-06-16 — "Agentic coding and persistent returns to expertise"** (~400,000 interactive sessions, ~235,000 users, Oct 2025–Apr 2026): verified success in 28–33% of intermediate and expert sessions vs 15% of novice sessions; among sessions that hit trouble, 19% of novice sessions end abandoned vs 5–7% at other expertise levels. This is the best-powered study available on the question and is worth citing by name.
- note: The ledger tells readers to cite the study by name, but the title it gives is wrong. "How Claude Code is used in practice" is a phrase from the report's opening line, not its title. Two figures were also misread. The 28–33% band is split by user expertise, not task difficulty. The 19% vs 5–7% abandonment figures only count sessions that hit trouble. The sample size and date range hold up.
- source: https://www.anthropic.com/research/claude-code-expertise
- confidence: [VERIFIED]

## Status changes
none found

## New entries
### Two Claude Code-repo CVEs missing from the CVE list
- was: **CVEs:** CVE-2025-59536 (malicious hooks via repo `.claude/settings.json`), CVE-2026-21852 (API key exfiltration via `ANTHROPIC_BASE_URL`), CVE-2026-88968 (macOS Edit-tool TOCTOU symlink race letting code inside the Bash sandbox write outside the workspace, fixed in v2.1.251; severity [DISPUTED]: CVSS v4.0 7.7 in Anthropic's GHSA-5xjx-9qx6-jcrv vs CVSS v3.1 8.8 in the GitLab advisory database; publication date [DISPUTED]: 2026-10-26 GHSA, 2026-11-03 CVE record, 2026-11-09 GitLab).
- now: **CVEs:** CVE-2025-59536 (malicious hooks via repo `.claude/settings.json`), CVE-2026-21852 (API key exfiltration via `ANTHROPIC_BASE_URL`), CVE-2026-103435 (write-time symlink TOCTOU letting anyone with workspace write access redirect Claude Code's file writes outside the project, fixed in v2.1.129; CVSS v4.0 7.7, GHSA-5j29-h97v-84ch, published 2026-10-05), CVE-2026-88968 (macOS Edit-tool TOCTOU symlink race letting code inside the Bash sandbox write outside the workspace, fixed in v2.1.251; severity [DISPUTED]: CVSS v4.0 7.7 in Anthropic's GHSA-5xjx-9qx6-jcrv vs CVSS v3.1 8.8 in the GitLab advisory database; publication date [DISPUTED]: 2026-10-26 GHSA, 2026-11-03 CVE record, 2026-11-09 GitLab), CVE-2026-88066 (Claude Desktop on Windows ran `git.exe` without an absolute path, so a malicious `git.exe` in an opened project executed; fixed in Desktop 1.8089.0; CVSS v4.0 7.5, GHSA-4p2j-qj3c-6x84, published 2026-10-13).
- note: CVE-2026-88066 is new since the last check (published 2026-10-13). CVE-2026-103435 was published 2026-10-05, a week before the last check, so the earlier run missed it rather than it being new. It is the earlier sibling of CVE-2026-88968 (same TOCTOU symlink class). I checked the CVE numbers, CVSS scores, dates and fixed versions on Anthropic's GHSA pages. GitHub's advisory list has 4 pages; I only read page 1, so this list may be incomplete.
- source: https://github.com/anthropics/claude-code/security/advisories/GHSA-5j29-h97v-84ch , https://github.com/anthropics/claude-code/security/advisories/GHSA-4p2j-qj3c-6x84
- confidence: [VERIFIED]
- argument: The file already tracks Claude Code CVEs as verified primary sources. Both are rated High, both are in the anthropics/claude-code advisory feed, and one is in the same bug class as a CVE already listed.

## Could not verify
- **CVE-2026-103012** (managed policy skipped when a stored API key took precedence over enterprise sign-in). Only a Safeguard blog post and a Wiz database stub mention it. I didn't find it on page 1 of the GitHub advisory list and didn't open a GHSA for it. I left it out of the patch.
- **"Cursor acquires Graphite (Dec 2025)".** The definitive agreement was announced 2025-12-19 (TechCrunch, Fortune, Cursor blog). None of my results confirmed the deal closed. As written, the line is accurate about the announcement but doesn't say whether it completed.
- **Ruflo 84.8% SWE-bench.** The ledger already treats this as self-reported. One AlphaSignal Substack analysis says the repo's `simulate_benchmarks.py` generates results with `random.uniform` noise around hardcoded base rates. That would make the number synthesized, not just unreproduced. I didn't check this in the repo myself. If confirmed, it could move the claim to [DISPUTED]. The project itself is active (npm `claude-flow` 3.77.1); it isn't archived.
- **API credits and `claude -p`.** The platform doc lists "Claude Code" as not covered. Help Center article 17154008 says `claude -p` is covered only when run with an API key from the linked Console organization. That matches the ledger, so I made no change, but the two pages read differently. A search summary also claimed a Pro tier at $20 and per-user, non-pooled Team credits. Both primary pages contradict that (Pro isn't eligible; Team credits are pooled with a $500 cap), so I disregarded it.
- **Augment SWE-Bench Pro #1.** I found no newer primary standing. Scale's standardized leaderboard reportedly doesn't list Augment's custom-scaffold 51.8%. The ledger's "current standing not re-confirmed" still fits.
- No fetched page contained instructions aimed at an AI agent.

## No longer relevant
none

Sources:
- https://code.claude.com/docs/en/model-config
- https://platform.claude.com/docs/en/about-claude/model-deprecations
- https://platform.claude.com/docs/en/about-claude/pricing
- https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers
- https://support.claude.com/en/articles/17154008
- https://www.anthropic.com/research/claude-code-expertise
- https://github.com/anthropics/claude-code/security/advisories
- https://github.com/anthropics/claude-code/security/advisories/GHSA-5xjx-9qx6-jcrv
- https://github.com/anthropics/claude-code/security/advisories/GHSA-4p2j-qj3c-6x84
- https://github.com/anthropics/claude-code/security/advisories/GHSA-5j29-h97v-84ch
- https://safeguard.sh/resources/blog/claude-code-cve-2026-103435-symlink-write-managed-settings
- https://techcrunch.com/2025/12/19/cursor-continues-acquisition-spree-with-graphite-deal
- https://alphasignalai.substack.com/p/how-ruflo-turns-claude-code-into
- https://augmentcode.com/blog/auggie-tops-swe-bench-pro
- https://www.hpcwire.com/aiwire/2026/09/15/factory-raises-200m-at-5b-valuation-to-scale-enterprise-software-platform/
- https://www.morphllm.com/roo-code
- https://developers.google.com/gemini-code-assist/docs/deprecations/code-assist-individuals?hl=en
- https://www.greptile.com/changelog
