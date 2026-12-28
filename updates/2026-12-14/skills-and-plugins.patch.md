I've checked both primary sources, the GitHub API, the marketplace pages and 6 searches. Here's the patch:

```markdown
# Patch: skills-and-plugins.md
verified_against: 2026-12-14
searches_run: 6
verdict: CHANGED

## Changed
### Superpowers star count and last push
- was: `[VERIFIED]` ~331k GitHub stars (330,781 from the GitHub API on 2026-12-02, down slightly from 330,914 on 2026-12-01; repo not archived, last push 2026-11-28, MIT). Quote the figure with its date. The official catalog lists Superpowers at `[VENDOR]` 1,009,371 installs (the same figure as on 2026-10-12). `[VENDOR]` Its detail page showed the "Anthropic verified" badge on 2026-12-01 and 2026-12-02; it was absent on 2026-10-12.
- now: `[VERIFIED]` ~337k GitHub stars (337,452 from the GitHub API on 2026-12-14; repo not archived, last push 2026-12-12, MIT). Quote the figure with its date. The official catalog lists Superpowers at `[VENDOR]` 1,009,371 installs (the same figure as on 2026-10-12 and 2026-12-14). `[VENDOR]` Its detail page showed the "Anthropic verified" badge on 2026-12-01, 2026-12-02 and 2026-12-14; it was absent on 2026-10-12.
- note: The install count has not changed since 2026-10-12. The catalog may have stopped updating it. The badge was confirmed at https://claude.com/marketplace/plugins/superpowers.
- source: https://api.github.com/repos/obra/superpowers
- confidence: [VERIFIED]

### GSD and gstack activity and star counts
- was: `[VERIFIED]` `gsd-build/get-shit-done` was archived by its owner on 2026-06-26 and is read-only. Its README ("GSD Has Moved") names **open-gsd/gsd-core** as the active home. That repo is live: created 2026-05-22, last push 2026-12-01, about 12.0k stars (11,957 on 2026-12-01). gstack (`garrytan/gstack`) is live: not archived, last push 2026-12-01, about 143k stars (143,118 on 2026-12-01).
- now: `[VERIFIED]` `gsd-build/get-shit-done` was archived by its owner on 2026-06-26 and is read-only. Its README ("GSD Has Moved") names **open-gsd/gsd-core** as the active home. That repo is live: created 2026-05-22, last push 2026-12-13, about 12.2k stars (12,241 on 2026-12-14). gstack (`garrytan/gstack`) is live: not archived, last push 2026-12-14, about 144k stars (143,921 on 2026-12-14).
- note: The gstack figure comes from https://api.github.com/repos/garrytan/gstack. The GitHub API confirms that get-shit-done is still archived.
- source: https://api.github.com/repos/open-gsd/gsd-core
- confidence: [VERIFIED]

### Official catalog plugin count
- was: **Official** (`claude-plugins-official`): `[VENDOR]` The web catalog header shows **575 plugins** (claude.com/marketplace/plugins, 2026-12-02; 554 on 2026-12-01 with the "Works with" filter set to Claude and Claude Code, and 342 on 2026-10-12). Treat the number as drifting. Anthropic's docs say most official-marketplace plugins "come from partners and other authors rather than from Anthropic" and that the catalog "changes often, so this page doesn't list it." The plugins the docs name as Anthropic's own are `commit-commands`, `code-review`, `feature-dev`, and the language-server plugins.
- now: **Official** (`claude-plugins-official`): `[VENDOR]` The web catalog header shows **690 plugins** (claude.com/marketplace/plugins, 2026-12-14; 575 on 2026-12-02, 554 on 2026-12-01 with the "Works with" filter set to Claude and Claude Code, and 342 on 2026-10-12). Treat the number as drifting. Anthropic's docs say most official-marketplace plugins "come from partners and other authors rather than from Anthropic" and that the catalog "changes often, so this page doesn't list it." The plugins the docs name as Anthropic's own are `commit-commands`, `code-review`, `feature-dev`, and the language-server plugins.
- note: The fetched page did not show which "Works with" filter was active. The quoted docs text was checked again at https://code.claude.com/docs/en/plugins/anthropic-marketplaces.
- source: https://claude.com/marketplace/plugins
- confidence: [VENDOR]

### Where the details pane shows context-cost estimates
- was: **Caution:** installing plugins re-creates the MCP bloat problem one level up, since plugins can carry MCP servers. Check what a plugin bundles before installing. The `/plugin` details pane lists what it **Will install**. For official-marketplace plugins opened by name, it also shows **Every turn** and **When invoked** token estimates. After install, `claude plugin details <name>` reports the plugin's **Always-on** token cost.
- now: **Caution:** installing plugins re-creates the MCP bloat problem one level up, since plugins can carry MCP servers. Check what a plugin bundles before installing. The `/plugin` details pane lists what it **Will install** (commands, agents, skills, hooks, and MCP and LSP servers). For official-marketplace plugins opened from the **Marketplaces** tab in `/plugin`, it also shows **Every turn** and **When invoked** token estimates. After install, `claude plugin details <name>` reports the plugin's **Always-on** token cost.
- note: The docs now say: "To see the estimates, open the plugin from the **Marketplaces** tab in `/plugin`." They no longer say that opening the plugin by name shows the estimates.
- source: https://code.claude.com/docs/en/discover-plugins
- confidence: [VERIFIED]

## Status changes
none found

## New entries
### Anthropic's community marketplace (`claude-community`) is marked deprecated
- was: **Community marketplaces:** buildwithclaude.com, claudemarketplaces.com, aitmpl.com, Agensi. `[REPORTED]` third-party plugin count reached the thousands by mid-2026.
- now: **Community marketplaces:** buildwithclaude.com, claudemarketplaces.com, aitmpl.com, Agensi. `[REPORTED]` third-party plugin count reached the thousands by mid-2026. `[DISPUTED]` Anthropic's own community marketplace (`anthropics/claude-plugins-community`, installed as `@claude-community`) has a README notice that the repository "is deprecated. It will be archived and then deleted," and it points users to claude.ai/plugins. As of 2026-12-14, Claude Code's "Anthropic's marketplaces" docs page still describes it as active, and neither source gives a date.
- note: Primary source for the deprecation: https://github.com/anthropics/claude-plugins-community (README checked 2026-12-14; repo not yet archived). Conflicting primary source: https://code.claude.com/docs/en/plugins/anthropic-marketplaces. A secondary report (runtimewire.com, about 2026-12-07) agrees with the README but could not be fetched. The bundle does not name this marketplace today.
- source: https://github.com/anthropics/claude-plugins-community
- confidence: [DISPUTED]
- why it clears the bar: Anthropic's docs tell readers to add this marketplace, but its README says it will be deleted and that installed plugins "may stop loading." Users of this file need that warning.

## Could not verify
- **Agensi**: the only sources found were Agensi's own pages (agensi.io, which reports 4,214 Claude Code skills) and G2 listings. It looks live, but no independent source confirms it. buildwithclaude.com, claudemarketplaces.com and aitmpl.com all loaded with current listings and no shutdown notices.
- **New skill collections** (Matt Pocock's skills, "Karpathy Skills", Caveman, Addy Osmani's Agent Skills, Taste Skill, everything-claude-code): the only sources were LinkedIn posts and aggregator lists with inconsistent star counts. I did not check any of them against the GitHub API, so none is proposed as an entry.
- **Frontend Design's "most-installed" claim**: its detail page still shows 1,134,112 installs on 2026-12-14, the same as on 2026-10-12. The Superpowers count is also unchanged. Counts that stay frozen for two months suggest the catalog no longer refreshes install figures. The ranking may be stale, but no other source contradicts it.
- **Unsourced counts in search results**: one search result said the official marketplace listed 317 plugins on 2026-11-09 (neuraltrust.ai). That contradicts the catalog header and has no primary source, so it is not used here.
- No fetched page contained instructions aimed at this task.

## No longer relevant
none
```

**Sources:**
- [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Discover plugins](https://code.claude.com/docs/en/discover-plugins)
- [Anthropic's marketplaces](https://code.claude.com/docs/en/plugins/anthropic-marketplaces)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Donating Agent Skills to the AAIF](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)
- [claude-plugins-community](https://github.com/anthropics/claude-plugins-community)
- [Claude Marketplace plugins](https://claude.com/marketplace/plugins)
- [runtimewire report](https://runtimewire.com/article/anthropic-plans-to-delete-a-claude-marketplace-that-lists-2-280-plugins) (could not fetch)
- [Agensi](https://www.agensi.io/claude-marketplace)
