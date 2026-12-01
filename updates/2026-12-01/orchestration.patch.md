# Patch: orchestration.md
verified_against: 2026-12-01
searches_run: 14
verdict: CHANGED

## Changed

### Spec Kit star count
- was: ~87k
- now: ~153k
- note: This is the stars cell in the GitHub Spec Kit row. The figure is the live GitHub count on 2026-12-01. Spec Kit also reached 1.0.0 around August 2026, which the human may want to mention in the Shape or Fit cell.
- source: https://github.com/github/spec-kit
- confidence: [REPORTED]

### OpenSpec star count
- was: ~39k, `[REPORTED]` +863% over six months
- now: ~76k
- note: This is the stars cell in the OpenSpec row. The figure is the live GitHub count on 2026-12-01. I could not re-source the +863% growth figure, so it is listed under Could not verify rather than silently dropped. A human should decide whether to keep it as [DISPUTED].
- source: https://github.com/Fission-AI/openspec
- confidence: [REPORTED]

### BMAD star count
- was: ~44k
- now: ~56k
- note: This is the stars cell in the BMAD-METHOD row. The figure is the live GitHub count. The repo now refers to a v7 line and a legacy v6.12 branch.
- source: https://github.com/bmad-code-org/BMAD-METHOD
- confidence: [REPORTED]

### Agent OS: stray reviewer prose inside the spec-framework table
- was: Agent OS shipped **v3** (repositioned Jan 2026): Builder Methods deliberately stripped ~70% of the framework and now defers spec-writing to Plan Mode, keeping a thin standards-injection layer (`/shape-spec`, profiles, mission/roadmap/tech-stack files). It is **actively maintained**, not stagnant or defunct. The "publicly downsized" observation is correct, but "Do not recommend as current" is wrong — it is current, just leaner. (The repositioning predates the 2026-09-22 snapshot, so this is a standing mischaracterization rather than fresh drift, but it is a live-tool-painted-as-dead error and worth correcting.) This also softens the related claim in "The prior question" that lists Agent OS as a casualty of frontier models absorbing scaffolding — the direction is right, the "downsized out of relevance" implication is not.
- now: | **Agent OS** (Builder Methods) | v3 (Jan 2026): thin standards-injection layer — discover standards, inject-standards, mission/roadmap files; defers spec-writing to Plan Mode | | Actively maintained, deliberately leaner. Suits users who mainly want codified coding standards. MIT. |
- note: A previous merge left this reviewer commentary inside the markdown table, which breaks the table. Replacing a prose line with a table row changes the kind of line, so a human should check this replacement. The GSD and SuperClaude rows next to it are also empty skeletons; I did not verify either.
- source: https://buildermethods.com/agent-os
- confidence: [VENDOR]

### Ruflo: star count and leftover reviewer notes
- was: **Ruflo** — formerly **Claude Flow**, by Reuven Cohen (rUv). `[VERIFIED]` Renamed January 2026 to avoid Anthropic trademark conflict. SPARC methodology, hive-mind topology, rewritten toward Rust/WASM. ~74k stars `[REPORTED]` (GitHub live count 74.2k). "Essentially unchanged" still holds; the ~31k aggregator figure remains stale. Only the headline number needs a nudge. GitHub is authoritative here..
- now: **Ruflo** — formerly **Claude Flow**, by Reuven Cohen (rUv). `[VERIFIED]` Renamed January 2026 to avoid Anthropic trademark conflict. SPARC methodology, hive-mind topology, rewritten toward Rust/WASM. ~83k stars `[REPORTED]`.
- note: The live GitHub page shows 82.7k stars. The old line ended with reviewer notes that are not reference content, so this replacement removes them. The README now publishes its own v3.8.0 performance comparisons against LangGraph, AutoGen, and CrewAI. Those figures are unverified and have no bearing on the SWE-bench [DISPUTED] claim.
- source: https://github.com/ruvnet/ruflo
- confidence: [REPORTED]

