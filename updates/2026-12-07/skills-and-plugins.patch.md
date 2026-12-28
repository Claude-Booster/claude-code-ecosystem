# Patch: skills-and-plugins.md
verified_against: 2026-12-07
searches_run: 6
verdict: CHANGED

## Changed

### Superpowers star count refresh
- was: `[VERIFIED]` ~331k GitHub stars (330,781 from the GitHub API on 2026-12-02, down slightly from 330,914 on 2026-12-01; repo not archived, last push 2026-11-28, MIT). Quote the figure with its date. The official catalog lists Superpowers at `[VENDOR]` 1,009,371 installs (the same figure as on 2026-10-12). `[VENDOR]` Its detail page showed the "Anthropic verified" badge on 2026-12-01 and 2026-12-02; it was absent on 2026-10-12.
- now: `[VERIFIED]` ~334k GitHub stars (334,042 from the GitHub API on 2026-12-07, up from 330,781 on 2026-12-02; repo not archived, last push 2026-11-28, MIT). Quote the figure with its date. The official catalog lists Superpowers at `[VENDOR]` 1,009,371 installs (unchanged since 2026-10-12). `[VENDOR]` Its detail page showed the "Anthropic verified" badge on 2026-12-01, 2026-12-02 and 2026-12-07; it was absent on 2026-10-12.
- note: The install count and badge were rechecked on https://claude.com/plugins/superpowers on 2026-12-07. The install figure has not changed since 2026-10-12, so the catalog's counts may not be updating.
- source: https://api.github.com/repos/obra/superpowers
- confidence: [VERIFIED]

### GSD / gstack repo stats refresh
- was: `[VERIFIED]` `gsd-build/get-shit-done` was archived by its owner on 2026-06-26 and is read-only. Its README ("GSD Has Moved") names **open-gsd/gsd-core** as the active home. That repo is live: created 2026-05-22, last push 2026-12-01, about 12.0k stars (11,957 on 2026-12-01). gstack (`garrytan/gstack`) is live: not archived, last push 2026-12-01, about 143k stars (143,118 on 2026-12-01).
- now: `[VERIFIED]` `gsd-build/get-shit-done` was archived by its owner on 2026-06-26 and is read-only. Its README ("GSD Has Moved") names **open-gsd/gsd-core** as the active home. That repo is live: created 2026-05-22, last push 2026-12-07, about 12.1k stars (12,096 on 2026-12-07). gstack (`garrytan/gstack`) is live: not archived, last push 2026-12-07, about 143k stars (142,740 on 2026-12-07).
- note: I checked gstack at https://api.github.com/repos/garrytan/gstack. It is still not archived and was pushed on 2026-12-07. Its star count fell slightly from 143,118. The GitHub API still reports gsd-build/get-shit-done as archived: true.
- source: https://api.github.com/repos/open-gsd/gsd-core
- confidence: [VERIFIED]

### Official marketplace plugin count
- was: **Official** (`claude-plugins-official`): `[VENDOR]` The web catalog header shows **575 plugins** (claude.com/marketplace/plugins, 2026-12-02; 554 on 2026-12-01 with the "Works with" filter set to Claude and Claude Code, and 342 on 2026-10-12). Treat the number as drifting. Anthropic's docs say most official-marketplace plugins "come from partners and other authors rather than from Anthropic" and that the catalog "changes often, so this page doesn't list it." The plugins the docs name as Anthropic's own are `commit-commands`, `code-review`, `feature-dev`, and the language-server plugins.
- now: **Official** (`claude-plugins-official`): `[VENDOR]` The web catalog header shows **649 plugins** (claude.com/marketplace/plugins, 2026-12-07, "Works with" filter state not shown; 575 on 2026-12-02, 554 on 2026-12-01 with the filter set to Claude and Claude Code, and 342 on 2026-10-12). Treat the number as drifting. Anthropic's docs say most official-marketplace plugins come "from partners and other authors rather than from Anthropic" and that "the catalog changes often, so this page doesn't list it." The plugins the docs name as Anthropic's own are `commit-commands`, `code-review`, `feature-dev`, and the language-server plugins.
- note: The quoted docs text now lives on the "Anthropic's marketplaces" page (https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md), not on the frontmatter source `discover-plugins`, which now serves "Install and manage plugins". The frontmatter `primary_sources` should probably add the new page. The first quote's wording changed slightly ("Most of what it lists comes from partners and other authors rather than from Anthropic"), so the quote fragments were adjusted to match.
- source: https://claude.com/marketplace/plugins
- confidence: [VENDOR]

