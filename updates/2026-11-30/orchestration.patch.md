# Patch: orchestration.md
verified_against: 2026-11-30
searches_run: 14
verdict: NEEDS_HUMAN

**Why NEEDS_HUMAN:** There are two structural problems that a human should decide on. (1) Notes from an earlier patch were merged into the file as text. Line 40 is a paragraph of reviewer commentary ("…is wrong — it is current, just leaner… worth correcting") placed in the middle of the Spec-driven table, which breaks the table. Line 47 ends with "Only the headline number needs a nudge. GitHub is authoritative here.." Neither belongs in a reference file. (2) The "Worktree and session managers" category now overlaps heavily with first-party features. Background agents with agent view (`claude --bg`, `claude agents`) put each background session in its own git worktree under `.claude/worktrees/` by default. That is the exact problem the section says these tools solve. The category may need to be reframed as "check first-party first," as the Remote control section already is. Also, three tools listed as live (Crystal, Terragon, GSD) are dead or archived, and Omnara has changed what it is.

## Changed

### Subscription policy: events after 2026-04-04
- was: `[VERIFIED]` **2026-04-04: Anthropic blocked Pro/Max subscribers from using their subscriptions with most third-party agent frameworks.**
- now: `[VERIFIED]` the 2026-04-04 enforcement stands as history. Later events: on 2026-05-13 Anthropic announced a separate monthly Agent SDK credit to start 2026-06-15 (Pro $20 / Max 5x $100 / Max 20x $200). `[VENDOR]` Anthropic's help center now says that change was **paused** on 2026-06-15, and that "Agent SDK, `claude -p`, and third-party app usage still draw from subscription limits." `[VENDOR]` An update dated 2026-10-07 says Max, Ultra and Team plans include monthly API credits. Those credits apply when the Agent SDK or `claude -p` uses an API key from the linked Console org. The page gives no amounts. The page is dated 2026-10-30. It also names an "Ultra" plan tier, which other bundle files should check.
- source: https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan ; https://venturebeat.com/ai/anthropic-reinstates-openclaw-and-third-party-agent-usage-on-claude-subscriptions-with-a-catch/
- confidence: [VENDOR]

### Spec Kit stars
- was: **GitHub Spec Kit** … ~87k
- now: ~153k `[REPORTED]` (GitHub live count 153.0k)
- source: https://github.com/github/spec-kit
- confidence: [REPORTED]

### OpenSpec stars
- was: **OpenSpec** … ~39k
- now: ~76k `[REPORTED]` (GitHub live count 76.0k). The "+863% over six months" growth figure was not rechecked and should be dated or dropped.
- source: https://github.com/Fission-AI/OpenSpec
- confidence: [REPORTED]

### BMAD-METHOD stars
- was: **BMAD-METHOD** … ~44k
- now: ~56k `[REPORTED]` (GitHub live count 55.9k)
- source: https://github.com/bmad-code-org/BMAD-METHOD
- confidence: [REPORTED]

### Task Master: add absolute count
- was: **Task Master AI** … growth stalled, `[REPORTED]` ~+18%
- now: ~28.6k stars `[REPORTED]`. The license is still MIT + Commons Clause (confirmed on the repo).
- source: https://github.com/eyaltoledano/claude-task-master
- confidence: [REPORTED]

### Ruflo stars
- was: ~74k stars `[REPORTED]` (GitHub live count 74.2k). "Essentially unchanged" still holds; … GitHub is authoritative here..
- now: ~83k stars `[REPORTED]` (GitHub live count 82.7k). Remove the leftover editorial text.
- source: https://github.com/ruvnet/ruflo
- confidence: [REPORTED]

### Conductor platform (confirmed, no change)
- was: … macOS only.
- now: `[VENDOR]` still macOS only. The official docs say it is "not available for Windows or Linux yet" and offer a waitlist. One third-party comparison mentions a $50/mo Pro tier, which conflicts with "free". That claim is listed under Could not verify.
- source: https://www.conductor.build/docs/installation
- confidence: [VENDOR]