### Subscription policy: restructured 2026-06-15
- was: `[VERIFIED]` **2026-04-04: Anthropic blocked Pro/Max subscribers from using their subscriptions with most third-party agent frameworks.**
- now: `[VERIFIED]` **2026-04-04: Anthropic blocked Pro/Max subscribers from using their subscriptions with most third-party agent frameworks.** `[REPORTED]` From 2026-06-15 this was restructured: programmatic use (Agent SDK, `claude -p` headless, third-party tools) draws from a separate monthly credit equal to the subscription fee, with overflow billed at API rates through extra usage; subscription limits are reserved for interactive use.
- note: This change came before the last verification date but was missed. It matters because it reverses part of the "single most important practical fact in this file." The primary source is an Anthropic @ClaudeDevs post on X (https://x.com/ClaudeDevs/status/2054610152817619388), which I did not fetch, so this is [REPORTED] via The Register. Unused credit does not roll over. Coverage disagrees on whether this is a reversal or a restructuring.
- source: https://www.theregister.com/ai-ml/2026/05/14/anthropic-tosses-agents-into-the-api-billing-pool/5240748
- confidence: [REPORTED]

### Subscription consequences bullet
- was: Heavy orchestration users are pushed toward API billing
- now: Third-party and headless usage is capped by a separate programmatic credit equal to the plan fee; heavy orchestration users exceed it quickly and pay API rates through extra usage
- source: https://www.theregister.com/ai-ml/2026/05/14/anthropic-tosses-agents-into-the-api-billing-pool/5240748
- confidence: [REPORTED]

## Status changes

### Conductor: acquired by Meta
- was: | **Conductor** | native macOS app (Melty Labs, YC S24) | active | worktree-per-agent, strong diff/PR flow, free with your own subscription. macOS only. |
- now: | **Conductor** | native macOS app (Melty Labs, YC S24) | **acquired by Meta 2026-11-04**; new sign-ups and downloads halted, Conductor Cloud shut down 2026-11-20 | Existing Mac installs get only new models and critical fixes until early 2027, then user data is deleted. Do not recommend for new setups. |
- note: Meta confirmed the deal to TechCrunch, and several outlets reported it on the same day. The team is joining Meta Superintelligence Labs.
- source: https://siliconangle.com/2026/11/04/meta-acquires-ai-coding-startup-conductor-whose-app-runs-several-coding-agents-at-once/
- confidence: [REPORTED]

### Recommendation line still points to Conductor
- was: Recommend the lightest option that fits: Claude Squad if they live in the terminal, Conductor on macOS if they want a GUI, Nimbalyst if cross-platform matters.
- now: Recommend the lightest option that fits: Claude Squad if they live in the terminal, Nimbalyst if they want a GUI on any platform.
- source: https://siliconangle.com/2026/11/04/meta-acquires-ai-coding-startup-conductor-whose-app-runs-several-coding-agents-at-once/
- confidence: [REPORTED]

### Crystal: deprecated
- was: | **Crystal** | open-source desktop | active | parallel sessions, each in its own worktree |
- now: | **Crystal** | open-source desktop (Stravu) | **deprecated Feb 2026**; final release v0.3.5 | Replaced by Nimbalyst, from the same team. Still runs but gets no updates. Do not recommend. |
- note: This is a dead tool presented as live. The deprecation came before the last verification date.
- source: https://raw.githubusercontent.com/stravu/crystal/main/README.md
- confidence: [VERIFIED]

### Terragon: shut down
- was: | **Terragon** | cloud VM | |
- now: | **Terragon** | cloud VM | **Shut down January 2026**; only an unmaintained open-source snapshot (terragon-labs/terragon-oss) remains. Do not recommend. |
- note: This is a dead tool presented as live. The repository's shutdown notice is dated 2026-01-16.
- source: https://github.com/terragon-labs/terragon-oss
- confidence: [VERIFIED]

## New entries
none found

## Could not verify

- **OpenSpec "+863% over six months"** and **Task Master "~+18%" growth**: I found no source for either growth rate. Star trackers give OpenSpec only as dated snapshots (~54k in Jun 2026, 63.7k in Aug 2026, 76.1k live now). I did not look up Task Master. Both figures should become [DISPUTED] or be removed.
- **Omnara, "voice via LiveKit, ~$9–20/mo"**: A search summary says Omnara moved from remote control for coding agents to open-source, self-hostable agent infrastructure (a company post reportedly dated 2026-01-28). An aggregator lists $19/user/month. The RuntimeWire article that reportedly covers the pivot returned unrelated content when fetched, so I could not confirm it. If the pivot is real, the row describes a product that no longer exists. A human should check omnara.com.
- **Vibe Kanban "community-maintained since"**: Bloop's shutdown on 2026-04-10 is confirmed. Third-party pages, which are competitor marketing from Nimbalyst and AgentsRoom, say v0.1.44 retired the kanban/project feature and left only an export button, and that community release 0.1.45 shipped in Sep 2026. If accurate, the tool's core feature is gone. I did not confirm this against the GitHub releases.
- **Happy Coder "free"**: A search summary of the App Store listing shows an optional "Plus Monthly $19.99" in-app purchase. I did not fetch the listing directly.
- **Sculptor "active"**: Third-party profiles say it is still in beta. Imbue's official changelog shows no 2026 entries, with the latest from Nov 2025. Status is unclear.
- **Claude Squad "active"**: Aggregators show activity into Aug 2026 and support for more agents (Codex, OpenCode, Amp). I did not confirm this against the official repo.
- **GSD and SuperClaude rows**: These are empty table rows with no claims. I did not research either.
- No fetched page contained instructions aimed at the agent.

## No longer relevant

- **"Some tools listed above may not work on a subscription plan — verify before recommending"**: Since 2026-06-15, third-party tools run on the programmatic credit rather than being blocked outright. The bullet is now misleading rather than just outdated. Delete it or fold it into the restructured policy line above.
