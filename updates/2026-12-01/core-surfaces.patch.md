# Patch: core-surfaces.md
verified_against: 2026-12-01
searches_run: 3
verdict: CHANGED

## Changed

### Built-in commands: /review and /cost are now aliases
- was: Built-in commands worth knowing: `/init`, `/compact`, `/context`, `/review`, `/security-review`, `/usage`, `/status`, `/cost`, `/rewind` (also Esc-Esc for checkpoints).
- now: Built-in commands worth knowing: `/init`, `/compact`, `/context`, `/code-review` (alias `/review`; `/code-review ultra` runs a multi-agent cloud review), `/security-review`, `/usage` (aliases `/cost`, `/stats`), `/status`, `/rewind` (also Esc-Esc for checkpoints), `/workflows`.
- note: The commands reference lists `/review` as an alias of `/code-review` and `/cost` as an alias of `/usage`. I did not re-check the Esc-Esc shortcut and left it as it was.
- source: https://code.claude.com/docs/en/commands
- confidence: [VERIFIED]

### Fable row: Fable 5.2 replaces Fable 5.1
- was: | Fable 5.1 | Mythos tier | — | explicit selection only, never a default |
- now: | Fable 5.2 | 2026-11-09 | $8 / $40 | explicit selection only, never a default |
- note: Fable 5.2 and Mythos 5.2 were announced 2026-11-09. Mythos 5.2 costs the same but has limited availability (Cyber Verification Program). Fable 5.1 is now $10/$50 and can still be pinned. model-config says "No Fable model is the account-type default on any plan or provider." Needs Claude Code v2.1.321+.
- source: https://platform.claude.com/docs/en/about-claude/pricing
- confidence: [VERIFIED]

### Opus row: Opus 5.5 replaces Opus 5
- was: | Opus 5 | 2026-07-24 | $5 / $25 | hard multi-file reasoning, architecture |
- now: | Opus 5.5 | 2026-09-22 | $4 / $20 | hard multi-file reasoning, architecture |
- note: Opus 5.5 was released 2026-09-22, before the last verification date (2026-10-12), so this row was already stale then. Cache hits are 0.05x input. Opus 5 is still $5/$25 and can still be pinned. The `opus` alias moved to Opus 5.5 in v2.1.280.
- source: https://platform.claude.com/docs/en/about-claude/models/overview
- confidence: [VERIFIED]

### Sonnet row: Sonnet 5.5 replaces Sonnet 5
- was: | Sonnet 5 | 2026-06-30 | $2 / $10 | daily driver |
- now: | Sonnet 5.5 | 2026-09-28 | $2 / $10 | daily driver |
- note: Sonnet 5.5 was released 2026-09-28, also before the last verification date. The `sonnet` alias moved to it on the Anthropic API in v2.1.284. Cloud providers differ: Bedrock still resolves `sonnet` to Sonnet 4.5, Claude Platform on AWS to Sonnet 4.6, and Mantle to Sonnet 5.
- source: https://code.claude.com/docs/en/model-config
- confidence: [VERIFIED]

### Haiku row: Haiku 5.5 replaces Haiku 4.5
- was: | Haiku 4.5 | 2025-10 | ~$1 / $5 | subagent fan-out, mechanical edits |
- now: | Haiku 5.5 | 2026-10-07 | $0.10 / $0.50 (prompts ≤100K tokens; $0.50 / $2.50 above) | subagent fan-out, mechanical edits |
- note: The `haiku` alias resolves to Haiku 5.5 only on the Anthropic API (v2.1.293+). It still resolves to Haiku 4.5 on Bedrock, Agent Platform, Foundry, Claude Platform on AWS, and Claude Models on Google Cloud. Haiku 5.5 has a 1M context window, and thinking cannot be turned off.
- source: https://platform.claude.com/docs/en/about-claude/pricing
- confidence: [VERIFIED]

### Legacy pinnable models: Sonnet 4.5 retired
- was: Legacy Opus 4.5–4.8 and Sonnet 4.5/4.6 remain pinnable by model ID.
- now: Opus 5, Sonnet 5, Opus 4.5–4.8, Sonnet 4.6, Haiku 4.5, and Fable 5/5.1 remain pinnable by model ID. Sonnet 4.5 is retired on the Anthropic API (still served on Amazon Bedrock `bedrock-runtime`), and its retirement date on Agent Platform, Microsoft Foundry, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed) was 2026-11-30.
- note: model-config warns that after retirement, requests to Sonnet 4.5 stop working, including background tasks. Before v2.1.332, Foundry and Agent Platform resolved `sonnet` to Sonnet 4.5.
- source: https://code.claude.com/docs/en/model-config
- confidence: [VERIFIED]

