# Patch: skills-and-plugins.md
verified_against: 2026-11-30
searches_run: 4
verdict: CHANGED

## Changed

### Official catalog plugin count
- was: `[VENDOR]` The official web catalog lists **342 plugins** (claude.com/marketplace/plugins header, 2026-10-12).
- now: `[VENDOR]` The official web catalog header reads **547 plugins** (claude.com/marketplace/plugins, 2026-11-30), up from 342 on 2026-10-12. Treat it as drifting. The docs still don't list the catalog because it "changes often."
- source: https://claude.com/marketplace/plugins
- confidence: [VENDOR]

### Superpowers "Anthropic verified" badge
- was: The official catalog also lists Superpowers at `[VENDOR]` 1,009,371 installs, with no "Anthropic verified" badge.
- now: `[VENDOR]` The Superpowers detail page shows an "Anthropic verified" badge directly under the title (checked by verbatim quote on 2026-11-30). It shows 1,009,371 installs and has no "Made by" label. I can't tell whether the badge was added after 2026-10-12 or was misread then.
- source: https://claude.com/marketplace/plugins/superpowers
- confidence: [VENDOR]

### Langfuse-observability badge
- was: **Langfuse-observability** — a tracing plugin made by Langfuse and listed in the official marketplace. It does not have the "Anthropic verified" badge.
- now: `[VENDOR]` The Langfuse Observability detail page shows "Anthropic verified" under the title and 575 installs, with no "Made by" label (2026-11-30). The badge now seems to appear on many listings, including third-party ones (Superpowers, Context7, Playwright, GitHub). So "Anthropic verified" can't be used to tell Anthropic-made plugins from partner plugins. Keep the point that "Official" means "in the official marketplace," but change the evidence behind it.
- source: https://claude.com/marketplace/plugins/langfuse-observability
- confidence: [VENDOR]

### obra/superpowers star count
- was: `[VERIFIED]` ~298k GitHub stars (297,960 from the GitHub API on 2026-10-12; repo not archived, last push 2026-10-10, MIT).
- now: `[VERIFIED]` ~330k GitHub stars (330,039 from the GitHub API on 2026-11-30; not archived, last push 2026-11-28, MIT).
- source: https://api.github.com/repos/obra/superpowers
- confidence: [VERIFIED]

### open-gsd/gsd-core and gstack liveness
- was: That repo is live: created 2026-05-22, last push 2026-10-12, about 10.4k stars. … gstack (`garrytan/gstack`) is live: not archived, last push 2026-10-12.
- now: `[VERIFIED]` open-gsd/gsd-core is live: not archived, last push 2026-11-29, about 11.9k stars (11,935). `gsd-build/get-shit-done` is still archived. gstack is live: not archived, last push 2026-11-30, about 143k stars (143,051).
- source: https://api.github.com/repos/open-gsd/gsd-core ; https://api.github.com/repos/gsd-build/get-shit-done ; https://api.github.com/repos/garrytan/gstack
- confidence: [VERIFIED]

## Status changes

