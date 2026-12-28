Checks are done; here's the patch.

# Patch: skills-and-plugins.md
verified_against: 2026-12-14
searches_run: 7
verdict: CHANGED

## Changed

### Superpowers star count and last push
- was: `[VERIFIED]` ~331k GitHub stars (330,781 from the GitHub API on 2026-12-02, down slightly from 330,914 on 2026-12-01; repo not archived, last push 2026-11-28, MIT). Quote the figure with its date. The official catalog lists Superpowers at `[VENDOR]` 1,009,371 installs (the same figure as on 2026-10-12). `[VENDOR]` Its detail page showed the "Anthropic verified" badge on 2026-12-01 and 2026-12-02; it was absent on 2026-10-12.
- now: `[VERIFIED]` ~337k GitHub stars (337,443 from the GitHub API on 2026-12-14; repo not archived, last push 2026-12-12, MIT). Quote the figure with its date. The official catalog lists Superpowers at `[VENDOR]` 1,009,371 installs (the same figure as on 2026-10-12 and 2026-12-14). `[VENDOR]` Its detail page showed the "Anthropic verified" badge on 2026-12-01, 2026-12-02 and 2026-12-14; it was absent on 2026-10-12.
- note: The install count and badge on claude.com/marketplace/plugins/superpowers are unchanged as of 2026-12-14. The install figure has not changed since 2026-10-12, so the counter may be frozen. A reviewer may want to flag that.
- source: https://api.github.com/repos/obra/superpowers
- confidence: [VERIFIED]

### GSD / gstack repo stats
- was: `[VERIFIED]` `gsd-build/get-shit-done` was archived by its owner on 2026-06-26 and is read-only. Its README ("GSD Has Moved") names **open-gsd/gsd-core** as the active home. That repo is live: created 2026-05-22, last push 2026-12-01, about 12.0k stars (11,957 on 2026-12-01). gstack (`garrytan/gstack`) is live: not archived, last push 2026-12-01, about 143k stars (143,118 on 2026-12-01).
- now: `[VERIFIED]` `gsd-build/get-shit-done` was archived by its owner on 2026-06-26 and is read-only. Its README ("GSD Has Moved") names **open-gsd/gsd-core** as the active home. That repo is live: created 2026-05-22, last push 2026-12-13, about 12.2k stars (12,240 on 2026-12-14). gstack (`garrytan/gstack`) is live: not archived, last push 2026-12-14, about 144k stars (143,918 on 2026-12-14).
- note: The GitHub API still shows `gsd-build/get-shit-done` as archived (archived: true).
- source: https://api.github.com/repos/open-gsd/gsd-core ; https://api.github.com/repos/garrytan/gstack ; https://api.github.com/repos/gsd-build/get-shit-done
- confidence: [VERIFIED]

### Official marketplace plugin count
- was: **Official** (`claude-plugins-official`): `[VENDOR]` The web catalog header shows **575 plugins** (claude.com/marketplace/plugins, 2026-12-02; 554 on 2026-12-01 with the "Works with" filter set to Claude and Claude Code, and 342 on 2026-10-12). Treat the number as drifting. Anthropic's docs say most official-marketplace plugins "come from partners and other authors rather than from Anthropic" and that the catalog "changes often, so this page doesn't list it." The plugins the docs name as Anthropic's own are `commit-commands`, `code-review`, `feature-dev`, and the language-server plugins.
- now: **Official** (`claude-plugins-official`): `[VENDOR]` The web catalog header shows **690 plugins** (claude.com/marketplace/plugins, 2026-12-14; 575 on 2026-12-02, 554 on 2026-12-01 with the "Works with" filter set to Claude and Claude Code, and 342 on 2026-10-12). Treat the number as drifting. Anthropic's docs say most official-marketplace plugins "come from partners and other authors rather than from Anthropic" and that the catalog "changes often, so this page doesn't list it." The plugins the docs name as Anthropic's own are `commit-commands`, `code-review`, `feature-dev`, and the language-server plugins.
- note: The fetch could not tell whether the "Works with" filter was on by default, so 690 may not be directly comparable to the filtered 554. The quoted docs text has moved from discover-plugins to the "Anthropic's marketplaces" page but is unchanged word for word.
- source: https://claude.com/marketplace/plugins ; https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md
- confidence: [VENDOR]

