# Patch: skills-and-plugins.md
verified_against: 2026-12-07
searches_run: 7
verdict: CHANGED

## Changed

### Superpowers star count refresh
- was: `[VERIFIED]` ~331k GitHub stars (330,781 from the GitHub API on 2026-12-02, down slightly from 330,914 on 2026-12-01; repo not archived, last push 2026-11-28, MIT). Quote the figure with its date. The official catalog lists Superpowers at `[VENDOR]` 1,009,371 installs (the same figure as on 2026-10-12). `[VENDOR]` Its detail page showed the "Anthropic verified" badge on 2026-12-01 and 2026-12-02; it was absent on 2026-10-12.
- now: `[VERIFIED]` ~334k GitHub stars (334,044 from the GitHub API on 2026-12-07; repo not archived, last push 2026-11-28, MIT). Quote the figure with its date. The official catalog lists Superpowers at `[VENDOR]` 1,009,371 installs (the same figure as on 2026-10-12 and 2026-12-07). `[VENDOR]` Its detail page showed the "Anthropic verified" badge on 2026-12-01, 2026-12-02 and 2026-12-07; it was absent on 2026-10-12.
- note: The install count on the detail page has not changed since 2026-10-12. The same is true for Frontend Design, Code Review and Context7 (see Could not verify).
- source: https://api.github.com/repos/obra/superpowers ; https://claude.com/marketplace/plugins/superpowers
- confidence: [VERIFIED]

### GSD / gstack liveness and star refresh
- was: `[VERIFIED]` `gsd-build/get-shit-done` was archived by its owner on 2026-06-26 and is read-only. Its README ("GSD Has Moved") names **open-gsd/gsd-core** as the active home. That repo is live: created 2026-05-22, last push 2026-12-01, about 12.0k stars (11,957 on 2026-12-01). gstack (`garrytan/gstack`) is live: not archived, last push 2026-12-01, about 143k stars (143,118 on 2026-12-01).
- now: `[VERIFIED]` `gsd-build/get-shit-done` was archived by its owner on 2026-06-26 and is read-only. Its README ("GSD Has Moved") names **open-gsd/gsd-core** as the active home. That repo is live: created 2026-05-22, last push 2026-12-07, about 12.1k stars (12,097 on 2026-12-07). gstack (`garrytan/gstack`) is live: not archived, last push 2026-12-07, about 143k stars (142,741 on 2026-12-07).
- source: https://api.github.com/repos/open-gsd/gsd-core ; https://api.github.com/repos/garrytan/gstack
- confidence: [VERIFIED]

### Official marketplace plugin count
- was: **Official** (`claude-plugins-official`): `[VENDOR]` The web catalog header shows **575 plugins** (claude.com/marketplace/plugins, 2026-12-02; 554 on 2026-12-01 with the "Works with" filter set to Claude and Claude Code, and 342 on 2026-10-12). Treat the number as drifting. Anthropic's docs say most official-marketplace plugins "come from partners and other authors rather than from Anthropic" and that the catalog "changes often, so this page doesn't list it." The plugins the docs name as Anthropic's own are `commit-commands`, `code-review`, `feature-dev`, and the language-server plugins.
- now: **Official** (`claude-plugins-official`): `[VENDOR]` The web catalog header shows **649 plugins** with the "Works with" filter set to Claude and Claude Code (claude.com/marketplace/plugins, 2026-12-07; 575 on 2026-12-02, 554 on 2026-12-01, 342 on 2026-10-12). Treat the number as drifting. Anthropic's docs say most of what the official marketplace lists "comes from partners and other authors rather than from Anthropic" and that the catalog "changes often, so this page doesn't list it." The plugins the docs name as Anthropic's own are `commit-commands`, `code-review`, `feature-dev`, and the language-server plugins.
- note: The quoted docs sentence now reads "Most of what it lists comes from partners and other authors rather than from Anthropic" and lives on the anthropic-marketplaces page, not discover-plugins. The meaning is the same, so I adjusted the quote to match the current wording.
- source: https://claude.com/marketplace/plugins ; https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md
- confidence: [VENDOR]

