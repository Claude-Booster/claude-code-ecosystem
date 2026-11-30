# Patch: evidence-ledger.md
verified_against: 2026-11-30
searches_run: 14
verdict: CHANGED

Note for reviewer: Opus 5.5 (2026-09-22), Sonnet 5.5 (2026-09-28) and Haiku 5.5 (2026-10-07) all came out before the file's `last_verified: 2026-10-12`. The 2026-10-12 snapshot was already out of date on models when it was stamped. Fable 5.2 came out after it (2026-11-09).

## Changed

### Default model — fabrication table row 1
- was: `| "Opus 4.8 is the default model" | Stale. Defaults are plan-dependent; Opus 5 or Sonnet 5 depending on tier. |`
- now: `| "Opus 4.8 is the default model" | Stale. Since Claude Code v2.1.280 the default is Opus 5.5 on Pro, Max, Ultra, Team, Enterprise, the Anthropic API, Claude Platform on AWS, Bedrock, Google Cloud's Agent Platform and Claude Models on Google Cloud (Anthropic managed). Microsoft Foundry defaults to Sonnet 5.5. Defaults now depend on the provider, not the plan. |` [VERIFIED]
- source: https://code.claude.com/docs/en/model-config
- confidence: [VERIFIED]

### Current Sonnet — fabrication table row 2
- was: `| "Sonnet 4.6 is the current Sonnet" | Stale. Sonnet 5 since 2026-06-30. |`
- now: `| "Sonnet 4.6 is the current Sonnet" | Stale on the Anthropic API, where the current model is Sonnet 5.5 (v2.1.284+, released 2026-09-28). Partly true elsewhere: the \`sonnet\` alias still resolves to Sonnet 4.6 on Claude Platform on AWS, Sonnet 4.5 on Bedrock, and Sonnet 5 on Mantle alone. |` [VERIFIED for alias mapping; release date [REPORTED]]
- source: https://code.claude.com/docs/en/model-config ; release date: https://unite.ai/anthropic-releases-claude-sonnet-5-5-at-unchanged-sonnet-5-pricing
- confidence: [VERIFIED]

### "Plan-dependent defaults" in verified sources
- was: `- Model lineup, pricing, and plan-dependent defaults (Claude Code model-config docs)`
- now: `- Model lineup, pricing, and provider-dependent defaults (Claude Code model-config docs). All subscription plans and the API default to Opus 5.5. Only Microsoft Foundry differs (Sonnet 5.5).` [VERIFIED]
- source: https://code.claude.com/docs/en/model-config
- confidence: [VERIFIED]

### Current model lineup and pricing
- was: `- Opus 5 release 2026-07-24 at $5/$25; Sonnet 5 release 2026-06-30 at $2/$10, made permanent 2026-08-10`
- now: keep that line as history and add: `- Current lineup (API): Fable 5.2 $8/$40, Opus 5.5 $4/$20, Sonnet 5.5 $2/$10, Haiku 5.5 $0.10/$0.50 for prompts up to 100K tokens and $0.50/$2.50 above that. Cache reads are 0.05x on Opus 5.5 and Sonnet 5.5, and 0.025x on Fable 5.1 and 5.2. All four have a 1M context window and 128K max output.` [VERIFIED]. Release dates: Opus 5.5 2026-09-22, Sonnet 5.5 2026-09-28, Haiku 5.5 2026-10-07, Fable 5.2 2026-11-09 [REPORTED].
- source: https://platform.claude.com/docs/en/about-claude/pricing ; https://platform.claude.com/docs/en/about-claude/models/overview ; dates: https://techcrunch.com/2026/09/22/anthropic-releases-opus-5-5-with-lower-prices-and-fable-level-performance/ , https://9to5mac.com/2026/11/09/anthropic-upgrades-claude-with-new-fable-5-2-model-details-here/ , https://venturebeat.com/ai/anthropic-launches-claude-haiku-5-5-with-90-api-price-reduction-matching-gpt-6-luna/
- confidence: [VERIFIED] (prices); [REPORTED] (dates)

### Enterprise paths naming
- was: `- Supported enterprise paths: Bedrock, Vertex AI, Claude Platform on AWS, Microsoft Foundry, LLM gateways`
- now: `- Supported enterprise paths: Amazon Bedrock (including the Mantle endpoint), Google Cloud's Agent Platform (Gemini Enterprise Agent Platform, formerly Vertex AI, renamed 2026-04-22), Claude Models on Google Cloud (Anthropic managed), Claude Platform on AWS, Microsoft Foundry, LLM gateways, Claude apps gateway` [VERIFIED]
- source: https://code.claude.com/docs/en/model-config ; https://code.claude.com/docs/en/costs ; rename date: https://www.theregister.com/2026/04/22/google_enterprise/
- confidence: [VERIFIED] (doc naming); [REPORTED] (rename date)