### Where the context-cost estimates appear
- was: **Caution:** installing plugins re-creates the MCP bloat problem one level up, since plugins can carry MCP servers. Check what a plugin bundles before installing. The `/plugin` details pane lists what it **Will install**. For official-marketplace plugins opened by name, it also shows **Every turn** and **When invoked** token estimates. After install, `claude plugin details <name>` reports the plugin's **Always-on** token cost.
- now: **Caution:** installing plugins re-creates the MCP bloat problem one level up, since plugins can carry MCP servers. Check what a plugin bundles before installing. The `/plugin` details pane lists what it **Will install**. For official-marketplace plugins opened from the **Marketplaces** tab in `/plugin`, it also shows **Every turn** and **When invoked** token estimates. After install, `claude plugin details <name>` reports the plugin's **Always-on** token cost.
- note: The discover-plugins page now says: "To see the estimates, open the plugin from the **Marketplaces** tab in `/plugin`." It no longer ties the estimates to opening a plugin by name. `claude plugin details` and its Always-on line are unchanged.
- source: https://code.claude.com/docs/en/discover-plugins
- confidence: [VERIFIED]

## Status changes
none found

## New entries

### Anthropic's community marketplace (`claude-community`)
- was: none (new line; insert after the **Official** paragraph in "Marketplaces and notable plugins")
- now: **Anthropic community** (`claude-community`, repo `anthropics/claude-plugins-community`): `[VERIFIED]` Third-party plugins that their authors submitted to Anthropic. It is not registered by default: add it with `/plugin marketplace add anthropics/claude-plugins-community`, then install with the `@claude-community` suffix. Auto-update is off by default. The older `claude-code-plugins` marketplace in `anthropics/claude-code` is deprecated.
- source: https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md ; https://code.claude.com/docs/en/discover-plugins
- confidence: [VERIFIED]
- argument: This is a first-party marketplace with its own `@` name. The file describes only the official marketplace and third-party sites, so readers can't tell Anthropic-screened community plugins from unreviewed third-party ones.
- note: Only one aggregator (aitoolly.com) dates the launch, to about late August 2026, which would be before the last verification. It goes here because it is missing from the file, not because it is new since 2026-10-12. The deprecation of `claude-code-plugins` (with `ralph-wiggum` renamed to `ralph-loop`) is on the same docs page.

## Could not verify
- **Lead maintainers named on line 23 (David Soria Parra, Mahesh Murag):** The Claude changelog entry for 2026-10-22 (claude.com/changelog/agent-skills-agentic-ai-foundation) confirms the donation to the AAIF but names no maintainers. The search results point to Anthropic's news post (anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation) and AAIF project pages for the names, but I only saw them in search-result summaries, not in a page I fetched. agentskills.io itself says nothing about AAIF or maintainers. The `[VENDOR]` tag is probably still right, but a reviewer should open the Anthropic news post before merge.
- **Community marketplace list (line 74):** All four sites are live on 2026-12-14, so this is not a status problem: buildwithclaude.com (claims about 39.4K plugins), claudemarketplaces.com (13,462 plugins, says it is not affiliated with Anthropic), aitmpl.com (2,138+ components) and agensi.io (paid SKILL.md marketplace, about 4.4k skills). The counts are self-reported and I did not check them independently. They do support the `[REPORTED]` "thousands" claim.
- No fetched page contained instructions aimed at the agent, apart from the routine `agent:` search-API metadata on the docs sites, which I ignored.

## No longer relevant
none

Sources:
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- https://code.claude.com/docs/en/discover-plugins
- https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md
- https://code.claude.com/docs/en/plugins/loading.md
- https://code.claude.com/docs/en/skills
- https://claude.com/changelog/agent-skills-agentic-ai-foundation
- https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation
- https://agentskills.io
- https://claude.com/marketplace/plugins
- https://claude.com/marketplace/plugins/frontend-design
- https://claude.com/marketplace/plugins/superpowers
- https://claude.com/marketplace/plugins/langfuse-observability
- https://api.github.com/repos/obra/superpowers
- https://api.github.com/repos/open-gsd/gsd-core
- https://api.github.com/repos/garrytan/gstack
- https://api.github.com/repos/gsd-build/get-shit-done
- https://api.github.com/repos/anthropics/skills
- https://api.github.com/repos/ComposioHQ/awesome-claude-skills
- https://buildwithclaude.com
- https://claudemarketplaces.com
- https://aitmpl.com
- https://www.agensi.io/about
- https://aitoolly.com/en/ai-news/article/2026-08-27-anthropic-launches-claude-plugins-community-marketplace-for-claude-cowork-and-claude-code-ecosystem
