# Patch: evidence-ledger.md
verified_against: 2026-12-14
searches_run: 13
verdict: CHANGED

## Changed
none found. Every model, pricing, default and deprecation claim matched the primary sources. These sources were checked: code.claude.com model-config including its version history, platform.claude.com pricing, model-deprecations and api-credits-for-subscribers, and the GitLab advisory for CVE-2026-88968. Specific checks:
- Opus 5.5 is the default from v2.1.280. Foundry moved to Sonnet 5.5 at v2.1.332.
- Every price in line 61 matches, including Haiku 5.5 tiered at 100K tokens.
- Sonnet 4.5 retired 2026-11-30 and is still available deprecated on `bedrock-runtime`.
- Opus 4.5 was deprecated 2026-11-23 and retires 2027-01-22.
- API credits: Max $100, Ultra $200, Team $20/$100 per seat with a $500 pooled cap, no rollover. Free, Pro and Enterprise are not eligible.
- CVE-2026-88968: CVSS 4.0 7.7 vs CVSS 3.1 8.8, dated 2026-10-26, 2026-11-03 and 2026-11-09.

## Status changes
### Cursor acquired by SpaceX
- was: **Dated status changes:** Claude Code v2.1.277 AGENTS.md support (2026-09-18); v2.1.89 rate-limit consumption regression (March 2026); BloopAI shutdown (2026-04-10); Gemini CLI individual retirement (2026-06-18); Roo Code archived (May 2026); Factory $200M at $5B (2026-09-15); Cursor acquires Graphite (Dec 2025); Cowork GA (2026-04-09); Channels (2026-03-20, iMessage 2026-03-26); Sonnet 4.5 retired on Anthropic-operated platforms (2026-11-30, still available deprecated on Bedrock `bedrock-runtime`); Opus 4.5 deprecated 2026-11-23, retiring 2027-01-22.
- now: **Dated status changes:** Claude Code v2.1.277 AGENTS.md support (2026-09-18); v2.1.89 rate-limit consumption regression (March 2026); BloopAI shutdown (2026-04-10); Gemini CLI individual retirement (2026-06-18); Roo Code archived (May 2026); Factory $200M at $5B (2026-09-15); Cursor acquires Graphite (Dec 2025); SpaceX completes all-stock acquisition of Cursor (Anysphere) at a $60B valuation (2026-08-14; Cursor keeps its name); Cowork GA (2026-04-09); Channels (2026-03-20, iMessage 2026-03-26); Sonnet 4.5 retired on Anthropic-operated platforms (2026-11-30, still available deprecated on Bedrock `bedrock-runtime`); Opus 4.5 deprecated 2026-11-23, retiring 2027-01-22.
- note: This happened before the last verification (2026-08-14), but the file names Cursor as an acquirer and never says Cursor itself was acquired. Several independent outlets report the close (TNW, Gigazine, TechSpot, Channel Insider). I did not fetch Cursor's own blog post. The other status entries still hold: Roo Code's repo was archived 2026-05-15, Gemini CLI was retired for individuals on 2026-06-18 (Google developers blog), and Factory raised $200M at $5B on 2026-09-15.
- source: https://thenextweb.com/news/spacex-cursor-acquisition-completed-gpu-fleet
- confidence: [REPORTED]

