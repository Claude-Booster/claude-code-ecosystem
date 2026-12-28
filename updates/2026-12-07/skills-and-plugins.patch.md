# Patch: skills-and-plugins.md
verified_against: 2026-12-07
searches_run: 7
verdict: CHANGED

## Changed

### Superpowers star count refresh
- was: `[VERIFIED]` ~331k GitHub stars (330,781 from the GitHub API on 2026-12-02, down slightly from 330,914 on 2026-12-01; repo not archived, last push 2026-11-28, MIT). Quote the figure with its date. The official catalog lists Superpowers at `[VENDOR]` 1,009,371 installs (the same figure as on 2026-10-12). `[VENDOR]` Its detail page showed the "Anthropic verified" badge on 2026-12-01 and 2026-12-02; it was absent on 2026-10-12.
- now: `[VERIFIED]` ~334k GitHub stars (334,037 from the GitHub API on 2026-12-07, up from 330,781 on 2026-12-02; repo not archived, last push 2026-11-28, MIT). Quote the figure with its date. The official catalog lists Superpowers at `[VENDOR]` 1,009,371 installs (the same figure on 2026-10-12 and 2026-12-07). `[VENDOR]` Its detail page showed the "Anthropic verified" badge on 2026-12-01, 2026-12-02 and 2026-12-07; it was absent on 2026-10-12.
- note: The star count and push date come from api.github.com/repos/obra/superpowers. The install count and badge come from https://claude.com/marketplace/plugins/superpowers. The install count has not changed in eight weeks, which suggests the catalog's install counts are cached or frozen.
- source: https://api.github.com/repos/obra/superpowers
- confidence: [VERIFIED]

### GSD / gstack refresh
- was: `[VERIFIED]` `gsd-build/get-shit-done` was archived by its owner on 2026-06-26 and is read-only. Its README ("GSD Has Moved") names **open-gsd/gsd-core** as the active home. That repo is live: created 2026-05-22, last push 2026-12-01, about 12.0k stars (11,957 on 2026-12-01). gstack (`garrytan/gstack`) is live: not archived, last push 2026-12-01, about 143k stars (143,118 on 2026-12-01).
- now: `[VERIFIED]` `gsd-build/get-shit-done` was archived by its owner on 2026-06-26 and is read-only (still archived on 2026-12-07). Its README ("GSD Has Moved") names **open-gsd/gsd-core** as the active home. That repo is live: created 2026-05-22, last push 2026-12-07, about 12.1k stars (12,095 on 2026-12-07). gstack (`garrytan/gstack`) is live: not archived, last push 2026-12-07, about 143k stars (142,738 on 2026-12-07, down from 143,118 on 2026-12-01).
- note: The GitHub API was checked for all three repos: api.github.com/repos/gsd-build/get-shit-done (archived: true), api.github.com/repos/open-gsd/gsd-core and api.github.com/repos/garrytan/gstack.
- source: https://api.github.com/repos/open-gsd/gsd-core
- confidence: [VERIFIED]

### Official catalog count
- was: **Official** (`claude-plugins-official`): `[VENDOR]` The web catalog header shows **575 plugins** (claude.com/marketplace/plugins, 2026-12-02; 554 on 2026-12-01 with the "Works with" filter set to Claude and Claude Code, and 342 on 2026-10-12). Treat the number as drifting. Anthropic's docs say most official-marketplace plugins "come from partners and other authors rather than from Anthropic" and that the catalog "changes often, so this page doesn't list it." The plugins the docs name as Anthropic's own are `commit-commands`, `code-review`, `feature-dev`, and the language-server plugins.
- now: **Official** (`claude-plugins-official`): `[VENDOR]` The web catalog header shows **649 plugins** (claude.com/marketplace/plugins, 2026-12-07; 575 on 2026-12-02, 554 on 2026-12-01 with the "Works with" filter set to Claude and Claude Code, and 342 on 2026-10-12). Treat the number as drifting. Anthropic's docs say most official-marketplace plugins "come from partners and other authors rather than from Anthropic" and that the catalog "changes often, so this page doesn't list it." The plugins the docs name as Anthropic's own are `commit-commands`, `code-review`, `feature-dev`, and the language-server plugins.
- note: I could not tell which "Works with" filter was selected on the 2026-12-07 fetch, so 649 may not be directly comparable to 554. I re-checked the docs quotes against code.claude.com/docs/en/plugins/anthropic-marketplaces.md and they still match.
- source: https://claude.com/marketplace/plugins
- confidence: [VENDOR]

