# Patch: landscape.md
verified_against: 2026-12-07
searches_run: 20
verdict: CHANGED

## Changed
### Grok Build: OpenAI model access reversed
- was: Renamed Grok Build 2026-11-30 after SpaceX's acquisition closed 2026-08-14; IDE features, agent sessions and third-party models carry over. Background agents in cloud VMs, `[REPORTED]` up to 8 parallel jobs. Acquired Graphite. `[VOLATILE]` OpenAI is ending model access and has extended it past 2026-11-12 only temporarily.
- now: Renamed Grok Build 2026-11-30 after SpaceX's acquisition closed 2026-08-14; IDE features, agent sessions and third-party models carry over. Background agents in cloud VMs, `[REPORTED]` up to 8 parallel jobs. Acquired Graphite. `[VOLATILE]` OpenAI reversed its planned cutoff: a new OpenAI–SpaceX agreement (2026-12-02) keeps OpenAI models available in Grok Build and widens access to Astra models.
- note: OpenAI's post gives the full history: an August 28 notice set the cutoff for November 12, a November 12 update extended access temporarily, and a December 2 update announced the new agreement. Secondary coverage says @Cursor mentions in Slack and GitHub become @Build starting 2026-12-07. That is not added because it comes from secondary sources only.
- source: https://openai.com/index/our-decision-on-cursor-following-its-acquisition-by-spacex/
- confidence: [VERIFIED]

### Roo Code: the correct migration reference
- was: successor is Roomote; migration target is Kilo Code
- now: team now builds Roomote; Roo's archived README recommends Cline or the community fork ZooCode; Kilo Code publishes its own Roo migration guide
- note: The archived repo README (archived 2026-05-15) names only ZooCode and Cline. It does not mention Kilo or Roomote. "Migration target is Kilo Code" comes from Kilo's own marketing, not from Roo. The fork-tree narrative at the end of the file can stay, since Kilo is still a live descendant, but it is a Kilo-side framing.
- source: https://github.com/RooCodeInc/Roo-Code
- confidence: [VERIFIED]

## Status changes
### Kilo Code acquired by Anaconda
- was: `[REPORTED]` the Cline→Roo→Kilo fork tree's resolution point. Rebuilt on OpenCode, 500+ models, worktree Agent Manager. `[VENDOR]` 5M+ users; Kilo Desktop now GA.
- now: `[REPORTED]` the Cline→Roo→Kilo fork tree's resolution point. Rebuilt on OpenCode, 500+ models, worktree Agent Manager. `[VERIFIED]` Acquired by Anaconda (announced 2026-07-15); existing products and plans unchanged. `[VENDOR]` 5M+ users; Kilo Desktop now GA.
- note: The deal predates the last verification (2026-10-12) but was missing from the file. Kilo's homepage now shows a "Kilo has been acquired by Anaconda" banner. Coverage at acquisition time cited 3M+ developers, and the homepage now says 5M+. The 5M+ figure is a vendor claim and keeps its tag. The consolidation paragraph in "2026 shifts" could also list "Anaconda buying Kilo", but that is left for the reviewer to decide.
- source: https://anaconda.com/press/anaconda-acquires-kilo-code
- confidence: [VERIFIED]

## New entries
none found. No tool launched after 2026-10-12 cleared the bar. The closest candidates were model launches inside existing tools: Gemini 4 Neon reached Antigravity and Antigravity CLI on 2026-11-18. For the reviewer: GitHub Copilot CLI (GA 2026-02-25) is a notable terminal agent missing from the field table. It existed before the last verification, though, so it is outside this task's scope.

## Could not verify
- **Aider "Still the cleanest mental model":** Secondary reviews say Aider is in maintenance mode. They cite v0.86.0 (Aug 2025) as the last feature release and v0.86.2 (Feb 2026) as the latest tag. I did not check GitHub releases or PyPI directly. If confirmed, the entry should say Aider is maintained but no longer adding features.
- **Amp "Shipped a desktop app Sept 2026":** Ampcode docs confirm a native desktop app on several platforms. A release tracker (havoptic.com) shows desktop releases from Amp 2026.09.04 onward. I found no official launch announcement with a date. The claim is plausible but unconfirmed by a primary source.
- **Continue ownership:** One aggregator says Continue's site says it "joined Cursor". The official README confirms read-only status and the final 2.0.0 release but says nothing about Cursor. The existing row is accurate, and the Cursor claim was not added.
- **Factory $5B (2026-09-15):** Still the latest round I found. An unverified October headline about a "$7b IPO" did not hold up and was ignored.
- **Codex CLI default:** Confirmed in OpenAI's changelog: 0.171.0 (2026-11-20) has "Sol as the default catalog selection". One secondary guide claims the default changed earlier, in 0.169.1. The primary source supports the file as written. No change.
- Confirmed against sources with no change needed: Jules timeline (read-only after 2026-11-11, closes 2026-12-31), Harness/Augment assets deal (2026-10-08), Gemini CLI individual retirement (2026-06-18), Continue read-only/2.0.0 final, Claude Flow→Ruflo, Amazon Q IDE plugin end of support 2027-04-30, OpenCode ~231.5k stars, and Pi ~126k stars.
- No fetched or searched content contained instructions aimed at this task.

## No longer relevant
none

Sources:
- [OpenAI: Our decision on Cursor following its acquisition by SpaceX](https://openai.com/index/our-decision-on-cursor-following-its-acquisition-by-spacex/)
- [Roo-Code GitHub (archived)](https://github.com/RooCodeInc/Roo-Code)
- [Anaconda press: Anaconda Acquires Kilo Code](https://anaconda.com/press/anaconda-acquires-kilo-code)
- [kilo.ai](https://kilo.ai/)
- [Codex changelog](https://learn.chatgpt.com/docs/changelog)
- [continuedev/continue](https://github.com/continuedev/continue)
- [anomalyco/opencode](https://github.com/sst/opencode)
- [badlogic/pi-mono](https://github.com/badlogic/pi-mono)
- [9to5Mac: SpaceX gives Cursor a new name](https://9to5mac.com/2026/11/30/spacex-gives-cursor-a-new-name-and-faster-interface/)
- [Google AI forum: Gemini 4 Neon in Antigravity](https://discuss.ai.google.dev/t/gemini-4-neon-and-orchestrator-neon-are-now-available-in-google-antigravity/202301)
- [AWS: Q Developer IDE end of support](https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/q-developer-ide-end-of-support.html)
- [SD Times: Harness acquires Augment Code assets](https://sdtimes.com/software-factory/harness-acquires-augment-code-assets-to-advanced-autonomous-sdlc/)
- [Factory Series C news](https://factory.ai/news/series-c)
- [Ampcode docs: macOS and iOS](https://ampcode.com/docs/macos-and-ios)
