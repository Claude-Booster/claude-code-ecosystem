I checked every tagged claim and every named tool. The file mostly holds up, but four lines need changes: Roo Code's pointer to its replacements, the end of the OpenAI cutoff for Grok Build, Aider's stalled releases, and Kilo Code's acquisition by Anaconda. Several facts dated after 2026-10-12 were already in the file, and I checked each of them against a source.

```markdown
# Patch: landscape.md
verified_against: 2026-12-07
searches_run: 16
verdict: CHANGED

## Changed
### Grok Build: OpenAI cutoff reversed
- was: Renamed Grok Build 2026-11-30 after SpaceX's acquisition closed 2026-08-14; IDE features, agent sessions and third-party models carry over. Background agents in cloud VMs, `[REPORTED]` up to 8 parallel jobs. Acquired Graphite. `[VOLATILE]` OpenAI is ending model access and has extended it past 2026-11-12 only temporarily.
- now: Renamed Grok Build 2026-11-30 after SpaceX's acquisition closed 2026-08-14; IDE features, agent sessions and third-party models carry over. Background agents in cloud VMs, `[REPORTED]` up to 8 parallel jobs. Acquired Graphite. `[REPORTED]` OpenAI dropped its planned cutoff on 2026-12-02: a new agreement with SpaceX keeps the GPT-6 family (including Sol 6.2 and Astra) in Grok Build; plan and pricing terms not yet published.
- note: Many news outlets report the same 2026-12-02 agreement. I could not fetch OpenAI's own post, so the tag stays [REPORTED]. Slack and GitHub mentions move from @Cursor to @Build on 2026-12-07 (9to5Mac), a small detail the reviewer may want to add.
- source: https://thenewstack.io/openai-spacex-grok-build/
- confidence: [REPORTED]

### Aider: no release since February 2026
- was: Git-native pair programmer, model-agnostic. Still the cleanest mental model for small changes.
- now: Git-native pair programmer, model-agnostic. Still the cleanest mental model for small changes. `[VERIFIED]` No release since 0.86.2 (2026-02-12); upstream activity is minimal.
- note: PyPI release history confirms 0.86.2 on 2026-02-12, and before that 0.86.1 on 2025-08-13. Secondary reviews say Aider is in maintenance mode and name the community fork cecli (formerly Aider CE) as the more active project. I did not check cecli against a primary source. The repo is not archived.
- source: https://pypi.org/project/aider-chat/#history
- confidence: [VERIFIED]

## Status changes
### Roo Code: the archive notice points to Zoo Code and Cline, not Kilo
- was: successor is Roomote; migration target is Kilo Code
- now: extension shut down 2026-05-15; the archive notice points users to Zoo Code (community fork) and Cline; the company now focuses on Roomote, a separate cloud agent
- note: The RooCodeInc/Roo-Code README says the repo was "archived by the owner on May 15, 2026" and names ZooCode and Cline as alternatives. It does not mention Kilo Code, and it does not call Roomote a successor. This also weakens line 57 ("ended with Kilo as the live branch"), because Zoo Code is a second live branch of the Roo fork. A human should decide whether to reword that paragraph.
- source: https://github.com/RooCodeInc/Roo-Code
- confidence: [VERIFIED]

### Kilo Code: acquired by Anaconda (missing from the file)
- was: `[REPORTED]` the Cline→Roo→Kilo fork tree's resolution point. Rebuilt on OpenCode, 500+ models, worktree Agent Manager. `[VENDOR]` 5M+ users; Kilo Desktop now GA.
- now: `[REPORTED]` the Cline→Roo→Kilo fork tree's resolution point. Rebuilt on OpenCode, 500+ models, worktree Agent Manager. `[VENDOR]` 5M+ users; Kilo Desktop now GA. `[REPORTED]` Acquired by Anaconda 2026-07-15; existing products and plans unchanged.
- note: The deal was announced 2026-07-15, before the last verification, but the file never recorded it. Both companies announced it, and DevOps.com, BigDATAwire and DevOps Digest covered it. The reviewer may also want to add "Anaconda buying Kilo" to the "Consolidation and capital" paragraph.
- source: https://www.anaconda.com/blog/anaconda-acquires-kilo-code
- confidence: [REPORTED]

## New entries
none found

## Could not verify
- **Grok Build pricing for third-party models:** Some news reports say non-Grok models (OpenAI, Claude, Gemini) are no longer included in Grok Build subscriptions and now need paid credits. Neither company has published terms, so this is not in the file. Searched: "OpenAI SpaceX agreement Grok Build models".
- **Kilo user count:** In July 2026 the acquisition announcement said "3M developers". The file's `[VENDOR]` "5M+ users" claim has no dated source I could find. The two numbers don't strictly conflict, because they come from different dates. Keep the [VENDOR] tag, but a human may want to find the source of the 5M figure.
- **Codex default-model version:** The GitHub release notes for 0.171.0 (20 Nov) confirm "Sol as the default catalog selection", so the file's claim stands. One secondary guide says the switch came earlier, in 0.169.1 (17 Nov). That guide's own quote says 0.169.1 had no verified release highlights, so I side with the primary source.
- **Zoo Code activity:** I could not confirm how active the Zoo Code fork (github.com/Zoo-Code-Org/Zoo-Code) is, and secondary sources disagree.
- **Pi repo location:** github.com/badlogic/pi-mono now resolves to earendil-works/pi, with about 125.9k stars, which matches the file. The file has no URL for it, so nothing needs changing.
- None of the fetched pages contained instructions aimed at this task.

## No longer relevant
none
```

