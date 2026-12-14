# Patch: skills-and-plugins.md
verified_against: 2026-12-14
searches_run: 5
verdict: CHANGED

## Changed

### Portability claim: add the adoption figures from the AAIF announcement
- was: Skills are portable across Claude Code, Codex, Cursor, and other agents — the format is an open standard, not Claude-specific.
- now: Skills are portable across Claude Code, Codex, Cursor, and other agents — the format is an open standard, not Claude-specific. `[VENDOR]` On 2026-10-22 Anthropic said more than 70 agent platforms, including ChatGPT, Cursor, GitHub Copilot and VS Code, had integrated the standard since December 2025, with about 1 million skills published and nearly 280 million installs.
- note: These numbers come only from Anthropic. One secondary outlet said it found no independent reporting beyond Anthropic's post and the Linux Foundation release. The Anthropic post confirms the existing 2026-10-22 donation details and the lead maintainers (David Soria Parra, Mahesh Murag), so line 23 needs no change.
- source: https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation
- confidence: [VENDOR]

### Superpowers signal cell: refresh stars, push date, installs and badge
- was: `[VERIFIED]` ~331k GitHub stars (330,781 from the GitHub API on 2026-12-02, down slightly from 330,914 on 2026-12-01; repo not archived, last push 2026-11-28, MIT). Quote the figure with its date. The official catalog lists Superpowers at `[VENDOR]` 1,009,371 installs (the same figure as on 2026-10-12). `[VENDOR]` Its detail page showed the "Anthropic verified" badge on 2026-12-01 and 2026-12-02; it was absent on 2026-10-12.
- now: `[VERIFIED]` ~337k GitHub stars (337,444 from the GitHub API on 2026-12-14; repo not archived, last push 2026-12-12, MIT). Quote the figure with its date. The official catalog lists Superpowers at `[VENDOR]` 1,009,371 installs (the same figure on 2026-10-12 and 2026-12-14). `[VENDOR]` Its detail page showed the "Anthropic verified" badge on 2026-12-01, 2026-12-02 and 2026-12-14; it was absent on 2026-10-12.
- note: Stars come from api.github.com/repos/obra/superpowers. The install count and badge come from claude.com/marketplace/plugins/superpowers.
- source: https://api.github.com/repos/obra/superpowers
- confidence: [VERIFIED]

### GSD / gstack signal cell: refresh stars and push dates
- was: `[VERIFIED]` `gsd-build/get-shit-done` was archived by its owner on 2026-06-26 and is read-only. Its README ("GSD Has Moved") names **open-gsd/gsd-core** as the active home. That repo is live: created 2026-05-22, last push 2026-12-01, about 12.0k stars (11,957 on 2026-12-01). gstack (`garrytan/gstack`) is live: not archived, last push 2026-12-01, about 143k stars (143,118 on 2026-12-01).
- now: `[VERIFIED]` `gsd-build/get-shit-done` was archived by its owner on 2026-06-26 and is read-only. Its README ("GSD Has Moved") names **open-gsd/gsd-core** as the active home. That repo is live: created 2026-05-22, last push 2026-12-13, about 12.2k stars (12,241 on 2026-12-14). gstack (`garrytan/gstack`) is live: not archived, last push 2026-12-14, about 144k stars (143,919 on 2026-12-14).
- note: The GitHub API still shows get-shit-done as archived (archived: true). gstack was checked at https://api.github.com/repos/garrytan/gstack.
- source: https://api.github.com/repos/open-gsd/gsd-core
- confidence: [VERIFIED]

### Official marketplace plugin count
- was: **Official** (`claude-plugins-official`): `[VENDOR]` The web catalog header shows **575 plugins** (claude.com/marketplace/plugins, 2026-12-02; 554 on 2026-12-01 with the "Works with" filter set to Claude and Claude Code, and 342 on 2026-10-12). Treat the number as drifting. Anthropic's docs say most official-marketplace plugins "come from partners and other authors rather than from Anthropic" and that the catalog "changes often, so this page doesn't list it." The plugins the docs name as Anthropic's own are `commit-commands`, `code-review`, `feature-dev`, and the language-server plugins.
- now: **Official** (`claude-plugins-official`): `[VENDOR]` The web catalog header shows **690 plugins** (claude.com/marketplace/plugins, 2026-12-14; 575 on 2026-12-02, 554 on 2026-12-01 with the "Works with" filter set to Claude and Claude Code, and 342 on 2026-10-12). Treat the number as drifting. Anthropic's docs say most official-marketplace plugins "come from partners and other authors rather than from Anthropic" and that the catalog "changes often, so this page doesn't list it." The plugins the docs name as Anthropic's own are `commit-commands`, `code-review`, `feature-dev`, and the language-server plugins.
- note: The fetch did not show which "Works with" filter was active, so 690 may not be measured the same way as earlier figures. The quoted doc wording now lives on code.claude.com/docs/en/plugins/anthropic-marketplaces and was confirmed verbatim there.
- source: https://claude.com/marketplace/plugins
- confidence: [VENDOR]

