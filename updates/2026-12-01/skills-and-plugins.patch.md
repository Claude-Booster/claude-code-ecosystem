# Patch: skills-and-plugins.md
verified_against: 2026-12-01
searches_run: 3
verdict: CHANGED

## Changed

### Remove editor notes from the Skills launch line
- was: `[VERIFIED]` Anthropic launched Agent Skills on 2025-10-16 and published the format as an open standard on 2025-12-18 (now hosted at agentskills.io). The file merges these two dates into one. The error was already there before 2026-10-09; nothing changed after that date. By 2026 they are the recommended packaging for repeatable workflows, because of **progressive disclosure**:
- now: `[VERIFIED]` Anthropic launched Agent Skills on 2025-10-16 and published the format as an open standard on 2025-12-18 (now hosted at agentskills.io). By 2026 they are the recommended packaging for repeatable workflows, because of **progressive disclosure**:
- note: The two middle sentences are leftover reviewer notes, not reference content. agentskills.io still describes the format as an open standard "originally developed by Anthropic." Neither primary source restates the two dates, so they are kept from the earlier verification. They were not re-checked this run.
- source: https://agentskills.io
- confidence: [VERIFIED]

### Level-1 cost is measured in tokens, not words
- was: Name + description only — always in context, ~100 words
- now: Name + description only — always in context, ~100 tokens per skill
- note: The docs' table says "Level 1: Metadata | Always (at startup) | ~100 tokens per Skill". Level 2 is listed as "Under 5k tokens".
- source: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- confidence: [VERIFIED]

### Superpowers star count and badge
- was: `[VERIFIED]` ~298k GitHub stars (297,960 from the GitHub API on 2026-10-12; repo not archived, last push 2026-10-10, MIT). This is a primary source, so the dispute is settled as of this date. The figure is still rising, so quote it with its date. The official catalog also lists Superpowers at `[VENDOR]` 1,009,371 installs, with no "Anthropic verified" badge.
- now: `[VERIFIED]` ~331k GitHub stars (330,914 from the GitHub API on 2026-12-01; repo not archived, last push 2026-11-28, MIT). The figure is still rising, so quote it with its date. The official catalog lists Superpowers at `[VENDOR]` 1,009,371 installs (the same figure as on 2026-10-12). `[DISPUTED]` whether its detail page has the "Anthropic verified" badge: absent on 2026-10-12, reported present on 2026-12-01.
- note: See Could not verify for the badge and for the install count that hasn't moved.
- source: https://api.github.com/repos/obra/superpowers
- confidence: [VERIFIED]

### GSD / gstack line: refresh figures and remove editor notes
- was: `[VERIFIED]` `gsd-build/get-shit-done` was archived by its owner on 2026-06-26 and is read-only. Its README ("GSD Has Moved") names **open-gsd/gsd-core** as the active home. That repo is live: created 2026-05-22, last push 2026-10-12, about 10.4k stars. This happened before 2026-10-09, so it is an existing error, not a new event. The file currently presents an archived project as live. gstack (`garrytan/gstack`) is live: not archived, last push 2026-10-12.
- now: `[VERIFIED]` `gsd-build/get-shit-done` was archived by its owner on 2026-06-26 and is read-only. Its README ("GSD Has Moved") names **open-gsd/gsd-core** as the active home. That repo is live: created 2026-05-22, last push 2026-12-01, about 12.0k stars (11,957 on 2026-12-01). gstack (`garrytan/gstack`) is live: not archived, last push 2026-12-01, about 143k stars (143,118 on 2026-12-01).
- note: The GitHub API confirms get-shit-done has archived=true, last push 2026-05-31. This line sits as plain text in the middle of the "Notable skill collections" table. That ends the table early, so the "Vendor skills" row after it no longer renders as part of the table. A human should move this line below the table or turn it into a row.
- source: https://api.github.com/repos/open-gsd/gsd-core
- confidence: [VERIFIED]

### Plugin install scopes and claude.ai sync
- was: Installed to `~/.claude/plugins/`. Toggle on and off without touching project config. Orgs can sync plugin sets from claude.ai.
- now: Installed to `~/.claude/plugins/`. Each install has a scope: user (`enabledPlugins` in `~/.claude/settings.json`), project (`.claude/settings.json`, committed, so it turns on for collaborators) or local (`.claude/settings.local.json`). Plugins turned on for your claude.ai account or by your organization sync into Claude Code as `<name>@synced`.
- note: The old "without touching project config" is wrong for project scope. The current docs don't state the `~/.claude/plugins/` path, so it is kept and listed under Could not verify.
- source: https://code.claude.com/docs/en/discover-plugins
- confidence: [VERIFIED]