### obra/superpowers star counts
- was: `| \`obra/superpowers\` stars | 94k / 232k (v6.0 release notes) / ~288k | Say "one of the largest community skill collections." Don't pick a number. |`
- now: `| \`obra/superpowers\` stars | 94k / 232k / ~288k / ~298k (Star History, 2026-10-12) / ~319k (single secondary report, 2026-11-17) | Unchanged guidance: don't pick a number. |` [DISPUTED]
- source: https://www.star-history.com/obra/superpowers ; https://blockchain.news/news/obra-superpowers-github-trending
- confidence: [DISPUTED]

## Status changes

### Cursor (Anysphere) acquired by SpaceX
- was: `Cursor acquires Graphite (Dec 2025)`. The file lists Cursor only as an acquirer.
- now: SpaceX agreed to acquire Anysphere/Cursor in an all-stock deal valued at about $60B, and reports say the deal has formally closed. The closing date conflicts across sources: one says it was announced 2026-08-14, another expected close in Q3 2026. Cite it as "SpaceX-owned" with no close date. This predates 2026-10-12 but is missing from the file. [REPORTED]
- source: https://thenextweb.com/news/spacex-cursor-acquisition-official-60-billion ; https://news.crunchbase.com/ma/spcx-acquires-ai-coding-cursor-largest-startup-ma-deal-2026/
- confidence: [REPORTED]

### Claude subscription plans renamed
- was: `2026-04-04 policy blocking Pro/Max subscriptions with third-party agent frameworks`. The file assumes the old Max 5x / Max 20x naming.
- now: the plans are now Free, Pro ($20), Max ($100, 5x Pro), and Ultra ($200: no 5-hour limit for verified accounts, weekly cap 10x Pro). Ultra replaced Max 20x, and plain "Max" now means the old Max 5x. Any older reference to "Max" is ambiguous. [VERIFIED] for current plans. The changeover date is [DISPUTED]: 2026-10-30 vs. Nov 1–2 across secondary sources.
- source: https://claude.com/pricing ; https://code.claude.com/docs/en/costs ; date: https://www.buildmvpfast.com/blog/claude-max-plan-changes-ultra-5-hour-limit-2026
- confidence: [VERIFIED] (plans); [DISPUTED] (date)

### Sonnet 4.5 retires on Agent Platform and Foundry, 2026-11-30
- was: (absent)
- now: Sonnet 4.5 retires on Google Cloud's Agent Platform and Microsoft Foundry on November 30, 2026. On Claude Code before v2.1.332, the `sonnet` alias (and Foundry's default model) resolves to Sonnet 4.5, so requests break after that date unless you upgrade or pin a model. [VERIFIED]
- source: https://code.claude.com/docs/en/model-config
- confidence: [VERIFIED]

## New entries

### Fable / Mythos model line
- now: Claude Fable 5.2 (`claude-fable-5-2`, $8/$40, 1M context, 2026-11-09) is Anthropic's top tier above Opus, available through the `fable` alias in Claude Code v2.1.321+. Claude Mythos 5.2 is the same model without the cybersecurity and biology safeguards, limited to verified organizations. Fable is not the default on any plan. Since v2.1.321, `best` maps to `opus`, not `fable`. [VERIFIED]
- source: https://platform.claude.com/docs/en/about-claude/models/overview ; https://code.claude.com/docs/en/model-config ; date: https://sdtimes.com/ai/anthropic-introduces-claude-fable-5-2-mythos-5-2/
- confidence: [VERIFIED] (lineup, price, aliases); [REPORTED] (date)
- why: this file exists to flag invented model names. "Fable" and "Mythos" are real names that a reader could easily mistake for fabrications, and the file never mentions them.

### CVE-2026-88968
- now: CVE-2026-88968 is a TOCTOU race in Claude Code's Edit tool on macOS. Code running inside the Bash sandbox can swap in a symlink and get writes outside the workspace. CVSS 8.8, fixed in v2.1.251, published 2026-11-09. [VERIFIED]
- source: https://advisories.gitlab.com/npm/@anthropic-ai/claude-code/CVE-2026-88968/
- confidence: [VERIFIED]
- why: it is high severity, published after the last verification, and fits the file's existing CVE list (repo-borne attack vector, same class as CVE-2025-59536).

### Claude Models on Google Cloud (Anthropic managed)
- now: this is a GA deployment option where Anthropic is the data processor, billing goes through a Google Cloud invoice, and the full Claude Platform feature set is available. It is separate from the Google-managed Agent Platform offering. [VENDOR]
- source: https://claude.com/blog/claude-models-on-google-cloud-anthropic-managed ; https://code.claude.com/docs/en/model-config
- confidence: [VENDOR] (launch details); [VERIFIED] (it exists as a Claude Code provider)
- why: enterprise path selection is a claim this file lists as verified, and this is a new path with different data-processor terms. Launch date not confirmed.

