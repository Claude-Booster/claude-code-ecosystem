# Patch: orchestration.md
verified_against: 2026-12-14
searches_run: 9
verdict: CHANGED

## Changed
### Spec Kit star count
- was: ~153k
- now: ~155k
- note: The repo page showed 155.5k stars on 2026-12-14. It is not archived and still active.
- source: https://github.com/github/spec-kit
- confidence: [REPORTED]

### Ruflo star count
- was: **Ruflo** — formerly **Claude Flow**, by Reuven Cohen (rUv). `[VERIFIED]` Renamed January 2026 to avoid Anthropic trademark conflict. SPARC methodology, hive-mind topology, rewritten toward Rust/WASM. ~84k stars `[REPORTED]`.
- now: **Ruflo** — formerly **Claude Flow**, by Reuven Cohen (rUv). `[VERIFIED]` Renamed January 2026 to avoid Anthropic trademark conflict. SPARC methodology, hive-mind topology, rewritten toward Rust/WASM. ~84k stars `[REPORTED]`.
- note: Correction to the was line: the file currently reads "~83k stars". The repo page shows 84.3k stars and is not archived. The README no longer mentions SWE-bench. That does not change the [DISPUTED] paragraph, which is about past claims. One secondary source dates the repo rename to the v3.5 release on 2026-02-27, not January. That is not confirmed by a primary source, so the rename date is left as it is.
- source: https://github.com/ruvnet/ruflo
- confidence: [REPORTED]

### ECC supported tools
- was: **ECC / Everything Claude Code** — agent-harness optimization system spanning skills, instincts, memory, and security across Claude Code, Codex, and Cursor.
- now: **ECC / Everything Claude Code** (`affaan-m/ECC`) — agent-harness optimization system spanning skills, instincts, memory, and security; Claude Code is the stable primary target, with Codex supported natively and Cursor, OpenCode and Copilot CLI in beta.
- note: The repo page now shows the name affaan-m/ECC and gives a per-tool support matrix. The latest release on the page is 2.2.3, dated 2026-10-01. The page also warns that third-party re-uploads may contain malware.
- source: https://github.com/affaan-m/everything-claude-code
- confidence: [VERIFIED]

### Happy Coder direction
- was: free, E2EE, native mobile
- now: free, E2EE, native mobile; the README now points multi-model and team use to a separate desktop app ("Happy Harness")
- note: The official README says the original CLI is being superseded by the desktop app (slopus/happy-desktop). One secondary source (codepick.dev) says the product was renamed "Happy" and that the CLI is in maintenance mode. I could not confirm that from a primary source, so the rename is not applied.
- source: https://github.com/slopus/happy
- confidence: [VERIFIED]

## Status changes
none found

Checked and still accurate: the Conductor/Meta entry (TechCrunch 2026-11-04 matches the file). SuperClaude v4.3.1, GSD (~12.2k, MIT, not archived), OpenSpec (~77k), BMAD (~56.6k), Task Master (MIT + Commons Clause), Claude Squad, Nimbalyst (MIT, cross-platform plus iOS) and Sculptor (MIT, active "research preview") all match. Omnara's pricing and its lack of a Claude Code remote still match omnara.com, and the newest changelog entry is dated 2026-12-05.

## New entries
none found that clear the bar. See Could not verify for one candidate.

## Could not verify
- **Parallel Code (new entry candidate):** One search result (emergent.sh) says Parallel Code launched on 2026-11-21. It runs Claude Code, Codex and Copilot CLIs side by side in parallel worktrees. I found no second source and no vendor release note confirming the date or features, so it is not proposed as an entry.
- **Vibe Kanban "community-maintained since":** The BloopAI README now opens with "Vibe Kanban is sunsetting" and links to the shutdown post. That post (announced 2026-04-10) says the project will carry on as an open-source, community-maintained, fully local edition with a roadmap to come. I found no evidence that the community roadmap or any community releases exist. The shutdown fact holds, but "community-maintained" is not confirmed.
- **Subscription policy paragraph:** Search results still show conflicting versions of Anthropic support article 15036540. Some say the change was paused and usage draws from subscription limits. Others describe a separate monthly Agent SDK credit. VentureBeat's "reinstates OpenClaw… with a catch" piece describes the May credit plan, not anything newer. I found nothing dated after 2026-10-12 that settles it, so the existing [DISPUTED] tag still fits. I could not load the live support article directly.
- **Agent OS star count / downsizing:** Star counts in secondary sources conflict (~1.6k vs ~4.7k). The file gives no count, so nothing changes. I found no new primary source for the "publicly downsized" [REPORTED] claim, and nothing contradicts it.
- No fetched page contained instructions aimed at the agent.

## No longer relevant
none

Sources: [sub-agents docs](https://code.claude.com/docs/en/sub-agents), [Spec Kit](https://github.com/github/spec-kit), [OpenSpec](https://github.com/Fission-AI/OpenSpec), [BMAD](https://github.com/bmad-code-org/BMAD-METHOD), [Ruflo](https://github.com/ruvnet/ruflo), [Claude Squad](https://github.com/smtg-ai/claude-squad), [Vibe Kanban](https://github.com/BloopAI/vibe-kanban), [Vibe Kanban shutdown](https://vibekanban.com/blog/shutdown), [Happy](https://github.com/slopus/happy), [Nimbalyst](https://github.com/Nimbalyst/nimbalyst), [Sculptor](https://github.com/imbue-ai/sculptor), [GSD](https://github.com/open-gsd/gsd-core), [SuperClaude](https://github.com/SuperClaude-Org/SuperClaude_Framework), [Task Master](https://github.com/eyaltoledano/claude-task-master), [ECC](https://github.com/affaan-m/everything-claude-code), [Omnara changelog](https://docs.omnara.com/changelog), [Omnara](https://www.omnara.com), [TechCrunch – Meta acquires Conductor](https://techcrunch.com/2026/11/04/meta-acquires-ai-coding-startup-conductor/), [Parallel Code report](https://emergent.sh/news/parallel-code-launches-multi-agent-cli-claude), [codepick – Happy](https://codepick.dev/en/tool/happy/), [VentureBeat](https://venturebeat.com/technology/anthropic-reinstates-openclaw-and-third-party-agent-usage-on-claude-subscriptions-with-a-catch), [Anthropic support 15036540](https://support.claude.com/en/articles/15036540)
