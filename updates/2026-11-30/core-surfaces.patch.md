# Patch: core-surfaces.md
verified_against: 2026-11-30
searches_run: 9
verdict: CHANGED

## Changed

### Models table: Fable row
- was: `| Fable 5.1 | Mythos tier | — | explicit selection only, never a default |`
- now: `| Fable 5.2 | 2026-11-09 | $8 / $40 | explicit selection only, never a default |` `[VERIFIED]`. Fable 5.1 is still active and pinnable at $10/$50. The `fable` alias points to Fable 5.2 from v2.1.321, except in Claude apps gateway sessions, where it stays on Fable 5. The docs say: "Fable models are not the account-type default on any plan or provider."
- source: https://platform.claude.com/docs/en/about-claude/pricing ; https://code.claude.com/docs/en/model-config ; https://www.anthropic.com/news (Nov 9, "Introducing Claude Fable 5.2 and Claude Mythos 5.2")
- confidence: [VERIFIED]

### Models table: Opus row
- was: `| Opus 5 | 2026-07-24 | $5 / $25 | hard multi-file reasoning, architecture |`
- now: `| Opus 5.5 | 2026-09-22 | $4 / $20 | hard multi-file reasoning, architecture; Anthropic's recommended starting model |` `[VERIFIED]` for price and model ID `claude-opus-5-5`. The release date is `[REPORTED]`: Anthropic's docs only give "not sooner than September 22, 2027" as the retirement commitment, and the 22 Sept launch date comes from secondary coverage. Opus 5 ($5/$25) stays active and pinnable. Note: Opus 5.5 was released before the last verification (2026-10-12), so this row was already stale then.
- source: https://platform.claude.com/docs/en/about-claude/models/overview ; https://platform.claude.com/docs/en/about-claude/model-deprecations ; https://www.swfte.com/blog/claude-opus-5-5-pricing-vs-opus-5-sonnet-5-5-cost-per-task-2026
- confidence: [VERIFIED] (price/ID), [REPORTED] (date)

### Models table: Sonnet row
- was: `| Sonnet 5 | 2026-06-30 | $2 / $10 | daily driver |`
- now: `| Sonnet 5.5 | ~2026-09-28 | $2 / $10 | daily driver |` `[VERIFIED]` for price and ID `claude-sonnet-5-5`. The release date is inferred from the "not sooner than September 28, 2027" retirement commitment, so it is `[REPORTED]`. The `sonnet` alias points to Sonnet 5.5 on the Anthropic API from v2.1.284. Sonnet 5 stays active at $2/$10.
- source: https://platform.claude.com/docs/en/about-claude/models/overview ; https://code.claude.com/docs/en/model-config
- confidence: [VERIFIED] (price/ID), [REPORTED] (date)

### Models table: Haiku row
- was: `| Haiku 4.5 | 2025-10 | ~$1 / $5 | subagent fan-out, mechanical edits |`
- now: `| Haiku 5.5 | 2026-10-07 | $0.10 / $0.50 (prompts ≤100K); $0.50 / $2.50 (prompts >100K, whole request) | subagent fan-out, mechanical edits |` `[VERIFIED]`. It has a 1M context window with no `[1m]` suffix needed. The `haiku` alias points to Haiku 5.5 on the Anthropic API from v2.1.293. Bedrock, Agent Platform, Foundry and Claude Platform on AWS still point `haiku` at Haiku 4.5. Watch the 100K pricing cliff: cache reads count toward the threshold.
- source: https://platform.claude.com/docs/en/about-claude/pricing ; https://www.anthropic.com/news (Oct 7, "Introducing Claude Haiku 5.5") ; https://code.claude.com/docs/en/model-config
- confidence: [VERIFIED]

### Default model by plan/provider
- was: `Max, Team Premium, Enterprise, and the Anthropic API default to Opus 5. Pro and Team Standard default to Sonnet 5. Microsoft Foundry defaults to Sonnet 4.5.`
- now: `[VERIFIED]` Pro, Max, Ultra, Team, Enterprise and the Anthropic API all default to **Opus 5.5**. So do Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed), Amazon Bedrock and Google Cloud's Agent Platform. **Microsoft Foundry defaults to Sonnet 5.5** from v2.1.332; older clients still resolve to Sonnet 4.5, which retires 2026-11-30. Pro and Team Standard used to default to Sonnet 5, but that ended at v2.1.280. The point that "there is no single global default" still holds, but only because of Foundry.
- source: https://code.claude.com/docs/en/model-config
- confidence: [VERIFIED]