### Frontend Design description
- was: **Frontend Design** — `[REPORTED]` Anthropic's most-installed plugin. `[VENDOR]` Its catalog detail page showed **1,134,112 installs** on 2026-10-12, more than every other detail page checked (Superpowers 1,009,371; Code Review 438,525; Context7 417,801), and marks it "Anthropic verified." Install counts appear on each plugin's detail page, not on the /marketplace/plugins grid. Anchors UI output to design tokens and patterns so results don't read as generic. Relevant to anyone complaining that AI-generated interfaces look templated.
- now: **Frontend Design** — `[REPORTED]` Anthropic's most-installed plugin. `[VENDOR]` Its catalog detail page showed **1,134,112 installs** on 2026-10-12 and again on 2026-12-07, more than every other detail page checked (Superpowers 1,009,371; Code Review 438,525; Context7 417,801, all unchanged on 2026-12-07), and marks it "Anthropic verified." Install counts appear on each plugin's detail page, not on the /marketplace/plugins grid. Has Claude settle on a purpose, audience and a bold aesthetic direction before coding, with distinctive typography and palettes instead of generic patterns such as system fonts and cookie-cutter components. Relevant to anyone complaining that AI-generated interfaces look templated.
- note: The detail page describes the plugin as committing to an aesthetic direction, not as anchoring output to design tokens. All four install counts are exactly the same as on 2026-10-12, which suggests the catalog's counters are frozen or cached. That weakens any growth comparison.
- source: https://claude.com/plugins/frontend-design
- confidence: [VENDOR]

### Langfuse badge / installs recheck
- was: **Langfuse-observability** — a tracing plugin made by Langfuse and listed in the official marketplace. `[VENDOR]` Its detail page showed the "Anthropic verified" badge on 2026-12-02 (absent on 2026-10-12), so the badge does not mean Anthropic made it. `[VENDOR]` 575 installs (unchanged since 2026-10-12). "Official" should mean "in the official marketplace," not "made by Anthropic."
- now: **Langfuse-observability** — a tracing plugin made by Langfuse and listed in the official marketplace. `[VENDOR]` Its detail page showed the "Anthropic verified" badge on 2026-12-02 and 2026-12-07 (absent on 2026-10-12), so the badge does not mean Anthropic made it. `[VENDOR]` 575 installs (unchanged since 2026-10-12, rechecked 2026-12-07). "Official" should mean "in the official marketplace," not "made by Anthropic."
- source: https://claude.com/plugins/langfuse-observability
- confidence: [VENDOR]

## Status changes
none found

All named tools and sites are still live. superpowers, gsd-core and gstack are not archived on the GitHub API. ComposioHQ/awesome-claude-skills is not archived, with its last push on 2026-09-18. buildwithclaude.com, claudemarketplaces.com, aitmpl.com and agensi.io all serve pages with December 2026 activity. The archive of gsd-build/get-shit-done is still recorded correctly.

## New entries

### Skills over MCP (beta)
- was: (none — new line; suggested placement after "MCP servers pay their full token cost every turn…" paragraph)
- now: `[VENDOR]` Since 2026-11-24 (beta), MCP servers can deliver their own skills alongside their tools. Claude Code v2.1.331+ lists them as `<server>:<skill>`. The feature is on by default for Pro, Max and Ultra, needs an Owner to turn it on for Team and Enterprise, and is unavailable through cloud platforms, claude.ai/code, the SDKs and HIPAA sessions. A server can change its skills at any time, so only use servers you trust.
- note: The Claude Code CHANGELOG 2.1.337 entry also mentions "skills from MCP servers (beta)", which corroborates the feature. Coverage from VentureBeat and TheNextWeb exists but was not needed.
- source: https://claude.com/changelog/mcp-servers-now-deliver-skills
- confidence: [VENDOR]
- why: It blurs the file's central rule, "MCP for reaching external systems, Skills for everything else", because MCP servers can now ship skills. It also creates a new trust surface for skills.

