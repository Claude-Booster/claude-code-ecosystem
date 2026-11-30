# Patch: landscape.md
verified_against: 2026-11-30
searches_run: 22
verdict: CHANGED

## Changed

### Codex CLI default model
- was: `Default GPT-5.x.`
- now: `[VERIFIED]` Default is GPT-6.2 Sol. Codex CLI 0.171.0 (2026-11-20) "Added GPT-6.2 Sol and Astra to model catalogs, with Sol as the default catalog selection."
- source: https://learn.chatgpt.com/codex/changelog
- confidence: [VERIFIED]

### Roo Code migration target
- was: `successor is Roomote; migration target is Kilo Code`
- now: `[VERIFIED]` archived 2026-05-15; the team now builds Roomote. Roo's own README recommends **Cline** (Roo's upstream) and **ZooCode** (a community fork). It does not mention Kilo. "Kilo as migration target" is Kilo's own marketing (`[VENDOR]`).
- source: https://github.com/RooCodeInc/Roo-Code ; https://kilo.ai/roo-migration
- confidence: [VERIFIED]

### Roo shift paragraph follows from the above
- was: `The fork tree resolved. Cline → Roo Code → Kilo Code ended with Kilo as the live branch.`
- now: Roo's official handoff points to Cline and ZooCode. Kilo, Cline and ZooCode are all live. "Kilo as the resolution point" is `[VENDOR]` (Kilo's claim), not a settled outcome.
- source: https://github.com/RooCodeInc/Roo-Code
- confidence: [VERIFIED]

### OpenCode stars
- was: `[REPORTED] ~95–100k stars, 75+ providers`
- now: `[VERIFIED]` ~230k stars (repo now at `anomalyco/opencode`, moved from `sst/opencode`). The provider count is not stated in the README and was not re-checked.
- source: https://github.com/anomalyco/opencode
- confidence: [VERIFIED]

### Pi stars and repo location
- was: `[REPORTED] 50k+ stars.`
- now: `[VERIFIED]` ~125k stars. The repo is now under `earendil-works/pi`. New issues and PRs from new contributors are auto-closed by default.
- source: https://github.com/badlogic/pi-mono (lands on earendil-works/pi)
- confidence: [VERIFIED]

### Gemini CLI enterprise row
- was: `Enterprise-only now. 1M context is the differentiator.`
- now: `[VERIFIED]` Enterprise-only, and closing to new customers: new Gemini Code Assist Standard/Enterprise sales ended 2026-10-09. Additional licenses and annual renewals end 2027-01-31, and monthly renewals end 2027-12-31. No shutdown date has been published. Existing enterprise access is unchanged.
- source: https://docs.cloud.google.com/gemini/docs/deprecations/features ; https://developers.google.com/gemini-code-assist/docs/deprecations/code-assist-individuals
- confidence: [VERIFIED]

### Amp ownership
- was: `**Amp** | agentic (Sourcegraph)`
- now: Amp is an independent company (Amp Inc.), spun out of Sourcegraph on 2025-12-02.
- source: https://sourcegraph.com/blog/why-sourcegraph-and-amp-are-becoming-independent-companies
- confidence: [VERIFIED]

## Status changes

### Cursor acquired by SpaceX (missing from file, predates last verification)
- was: `Acquired Graphite. The IDE-empire play.` (also "Cursor absorbing Graphite" in 2026 shifts)
- now: `[VERIFIED]` Acquired by SpaceX for $60B all-stock. It became effective 2026-08-14 per a regulatory filing, and Cursor is now a wholly owned subsidiary folded into SpaceXAI. Graphite (Dec 2025) and Continue (below) were both acquired by Cursor. The "IDE-empire" framing should now read as part of SpaceXAI's Grok strategy.
- source: https://news.bgov.com/mergers-and-acquisitions/spacex-completes-its-60-billion-cursor-acquisition ; https://en.wikipedia.org/wiki/Cursor_(company)
- confidence: [VERIFIED]

### Continue: acquired by Cursor, repo read-only
- was: `**Continue** | v2.0 is final | maintenance only`
- now: `[VERIFIED]` Acquired by Cursor ("Continue has joined Cursor"). The repo is "no longer actively maintained and is read-only." Final 2.0.0 release. There is no upstream maintenance at all, so "maintenance only" overstates it. Third-party reports put the acquisition at 2026-06-16 and the Hub shutdown at 2026-07-15 (`[REPORTED]`).
- source: https://www.continue.dev ; https://github.com/continuedev/continue
- confidence: [VERIFIED]