### Nimbalyst details
- was: **Nimbalyst** | cross-platform visual workspace + iOS app, MIT | active
- now: `[VENDOR]` MIT. Desktop builds for macOS 13+, Windows 10+ and Linux, plus an iOS companion app. The repo is active (~2.1k stars). It is the official successor to Crystal (see Status changes).
- source: https://github.com/Nimbalyst/nimbalyst
- confidence: [VENDOR]

### Happy Coder positioning
- was: **Happy Coder** | free, E2EE, native mobile |
- now: `[VENDOR]` the repo now describes itself as "Orchestrate Claude, Codex and Grok in one app. Open-source (MIT), reuses the subscriptions you already pay for." (~24.9k stars). Because it reuses subscriptions, it falls under the subscription-policy caveat.
- source: https://github.com/slopus/happy
- confidence: [VENDOR]

## Status changes

### Crystal: deprecated (dead tool listed as active)
- was: **Crystal** | open-source desktop | active | parallel sessions, each in its own worktree
- now: `[VERIFIED]` **Deprecated February 2026** and replaced by Nimbalyst from the same maker, Stravu. The README marks it deprecated. The final release was v0.3.5 (2026-02-26), and no further updates or security fixes will ship. Remove the row or mark it deprecated and point to Nimbalyst.
- source: https://raw.githubusercontent.com/stravu/crystal/main/README.md ; https://github.com/stravu/crystal
- confidence: [VERIFIED]

### Terragon: shut down (dead tool listed as live)
- was: **Terragon** | cloud VM | |
- now: `[VERIFIED]` **Shut down.** The repo notice dated 2026-01-16 calls the code "an open-source snapshot of Terragon at the time of shutdown," provided as-is with no maintenance. Remove the row.
- source: https://github.com/terragon-labs/terragon-oss
- confidence: [VERIFIED]

### GSD: repo archived, moved to GSD Core
- was: | **GSD** | deep execution orchestration | | |
- now: `[VERIFIED]` `gsd-build/get-shit-done` was **archived by its owner on 2026-06-26** and is read-only (~64.1k stars). Development moved to GSD Core at github.com/open-gsd/gsd-core, which I have not checked. Update the link, or mark the row archived.
- source: https://github.com/gsd-build/get-shit-done
- confidence: [VERIFIED]

### Omnara: pivoted
- was: **Omnara** | YC S25, voice via LiveKit, `[REPORTED]` ~$9–20/mo | relay sees your code — disqualifying for many enterprise contexts
- now: `[VENDOR]` the repo now calls Omnara "The open-source managed agent platform. A self-hostable alternative to Claude Managed Agents and OpenAI's Agents API." It is Apache-2.0 and self-hostable. Omnara Cloud has "no platform fee" and charges pay-as-you-go for its models and sandboxes. The ~$9–20/mo pricing is out of date. The relay caveat should be rechecked, since self-hosting may resolve it. It may no longer belong under "Remote control planes".
- source: https://github.com/omnara-ai/omnara
- confidence: [VENDOR]

### Agent OS: needs cleanup, not a status change
- was: line 40 (reviewer commentary inside the table, beginning "Agent OS shipped **v3** (repositioned Jan 2026)…")
- now: `[VENDOR]` the repo is active (~5.6k stars). It describes itself as a system for adding codebase standards to AI agents and shaping specs, and works with Claude Code, Cursor, Antigravity and others. The repo page does not mention "v3". Replace the paragraph with a normal table row. Line 25's "publicly downsized" `[REPORTED]` still stands.
- source: https://github.com/buildermethods/agent-os
- confidence: [VENDOR]

## New entries

### First-party background agents and agent view
- now: `[VERIFIED]` `claude --bg` / `/bg` and `claude agents` (agent view) run several Claude Code sessions in parallel under a supervisor process. By default, each background session is moved into its own git worktree under `.claude/worktrees/` before it edits files. Status: **research preview**.
- source: https://code.claude.com/docs/en/agent-view.md
- confidence: [VERIFIED]
- why: this is a first-party feature that solves exactly what the "Worktree and session managers" section is about. Without it, the file sends users to third-party tools first.

