# Patch: orchestration.md
verified_against: 2026-12-14
searches_run: 14
verdict: CHANGED

## Changed
none found

## Status changes
none found

## New entries
### First-party agent view for parallel background sessions
- was: Recommend the lightest option that fits: Claude Squad if they live in the terminal, Nimbalyst if they want a GUI on any platform.
- now: `[VERIFIED]` **Check first-party first.** Claude Code's agent view (`claude agents`, research preview) lists and dispatches background sessions, and each one moves into its own git worktree under `.claude/worktrees/` before it edits files. If that doesn't fit, recommend the lightest option: Claude Squad if they live in the terminal, Nimbalyst if they want a GUI on any platform.
- note: Why it belongs: the file already tells readers to check first-party options before recommending remote-control tools, but the worktree section only lists third-party managers, and Claude Code now ships one. `core-surfaces.md` covers subagents, Agent Teams and dynamic workflows but doesn't mention agent view. I couldn't tell from the docs when agent view shipped, so it may be older than 2026-10-12. Either way, the file doesn't mention it.
- source: https://code.claude.com/docs/en/agent-view.md
- confidence: [VERIFIED]

## Could not verify
- **Happy Coder (rename and maintenance status):** The current `slopus/happy` README (MIT, about 25.1k stars, not archived) tells CLI users to "move to the desktop app and Happy Harness" for multi-model sessions and teams. It still describes an end-to-end encrypted mobile app for iOS, Android and web, so the row's "free, E2EE, native mobile" still holds. Only codepick.dev, a secondary directory that says it didn't test anything, reports that the product is now called "Happy" and that the original CLI is in maintenance mode. The README doesn't say "maintenance mode." Before renaming the row or adding a caveat, someone should check https://github.com/slopus/happy and the `slopus/happy-desktop` repo.
- **Vibe Kanban (community maintenance):** The repo README now has a "Vibe Kanban is sunsetting" banner that links to https://vibekanban.com/blog/shutdown. That post is dated 2026-04-10 and says the project "will live on, open source and community maintained." It matches the current row, but I couldn't confirm that anyone has actually maintained it since. The GitHub API returned 403, and the repo page didn't show commit dates.
- **Claude Squad (still "active"):** The repo isn't archived and has about 9.0k stars. One secondary page (innfactory.ai) reports only one commit between 2026-08-20 and 2026-11-22. I couldn't confirm a last-commit date because the GitHub API returned 403. Development may have slowed, so the "active" status is weakly supported.
- **Ruflo SWE-bench `[DISPUTED]` paragraph:** I didn't find a rebuttal and didn't find 84.8% on any official leaderboard. The only source describing `simulate_benchmarks.py` was agentwiki.org, which is a single source of uncertain quality. The tag should stay `[DISPUTED]`.
- **Agent OS "publicly downsized" `[REPORTED]`:** I found nothing new. Agent OS v3 (January 2026) is still the current version, and Brian Casel's 2026 outlook still calls it an important free, open-source project.
- **Possible new worktree managers:** Parallel Code, Orca, Pane and Worktrunk came up in search. Parallel Code's "launched 2026-11-21" claim comes from a low-quality news site and conflicts with a July 2026 listing. Orca's v1.4.257 date of 2026-11-12 came only through a directory site. None has a primary source I could check, so none clears the bar yet. They could go in the existing catch-all row once checked.
- **Star counts (no change proposed):** Current figures: Spec Kit 155.5k, OpenSpec 77.0k, BMAD 56.6k, Ruflo 84.3k. All are close to the "~" values in the file.
- **Holds up as written:** Conductor's acquisition by Meta (2026-11-04) and the Cloud shutdown on 2026-11-20 are confirmed. Reports differ on whether there was a read-only step on 2026-11-13. The support article dated 2026-10-30 confirms that third-party, Agent SDK and `claude -p` usage still draws from subscription limits, and that the 2026-10-07 monthly API credits apply only with an API key from a linked Console organization. Omnara's relaunch details match. Sculptor (MIT, active "research preview"), Nimbalyst (MIT, desktop plus iOS), Task Master (MIT + Commons Clause) and ECC are all live.
- No fetched page contained instructions aimed at this task.

## No longer relevant
none found

Sources:
- [Claude Code docs: sub-agents](https://code.claude.com/docs/en/sub-agents)
- [Claude Code docs: agent view](https://code.claude.com/docs/en/agent-view.md)
- [Claude Code docs: agent teams](https://code.claude.com/docs/en/agent-teams.md)
- [Support: using the Agent SDK with your Claude plan](https://support.claude.com/en/articles/15036540-use-the-agent-sdk-with-your-claude-plan)
- [Claude changelog: monthly API credits for Max and Team](https://claude.com/changelog/monthly-api-credits-max-team)
- [The Register: Meta brings Conductor on board](https://theregister.com/ai-and-ml/2026/11/05/meta-brings-conductor-on-board-its-model-train/5307711)
- [Vibe Kanban shutdown post](https://vibekanban.com/blog/shutdown)
- [Vibe Kanban repo](https://github.com/BloopAI/vibe-kanban)
- [Happy README](https://raw.githubusercontent.com/slopus/happy/HEAD/README.md)
- [codepick.dev: Happy](https://codepick.dev/en/tool/happy/)
- [Claude Squad repo](https://github.com/smtg-ai/claude-squad)
- [innfactory.ai: Claude Squad](https://innfactory.ai/en/ai-harness/claude-squad/)
- [Sculptor repo](https://github.com/imbue-ai/sculptor)
- [Nimbalyst](https://nimbalyst.com)
- [Omnara](https://www.omnara.com)
- [Spec Kit repo](https://github.com/github/spec-kit)
- [OpenSpec repo](https://github.com/Fission-AI/OpenSpec)
- [BMAD-METHOD repo](https://github.com/bmad-code-org/BMAD-METHOD)
- [Ruflo repo](https://github.com/ruvnet/ruflo)
- [Task Master repo](https://github.com/eyaltoledano/claude-task-master)
- [Everything Claude Code repo](https://github.com/affaan-m/everything-claude-code)
- [agentwiki: simulate_benchmarks.py](https://agentwiki.org/simulate_benchmarks_py)
- [Brian Casel: 2026 Outlook](https://briancasel.com/2026-outlook)
- [everydev.ai: Parallel Code](https://www.everydev.ai/tools/parallel-code)
- [ithub.directory: Orca](https://www.ithub.directory/ai-coding-assistants/orca)
- [Grass blog: mobile app for Claude Code](https://codeongrass.com/blog/is-there-a-mobile-app-for-claude-code/)