## New entries
### CVE-2026-88066: malicious git.exe in Claude Desktop on Windows
- was: **CVEs:** CVE-2025-59536 (malicious hooks via repo `.claude/settings.json`), CVE-2026-21852 (API key exfiltration via `ANTHROPIC_BASE_URL`), CVE-2026-88968 (macOS Edit-tool TOCTOU symlink race letting code inside the Bash sandbox write outside the workspace, fixed in v2.1.251; severity [DISPUTED]: CVSS v4.0 7.7 in Anthropic's GHSA-5xjx-9qx6-jcrv vs CVSS v3.1 8.8 in the GitLab advisory database; publication date [DISPUTED]: 2026-10-26 GHSA, 2026-11-03 CVE record, 2026-11-09 GitLab).
- now: **CVEs:** CVE-2025-59536 (malicious hooks via repo `.claude/settings.json`), CVE-2026-21852 (API key exfiltration via `ANTHROPIC_BASE_URL`), CVE-2026-88968 (macOS Edit-tool TOCTOU symlink race letting code inside the Bash sandbox write outside the workspace, fixed in v2.1.251; severity [DISPUTED]: CVSS v4.0 7.7 in Anthropic's GHSA-5xjx-9qx6-jcrv vs CVSS v3.1 8.8 in the GitLab advisory database; publication date [DISPUTED]: 2026-10-26 GHSA, 2026-11-03 CVE record, 2026-11-09 GitLab), CVE-2026-88066 (Claude Desktop on Windows below 1.8089.0 ran `git.exe` without an absolute path, so a malicious `git.exe` in an opened project directory executed; CVSS v4.0 7.5, GHSA-4p2j-qj3c-6x84, published 2026-10-13).
- note: The affected product is Claude Desktop, not the Claude Code CLI. The advisory is filed in the anthropics/claude-code security advisories repo.
- why it clears the bar: It was published after last_verified. It is filed in the anthropics/claude-code advisory repo, and it shares the threat model of CVE-2025-59536: opening a cloned repo is enough to run code.
- source: https://github.com/anthropics/claude-code/security/advisories/GHSA-4p2j-qj3c-6x84
- confidence: [VERIFIED]

## Could not verify
- **Bugbot ~95.95% precision `[REPORTED]` (Disputed figures table):** The figure comes from a Signal65 study from March 2026. Signal65 also published an infographic branded for CodeRabbit, which suggests CodeRabbit may have commissioned the study, so it may not be independent. Other evaluations give much lower Bugbot precision: 68.9% (Martian benchmark, seen only through a Morph summary), 60% (Augment, vendor) and 74.23% (DeepSource, vendor). Methods differ and none of these is clearly authoritative. I made no change. A reviewer should decide whether this cell should list several values as [DISPUTED] and whether the [REPORTED] tag still holds. Sources: https://signal65.com/wp-content/uploads/2026/03/Signal65-Insights_Evaluating-AI-Code-Review-Tools.pdf, https://www.augmentcode.com/blog/we-benchmarked-7-ai-code-review-tools-on-real-world-prs-here-are-the-results, https://deepsource.com/benchmarks
- **Whether API credits cover `claude -p` (line 70):** The two Anthropic sources are worded differently. The Help Center article (support.claude.com/en/articles/17154008) says the credits cover "`claude -p` and the Claude Agent SDK when you run them yourself with an API key". This matches the file. The platform doc (platform.claude.com/docs/en/about-claude/api-credits-for-subscribers) lists "Claude Code: No" and names the Agent SDK as covered, but never mentions `claude -p`. This reads as a difference in wording, not a clear contradiction, so I left the line unchanged. It may be worth flagging to the docs team.
- **Augment SWE-Bench Pro #1:** I found no newer vendor claim and no current standing for Auggie on Scale's leaderboard. Epoch AI's September 2026 review rated SWE-Bench Pro "Flawed" and estimated that 30% or more of its tasks are broken. The file already says "current standing not re-confirmed", so I made no change.
- **Ruflo 84.8%:** The figure still appears only in secondary blog posts. I found no independent reproduction. No change.
- **Star counts:** Readings stay inside the file's ranges. obra/superpowers was about 330.7k on 2026-12-03 according to Star History, which matches the file's "~331k". Serena was about 31k according to one inconsistent aggregator, which is inside "~19k–32k". Neither came from the live GitHub page.
- **Advisories page:** I read only page 1 of 4 of the anthropics/claude-code advisory list. It shows two advisories after 2026-10-12, both covered above. A security advisory published after 2026-10-26 could still have been missed.
- No fetched content contained instructions aimed at this task.

## No longer relevant
none
