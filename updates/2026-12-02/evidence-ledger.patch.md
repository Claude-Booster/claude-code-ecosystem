# Patch: evidence-ledger.md
verified_against: 2026-12-02
searches_run: 13
verdict: CHANGED

## Changed

### Programmatic usage budget was paused, not implemented
- was: 2026-04-04 enforcement blocking Pro/Max subscriptions in third-party agent frameworks, superseded 2026-06-15 by a separate programmatic usage budget (Agent SDK, `claude -p`, third-party tools) funded by a monthly credit equal to the subscription fee, billed at API rates, no rollover [REPORTED]
- now: 2026-04-04 enforcement blocking Pro/Max subscriptions in third-party agent frameworks [REPORTED]; the separate programmatic usage budget announced for 2026-06-15 was paused before taking effect, so Agent SDK and `claude -p` usage signed in with a Claude plan still draws from subscription limits [VERIFIED]; since 2026-10-07 Max ($100/month), Ultra ($200/month) and Team ($20 per Standard seat, $100 per Premium seat, pooled and capped at $500/month) include monthly API credits that cover the Agent SDK and `claude -p` only when run with an API key from a linked Console organization, with no rollover; Free, Pro and Enterprise are not eligible [VERIFIED]
- note: The Anthropic help center says: "We've paused the previously-announced changes to Claude Agent SDK usage. For now, nothing has changed." The old line described the paused plan as if it were live. Runs started by the GitHub Action, an IDE extension or the desktop app count as Claude Code usage and aren't covered, even with `-p`. Third-party apps billed through linked billing are also excluded. Many SEO blogs still describe the June 15 change as having taken effect. The 2026-04-04 half of the line was not re-checked and keeps its tag.
- source: https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan ; https://support.claude.com/en/articles/17154008-monthly-api-credits-for-max-ultra-and-team-plans
- confidence: [VERIFIED]

### CVE-2026-88968 score and publication date conflict
- was: **CVEs:** CVE-2025-59536 (malicious hooks via repo `.claude/settings.json`), CVE-2026-21852 (API key exfiltration via `ANTHROPIC_BASE_URL`), CVE-2026-88968 (macOS Edit-tool TOCTOU symlink race letting code inside the Bash sandbox write outside the workspace, CVSS 8.8, fixed in v2.1.251, published 2026-11-09).
- now: **CVEs:** CVE-2025-59536 (malicious hooks via repo `.claude/settings.json`), CVE-2026-21852 (API key exfiltration via `ANTHROPIC_BASE_URL`), CVE-2026-88968 (macOS Edit-tool TOCTOU symlink race letting code inside the Bash sandbox write outside the workspace, fixed in v2.1.251; severity [DISPUTED]: CVSS v4.0 7.7 in Anthropic's GHSA-5xjx-9qx6-jcrv vs CVSS v3.1 8.8 in the GitLab advisory database; publication date [DISPUTED]: 2026-10-26 GHSA, 2026-11-03 CVE record, 2026-11-09 GitLab).
- note: Anthropic's own advisory gives 7.7 under CVSS v4.0, published Oct 26, 2026. The CVE/NVD record (CNA GitHub_M) has 7.7 v4.0, published Nov 3, and NVD is still "Awaiting Analysis". GitLab has 8.8 under CVSS 3.1, published Nov 9. Red Hat has a draft 7.7 under v3.1. The scores use different CVSS versions, so both are kept as the rules require. Even so, the vendor GHSA is the most authoritative of these.
- source: https://github.com/anthropics/claude-code/security/advisories/GHSA-5xjx-9qx6-jcrv ; https://advisories.gitlab.com/npm/@anthropic-ai/claude-code/CVE-2026-88968/ ; https://app.opencve.io/cve/CVE-2026-88968
- confidence: [DISPUTED]

### Microsoft Foundry default needs its own version floor
- was: Stale. Opus 5.5 is the default on Pro, Max, Ultra, Team, Enterprise, the Anthropic API, Claude Platform on AWS, Bedrock and Google Cloud (Claude Code v2.1.280+); Microsoft Foundry defaults to Sonnet 5.5.
- now: Stale. Opus 5.5 is the default on Pro, Max, Ultra, Team, Enterprise, the Anthropic API, Claude Platform on AWS, Bedrock and Google Cloud (Claude Code v2.1.280+); Microsoft Foundry defaults to Sonnet 5.5 from v2.1.332 (earlier versions default to Sonnet 4.5, which retired 2026-11-30 on Foundry).
- note: The model-config version history says the Foundry change to Sonnet 5.5 came in v2.1.332. Before that, the `sonnet` alias and the Foundry default resolved to Sonnet 4.5, and Sonnet 4.5 is now retired on Anthropic-operated platforms, including Foundry. Without the version floor, someone on v2.1.280–v2.1.331 using Foundry would be misled. Everything else in this cell matches the primary source.
- source: https://code.claude.com/docs/en/model-config
- confidence: [VERIFIED]

## Status changes
none found

These were checked and still hold: Roo Code archived (May 15, 2026), Gemini CLI retired for individual accounts (June 18, 2026), Factory $200M at $5B (2026-09-15), Cursor's purchase of Graphite (December 2025), Sonnet 4.5 retired on Anthropic-operated platforms 2026-11-30 (still deprecated-available on Bedrock `bedrock-runtime`), and Opus 4.5 deprecated 2026-11-23 and retiring 2027-01-22. The primary sources confirm all model prices in the file, including Fable 5.2 at $8/$40 and Haiku 5.5's 100K-token tier.

## New entries

### CVE-2026-88066 (Claude Desktop on Windows, git.exe search-path RCE)
- was: (absent)
- now: CVE-2026-88066 (Claude Desktop on Windows ran `git.exe` without an absolute path, so a malicious `git.exe` in an opened project directory executed with user privileges; CVSS v4.0 7.5, fixed in Desktop 1.8089.0, published 2026-10-13 as GHSA-4p2j-qj3c-6x84).
- note: Add it to the **CVEs:** line. It is filed in the `anthropics/claude-code` advisory repo but affects Claude Desktop, not the CLI.
- source: https://github.com/anthropics/claude-code/security/advisories/GHSA-4p2j-qj3c-6x84
- confidence: [VERIFIED]
- argument: It is a vendor-confirmed, high-severity case of "opening a repo runs code" in the same family as CVE-2025-59536, and it was published after the last verification.

## Could not verify
- **CVE-2026-86063 (plugin commit SHA pin bypass, reportedly CVSS 7.7, fixed in 2.1.179):** I found it only through an aggregator (PulseAugur, which returned 403). I didn't locate a primary GHSA, so I left it out.
- **CVE-2026-77350:** I found it only through an automated GitHub issue tracker (CVSS 7.3, "fixed in 3.69.1"). That version number doesn't match Claude Code's versioning, and I found no primary source, so I left it out.
- **Unassigned VS Code extension symlink-target disclosure (reported 2026-11-11, no CVE):** Only third-party trackers report it. I left it out.
- **Ruflo 84.8% SWE-bench:** I still found no independent reproduction. It appears only on secondary blogs, and the ruvnet/ruflo repo doesn't show the figure. The existing self-reported framing stands.
- **Augment SWE-Bench Pro #1:** The newest Auggie result I found is still the February 4, 2026 post (51.80%). It doesn't appear on Scale's public leaderboard, and Epoch AI rates the benchmark "Flawed". The file already says current standing is not re-confirmed, which remains accurate.
- No fetched page contained instructions aimed at the agent.

## No longer relevant
none

---

I didn't touch `references/evidence-ledger.md`; the patch above is the only output.
