# Patch: orchestration.md
verified_against: 2026-12-07
searches_run: 15
verdict: CHANGED

## Changed
### Ruflo rename date and reason
- was: **Ruflo** — formerly **Claude Flow**, by Reuven Cohen (rUv). `[VERIFIED]` Renamed January 2026 to avoid Anthropic trademark conflict. SPARC methodology, hive-mind topology, rewritten toward Rust/WASM. ~83k stars `[REPORTED]`.
- now: **Ruflo** — formerly **Claude Flow**, by Reuven Cohen (rUv). `[DISPUTED]` Renamed in early 2026: some guides say January 2026, while the changelog's first Ruflo-branded release is v3.5.0 (2026-02-27). The trademark motive is only reported; the README gives no reason beyond the name's origin. The npm package and CLI still use the `claude-flow` name. SPARC methodology, hive-mind topology, rewritten toward Rust/WASM. ~83k stars `[REPORTED]`.
- note: The GitHub README says "Claude Flow is now Ruflo" but gives no date and no trademark reason. CHANGELOG.md has "[3.5.0] - 2026-02-27 … Ruflo v3.5 — First Major Stable Release", and secondary sources put the rebrand at that release. One guide says January 2026 and gives the trademark reason. I found no primary source for the trademark claim, so the old `[VERIFIED]` tag can't stand. Star count is unchanged at 83.0k on GitHub. The latest changelog version is 3.71.0 (2026-11-01). The repo is not archived.
- source: https://raw.githubusercontent.com/ruvnet/ruflo/main/CHANGELOG.md , https://github.com/ruvnet/ruflo , https://rywalker.com/research/claude-flow
- confidence: [DISPUTED]

### Vibe Kanban: last release and project pages now export-only
- was: Flag the maintenance status if recommending
- now: Flag the maintenance status if recommending. The last release listed on vibekanban.com is v0.1.44 (2026-04-24), which turned project pages into an export-only page.
- note: The official release notes list v0.1.44 (Apr 24, 2026) as the latest release. It sends project routes to an export-only page and replaces the README banner with a sunsetting notice. A competitor's review (AgentsRoom) reports a community release 0.1.45 in September 2026 and commits in October. I couldn't confirm that from a primary source, so it is left out of the cell.
- source: https://www.vibekanban.com/release-notes
- confidence: [VENDOR]

## Status changes
none found

## New entries
none found

## Could not verify
- **Conductor acquisition date (2026-11-04):** Coverage is split between November 4 and November 5, 2026. The Register published on 5 November and only says Charlie Holtz announced the deal in a blog post. The Cloud dates match the file: read-only on Nov 13, shutdown on Nov 20. Sources disagree on when user data is deleted: some say early 2027 when the app shuts down, others tie it to the Nov 20 Cloud shutdown. No search result connects the name "Melty Labs" to Conductor. I did not fetch Conductor's own blog post.
- **Parallel Code (johannesjo/parallel-code):** It runs several agent CLIs in isolated git worktrees and is MIT licensed. Only one news source (emergent.sh) dates its launch to 2026-11-21. I left it out of New entries because that's too little evidence for it to clear the bar. It could fit in the "Abralo, Superset, Emdash, VibeTree" row if a human wants it.
- **Sculptor "free, open source, MIT":** Third-party profiles call it "free in beta" and "still in closed development". Imbue's own changelog has no entries after November 2025. I found no discontinuation notice, but I couldn't confirm the license or open-source claim from a primary source.
- **Claude Squad "active":** It is not archived and has 8.9k stars. An aggregator says the last release was v1.0.20 (2026-08-20) and there has been only one commit since, on 2026-11-13. It's active but slow. I couldn't see release dates on GitHub directly.
- **ECC:** The canonical repo now seems to be `affaan-m/ECC`, not `everything-claude-code`. DataCamp says it has more than 200K stars, which I couldn't confirm. The line in the file doesn't mention the repo or star count, so nothing needs to change.
- **Subscription section:** I re-fetched the support article. It still says the Agent SDK change is paused and that usage "still draw[s] from your subscription limits". It also confirms the 2026-10-07 API credits for Max, Ultra and Team, which require an API key from a linked Console organization. The article gives no credit amounts, so I couldn't re-confirm the dollar figures in the file. I found nothing after 2026-10-12 that settles the existing `[DISPUTED]` billing question.
- I did not re-check Agent OS, Crystal, Terragon, Omnara, CCGram/CCBot or GSD/SuperClaude in this run. GSD and SuperClaude were refreshed in commit 6d7cfe1.
- No fetched page contained instructions aimed at the agent.

## No longer relevant
none found

Sources:
- [Claude Code sub-agents docs](https://code.claude.com/docs/en/sub-agents)
- [ruvnet/ruflo](https://github.com/ruvnet/ruflo)
- [Ruflo CHANGELOG](https://raw.githubusercontent.com/ruvnet/ruflo/main/CHANGELOG.md)
- [rywalker.com Claude Flow profile](https://rywalker.com/research/claude-flow)
- [Vibe Kanban release notes](https://www.vibekanban.com/release-notes)
- [AgentsRoom Vibe Kanban review](https://agentsroom.dev/alternatives/vibe-kanban)
- [The Register on Meta/Conductor](https://theregister.com/ai-and-ml/2026/11/05/meta-brings-conductor-on-board-its-model-train/5307711)
- [Claude support article 15036540](https://support.claude.com/en/articles/15036540)
- [github/spec-kit](https://github.com/github/spec-kit)
- [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec)
- [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD)
- [smtg-ai/claude-squad](https://github.com/smtg-ai/claude-squad)
- [Parallel Code launch (emergent.sh)](https://emergent.sh/news/parallel-code-launches-multi-agent-cli-claude)
- [Imbue changelog](https://docs.imbue.com/additional-resources/changelog)
- [affaan-m/ECC](https://github.com/affaan-m/ECC)
