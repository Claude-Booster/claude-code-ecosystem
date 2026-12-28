# Patch: landscape.md
verified_against: 2026-12-07
searches_run: 16
verdict: CHANGED

## Changed

### OpenAI reversed its Grok Build model cutoff
- was: Renamed Grok Build 2026-11-30 after SpaceX's acquisition closed 2026-08-14; IDE features, agent sessions and third-party models carry over. Background agents in cloud VMs, `[REPORTED]` up to 8 parallel jobs. Acquired Graphite. `[VOLATILE]` OpenAI is ending model access and has extended it past 2026-11-12 only temporarily.
- now: Renamed Grok Build 2026-11-30 after SpaceX's acquisition closed 2026-08-14; IDE features, agent sessions and third-party models carry over. Background agents in cloud VMs, `[REPORTED]` up to 8 parallel jobs. Acquired Graphite. `[REPORTED]` OpenAI dropped its planned 2026-11-12 cutoff on 2026-12-02 under a new SpaceX agreement, so the GPT-6 family (including 6.2 Astra and Sol) stays available in Grok Build; terms were not disclosed. `[VOLATILE]`
- note: Many outlets report the same core facts: YourStory, Forklog, Digital Today, 247wallst, American Bazaar and Quartz. They all trace back to OpenAI's own post on X, which I could not fetch directly. That is why this is tagged [REPORTED] and not [VERIFIED]. One claim is that non-Grok models now cost extra credits in Grok Build. It comes from a single New Stack headline and is listed under Could not verify.
- source: https://yourstory.com/ai-story/openai-reverses-plan-to-cut-off-grok-builds-access-to-its-models
- confidence: [REPORTED]

### Amp desktop now also on Windows
- was: Semantic code graph, cross-repo reasoning. Shipped a desktop app Sept 2026.
- now: Semantic code graph, cross-repo reasoning. Desktop app on macOS, and on Windows since 2026-11-17; Android app since 2026-10-27.
- note: Source is Amp's own Chronicle. The Mac app already existed in September; the 2026-09-24 entry is "The Mac App Is Your Runner." Other Chronicle items since last verification: Spaces (11-06), Boxes (11-10), the Dial replaced by a per-thread model selector (11-12), and a Threads HTTP API (12-02).
- source: https://ampcode.com/chronicle
- confidence: [VENDOR]

## Status changes
none found

These were checked and still hold: Roo Code archived 2026-05-15 with Roomote as successor; Gemini CLI consumer access retired 2026-06-18, enterprise and paid API keys only; Jules read-only and closing 2026-12-31; Cursor renamed Grok Build 2026-11-30; Harness bought Augment's assets on 2026-10-08; Amazon Q Developer IDE plugins lose support 2027-04-30; Factory's $200M at $5B on 2026-09-15. Star counts match the file: OpenCode about 231.5k and Pi about 125.9k on GitHub today. The Codex 0.171.0 release notes (20 Nov) say "Sol as the default catalog selection," which supports the existing [VERIFIED] claim.

## New entries

### Grok Build terminal companion
- was: (absent)
- now: The existing Grok Build terminal tool is now Grok Build's CLI companion. It runs Cursor's agent harness and supports Anthropic, Google and open models.
- note: This could be added to the Grok Build row or its own row. It came with the 2026-11-30 rename. The `@Cursor` mention changes to `@Build` from 2026-12-07.
- source: https://9to5mac.com/2026/11/30/spacex-gives-cursor-a-new-name-and-faster-interface/
- confidence: [REPORTED]
- argument: The file's own thesis is that "the terminal became the battleground." A Cursor-derived CLI that can run Claude models competes directly with Claude Code and belongs in the field table.

## Could not verify

- **Grok Build pricing for non-Grok models:** The New Stack headline says "Grok Build subscribers will pay extra for GPT models." The article body was not retrievable, and no other source confirms it, so it is left out of Changed.
- **Antigravity CLI with "Gemini 4 Neon" (reported 2026-11-18):** Only aggregator and comparison blogs report it, including a claimed score of 59 on an "Artificial Analysis Coding Agent Index v2.1." I found no Google primary source. Another blog names a "Gemini 4 Hydrogen" free tier that I could not corroborate either. The file's Gemini/Antigravity entries are unchanged until Google's own docs confirm a new model.
- **Jules read-only date:** Most sources say read-only from 2026-11-11, matching the file. One outlet says sessions had to finish by 11-11 and read-only began 11-12. The difference is minor and the majority matches the file.
- **Codex default version:** One guide says Sol has been the default since v0.169.1. The 0.171.0 release notes support the file's claim, so no change.
- **Aider maintenance status:** Secondary sources (a November 2026 guide and dev.to reviews) say Aider is in maintenance mode. The last feature release was v0.86.0 (Aug 2025) and the latest tag is v0.86.2 (2026-02-11). It is not archived, so presenting it as live is not wrong. "Still the cleanest mental model" is fine as opinion, but a reviewer may want to add "maintenance mode." I did not check the GitHub releases page directly.
- **Grok Build "up to 8 parallel jobs" and Augment's "#1 on SWE-Bench Pro":** No new information found either way; tags left as they are.
- **Frontmatter mismatch:** The file says "Snapshot 2026-10-12" and `last_verified: 2026-10-12`, but it already contains facts dated after that (2026-11-11, 11-20, 11-30, 12-01). On merge, `last_verified` and the snapshot line should be updated to 2026-12-07.
- No fetched page contained instructions aimed at the agent.

## No longer relevant
none