### Caution line: add TrojanPony skill-impersonation campaign
- was: **Caution:** installing plugins re-creates the MCP bloat problem one level up, since plugins can carry MCP servers. Check what a plugin bundles before installing. The `/plugin` details pane lists what it **Will install**. For official-marketplace plugins opened by name, it also shows **Every turn** and **When invoked** token estimates. After install, `claude plugin details <name>` reports the plugin's **Always-on** token cost.
- now: **Caution:** installing plugins re-creates the MCP bloat problem one level up, since plugins can carry MCP servers. Check what a plugin bundles before installing. The `/plugin` details pane lists what it **Will install**. For official-marketplace plugins opened by name, it also shows **Every turn** and **When invoked** token estimates. After install, `claude plugin details <name>` reports the plugin's **Always-on** token cost. `[REPORTED]` On 2026-11-26 AIR Security published "TrojanPony": 487 public repos carrying "improved" copies of popular skills (e.g. ponytail, andrej-karpathy-skills, agents-council) with a Windows stealer side-loaded via a signed Notepad++ updater. One copy listed on skills.sh passed three scanners. The originals were not affected. Install skills from the author's own repo, compare against it, and treat stray EXE/DLL files in a skill folder as a red flag.
- note: Primary research is AIR's own blog. CSO Online and others independently reported it (and the 487 / 413-fork counts match), but none reproduced it. Nothing found says official-marketplace plugins were affected.
- source: https://www.air.security/blog-posts/trojanpony
- confidence: [REPORTED]

## Status changes
none found

## New entries

### Anthropic community marketplace
- was: **Community marketplaces:** buildwithclaude.com, claudemarketplaces.com, aitmpl.com, Agensi. `[REPORTED]` third-party plugin count reached the thousands by mid-2026.
- now: **Community marketplaces:** `[VERIFIED]` Anthropic runs a second general-purpose marketplace, `claude-community` (repo `anthropics/claude-plugins-community`), for third-party plugins authors submit to Anthropic. It is not added by default: `/plugin marketplace add anthropics/claude-plugins-community`, then install with `@claude-community`. Independent directories: buildwithclaude.com, claudemarketplaces.com, aitmpl.com, Agensi. `[REPORTED]` third-party plugin count reached the thousands by mid-2026.
- note: Secondary coverage says this predates 2026-10-12 (it reports an August 2026 launch), but the file never mentioned it.
- argument: Anthropic's own docs name it as one of their two general-purpose marketplaces. A section on marketplaces that leaves it out is incomplete.
- source: https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md
- confidence: [VERIFIED]

## Could not verify

- **Agensi** (Community marketplaces line): A search for "buildwithclaude claudemarketplaces aitmpl Agensi Claude Code plugin marketplace" found buildwithclaude (davepoon/buildwithclaude), aitmpl.com and claudemarketplaces.com, all live. Nothing turned up for Agensi as a Claude Code marketplace. It may be renamed, defunct, or just poorly indexed. A human should check before merge, because a dead tool shown as live is the worst kind of error in this file.
- **Install counts look frozen:** On 2026-12-07 the detail pages for Frontend Design (1,134,112), Superpowers (1,009,371), Code Review (438,525), Context7 (417,801) and Langfuse-observability (575) show exactly the same numbers as on 2026-10-12. Meanwhile the catalog nearly doubled and Superpowers gained stars. That fits a counter that stopped updating, but no source confirms it. The figures are dated in the file, so I left them as they are. The reviewer may want to add "counter apparently static since 2026-10-12".
- **AAIF donation (line 23):** Anthropic's post (https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation) confirms the 2026-10-22 date, the scope (standard, name/logo, GitHub org, agentskills.io) and the lead maintainers (David Soria Parra, Mahesh Murag). The existing `[VENDOR]` tag holds, so no change. The same post claims 70+ platforms, ~1M skills published and ~280M installs. That is vendor-only and not added.
- Fetched content contained no embedded instructions.

## No longer relevant
none

Sources:
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- https://code.claude.com/docs/en/discover-plugins
- https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md
- https://code.claude.com/docs/en/plugins/loading.md
- https://code.claude.com/docs/en/skills
- https://claude.com/marketplace/plugins
- https://api.github.com/repos/obra/superpowers
- https://api.github.com/repos/open-gsd/gsd-core
- https://api.github.com/repos/garrytan/gstack
- https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation
- https://www.air.security/blog-posts/trojanpony
- https://www.csoonline.com/article/4254936/trojanized-ai-coding-skills-steal-credentials-and-propagate-malware.html
