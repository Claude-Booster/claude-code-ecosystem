# Patch: evidence-ledger.md
verified_against: 2026-12-01
searches_run: 21
verdict: CHANGED

## Changed

### Default model row in Known fabrications
- was: Stale. Defaults are plan-dependent; Opus 5 or Sonnet 5 depending on tier.
- now: Stale. Opus 5.5 is the default on Pro, Max, Ultra, Team, Enterprise, the Anthropic API, Claude Platform on AWS, Bedrock and Google Cloud (Claude Code v2.1.280+); Microsoft Foundry defaults to Sonnet 5.5.
- note: The model-config page now says the old split (Pro/Team Standard on Sonnet 5, the other tiers on Opus 5) applied only before v2.1.280. Defaults now differ by provider, not by plan.
- source: https://code.claude.com/docs/en/model-config
- confidence: [VERIFIED]

### Current Sonnet row in Known fabrications
- was: Stale. Sonnet 5 since 2026-06-30.
- now: Stale. Sonnet 5.5 since 2026-09-28; Sonnet 5 shipped 2026-06-30.
- note: The `sonnet` alias resolves to Sonnet 5.5 on the Anthropic API from v2.1.284 (model-config version history). The release date comes from news coverage (https://thenewstack.io/claude-sonnet-55-launch/, https://decrypt.co/379482/anthropic-claude-sonnet-5.5-release). It also matches the deprecations page's "not sooner than September 28, 2027" retirement floor.
- source: https://code.claude.com/docs/en/model-config
- confidence: [VERIFIED]

### Model lineup source description
- was: Model lineup, pricing, and plan-dependent defaults (Claude Code model-config docs)
- now: Model lineup and provider-dependent defaults (Claude Code model-config docs); per-token pricing (Anthropic pricing docs)
- note: The model-config page no longer lists dollar prices. It says prices appear only in the `/model` picker on the Anthropic API. Pricing now comes from platform.claude.com/docs/en/about-claude/pricing.
- source: https://code.claude.com/docs/en/model-config
- confidence: [VERIFIED]

### Model releases and pricing
- was: Opus 5 release 2026-07-24 at $5/$25; Sonnet 5 release 2026-06-30 at $2/$10, made permanent 2026-08-10
- now: Opus 5 release 2026-07-24 at $5/$25; Sonnet 5 release 2026-06-30 at $2/$10, made permanent 2026-08-10; Opus 5.5 release 2026-09-22 at $4/$20; Sonnet 5.5 release 2026-09-28 at $2/$10; Haiku 5.5 release 2026-10-07 at $0.10/$0.50 for prompts up to 100K tokens ($0.50/$2.50 above); Fable 5.2 release 2026-11-09 at $8/$40
- note: All prices come from the official pricing page. The release dates come from news coverage (TechRepublic, The New Stack, 9to5Mac). Each matches the deprecations page's one-year "not sooner than" retirement floor. Opus 5.5 and Sonnet 5.5 cache reads cost 0.05x the base input price. Opus 5.5 fast mode costs $8/$40. Opus 5.5 and Haiku 5.5 were already out before the 2026-10-12 snapshot, so that snapshot was already stale on model names.
- source: https://platform.claude.com/docs/en/about-claude/pricing
- confidence: [VERIFIED]

### Enterprise provider paths
- was: Supported enterprise paths: Bedrock, Vertex AI, Claude Platform on AWS, Microsoft Foundry, LLM gateways
- now: Supported enterprise paths: Amazon Bedrock (including Mantle), Google Cloud's Agent Platform (formerly Vertex AI), Claude Models on Google Cloud (Anthropic managed), Claude Platform on AWS, Microsoft Foundry, LLM gateways, self-hosted Claude apps gateway
- note: The docs now use "Google Cloud's Agent Platform", but the doc page is still `google-vertex-ai.md`. "Claude Models on Google Cloud (Anthropic managed)" and the Claude apps gateway are listed as separate paths in model-config and costs.
- source: https://code.claude.com/docs/en/model-config
- confidence: [VERIFIED]

### Third-party framework policy
- was: 2026-04-04 policy blocking Pro/Max subscriptions with third-party agent frameworks
- now: 2026-04-04 enforcement blocking Pro/Max subscriptions in third-party agent frameworks, superseded 2026-06-15 by a separate programmatic usage budget (Agent SDK, `claude -p`, third-party tools) funded by a monthly credit equal to the subscription fee, billed at API rates, no rollover [REPORTED]
- note: The 2026-04-04 claim is no longer the current policy. This happened before the last verification, so the snapshot missed it. The source is The Register's reporting of Anthropic's announcement; I did not fetch an Anthropic primary page, so the confidence is downgraded from the Verified section.
- source: https://www.theregister.com/ai-ml/2026/05/14/anthropic-tosses-agents-into-the-api-billing-pool/5240748
- confidence: [REPORTED]

### CVE list
- was: **CVEs:** CVE-2025-59536 (malicious hooks via repo `.claude/settings.json`), CVE-2026-21852 (API key exfiltration via `ANTHROPIC_BASE_URL`).
- now: **CVEs:** CVE-2025-59536 (malicious hooks via repo `.claude/settings.json`), CVE-2026-21852 (API key exfiltration via `ANTHROPIC_BASE_URL`), CVE-2026-88968 (macOS Edit-tool TOCTOU symlink race letting code inside the Bash sandbox write outside the workspace, CVSS 8.8, fixed in v2.1.251, published 2026-11-09).
- note: This comes from the GitLab advisory database entry, which references GHSA-5xjx-9qx6-jcrv. I did not fetch the GitHub advisory itself.
- source: https://advisories.gitlab.com/npm/@anthropic-ai/claude-code/CVE-2026-88968/
- confidence: [REPORTED]

### Serena star range
- was: ~19k–24k depending on snapshot
- now: ~19k–32k depending on snapshot
- note: GitHub showed 31.9k on 2026-12-01. Also, the Serena application is now GPL-3.0-or-later; only `src/solidlsp` is still MIT. That matters if the bundle ever recommends Serena for proprietary redistribution.
- source: https://github.com/oraios/serena
- confidence: [DISPUTED]

### superpowers star values
- was: 94k / 232k (v6.0 release notes) / ~288k
- now: 94k / 232k (v6.0 release notes) / ~288k / ~331k (GitHub, 2026-12-01)
- source: https://github.com/obra/superpowers
- confidence: [DISPUTED]

### Augment claim scoping
- was: **Augment:** #1 on SWE-Bench Pro. Self-reported.
- now: **Augment:** #1 on SWE-Bench Pro (Auggie 51.8% on the 731-task public set, February 2026, all top agents on Opus 4.5). Self-reported; current standing not re-confirmed.
- note: Without a date the claim reads as current, which it may no longer be. Scale's public leaderboard page I found shows an older snapshot and doesn't confirm the 51.8% figure.
- source: https://augmentcode.com/blog/auggie-tops-swe-bench-pro
- confidence: [VENDOR]

## Status changes

### Model retirements
- was: **Dated status changes:** Claude Code v2.1.277 AGENTS.md support (2026-09-18); v2.1.89 rate-limit consumption regression (March 2026); BloopAI shutdown (2026-04-10); Gemini CLI individual retirement (2026-06-18); Roo Code archived (May 2026); Factory $200M at $5B (2026-09-15); Cursor acquires Graphite (Dec 2025); Cowork GA (2026-04-09); Channels (2026-03-20, iMessage 2026-03-26).
- now: **Dated status changes:** Claude Code v2.1.277 AGENTS.md support (2026-09-18); v2.1.89 rate-limit consumption regression (March 2026); BloopAI shutdown (2026-04-10); Gemini CLI individual retirement (2026-06-18); Roo Code archived (May 2026); Factory $200M at $5B (2026-09-15); Cursor acquires Graphite (Dec 2025); Cowork GA (2026-04-09); Channels (2026-03-20, iMessage 2026-03-26); Sonnet 4.5 retired on Anthropic-operated platforms (2026-11-30, still available deprecated on Bedrock `bedrock-runtime`); Opus 4.5 deprecated 2026-11-23, retiring 2027-01-22.
- note: Sonnet 4.5 retiring matters for Claude Code. Before v2.1.332, the `sonnet` alias, and the Foundry default model, resolved to Sonnet 4.5 on Agent Platform and Foundry, so unpinned older installs there now fail. I also re-checked the other items on this line: AGENTS.md in v2.1.277, Roo Code archived 2026-05-15, Gemini CLI retired 2026-06-18, and Graphite still running as its own product under Cursor. All still hold.
- source: https://platform.claude.com/docs/en/about-claude/model-deprecations
- confidence: [VERIFIED]

## New entries

### Fabrication row: 5.0 models as current
- was: n/a (new row in Known fabrications table)
- now: | "Opus 5 / Sonnet 5 are the current models" | Stale. Opus 5.5 (2026-09-22), Sonnet 5.5 (2026-09-28), Haiku 5.5 (2026-10-07). Fable 5.2 (2026-11-09) is the top tier but is never the default. |
- note: Why include it: the 2026-10-12 snapshot itself stated this stale claim, so content farms copying from that period will repeat it.
- source: https://code.claude.com/docs/en/model-config
- confidence: [VERIFIED]

### Fable tier and the `best` alias
- was: n/a (new item under Anthropic official)
- now: Fable tier (Fable 5.2, `claude-fable-5-2`) sits above Opus. No Fable model is the default on any plan or provider, Fable usage can bill to usage credits, and since v2.1.321 the `best` alias resolves to the same model as `opus`, not Fable
- note: Why include it: the file never mentions Fable, yet it is the top tier, and `best` used to point to Fable. Users assuming `best` means Fable, or that Fable is included in their plan, will get billing and model facts wrong.
- source: https://code.claude.com/docs/en/model-config
- confidence: [VERIFIED]

## Could not verify

- **Self-hosted runner beta for Team/Enterprise:** Searches turned up a product Anthropic calls "self-hosted environments", which moves Claude Code cloud sessions onto customer servers. It was announced 2026-08-06 as a public beta for Team/Enterprise, off by default and not available with ZDR. That may be what this line means, or the line may be a mislabel. I did not fetch the docs page (code.claude.com/docs/en/self-hosted-environments), so I left the line unchanged. No GA announcement found.
- **Sonnet 5 "made permanent 2026-08-10":** The pricing page confirms $2/$10 is now the standard price and that the planned 2026-09-01 increase was cancelled. It gives no announcement date, so the 2026-08-10 date is unconfirmed.
- **Rate limits and plan terms (none currently in the file):** Secondary sources say Anthropic raised 5-hour limits on Pro, Max and Team when Opus 5.5 launched on 2026-09-22, with a saveable limit reset. They also say standard weekly Claude Code limits rose 25% permanently from 2026-09-14, after a temporary 50% boost that ran 2026-05-13 to 2026-08-31. I found no Anthropic primary page with the figures. A human should decide whether this belongs in the bundle.
- **Factory $200M at $5B (2026-09-15):** Sacra, Dealroom and Crypto Briefing support it. I found no Factory primary announcement, and an undated City AM piece reports a Blackstone-backed valuation above $3.5bn. Not contradicted outright, but supported only by aggregators.
- **Official marketplace ~100 curated:** The only number I found is third-party (~101 plugins as of May 2026, Atlas research page), which is consistent with the file. Anthropic publishes no official count.
- **Code review benchmarks:** No new Greptile, CodeRabbit or Bugbot benchmark dated after 2026-10-12. The Bugbot ~95.95% precision figure traces to Signal65 (March 2026). Other studies give very different numbers (Martian: Bugbot 68.9% precision; Augment: 60%), which backs the file's advice to explain the trade-off rather than rank tools.
- **Ruflo:** Still active; it is the renamed claude-flow (renamed around Feb 2026). I found no independent reproduction of the 84.8% SWE-bench or 75% savings claims. It stays vendor-only.
- **Prompt injection:** None of the fetched pages contained instructions aimed at AI agents.

## No longer relevant

none found

---

**Summary:** The file is out of date mainly on models. It names Opus 5 and Sonnet 5 as current, but Opus 5.5, Sonnet 5.5 and Haiku 5.5 had already shipped before the 2026-10-12 snapshot, and Fable 5.2 followed on 2026-11-09. It also describes defaults as plan-dependent, when they now depend only on the provider. The 2026-04-04 third-party framework claim was replaced by a separate programmatic budget on 2026-06-15. Other changes: Sonnet 4.5 retired on 2026-11-30 and a new CVE was published on 2026-11-09. I found no dead tool presented as live. The verdict is CHANGED rather than NEEDS_HUMAN because the file's structure still fits.

Sources:
- [Claude Code model-config docs](https://code.claude.com/docs/en/model-config)
- [Claude Code costs docs](https://code.claude.com/docs/en/costs)
- [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- [Anthropic model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations)
- [The Register: programmatic usage budget](https://www.theregister.com/ai-ml/2026/05/14/anthropic-tosses-agents-into-the-api-billing-pool/5240748)
- [GitLab advisory CVE-2026-88968](https://advisories.gitlab.com/npm/@anthropic-ai/claude-code/CVE-2026-88968/)
- [oraios/serena](https://github.com/oraios/serena)
- [obra/superpowers](https://github.com/obra/superpowers)
- [Augment: Auggie tops SWE-bench Pro](https://augmentcode.com/blog/auggie-tops-swe-bench-pro)
- [The New Stack: Sonnet 5.5 launch](https://thenewstack.io/claude-sonnet-55-launch/)
- [Decrypt: Sonnet 5.5 release](https://decrypt.co/379482/anthropic-claude-sonnet-5.5-release)
- [TechRepublic: Opus 5.5](https://www.techrepublic.com/article/news-anthropic-claude-opus-5-5-pricing-performance/)
- [9to5Mac: Fable 5.2](https://9to5mac.com/2026/11/09/anthropic-upgrades-claude-with-new-fable-5-2-model-details-here/)
- [Google Developers Blog: Gemini CLI to Antigravity CLI](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/)
- [Simon Willison: AGENTS.md support, 2026-09-18](https://simonwillison.net/2026/Sep/18/thariq-shihipar/)