### Frontend Design install count re-checked
- was: **Frontend Design** — `[REPORTED]` Anthropic's most-installed plugin. `[VENDOR]` Its catalog detail page showed **1,134,112 installs** on 2026-10-12, more than every other detail page checked (Superpowers 1,009,371; Code Review 438,525; Context7 417,801), and marks it "Anthropic verified." Install counts appear on each plugin's detail page, not on the /marketplace/plugins grid. Anchors UI output to design tokens and patterns so results don't read as generic. Relevant to anyone complaining that AI-generated interfaces look templated.
- now: **Frontend Design** — `[REPORTED]` Anthropic's most-installed plugin. `[VENDOR]` Its catalog detail page showed **1,134,112 installs** on both 2026-10-12 and 2026-12-14, more than every other detail page checked (Superpowers 1,009,371 on both dates; Code Review 438,525 and Context7 417,801 on 2026-10-12), and marks it "Anthropic verified." Install counts appear on each plugin's detail page, not on the /marketplace/plugins grid, and have not moved since 2026-10-12, so they may be a stale snapshot rather than a live counter. Anchors UI output to design tokens and patterns so results don't read as generic. Relevant to anyone complaining that AI-generated interfaces look templated.
- note: Frontend Design, Superpowers and Langfuse (575) all show exactly the same install counts as two months ago, while the catalog grew from 342 to 690 plugins. That pattern points to a frozen counter. Code Review and Context7 were not re-fetched. Frontend Design is still listed first on the grid.
- source: https://claude.com/marketplace/plugins/frontend-design
- confidence: [VENDOR]

### Context-cost estimates: where they appear changed in the docs
- was: **Caution:** installing plugins re-creates the MCP bloat problem one level up, since plugins can carry MCP servers. Check what a plugin bundles before installing. The `/plugin` details pane lists what it **Will install**. For official-marketplace plugins opened by name, it also shows **Every turn** and **When invoked** token estimates. After install, `claude plugin details <name>` reports the plugin's **Always-on** token cost.
- now: **Caution:** installing plugins re-creates the MCP bloat problem one level up, since plugins can carry MCP servers. Check what a plugin bundles before installing. The `/plugin` details pane lists what it **Will install** (commands, agents, skills, hooks, and MCP and LSP servers). For official-marketplace plugins opened from the **Marketplaces** tab in `/plugin`, it also shows **Every turn** and **When invoked** token estimates. After install, `claude plugin details <name>` reports the plugin's **Always-on** token cost.
- note: The docs now say "To see the estimates, open the plugin from the Marketplaces tab in /plugin." The old wording said "opened by name." Running `/plugin install <name>` opens the details pane, but the docs no longer say the estimates show there.
- source: https://code.claude.com/docs/en/discover-plugins
- confidence: [VERIFIED]

## Status changes
none found

All named tools are still live. obra/superpowers, open-gsd/gsd-core, garrytan/gstack, anthropics/skills and ComposioHQ/awesome-claude-skills are all not archived. buildwithclaude.com, claudemarketplaces.com, aitmpl.com and agensi.io all resolve and show listings dated December. gsd-build/get-shit-done is still archived, which the file already says.

## New entries

### Anthropic community marketplace
- was: (absent)
- now: **Anthropic community** (`claude-community`, repo `anthropics/claude-plugins-community`): `[VERIFIED]` third-party plugins their authors submitted to Anthropic. It is not added by default: run `/plugin marketplace add anthropics/claude-plugins-community`, then install with `@claude-community`. Auto-update is off by default, unlike `claude-plugins-official`.
- note: This would go after the **Official** paragraph.
- argument: Anthropic now runs a second general-purpose marketplace. Without this entry, readers can't tell "Anthropic-hosted" apart from "official".
- source: https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md
- confidence: [VERIFIED]

