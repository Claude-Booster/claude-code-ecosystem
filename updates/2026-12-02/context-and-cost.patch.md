# Patch: context-and-cost.md
verified_against: 2026-12-02
searches_run: 12
verdict: CHANGED

## Changed
### claude-mem CMEM Pro price no longer disputed
- was: auto-captures sessions, compresses, injects into future sessions
- now: auto-captures sessions, compresses, injects into future sessions
- note: The `was`/`now` pair above is a placeholder. The change is in the Note cell of the same row and is given in the next block. Ignore this block on merge.
- source: https://cmem.ai/pricing
- confidence: [VENDOR]

### claude-mem Note cell: price resolved by vendor pricing page
- was: `[VERIFIED]` Still active and not archived (v17.x). The installer asks for a browser sign-in and offers a 30-day trial of the hosted "CMEM Pro" observer, on a checkout page that asks for a payment method. The README calls cloud sync to cmem.ai opt-in. The README endorses a third-party crypto token ($CMEM). For a privacy-sensitive repo, warn the user that the install flow pushes toward hosted services, and point to the local observer (`--provider host`). `[DISPUTED]` CMEM Pro price: $30/mo in the v13.14.0 release note (v17.0.2 notes also cite a "$30/month hosted plan"), $20/mo or $199/yr on a third-party listing.
- now: `[VERIFIED]` Still active and not archived (v17.x). The installer asks for a browser sign-in and offers a 30-day trial of the hosted "CMEM Pro" observer, on a checkout page that asks for a payment method. The README calls cloud sync to cmem.ai opt-in. The README endorses a third-party crypto token ($CMEM). For a privacy-sensitive repo, warn the user that the install flow pushes toward hosted services, and point to the local observer (`--provider host`). `[VENDOR]` cmem.ai's pricing page lists hosted-token plans Pro $30/mo, Heavy $70/mo and CMEM Max $100/mo, all paid from day one with no trial. Cloud Sync is a separate plan at $12/mo with a 30-day trial, or $99/yr. The page lists no $20/mo or $199/yr option.
- note: The vendor's own pricing page is the primary source for its prices. It matches the $30/mo figure from the release notes and does not list the $20/$199 figure from the third-party listing, so the [DISPUTED] tag is replaced with [VENDOR]. Repo checked 2026-12-02: not archived, README badge shows 17.2.0, so "v17.x" still holds. There is a trial-terms conflict, recorded under Could not verify.
- source: https://cmem.ai/pricing
- confidence: [VENDOR]

## Status changes
none found

## New entries
### Claude apps gateway per-developer spend caps
- was: none. This is a new paragraph to go directly after the LiteLLM line in "Usage monitors".
- now: `[VERIFIED]` Anthropic's self-hosted **Claude apps gateway** enforces per-developer spend caps (daily, weekly or monthly; per user, per IdP group or org-wide default). Once a developer is over a cap, it returns `429` until an admin raises the cap or the period resets. It works in front of Bedrock, Google Cloud's Agent Platform and Foundry, and Claude Code shows the cap in `/usage` and warns at 75% and 95%. It is a first-party alternative to LiteLLM for hard team spend limits.
- note: Anthropic's costs page now lists the gateway alongside OpenTelemetry and LiteLLM for per-user attribution on cloud providers. It also says LiteLLM "is unaffiliated with Anthropic and has not been audited for security."
- source: https://code.claude.com/docs/en/claude-apps-gateway-spend-limits
- confidence: [VERIFIED]
- argument: The "Rate limits and spend" and LiteLLM lines cover team-level hard budgets. A documented, first-party gateway with per-developer caps belongs in that category and is now the vendor-documented answer for cloud-provider deployments.

## Could not verify
- **claude-mem trial terms.** The README says choosing the claude-mem observer at install starts a "30 Day Free Trial" that asks for a payment method. cmem.ai/pricing says every hosted-token plan, Pro included, is "paid from day one" with no trial, and only Cloud Sync has a 30-day trial. I can't tell whether the installer trial is for CMEM Pro or for Cloud Sync. Mark "offers a 30-day trial of the hosted 'CMEM Pro' observer" as [DISPUTED]. Sources: https://github.com/thedotmack/claude-mem, https://cmem.ai/pricing
- **"Initialize in subdirectories, not repo root, for large monorepos".** The current best-practices page has no such guidance. It says `/init` generates a starting CLAUDE.md and that you should then mostly remove lines. The guidance may live on a separate large-codebase page that I did not find or fetch. Source checked: https://code.claude.com/docs/en/best-practices
- **The context-window framing in line 31.** The best-practices page now has a "What you can stop doing" table that retires "The context window is your main constraint, manage it aggressively", because most current models have a 1M-token window and compaction is automatic. It still says every CLAUDE.md line costs attention and that `/clear` is worthwhile. The file's claim that window crowding is "the mechanism behind most 'Claude got worse partway through' reports" has no source on either primary page. A reviewer should decide whether to keep it under [VERIFIED].
- **Model-routing guidance (efficiency list item 2).** Two Anthropic pages disagree. The costs page says "Sonnet handles most coding tasks well… Reserve Opus for complex architectural decisions." The best-practices page says the default "Opus 5.5 handles most coding well and Sonnet costs less on routine work," with Haiku for simple subagents and Fable via `/model fable`. Both are primary sources with no clear winner, so I'm not changing the item. https://code.claude.com/docs/en/costs, https://code.claude.com/docs/en/best-practices
- **Terse.** It is still listed by its vendor at a 30-day trial then $4.99/mo on macOS and Windows. The vendor page says the spend ceiling works by sending SIGSTOP/SIGTERM before the next call. The only verification on offer is the vendor's own benchmark harness. No independent check was found, so [VENDOR] stays. https://www.terseai.org/claude-code-cost-tracker
- **Claude-Code-Usage-Monitor.** The latest release I found is v4.0.0 (2026-06-27), via secondary listings. There are no signs it was archived, but I did not open the GitHub releases page directly.
- **ccflare.** The snipeship/ccflare repo is not archived, but a third-party listing says it has not been updated "in a few months", and the actively maintained fork is tombii/better-ccflare. A reviewer may want to point to the fork. I did not change this because there is no archive or rename notice.
- **Ultra "formerly Max 20×".** The help article confirms $200, "10 times the Pro plan's usage every week", no five-hour limit for verified accounts, a temporary limit for unverified ones, and a separate weekly Fable limit. The rename from Max 20× and the claim that Max has its own weekly Fable limit appear only in third-party coverage, not in the Ultra article. https://support.claude.com/en/articles/17728952-what-is-the-ultra-plan
- **Prompt injection.** No fetched page contained instructions aimed at the agent.

## No longer relevant
- **The v2.1.89 rate-limit regression (March 2026).** Current CLI versions are past v2.1.330 per the commands reference. Advice to check for a version from eight months ago is unlikely to apply to anyone reporting limit problems today. Recommend deleting it or shrinking it to one historical clause.
