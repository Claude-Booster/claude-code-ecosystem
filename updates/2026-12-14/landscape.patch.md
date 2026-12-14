# Patch: landscape.md
verified_against: 2026-12-14
searches_run: 25
verdict: CHANGED

## Changed

### Codex CLI default model
- was: The autonomy champion — unattended multi-hour runs. `[VERIFIED]` native Windows support and its own sandbox as of March 2026. `[VERIFIED]` Default GPT-6.2 Sol since CLI 0.171.0 (2026-11-20). Best choice if already on a ChatGPT plan.
- now: The autonomy champion — unattended multi-hour runs. `[VERIFIED]` native Windows support and its own sandbox as of March 2026. `[VERIFIED]` Default GPT-6.3 Astra in the bundled model catalog since CLI 0.177.3 (2026-12-11), replacing GPT-6.2 Sol (default since 0.171.0). Best choice if already on a ChatGPT plan.
- note: The release notes for 0.177.3 say "GPT-6.3 Astra is now the default model in the bundled catalog." The OpenAI changelog says the same. Third-party reports say account access to Astra is rolling out in stages, and that Business and Enterprise users still start on GPT-6.2 Sol in the Codex app. That plan-by-plan detail comes from secondary coverage of help.openai.com, which I didn't fetch, so it isn't in `now:`. Users can pin a model in `~/.codex/config.toml`.
- source: https://github.com/openai/codex/releases
- confidence: [VERIFIED]

### Grok Build: OpenAI model access restored
- was: Renamed Grok Build 2026-11-30 after SpaceX's acquisition closed 2026-08-14; IDE features, agent sessions and third-party models carry over. Background agents in cloud VMs, `[REPORTED]` up to 8 parallel jobs. Acquired Graphite. `[VOLATILE]` OpenAI is ending model access and has extended it past 2026-11-12 only temporarily.
- now: Renamed Grok Build 2026-11-30 after SpaceX's acquisition closed 2026-08-14; IDE features, agent sessions and third-party models carry over. Background agents in cloud VMs, `[REPORTED]` up to 8 parallel jobs. Acquired Graphite. `[REPORTED]` OpenAI reversed its planned cutoff on 2026-12-02 under a new agreement with SpaceX; GPT-6 models (Sol 6.2, Astra) stay available, terms undisclosed.
- note: Many outlets report the reversal and quote posts on X from OpenAI and @build dated 2026-12-02. I couldn't fetch the primary posts themselves. The "8 parallel jobs" figure is still in this line but is questionable; see Could not verify.
- source: https://gizmodo.com/openai-and-grok-build-formerly-cursor-can-be-friends-again-2000848432
- confidence: [REPORTED]

### Aider release cadence
- was: Git-native pair programmer, model-agnostic. Still the cleanest mental model for small changes.
- now: Git-native pair programmer, model-agnostic. Still the cleanest mental model for small changes. `[VERIFIED]` Not archived, but no release since aider-chat 0.86.2 (2026-02-12).
- note: According to PyPI, the release before 0.86.2 was 0.86.1 (2025-08-13). The GitHub repo shows no archive or maintenance notice and has 50.5k stars. Secondary reviews disagree about whether commits continued after May 2026, and they mention an actively released community fork called cecli. I didn't verify the fork, so it's left out. A reviewer may want to reconsider "Aider or Pi" in the "minimal surface area" recommendation.
- source: https://pypi.org/project/aider-chat/
- confidence: [VERIFIED]

### Consolidation paragraph: add Anaconda/Kilo
- was: **Consolidation and capital.** Factory at $5B, SpaceX buying Cursor (now Grok Build), Harness taking Augment's assets, Cursor absorbing Graphite, Google closing Jules, Continue going unmaintained, Bloop shutting down, Roo archiving. The long tail is thinning.
- now: **Consolidation and capital.** Factory at $5B, SpaceX buying Cursor (now Grok Build), Harness taking Augment's assets, Anaconda buying Kilo Code, Cursor absorbing Graphite, Google closing Jules, Continue going unmaintained, Bloop shutting down, Roo archiving. The long tail is thinning.
- source: https://www.anaconda.com/blog/anaconda-acquires-kilo-code
- confidence: [VENDOR]

## Status changes

### Kilo Code acquired by Anaconda
- was: `[REPORTED]` the Cline→Roo→Kilo fork tree's resolution point. Rebuilt on OpenCode, 500+ models, worktree Agent Manager. `[VENDOR]` 5M+ users; Kilo Desktop now GA.
- now: `[REPORTED]` the Cline→Roo→Kilo fork tree's resolution point. Acquired by Anaconda 2026-07-15; products and pricing unchanged for existing users. Rebuilt on OpenCode, 500+ models, worktree Agent Manager. `[VENDOR]` 5M+ users; Kilo Desktop now GA.
- note: This acquisition happened before the 2026-10-12 verification but the file never mentioned it. The kilo.ai homepage currently shows the banner "Kilo has been acquired by Anaconda" and still claims "5M+ Kilo Coders" and "500+ models." At acquisition time, Kilo's own X post said 3M developers. The homepage doesn't mention OpenCode, so I didn't re-check "Rebuilt on OpenCode."
- source: https://www.anaconda.com/blog/anaconda-acquires-kilo-code
- confidence: [VENDOR]

### Continue acquired by Cursor
- was: unmaintained; repo is read-only, no further fixes
- now: unmaintained; repo is read-only, no further fixes; team acqui-hired by Cursor (now Grok Build) June 2026
- note: This also predates the last verification. Secondary sources say the continue.dev homepage reads "Continue has joined Cursor." Reported announcement dates vary between June 16 and June 22, 2026. The repo README confirms the read-only, no-longer-maintained notice. A maintained fork, "Finish 2.1" on Codeberg, exists but I didn't evaluate it.
- source: https://thenewstack.io/cursor-acquires-continue-coding/
- confidence: [REPORTED]