### Deprecated `claude-code-plugins` marketplace
- was: (absent)
- now: `[VERIFIED]` The old `claude-code-plugins` marketplace in `anthropics/claude-code` is deprecated. Skip tutorial steps that run `/plugin marketplace add anthropics/claude-code` and install from `claude-plugins-official` instead. Its `ralph-wiggum` plugin is now `ralph-loop`, and `claude-opus-4-5-migration` is retired.
- argument: Many older tutorials still tell readers to add this marketplace. Following them is the most likely way a reader of this file ends up with a dead install path.
- source: https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md
- confidence: [VERIFIED]

### skills.sh directory and the TrojanPony malware campaign
- was: (absent)
- now: **Supply-chain risk is live:** `[REPORTED]` On 2026-11-26 AIR Security reported "TrojanPony", a campaign running since July 2026 that published fake "improved" copies of popular skills (for example ponytail and andrej-karpathy-skills) across 487 public GitHub repos. One malicious skill was listed on Vercel's skills.sh directory and showed PASS from all three of its security audits (Gen Agent Trust Hub, Socket, Snyk). The payload side-loads a DLL through a signed Notepad++ updater to drop the MopsStealer trojan on Windows. Scanner badges on third-party directories are not a substitute for reading the skill.
- note: This would go after the **Caution** paragraph. The primary report is AIR's blog; Digital Trends (2026-11-29) reports it independently and cites Trail of Bits research from June 2026 showing these scanners could be fooled. Neither report says Anthropic's own marketplaces were affected.
- argument: It's a concrete, dated incident that backs up the file's existing "check what a plugin bundles" caution. It also involves skills.sh, a major skills directory (made by Vercel) that the file doesn't mention.
- source: https://www.air.security/blog-posts/trojanpony
- confidence: [REPORTED]

### Enterprise skill content scanning
- was: (absent)
- now: `[VERIFIED]` Claude Enterprise organizations can turn on Skill content scanning for custom Skills uploaded in claude.ai and Claude Cowork. It does not cover Skills uploaded through the Skills API or the Claude Console, and it does not cover skills or plugins installed locally in Claude Code.
- note: The docs scope scanning to claude.ai and Cowork uploads. The last clause, about local Claude Code installs, is inferred from that scope; the docs don't state it outright. A reviewer may want to cut that clause.
- argument: It's the only first-party vetting control for skills, and its gaps matter for the trust discussion in this file.
- source: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- confidence: [VERIFIED]

## Could not verify

- **"Sessions signed in to claude.ai can sync Anthropic's `pdf` and `xlsx` skills from there."** (line 53, inside a `[VERIFIED]` cell). The Agent Skills overview (primary source) says the pre-built document Skills "are not available in Claude Code" and that "Custom Skills do not sync across surfaces." The Help Center article (support.claude.com/en/articles/12512180) says skills you created or turned on in claude.ai do sync one-way into Claude Code v2.1.273+, but it doesn't say whether Anthropic's own pdf/xlsx/docx/pptx skills are included. The two Anthropic sources conflict on sync and neither confirms the pdf/xlsx part, so this sentence should become `[DISPUTED]`.
- **Code Review (438,525) and Context7 (417,801) install counts.** Not re-fetched this run. Given that every counter that was re-checked is frozen, these are probably unchanged too, but that's unconfirmed.
- **Community marketplace counts.** The file's `[REPORTED]` "third-party plugin count reached the thousands by mid-2026" still holds; current figures are far higher. These come from the sites themselves and are not comparable with each other: buildwithclaude.com says 39.4K plugins, claudemarketplaces.com says 13,485 plugins, and Agensi says 4,214 Claude Code skills. I made no change because the claim is a lower bound and the figures disagree.
- No fetched page contained instructions aimed at the agent, apart from the code.claude.com docs metadata pointing to a site search endpoint. That endpoint returned 404 and was only used as a lookup.

## No longer relevant
none

Sources:
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- https://code.claude.com/docs/en/discover-plugins
- https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md
- https://code.claude.com/docs/en/plugins/loading.md
- https://claude.com/marketplace/plugins
- https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation
- https://www.air.security/blog-posts/trojanpony
- https://www.digitaltrends.com/computing/fake-ai-coding-plugins-malware-security-scans/
- https://support.claude.com/en/articles/12512180-using-skills-in-claude
- https://skills.sh
- https://www.agensi.io/claude-marketplace
