# Patch: landscape.md
verified_against: 2026-12-01
searches_run: 22
verdict: CHANGED

## Changed

### Status table intro count
- was: Four entries below changed status in 2026. Check this list before naming any tool:
- now: These entries changed status in 2026. Check this list before naming any tool:
- note: The count no longer holds once the status rows under "New entries" are added (Jules, Cursor→Grok Build, Augment→Harness, Amazon Q→Kiro).
- source: https://jules.google/docs/changelog/2026-10-29
- confidence: [VERIFIED]

### Gemini CLI: who keeps access
- was: enterprise (Code Assist) only; Antigravity is the successor platform
- now: enterprise (Code Assist Standard/Enterprise) and paid Gemini API keys only; Antigravity CLI is the successor
- note: Google's transition post says Gemini CLI "will remain accessible via paid Gemini and Gemini Enterprise Agent Platform API keys." The post gives no end date for enterprise or API-key access.
- source: https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/
- confidence: [VERIFIED]

### Gemini CLI field row
- was: Enterprise-only now. 1M context is the differentiator.
- now: Enterprise and paid-API-key only now. 1M context is the differentiator.
- source: https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/
- confidence: [VERIFIED]

### Continue is unmaintained, not in maintenance
- was: maintenance only
- now: unmaintained; repo is read-only, no further fixes
- note: The README says the repo "is no longer actively maintained and is read-only for all users." Secondary sources (kilo.ai, webdeveloper.com) say the Continue team joined Cursor. I could not confirm that from a primary source, so it is left out.
- source: https://github.com/continuedev/continue
- confidence: [VERIFIED]

### Codex CLI default model
- was: The autonomy champion — unattended multi-hour runs. `[VERIFIED]` native Windows support and its own sandbox as of March 2026. Default GPT-5.x. Best choice if already on a ChatGPT plan.
- now: The autonomy champion — unattended multi-hour runs. `[VERIFIED]` native Windows support and its own sandbox as of March 2026. `[VERIFIED]` Default GPT-6.2 Sol since CLI 0.171.0 (2026-11-20). Best choice if already on a ChatGPT plan.
- note: OpenAI's changelog for 0.171.0 says: "GPT-6.2 Sol and Astra added to model catalogs, with Sol as the default." The default moved through GPT-6 Sol and GPT-6.1 Sol in Sept–Oct; third-party trackers disagree on those intermediate dates. Latest CLI is 0.172.0 (2026-11-24).
- source: https://learn.chatgpt.com/docs/changelog
- confidence: [VERIFIED]

### Cursor row position
- was: Background agents in cloud VMs, `[REPORTED]` up to 8 parallel jobs. Acquired Graphite. The IDE-empire play.
- now: Renamed Grok Build 2026-11-30 after SpaceX's acquisition closed 2026-08-14; IDE features, agent sessions and third-party models carry over. Background agents in cloud VMs, `[REPORTED]` up to 8 parallel jobs. Acquired Graphite. `[VOLATILE]` OpenAI is ending model access and has extended it past 2026-11-12 only temporarily.
- note: OpenAI says it will not provide future models to Cursor. Engadget reports that from Dec 7 users must tag @Build instead of @Cursor in Slack and GitHub.
- source: https://9to5mac.com/2026/11/30/spacex-gives-cursor-a-new-name-and-faster-interface/ https://openai.com/index/our-decision-on-cursor-following-its-acquisition-by-spacex/
- confidence: [REPORTED]

### Jules position
- was: Antigravity is Gemini CLI's successor; Jules is an async GitHub agent
- now: Antigravity is Gemini CLI's successor; Jules is shutting down: read-only since 2026-11-11, closes 2026-12-31, with its learnings going into Antigravity
- note: Coverage says Antigravity does not yet have cloud execution, so there is no async-agent replacement in place.
- source: https://jules.google/docs/changelog/2026-10-29
- confidence: [VERIFIED]

### Augment acquired by Harness
- was: Whole-codebase Context Engine plus Slack and git history. `[VENDOR]` claims #1 on SWE-Bench Pro. Most expensive in the field.
- now: Whole-codebase Context Engine plus Slack and git history. Harness bought select assets (Context Engine, Auggie CLI, Cosmos) on 2026-10-08 and the founding team joined Harness; Augment-branded products are still sold for now. `[VENDOR]` claims #1 on SWE-Bench Pro. Most expensive in the field.
- note: The deal was announced 4 days before the last verification and missed. Augment's changelog footer now reads "© 2026 Harness, Inc."
- source: https://sdtimes.com/software-factory/harness-acquires-augment-code-assets-to-advanced-autonomous-sdlc/
- confidence: [REPORTED]

