# Patch: evidence-ledger.md
verified_against: 2026-12-07
searches_run: 7
verdict: CHANGED

## Changed
none found

## Status changes
none found

## New entries
### CVE-2026-88066 (Claude Desktop on Windows runs a planted git.exe)
- was: **CVEs:** CVE-2025-59536 (malicious hooks via repo `.claude/settings.json`), CVE-2026-21852 (API key exfiltration via `ANTHROPIC_BASE_URL`), CVE-2026-88968 (macOS Edit-tool TOCTOU symlink race letting code inside the Bash sandbox write outside the workspace, fixed in v2.1.251; severity [DISPUTED]: CVSS v4.0 7.7 in Anthropic's GHSA-5xjx-9qx6-jcrv vs CVSS v3.1 8.8 in the GitLab advisory database; publication date [DISPUTED]: 2026-10-26 GHSA, 2026-11-03 CVE record, 2026-11-09 GitLab).
- now: **CVEs:** CVE-2025-59536 (malicious hooks via repo `.claude/settings.json`), CVE-2026-21852 (API key exfiltration via `ANTHROPIC_BASE_URL`), CVE-2026-88968 (macOS Edit-tool TOCTOU symlink race letting code inside the Bash sandbox write outside the workspace, fixed in v2.1.251; severity [DISPUTED]: CVSS v4.0 7.7 in Anthropic's GHSA-5xjx-9qx6-jcrv vs CVSS v3.1 8.8 in the GitLab advisory database; publication date [DISPUTED]: 2026-10-26 GHSA, 2026-11-03 CVE record, 2026-11-09 GitLab), CVE-2026-88066 (Claude Desktop on Windows ran `git.exe` without an absolute path, so a `git.exe` planted in a project directory ran when the project was opened; CVSS v4.0 7.5, fixed in Claude Desktop 1.8089.0, GHSA-4p2j-qj3c-6x84 published 2026-10-13).
- note: Why it belongs: it was published one day after the last verification, it is rated High, and it is the same attack class this line already tracks (a cloned repo runs code when opened). It affects Claude Desktop, not the npm CLI. I left out GHSA-pq7j-f95f-qfcv (plugin commit SHA pin bypass, High) because it was published 2026-10-09, before the last verification. It isn't in the file, though, so a reviewer may want to add it separately.
- source: https://github.com/anthropics/claude-code/security/advisories/GHSA-4p2j-qj3c-6x84
- confidence: [VERIFIED]

## Could not verify
- **Augment's SWE-Bench Pro standing:** I searched for a current (Nov–Dec 2026) Scale SWE-Bench Pro public leaderboard ranking. I only found Augment's own February 2026 post and secondary sites repeating 51.8%. None of them confirms or refutes Augment's current position. The file already says "current standing not re-confirmed," so I made no text change. It stays effectively [DISPUTED] on currency.
- **Advisory list coverage:** I read pages 1 and 2 of 4 of the anthropics/claude-code advisory list. It isn't strictly date-ordered, so pages 3 and 4 may hold other advisories published after 2026-10-12 that I didn't check.
- **Third-party advisory claims:** Aggregator sites (cystack, safeguard.sh, axis-intelligence) name CVE-2026-103435 and CVE-2026-103012 with "October 2026" dates. I didn't open their primary GHSAs. The second one appears to match GHSA-gfvf-j8jh-jxxw (Low, 2026-09-29), which is before the window. Not added.
- **Unrelated Cursor claim:** A search result says SpaceX acquired Cursor (August 2026). That would be before the last verification, and I only saw it on unverified secondary sources. I didn't pursue it. It could matter for the file's "Cursor acquires Graphite" line if a human wants to check.
- **Checked and still holding:** No fetched page contained instructions aimed at the agent. These match their primary sources with no change:
  - Model lineup, defaults and version thresholds, including Foundry on Sonnet 5.5 from v2.1.332.
  - Per-token pricing for all models.
  - Sonnet 4.5 retirement on 2026-11-30, and Opus 4.5 deprecated 2026-11-23 and retiring 2027-01-22.
  - API-credit terms, including the `claude -p` with API key nuance.
  - Roo Code archived.
  - Factory's $200M round at $5B.
  - The obra/superpowers star count of about 331k (Star History shows 330.7k on 2026-12-03).

## No longer relevant
none found

Sources:
- https://code.claude.com/docs/en/model-config
- https://platform.claude.com/docs/en/about-claude/model-deprecations
- https://platform.claude.com/docs/en/about-claude/pricing
- https://platform.claude.com/docs/en/about-claude/models/overview
- https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers
- https://support.claude.com/en/articles/17154008
- https://github.com/anthropics/claude-code/security/advisories
- https://github.com/anthropics/claude-code/security/advisories/GHSA-5xjx-9qx6-jcrv
- https://github.com/anthropics/claude-code/security/advisories/GHSA-4p2j-qj3c-6x84
- https://www.star-history.com/obra/superpowers
- https://www.morphllm.com/roo-code
- https://augmentcode.com/blog/auggie-tops-swe-bench-pro
- https://www.thestar.com.my/tech/tech-news/2026/09/16/ai-coding-agent-startup-factory-triples-valuation-to-5-billion-in-latest-funding-round
