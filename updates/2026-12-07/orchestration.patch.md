# Patch: orchestration.md
verified_against: 2026-12-07
searches_run: 11
verdict: CHANGED

## Changed
none found

## Status changes
none found

## New entries
none found

## Could not verify

### Ruflo rename date
- was: **Ruflo** — formerly **Claude Flow**, by Reuven Cohen (rUv). `[VERIFIED]` Renamed January 2026 to avoid Anthropic trademark conflict. SPARC methodology, hive-mind topology, rewritten toward Rust/WASM. ~83k stars `[REPORTED]`.
- note: Sources disagree on when the project was renamed. Most secondary sources say it happened with the v3.5.0 stable release on 2026-02-27, when the repo moved from ruvnet/claude-flow to ruvnet/ruflo. One guide (pasqualepillitteri.it) says January 2026. The maintainer has never stated the trademark reason, and both the date and the reason come only from secondary sources. The repo README says only "Claude Flow is now Ruflo." So the `[VERIFIED]` tag on this sentence has no primary source behind it, and on merge it should become `[DISPUTED]` with both dates (January 2026 vs 2026-02-27). The ~83k star count is still accurate (83.0k on github.com/ruvnet/ruflo). The npm packages still ship as `claude-flow` / `@claude-flow/cli`.
- searched: "Ruflo renamed from Claude Flow date trademark", "Ruflo claude-flow December 2026"; fetched https://github.com/ruvnet/ruflo
- sources: https://instagit.com/ruvnet/ruflo/rufflo-release-history/, https://pasqualepillitteri.it/en/news/774/claude-flow-ruflo-multi-agent-orchestration-guide, https://rywalker.com/research/claude-flow

### Terragon shutdown (no new information)
- note: A search for the Terragon shutdown returned only unrelated results. The file already lists Terragon as shut down and says not to recommend it, so this is low risk. Nothing contradicts it, but this run did not re-confirm it either.

No fetched page contained instructions aimed at this task.

## No longer relevant
none found

---

These claims checked out against current sources, so they need no change:
- **Primary source (sub-agents docs):** it still covers the built-in Plan subagent for plan mode, `isolation: worktree` and agent teams. It does not contradict the "prior question" section.
- **Star counts:**

  | Repo | File says | Now | Status |
  |---|---|---|---|
  | Spec Kit | ~153k | 154.2k | not archived |
  | OpenSpec | ~76k | 76.6k | not archived |
  | BMAD | ~56k | 56.3k | not archived |
  | GSD | ~12.1k | 12.1k | MIT |

  Task Master is still MIT + Commons Clause.
- **Conductor:** Meta acquired it on 2026-11-04, and Conductor Cloud shut down on 2026-11-20. The local app gets fixes until early 2027.
- **Crystal:** deprecated in February 2026 and replaced by Nimbalyst.
- **Nimbalyst:** MIT, runs on macOS, Windows and Linux, and has an iOS app.
- **Sculptor:** MIT and active.
- **Vibe Kanban:** Bloop shut down on 2026-04-10, and the project is community-maintained since then.
- **Happy:** MIT and active.
- **Omnara:** the changelog runs to 2026-11-04 with no remote-control or mobile feature.
- **Claude Squad:** not archived.
- **Subscription policy:** the support article (dated 2026-10-30) still says SDK, `claude -p` and third-party app use draw from subscription limits. The amounts and conditions for the Max, Ultra and Team API credits match the file.

Sources:
- [code.claude.com sub-agents](https://code.claude.com/docs/en/sub-agents)
- [ruvnet/ruflo](https://github.com/ruvnet/ruflo)
- [Ruflo release history](https://instagit.com/ruvnet/ruflo/rufflo-release-history/)
- [Pillitteri Ruflo guide](https://pasqualepillitteri.it/en/news/774/claude-flow-ruflo-multi-agent-orchestration-guide)
- [rywalker claude-flow](https://rywalker.com/research/claude-flow)
- [github/spec-kit](https://github.com/github/spec-kit)
- [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec)
- [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD)
- [claude-task-master](https://github.com/eyaltoledano/claude-task-master)
- [open-gsd/gsd-core](https://github.com/open-gsd/gsd-core)
- [The Register: Meta/Conductor](https://theregister.com/ai-and-ml/2026/11/05/meta-brings-conductor-on-board-its-model-train/5307711)
- [stravu/crystal](https://github.com/stravu/crystal)
- [Nimbalyst](https://github.com/Nimbalyst/nimbalyst)
- [imbue-ai/sculptor](https://github.com/imbue-ai/sculptor)
- [BloopAI/vibe-kanban](https://github.com/BloopAI/vibe-kanban)
- [Vibe Kanban shutdown post](https://vibekanban.com/blog/shutdown)
- [slopus/happy](https://github.com/slopus/happy)
- [Omnara changelog](https://docs.omnara.com/changelog)
- [Agent SDK support article](https://support.claude.com/en/articles/15036540)
- [Monthly API credits article](https://support.claude.com/en/articles/17154008-monthly-api-credits-for-max-ultra-and-team-plans)
- [Claude changelog 2026-10-07](https://claude.com/changelog/monthly-api-credits-max-team)