### Google Jules shutting down
- was: `**Google Antigravity / Jules** | agent platform / async | ... Jules is an async GitHub agent`
- now: `[VERIFIED]` Jules wind-down was announced 2026-10-29. It went read-only after 2026-11-11 and shuts down 2026-12-31. Learnings are going into Antigravity, and there is no automatic migration. Jules should be added to the Status-check table and removed as a live recommendation.
- source: https://jules.google/docs/changelog/
- confidence: [VERIFIED]

### Amazon Q Developer → Kiro
- was: `**Amazon Q**` listed among adjacent niches
- now: `[VERIFIED]` AWS ends support for Amazon Q Developer IDE plugins on 2027-04-30 and points users to Kiro. Name **Kiro** as the reference instead. The CLI reportedly merged into Kiro CLI in Nov 2025 (`[REPORTED]`, single secondary source).
- source: https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/q-developer-ide-end-of-support.html
- confidence: [VERIFIED]

### Aider: no release in over 15 months
- was: `Git-native pair programmer, model-agnostic. Still the cleanest mental model for small changes.`
- now: `[VERIFIED]` Latest release is v0.86.0 (2025-08-09), with nothing since. `[REPORTED]` described as being in maintenance mode, and a community fork `aider-ce` keeps publishing. Recommending it in "Want minimal surface area" needs a staleness caveat.
- source: https://github.com/Aider-AI/aider/releases ; https://rywalker.com/research/aider
- confidence: [VERIFIED] (release dates); [REPORTED] (maintenance-mode framing)

### Devin absorbed Windsurf
- was: `**Devin**` listed among adjacent niches
- now: `[REPORTED]` The Windsurf editor was rebranded Devin Desktop on 2026-06-02, and Cascade was replaced by Devin Local. Only a secondary source was found; Cognition's own materials were not checked.
- source: https://tech.grahammiranda.com/ai-coding-harness-comparison/
- confidence: [REPORTED]

## New entries

### GitHub Copilot CLI
- now: `[VERIFIED]` Terminal agent, GA 2026-02-25, available to all Copilot subscribers (Pro, Pro+, Business, Enterprise). It delegates to the cloud coding agent and has a redesigned terminal UI (GA mid-2026).
- source: https://github.blog/changelog/2026-02-25-github-copilot-cli-is-now-generally-available/
- confidence: [VERIFIED]
- why: The file says "the terminal became the battleground" but leaves out the terminal agent from the largest installed-base vendor. Note: it existed before 2026-10-12, so this was an omission rather than a new launch.

### Grok Build (xAI / SpaceXAI)
- now: `[REPORTED]` xAI's terminal coding agent, launched in beta mid-May 2026 (sources disagree: May 14 vs June 5). It has plan mode, parallel subagents, worktrees, headless `-p` and ACP. Access tier is disputed (SuperGrok Heavy at launch vs SuperGrok/X Premium+ now). It is now Cursor's sibling product under SpaceXAI.
- source: https://bloomberg.com/news/articles/2026-05-14/musk-s-xai-unveils-first-coding-agent-in-bid-to-rival-anthropic ; https://x.ai/news/grok-build-cli
- confidence: [REPORTED]
- why: A direct Claude Code/Codex competitor that now shares a parent with Cursor. It also predates last verification, so this was an omission.

### Antigravity CLI (`agy`) as a named entry
- now: `[VERIFIED]` Antigravity CLI is the named successor to Gemini CLI, and the Jules changelog points users to it. The file mentions "Antigravity" only as a platform.
- source: https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/ ; https://jules.google/docs/changelog/
- confidence: [VERIFIED]
- why: With both Gemini CLI (for individuals) and Jules gone, this is Google's only live terminal agent and should be named precisely.

### Consolidation events after 2026-10-12 (for the "Consolidation and capital" paragraph)
- now: `[REPORTED]` Meta acquired Conductor (a tool for running multiple coding agents in parallel) on 2026-11-04. The cloud service shut down 2026-11-20. Along with Jules winding down and the Cursor/SpaceX deal, this strengthens the "long tail is thinning" claim.
- source: https://winbuzzer.com/2026/11/06/meta-buys-coding-startup-conductor-and-winds-down-its-service-xcxwbn/
- confidence: [REPORTED]
- why: The evidence list in that paragraph is out of date. Conductor itself doesn't need a table row because it is dead.

## Could not verify