### Official catalog size and the quote's new location
- was: **Official** (`claude-plugins-official`, Anthropic-curated): `[VENDOR]` The official web catalog lists **342 plugins** (claude.com/marketplace/plugins header, 2026-10-12). Treat the number as drifting. The docs still say the catalog "changes often, so this page doesn't list it." The Anthropic-built vs. partner-built split (~33/~68) is no longer published anywhere primary; Anthropic's docs now say the catalog "changes often, so this page doesn't list it." Anthropic's own named plugins still include commit-commands, code-review, feature-dev, security-guidance, and the language-server plugins.
- now: **Official** (`claude-plugins-official`): `[VENDOR]` The web catalog header shows **554 plugins** with the "Works with" filter set to Claude and Claude Code (claude.com/marketplace/plugins, 2026-12-01; it showed 342 on 2026-10-12). Treat the number as drifting. Anthropic's docs say most official-marketplace plugins "come from partners and other authors rather than from Anthropic" and that the catalog "changes often, so this page doesn't list it." Anthropic's own named plugins include commit-commands, code-review, feature-dev, security-guidance, and the language-server plugins.
- note: The quote now lives on the Anthropic's-marketplaces docs page, not on discover-plugins. The jump from 342 to 554 probably reflects the 2026-11-23 claude.ai plugins merge, since the filter now includes "Claude". That cause is not confirmed. A third-party guide in search results gave 317 for 2026-11-27, but I couldn't trace it to a primary source (see Could not verify). The docs no longer name security-guidance as an Anthropic plugin; it is kept from the earlier verification.
- source: https://claude.com/marketplace/plugins
- confidence: [VENDOR]

### Caution line: the docs now show context-cost tooling
- was: **Caution:** installing plugins re-creates the MCP bloat problem one level up, since plugins can carry MCP servers. Check what a plugin bundles before installing.
- now: **Caution:** installing plugins re-creates the MCP bloat problem one level up, since plugins can carry MCP servers. Check what a plugin bundles before installing. The `/plugin` details pane lists what it **Will install**. For official-marketplace plugins opened by name, it also shows **Every turn** and **When invoked** token estimates. After install, `claude plugin details <name>` reports the plugin's **Always-on** token cost.
- source: https://code.claude.com/docs/en/discover-plugins
- confidence: [VERIFIED]

## Status changes
none found. obra/superpowers, open-gsd/gsd-core and garrytan/gstack are all live and not archived as of 2026-12-01. gsd-build/get-shit-done is still archived, and the file already says so.

## New entries

### Anthropic's community marketplace
- was: (absent)
- now: **Anthropic community marketplace:** `claude-community` (repo `anthropics/claude-plugins-community`) holds third-party plugins that their authors submitted to Anthropic. Add it with `/plugin marketplace add anthropics/claude-plugins-community` and install with `@claude-community`. Unlike `claude-plugins-official`, it does not auto-update by default.
- note: Belongs next to the "Community marketplaces" line. The docs also say the old `claude-code-plugins` marketplace in `anthropics/claude-code` is deprecated, and that `ralph-wiggum` was renamed `ralph-loop`.
- source: https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md
- confidence: [VERIFIED]
- why: This is an Anthropic-run, documented source of third-party plugins. The file lists community marketplaces and leaves out the first-party one.

### claude.ai merged Skills and Connectors into Plugins
- was: (absent)
- now: `[VERIFIED]` On claude.ai, one Plugins page replaced the separate Skills, Connectors and Plugins tabs in Nov 2026. Free, Pro, Max and Ultra have it now. Team rollout starts 2026-11-30 and Enterprise follows. "Skills will become packaged into Plugins," so an org that turns off Skills also blocks plugins in Claude Desktop.
- note: This may be a framing issue as well as a new fact. The file treats Skills and Plugins as separate layers, and on claude.ai they are now one surface. Claude Code still has standalone skills, so I didn't mark this NEEDS_HUMAN. A reviewer may want to revisit the section split.
- source: https://support.claude.com/en/articles/17740565-manage-plugins-skills-and-connectors-from-one-plugins-page
- confidence: [VERIFIED]
- why: It is a breaking admin-policy change and redraws how skills reach users.

