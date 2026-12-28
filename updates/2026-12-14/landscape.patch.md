# Patch: landscape.md
verified_against: 2026-12-14
searches_run: 22
verdict: CHANGED

## Changed

### Grok Build: OpenAI model access resolved
- was: Renamed Grok Build 2026-11-30 after SpaceX's acquisition closed 2026-08-14; IDE features, agent sessions and third-party models carry over. Background agents in cloud VMs, `[REPORTED]` up to 8 parallel jobs. Acquired Graphite. `[VOLATILE]` OpenAI is ending model access and has extended it past 2026-11-12 only temporarily.
- now: Renamed Grok Build 2026-11-30 after SpaceX's acquisition closed 2026-08-14; IDE features, agent sessions and third-party models carry over. Background agents in cloud VMs, `[REPORTED]` up to 8 parallel jobs. Acquired Graphite and Continue. `[VENDOR]` OpenAI reversed its planned cutoff in a 2026-12-02 agreement with SpaceX; OpenAI models (GPT-6.2 Astra and Sol) stay available, `[REPORTED]` on eligible paid plans only (Free and Plus get built-in models only).
- note: OpenAI announced this on X. The plan restrictions come from secondary coverage only. Slack/Teams mentions changed to @Build on 2026-12-07 (https://cursor.com/changelog/multiplayer-slack). I left the "up to 8 parallel jobs" claim unchanged; see Could not verify.
- source: https://x.com/OpenAI/status/2128275305320399293 ; https://winbuzzer.com/2026/12/03/openai-deal-keeps-gpt-models-in-spacex-coding-app-xcxwbn/ ; https://www.continue.dev/
- confidence: [VENDOR]

### Continue: acquired by Cursor
- was: unmaintained; repo is read-only, no further fixes
- now: acquired by Cursor (now Grok Build); final 2.0.0 release, repo is read-only and unmaintained, no further fixes
- note: The acquisition happened around June 2026, so it predates the last verification and was missed then. The repo is read-only but not formally archived.
- source: https://www.continue.dev/ ; https://github.com/continuedev/continue
- confidence: [VERIFIED]

### Roo Code: the README's named alternatives aren't Kilo
- was: successor is Roomote; migration target is Kilo Code
- now: former team now builds Roomote; the archived README points to ZooCode (community fork) and Cline, while Kilo Code runs its own Roo migration program
- note: The Roo README doesn't mention Kilo or Roomote. "Migration target is Kilo Code" comes from Kilo's own marketing. The Roomote claim comes from Kilo's page and third-party coverage.
- source: https://github.com/RooCodeInc/Roo-Code ; https://kilo.ai/roo-migration
- confidence: [VERIFIED]

### Consolidation paragraph
- was: **Consolidation and capital.** Factory at $5B, SpaceX buying Cursor (now Grok Build), Harness taking Augment's assets, Cursor absorbing Graphite, Google closing Jules, Continue going unmaintained, Bloop shutting down, Roo archiving. The long tail is thinning.
- now: **Consolidation and capital.** Factory at $5B, SpaceX buying Cursor (now Grok Build), Harness taking Augment's assets, Cursor absorbing Graphite and Continue, Google closing Jules, Bloop shutting down, Roo archiving. The long tail is thinning.
- source: https://www.continue.dev/
- confidence: [VERIFIED]

### Amp: Windows app and BYO-compute pricing
- was: Semantic code graph, cross-repo reasoning. Shipped a desktop app Sept 2026.
- now: Semantic code graph, cross-repo reasoning. Shipped a desktop app Sept 2026 (macOS), Windows 2026-11-17. `[VENDOR]` Free when you bring your own compute and model subscriptions/keys (since 2026-09-13).
- source: https://ampcode.com/chronicle
- confidence: [VENDOR]

## Status changes
none found

## New entries
none found

## Could not verify
- **Grok Build "up to 8 parallel jobs" `[REPORTED]`:** I couldn't confirm this figure. xAI's Workflows post (2026-07-23, https://grok.com/news/workflows) gives 128 agents per run by default and up to 1,024 for large jobs. That post describes the pre-merge Grok Build terminal tool, not Cursor's cloud background agents. Third-party posts tie an 8-agent figure to a SuperGrok Heavy dashboard. Now that the two products have merged, nothing I found gives an authoritative parallelism limit for cloud agents. Candidate for `[DISPUTED]`.
- **"The fork tree resolved … with Kilo as the live branch":** The archived Roo README names ZooCode (a community fork) and Cline as alternatives, not Kilo (https://github.com/RooCodeInc/Roo-Code). "Kilo as the resolution point" is reasonable as an editorial call, but no primary source supports it. Candidate for `[DISPUTED]` on that 2026 shifts line and on the Kilo `[REPORTED]` tag.
- **Codex CLI default:** The 0.171.0 release notes confirm "Sol as the default catalog selection", released 20 Nov (https://github.com/openai/codex/releases/tag/rust-v0.171.0). One third-party guide says 0.169.1 introduced it. The primary source supports the file, so no change.
- **Gemini CLI "paid API keys only":** Google's post names only paid Gemini API keys as continuing to work. Third-party blogs say a free Flash-only API-key tier still works, but they disagree on the quotas (250/day vs others). No change made. A human may want to confirm.
- **Augment "still sold for now":** Neither augmentcode.com nor the 2026-10-08 Augment post mentions end-of-sale or migration. The homepage now leads with Cosmos, and the X account is now "Augment Code by Harness". There's no contradiction, but also no positive confirmation.
- **Aider:** The last tagged release is v0.86.2 (2026-02-11), per PyPI and secondary guides. The project isn't archived, but it has had no tagged release in about 10 months. It's presented as live, which is still accurate.
- **Bookkeeping anomaly:** The frontmatter says `last_verified: 2026-10-12`, but the body already has claims dated 2026-11-11, 2026-11-20, 2026-11-30 and 2026-12-01. The file was evidently partly edited after verification without bumping the date. A human should reconcile this.
- **Scope question:** GitHub Copilot CLI (v1.0.110 in Nov 2026) and Qwen Code are active terminal agents and are absent from the file. Both existed before 2026-10-12, so neither meets the "new since last verification" bar.
- **Prompt injection:** None found in fetched content.

## No longer relevant
- **Jules in "Google Antigravity / Jules":** It closes 2026-12-31 (confirmed by https://jules.google/docs/changelog/). After that date, cut the row to Antigravity only and keep Jules only in the consolidation paragraph.
