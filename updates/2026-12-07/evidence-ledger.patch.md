# Patch: evidence-ledger.md
verified_against: 2026-12-07
searches_run: 14
verdict: CHANGED

## Changed
none found

## Status changes
none found

## New entries

### Plugin hash-pin bypass CVE (CVE-2026-86063)
- was: **CVEs:** CVE-2025-59536 (malicious hooks via repo `.claude/settings.json`), CVE-2026-21852 (API key exfiltration via `ANTHROPIC_BASE_URL`), CVE-2026-88968 (macOS Edit-tool TOCTOU symlink race letting code inside the Bash sandbox write outside the workspace, fixed in v2.1.251; severity [DISPUTED]: CVSS v4.0 7.7 in Anthropic's GHSA-5xjx-9qx6-jcrv vs CVSS v3.1 8.8 in the GitLab advisory database; publication date [DISPUTED]: 2026-10-26 GHSA, 2026-11-03 CVE record, 2026-11-09 GitLab).
- now: **CVEs:** CVE-2025-59536 (malicious hooks via repo `.claude/settings.json`), CVE-2026-21852 (API key exfiltration via `ANTHROPIC_BASE_URL`), CVE-2026-86063 (plugin install checked out a marketplace's pinned commit SHA without verifying the resulting HEAD matched it, defeating hash pinning; fixed in v2.1.179; severity [DISPUTED]: CVSS v4.0 7.5 in GHSA-pq7j-f95f-qfcv vs CVSS v3.1 8.8 in the GitLab advisory database; publication date [DISPUTED]: 2026-10-09 GHSA, 2026-10-15 GitHub Advisory Database and GitLab), CVE-2026-88968 (macOS Edit-tool TOCTOU symlink race letting code inside the Bash sandbox write outside the workspace, fixed in v2.1.251; severity [DISPUTED]: CVSS v4.0 7.7 in Anthropic's GHSA-5xjx-9qx6-jcrv vs CVSS v3.1 8.8 in the GitLab advisory database; publication date [DISPUTED]: 2026-10-26 GHSA, 2026-11-03 CVE record, 2026-11-09 GitLab).
- note: This is a Claude Code supply-chain advisory. It was indexed after the 2026-10-12 verification date and fits the existing CVE line. The two databases disagree on the score the same way they do for CVE-2026-88968, so it follows that entry's [DISPUTED] pattern. I re-checked the existing CVE-2026-88968 details against GitLab: v3.1 8.8, published 2026-11-09, fixed in 2.1.251, GHSA-5xjx-9qx6-jcrv. They are unchanged.
- source: https://github.com/advisories/GHSA-pq7j-f95f-qfcv ; https://advisories.gitlab.com/npm/@anthropic-ai/claude-code/CVE-2026-86063/
- confidence: [VERIFIED]
- why include: The bundle already tracks Claude Code CVEs as primary-source facts. A bypass of plugin hash pinning bears directly on plugin-marketplace trust advice.

### Ultra plan: no five-hour limit for verified accounts
- was: (new list item under **Anthropic official:**, after the line beginning "2026-04-04 enforcement blocking Pro/Max subscriptions")
- now: Ultra ($200/month) has no five-hour limit for verified accounts; weekly limits still apply ("10x Pro usage every week") [VERIFIED]; change dated 2026-10-30 [REPORTED]; Pro and Max keep the five-hour limit [REPORTED]
- note: claude.com/pricing confirms the term itself: "No 5-hour limit for verified accounts". The 2026-10-30 date and the Pro/Max detail come only from trade press (The New Stack and others), not from an Anthropic page, so they stay [REPORTED]. Several outlets also say Max 20x was renamed Ultra at the same time. I could not confirm that from a primary source, so it is left out.
- source: https://claude.com/pricing ; https://thenewstack.io/claude-ultra-session-limit/
- confidence: [VERIFIED]
- why include: Rate limits and plan terms are marked "check always" in this file's volatility index. This is a material change to Claude Code session limits on a plan the file already names.

## Could not verify
- **API credits and `claude -p` (line 70):** The two Anthropic pages read differently. The platform docs page (platform.claude.com/docs/en/about-claude/api-credits-for-subscribers) lists the credits as covering "Claude API, Claude Managed Agents, the Claude Agent SDK, and playground" and as *not* covering "Claude Code", without mentioning `claude -p`. The Help Center article (support.claude.com/en/articles/17154008) says the credits "cover `claude -p` and the Claude Agent SDK when you run them yourself with an API key". It excludes interactive Claude Code, and also excludes runs started by the GitHub Action, IDE extensions or the desktop app, even with `-p`. The Help Center matches the ledger's current wording, so I left it unchanged. A reviewer may want to add the GitHub Action, IDE and desktop exclusion. Amounts ($100 / $200 / $20 / $100, pooled $500 cap), no rollover, and the ineligibility of Free, Pro and Enterprise all re-verified.
- **Augment SWE-Bench Pro standing:** I found no primary Scale leaderboard snapshot after 2026-10-12. Secondary sources say Auggie's 51.8% used a non-standardized scaffold and is not on Scale's standardized board. The existing "self-reported; current standing not re-confirmed" wording still holds.
- **Ruflo 84.8%:** Still no independent reproduction. Every repetition traces back to the project's own materials, so the claim stays vendor-reported.
- **Bugbot 95.95% precision:** This traces to a Signal65 study from March 2026. A companion Signal65 infographic is branded for CodeRabbit, which suggests CodeRabbit may have sponsored the study. I could not confirm sponsorship. If it was sponsored, the `[REPORTED]` tag on this row may deserve review.
- **Official plugin marketplace size (~100 curated):** The latest figure I found is ~101 (33 Anthropic + 68 partner) as of May 2026, from a third-party page. I found nothing from December 2026. The row's wording still fits.

## No longer relevant
none found

---

Every primary source matched the ledger, so there are no corrections:
- **Model defaults:** model-config docs matched, including Opus 5.5 at v2.1.280+ and Foundry moving to Sonnet 5.5 at v2.1.332.
- **Pricing:** the pricing page matched for Opus 5, Sonnet 5, Opus 5.5, Sonnet 5.5, Haiku 5.5 (both prompt-length tiers) and Fable 5.2.
- **Retirements:** the deprecations page matched for Sonnet 4.5 (retired 2026-11-30, still on Bedrock `bedrock-runtime`) and Opus 4.5 (deprecated 2026-11-23, retiring 2027-01-22).

None of the named tools has died or changed status since the ledger was written:
- Roo Code was archived on 2026-05-15, as the ledger says.
- Gemini CLI retired for individual users on 2026-06-18.
- Factory's $200M at $5B round is still its latest.
- Greptile is still operating.
- Serena's ~31k stars is inside the ledger's range.

The patch has two new entries and no corrections. I did not modify the file.

Sources:
- https://code.claude.com/docs/en/model-config
- https://platform.claude.com/docs/en/about-claude/model-deprecations
- https://platform.claude.com/docs/en/about-claude/pricing
- https://platform.claude.com/docs/en/about-claude/api-credits-for-subscribers
- https://support.claude.com/en/articles/17154008
- https://github.com/advisories/GHSA-pq7j-f95f-qfcv
- https://advisories.gitlab.com/npm/@anthropic-ai/claude-code/CVE-2026-86063/
- https://advisories.gitlab.com/npm/@anthropic-ai/claude-code/CVE-2026-88968/
- https://claude.com/pricing
- https://thenewstack.io/claude-ultra-session-limit/
- https://signal65.com/wp-content/uploads/2026/03/Signal65-Insights_Evaluating-AI-Code-Review-Tools.pdf
- https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/
- https://www.hpcwire.com/aiwire/2026/09/15/factory-raises-200m-at-5b-valuation-to-scale-enterprise-software-platform/