### Skills served by MCP servers (beta) and the PreSkillShellCommand hook
- was: (absent)
- now: `[VERIFIED]` Claude Code 2.1.332 (2026-11-25) added skills from MCP servers (beta), shown as `server:skill` in the `/` menu. It also added a `PreSkillShellCommand` hook event that can refuse a skill's inline shell commands as it loads.
- note: This weakens the file's split of "MCP for external systems, Skills for everything else," because an MCP server can now ship skills. 2.1.331 also added `optionalDependencies` to plugin manifests.
- source: https://code.claude.com/docs/en/changelog
- confidence: [VERIFIED]
- why: It changes the MCP-vs-Skills boundary the file is built around, and it adds an enforcement hook that fits the file's "scripts/hooks over prose" principle.

## Could not verify

- **"Anthropic verified" badge on Superpowers and Langfuse-observability.** On 2026-10-12 the file recorded that neither had the badge. On 2026-12-01 the fetched detail pages for both reported "Anthropic verified." For Superpowers, the page summary also said the badge "appears … on the other listed plugins," so it may be page-wide chrome rather than a per-plugin mark. There is no clear winner, so mark both as `[DISPUTED]`.
- **"Made by Anthropic" on Frontend Design.** The 2026-12-01 fetch of claude.com/plugins/frontend-design found "Anthropic verified" but not "Made by Anthropic."
- **Install counts didn't change at all.** Frontend Design (1,134,112), Superpowers (1,009,371) and Langfuse-observability (575) show exactly the same figures as on 2026-10-12. Seven weeks with no change suggests the counts are frozen or cached on the page. They may no longer be live, so the "most-installed" ranking rests on stale data.
- **Third-party catalog count of 317 (2026-11-27).** This came from a search-result summary of an unnamed guide that I couldn't attribute to a URL. It conflicts with the 554 header on the primary catalog, which may count a wider set because of the "Works with: Claude" filter.
- **`~/.claude/plugins/` install path.** The current discover-plugins page describes scopes and settings files but never states this path.
- **"TrojanPony" campaign (reported 2026-11-26 by "AIR": fake copies of popular Claude Code skills and plugins on GitHub dropping a Windows password stealer).** Only secondary sources mention it: Gizmochina and Notebookcheck, and Notebookcheck returned 403. A targeted search found no primary report under that name. The only related primary-ish research was Island's "AgentBaiting/FakeGit" (peak April 2026), which included a fake clone of `ComposioHQ/awesome-claude-skills`. That predates the last verification. Worth a human check before adding a security note to the "Notable skill collections" table.
- **`[REPORTED]` third-party plugin count "reached the thousands by mid-2026".** Not re-searched this run.
- **Cross-agent portability (Codex, Cursor).** agentskills.io says the format is "supported by a large number of AI tools." I didn't fetch its client showcase to confirm the named agents.

## No longer relevant

- **Langfuse-observability** (`[VENDOR]` 575 installs): the file already calls its place in "Standouts" weak. Its install count hasn't changed since October and its badge status is now disputed. Delete it from Standouts.
- **Leftover reviewer notes in the Frontend Design item** ("So the claim that there is no primary count is wrong.", "The 'most-installed official-marketplace plugin' ranking is still consistently reported."): these are editing commentary, not reference content. Cut them when that item is next edited.

Sources:
- [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Discover plugins](https://code.claude.com/docs/en/discover-plugins)
- [Anthropic's marketplaces](https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md)
- [Claude Code changelog](https://code.claude.com/docs/en/changelog)
- [Plugins page help article](https://support.claude.com/en/articles/17740565-manage-plugins-skills-and-connectors-from-one-plugins-page)
- [claude.com marketplace](https://claude.com/marketplace/plugins)
- [agentskills.io](https://agentskills.io)
- [obra/superpowers API](https://api.github.com/repos/obra/superpowers), [open-gsd/gsd-core API](https://api.github.com/repos/open-gsd/gsd-core), [garrytan/gstack API](https://api.github.com/repos/garrytan/gstack), [gsd-build/get-shit-done API](https://api.github.com/repos/gsd-build/get-shit-done)
- [Gizmochina (TrojanPony, secondary)](https://www.gizmochina.com/2026/11/29/fake-claude-code-skills-and-plugins-stealing-passwords-and-github-credentials/), [Island AgentBaiting](https://www.island.io/blog/agentbaiting-how-800-fake-ai-skills-and-mcp-servers-delivered-malware)
