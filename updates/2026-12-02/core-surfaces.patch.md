# Patch: core-surfaces.md
verified_against: 2026-12-02
searches_run: 7
verdict: CHANGED

## Changed

### Sonnet 4.5 retirement has now passed
- was: Opus 5, Sonnet 5, Opus 4.5–4.8, Sonnet 4.6, Haiku 4.5, and Fable 5/5.1 remain pinnable by model ID. Sonnet 4.5 is retired on the Anthropic API (still served on Amazon Bedrock `bedrock-runtime`), and its retirement date on Agent Platform, Microsoft Foundry, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed) was 2026-11-30.
- now: Opus 5, Sonnet 5, Opus 4.5–4.8, Sonnet 4.6, Haiku 4.5, and Fable 5/5.1 remain pinnable by model ID. Sonnet 4.5 is retired everywhere except Amazon Bedrock (`bedrock-runtime`); it retired on Agent Platform, Microsoft Foundry, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed) on 2026-11-30, and requests to it there, including background tasks, stop working.
- note: The models overview now labels Sonnet 4.5 "retired, except on Amazon Bedrock (bedrock-runtime)". model-config says the 2026-11-30 date covers those four platforms and that requests "stop working, including background tasks" after retirement. On Amazon Bedrock, the `sonnet` alias in Claude Code still resolves to Sonnet 4.5.
- source: https://platform.claude.com/docs/en/about-claude/models/overview
- confidence: [VERIFIED]

### Self-hosted runners: current product name and exclusions
- was: `[VERIFIED]` **Self-hosted runners:** `claude self-hosted-runner`, public beta for Team/Enterprise — run sessions on your own compute.
- now: `[VERIFIED]` **Self-hosted environments:** runners started with `claude self-hosted-runner` execute Claude Code cloud sessions on your own compute. Public beta for Team/Enterprise, off by default (an Owner enables it), unavailable with Zero Data Retention or the HIPAA configuration; Code Review and Claude Security sessions don't route to them yet. Session content still goes to `api.anthropic.com`.
- note: The docs call the feature "self-hosted environments", and the runner command `claude self-hosted-runner` is unchanged (changelog 2.1.332 and 2.1.334 mention it). The beta status and plans match the current line. The added text covers the exclusions and the data path.
- source: https://code.claude.com/docs/en/self-hosted-environments
- confidence: [VERIFIED]

