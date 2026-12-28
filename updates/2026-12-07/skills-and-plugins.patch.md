# Patch: skills-and-plugins.md
verified_against: 2026-12-07
searches_run: 3
verdict: CHANGED

## Changed
### Superpowers stars refresh
- was: `[VERIFIED]` ~331k GitHub stars (330,781 from the GitHub API on 2026-12-02, down slightly from 330,914 on 2026-12-01; repo not archived, last push 2026-11-28, MIT). Quote the figure with its date. The official catalog lists Superpowers at `[VENDOR]` 1,009,371 installs (the same figure as on 2026-10-12). `[VENDOR]` Its detail page showed the "Anthropic verified" badge on 2026-12-01 and 2026-12-02; it was absent on 2026-10-12.
- now: `[VERIFIED]` ~334k GitHub stars (334,050 from the GitHub API on 2026-12-07; 330,781 on 2026-12-02; repo not archived, last push 2026-11-28, MIT). Quote the figure with its date. The official catalog lists Superpowers at `[VENDOR]` 1,009,371 installs (unchanged from 2026-10-12 through 2026-12-07). `[VENDOR]` Its detail page showed the "Anthropic verified" badge on 2026-12-01, 2026-12-02 and 2026-12-07; it was absent on 2026-10-12.
- note: The install figure has not changed in about two months, which suggests the catalog counter may be frozen or cached. The badge and install count were re-checked on https://claude.com/plugins/superpowers.
- source: https://api.github.com/repos/obra/superpowers
- confidence: [VERIFIED]

### GSD / gstack refresh
- was: `[VERIFIED]` `gsd-build/get-shit-done` was archived by its owner on 2026-06-26 and is read-only. Its README ("GSD Has Moved") names **open-gsd/gsd-core** as the active home. That repo is live: created 2026-05-22, last push 2026-12-01, about 12.0k stars (11,957 on 2026-12-01). gstack (`garrytan/gstack`) is live: not archived, last push 2026-12-01, about 143k stars (143,118 on 2026-12-01).
- now: `[VERIFIED]` `gsd-build/get-shit-done` was archived by its owner on 2026-06-26 and is read-only (still archived on 2026-12-07). Its README ("GSD Has Moved") names **open-gsd/gsd-core** as the active home. That repo is live: created 2026-05-22, last push 2026-12-07, about 12.1k stars (12,097 on 2026-12-07). gstack (`garrytan/gstack`) is live: not archived, last push 2026-12-07, about 143k stars (142,742 on 2026-12-07, down from 143,118 on 2026-12-01).
- note: Sources are the GitHub API for open-gsd/gsd-core and garrytan/gstack, plus https://api.github.com/repos/gsd-build/get-shit-done, which shows archived: true. The API does not expose an archive date, so 2026-06-26 was carried over and not re-checked.
- source: https://api.github.com/repos/open-gsd/gsd-core
- confidence: [VERIFIED]

### Official catalog count
- was: **Official** (`claude-plugins-official`): `[VENDOR]` The web catalog header shows **575 plugins** (claude.com/marketplace/plugins, 2026-12-02; 554 on 2026-12-01 with the "Works with" filter set to Claude and Claude Code, and 342 on 2026-10-12). Treat the number as drifting. Anthropic's docs say most official-marketplace plugins "come from partners and other authors rather than from Anthropic" and that the catalog "changes often, so this page doesn't list it." The plugins the docs name as Anthropic's own are `commit-commands`, `code-review`, `feature-dev`, and the language-server plugins.
- now: **Official** (`claude-plugins-official`): `[VENDOR]` The web catalog header shows **649 plugins** (claude.com/marketplace/plugins, 2026-12-07; 575 on 2026-12-02, 554 on 2026-12-01 with the "Works with" filter set to Claude and Claude Code, and 342 on 2026-10-12). Treat the number as drifting. Anthropic's docs say most official-marketplace plugins "come from partners and other authors rather than from Anthropic" and that the catalog "changes often, so this page doesn't list it." The plugins the docs name as Anthropic's own are `commit-commands`, `code-review`, `feature-dev`, and the language-server plugins.
- note: The fetch could not tell which "Works with" filter was active, so 649 may not be comparable to 554. The docs quotes were re-checked word for word on https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md.
- source: https://claude.com/marketplace/plugins
- confidence: [VENDOR]

## Status changes
none found

## New entries
### Anthropic's own community marketplace
- was: **Community marketplaces:** buildwithclaude.com, claudemarketplaces.com, aitmpl.com, Agensi. `[REPORTED]` third-party plugin count reached the thousands by mid-2026.
- now: **Community marketplaces:** `[VERIFIED]` Anthropic runs a second general-purpose marketplace, `claude-community` (repo `anthropics/claude-plugins-community`), for third-party plugins that their authors submitted to Anthropic. It is not added by default: run `/plugin marketplace add anthropics/claude-plugins-community`, then install with `@claude-community`. Independent: buildwithclaude.com, claudemarketplaces.com, aitmpl.com, Agensi. `[REPORTED]` third-party plugin count reached the thousands by mid-2026.
- note: The GitHub API shows the repo was created 2026-03-20, not archived, last push 2026-12-03, about 5.0k stars. So it already existed at the last verification and was missed then.
- source: https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md
- confidence: [VERIFIED]
- argument: It is Anthropic's own second marketplace, it has a non-obvious name (`claude-community`, not the repo name), and the file's marketplace section currently implies every community marketplace is third-party.