### Legacy pinning line
- was: `Legacy Opus 4.5–4.8 and Sonnet 4.5/4.6 remain pinnable by model ID.`
- now: `[VERIFIED]` Opus 5, Opus 4.6–4.8, Sonnet 5, Sonnet 4.6 and Haiku 4.5 are still active and pinnable. **Sonnet 4.5 retires 2026-11-30** (today) on Anthropic-operated platforms (Claude API, Claude Platform on AWS, Google Cloud Anthropic-managed, Foundry). **Opus 4.5 was deprecated 2026-11-23 and retires 2027-01-22.** Opus 4 and 4.1 are retired. On the API, an Opus 4/4.1 ID silently runs on whatever `opus` resolves to.
- source: https://platform.claude.com/docs/en/about-claude/model-deprecations ; https://code.claude.com/docs/en/model-config
- confidence: [VERIFIED]

### Stale-blog warning
- was: `[DISPUTED] Many blogs assert "Opus 4.8 is the default" or "Sonnet 4.6 is current." Both were briefly true earlier in 2026 and are now stale. Do not repeat them.`
- now: `[VERIFIED]` Claims that "Opus 4.8 / Opus 5 is the default" or that "Sonnet 4.6 / Sonnet 5 is current" are all stale. The current lineup is Fable 5.2, Opus 5.5, Sonnet 5.5 and Haiku 5.5. Do not repeat the old claims. The tag changes from DISPUTED to VERIFIED because the docs now settle the question.
- source: https://platform.claude.com/docs/en/about-claude/models/overview
- confidence: [VERIFIED]

### Built-in commands line
- was: `Built-in commands worth knowing: /init, /compact, /context, /review, /security-review, /usage, /status, /cost, /rewind (also Esc-Esc for checkpoints).`
- now: `[VERIFIED]` `/review` is now an alias of **`/code-review`**, a bundled skill. It takes effort levels and `--fix` / `--comment` flags, and `/code-review ultra` runs a multi-agent cloud review (`/ultrareview` is an alias). `/cost` is an alias of `/usage`. The others (`/init`, `/compact`, `/context`, `/security-review`, `/status`, `/rewind`) are unchanged. Worth adding: `/workflows` and `/deep-research`.
- source: https://code.claude.com/docs/en/commands
- confidence: [VERIFIED]

### GitHub Action: "Supports /review and /fix"
- was: `Install via /install-github-app. Supports /review and /fix.`
- now: `[VERIFIED]` You can install with `/install-github-app` (github.com only; it refuses GitLab and Bitbucket remotes) or set it up manually. The `prompt` input accepts a skill invocation. The documented review path is the `code-review` plugin (`/code-review:code-review --comment …`). The docs don't mention a `/fix` command. Workload identity federation (OIDC) is now supported, so no long-lived secret is needed. The two modes, interactive and automation, are unchanged.
- source: https://code.claude.com/docs/en/github-actions
- confidence: [VERIFIED]

### Self-hosted runners: feature naming
- was: `[VERIFIED] Self-hosted runners: claude self-hosted-runner, public beta for Team/Enterprise — run sessions on your own compute.`
- now: `[VERIFIED]` The official name is **Self-hosted environments**. It is a public beta on Team and Enterprise, off by default. An Owner enables it on the Cloud environments admin page, and cloud sessions must be enabled first. It is not available with ZDR or the HIPAA configuration. It runs cloud sessions on runners you host, optionally with an autoscaling orchestrator. Claude Security and Code Review sessions don't route to it yet. The command name is unconfirmed; see Could not verify.
- source: https://code.claude.com/docs/en/self-hosted-environments
- confidence: [VERIFIED]

### Cowork compliance gap
- was: `[VERIFIED] Cowork compliance gap: as of May 2026 Cowork activity was excluded from Audit Logs, Compliance API, and Data Exports. Flag this for any regulated-industry user.`
- now: `[VENDOR]` Since 2026-08-11 the **Compliance API covers Cowork** (desktop, web, mobile) and Claude Code (CLI, desktop). It returns session content and metadata. A 2026-08-26 update note says this coverage is GA, but the article body still says "beta for Claude Enterprise customers". Whether Cowork is in the Audit Log CSV and Data Exports is unconfirmed; see Could not verify. Keep flagging this for regulated users, but narrow the warning to audit logs and data exports.
- source: https://claude.com/blog/compliance-api-cowork-and-claude-code
- confidence: [VENDOR]

