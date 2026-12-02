# Patch: skills-and-plugins.md
verified_against: 2026-12-02
searches_run: 4
verdict: CHANGED

## Changed

### Official catalog plugin count
- was: **Official** (`claude-plugins-official`): `[VENDOR]` The web catalog header shows **554 plugins** with the "Works with" filter set to Claude and Claude Code (claude.com/marketplace/plugins, 2026-12-01; it showed 342 on 2026-10-12). Treat the number as drifting. Anthropic's docs say most official-marketplace plugins "come from partners and other authors rather than from Anthropic" and that the catalog "changes often, so this page doesn't list it." Anthropic's own named plugins include commit-commands, code-review, feature-dev, security-guidance, and the language-server plugins.
- now: **Official** (`claude-plugins-official`): `[VENDOR]` The web catalog header shows **575 plugins** (claude.com/marketplace/plugins, 2026-12-02; 554 on 2026-12-01 with the "Works with" filter set to Claude and Claude Code, and 342 on 2026-10-12). Treat the number as drifting. Anthropic's docs say most official-marketplace plugins "come from partners and other authors rather than from Anthropic" and that the catalog "changes often, so this page doesn't list it." The plugins the docs name as Anthropic's own are `commit-commands`, `code-review`, `feature-dev`, and the language-server plugins.
- note: The 2026-12-02 fetch could not tell which "Works with" filter was applied, so 575 and 554 may not be counted the same way. I took security-guidance out of the docs-attributed list because the current docs page (plugins/anthropic-marketplaces) names only commit-commands, code-review, feature-dev and the LSP plugins. security-guidance stays in the Standouts list.
- source: https://claude.com/marketplace/plugins ; https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md
- confidence: [VENDOR]

### Superpowers badge dispute resolved; star count no longer rising
- was: `[VERIFIED]` ~331k GitHub stars (330,914 from the GitHub API on 2026-12-01; repo not archived, last push 2026-11-28, MIT). The figure is still rising, so quote it with its date. The official catalog lists Superpowers at `[VENDOR]` 1,009,371 installs (the same figure as on 2026-10-12). `[DISPUTED]` whether its detail page has the "Anthropic verified" badge: absent on 2026-10-12, reported present on 2026-12-01.
- now: `[VERIFIED]` ~331k GitHub stars (330,781 from the GitHub API on 2026-12-02, down slightly from 330,914 on 2026-12-01; repo not archived, last push 2026-11-28, MIT). Quote the figure with its date. The official catalog lists Superpowers at `[VENDOR]` 1,009,371 installs (the same figure as on 2026-10-12). `[VENDOR]` Its detail page showed the "Anthropic verified" badge on 2026-12-01 and 2026-12-02; it was absent on 2026-10-12.
- note: The badge question changes from a conflict to a change over time. Two fetches on 2026-12-02 placed the badge in the Superpowers header itself, not on related-plugin cards.
- source: https://api.github.com/repos/obra/superpowers ; https://claude.com/plugins/superpowers
- confidence: [VENDOR]

### Langfuse badge status
- was: **Langfuse-observability** — a tracing plugin made by Langfuse and listed in the official marketplace. It does not have the "Anthropic verified" badge. `[VENDOR]` 575 installs (2026-10-12). "Official" should mean "in the official marketplace," not "made by Anthropic."
- now: **Langfuse-observability** — a tracing plugin made by Langfuse and listed in the official marketplace. `[VENDOR]` Its detail page showed the "Anthropic verified" badge on 2026-12-02 (absent on 2026-10-12), so the badge does not mean Anthropic made it. `[VENDOR]` 575 installs (unchanged since 2026-10-12). "Official" should mean "in the official marketplace," not "made by Anthropic."
- note: Two separate fetches both said the badge is directly under the Langfuse title. The reviewer may want to check this in a browser, since it reverses the file's previous claim.
- source: https://claude.com/plugins/langfuse-observability
- confidence: [VENDOR]

## Status changes

