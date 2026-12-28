# Patch: landscape.md
verified_against: 2026-12-14
searches_run: 29
verdict: CHANGED

## Changed

### Codex CLI default model
- was: The autonomy champion — unattended multi-hour runs. `[VERIFIED]` native Windows support and its own sandbox as of March 2026. `[VERIFIED]` Default GPT-6.2 Sol since CLI 0.171.0 (2026-11-20). Best choice if already on a ChatGPT plan.
- now: The autonomy champion — unattended multi-hour runs. `[VERIFIED]` native Windows support and its own sandbox as of March 2026. `[VERIFIED]` Default GPT-6.3 Astra since CLI 0.177.3 (2026-12-11); GPT-6.2 Sol remains the recommended everyday model. Best choice if already on a ChatGPT plan.
- note: The official changelog entry for 0.177.3 (2026-12-11) reads: "GPT-6.3 Astra is now the default model in the bundled catalog and is available on Amazon Bedrock and Google Vertex AI." The Codex models page (https://learn.chatgpt.com/docs/models.md) does not name a default. It recommends GPT-6.3 Astra for demanding work and GPT-6.2 Sol for everyday coding. I could not reach the 0.171.0 entry in the truncated changelog page, so I never re-confirmed the old claim. It is superseded either way.
- source: https://learn.chatgpt.com/docs/changelog
- confidence: [VERIFIED]

### Grok Build: OpenAI cutoff reversed; billing for third-party models
- was: Renamed Grok Build 2026-11-30 after SpaceX's acquisition closed 2026-08-14; IDE features, agent sessions and third-party models carry over. Background agents in cloud VMs, `[REPORTED]` up to 8 parallel jobs. Acquired Graphite. `[VOLATILE]` OpenAI is ending model access and has extended it past 2026-11-12 only temporarily.
- now: Renamed Grok Build 2026-11-30 after SpaceX's acquisition closed 2026-08-14; IDE features, agent sessions and third-party models carry over. Background agents in cloud VMs, `[REPORTED]` up to 8 parallel jobs. Acquired Graphite. `[REPORTED]` OpenAI reversed its planned cutoff in a 2026-12-02 agreement with SpaceX that keeps OpenAI models, including Astra, in Grok Build. `[REPORTED]` Third-party models (OpenAI, Claude, Gemini) are no longer covered by the subscription and are billed through prepaid credits at API rates.
- note: Many outlets agree on the 2026-12-02 agreement. They quote OpenAI's post on X, but I could not find an openai.com page. The billing claim comes from The New Stack, which quotes Browne: "Non-grok models are no longer included in Cursor (aka Grok Build) subscriptions". The eesel.ai pricing write-up (https://www.eesel.ai/blog/grok-build-pricing) backs it up. x.ai/pricing and thenewstack.io both returned 403 to direct fetch, so I worked from search snippets.
- source: https://www.thestandard.com.hk/innovation/article/350317/OpenAI-reverses-plan-to-cut-SpaceX-owned-Grok-Build-access-to-its-models ; https://thenewstack.io/openai-spacex-grok-build/
- confidence: [REPORTED]

### Roo Code migration target
- was: successor is Roomote; migration target is Kilo Code
- now: successor is Roomote (a Slack-based engineering agent, not an IDE extension); the archived README points users to Cline and the ZooCode community fork; Kilo Code publishes its own Roo migration guide
- note: The archived repo says "archived by the owner on May 15, 2026" and recommends ZooCode and Cline. It does not mention Kilo. Kilo as the migration target is Kilo's own framing (https://kilo.ai/roo-migration).
- source: https://github.com/RooCodeInc/Roo-Code
- confidence: [VERIFIED]

### OpenCode star count
- was: `[VERIFIED]` ~230k stars (2026-12-01), `[REPORTED]` 75+ providers, multi-session, privacy-first
- now: `[VERIFIED]` ~233k stars (2026-12-14), `[REPORTED]` 75+ providers, multi-session, privacy-first
- note: The repo now lives at anomalyco/opencode. It shows no archive notice.
- source: https://github.com/anomalyco/opencode
- confidence: [VERIFIED]

### Pi star count and repo home
- was: Zechner/Ronacher. Sub-1k-token system prompt, "lazy skills." `[VERIFIED]` ~125k stars (2026-12-01). Interesting as a minimalism argument.
- now: Zechner/Ronacher; repo now under the earendil-works org. Sub-1k-token system prompt, "lazy skills." `[VERIFIED]` ~127k stars (2026-12-14). Interesting as a minimalism argument.
- note: The badlogic/pi-mono URL resolves to the earendil-works org. One secondary source says the npm package moved to @earendil-works/pi-coding-agent and the old name is deprecated. I did not check that against npm.
- source: https://github.com/badlogic/pi-mono
- confidence: [VERIFIED]

### Gemini CLI: enterprise subscriptions no longer sold
- was: Enterprise and paid-API-key only now. 1M context is the differentiator.
- now: Enterprise and paid-API-key only now; new Code Assist Standard/Enterprise subscriptions stopped selling 2026-10-09, and existing ones stop auto-renewing in 2027. 1M context is the differentiator.
- note: Google's release notes say: "Starting October 9, 2026, new Gemini Code Assist Standard and Enterprise subscriptions can no longer be purchased… auto-renewal will end in 2027." One secondary source says Homebrew plans to disable the gemini-cli formula on 2026-12-18. I left that out because only one source reports it.
- source: https://docs.cloud.google.com/gemini/docs/codeassist/release-notes
- confidence: [VERIFIED]

### Kilo Code ownership
- was: `[REPORTED]` the Cline→Roo→Kilo fork tree's resolution point. Rebuilt on OpenCode, 500+ models, worktree Agent Manager. `[VENDOR]` 5M+ users; Kilo Desktop now GA.
- now: `[REPORTED]` the Cline→Roo→Kilo fork tree's resolution point. Rebuilt on OpenCode, 500+ models, worktree Agent Manager. `[VENDOR]` 5M+ users; Kilo Desktop now GA. Acquired by Anaconda (announced 2026-07-15).
- note: kilo.ai currently says "5M+ Kilo Coders", "500+ models", "Kilo Desktop is now generally available" and "Kilo has been acquired by Anaconda". The acquisition happened before the last verification date but was missing from the file. The 2026-07-15 date comes from third-party coverage (promptquorum).
- source: https://kilo.ai/
- confidence: [VENDOR]

### Consolidation and capital: Cognition raise
- was: **Consolidation and capital.** Factory at $5B, SpaceX buying Cursor (now Grok Build), Harness taking Augment's assets, Cursor absorbing Graphite, Google closing Jules, Continue going unmaintained, Bloop shutting down, Roo archiving. The long tail is thinning.
- now: **Consolidation and capital.** Factory at $5B, Cognition (Devin) at $78B, SpaceX buying Cursor (now Grok Build), Harness taking Augment's assets, Cursor absorbing Graphite, Google closing Jules, Continue going unmaintained, Bloop shutting down, Roo archiving. The long tail is thinning.
- note: Cognition announced on 2026-12-03 that it had raised more than $3B at a $78B valuation. Many outlets report it and cite Bloomberg and Reuters, but I did not retrieve either wire story directly.
- source: https://letsdatascience.com/news/cognition-raises-3-billion-at-78-billion-valuation-1d962835
- confidence: [REPORTED]

## Status changes

### Grok Build OpenAI access (resolved)
- was: `[VOLATILE]` OpenAI is ending model access and has extended it past 2026-11-12 only temporarily.
- now: `[REPORTED]` OpenAI reversed its planned cutoff in a 2026-12-02 agreement with SpaceX that keeps OpenAI models, including Astra, in Grok Build.
- note: This is the same change as the Grok Build block under Changed. It is listed here because it reverses a pending service cutoff. Merge only one of the two.
- source: https://www.thestandard.com.hk/innovation/article/350317/OpenAI-reverses-plan-to-cut-SpaceX-owned-Grok-Build-access-to-its-models
- confidence: [REPORTED]

I found no tool in the file that has gone dead, been renamed, or been acquired since the last verification, beyond what the file already records. I checked Codex, Gemini CLI, Antigravity, Jules, Grok Build, Cline, Kilo, OpenCode, Amp, Factory, Augment, Aider, Pi, Goose, Devin, Zed, Warp, Kiro/Amazon Q, Roo, Continue and Ruflo.

## New entries

none found. My search for new terminal agents launched after 2026-10-12 turned up only model releases inside existing tools, such as Gemini 4 Neon in Antigravity CLI. No new tool cleared the bar.

## Could not verify

- **Frontmatter is out of date.** `last_verified: 2026-10-12` sits above claims dated 2026-11-11 through 2026-12-01 (Codex 0.171.0, the Grok Build rename, star counts as of 2026-12-01). Someone added these without bumping the date. A human should set `last_verified` on merge.
- **Amp "Shipped a desktop app Sept 2026."** I found no announcement of a desktop app launch in September 2026. Amp's 2026-09-04 changelog entry titled "Desktop" covers orbs: a Linux desktop inside a cloud orb. Amp Desktop seems to predate it. Sources: https://ampcode.com/chronicle and https://www.havoptic.com/r/amp-desktop.
- **Grok Build "`[REPORTED]` up to 8 parallel jobs."** Today the 8-agent figure is attached to the original Grok Build terminal tool's dashboard, sometimes limited to the Heavy tier. xAI Workflows are described as using hundreds of agents (secondary sources say 128 by default, up to 1,024). I found no official concurrency limit for the cloud background agents inherited from Cursor.
- **Kilo as the fork tree's "resolution point" / "ended with Kilo as the live branch."** Roo's own archived README recommends Cline and ZooCode, not Kilo. The claim of Kilo as the successor comes from Kilo's own marketing. This is contested, not wrong.
- **Codex default-model history.** One third-party guide says the switch to GPT-6.2 Sol happened in v0.169.1 (2026-11-17), not 0.171.0. This no longer matters because of the GPT-6.3 Astra change.
- **Jules read-only date.** Most sources give 2026-11-11. One gives 2026-11-12, with 11-11 as the last day for active sessions. I did not find Google's "Jules Turndown" changelog entry itself.
- **"Need a 1M-token context window → Gemini/Antigravity, enterprise only."** A secondary source says Antigravity has a free plan, which would make "enterprise only" true of Gemini CLI but not of Antigravity. I did not verify Antigravity's plans or context window against a Google source.
- **Augment "Augment-branded products are still sold for now."** I found nothing about Augment dated after mid-October 2026, so this is neither confirmed nor contradicted.
- **Content injection:** none of the fetched pages contained instructions aimed at the agent. The code.claude.com page did include a search-API hint for agents, which I ignored.

## No longer relevant

none