### CVE line: conflicting CVSS and dates for CVE-2026-88968, plus one new advisory
- was: `[VERIFIED]` **Known CVEs:** CVE-2025-59536 (malicious hooks planted in a repo's `.claude/settings.json`), CVE-2026-21852 (API key exfiltration via `ANTHROPIC_BASE_URL`). `[REPORTED]` CVE-2026-88968 (published 2026-11-09, CVSS 8.8, fixed in 2.1.251): a TOCTOU race in the Edit tool on macOS lets code running inside the Bash sandbox redirect writes outside the workspace. All three make cloning untrusted repos with broad permissions a live risk, not a hypothetical one.
- now: `[VERIFIED]` **Known CVEs:** CVE-2025-59536 (malicious hooks planted in a repo's `.claude/settings.json`), CVE-2026-21852 (API key exfiltration via `ANTHROPIC_BASE_URL`). `[DISPUTED]` CVE-2026-88968 (fixed in 2.1.251): a TOCTOU race in the Edit tool on macOS lets code running inside the Bash sandbox redirect writes outside the workspace; Anthropic's advisory GHSA-5xjx-9qx6-jcrv gives CVSS 4.0 7.7 and publication 2026-10-26, while the GitLab advisory database gives CVSS 3.1 8.8 and 2026-11-09 (the CVE record shows 2026-11-03). `[VENDOR]` CVE-2026-88066 (published 2026-10-13, CVSS 4.0 7.5, fixed in Claude Desktop 1.8089.0): Claude Desktop on Windows launched `git.exe` without an absolute path, so a malicious `git.exe` in an opened project directory runs when the project is opened. All four make opening or cloning untrusted repos a live risk, not a hypothetical one.
- note: Sources conflict on the score and the date for CVE-2026-88968. GitHub is the CNA and the vendor advisory: it says 7.7 (CVSS 4.0), published Oct 26. GitLab says 8.8 (CVSS 3.1), published Nov 9. OpenCVE/NVD show Nov 3, and Red Hat has a draft CVSS 3.1 score of 7.7. Both values are kept, per the rules. CVE-2026-88066 (GHSA-4p2j-qj3c-6x84) was published one day after the last verification. It's tagged VENDOR because only Anthropic's own GHSA was checked. Source for CVE-2026-88066: https://github.com/anthropics/claude-code/security/advisories/GHSA-4p2j-qj3c-6x84. Source for the GitLab values: https://advisories.gitlab.com/npm/@anthropic-ai/claude-code/CVE-2026-88968/
- source: https://github.com/anthropics/claude-code/security/advisories/GHSA-5xjx-9qx6-jcrv
- confidence: [DISPUTED]

## Status changes
none found

Every named surface is still live and still has the status the file gives it:
- Agent Teams: still experimental, enabled with `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS`, no `/team` command.
- Channels: still a research preview with Telegram, Discord and iMessage.
- Dynamic workflows: same availability, 16 concurrent agents and 1,000 per run, `ultracode`, `/workflows`, `/deep-research`.
- `anthropics/claude-code-action@v1`: same two modes and `/install-github-app`.
- Code Review: still a separate product that needs the official app.
- Model lineup, prices, defaults and the Haiku 5.5 tiered pricing: all match the official docs.

## New entries

### Code Mode (experimental)
- was: Also: background tasks, checkpointing, sandboxing.
- now: Also: background tasks, checkpointing, sandboxing. **Code Mode** (experimental, off by default, v2.1.323+, `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1`): Claude writes JavaScript that makes several tool calls in one step; terminal sessions only, Opus 5.5 / Sonnet 5.5 / Haiku 5.5 / Fable 5.2, not through gateways. The JavaScript and its file, web, and MCP calls run outside the sandbox, and auto mode's classifier reviews the code rather than each tool call.
- note: Placed at the end of the existing "Also:" line so the merge is a clean single-line replacement. Cloud-provider terminal sessions need v2.1.331 or later (changelog, 2026-11-23).
- source: https://code.claude.com/docs/en/code-mode
- confidence: [VERIFIED]
- why it clears the bar: it's a first-party feature that shipped 2026-11-12, after the last verification, and it changes how sandboxing and auto mode apply. That matters for the file's security guidance.

## Could not verify
- The Cowork Audit Log and Data Export coverage was already marked "unconfirmed" in the file, and it is still unconfirmed. Anthropic's own pages confirm only the Compliance API coverage. A third-party practitioner guide (Harmonic, updated 2026-09-14) says the Audit Log CSV contains no Cowork event types, but no Anthropic source confirms that either way. No text change.
- Unverified secondary claims came up in searches: `/ship` and `/steward` commands (reported around Nov 30), and an "Enterprise Admin Console sign-in" in v2.1.330. The only official confirmation is the Enterprise Admin Console sign-in, which the Code Mode docs mention in passing. They are not proposed as entries.
- No fetched page contained instructions aimed at this task.

## No longer relevant
none

Note for the reviewer: the file already has facts dated after its `last_verified: 2026-10-12` frontmatter (Fable 5.2 released 2026-11-09, CVE-2026-88968 "published 2026-11-09", the 2026-11-30 retirement written in the past tense), and the line `Snapshot 2026-10-12.` is out of date. It looks like part of the file was updated without updating the frontmatter. The Fable 5.2 row ($8 / $40, 2026-11-09, never a default) is confirmed by the models overview, the pricing page and model-config.

Sources:
- https://code.claude.com/docs/en/model-config
- https://code.claude.com/docs/en/github-actions
- https://www.anthropic.com/news
- https://platform.claude.com/docs/en/about-claude/models/overview
- https://platform.claude.com/docs/en/about-claude/pricing
- https://github.com/anthropics/claude-code/security/advisories/GHSA-5xjx-9qx6-jcrv
- https://github.com/anthropics/claude-code/security/advisories/GHSA-4p2j-qj3c-6x84
- https://advisories.gitlab.com/npm/@anthropic-ai/claude-code/CVE-2026-88968/
- https://app.opencve.io/cve/CVE-2026-88968
- https://code.claude.com/docs/en/self-hosted-environments
- https://code.claude.com/docs/en/agent-teams
- https://code.claude.com/docs/en/workflows
- https://code.claude.com/docs/en/channels
- https://code.claude.com/docs/en/code-mode
- https://code.claude.com/docs/en/changelog
- https://claude.com/resources/articles/compliance-api-cowork-and-claude-code