## Could not verify

- **Status of the third-party-framework / Agent SDK credit policy.** The file says only "2026-04-04 policy blocking…". I found that on 2026-05-13 Anthropic restored third-party agent use through a separate monthly Agent SDK credit (Pro $20 / Max 5x $100 / Max 20x $200) (https://venturebeat.com/ai/anthropic-reinstates-openclaw-and-third-party-agent-usage-on-claude-subscriptions-with-a-catch/). Secondary coverage then says that change was paused on 2026-06-15 (https://thenewstack.io/anthropic-pauses-claude-agent-sdk-subscription-change-). I found nothing after June 16. One VentureBeat Haiku 5.5 article says monthly API credits were added for Max and Team subscribers in October, which I couldn't confirm from a primary source. Today's policy is unknown, especially with the Ultra rename. Mark the line [DISPUTED] pending a human check of Anthropic's support pages.
- **Factory acquisitions.** An aggregator reports that Factory acquired Typedef (2026-10-30), and possibly HumanLayer (https://hermes-ai.net/news/factory-acquires-typedef-to-give-its-droids-agents-smarter-enterprise-code/). I found no primary announcement. The $200M at $5B (2026-09-15) figure is still supported by several sources.
- **Ultra changeover date.** Sources give 2026-10-30, Nov 1 and Nov 2, and I couldn't settle it. See Status changes.
- **Gemini CLI, Roo Code, BloopAI, Serena.** Searches found no news from October–November 2026, either confirming or contradicting the file. Their existing status lines stand untested.
- **Ruflo, Augment, Greptile vendor claims.** I found no independent reproduction and no acquisition or shutdown. Ruflo is still active under that name (renamed from claude-flow early 2026; the npm package is still `claude-flow`). The tags stay as they are.
- No fetched page tried to issue instructions.

## No longer relevant

- `"Opus 4.8 is the default model"` row: consider replacing it with "Opus 5 / Sonnet 5 is the default." Opus 4.8 is now two generations old and the more likely stale claim people repeat is Opus 5. Keep one row, not both.

Sources:
- [Claude Code model-config](https://code.claude.com/docs/en/model-config) · [Claude Code costs](https://code.claude.com/docs/en/costs) · [API pricing](https://platform.claude.com/docs/en/about-claude/pricing) · [Models overview](https://platform.claude.com/docs/en/about-claude/models/overview) · [claude.com/pricing](https://claude.com/pricing)
- [TechCrunch – Opus 5.5](https://techcrunch.com/2026/09/22/anthropic-releases-opus-5-5-with-lower-prices-and-fable-level-performance/) · [Unite.AI – Sonnet 5.5](https://unite.ai/anthropic-releases-claude-sonnet-5-5-at-unchanged-sonnet-5-pricing) · [VentureBeat – Haiku 5.5](https://venturebeat.com/ai/anthropic-launches-claude-haiku-5-5-with-90-api-price-reduction-matching-gpt-6-luna/) · [9to5Mac – Fable 5.2](https://9to5mac.com/2026/11/09/anthropic-upgrades-claude-with-new-fable-5-2-model-details-here/) · [SD Times – Fable/Mythos 5.2](https://sdtimes.com/ai/anthropic-introduces-claude-fable-5-2-mythos-5-2/)
- [GitLab advisory CVE-2026-88968](https://advisories.gitlab.com/npm/@anthropic-ai/claude-code/CVE-2026-88968/) · [The Register – Vertex rename](https://www.theregister.com/2026/04/22/google_enterprise/) · [Claude blog – Anthropic-managed Google Cloud](https://claude.com/blog/claude-models-on-google-cloud-anthropic-managed)
- [Star History – superpowers](https://www.star-history.com/obra/superpowers) · [blockchain.news – superpowers](https://blockchain.news/news/obra-superpowers-github-trending) · [TNW – SpaceX/Cursor](https://thenextweb.com/news/spacex-cursor-acquisition-official-60-billion) · [Crunchbase – SpaceX/Cursor](https://news.crunchbase.com/ma/spcx-acquires-ai-coding-cursor-largest-startup-ma-deal-2026/) · [buildmvpfast – Ultra](https://www.buildmvpfast.com/blog/claude-max-plan-changes-ultra-5-hour-limit-2026) · [VentureBeat – Agent SDK credit](https://venturebeat.com/ai/anthropic-reinstates-openclaw-and-third-party-agent-usage-on-claude-subscriptions-with-a-catch/) · [The New Stack – pause](https://thenewstack.io/anthropic-pauses-claude-agent-sdk-subscription-change-) · [hermes-ai – Factory/Typedef](https://hermes-ai.net/news/factory-acquires-typedef-to-give-its-droids-agents-smarter-enterprise-code/)
