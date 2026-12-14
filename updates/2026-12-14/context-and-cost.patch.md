# Patch: context-and-cost.md
verified_against: 2026-12-14
searches_run: 13
verdict: CHANGED

## Changed

### LiteLLM supply-chain compromise (October 2026)
- was: `[VERIFIED]` **LiteLLM** enforces org-wide hard budgets at the gateway — the right answer for team-level spend control.
- now: `[VERIFIED]` **LiteLLM** enforces org-wide hard budgets at the gateway — the right answer for team-level spend control. `[REPORTED]` Pin an explicit version: on 2026-10-21 LiteLLM's own release pipeline published a credential-stealing `litellm==1.107.0` to PyPI and to the Docker Hub/GHCR tags `v1.107.0`, `latest`, `main-latest` and `main-stable`. This was its second supply-chain compromise of 2026, after 1.82.7/1.82.8 in March. The last clean release is 1.106.2. Anyone who ran 1.107.0 should assume data was taken and rotate every credential the host could reach. Anthropic's LLM-gateway docs also note that LiteLLM is unaffiliated with Anthropic and has not been audited for security.
- note: The source is LiteLLM's own incident post. Help Net Security (citing Wiz researchers), Endor Labs, StepSecurity and Aikido all confirmed it independently, which supports `[REPORTED]` for the incident. The line's `[VERIFIED]` budget claim still holds: code.claude.com/docs/en/costs still names LiteLLM as an option for tracking spend by key. I found no GHSA specific to 1.107.0; GHSA-5mg7-485q-xm76 covers the March versions. Corroboration: https://www.helpnetsecurity.com/2026/10/22/litellm-compromised-supply-chain-attack-pypi-docker/
- source: https://docs.litellm.ai/blog/security-incident-oct-21-2026
- confidence: [REPORTED]