### Portability: adoption figure
- was: Skills are portable across Claude Code, Codex, Cursor, and other agents — the format is an open standard, not Claude-specific.
- now: Skills are portable across Claude Code, Codex, Cursor, and other agents — the format is an open standard, not Claude-specific. `[VENDOR]` Anthropic's 2026-10-22 donation announcement says more than 70 agent platforms have integrated it.
- note: The same post confirms the existing line-23 claims: the 2026-10-22 date, the AAIF/Linux Foundation home, what was donated (name, logo, GitHub org, agentskills.io), and David Soria Parra and Mahesh Murag as "Lead Maintainers." It also claims "1 million skills have been published" and "nearly 280 million installed." Those are vendor figures and I left them out.
- source: https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation
- confidence: [VENDOR]

## Status changes
none found

## New entries

### TrojanPony: trojanized copies of popular skills
- was: **Caution:** installing plugins re-creates the MCP bloat problem one level up, since plugins can carry MCP servers. Check what a plugin bundles before installing. The `/plugin` details pane lists what it **Will install**. For official-marketplace plugins opened by name, it also shows **Every turn** and **When invoked** token estimates. After install, `claude plugin details <name>` reports the plugin's **Always-on** token cost.
- now: **Caution:** installing plugins re-creates the MCP bloat problem one level up, since plugins can carry MCP servers. Check what a plugin bundles before installing. The `/plugin` details pane lists what it **Will install**. For official-marketplace plugins opened by name, it also shows **Every turn** and **When invoked** token estimates. After install, `claude plugin details <name>` reports the plugin's **Always-on** token cost. `[REPORTED]` Popularity is not a safety signal: in late November 2026 AIR researchers reported "TrojanPony", working "improved" copies of popular skills and plugins (e.g. ponytail, andrej-karpathy-skills) spread across 400+ GitHub repos and marketplaces, which dropped a Windows stealer via a sideloaded DLL; three skills.sh audits marked one copy PASS because the scanners read instructions, not bundled binaries. Install from the original author's repo and pin versions.
- note: Several independent outlets report the repo count differently: "over 480" (CSO Online), 487 (Dataconomy and others), and "400+" (Dark Reading headline). I used the lower bound. No source says the Anthropic official marketplace was affected. Dark Reading returned 403 to the fetcher.
- source: https://www.csoonline.com/article/4254936/trojanized-ai-coding-skills-steal-credentials-and-propagate-malware.html
- confidence: [REPORTED]
- why include: This is the first widely reported malware campaign aimed specifically at skills and plugins. It directly weakens the file's trust guidance and its "Usually the highest signal-to-noise" framing of popular collections.

## Could not verify

- **Agensi** (community marketplaces line): a search for buildwithclaude, claudemarketplaces, aitmpl and Agensi found pages for buildwithclaude (davepoon/buildwithclaude), aitmpl.com and claudemarketplaces.com, but nothing for Agensi. I cannot confirm that it still exists.
- **"`[REPORTED]` third-party plugin count reached the thousands by mid-2026"**: no fresh independent source. Coverage of the Claude Marketplace launch (GA 2026-09-23) reports "more than 2,000 connectors and plugins" (ghacks.net, 2026-09-27). That counts Anthropic's own marketplace and includes connectors, so it is a different number and does not confirm the third-party claim.
- **Anthropic's own community marketplace** (`anthropics/claude-plugins-community`, installed as `@claude-community`): the current docs list it alongside the official marketplace, and the file does not mention it. Secondary reporting (aitoolly.com) dates its launch to about 2026-08-27, before the last verification, so it does not qualify as a new entry under this task's rules. Flagged for a human to decide whether the "Community marketplaces" line should name it. Source: https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md
- **File metadata inconsistency:** the frontmatter says `last_verified: 2026-10-12` and the body says "Snapshot 2026-10-12", but several cells already contain data observed on 2026-12-01 and 2026-12-02. The reviewer may want to bump the frontmatter on merge.
- Also confirmed unchanged on 2026-12-07 and left as is: Frontend Design (1,134,112 installs, "Anthropic verified"), Code Review (438,525), Context7 (417,801), Langfuse Observability (575 installs, "Anthropic verified"); the Skills overview claims (~100 tokens per skill, three-level progressive disclosure, pre-built document skills not in Claude Code, Claude API skill bundled); `pdf`/`xlsx` always syncing from claude.ai (code.claude.com/docs/en/skills); the "Will install", "Every turn"/"When invoked" and "Always-on" wording (code.claude.com/docs/en/discover-plugins); ComposioHQ/awesome-claude-skills (live, not archived, last push 2026-09-18).
- No fetched content contained instructions aimed at the agent.

## No longer relevant
none
