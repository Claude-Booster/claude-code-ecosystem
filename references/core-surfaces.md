---
last_verified: 2026-10-12
volatility: high
verify_horizon_days: 7
primary_sources:
  - https://code.claude.com/docs/en/model-config
  - https://code.claude.com/docs/en/github-actions
  - https://www.anthropic.com/news
---

# Core Surfaces (First-Party)

Snapshot 2026-10-12.

## Contents
- Extension primitives
- Models and routing
- IDE, GitHub, and CI
- Web, desktop, mobile, Cowork
- Remote control
- Multi-agent (official)
- Enterprise deployment

## Extension primitives

All official, listed cheapest-context-first:

| Primitive | Location | Loads when | Use for |
|---|---|---|---|
| CLAUDE.md | repo root, subdirs, `~/.claude/` | always | durable pointers and gotchas |
| Skills | `.claude/skills/<name>/SKILL.md` | on description match | repeatable workflows |
| Slash commands | `.claude/commands/` | on invocation | parameterized prompts |
| Subagents | `.claude/agents/` | on delegation | isolated context for a subtask |
| Hooks | `.claude/settings.json` | lifecycle events | deterministic enforcement |
| Output styles | settings | session | response shape |
| MCP servers | `.mcp.json` | session start | reaching external systems |
| Plugins | `~/.claude/plugins/` | on install | bundling all of the above |

Built-in commands worth knowing: `/init`, `/compact`, `/context`, `/code-review` (alias `/review`; `/code-review ultra` runs a multi-agent cloud review), `/security-review`, `/usage` (aliases `/cost`, `/stats`), `/status`, `/rewind` (also Esc-Esc for checkpoints), `/workflows`.

`[VERIFIED]` **Hooks are the only deterministic guardrail.** Anthropic's own guidance states CLAUDE.md is advisory by construction — the model follows it most of the time — and that real enforcement requires hooks and permissions. PreToolUse is the primary security checkpoint. The frequently-quoted "70% vs 100%" compliance split is community framing, not an Anthropic figure `[REPORTED]`.

**Headless mode:** `claude -p "<prompt>" --allowedTools <list>` for scripted/CI use. The **Claude Agent SDK** wraps the same loop programmatically (runs the CLI as a child process) and emits OpenTelemetry natively.

## Models and routing

`[VERIFIED]` against official docs at snapshot. `[VOLATILE]` — model lineups shift quarterly.

| Model | Released | Input / Output per Mtok | Use for |
|---|---|---|---|
| Fable 5.2 | 2026-11-09 | $8 / $40 | explicit selection only, never a default |
| Opus 5.5 | 2026-09-22 | $4 / $20 | hard multi-file reasoning, architecture |
| Sonnet 5.5 | 2026-09-28 | $2 / $10 | daily driver |
| Haiku 5.5 | 2026-10-07 | $0.10 / $0.50 (prompts ≤100K tokens; $0.50 / $2.50 above) | subagent fan-out, mechanical edits |

Opus 5, Sonnet 5, Opus 4.6–4.8, Sonnet 4.6, Haiku 4.5, and Fable 5/5.1 remain pinnable by model ID. Opus 4.5 is still pinnable but was deprecated 2026-11-23 and retires on Anthropic-operated platforms on 2027-01-22 (recommended replacement: Opus 5.5). Sonnet 4.5 is retired everywhere except Amazon Bedrock (`bedrock-runtime`); it retired on Agent Platform, Microsoft Foundry, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed) on 2026-11-30, and requests to it there, including background tasks, stop working.

`[VERIFIED]` **There is no single global default** — it is plan- and provider-dependent. Pro, Max, Ultra, Team, Enterprise, and the Anthropic API default to Opus 5.5, as do Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed), Amazon Bedrock, and Google Cloud's Agent Platform. Microsoft Foundry defaults to Sonnet 5.5. No Fable model is a default on any plan or provider.

`[VERIFIED]` Sonnet 5 pricing was made permanent 2026-08-10, cancelling a planned increase to $3/$15.

`[DISPUTED]` Many blogs assert "Opus 4.8 is the default," "Sonnet 4.6 is current," or "Opus 5 / Sonnet 5 are the latest." Each was true at some point in 2026 and is now stale. Do not repeat them.

## IDE, GitHub, and CI

- **VS Code** and **JetBrains** extensions are official. VS Code gained screen-reader/accessibility support in 2026.
- **GitHub Action:** `anthropics/claude-code-action@v1`. `[VERIFIED]` Two auto-detected modes — *interactive* (waits for an `@claude` trigger phrase in issues/PRs) and *automation* (runs a supplied prompt). Install via `/install-github-app`. Supports `/review` and `/fix`.
- Automatic PR Code Review is a **distinct product** requiring the official GitHub app, not the same thing as the action.
- `[VERIFIED]` **Self-hosted environments:** runners started with `claude self-hosted-runner` execute Claude Code cloud sessions on your own compute. Public beta for Team/Enterprise, off by default (an Owner enables it), unavailable with Zero Data Retention or the HIPAA configuration; Code Review and Claude Security sessions don't route to them yet. Session content still goes to Anthropic's API, including when a runner sends model requests to Bedrock or Agent Platform. Runner releases v2.1.339, v2.1.340 and v2.1.345 (Dec 2026) shipped breaking changes (`--trust-workspace false`, provider and sign-in now read from `managed-settings.json`, git invocation, `--base-dir` permissions); read the changelog before updating a fleet.