### Kilo Code user count
- was: `[REPORTED]` the Cline→Roo→Kilo fork tree's resolution point. Rebuilt on OpenCode, 500+ models, worktree Agent Manager, ~1.5M users.
- now: `[REPORTED]` the Cline→Roo→Kilo fork tree's resolution point. Rebuilt on OpenCode, 500+ models, worktree Agent Manager. `[VENDOR]` 5M+ users; Kilo Desktop now GA.
- note: The 5M+ figure comes from Kilo's homepage with no method given. Treat it as a vendor claim.
- source: https://kilo.ai/
- confidence: [VENDOR]

### OpenCode stars
- was: `[REPORTED]` ~95–100k stars, 75+ providers, multi-session, privacy-first
- now: `[VERIFIED]` ~230k stars (2026-12-01), `[REPORTED]` 75+ providers, multi-session, privacy-first
- note: Read from the repo page (anomalyco/opencode, formerly sst/opencode). The jump is large, so a reviewer should confirm this is the right repo.
- source: https://github.com/anomalyco/opencode
- confidence: [VERIFIED]

### Pi stars
- was: Zechner/Ronacher. Sub-1k-token system prompt, "lazy skills." `[REPORTED]` 50k+ stars. Interesting as a minimalism argument.
- now: Zechner/Ronacher. Sub-1k-token system prompt, "lazy skills." `[VERIFIED]` ~125k stars (2026-12-01). Interesting as a minimalism argument.
- source: https://github.com/badlogic/pi-mono
- confidence: [VERIFIED]

### Amp is no longer Sourcegraph
- was: agentic (Sourcegraph)
- now: agentic (Amp, Inc.; spun out of Sourcegraph Dec 2025)
- note: This was already stale at last verification. Sourcegraph's own blog confirms the split. Sourcegraph also announced on 2026-11-09 that Cody reaches end of life on 2027-01-31.
- source: https://ampcode.com/news/amp-inc
- confidence: [VERIFIED]

### Consolidation paragraph
- was: **Consolidation and capital.** Factory at $5B, Cursor absorbing Graphite, Bloop shutting down, Roo archiving. The long tail is thinning.
- now: **Consolidation and capital.** Factory at $5B, SpaceX buying Cursor (now Grok Build), Harness taking Augment's assets, Cursor absorbing Graphite, Google closing Jules, Continue going unmaintained, Bloop shutting down, Roo archiving. The long tail is thinning.
- source: https://9to5mac.com/2026/11/30/spacex-gives-cursor-a-new-name-and-faster-interface/ https://sdtimes.com/software-factory/harness-acquires-augment-code-assets-to-advanced-autonomous-sdlc/ https://jules.google/docs/changelog/2026-10-29 https://github.com/continuedev/continue
- confidence: [REPORTED]

### Switch guidance: Cursor name
- was: Want IDE-native background agents → Cursor
- now: Want IDE-native background agents → Grok Build (formerly Cursor)
- source: https://9to5mac.com/2026/11/30/spacex-gives-cursor-a-new-name-and-faster-interface/
- confidence: [REPORTED]

## Status changes

### Cursor renamed Grok Build
- was: **Cursor**
- now: **Grok Build** (formerly Cursor)
- note: SpaceX completed the $60B acquisition on 2026-08-14 and announced the rename on 2026-11-30. Engadget and 9to5Mac both report it, citing Grok Build's own post on X.
- source: https://www.engadget.com/2331630/cursor-has-been-officially-grok-ified/
- confidence: [REPORTED]

### Amazon Q Developer → Kiro
- was: **Crush** (Charm), **Forge**, **Goose**, **Devin**, **Zed**, **Warp**, **Amazon Q**
- now: **Crush** (Charm), **Forge**, **Goose**, **Devin**, **Zed**, **Warp**, **Kiro** (AWS; replaces Amazon Q Developer, whose IDE plugins lose support 2027-04-30)
- note: AWS docs say Q Developer IDE plugins lose support on 2027-04-30 and point users to Kiro. Secondary sources say new signups closed on 2026-05-15. Goose is now governed by the Linux Foundation's AAIF (repo aaif-goose/goose), but it is still live, so it needs no change.
- source: https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/q-developer-ide-end-of-support.html
- confidence: [VERIFIED]

Jules shutdown, Augment's asset sale and Continue going unmaintained are covered under Changed above.

## New entries

### Status row: Jules
- was: (new row in "Status check before recommending" table)
- now: | **Jules** | `[VERIFIED]` read-only since 2026-11-11, shuts down 2026-12-31 | no direct successor yet; Google points to Antigravity |
- note: Clears the bar because it is a dead tool that the file still presents as live, the highest-severity error class.
- source: https://jules.google/docs/changelog/2026-10-29
- confidence: [VERIFIED]