### Default model per plan and provider
- was: `[VERIFIED]` **There is no single global default** — it is plan- and provider-dependent. Max, Team Premium, Enterprise, and the Anthropic API default to Opus 5. Pro and Team Standard default to Sonnet 5. Microsoft Foundry defaults to Sonnet 4.5.
- now: `[VERIFIED]` **There is no single global default** — it is plan- and provider-dependent. Pro, Max, Ultra, Team, Enterprise, and the Anthropic API default to Opus 5.5, as do Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed), Amazon Bedrock, and Google Cloud's Agent Platform. Microsoft Foundry defaults to Sonnet 5.5. No Fable model is a default on any plan or provider.
- note: model-config's version history says Pro and Team Standard defaulted to Sonnet 5 before v2.1.280, and the Foundry default changed in v2.1.332. The docs now name an "Ultra" plan.
- source: https://code.claude.com/docs/en/model-config
- confidence: [VERIFIED]

### Stale-blog warning: add Opus 5 and Sonnet 5
- was: `[DISPUTED]` Many blogs assert "Opus 4.8 is the default" or "Sonnet 4.6 is current." Both were briefly true earlier in 2026 and are now stale. Do not repeat them.
- now: `[DISPUTED]` Many blogs assert "Opus 4.8 is the default," "Sonnet 4.6 is current," or "Opus 5 / Sonnet 5 are the latest." Each was true at some point in 2026 and is now stale. Do not repeat them.
- source: https://code.claude.com/docs/en/model-config
- confidence: [VERIFIED]

### Cowork compliance gap has narrowed
- was: `[VERIFIED]` **Cowork compliance gap:** as of May 2026 Cowork activity was excluded from Audit Logs, Compliance API, and Data Exports. Flag this for any regulated-industry user.
- now: `[VERIFIED]` **Cowork compliance gap:** as of May 2026 Cowork activity was excluded from Audit Logs, Compliance API, and Data Exports. `[VENDOR]` Compliance API coverage for Cowork (desktop, web, mobile) became generally available 2026-08-26, with one transcript per session; Audit Log and Data Export coverage for Cowork is unconfirmed. Flag this for any regulated-industry user.
- note: The Anthropic post is dated 2026-08-11, with a GA update on 2026-08-26. That is before the last verification date, so the original line was already out of date. The body text still says "beta for Enterprise," which conflicts with the update note.
- source: https://claude.com/blog/compliance-api-cowork-and-claude-code
- confidence: [VENDOR]

