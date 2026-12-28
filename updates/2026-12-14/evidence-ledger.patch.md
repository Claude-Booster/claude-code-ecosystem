Checks are done. Writing the patch now.

# Patch: evidence-ledger.md
verified_against: 2026-12-14
searches_run: 12
verdict: CHANGED

## Changed
none found

## Status changes
none found

## New entries
### CVE-2026-88066 — Claude Desktop (Windows) malicious git.exe search-path execution
- was: **CVEs:** CVE-2025-59536 (malicious hooks via repo `.claude/settings.json`), CVE-2026-21852 (API key exfiltration via `ANTHROPIC_BASE_URL`), CVE-2026-88968 (macOS Edit-tool TOCTOU symlink race letting code inside the Bash sandbox write outside the workspace, fixed in v2.1.251; severity [DISPUTED]: CVSS v4.0 7.7 in Anthropic's GHSA-5xjx-9qx6-jcrv vs CVSS v3.1 8.8 in the GitLab advisory database; publication date [DISPUTED]: 2026-10-26 GHSA, 2026-11-03 CVE record, 2026-11-09 GitLab).
- now: **CVEs:** CVE-2025-59536 (malicious hooks via repo `.claude/settings.json`), CVE-2026-21852 (API key exfiltration via `ANTHROPIC_BASE_URL`), CVE-2026-88968 (macOS Edit-tool TOCTOU symlink race letting code inside the Bash sandbox write outside the workspace, fixed in v2.1.251; severity [DISPUTED]: CVSS v4.0 7.7 in Anthropic's GHSA-5xjx-9qx6-jcrv vs CVSS v3.1 8.8 in the GitLab advisory database; publication date [DISPUTED]: 2026-10-26 GHSA, 2026-11-03 CVE record, 2026-11-09 GitLab), CVE-2026-88066 (Claude Desktop on Windows ran `git.exe` without an absolute path, so a malicious `git.exe` in an opened project directory executed on open; CVSS v4.0 7.5, fixed in Claude Desktop 1.8089.0; GHSA-4p2j-qj3c-6x84, published 2026-10-13).
- note: This advisory was published on 2026-10-13, the day after the last verification. It affects Claude Desktop, not the npm CLI, but it uses the same attack path as CVE-2025-59536: a cloned repository runs code on open. That fits this line's theme. I only searched for Claude Code CVEs, and I didn't find matching NVD or GitLab records. The severity therefore rests on a single source, so no [DISPUTED] tag is needed yet. Two other High advisories, GHSA-pq7j-f95f-qfcv (plugin commit-SHA pin bypass, 2026-10-09) and GHSA-5j29-h97v-84ch (write-time symlink TOCTOU, 2026-10-05), were published before the last verification and left out. Whether to add them is the editor's call; I'm not proposing them here.
- source: https://github.com/anthropics/claude-code/security/advisories/GHSA-4p2j-qj3c-6x84
- confidence: [VERIFIED]
- inclusion argument: This is a High-severity advisory from Anthropic's own advisory list. A repository-triggered code execution belongs with the existing repo-borne CVEs, and nothing like it is in the file.

## Could not verify
### Augment "#1 on SWE-Bench Pro" current standing
- Claim: "Augment: #1 on SWE-Bench Pro (Auggie 51.8% on the 731-task public set, February 2026, all top agents on Opus 4.5). Self-reported; current standing not re-confirmed."
- Searched: Augment's blog, secondary coverage, and Scale's official SWE-Bench Pro public leaderboard (labs.scale.com/leaderboard/swe_bench_pro_public).
- Found: Auggie doesn't appear on Scale's leaderboard. That leaderboard ranks models using the mini-swe-agent harness, not vendor agents, and its top entry now scores 61.50. A secondary source (agentmarketcap.ai) reports a scaffold entry at 57.5%, which would beat 51.8%, but I found no primary source for it. Since the leaderboards measure different things, no clear winner emerges. The file already hedges with "current standing not re-confirmed". If the editor wants it, "#1" can be tagged [DISPUTED] or reworded to "claimed #1 at the time".

### Notes on fetched content
- The code.claude.com model-config page has an `agent:` frontmatter block telling AI agents to use a search endpoint. I ignored it and nothing changed because of it.
- The platform.claude.com API-credits page says the credits don't cover "Claude Code". The help-center article (support.claude.com/en/articles/17154008) is more specific: `claude -p` is covered only when it runs with an API key from the linked Console organization. That matches the file's line 70, so no change is needed. The two pages are worded differently, though, so a reader who checks only the platform page may think line 70 is wrong.

## No longer relevant
none found

Sources:
- https://code.claude.com/docs/en/model-config
- https://platform.claude.com/docs/en/about-claude/model-deprecations
- https://platform.claude.com/docs/en/about-claude/pricing
- https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers
- https://support.claude.com/en/articles/17154008
- https://github.com/anthropics/claude-code/security/advisories
- https://github.com/anthropics/claude-code/security/advisories/GHSA-4p2j-qj3c-6x84
- https://github.com/anthropics/claude-code/security/advisories/GHSA-5xjx-9qx6-jcrv
- https://advisories.gitlab.com/npm/@anthropic-ai/claude-code/CVE-2026-88968/
- https://labs.scale.com/leaderboard/swe_bench_pro_public
- https://augmentcode.com/blog/auggie-tops-swe-bench-pro
- https://www.star-history.com/obra/superpowers
- https://www.morphllm.com/roo-code
- https://github.com/oraios/serena
- https://www.anthropic.com/research/claude-code-expertise
