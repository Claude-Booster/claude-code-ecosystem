# Patch: skills-and-plugins.md
verified_against: 2026-12-14
searches_run: 7
verdict: CHANGED

## Changed

### Official marketplace plugin count and docs quote
- was: **Official** (`claude-plugins-official`): `[VENDOR]` The web catalog header shows **575 plugins** (claude.com/marketplace/plugins, 2026-12-02; 554 on 2026-12-01 with the "Works with" filter set to Claude and Claude Code, and 342 on 2026-10-12). Treat the number as drifting. Anthropic's docs say most official-marketplace plugins "come from partners and other authors rather than from Anthropic" and that the catalog "changes often, so this page doesn't list it." The plugins the docs name as Anthropic's own are `commit-commands`, `code-review`, `feature-dev`, and the language-server plugins.
- now: **Official** (`claude-plugins-official`): `[VENDOR]` The web catalog header shows **690 plugins** (claude.com/marketplace/plugins, 2026-12-14; 575 on 2026-12-02, 554 on 2026-12-01 with the "Works with" filter set to Claude and Claude Code, and 342 on 2026-10-12). Treat the number as drifting. Anthropic's docs say most of what the official marketplace lists "comes from partners and other authors rather than from Anthropic" and that the catalog "changes often, so this page doesn't list it." The plugins the docs name as Anthropic's own are `commit-commands`, `code-review`, `feature-dev`, and the language-server plugins.
- note: The 2026-12-14 count came from the page with its default view. I could not tell which "Works with" filter was set, so it may not compare directly with the 554 figure. The docs quote has moved to the plugins/anthropic-marketplaces page and its wording changed slightly. The meaning is the same.
- source: https://claude.com/marketplace/plugins ; https://code.claude.com/docs/en/plugins/anthropic-marketplaces
- confidence: [VENDOR]

### Superpowers star count refresh
- was: `[VERIFIED]` ~331k GitHub stars (330,781 from the GitHub API on 2026-12-02, down slightly from 330,914 on 2026-12-01; repo not archived, last push 2026-11-28, MIT). Quote the figure with its date. The official catalog lists Superpowers at `[VENDOR]` 1,009,371 installs (the same figure as on 2026-10-12). `[VENDOR]` Its detail page showed the "Anthropic verified" badge on 2026-12-01 and 2026-12-02; it was absent on 2026-10-12.
- now: `[VERIFIED]` ~337k GitHub stars (337.4k on the GitHub repo page on 2026-12-14; 330,781 from the GitHub API on 2026-12-02; repo not archived, last push 2026-11-28, MIT). Quote the figure with its date. The official catalog lists Superpowers at `[VENDOR]` 1,009,371 installs (the same figure on 2026-10-12 and 2026-12-14). `[VENDOR]` Its detail page showed the "Anthropic verified" badge on 2026-12-01, 2026-12-02 and 2026-12-14; it was absent on 2026-10-12.
- note: The GitHub API returned 403, so the star count is the rounded figure from the repo page, not an exact API count. I could not re-check the last-push date, so it is left as dated. The install count has not moved in two months, which suggests the catalog counter may be frozen or cached.
- source: https://github.com/obra/superpowers ; https://claude.com/plugins/superpowers
- confidence: [VERIFIED]

### GSD Core and gstack star counts
- was: `[VERIFIED]` `gsd-build/get-shit-done` was archived by its owner on 2026-06-26 and is read-only. Its README ("GSD Has Moved") names **open-gsd/gsd-core** as the active home. That repo is live: created 2026-05-22, last push 2026-12-01, about 12.0k stars (11,957 on 2026-12-01). gstack (`garrytan/gstack`) is live: not archived, last push 2026-12-01, about 143k stars (143,118 on 2026-12-01).
- now: `[VERIFIED]` `gsd-build/get-shit-done` was archived by its owner on 2026-06-26 and is read-only. Its README ("GSD Has Moved") names **open-gsd/gsd-core** as the active home. That repo is live: created 2026-05-22, last push 2026-12-01, about 12.2k stars (12.2k on the repo page on 2026-12-14; 11,957 on 2026-12-01). gstack (`garrytan/gstack`) is live: not archived, last push 2026-12-01, about 144k stars (143.9k on the repo page on 2026-12-14; 143,118 on 2026-12-01).
- note: Both repos are still public, not archived, and MIT. The GitHub API returned 403, so I could not re-check last-push dates. GSD Core now describes itself as "Git. Ship. Done." Some third-party pages say it was renamed "Git Ship Done", but the repo name and the "GSD Core" title are unchanged, so I left the name alone.
- source: https://github.com/open-gsd/gsd-core ; https://github.com/garrytan/gstack ; https://github.com/gsd-build/get-shit-done
- confidence: [VERIFIED]