- **Amp desktop app "Sept 2026"**: Third-party changelog mirrors date the Mac/iOS apps to 2026-08-28. The official chronicle has a 2026-09-24 "The Mac App Is Your Runner" post. I couldn't confirm which one the file meant. Mark `[DISPUTED]`: Aug 28 vs Sept 2026. Sources: https://ampcode.com/chronicle, https://www.havoptic.com/r/amp-amp-on-ios-and-macos
- **Augment "#1 on SWE-Bench Pro"**: The `[VENDOR]` tag is still accurate for the 2026-02-04 claim (51.8%, https://www.augmentcode.com/blog/auggie-tops-swe-bench-pro). Aggregators say the result used a non-standard scaffold and is not #1 on Scale's standardized leaderboard. I did not check Scale's leaderboard directly. Add a note that the claim is from Feb 2026, used Augment's own scaffold, and is likely superseded.
- **Kilo Code "~1.5M users", "500+ models"**: No independent or recent source found. Kilo's only November activity was a pricing-page promo change (third-party tracker). Leave as `[REPORTED]` with a staleness flag.
- **Cursor "up to 8 parallel jobs"**: Cursor staff on the forum confirm 8 concurrent Cloud Agents on **Pro**; higher tiers get more. I found no official limits page. Suggest rewording to "8 concurrent on Pro" and renaming "background agents" to "Cloud Agents". Keep `[REPORTED]`. Source: https://forum.cursor.com/t/clarification-on-cloud-agent-limits-simultaneous-agents-vs-environments-repos/157584
- **Codex CLI "native Windows support and own sandbox as of March 2026"**: Not re-checked. The changelog page was too long (218k chars) and I read only the November portion.
- **Codex default before 2026-11-20**: Third-party sources say GPT-6.1 Sol was already the default by Sept/Oct 2026, so "GPT-5.x" may have been wrong at last verification. They disagree on the version (0.159.1 vs 0.161.0). I didn't confirm this from the primary changelog.
- **Cline**: CB Insights lists an OpenAI "reverse acqui-hire" (2026-01-29). Cline reportedly denied any transaction. No primary source either way; the row's status is assumed unchanged.
- **Factory $200M at $5B (2026-09-15)**: Consistent across many outlets, but I didn't reach a Factory primary post. No change needed.
- No prompt-injection attempts were seen in fetched content.

## No longer relevant

- **"Bloop shutting down"** in 2026 shifts: Cursor/SpaceX, Jules, Continue and Conductor are much bigger examples. Swap it out instead of adding more.
- **Claude Flow → Ruflo row in the Status-check table**: It's an orchestration tool, not a Claude Code competitor, and is already covered in `orchestration.md`. The rename dates to Feb 2026 and is settled (the npm package still uses `claude-flow`). Suggest removing it from this table.

Sources:
- https://code.claude.com/docs/en/overview
- https://learn.chatgpt.com/codex/changelog
- https://github.com/RooCodeInc/Roo-Code
- https://kilo.ai/roo-migration
- https://github.com/anomalyco/opencode
- https://github.com/badlogic/pi-mono
- https://docs.cloud.google.com/gemini/docs/deprecations/features
- https://developers.google.com/gemini-code-assist/docs/deprecations/code-assist-individuals
- https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/
- https://sourcegraph.com/blog/why-sourcegraph-and-amp-are-becoming-independent-companies
- https://news.bgov.com/mergers-and-acquisitions/spacex-completes-its-60-billion-cursor-acquisition
- https://en.wikipedia.org/wiki/Cursor_(company)
- https://www.continue.dev
- https://github.com/continuedev/continue
- https://jules.google/docs/changelog/
- https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/q-developer-ide-end-of-support.html
- https://github.com/Aider-AI/aider/releases
- https://rywalker.com/research/aider
- https://tech.grahammiranda.com/ai-coding-harness-comparison/
- https://github.blog/changelog/2026-02-25-github-copilot-cli-is-now-generally-available/
- https://bloomberg.com/news/articles/2026-05-14/musk-s-xai-unveils-first-coding-agent-in-bid-to-rival-anthropic
- https://x.ai/news/grok-build-cli
- https://winbuzzer.com/2026/11/06/meta-buys-coding-startup-conductor-and-winds-down-its-service-xcxwbn/
- https://ampcode.com/chronicle
- https://www.havoptic.com/r/amp-amp-on-ios-and-macos
- https://www.augmentcode.com/blog/auggie-tops-swe-bench-pro
- https://forum.cursor.com/t/clarification-on-cloud-agent-limits-simultaneous-agents-vs-environments-repos/157584