### Anthropic's community marketplace (`claude-community`)
- was: (none — new line; suggested placement before "**Community marketplaces:**")
- now: **Anthropic community** (`claude-community`, repo `anthropics/claude-plugins-community`): `[VERIFIED]` third-party plugins that their authors submitted to Anthropic. It is not added automatically: run `/plugin marketplace add anthropics/claude-plugins-community`, then install with `@claude-community`. Auto-update is off by default, unlike the official marketplace.
- note: Aggregators date its launch to about 2026-08-26/27, which is before the last verification, so it is absent from the file rather than new. I found no Anthropic launch announcement, so the launch date is left out.
- source: https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md
- confidence: [VERIFIED]
- why: The file's "Community marketplaces" line lists only third-party directories and leaves out Anthropic's own submitted-plugin marketplace, which the docs name as the official marketplace's counterpart.

## Could not verify
- **Primary source drift:** `https://code.claude.com/docs/en/discover-plugins` now serves the "Install and manage plugins" page and no longer contains the "partners and other authors" or "changes often" quotes. They are on `plugins/anthropic-marketplaces.md` instead (see Changed). The claim itself still holds.
- **Install counts may be stale:** Frontend Design, Superpowers, Code Review, Context7 and Langfuse all show exactly the same install figures on 2026-12-07 as on 2026-10-12. The catalog grid's plugin total rose from 342 to 649 over the same period. I can't tell whether per-plugin counters are frozen, cached, or simply not updating. A human should decide whether the "most-installed" ranking still deserves its `[REPORTED]` tag.
- **claude.ai Plugins page (2026-11-20):** According to https://claude.com/changelog/plugins-page, a single Plugins page replaced the separate Skills, Connectors and Plugins tabs for Free, Pro, Max and Ultra, with public plugins labeled "Verified" or "Community". A third-party report (runtimewire.com) says Team gets it on Nov 30 and mentions a Desktop plugin cutoff. I could not confirm either from an Anthropic source. This is not proposed as an edit, but it may affect the "Orgs can sync plugin sets from claude.ai" line.
- No fetched page contained instructions aimed at the agent.

## No longer relevant
none

The other claims checked out: launch dates, the AAIF donation on 2026-10-22 with Soria Parra and Murag as lead maintainers, progressive-disclosure tiers (~100 tokens), Claude Code getting no pre-built document skills plus the bundled Claude API skill, `pdf`/`xlsx` sync from claude.ai, the under-500-lines `SKILL.md` guidance, and the plugin details pane fields ("Will install", "Every turn", "When invoked", `claude plugin details` "Always-on"). All were confirmed against the current primary docs and the Anthropic announcement.

Sources:
- [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Install and manage plugins (discover-plugins)](https://code.claude.com/docs/en/discover-plugins)
- [Anthropic's marketplaces](https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md)
- [Claude Code skills docs](https://code.claude.com/docs/en/skills)
- [Anthropic: donating Agent Skills to AAIF](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)
- [Claude changelog: Agent Skills joins AAIF](https://claude.com/changelog/agent-skills-agentic-ai-foundation)
- [AAIF blog](https://aaif.io/blog/agent-skills-sharing-team-expertise-across-ai-agents)
- [Claude changelog: MCP servers deliver skills](https://claude.com/changelog/mcp-servers-now-deliver-skills)
- [Claude changelog: Plugins page](https://claude.com/changelog/plugins-page)
- [Claude Code CHANGELOG](https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md)
- [Claude Marketplace plugins](https://claude.com/marketplace/plugins)
- [Superpowers plugin page](https://claude.com/plugins/superpowers), [Frontend Design](https://claude.com/plugins/frontend-design), [Langfuse](https://claude.com/plugins/langfuse-observability), [Code Review](https://claude.com/plugins/code-review), [Context7](https://claude.com/plugins/context7)
- GitHub API: [obra/superpowers](https://api.github.com/repos/obra/superpowers), [open-gsd/gsd-core](https://api.github.com/repos/open-gsd/gsd-core), [garrytan/gstack](https://api.github.com/repos/garrytan/gstack), [gsd-build/get-shit-done](https://api.github.com/repos/gsd-build/get-shit-done), [ComposioHQ/awesome-claude-skills](https://api.github.com/repos/ComposioHQ/awesome-claude-skills)
- [buildwithclaude.com](https://buildwithclaude.com), [claudemarketplaces.com](https://claudemarketplaces.com), [aitmpl.com](https://aitmpl.com), [agensi.io](https://www.agensi.io/claude-marketplace)