**What I checked and found still accurate:**
- **Release notes and repos:** the Codex CLI 0.171.0 default model, OpenCode at about 231.5k stars, Continue's read-only final 2.0.0 release, and the Claude Flow → Ruflo rename.
- **AWS docs:** Amazon Q Developer's IDE plugins lose support on 2027-04-30.
- **Several news reports each:** the Cursor → Grok Build rename on 2026-11-30, the Jules shutdown dates, Harness buying Augment's assets on 2026-10-08, the Gemini CLI retirement on 2026-06-18, and Factory's $200M raise at a $5B valuation.

Sources:
- [Roo-Code repo](https://github.com/RooCodeInc/Roo-Code)
- [aider-chat on PyPI](https://pypi.org/project/aider-chat/#history)
- [Anaconda: acquires Kilo Code](https://www.anaconda.com/blog/anaconda-acquires-kilo-code)
- [The New Stack: OpenAI/SpaceX Grok Build](https://thenewstack.io/openai-spacex-grok-build/)
- [YourStory: OpenAI reverses cutoff](https://yourstory.com/ai-story/openai-reverses-plan-to-cut-off-grok-builds-access-to-its-models)
- [Codex 0.171.0 release](https://github.com/openai/codex/releases/tag/rust-v0.171.0)
- [9to5Mac: Grok Build rename](https://9to5mac.com/2026/11/30/spacex-gives-cursor-a-new-name-and-faster-interface/)
- [Continue repo](https://github.com/continuedev/continue)
- [Ruflo repo](https://github.com/ruvnet/claude-flow)
- [OpenCode repo](https://github.com/anomalyco/opencode)
- [Pi repo](https://github.com/badlogic/pi-mono)
- [Harness press release](https://www.harness.io/press-and-news/harness-acquires-augment-code)
- [AWS Q Developer end of support](https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/q-developer-ide-end-of-support.html)
- [Google Developers Blog: Gemini CLI → Antigravity CLI](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/)
- [Jules shutdown coverage](https://www.timesofai.com/news/google-jules-antigravity/)
- [Reuters via The Star: Factory $5B](https://www.thestar.com.my/tech/tech-news/2026/09/16/ai-coding-agent-startup-factory-triples-valuation-to-5-billion-in-latest-funding-round)
- [Claude Code overview](https://code.claude.com/docs/en/overview)