### Agent Teams invocation
- was: `Agent Teams — experimental. Gated behind CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1, invoked with /team.`
- now: `[VERIFIED]` Still experimental and still gated behind `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`. There is **no `/team` command** in the commands reference. You start a team by asking for teammates in natural language. With teams enabled, any subagent Claude names launches as a teammate, so teams can form without being asked for. Teammates don't spawn in `-p` or Agent SDK sessions.
- source: https://code.claude.com/docs/en/agent-teams ; https://code.claude.com/docs/en/commands
- confidence: [VERIFIED]

### Dynamic workflows status
- was: `Dynamic workflows — research preview. Claude writes an orchestration script on the fly and fans out coordinated subagents.`
- now: `[VERIFIED]` The docs no longer call workflows a research preview. They are "available on all paid plans, with Anthropic API access, and on Amazon Bedrock, Google Cloud's Agent Platform, and Microsoft Foundry"; on Pro you turn them on in `/config`. You can trigger one with the `ultracode` keyword in a prompt, or turn it on for the session with `/effort ultracode`. `/deep-research` is a bundled workflow. Saved scripts live in `.claude/workflows/`. Limits: 16 concurrent agents by default and 1,000 agents per run.
- source: https://code.claude.com/docs/en/workflows
- confidence: [VERIFIED]

### Google Vertex branding / provider list
- was: `Officially supported: Amazon Bedrock, Google Vertex AI (now branded Google Cloud's Agent Platform), Claude Platform on AWS, Microsoft Foundry, and generic LLM gateways/proxies via ANTHROPIC_BASE_URL / ANTHROPIC_AUTH_TOKEN.`
- now: `[VERIFIED]` Supported: Amazon Bedrock (including the **Mantle** endpoint), Google Cloud's Agent Platform (Google-managed), **Claude Models on Google Cloud (Anthropic managed)**, Claude Platform on AWS, Microsoft Foundry, **Claude apps gateway** (first-party), and third-party LLM gateways via `ANTHROPIC_BASE_URL`. Note that `sonnet` resolves differently per provider: Sonnet 4.5 on Bedrock, Sonnet 4.6 on Claude Platform on AWS, Sonnet 5 on Mantle, and Sonnet 5.5 elsewhere.
- source: https://code.claude.com/docs/en/model-config ; https://code.claude.com/docs/en/llm-gateway
- confidence: [VERIFIED]

## Status changes

### Claude Sonnet 4.5 retired on Anthropic-operated platforms
- was: `Legacy … Sonnet 4.5/4.6 remain pinnable by model ID.` / `Microsoft Foundry defaults to Sonnet 4.5.`
- now: `[VERIFIED]` `claude-sonnet-4-5-20250929` was deprecated 2026-09-30 and retires **2026-11-30**; the replacement is `claude-sonnet-5-5`. After that date, requests fail on the Claude API, Claude Platform on AWS, Google Cloud (Anthropic managed) and Foundry, and background tasks fail too. Foundry users on Claude Code older than v2.1.332 must set `ANTHROPIC_DEFAULT_SONNET_MODEL`. Bedrock and Google-managed Vertex set their own dates.
- source: https://platform.claude.com/docs/en/about-claude/model-deprecations ; https://code.claude.com/docs/en/model-config
- confidence: [VERIFIED]

### Claude Opus 4.5 deprecated
- was: `Legacy Opus 4.5–4.8 … remain pinnable by model ID.`
- now: `[VERIFIED]` Deprecated 2026-11-23. Retires 2027-01-22; the replacement is `claude-opus-5-5`.
- source: https://platform.claude.com/docs/en/about-claude/model-deprecations
- confidence: [VERIFIED]

### Plan rename: Max 20x → Ultra, Max 5x → Max
- was: The file refers to "Max" as a single tier in the defaults line.
- now: `[VERIFIED]` Max 20x is now called **Ultra** ($200/mo, monthly only, no 5-hour limit for verified accounts), and Max 5x is now called **Max** ($100/mo). Existing subscribers moved over at the same price. Reported date is ~2026-10-30. Claude Code docs now list "Pro, Max, Ultra, Team, Enterprise".
- source: https://support.claude.com/en/articles/17728952-what-is-the-ultra-plan ; https://code.claude.com/docs/en/model-config
- confidence: [VERIFIED]

## New entries