### Known CVEs: add the November Edit-tool advisory
- was: `[VERIFIED]` **Known CVEs:** CVE-2025-59536 (malicious hooks planted in a repo's `.claude/settings.json`), CVE-2026-21852 (API key exfiltration via `ANTHROPIC_BASE_URL`). Both make cloning untrusted repos with broad permissions a live risk, not a hypothetical one.
- now: `[VERIFIED]` **Known CVEs:** CVE-2025-59536 (malicious hooks planted in a repo's `.claude/settings.json`), CVE-2026-21852 (API key exfiltration via `ANTHROPIC_BASE_URL`). `[REPORTED]` CVE-2026-88968 (published 2026-11-09, CVSS 8.8, fixed in 2.1.251): a TOCTOU race in the Edit tool on macOS lets code running inside the Bash sandbox redirect writes outside the workspace. All three make cloning untrusted repos with broad permissions a live risk, not a hypothetical one.
- note: The source is the GitLab advisory database, a mirror. I did not fetch Anthropic's own GHSA, so the new CVE is tagged REPORTED. Search results also turned up other 2026 sandbox-escape CVEs dated before October (CVE-2026-55607 and CVE-2026-39861), which the reviewer may want to add.
- source: https://advisories.gitlab.com/npm/@anthropic-ai/claude-code/CVE-2026-88968/
- confidence: [REPORTED]

### Agent Teams: there is no /team command
- was: **Agent Teams** — experimental. Gated behind `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`, invoked with `/team`. Shipped in the Opus 4.6 era.
- now: **Agent Teams** — experimental. Gated behind `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`; started by asking Claude in natural language to spawn teammates (there is no `/team` command). Shipped in the Opus 4.6 era.
- note: The agent-teams doc still marks the feature experimental and gated by the same variable. The full commands list has no `/team`, only `/team-onboarding`, which does something else. It is unclear whether `/team` ever existed. While teams are enabled, Claude may form a team on its own when it names a subagent.
- source: https://code.claude.com/docs/en/agent-teams
- confidence: [VERIFIED]

### Dynamic workflows: no longer a research preview
- was: **Dynamic workflows** — research preview. Claude writes an orchestration script on the fly and fans out coordinated subagents. `[REPORTED]` Jarred Sumner credited dynamic workflows plus adversarial code review for rewriting Bun from Zig to Rust in six days.
- now: **Dynamic workflows** — available on all paid plans (turned on from `/config` on Pro), the Anthropic API, Amazon Bedrock, Google Cloud's Agent Platform, and Microsoft Foundry. Claude writes a JavaScript orchestration script that a background runtime executes, fanning out coordinated subagents (16 concurrent by default, 1,000 per run). Trigger with the `ultracode` keyword or `/effort ultracode`, watch with `/workflows`; `/deep-research` is bundled. `[REPORTED]` Jarred Sumner credited dynamic workflows plus adversarial code review for rewriting Bun from Zig to Rust in six days.
- note: The workflows page no longer calls the feature a research preview. It says it is available on all paid plans, but it never says "GA" in so many words. I did not re-check the Bun claim.
- source: https://code.claude.com/docs/en/workflows
- confidence: [VERIFIED]

### Enterprise providers: add the Anthropic-managed Google Cloud option
- was: `[VERIFIED]` Officially supported: **Amazon Bedrock**, **Google Vertex AI** (now branded Google Cloud's Agent Platform), **Claude Platform on AWS**, **Microsoft Foundry**, and generic **LLM gateways/proxies** via `ANTHROPIC_BASE_URL` / `ANTHROPIC_AUTH_TOKEN`.
- now: `[VERIFIED]` Officially supported: **Amazon Bedrock** (including the Mantle endpoint), **Google Vertex AI** (now branded Google Cloud's Agent Platform), **Claude Models on Google Cloud (Anthropic managed)**, **Claude Platform on AWS**, **Microsoft Foundry**, and generic **LLM gateways/proxies** via `ANTHROPIC_BASE_URL` / `ANTHROPIC_AUTH_TOKEN`.
- note: model-config lists "Claude Models on Google Cloud (Anthropic managed)" as a separate provider with its own alias resolution and pinning guidance. It is distinct from the Google-managed Agent Platform.
- source: https://code.claude.com/docs/en/model-config
- confidence: [VERIFIED]

## Status changes
none found

## New entries

### Claude apps gateway (Anthropic's own self-hosted gateway)
- was: none
- now: `[VERIFIED]` **Claude apps gateway** is Anthropic's own self-hosted gateway, with SSO sign-in, managed settings, model discovery, and OTLP telemetry. Check it before deploying a third-party gateway.
- note: Why it belongs here: it is a first-party enterprise deployment surface that sits right next to the third-party gateway guidance already in this section, and the docs now point readers to it first.
- source: https://code.claude.com/docs/en/llm-gateway
- confidence: [VERIFIED]

## Could not verify

- **GitHub Action "Supports `/review` and `/fix`"** (line 67): The current github-actions doc does not mention `/fix`. PR review now runs through the `code-review` plugin (`/code-review:code-review --comment`), and the rest of the line (`@v1`, interactive vs. automation modes, `/install-github-app`) checks out. I couldn't confirm `/fix` as an action command.
- **Cowork in Audit Logs and Data Exports:** Only secondary sources cover this. A Harmonic Security guide says the Audit Log CSV has no Cowork event types. A TrueFoundry post updated October 2026 says Cowork is still excluded from data exports. Neither has an Anthropic primary source, and I fetched neither page directly.
- **LiteLLM named in the docs** (line 106): The current llm-gateway page no longer names LiteLLM in the parts I read. The disclaimer is still there, reworded: "Anthropic doesn't endorse, maintain, or audit third-party gateway products." I only read part of the gateway compatibility guide, so I can't say whether LiteLLM is still named somewhere. `CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY=1` is confirmed in model-config.
- **Anthropic newsroom entry dated 2026-12-01:** It appears at the top of the newsroom with no title or description, so I couldn't tell what it is. It might be a model or Claude Code announcement that affects this file.

## No longer relevant
none

Sources:
- https://code.claude.com/docs/en/model-config
- https://code.claude.com/docs/en/github-actions
- https://www.anthropic.com/news
- https://platform.claude.com/docs/en/about-claude/pricing
- https://platform.claude.com/docs/en/about-claude/models/overview
- https://code.claude.com/docs/en/commands
- https://code.claude.com/docs/en/agent-teams
- https://code.claude.com/docs/en/workflows
- https://code.claude.com/docs/en/channels
- https://code.claude.com/docs/en/llm-gateway
- https://code.claude.com/docs/en/llm-gateway-protocol
- https://code.claude.com/docs/en/self-hosted-environments-deploy
- https://claude.com/blog/compliance-api-cowork-and-claude-code
- https://advisories.gitlab.com/npm/@anthropic-ai/claude-code/CVE-2026-88968/
