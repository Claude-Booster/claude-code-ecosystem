# Patch: landscape.md
verified_against: 2026-12-02
searches_run: 15
verdict: CHANGED

## Changed
none found

## Status changes
none found

## New entries
### Meta acquires Conductor (consolidation example)
- was: **Consolidation and capital.** Factory at $5B, SpaceX buying Cursor (now Grok Build), Harness taking Augment's assets, Cursor absorbing Graphite, Google closing Jules, Continue going unmaintained, Bloop shutting down, Roo archiving. The long tail is thinning.
- now: **Consolidation and capital.** Factory at $5B, SpaceX buying Cursor (now Grok Build), Harness taking Augment's assets, Cursor absorbing Graphite, Meta buying Conductor (cloud service closed 2026-11-20), Google closing Jules, Continue going unmaintained, Bloop shutting down, Roo archiving. The long tail is thinning.
- note: Why it belongs: Meta announced the deal on 2026-11-04. Conductor ran Claude Code, Codex, Cursor and OpenCode agents in parallel, so it was a multi-agent tool next to Claude Code, and its acquisition followed by a shutdown fits this paragraph's argument. TechCrunch says the cloud service shut down on 2026-11-20 and core features keep working until "early next year", with no exact date. If `orchestration.md` lists Conductor as a live tool, that file needs its own status fix.
- source: https://techcrunch.com/2026/11/04/meta-acquires-ai-coding-startup-conductor/
- confidence: [REPORTED]

## Could not verify
- **Codex CLI default model version:** Third-party blogs disagree on which release made GPT-6.2 Sol the default. Some say 0.169.1 (2026-11-17), others 0.171.0. OpenAI's changelog at https://learn.chatgpt.com/docs/changelog (redirected from developers.openai.com/codex/changelog) settles it: 0.171.0, 2026-11-20. That matches the file, so there is no change. The latest stable release is 0.173.0 (2026-12-02).
- **Grok Build and OpenAI models:** Secondary sources disagree on whether GPT models still show up in Grok Build's model list. They all agree that the 2026-11-12 cutoff was extended temporarily with no new end date, which is what the file already says. I found no primary SpaceX or OpenAI statement on the current model list, so the `[VOLATILE]` tag is still right.
- **Factory $200M at $5B:** Only secondary coverage confirms this (Dealroom, investor-news sites, dated 2026-09-15/17). The factory.ai news page I found covers the April Series C. Nothing contradicts it, but a reviewer may want to check that a primary source supports the `[VERIFIED]` tag.
- No fetched page contained instructions aimed at the agent.

## No longer relevant
none found

Sources:
- [Claude Code overview](https://code.claude.com/docs/en/overview)
- [Grok: Cursor is now Grok Build](https://grok.com/news/cursor-is-now-grok-build)
- [Engadget: Cursor officially Grok-ified](https://www.engadget.com/2331630/cursor-has-been-officially-grok-ified/)
- [OpenAI Codex changelog](https://learn.chatgpt.com/docs/changelog)
- [openai/codex releases](https://github.com/openai/codex/releases)
- [TechCrunch: Meta acquires Conductor](https://techcrunch.com/2026/11/04/meta-acquires-ai-coding-startup-conductor/)
- [Harness press release on Augment](https://www.harness.io/press-and-news/harness-acquires-augment-code)
- [Google: Gemini CLI to Antigravity CLI](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/)
- [AWS: Amazon Q Developer end of support](https://aws.amazon.com/blogs/devops/amazon-q-developer-end-of-support-announcement/)
- [OpenCode repo](https://github.com/anomalyco/opencode)
- [Pi repo](https://github.com/badlogic/pi-mono)
- [Continue repo](https://github.com/continuedev/continue)
- [Kilo: Roo Code shutdown](https://kilo.ai/compare/roo-code-shutdown-roomote)
- [Dealroom: Factory $200M at $5B](https://dealroom.co/news/151015-factory-raises-200m-at-5b-valuation-to-build-autonomous-coding-agents/)
