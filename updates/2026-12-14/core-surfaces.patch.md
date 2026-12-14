# Patch: core-surfaces.md
verified_against: 2026-12-14
searches_run: 7
verdict: CHANGED

## Changed

### Opus 4.5 deprecated; no longer just "pinnable"
- was: Opus 5, Sonnet 5, Opus 4.5–4.8, Sonnet 4.6, Haiku 4.5, and Fable 5/5.1 remain pinnable by model ID. Sonnet 4.5 is retired everywhere except Amazon Bedrock (`bedrock-runtime`); it retired on Agent Platform, Microsoft Foundry, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed) on 2026-11-30, and requests to it there, including background tasks, stop working.
- now: Opus 5, Sonnet 5, Opus 4.6–4.8, Sonnet 4.6, Haiku 4.5, and Fable 5/5.1 remain pinnable by model ID. Opus 4.5 (`claude-opus-4-5-20251101`) is deprecated as of 2026-11-23 and retires on Anthropic-operated platforms on 2027-01-22; the recommended replacement is `claude-opus-5-5`. Sonnet 4.5 is retired everywhere except Amazon Bedrock (`bedrock-runtime`); it retired on Agent Platform, Microsoft Foundry, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed) on 2026-11-30, and requests to it there, including background tasks, stop working.
- note: The deprecations page says Bedrock and Google-managed Google Cloud set their own retirement schedules, so the 2027-01-22 date applies to the Claude API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed), and Microsoft Foundry. The Sonnet 4.5 half of the line is unchanged and confirmed by the same page and by the model-config docs.
- source: https://platform.claude.com/docs/en/about-claude/model-deprecations
- confidence: [VERIFIED]

### Bun rewrite duration is 11 days, not six
- was: **Dynamic workflows** — available on all paid plans (turned on from `/config` on Pro), the Anthropic API, Amazon Bedrock, Google Cloud's Agent Platform, and Microsoft Foundry. Claude writes a JavaScript orchestration script that a background runtime executes, fanning out coordinated subagents (16 concurrent by default, 1,000 per run). Trigger with the `ultracode` keyword or `/effort ultracode`, watch with `/workflows`; `/deep-research` is bundled. `[REPORTED]` Jarred Sumner credited dynamic workflows plus adversarial code review for rewriting Bun from Zig to Rust in six days.
- now: **Dynamic workflows** — available on all paid plans (turned on from `/config` on Pro), the Anthropic API, Amazon Bedrock, Google Cloud's Agent Platform, and Microsoft Foundry. Claude writes a JavaScript orchestration script that a background runtime executes, fanning out coordinated subagents (16 concurrent by default, 1,000 per run). Trigger with the `ultracode` keyword or `/effort ultracode`, watch with `/workflows`; `/deep-research` is bundled. `[REPORTED]` Jarred Sumner credited dynamic workflows plus adversarial code review for rewriting Bun from Zig to Rust: about 50 workflows ran for 11 days to the merge (May 3–14, 2026), per his own post; InfoQ puts the time to release at four months of work.
- note: No source anywhere gives "six days." Sumner's post gives 11 days ("11 days (May 3 → merged May 14)"), and The Register repeats it. InfoQ's "4 months" looks like a different measure (time to release, not time to merge), so both figures are stated instead of marking the line [DISPUTED]. The availability, limits and trigger details were re-checked against the workflows docs and are unchanged.
- source: https://bun.com/blog/bun-in-rust
- confidence: [REPORTED]

## Status changes
none found

All named first-party surfaces are still live in current docs: Agent Teams (still experimental behind `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`), self-hosted environments (still public beta, `claude self-hosted-runner`), Channels (still research preview: Telegram, Discord, iMessage), Claude apps gateway, `claude-code-action@v1` and dynamic workflows. Every command listed on line 39 still exists, with the aliases as stated.

## New entries

### Claude Tag (Slack) reached GA
- was: n/a (new list item; insert after the Cowork bullet in "Web, desktop, mobile, Cowork")
- now: **Claude Tag** — `@Claude` mentions in Slack channels and threads spawn a cloud session. GA 2026-12-08 on Team and Enterprise only (Team plans must buy usage credits first), billed by usage with no per-seat charge. Unavailable with Zero Data Retention, customer-managed encryption keys or the HIPAA configuration, no data residency support, and not covered by the BAA. Sessions can route to self-hosted environments.
- note: GA status and the exclusions come from the vendor blog. The "spawns a cloud session" description and self-hosted routing come from the Claude Code docs (channels comparison table and self-hosted environments page). The Claude Tag overview docs reportedly still say "Public Beta," which probably predates the announcement.
- source: https://claude.com/blog/claude-tag-generally-available-in-slack
- confidence: [VENDOR]
- why it clears the bar: it is a first-party way to start Claude Code cloud sessions without the CLI, and it now overlaps the "check whether Channels already covers it" advice for Slack control planes.

## Could not verify

- **GitHub Action "Supports `/review` and `/fix`."** The current GitHub Actions docs page (https://code.claude.com/docs/en/github-actions) doesn't mention `/review` or `/fix` as action commands. Reviews now run through the `code-review@claude-plugins-official` plugin with `prompt: "/code-review:code-review --comment ..."`, and interactive mode responds to free-form `@claude` requests. I found no source confirming either command in the action. The rest of that bullet (`@v1`, the two auto-detected modes, `/install-github-app`) is confirmed.

## No longer relevant
none