## Web, desktop, mobile, Cowork

- Claude Code runs at `claude.ai/code` (clone, edit, open PRs with no local setup), plus desktop and mobile apps.
- **Cowork** — "Claude Code without the code." Research preview 2026-01-12, GA 2026-04-09. By Sept 2026 runs on web and mobile with remote cloud-sandbox execution as default. Shares Projects and Artifacts with Chat. Isolated Linux VM (Apple Virtualization on macOS, QEMU/KVM on Linux).

`[VERIFIED]` **Cowork compliance gap:** as of May 2026 Cowork activity was excluded from Audit Logs, Compliance API, and Data Exports. `[VENDOR]` Compliance API coverage for Cowork (desktop, web, mobile) became generally available 2026-08-26, with one transcript per session; Audit Log and Data Export coverage for Cowork is unconfirmed. Flag this for any regulated-industry user.

`[VERIFIED]` **Known CVEs:** CVE-2025-59536 (malicious hooks planted in a repo's `.claude/settings.json`), CVE-2026-21852 (API key exfiltration via `ANTHROPIC_BASE_URL`). `[DISPUTED]` CVE-2026-88968 (fixed in 2.1.251): a TOCTOU race in the Edit tool on macOS lets code running inside the Bash sandbox redirect writes outside the workspace; Anthropic's advisory GHSA-5xjx-9qx6-jcrv gives CVSS 4.0 7.7 and publication 2026-10-26, while the GitLab advisory database gives CVSS 3.1 8.8 and 2026-11-09 (the CVE record shows 2026-11-03). `[VENDOR]` CVE-2026-88066 (published 2026-10-13, CVSS 4.0 7.5, fixed in Claude Desktop 1.8089.0): Claude Desktop on Windows launched `git.exe` without an absolute path, so a malicious `git.exe` in an opened project directory runs when the project is opened. All four make opening or cloning untrusted repos a live risk, not a hypothetical one.

## Remote control

First-party, replacing most community bridges:

| Feature | Shipped | What it does |
|---|---|---|
| Remote Control | 2026 | drive a local CLI session from the Claude mobile app |
| Channels | 2026-03-20 | push chat messages and webhooks into a running local session (research preview; Team/Enterprise Owners must enable); Telegram/Discord plugins, iMessage added 2026-03-26 |
| Dispatch | 2026 | message a task from phone, spawns a Desktop session |

If a user is building a custom Telegram/Slack control plane, check whether Channels already covers it.

## Multi-agent (official)

Progression, each more autonomous:

1. **Subagents** — isolated context windows, stable, general availability.
2. **Agent Teams** — experimental. Gated behind `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`; started by asking Claude in natural language to spawn teammates (there is no `/team` command). Shipped in the Opus 4.6 era.
3. **Dynamic workflows** — available on all paid plans (turned on from `/config` on Pro), the Anthropic API, Amazon Bedrock, Google Cloud's Agent Platform, and Microsoft Foundry. Claude writes a JavaScript orchestration script that a background runtime executes, fanning out coordinated subagents (16 concurrent by default, 1,000 per run). Trigger with the `ultracode` keyword or `/effort ultracode`, watch with `/workflows`; `/deep-research` is bundled. `[REPORTED]` Jarred Sumner credited dynamic workflows plus adversarial code review for rewriting Bun from Zig to Rust in six days.

Also: background tasks, checkpointing, sandboxing.

## Enterprise deployment

`[VERIFIED]` Officially supported: **Amazon Bedrock** (including the Mantle endpoint), **Google Vertex AI** (now branded Google Cloud's Agent Platform), **Claude Models on Google Cloud (Anthropic managed)**, **Claude Platform on AWS**, **Microsoft Foundry**, and generic **LLM gateways/proxies** via `ANTHROPIC_BASE_URL` / `ANTHROPIC_AUTH_TOKEN`.

`[VERIFIED]` **Claude apps gateway** is Anthropic's own self-hosted gateway for running Claude Code through Amazon Bedrock, Claude Platform on AWS, Google Cloud, or Microsoft Foundry, with SSO sign-in, per-group model access, and OTLP telemetry.

Gateway model discovery: `CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY=1`. LiteLLM is documented, with an explicit Anthropic disclaimer that third-party gateways are neither endorsed nor audited.

`[DISPUTED]` **"Anthropic Foundry" is not a product.** Secondary sources conflating this with Microsoft Foundry are wrong. Correct the user if they use the term.