## New entries
none found

## Could not verify

- **Grok Build "`[REPORTED]` up to 8 parallel jobs" for cloud-VM background agents.** The 8-agent figure in the sources comes from xAI's original Grok Build CLI, which ran *local* parallel agents and reportedly required the SuperGrok Heavy tier. It doesn't describe Cursor's cloud agents. One secondary source says the cloud-agent docs set no parallel cap. Grok Build Workflows reportedly default to 128 agents with a ceiling of 1,024. The official changelog (cursor.com/changelog/multiplayer-slack, dated 2026-12-07) covers multiplayer Cloud Agents and steering with `@Build` in Slack and Teams, but gives no parallel limit. The claim looks like it mixes up two products. Recommend `[DISPUTED]`.
- **Grok Build pricing for non-Grok models.** One report quotes a commentator saying OpenAI, Claude and Gemini models are no longer included in Grok Build subscriptions and need paid credits. I found no official source, so it isn't in the patch.
- **Augment "Augment-branded products are still sold for now."** The only post-deal evidence is a secondary blog (better-design.com) saying the pricing page still listed Standard and Business plans on 2026-11-27. Harness's announcement doesn't cover existing subscriptions. The claim isn't contradicted, but it's thinly supported.
- **Amp "Shipped a desktop app Sept 2026."** I didn't confirm the September date. Amp's news page shows a Windows desktop app on 2026-11-17 (ampcode.com/news/amp-for-windows), along with a Threads HTTP API and "orbs" (cloud machines) in early December. The line isn't wrong, but it may undersell how far Amp has shifted toward cloud agents.
- **Frontmatter inconsistency.** `last_verified: 2026-10-12` and the "Snapshot 2026-10-12" header don't match content dated 2026-11-11 through 2026-12-01 (the Jules read-only date, Codex 0.171.0, the Grok Build rename, star counts). Some part of the file was edited after its stated verification date. This is for a human to reconcile.
- **Repo moves (no wording change needed).** OpenCode's repo now serves from github.com/anomalyco/opencode with about 233k stars. Pi lives at github.com/earendil-works/pi with 127k stars, and Earendil has maintained it since its April 2026 acquisition. Both are consistent with the file's "~230k" and "~125k (2026-12-01)."
- **Untrusted content.** The primary source page (code.claude.com/docs/en/overview) includes frontmatter addressed to agents, telling them to use a site search API. I treated it as page data and didn't act on it. Nothing in the fetched or searched content tried to redirect this task.

## No longer relevant
none

**Confirmed unchanged:**
- Roo Code archived on 2026-05-15, with Roomote as successor
- Gemini CLI consumer cutoff on 2026-06-18; enterprise and paid API keys keep access
- Jules read-only since 2026-11-11, closing 2026-12-31
- Factory raised $200M at a $5B valuation on 2026-09-15 (Reuters via The Star)
- Harness bought Augment assets on 2026-10-08
- Claude Flow renamed to Ruflo
- Amazon Q Developer IDE plugins lose support on 2027-04-30
- Cursor renamed Grok Build on 2026-11-30, after the deal closed on 2026-08-14

Sources:
- [Codex releases](https://github.com/openai/codex/releases) · [ChatGPT & Codex changelog](https://learn.chatgpt.com/docs/changelog) · [mindpattern GPT-6.3 Astra](https://mindpattern.ai/s/2026-12-12-gpt-6-3-astra-is-now-codex-s-default-model-and-its-system-card-says-it-asks-less-befo)
- [Gizmodo: OpenAI and Grok Build](https://gizmodo.com/openai-and-grok-build-formerly-cursor-can-be-friends-again-2000848432) · [YourStory](https://yourstory.com/ai-story/openai-reverses-plan-to-cut-off-grok-builds-access-to-its-models) · [9to5Mac rename](https://9to5mac.com/2026/11/30/spacex-gives-cursor-a-new-name-and-faster-interface/) · [Cursor changelog](https://cursor.com/changelog/multiplayer-slack)
- [Anaconda acquires Kilo Code](https://www.anaconda.com/blog/anaconda-acquires-kilo-code) · [kilo.ai](https://kilo.ai/)
- [The New Stack: Cursor acquires Continue](https://thenewstack.io/cursor-acquires-continue-coding/) · [continuedev/continue](https://github.com/continuedev/continue)
- [PyPI aider-chat](https://pypi.org/project/aider-chat/) · [Aider GitHub](https://github.com/Aider-AI/aider)
- [Pi GitHub](https://github.com/earendil-works/pi) · [OpenCode GitHub](https://github.com/sst/opencode)
- [Harness blog](https://www.harness.io/blog/harness-acquires-augment-code-cosmos) · [better-design.com Augment](https://better-design.com/blog/augment-code)
- [Gemini CLI transition discussion](https://github.com/google-gemini/gemini-cli/discussions/27274) · [Jules shutdown coverage](https://www.timesofai.com/news/google-jules-antigravity/)
- [Reuters via The Star: Factory](https://www.thestar.com.my/tech/tech-news/2026/09/16/ai-coding-agent-startup-factory-triples-valuation-to-5-billion-in-latest-funding-round)
- [AWS Q Developer end of support](https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/q-developer-ide-end-of-support.html)
- [Kilo: Roo shutdown](https://kilo.ai/compare/roo-code-shutdown-roomote) · [Ruflo](https://github.com/ruvnet/ruflo) · [Amp chronicle](https://ampcode.com/chronicle)
- [Claude Code overview](https://code.claude.com/docs/en/overview)
