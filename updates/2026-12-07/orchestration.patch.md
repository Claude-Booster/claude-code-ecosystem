# Patch: orchestration.md
verified_against: 2026-12-07
searches_run: 12
verdict: CHANGED

## Changed
none found

Spot checks of the star counts are still within the file's `~` figures: Spec Kit 154.2k, OpenSpec 76.6k, BMAD-METHOD 56.3k, Ruflo 83.0k. The primary source (https://code.claude.com/docs/en/sub-agents) does not contradict any claim in the file. The Agent SDK support article (https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan) still says Agent SDK, `claude -p` and third-party app usage "still draw from your subscription limits." Its latest dated update is still 2026-10-07 (monthly API credits for Max, Ultra and Team), so lines 88 and 92 hold as written. The Conductor entry already matches reporting of the 2026-11-04 Meta acquisition and the 2026-11-20 Cloud shutdown (https://theregister.com/ai-and-ml/2026/11/05/meta-brings-conductor-on-board-its-model-train/5307711).

## Status changes
none found

None of these showed an archive notice or shutdown report: Claude Squad (8.9k stars, latest commit reported 2026-11-13), Happy Coder (slopus/happy, 25.0k stars), Ruflo, Spec Kit, OpenSpec, BMAD-METHOD, Sculptor, Grass and Agent OS. Agent OS v3 (January 2026) is still its latest major version.

## New entries
none found

I searched for multi-agent and worktree orchestrators launched after 2026-10-12 and found none with a launch date in that window. The first-party features Agent view (beta, 2026-05-11) and agent teams (still experimental, behind `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`) both existed before the last verification, so they don't qualify as new. A reviewer may still want a first-party pointer in "Worktree and session managers" like the one in "Remote control planes": https://code.claude.com/docs/en/agent-teams, https://claude.com/changelog/claude-code-agent-view.

## Could not verify
- **November 2026 reports that third-party apps are billed to extra usage.** This may affect line 92: "When signed in with a subscription, third-party and headless usage (Agent SDK, `claude -p`) currently draws from the plan's regular usage limits; the separate programmatic credit announced for 2026-06-15 was paused".
  - **What I found:** a secondary blog (https://www.betterclaw.io/blog/hermes-agent-claude-chatgpt-subscription) reports user complaints from 2026-11-04 and 2026-11-23. Hermes agent requests made with a subscription login reportedly failed with HTTP 400 "Third-party apps now draw from your extra usage, not your plan limits" or "You're out of extra usage". On the same login, the official Claude Code CLI worked. The blog's source is GitHub issue hermes-official-plugins #296, which I couldn't find or open.
  - **Ruled out:** the only primary-looking match for the error text, https://github.com/anthropics/claude-code/issues/45048, is from 2026-04-08. It belongs to the April change, not a November one.
  - **Conflict:** Anthropic's support article still says this usage draws from subscription limits, and no Anthropic statement describes a November change. That leaves an official page against unconfirmed user reports, with no clear winner. If the reviewer merges this, line 92 should be marked `[DISPUTED]` pending a primary source. Searches used: "Anthropic Claude subscription third-party harness Agent SDK usage policy November 2026", "support.claude.com Agent SDK subscription third-party usage credits", "\"Third-party apps now draw from your extra usage\" Claude".
- **Ruflo version numbers don't line up.** Snyk lists npm `claude-flow` 3.69.0–3.72.2 published in November 2026 (https://security.snyk.io/package/npm/claude-flow). A July 2026 article cites v3.32.22. The file doesn't state a version, so this is informational only.
- None of the fetched pages contained instructions aimed at the agent.

## No longer relevant
none found
