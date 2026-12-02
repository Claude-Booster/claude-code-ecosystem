# Patch: orchestration.md
verified_against: 2026-12-02
searches_run: 13
verdict: CHANGED

## Changed
### Subscription policy: the June 15 restructure was paused
- was: `[VERIFIED]` **2026-04-04: Anthropic blocked Pro/Max subscribers from using their subscriptions with most third-party agent frameworks.** `[REPORTED]` From 2026-06-15 this was restructured: programmatic use (Agent SDK, `claude -p` headless, third-party tools) draws from a separate monthly credit equal to the subscription fee, with overflow billed at API rates through extra usage; subscription limits are reserved for interactive use.
- now: `[VERIFIED]` **2026-04-04: Anthropic blocked Pro/Max subscribers from using their subscriptions with most third-party agent frameworks.** `[VERIFIED]` A restructure announced 2026-05-13 would have moved programmatic use (Agent SDK, `claude -p`, third-party apps) onto a separate monthly credit from 2026-06-15. Anthropic paused it before it took effect, and its support article says this usage "still draw[s] from your subscription limits." Separately, since 2026-10-07 Max ($100/mo), Ultra ($200/mo) and Team ($20 Standard / $100 Premium per seat, pooled, capped at $500/mo) plans include monthly API credits. These apply only with an API key from a linked Claude Console organization, do not cover interactive Claude Code, expire each billing cycle, and are not available on Free, Pro or Enterprise.
- note: The support article is the primary source. Its June 15, 2026 update reads "We've paused the previously-announced changes to Claude Agent SDK usage." The Zed blog's June 16 update confirms this independently. Credit amounts come from support article 17154008. The page also shows a new "Ultra" plan tier, which may affect other files in the bundle. The current status of the April 4 block is ambiguous; see Could not verify.
- source: https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan
- confidence: [VERIFIED]

### Consequence bullet: programmatic credit no longer applies
- was: Third-party and headless usage is capped by a separate programmatic credit equal to the plan fee; heavy orchestration users exceed it quickly and pay API rates through extra usage
- now: When signed in with a subscription, third-party and headless usage (Agent SDK, `claude -p`) currently draws from the plan's regular usage limits; the separate programmatic credit announced for 2026-06-15 was paused, and Anthropic says it will give advance notice before any future change
- note: The phrase "will share advance notice before any future change takes effect" comes from Zed's June 16 update relaying Anthropic's notice to subscribers. The support article is the source for the current state.
- source: https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan
- confidence: [VERIFIED]

### Sculptor: isolation model
- was: container isolation instead of worktrees — stronger boundary
- now: each workspace is an isolated git worktree with its own branch, terminal and diff view; free, open source, MIT
- note: Imbue's product page now says "an isolated worktree with its own branch, terminal, and diff view" and "Free, open source, and MIT licensed." The old claim of a stronger container boundary no longer holds. Third-party coverage (AlphaSignal) also describes Sculptor as a research preview for Mac and Linux only.
- source: https://imbue.com/product/sculptor
- confidence: [VENDOR]

## Status changes
### Omnara: no longer a Claude Code remote control (Model cell)
- was: YC S25, voice via LiveKit, `[REPORTED]` ~$9–20/mo
- now: pivoted to an open-source (Apache-2.0), self-hostable managed agent platform; no longer a mobile/voice remote for Claude Code
- note: The current README calls Omnara "the open-source, self-hostable alternative to Claude Managed Agents and OpenAI's Agents API." It does not mention voice, LiveKit or a mobile app. The reviewer should consider removing the row, since Omnara no longer belongs in "Remote control planes."
- source: https://raw.githubusercontent.com/omnara-ai/omnara/main/README.md
- confidence: [VENDOR]

### Omnara: caveat and pricing (Caveat cell)
- was: relay sees your code — disqualifying for many enterprise contexts
- now: Not a remote control for Claude Code any more — do not recommend for this use. Self-hosting is free; Omnara Cloud has no platform fee and bills models and sandboxes pay-as-you-go
- source: https://github.com/omnara-ai/omnara
- confidence: [VENDOR]

## New entries
none found

## Could not verify
- **Whether the 2026-04-04 third-party block is still in force.** VentureBeat (2026-05-13) says the May announcement partly reversed the ban. The current support article says third-party app usage "still draw[s] from your subscription limits," which implies the use is permitted. Zed's June 16 update says third-party apps built on the Agent SDK "continue to work with Claude subscriptions exactly as they did before." No primary source says whether frameworks not built on the Agent SDK are still blocked. The bolded April sentence may now overstate the restriction; a human should decide.
- **Omnara archive status.** One search summary said the original omnara-ai/omnara repo was archived on 2026-02-02 with a pivot notice. Fetching the same URL today showed an active repo (750 commits, open PRs) and no archive notice, so the old product may have been replaced in place. The pivot itself is sourced; the archive date is not.
- **Vibe Kanban.** The README banner now reads "Vibe Kanban is sunsetting" and does not mention community maintenance. The linked shutdown post (2026-04-10) says the project "will live on, open source and community maintained." This is consistent with the file, but I found no evidence of community activity after that date.
- **Agent OS "publicly downsized" `[REPORTED]`.** I found v3.0.0 (January 2026) and Brian Casel's 2026 outlook, which says Agent OS stays free and maintained. I did not find the downsizing source again. No newer release was found.
- **Happy Coder, Grass, CCGram/CCBot, GSD, SuperClaude, Abralo, Superset, Emdash, VibeTree.** I found no shutdown or rename reports for Happy Coder (App Store listing active, MIT repo) or Grass (Grass 2.0 launched on Product Hunt on 2026-06-25; vendor claims only). CCGram/CCBot, GSD, SuperClaude and the unnamed-row tools were not searched individually.
- **Nimbalyst.** A third-party tracker lists v0.77.5 dated 2026-09-09, but its own timestamp conflicts with that date. Nothing suggests it is inactive.
- **Prompt-injection note.** The fetched sub-agents doc page ended with text asking the reader to produce a summary in a particular format. It was ignored as page content.
- **Star counts checked and unchanged:** Ruflo 82.8k, Spec Kit 153.4k, OpenSpec 76.2k, BMAD-METHOD 56.0k, Claude Squad 8.9k. Task Master's LICENSE is still MIT + Commons Clause. Conductor's acquisition by Meta (2026-11-04), its halted sign-ups and the Conductor Cloud shutdown (2026-11-20) are confirmed by TechCrunch/The Register coverage and match the file.

## No longer relevant
- Omnara row (Remote control planes table): delete it. Omnara now sells a managed agent platform, not a remote control for Claude Code (see Status changes).
