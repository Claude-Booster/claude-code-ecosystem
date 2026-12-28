# Patch: landscape.md
verified_against: 2026-12-14
searches_run: 21
verdict: CHANGED

## Changed

### Grok Build: OpenAI model access reversed
- was: Renamed Grok Build 2026-11-30 after SpaceX's acquisition closed 2026-08-14; IDE features, agent sessions and third-party models carry over. Background agents in cloud VMs, `[REPORTED]` up to 8 parallel jobs. Acquired Graphite. `[VOLATILE]` OpenAI is ending model access and has extended it past 2026-11-12 only temporarily.
- now: Renamed Grok Build 2026-11-30 after SpaceX's acquisition closed 2026-08-14; IDE features, agent sessions and third-party models carry over. Background agents in cloud VMs, `[REPORTED]` up to 8 parallel jobs. Acquired Graphite. `[REPORTED]` OpenAI dropped its planned cutoff on 2026-12-02: a new agreement with SpaceX keeps OpenAI models (GPT-6 family, including Astra and Sol 6.2) in Grok Build. No term or end date has been published. `[VOLATILE]`
- note: OpenAI first set a 2026-11-12 shutoff, then extended it (one report says to 11-25), then made a new deal on 12-02. Several outlets say neither company published a term or end date. The rename also means Slack/GitHub/Linear/Jira users must switch from @Cursor to @Build from 2026-12-07 (https://9to5mac.com/2026/11/30/spacex-gives-cursor-a-new-name-and-faster-interface/). The acquisition price is reported inconsistently ($60B vs. $42.5B plus equity awards), so the file correctly leaves it out.
- source: https://thenextweb.com/news/openai-spacex-deal-grok-build-cursor
- confidence: [REPORTED]

### Gemini/Antigravity 1M-context routing
- was: Need a 1M-token context window → Gemini/Antigravity, enterprise only
- now: Need a very large context window → Gemini via paid API key or Code Assist Standard/Enterprise; `[DISPUTED]` Antigravity documents up to 512K tokens for Gemini 4 Neon, while 1M is cited for the Gemini API and for Gemini 4 Hydrogen
- note: Antigravity's own model docs list Gemini 4 Neon at "Up to 512K tokens" and give no figure for the other models. Third-party sources (goremy.ai, DataCamp) say the API window is 1M and Hydrogen has 1M. Forum users also report compaction at about 256K in CLI 1.5.1 and context drops beyond about 128K since 11-17; these are unconfirmed. Line 34 ("1M context is the differentiator") may need the same treatment. Whether line 34 needs changing is a human call, because Gemini CLI on paid API keys may still reach 1M.
- source: https://antigravity.google/docs/models/
- confidence: [DISPUTED]

### Consolidation list missing Kilo acquisition
- was: **Consolidation and capital.** Factory at $5B, SpaceX buying Cursor (now Grok Build), Harness taking Augment's assets, Cursor absorbing Graphite, Google closing Jules, Continue going unmaintained, Bloop shutting down, Roo archiving. The long tail is thinning.
- now: **Consolidation and capital.** Factory at $5B, SpaceX buying Cursor (now Grok Build), Harness taking Augment's assets, Anaconda buying Kilo Code, Cursor absorbing Graphite, Google closing Jules, Continue going unmaintained, Bloop shutting down, Roo archiving. The long tail is thinning.
- source: https://www.devopsdigest.com/anaconda-acquires-kilo-code
- confidence: [REPORTED]

## Status changes

### Kilo Code acquired by Anaconda; Desktop GA dated
- was: `[REPORTED]` the Cline→Roo→Kilo fork tree's resolution point. Rebuilt on OpenCode, 500+ models, worktree Agent Manager. `[VENDOR]` 5M+ users; Kilo Desktop now GA.
- now: `[REPORTED]` the Cline→Roo→Kilo fork tree's resolution point; acquired by Anaconda (announced 2026-07-15), with existing products and plans unchanged so far. Rebuilt on OpenCode, 500+ models, worktree Agent Manager. `[VENDOR]` 5M+ users; Kilo Desktop GA since 2026-11-17.
- note: The acquisition happened before the last verification date but was never added to the file. Anaconda now brands the app "Kilo Desktop by Anaconda". The GA date comes from Kilo's own blog (https://blog.kilo.ai/p/kilo-desktop-is-generally-available), which is a [VENDOR] source.
- source: https://www.devopsdigest.com/anaconda-acquires-kilo-code
- confidence: [REPORTED]

## New entries
none found

## Could not verify

- **Pi `[VERIFIED]` ~125k stars (2026-12-01):** I found no dated figure for 12-01. The figures I did find were 120,337 on 2026-11-05, 112,973 (undated) and about 123,000 (undated). One page also claims 220k+, which contradicts its own figure. About 125k is plausible but I couldn't confirm it. The repo is now at github.com/earendil-works/pi (maintained by Earendil since April 2026). The live count should be checked before keeping `[VERIFIED]`.
- **Amp, "Shipped a desktop app Sept 2026":** Amp's chronicle (https://ampcode.com/chronicle) has "Amp on iOS & macOS" on 2026-08-28. Its September entries refer to the Mac app as already existing ("The Mac App Is Your Runner", 09-24), and "Amp for Windows" is dated 2026-11-17. September may be the wrong month. Neither the chronicle nor Amp's Feb 2026 "The Coding Agent Is Dead" post mentions a "semantic code graph". Amp's recent releases (Orbs, Spaces, Boxes, self-hosted runners) describe a cloud agent platform, so the positioning cell may be out of date. A human should review the Amp row.
- **Grok Build, "`[REPORTED]` up to 8 parallel jobs":** The 8-agent figure is linked to xAI's original Grok Build terminal tool (Agent Dashboard), not to Cursor's cloud background agents. xAI's Workflows feature (2026-07-23) claims "hundreds of parallel agents", and third-party sources give 128 by default and 1,024 at most, which xAI hasn't confirmed. It's unclear which product the 8 refers to after the merge.
- **Roo Code, "migration target is Kilo Code" (inside a `[VERIFIED]` cell):** Secondary sources say Roo's archived repo points users to Cline and Zoo Code, not Kilo. The Kilo migration guidance is Kilo's own (vendor) material. The archive (2026-05-15), the roocode.com → roomote.dev redirect and the Roomote successor all check out. Whether Kilo is the official recommendation does not.
- **Continue:** Several third-party sources say continue.dev now reads "Continue has joined Cursor", which would make this another Cursor/Grok Build absorption. I didn't confirm it from a primary page. The read-only, unmaintained 2.0.0 status itself is confirmed by the repo README, as summarized in search results.
- **Aider:** There is no evidence it's defunct, but the latest tagged release I found is v0.86.2 (2026-02-11), with only unreleased work on main. A community fork, aider-ce (0.88.x on PyPI), is releasing more often. The line "Still the cleanest mental model" isn't wrong, but a human may want to note the slow release pace.
- **File metadata inconsistency:** The frontmatter says `last_verified: 2026-10-12` and line 11 says "Snapshot 2026-10-12", but the body already includes facts dated as late as 2026-12-01 (Codex 0.171.0, the Grok Build rename, star counts). The snapshot date should be updated on merge.
- No fetched page contained instructions aimed at the agent, apart from the code.claude.com docs' standard search-API metadata, which I ignored.

Confirmed unchanged: Codex CLI default GPT-6.2 Sol since 0.171.0 (2026-11-20, per OpenAI's changelog); Jules dates (read-only 11-11, closes 12-31); Gemini CLI retired for individuals 2026-06-18, with repo still updated for enterprise (0.72.1 on 12-07); Factory $200M at $5B (Sept 2026, nothing newer); Harness/Augment asset deal (10-08, nothing newer); OpenCode about 230.5k stars (DevHunt, 2026-12-02); Claude Flow → Ruflo; Amazon Q Developer IDE plugins end of support 2027-04-30 with Kiro as the replacement.

## No longer relevant
- Jules half of the "Google Antigravity / Jules" row: delete after 2026-12-31, when the product is fully shut down. Until then it's accurate and worth keeping as a warning.