### First-party agent teams (experimental)
- now: `[VERIFIED]` Agent teams are a lead session plus teammate sessions with a shared task list and mailbox messaging. They are experimental and disabled by default (`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`). Limits: one team per session, no nested teams, no resume of in-process teammates. Anthropic's own docs say to try subagents or cross-session messaging first.
- source: https://code.claude.com/docs/en/agent-teams
- confidence: [VERIFIED]
- why: this is a first-party swarm feature, and the "Swarm orchestrators" section doesn't mention it. It is the obvious thing to compare Ruflo and ECC against.

### Subagent `isolation: worktree` and concurrency limits
- now: `[VERIFIED]` Subagents support `isolation: worktree` (a temporary git worktree branched from the default branch). The default is up to 20 concurrent subagents (`CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS`) and nesting up to 3 layers (`CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`). Subagent usage counts toward the same usage limits.
- source: https://code.claude.com/docs/en/sub-agents
- confidence: [VERIFIED]
- why: this comes from the file's only listed primary source, and it is the first-party fan-out option for "The prior question".

### Nimbalyst as the Crystal replacement
- now: see Status changes. Recommend Nimbalyst for users currently on Crystal.
- source: https://github.com/stravu/crystal
- confidence: [VERIFIED]
- why: the file currently recommends a deprecated tool to people who want a cross-platform GUI.

## Could not verify

- **Can third-party harnesses use a subscription today?** The Anthropic help center (2026-10-30) says "third-party app usage still draw[s] from subscription limits". Secondary coverage (digitalapplied.com, groundy.com) quotes a separate rule that third-party developers may not offer claude.ai login or subscription rate limits unless previously approved. I could not reconcile these from a primary source. Mark it `[DISPUTED]` and keep "verify before recommending".
- **Vibe Kanban current state.** BloopAI's 2026-04-10 shutdown is still consistent with what I found (vibekanban.com/blog/shutdown). A rival product's comparison page (agentsroom.dev) says that since v0.1.44 (2026-04-24) the "Project functionality has been retired", and that community release 0.1.45 shipped in September 2026. That is one competitor source, with no primary confirmation.
- **Ruflo SWE-bench `[DISPUTED]` claim.** The only page I found describing `simulate_benchmarks.py` is a single wiki (agentwiki.org). I did not re-fetch the original audit or the script in the repo. Keep the existing `[DISPUTED]` tag. I found nothing that supports 84.8%.
- **Ruflo rename date.** Sources disagree: January 2026 (trademark) versus v3.5.0 in February 2026. The line is tagged `[VERIFIED]`, but I found no primary source for the month. Suggest downgrading to `[REPORTED]` or removing the month.
- **Conductor pricing.** One comparison lists a $50/mo Pro tier. The official installation docs say nothing about pricing.
- **Sculptor (Imbue).** It seems to still exist (free beta, closed development), but the only changelog entry I found is v0.2.29 from November 2025, and I found no 2026 release activity. "active" is not confirmed.
- **Claude Squad.** The repo is public, not archived, with ~8.9k stars. I could not see the latest release date, so "active" is not confirmed.
- **SuperClaude.** I found no archive notice. The last update I could see was 2026-02-10 (third-party search snippet). Activity is unconfirmed.
- **Grass.** It is still listed on Product Hunt (Grass 2.0, Daytona-based VMs, bring-your-own key). I did not reach the official site.
- **CCGram / CCBot, Abralo, Superset, Emdash, VibeTree.** Not checked this run.
- **First-party Remote Control / Channels / Dispatch (line 73).** Not re-checked this run. It points to core-surfaces.md.
- **Instruction text in fetched content.** The docs pages at code.claude.com start with a note telling AI readers to fetch `llms.txt`. I ignored it. I saw no other instruction-like text.

## No longer relevant

- **Line 40 (Agent OS paragraph):** delete it. It is reviewer commentary about an older snapshot, not reference content, and it breaks the table. Replace it with a one-line row.
- **The "GitHub is authoritative here.." text at the end of line 47:** delete it. It is leftover editing text.
- **OpenSpec "+863% over six months":** delete it, or date it. It is a growth rate with no window, and the absolute count has roughly doubled since then.