### Agent Skills standard donated to the Agentic AI Foundation
- was: `[VERIFIED]` Anthropic launched Agent Skills on 2025-10-16 and published the format as an open standard on 2025-12-18 (now hosted at agentskills.io). By 2026 they are the recommended packaging for repeatable workflows, because of **progressive disclosure**:
- now: `[VERIFIED]` Anthropic launched Agent Skills on 2025-10-16 and published the format as an open standard on 2025-12-18 (hosted at agentskills.io). `[VENDOR]` On 2026-10-22 Anthropic donated the standard, its name and logo, the GitHub organization, and the agentskills.io domain to the Agentic AI Foundation (a Linux Foundation project); David Soria Parra and Mahesh Murag are lead maintainers. By 2026 they are the recommended packaging for repeatable workflows, because of **progressive disclosure**:
- note: This is a governance change, not a format change. agentskills.io still describes the same SKILL.md / scripts / references / assets layout and three-stage progressive disclosure. The source is Anthropic's own announcement, so the new clause is tagged [VENDOR].
- source: https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation
- confidence: [VENDOR]

## New entries

### Anthropic's community marketplace (`claude-community`)
- was: **Community marketplaces:** buildwithclaude.com, claudemarketplaces.com, aitmpl.com, Agensi. `[REPORTED]` third-party plugin count reached the thousands by mid-2026.
- now: **Community marketplaces:** `[VERIFIED]` Anthropic runs a separate community marketplace, `anthropics/claude-plugins-community` (install suffix `@claude-community`), for third-party plugins whose authors submitted them to Anthropic. It is not added by default: run `/plugin marketplace add anthropics/claude-plugins-community`, and auto-update is off for it. Independent directories: buildwithclaude.com, claudemarketplaces.com, aitmpl.com, Agensi. `[REPORTED]` third-party plugin count reached the thousands by mid-2026.
- note: A secondary report (aitoolly, 2026-08-27) dates its launch to late August 2026. That date is not confirmed by a primary source, so it is left out of the line.
- source: https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md
- confidence: [VERIFIED]
- why it clears the bar: it is a first-party marketplace with its own install suffix and different trust and auto-update defaults from `claude-plugins-official`, and readers will meet `@claude-community` install commands.

## Could not verify

- **Install counts look frozen.** On 2026-12-02 the detail pages for Frontend Design (1,134,112), Superpowers (1,009,371) and Langfuse Observability (575) show exactly the same figures as on 2026-10-12, seven weeks earlier. The catalog grew from 342 to 575 plugins in that time. The counters may be stale or cached, so the "most-installed" comparison in the Frontend Design item may no longer reflect current use. I found no source that explains this. Consider adding a caveat or marking these counts [DISPUTED].
- **security-guidance as an Anthropic-authored plugin.** The current Anthropic marketplaces doc does not name it among Anthropic's own plugins. I did not check who authored it in the `claude-plugins-official` repo.
- **Community directories (buildwithclaude.com, claudemarketplaces.com, aitmpl.com, Agensi).** A search for shutdowns found nothing, and claudemarketplaces.com had a listing updated 2026-11-11. I did not fetch the other three sites to confirm they are still up.
- **Security landscape.** Search returned vendor and researcher reports on malicious skills: Snyk ToxicSkills, the ClawHavoc/ClawHub campaign, a CSA note on SKILL.md context poisoning, and PromptArmor research on plugin hooks (via Red Hat, 2026-08-18). None is a primary Anthropic advisory dated after 2026-10-12, so none is proposed as a change. A human may want to add a sourced security note to the "Caution" paragraph.
- **Prompt-injection check.** Fetched pages contained only ordinary navigation and setup text ("Fetch the complete documentation index", "Authenticate with Context7 when prompted"). These were ignored and nothing was acted on.

## No longer relevant

none found

Sources:
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- https://code.claude.com/docs/en/discover-plugins
- https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md
- https://code.claude.com/docs/en/skills
- https://claude.com/marketplace/plugins
- https://claude.com/plugins/frontend-design
- https://claude.com/plugins/superpowers
- https://claude.com/plugins/langfuse-observability
- https://api.github.com/repos/obra/superpowers
- https://api.github.com/repos/open-gsd/gsd-core
- https://api.github.com/repos/garrytan/gstack
- https://api.github.com/repos/ComposioHQ/awesome-claude-skills
- https://api.github.com/repos/anthropics/skills
- https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation
- https://agentskills.io
- https://aitoolly.com/en/ai-news/article/2026-08-27-anthropic-launches-claude-plugins-community-marketplace-for-claude-cowork-and-claude-code-ecosystem
- https://claudemarketplaces.com/plugins/ling71671-open-claudecode
- https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/
- https://labs.cloudsecurityalliance.org/research/csa-research-note-skill-md-agent-context-poisoning-20260506
- https://developers.redhat.com/articles/2026/08/18/securing-claude-code-plug-ins-best-practices-repository-security