### Claude apps gateway (first-party gateway)
- now: `[VERIFIED]` Anthropic's self-hosted gateway ships inside the `claude` binary and runs with `claude gateway --config …`. It adds SSO, central policy, RBAC, per-user spend tracking and OTLP telemetry, in front of Bedrock, Google Cloud, or the Claude API. Anthropic's docs list it separately from third-party gateways. It launched 2026-06-29 (`[VENDOR]` for the date).
- source: https://code.claude.com/docs/en/claude-apps-gateway ; https://claude.com/blog/introducing-the-claude-apps-gateway
- confidence: [VERIFIED]
- argument: This is a first-party enterprise deployment option missing from "Enterprise deployment". It predates 2026-10-12, so it's an omission, not a new launch. It also changes the advice in the "LiteLLM is documented" line.

### Claude Models on Google Cloud (Anthropic managed) and Bedrock Mantle
- now: `[VERIFIED]` These two provider targets are distinct from Google-managed Agent Platform and Bedrock runtime. They have their own alias resolution, and Mantle supports only a subset of model versions.
- source: https://code.claude.com/docs/en/model-config ; https://platform.claude.com/docs/en/about-claude/model-deprecations
- confidence: [VERIFIED]
- argument: The provider-dependent default claim can't be stated correctly without them.

### Claude Mythos 5.2 (limited availability)
- now: `[VERIFIED]` Model ID `claude-mythos-5-2`, $8/$40. It is available only to organizations verified through Anthropic programs such as the Cyber Verification Program. Secondary coverage reports that it is the same underlying model as Fable 5.2 with different access rules (`[REPORTED]`).
- source: https://platform.claude.com/docs/en/about-claude/pricing ; https://www.anthropic.com/news
- confidence: [VERIFIED]
- argument: The existing Fable row says "Mythos tier". That needs to say Mythos is now a separate, gated SKU, or users will try a model ID they can't access.

### `fable` and `best` aliases
- now: `[VERIFIED]` `fable` resolves to Fable 5.2, or to Fable 5 in Claude apps gateway sessions. From v2.1.321, `best` resolves to the same model as `opus`, not Fable.
- source: https://code.claude.com/docs/en/model-config
- confidence: [VERIFIED]
- argument: This is a behavioral change for anyone who scripted `--model best` expecting the strongest model.

## Could not verify

- **`claude self-hosted-runner` command name.** I fetched the official self-hosted environments page and searched. The page describes runners, flags (`--capacity`, `--retire-at`, `--drain-grace-sec`) and an orchestrator, but none of what I read names that command. Only a Bluehost blog post uses it. Mark `[DISPUTED]` until someone checks the self-hosted environments reference page.
- **Cowork in Audit Logs and Data Exports.** Anthropic's 2026-08-11 announcement covers only the Compliance API. I found no primary source saying Cowork has been added to the audit-log CSV or Data Exports, and none saying it is still excluded. Keep the narrowed warning `[DISPUTED]`.
- **Compliance API coverage: GA or beta.** The same Anthropic article says "generally available" in its 2026-08-26 update note and "beta for Claude Enterprise customers" in its body. Two values from one vendor source: `[DISPUTED]`.
- **Security advisories after 2026-10-12.** I searched for Claude Code CVEs in Oct–Nov 2026 and found none. The index returned advisories only up to July 2026, for example CVE-2026-55607, a git worktree issue fixed in v2.1.163. That doesn't prove nothing was published, so someone should check GitHub Security Advisories for anthropics/claude-code or NVD directly. CVE-2026-59536 and CVE-2026-21852 still hold; I saw 21852 in the GitLab advisory DB.
- **GitHub Action `/fix`.** The current github-actions doc doesn't mention it. I can't tell whether it was removed or just isn't documented.
- **Release dates for Opus 5.5 (2026-09-22) and Sonnet 5.5 (~2026-09-28).** These are inferred from Anthropic's retirement commitments plus aggregator posts. The newsroom page I fetched only listed October onward, so I didn't see the launch posts themselves.
- **Injected instructions.** No fetched page tried to give instructions.

## No longer relevant

- `Shipped in the Opus 4.6 era.` (Agent Teams line): Delete. It's historical trivia that is now three model generations old, and there's no source for it.
- `[VERIFIED] Sonnet 5 pricing was made permanent 2026-08-10, cancelling a planned increase to $3/$15.`: The claim is still accurate (the pricing page footnote confirms it), but Sonnet 5 is no longer the current Sonnet. Cut it to a single parenthetical on a legacy line, or delete it.