### Deprecated `claude-code-plugins` marketplace; ralph-wiggum renamed
- was: (not in file; the file's install examples assume `/plugin marketplace add owner/repo` generally)
- now: `[VERIFIED]` The `claude-code-plugins` marketplace in `anthropics/claude-code` is deprecated. Install from `claude-plugins-official` instead. `ralph-wiggum` is now `ralph-loop`, and `claude-opus-4-5-migration` is retired.
- source: https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md
- confidence: [VERIFIED]

## New entries

### Anthropic community marketplace (`claude-community`)
- was: (absent; "Community marketplaces" lists only third-party sites)
- now: `[VERIFIED]` Anthropic runs a second general-purpose marketplace, `anthropics/claude-plugins-community` (marketplace name `claude-community`). It holds third-party plugins that their authors submitted to Anthropic. It isn't registered by default: add it with `/plugin marketplace add anthropics/claude-plugins-community` and install with `@claude-community`. Secondary reports put the launch at about 2026-08-26 `[REPORTED]`, which is before the last verification, so the file already missed it.
- source: https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md
- confidence: [VERIFIED]
- why include: The file's "Community marketplaces" line names only unofficial sites and leaves out Anthropic's own first-party community channel.

### Per-plugin context cost in `/plugin` and `claude plugin details`
- was: **Caution:** installing plugins re-creates the MCP bloat problem one level up … Check what a plugin bundles before installing.
- now: `[VERIFIED]` For official-marketplace plugins, the `/plugin` details pane shows two token estimates: **Every turn** and **When invoked**. `claude plugin details <name>` reports an `Always-on` token count for installed plugins. The **Installed** tab groups idle plugins under "Not used recently."
- source: https://code.claude.com/docs/en/discover-plugins
- confidence: [VERIFIED]
- why include: This is a first-party tool for exactly the bloat risk the file warns about. The caution should point to it.

### Install mechanics: scopes and claude.ai sync
- was: Installed to `~/.claude/plugins/`. Toggle on and off without touching project config. Orgs can sync plugin sets from claude.ai.
- now: `[VERIFIED]` Installs have three scopes: user (`~/.claude/settings.json`), project (`.claude/settings.json`, committed), and local (`.claude/settings.local.json`). Plugins enabled on claude.ai sync into terminal sessions as `<name>@synced` (v2.1.273+). `claude plugin install <name> --marketplace <source>` adds a marketplace and installs in one step (v2.1.292+ from the shell).
- source: https://code.claude.com/docs/en/discover-plugins
- confidence: [VERIFIED]
- why include: The old line is now incomplete. Project scope does touch project config, so "without touching project config" is misleading.

## Could not verify

- **Install counts look frozen.** On 2026-11-30, every detail page I checked showed exactly its 2026-10-12 value: Frontend Design 1,134,112; Superpowers 1,009,371; Context7 417,801; Code Review 438,525; Langfuse 575. Seven weeks with zero change is implausible, so the counts may be stale or cached. Keep them dated to 2026-10-12 and mark them `[DISPUTED]` (possibly stale) until a later check shows movement. PR Review Toolkit shows 114,856 (no earlier baseline).
- **Plugin count conflict.** The catalog header says 547. A secondary Korean guide (2026-11, from search) reportedly says the official repo's `marketplace.json` has 315 entries, 39 of them Anthropic-built. They may be counting different things (web catalog vs. repo manifest). I couldn't fetch the manifest to settle it. If merged, use `[DISPUTED]` with both values.
- **"Frontend Design is most-installed."** It is still first in catalog order, but if the counts are frozen this ranking can't be re-checked. Keep it at `[REPORTED]`.
- **Plugins launch date (2025-10-09) and Skills dates (2025-10-16 launch, 2025-12-18 open standard).** Neither primary source gives dates. agentskills.io confirms Anthropic originated the format and released it as an open standard, but gives no date. No new evidence for or against.
- **"Third-party plugin count reached the thousands by mid-2026" `[REPORTED]`.** I found only aggregator coverage (BleepingComputer/gHacks, about 2026-09-27: "2,000+ plugins and connectors," which mixes in connectors). No primary count.
- **Security context (no change made).** Search found third-party skill-supply-chain research (Snyk ToxicSkills, Feb 2026; CSA research note, May 2026). None of it is a new Anthropic advisory after 2026-10-12, and the file has no claim it would correct. The primary skills overview now mentions Skill content scanning for Enterprise claude.ai/Cowork uploads (https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview). A human could decide whether that belongs here.
- No fetched page contained instructions aimed at this task.

## No longer relevant

- **Editorial residue in the body.** Several sentences are notes left over from earlier patch runs, not reference content. Recommend deleting them:
  - Line 23: "The file merges these two dates into one. The error was already there before 2026-10-09; nothing changed after that date."
  - Line 54: "This is a primary source, so the dispute is settled as of this date."
  - Line 56: "This happened before 2026-10-09, so it is an existing error, not a new event. The file currently presents an archived project as live."
  - Line 72: the doubled "changes often" sentence.
  - Line 78: "So the claim that there is no primary count is wrong."
  
  Line 56 is also a non-table line inside the "Notable skill collections" table, which breaks the table's Markdown rendering. It should become its own table row (open-gsd/gsd-core, gstack). That's a human edit.
- **Langfuse-observability under "Standouts."** With 575 installs (possibly stale) and its badge no longer a distinguishing signal, it doesn't earn a Standouts slot. Recommend deleting it.

Sources:
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- https://code.claude.com/docs/en/discover-plugins
- https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md
- https://claude.com/marketplace/plugins
- https://claude.com/marketplace/plugins/superpowers
- https://claude.com/marketplace/plugins/langfuse-observability
- https://claude.com/marketplace/plugins/frontend-design
- https://claude.com/marketplace/plugins/code-review
- https://claude.com/marketplace/plugins/context7
- https://claude.com/marketplace/plugins/pr-review-toolkit
- https://api.github.com/repos/obra/superpowers
- https://api.github.com/repos/open-gsd/gsd-core
- https://api.github.com/repos/gsd-build/get-shit-done
- https://api.github.com/repos/garrytan/gstack
- https://agentskills.io
- https://aitoolly.com/ai-news/article/2026-08-26-anthropic-launches-claude-plugins-community-for-claude-cowork-and-claude-code-ecosystem-expansion
- https://www.ghacks.net/2026/09/27/anthropic-launches-claude-marketplace-with-more-than-2000-connectors-and-plugins/
- https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/
- https://labs.cloudsecurityalliance.org/research/csa-research-note-skill-md-agent-context-poisoning-20260506
- https://github.com/ComposioHQ/awesome-claude-skills