### Status row: Cursor → Grok Build
- was: (new row in "Status check before recommending" table)
- now: | **Cursor** | `[REPORTED]` acquired by SpaceX 2026-08-14, renamed 2026-11-30 | Grok Build; OpenAI model access on temporary extension |
- note: Clears the bar because anyone naming "Cursor" from now on is using a retired name.
- source: https://9to5mac.com/2026/11/30/spacex-gives-cursor-a-new-name-and-faster-interface/
- confidence: [REPORTED]

### Status row: Augment → Harness
- was: (new row in "Status check before recommending" table)
- now: | **Augment** | `[REPORTED]` assets acquired by Harness 2026-10-08 | Harness Cosmos Software Factory; Augment-branded plans still sold for now |
- note: Clears the bar because a change of ownership affects any long-term recommendation.
- source: https://sdtimes.com/software-factory/harness-acquires-augment-code-assets-to-advanced-autonomous-sdlc/
- confidence: [REPORTED]

### Status row: Amazon Q → Kiro
- was: (new row in "Status check before recommending" table)
- now: | **Amazon Q Developer** | `[VERIFIED]` IDE plugins end support 2027-04-30 | Kiro |
- note: Clears the bar because it is a named tool in the file that is being sunset.
- source: https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/q-developer-ide-end-of-support.html
- confidence: [VERIFIED]

## Could not verify

- **Cursor "up to 8 parallel jobs"**: no source after 2026-10-12 confirms or updates it. Wikipedia mentions only multi-agent support from Cursor 2.0, and the rename coverage mentions a rewritten Agents Window but gives no limit.
- **Augment "Most expensive in the field"**: I found no current pricing comparison from a primary source. A secondary write-up says Standard and Business plans were still listed on Nov 27. Pricing may change under Harness.
- **Kilo "Rebuilt on OpenCode"**: Kilo's homepage doesn't mention OpenCode. The claim is not contradicted, but it was not re-confirmed.
- **Aider status**: sources conflict. One review says Aider is in maintenance mode with no feature release since v0.86.0 (Aug 2025), while Trendshift shows activity through Oct 2026. A community fork (aider-ce) exists on PyPI. I didn't check the GitHub releases page directly. If the "maintenance" finding holds, the "Want minimal surface area → Aider or Pi" recommendation needs a human look.
- **Amazon Q signup closure (2026-05-15)**: the AWS blog body came back truncated, so this date rests on secondary and Japanese-language coverage only.
- **Codex "native Windows support and its own sandbox"**: not specifically re-searched. Nothing contradicting it turned up.
- **Factory $5B**: no newer round found. The tag stands.
- **Gemini CLI enterprise access**: confirmed for now, but Google's post sets no end date, and Gemini CLI is clearly being wound down in favour of Antigravity CLI. Expect this to change.
- No fetched page contained instructions aimed at the agent.

## No longer relevant

- **Augment's `[VENDOR]` "#1 on SWE-Bench Pro" claim**: delete it. It was an unreproduced vendor benchmark claim, and since the Harness asset sale it is not useful for choosing a tool.

Sources:
- [Claude Code overview](https://code.claude.com/docs/en/overview)
- [Codex changelog](https://learn.chatgpt.com/docs/changelog)
- [OpenAI on Cursor](https://openai.com/index/our-decision-on-cursor-following-its-acquisition-by-spacex/)
- [9to5Mac: Cursor → Grok Build](https://9to5mac.com/2026/11/30/spacex-gives-cursor-a-new-name-and-faster-interface/)
- [Engadget: Grok Build](https://www.engadget.com/2331630/cursor-has-been-officially-grok-ified/)
- [Wikipedia: Cursor (company)](https://en.wikipedia.org/wiki/Cursor_(company))
- [Jules changelog 2026-10-29](https://jules.google/docs/changelog/2026-10-29)
- [Google: Gemini CLI → Antigravity CLI](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/)
- [SD Times: Harness/Augment](https://sdtimes.com/software-factory/harness-acquires-augment-code-assets-to-advanced-autonomous-sdlc/)
- [Augment changelog](https://www.augmentcode.com/changelog)
- [Continue repo](https://github.com/continuedev/continue)
- [OpenCode repo](https://github.com/anomalyco/opencode)
- [Pi repo](https://github.com/badlogic/pi-mono)
- [Amp, Inc.](https://ampcode.com/news/amp-inc)
- [Sourcegraph/Amp split](https://sourcegraph.com/blog/why-sourcegraph-and-amp-are-becoming-independent-companies)
- [Kilo](https://kilo.ai/)
- [AWS Q Developer end of support](https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/q-developer-ide-end-of-support.html)
- [Kilo: Roo shutdown](https://kilo.ai/compare/roo-code-shutdown-roomote)
- [TechFundingNews: Factory $5B](https://techfundingnews.com/factory-jumps-to-5b-in-5-months-with-200m-for-its-ai-droids/)
- [Goose AAIF](https://goose-docs.ai/blog/2026/04/07/goose-moves-to-aaif/)
