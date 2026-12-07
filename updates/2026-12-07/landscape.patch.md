# Patch: landscape.md
verified_against: 2026-12-07
searches_run: 16
verdict: CHANGED

## Changed
### Grok Build: OpenAI model access reversal
- was: Renamed Grok Build 2026-11-30 after SpaceX's acquisition closed 2026-08-14; IDE features, agent sessions and third-party models carry over. Background agents in cloud VMs, `[REPORTED]` up to 8 parallel jobs. Acquired Graphite. `[VOLATILE]` OpenAI is ending model access and has extended it past 2026-11-12 only temporarily.
- now: Renamed Grok Build 2026-11-30 after SpaceX's acquisition closed 2026-08-14; IDE features, agent sessions and third-party models carry over; from 2026-12-07 teams tag @Build instead of @Cursor in Slack and GitHub. Background agents in cloud VMs, `[REPORTED]` up to 8 parallel jobs. Acquired Graphite. `[VENDOR]` OpenAI reversed its planned cutoff on 2026-12-02: a new agreement with SpaceX keeps OpenAI models (GPT-6 family, including Astra) available in Grok Build.
- note: OpenAI's own announcement is on X (https://x.com/OpenAI/status/2128275305320399293), quoted in TNW: "We've reached a new agreement with SpaceX that keeps OpenAI models available in Grok Build". One older third-party guide (neurohive.io) says GPT models were missing from Grok Build's model list, but it predates the agreement. The @Build tagging change is from Engadget and 9to5Mac (2026-11-30). DevOps.com notes it's unclear whether @Cursor mentions will stop working. The "up to 8 parallel jobs" claim was not re-checked this run.
- source: https://thenextweb.com/news/openai-spacex-deal-grok-build-cursor
- confidence: [VENDOR]

## Status changes
none found

The existing status claims were re-checked and still hold:
- **Roo Code:** archived 2026-05-15, with Roomote as the successor.
- **Gemini CLI → Antigravity CLI:** still the case.
- **Continue:** v2.0 was final and the repo is read-only, per the GitHub README.
- **Jules:** read-only since 2026-11-11 and closing 2026-12-31.
- **Augment:** Harness bought select assets on 2026-10-08.
- **Factory:** raised $200M at a $5B valuation on 2026-09-15.
- **Codex CLI:** 0.171.0 (2026-11-20) made GPT-6.2 Sol the default catalog selection, per the official changelog.
- **Amazon Q Developer:** IDE plugins lose support 2027-04-30.
- **GitHub stars:** OpenCode has about 231.5k and Pi about 125.9k, both consistent with the file.

## New entries
### Meta Muse Code
- was: **Crush** (Charm), **Forge**, **Goose**, **Devin**, **Zed**, **Warp**, **Kiro** (AWS; replaces Amazon Q Developer, whose IDE plugins lose support 2027-04-30) | various | adjacent niches
- now: **Crush** (Charm), **Forge**, **Goose**, **Devin**, **Zed**, **Warp**, **Kiro** (AWS; replaces Amazon Q Developer, whose IDE plugins lose support 2027-04-30), **Muse Code** (Meta; terminal agent in beta on Muse Spark 1.2, macOS/Linux) | various | adjacent niches
- note: Why it belongs: it's a big-vendor terminal agent pitched directly against Claude Code and Codex CLI, which fits the file's "terminal became the battleground" point. One aggregator dates the beta to August 2026, so it may have existed but been missed at the last verification rather than being brand new. Meta's benchmark figures (Terminal-Bench 2.1: 82.9% vs 86.7% for Claude Code) are vendor-run with different agents per model, so they are left out.
- source: https://engadget.com/2231285/meta-introduces-muse-code-its-take-on-a-coding-agent
- confidence: [REPORTED]

## Could not verify
- **Aider status (not a tagged claim, but relevant to "Still the cleanest mental model"):** The GitHub releases page shows v0.86.0 (9 Aug, year not shown) as the latest release. rywalker.com calls the project maintenance-mode: no feature release since August 2025, with patch v0.86.2 in February 2026. A community fork, aider-ce (0.88.x), is more active. This is not contradicted enough to change the line. A human should decide whether to add a maintenance-mode caveat.
- **Antigravity CLI ranked #1 on Artificial Analysis Coding Agent Index v2.1** (with Gemini 4 Neon, launched 2026-11-18): this appeared only on one aggregator (beevr.ai). I did not confirm it at a primary source, so I did not add it.
- **Not re-checked this run:** Kilo Code `[VENDOR]` 5M+ users and Kilo Desktop GA (a search turned up no Kilo news after May 2026); Amp's desktop app from September 2026; Augment's `[VENDOR]` claim of #1 on SWE-Bench Pro. These are not contradicted, just unsearched. Carry them forward unchanged rather than converting them to [DISPUTED].
- No fetched page contained instructions aimed at the agent.

## No longer relevant
none