### Where the context-cost estimates appear
- was: **Caution:** installing plugins re-creates the MCP bloat problem one level up, since plugins can carry MCP servers. Check what a plugin bundles before installing. The `/plugin` details pane lists what it **Will install**. For official-marketplace plugins opened by name, it also shows **Every turn** and **When invoked** token estimates. After install, `claude plugin details <name>` reports the plugin's **Always-on** token cost.
- now: **Caution:** installing plugins re-creates the MCP bloat problem one level up, since plugins can carry MCP servers. Check what a plugin bundles before installing. The `/plugin` details pane lists what it **Will install**. For official-marketplace plugins it also shows a **Context cost** row with **Every turn** and **When invoked** token estimates, but only when the plugin is opened from the **Marketplaces** tab in `/plugin`. After install, `claude plugin details <name>` reports the plugin's **Always-on** token cost.
- note: The docs now say: "To see the estimates, open the plugin from the Marketplaces tab in /plugin." The old "opened by name" path (`/plugin install <name>`) is no longer given as a way to see them.
- source: https://code.claude.com/docs/en/discover-plugins
- confidence: [VERIFIED]

## Status changes
none found

## New entries

### Skills over MCP (beta)
- was: (absent; insert in "Why Skills displaced MCP", after the line ending "Skills for everything else.**")
- now: `[VENDOR]` Since 2026-11-24 (beta), an MCP server can deliver its own skills alongside its tools ("Skills over MCP"). This works in Claude Code v2.1.331+ in the terminal and in the Desktop app's Code tab. It is on by default for Pro, Max and Ultra. For Team and Enterprise it stays off until an Owner turns it on. It is not available in claude.ai/code, through cloud platforms, or in the SDKs during the beta. A server can change its skills at any time, so connecting a server now also means trusting its skills.
- note: This blurs the section's "MCP for external systems, Skills for everything else" split. A human may want to reword the section's framing; I have not done that.
- source: https://claude.com/changelog/mcp-servers-now-deliver-skills
- confidence: [VENDOR]
- why: This is a first-party change to how Skills and MCP relate, which is the topic of this file's opening section, and it shipped after 2026-10-12.

### Anthropic community marketplace
- was: (absent; insert in "Marketplaces and notable plugins", after the **Official** paragraph)
- now: **Anthropic community** (`claude-community`, repo `anthropics/claude-plugins-community`): `[VERIFIED]` third-party plugins their authors submitted to Anthropic. It is not added by default: run `/plugin marketplace add anthropics/claude-plugins-community`, then install with the `@claude-community` suffix. Its plugins do not auto-update by default.
- note: I could not find when it launched, so it may predate 2026-10-12 and simply be missing from the file.
- source: https://code.claude.com/docs/en/plugins/anthropic-marketplaces ; https://code.claude.com/docs/en/discover-plugins
- confidence: [VERIFIED]
- why: This is a second Anthropic-run marketplace, it sits between "Official" and "Community marketplaces", and the file doesn't mention it.

## Could not verify
- **Superpowers last push 2026-11-28; GSD Core and gstack last push 2026-12-01.** api.github.com returned 403, and the repo pages fetched showed no commit dates. Both repos are clearly active (not archived, star counts rising), but I could not confirm the exact last-push dates.
- **Code Review 438,525 and Context7 417,801 installs (2026-10-12 snapshot).** I did not re-fetch these detail pages. Both still carry the "Anthropic verified" badge on the catalog grid as of 2026-12-14. Frontend Design (1,134,112) and Langfuse-observability (575, badge present) were re-checked and have not changed.
- **Community marketplaces (buildwithclaude.com, claudemarketplaces.com, aitmpl.com, Agensi) and the `[REPORTED]` "thousands of third-party plugins".** I found no sign that any of them shut down; claudemarketplaces.com pages are still indexed. I found no primary source for the plugin-count claim.
- **Security advisories.** I found no Anthropic advisory or CVE for skills or plugins after 2026-10-12. Third-party reports (Snyk ToxicSkills, SentinelOne, Red Hat) cover malicious skills and plugins, but the ones I could date are from February to August 2026.
- **Untrusted-content note:** code.claude.com pages include frontmatter telling agents to use a site search API. It is benign site metadata, and I did not act on it.

## No longer relevant
none

Sources:
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- https://code.claude.com/docs/en/discover-plugins
- https://code.claude.com/docs/en/plugins/anthropic-marketplaces
- https://code.claude.com/docs/en/skills
- https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation
- https://claude.com/changelog/mcp-servers-now-deliver-skills
- https://claude.com/changelog/claude-code-syncs-skills-and-plugins
- https://claude.com/marketplace/plugins
- https://claude.com/plugins/superpowers
- https://claude.com/plugins/frontend-design
- https://claude.com/plugins/langfuse-observability
- https://github.com/obra/superpowers
- https://github.com/open-gsd/gsd-core
- https://github.com/garrytan/gstack
- https://github.com/gsd-build/get-shit-done