### Counterfeit skill forks as a malware vector
- was: **Caution:** installing plugins re-creates the MCP bloat problem one level up, since plugins can carry MCP servers. Check what a plugin bundles before installing. The `/plugin` details pane lists what it **Will install**. For official-marketplace plugins opened by name, it also shows **Every turn** and **When invoked** token estimates. After install, `claude plugin details <name>` reports the plugin's **Always-on** token cost.
- now: **Caution:** installing plugins re-creates the MCP bloat problem one level up, since plugins can carry MCP servers. Check what a plugin bundles before installing. The `/plugin` details pane lists what it **Will install**. For official-marketplace plugins opened by name, it also shows **Every turn** and **When invoked** token estimates. After install, `claude plugin details <name>` reports the plugin's **Always-on** token cost. `[REPORTED]` Counterfeit "improved" forks of popular skills and plugins are a live malware vector: AIR Security's TrojanPony report (2026-11-26) counted 413 malicious skill forks on GitHub that drop the MopsStealer trojan on Windows, and one was still listed on skills.sh after passing three security scanners. Install from the original author's repository, not a fork.
- note: The primary source is a single security vendor's research. A secondary write-up (wccftech, 2026-12-01) repeats it, but that is not independent reproduction. Nothing found says an Anthropic marketplace was involved.
- source: https://www.air.security/blog-posts/trojanpony
- confidence: [REPORTED]
- argument: This is a dated, concrete security event in this file's exact category (skills and plugins). It turns the abstract "check what a plugin bundles" advice into a specific threat: forks with bought stars.

## Could not verify
- **Lead maintainers (David Soria Parra, Mahesh Murag) of the donated Agent Skills standard.** Neither the claude.com changelog entry (2026-10-22) nor the AAIF blog post names any maintainer. The AAIF post mentions only a multi-organization Technical Steering Committee. A web search summary credits the names to Anthropic's announcement (https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation), but I did not fetch that page directly. The donation itself and its date are confirmed by https://claude.com/changelog/agent-skills-agentic-ai-foundation and https://aaif.io/blog/agent-skills-sharing-team-expertise-across-ai-agents. Also, agentskills.io itself still says only "originally developed by Anthropic" and does not mention the foundation. The existing `[VENDOR]` tag is appropriate; a human should confirm the maintainer names against the Anthropic post.
- **Catalog filter state.** The 2026-12-07 count of 649 was read without being able to confirm which "Works with" filter was active (see the note under Changed).
- **Langfuse-observability.** Its detail page still shows 575 installs and the "Anthropic verified" badge on 2026-12-07, so the line holds. The plugin was not on page 1 of the catalog grid; page 2 was not checked.
- No fetched page contained instructions aimed at the agent.

## No longer relevant
none

---

I didn't edit the file. These are the main points from the run:

- **No dead or renamed tools.** Every tool, repo and marketplace named in the file is still live. `gsd-build/get-shit-done` is still archived, and the file already says so and points to its new home.
- **The first two Changed items only refresh numbers.** I updated star counts and the catalog plugin count (now 649).
- **The two new entries add things the file was missing.**
  - Anthropic's own second marketplace, `claude-community`. It already existed at the October check and was missed.
  - A malware campaign (TrojanPony) that spreads through fake forks of popular skills.
- **One claim needs a human check.** The file names David Soria Parra and Mahesh Murag as lead maintainers of the Agent Skills standard. Only a search summary supports this; I didn't open Anthropic's announcement page itself.

Sources:
- [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Discover plugins](https://code.claude.com/docs/en/discover-plugins)
- [Anthropic's marketplaces](https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md)
- [Plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Claude Marketplace](https://claude.com/marketplace/plugins)
- [Changelog: Agent Skills joins AAIF](https://claude.com/changelog/agent-skills-agentic-ai-foundation)
- [AAIF blog post](https://aaif.io/blog/agent-skills-sharing-team-expertise-across-ai-agents)
- [Anthropic: Donating Agent Skills](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)
- [AIR Security: TrojanPony](https://www.air.security/blog-posts/trojanpony)
- [wccftech report](https://wccftech.com/fake-claude-code-plugins-are-stealing-passwords-from-windows-pcs-with-nearly-500-github-repositories-infected-and-even-security-scanners-fooled/)
- GitHub API: [obra/superpowers](https://api.github.com/repos/obra/superpowers), [open-gsd/gsd-core](https://api.github.com/repos/open-gsd/gsd-core), [garrytan/gstack](https://api.github.com/repos/garrytan/gstack), [gsd-build/get-shit-done](https://api.github.com/repos/gsd-build/get-shit-done), [anthropics/claude-plugins-community](https://api.github.com/repos/anthropics/claude-plugins-community)