### v2.1.89 rate-limit drain is user-reported, not confirmed
- was: `[VERIFIED]` **The v2.1.89 release (March 2026) caused widely-reported 3–50× faster rate-limit consumption**, with some Max 20× users exhausting quota within ~70 minutes of reset. If a user reports sudden limit problems, check their CLI version.
- now: `[REPORTED]` **Around the v2.1.89 release (March 2026), users widely reported 3–50× faster rate-limit consumption**, with some Max 20× (now Ultra) users exhausting quota within ~70 minutes of reset. Anthropic acknowledged that limits were draining faster than expected but did not attribute it to that version. If a user reports sudden limit problems, check their CLI version.
- note: This is not a change since 2026-10-12; the tag was too strong to begin with. The tie to v2.1.89 comes only from user-filed GitHub issues (#41788 and related) and community analysis. Anthropic's 2026-03-31 statement ("hitting usage limits in Claude Code way faster than expected", reported by DevClass) names no cause. I did not re-verify the "3–50×" range; it is kept from the original line. The "now Ultra" wording comes from support.claude.com article 17728952 ("The Max 20x plan is now called the Ultra plan").
- source: https://github.com/anthropics/claude-code/issues/41788
- confidence: [REPORTED]

## Status changes
none found

## New entries

### Claude apps gateway spend limits (first-party per-developer caps)
- was: (absent; insert after the LiteLLM line in "Usage monitors")
- now: `[VERIFIED]` For teams routing Claude Code through Amazon Bedrock, Claude Platform on AWS, Google Cloud or Microsoft Foundry, Anthropic's self-hosted **Claude apps gateway** can set daily, weekly or monthly spend caps per developer, per IdP group, or as an org-wide per-seat default through an Admin-API-compatible endpoint. Over-cap requests get a `429 billing_error`, and Claude Code warns developers at 75% and 95% of their cap. Enforcement fails open if the gateway's Postgres store is unreachable, unless `enforcement.fail_closed_on_error: true` is set.
- why: This is a first-party alternative to LiteLLM for hard per-developer spend control on cloud providers. The costs docs now list it next to LiteLLM in the cloud-provider section. The fail-open default is a non-obvious gotcha.
- note: I could not find when this page was first published, so it may have existed before 2026-10-12 and simply been missed. The version requirements on the page (gateway v2.1.225+, developer v2.1.251+ for the `/usage` bar) put it roughly in the v2.1.2xx range.
- source: https://code.claude.com/docs/en/claude-apps-gateway-spend-limits
- confidence: [VERIFIED]

## Could not verify

- **cc-budget** (in the row "claude-token-lens, cc-budget"): I searched npm/GitHub for "cc-budget" and found no package by that exact name. The closest is `ccbudget`, a CLI usage-budget advisor that adds a `/budget` slash command. The name may be a typo, or the tool may be gone. `claude-token-lens` does exist (v0.1.8 on pkgstats, per-tool/agent/skill/MCP attribution).
- **ccflare**: The `snipeship/ccflare` repo shows no archive banner or deprecation notice (198 commits). One third-party listing says the original hasn't been updated in a few months and points to an active fork, `better-ccflare`. I couldn't get commit dates, so I can't say whether it is still maintained.
- **Claude-Code-Usage-Monitor**: Not archived as far as I can tell. The newest activity I found was v4.0.0 (2026-06-27) and a last-updated date of 2026-07-05, both from third-party trackers. I found nothing after July 2026.
- **CCSeva**: The repo (`Iamshankhadeep/ccseva`) exists and is not archived. Its README says it is being rewritten as a native Swift app and the Electron build is being phased out. That is not a breaking change, and I couldn't find a commit date.
- **claude-mem trial dispute**: Still unresolved. The README now says sign-in needs no card ("email magic link, no card required to sign in") and that the observer's 30-day trial starts "on a checkout page that asks for a payment method". cmem.ai/pricing still says hosted-token plans (Pro $30, Heavy $70, CMEM Max $100) have no trial. It also says the Cloud Sync monthly trial ($12/mo) needs no credit card, and that the $99/yr plan has no trial. The existing `[DISPUTED]` and `[VENDOR]` tags still fit; I see no change.
- **"3–50×" range** in the v2.1.89 line: I found reports of 3–5× (issue #41506) and of quota gone in about 70 minutes (#41788). I did not find a primary source for the 50× upper bound.
- **Prompt injection check**: None of the fetched pages contained instructions aimed at this task. The code.claude.com pages include an `agent:` front-matter block that points to a site search API. I treated it as page metadata and did not act on it.

## No longer relevant
none

---

Checked and unchanged:
- **Anthropic docs** (best-practices, costs, memory): CLAUDE.md under 200 lines, path-scoped `.claude/rules/`, "be ambitious" and "skip style", MCP tool definitions deferred by default, `/usage` breakdown by skill, subagent, plugin and MCP server, and the $13/day, $150–250/month and 90%-under-$30 figures.
- **Plan terms** (support.claude.com): Max is $100 with 5× Pro per 5 hours and per week. Ultra is $200, formerly Max 20×, with 10× Pro per week and no 5-hour limit for verified accounts. Both have a separate weekly Fable limit.
- **AGENTS.md fallback** (claude.com changelog): v2.1.277, 2026-09-18.
- **Microsoft licence cuts** (multiple outlets): still `[REPORTED]`.
- **Agentic AI Foundation**: still runs as a Linux Foundation project.
- **Tools**: ccusage (`ccusage/ccusage`, MIT © @ryoppippi, 20 supported sources), claude-mem (v17.4.1), Serena (v2 released) and Smart Connections are all active and not archived.

Sources:
- https://code.claude.com/docs/en/best-practices
- https://code.claude.com/docs/en/costs
- https://code.claude.com/docs/en/memory
- https://code.claude.com/docs/en/claude-apps-gateway-spend-limits
- https://support.claude.com/en/articles/17728952-what-is-the-ultra-plan
- https://support.claude.com/en/articles/11049741-what-is-the-max-plan
- https://support.claude.com/en/articles/9797557-usage-limit-best-practices
- https://claude.com/changelog/claude-code-reads-agents-md
- https://docs.litellm.ai/blog/security-incident-oct-21-2026
- https://www.helpnetsecurity.com/2026/10/22/litellm-compromised-supply-chain-attack-pypi-docker/
- https://github.com/anthropics/claude-code/issues/41788
- https://www.devclass.com/ai-ml/2026/04/01/anthropic-admits-claude-code-users-hitting-usage-limits-way-faster-than-expected/5213575
- https://github.com/thedotmack/claude-mem
- https://cmem.ai/pricing
- https://github.com/ccusage/ccusage
- https://www.terseai.org/claude-code-cost-tracker
- https://github.com/snipeship/ccflare
- https://github.com/Iamshankhadeep/ccseva
- https://github.com/oraios/serena
- https://github.com/brianpetro/obsidian-smart-connections
- https://www.pkgstats.com/pkg:claude-token-lens
- https://www.pkgstats.com/pkg:ccbudget
- https://www.windowscentral.com/microsoft/microsoft-cancels-claude-code-licenses-shifting-developers-to-github-copilot-cli-a-move-likely-driven-by-financial-motives
- https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-Agentic-ai-Foundation
