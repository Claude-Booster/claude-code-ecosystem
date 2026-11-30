<p align="center">
  <img src="assets/banner.svg" alt="claude-code-ecosystem — field reference for the Claude Code tooling ecosystem" width="900"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/snapshot-2026--10--12-388BFD?style=flat-square&labelColor=0D1117" alt="snapshot 2026-10-12"/>
  <img src="https://img.shields.io/badge/verified-2026--10--12-3FB950?style=flat-square&labelColor=0D1117" alt="last verified 2026-10-12"/>
  <img src="https://img.shields.io/badge/horizon-7_days-E3B341?style=flat-square&labelColor=0D1117" alt="verify every 7 days"/>
  <img src="https://img.shields.io/badge/license-MIT-6E7681?style=flat-square&labelColor=0D1117" alt="MIT"/>
</p>

---

A **weekly-verified** reference [skill](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) for the Claude Code tooling ecosystem — what tools exist, what each layer does, how they compose, and which ones to skip. Every non-obvious claim carries a confidence tag (`[VERIFIED]`, `[REPORTED]`, `[VENDOR]`, `[DISPUTED]`) and a source. The reference files are structured, not prose — meant to be read by a model, not a marketing team.

## Install

```bash
git clone https://github.com/ACME/claude-code-ecosystem \
  ~/.claude/skills/claude-code-ecosystem
```

Claude Code auto-discovers skills in `~/.claude/skills/`. Once cloned, the skill loads on description match — no further configuration.

To invoke it explicitly in a session:

```
/claude-code-ecosystem what MCP servers should I add?
```

## When to use it (and when not)

Use it when a question names or implies a Claude Code companion tool or practice: "which MCP servers should I add", "Cursor vs Claude Code vs Codex CLI", "how should I structure CLAUDE.md / AGENTS.md / hooks / skills", "why is my token spend so high", "is this MCP server or plugin trustworthy", "set up a new Claude Code environment".

Do not use it for general coding questions unrelated to Claude Code tooling, for writing or debugging application code, or for questions about a tool's live status that this snapshot cannot answer; check the tool's own repo or docs for those.

## What's inside

Eight reference files, each with `last_verified` and `verify_horizon_days` front matter. When a file is past its horizon, treat `[VOLATILE]` claims as unverified until the next refresh run.

| File | Covers |
|---|---|
| [`core-surfaces.md`](references/core-surfaces.md) | CLI, models, pricing, IDE integrations, GitHub Actions, Bedrock / Vertex / Foundry |
| [`mcp-servers.md`](references/mcp-servers.md) | MCP server selection, registries, gateways, tool poisoning and injection attacks |
| [`skills-and-plugins.md`](references/skills-and-plugins.md) | Skills ecosystem, authoring conventions, plugins, marketplaces |
| [`orchestration.md`](references/orchestration.md) | Spec-driven dev, multi-agent frameworks, worktree managers, session control planes |
| [`context-and-cost.md`](references/context-and-cost.md) | CLAUDE.md conventions, AGENTS.md, memory tools, usage monitors, rate limits |
| [`gates-and-observability.md`](references/gates-and-observability.md) | Hooks as enforcement, OpenTelemetry, AI code review tool selection |
| [`landscape.md`](references/landscape.md) | Cursor, Codex CLI, Cline, Amp, Factory — architecture and current status |
| [`evidence-ledger.md`](references/evidence-ledger.md) | Known fabrications, disputed figures, verified primary sources |

## Routing

Read one file. Read a second only if the first genuinely doesn't answer the question.

| Question is about | Read |
|---|---|
| CLI primitives · models · pricing · IDE · GitHub Actions | `core-surfaces` |
| MCP server selection · registries · gateways · MCP security | `mcp-servers` |
| Skills · plugins · marketplaces · authoring conventions | `skills-and-plugins` |
| Multi-agent · spec-driven dev · frameworks · worktrees | `orchestration` |
| CLAUDE.md · memory · usage monitors · rate limits · spend | `context-and-cost` |
| Hooks · OpenTelemetry · AI code review tools | `gates-and-observability` |
| Cursor · Codex CLI · Cline · Amp · other CLIs | `landscape` |
| Whether a specific number or claim is trustworthy | `evidence-ledger` |

## Staying current

Each reference file is re-verified on a 7-day horizon. Two ways to run it:

**Locally (manual):**

```bash
# Which reference files are past their verify window (offline, no API cost)
python3 scripts/check_refs.py

# Headless Claude re-verifies the stale files → patches in updates/YYYY-MM-DD/
./scripts/refresh.sh
```

`refresh.sh` never edits `references/` — it only emits review patches. Apply what you accept and **bump `last_verified`** in the file's front matter (forgetting that bump silently stops the loop), or run `python3 scripts/apply_patches.py` (maintainer/CI script, not part of the skill) to apply them automatically.

**On CI (automatic):** the [`reference-auto-refresh`](.github/workflows/reference-staleness.yml) workflow runs weekly, fired by an **external scheduler** at 13:00 Asia/Manila (see *Weekly trigger* below — GitHub's own `schedule:` cron is deliberately not used because it fires hours late). It detects stale files, runs `refresh.sh`, applies the patches, and opens a **pull request** with the result. The PR waits for human review; the workflow does not merge it.

### Self-hosting the refresh loop (forks)

The CI loop needs secrets, repo settings, and an external trigger that cloning does **not** create. Without them the weekly run silently does nothing (or fires hours late).

**Secrets** — repo → Settings → Secrets and variables → Actions:

| Secret | Purpose |
|---|---|
| `CLAUDE_CODE_OAUTH_TOKEN` | Auth for the headless Claude that re-verifies the files |
| `REFRESH_APP_ID` / `REFRESH_APP_PRIVATE_KEY` | A **GitHub App** (repo permissions **Contents: Read & write** + **Pull requests: Read & write**, *installed on the repo*). The job opens the PR with the App token on purpose — a `GITHUB_TOKEN`-authored PR does **not** trigger the `verify` check. The token is created only after the Claude step has finished. A dry run (see below) does not need these two secrets |
| `BLOCKED_PATTERNS` | Only if you also run the `verify` commit-guard workflow — the restricted-identifier regex it scans for |

**Repo settings:**

- **Branch protection** on the default branch **requiring the `verify` status check**. The App-authored PR triggers that check, so no bypass is needed even with `enforce_admins`. The job never merges the PR; a person reviews and merges it.

**Weekly trigger (external scheduler):** GitHub's own `schedule:` cron fires hours late, so it is **not** used. The workflow triggers on `repository_dispatch` (type `refresh-weekly`) POSTed by an external scheduler at the exact time — set up a free job at [cron-job.org](https://console.cron-job.org):

- **Endpoint:** the GitHub REST API "create a repository dispatch event" call, `POST /repos/<owner>/<repo>/dispatches` (see the [GitHub docs](https://docs.github.com/en/rest/repos/repos#create-a-repository-dispatch-event) for the base URL)
- **Headers:** `Authorization: Bearer <PAT>` · `Accept: application/vnd.github+json`
- **Body:** `{"event_type":"refresh-weekly"}` — add `,"client_payload":{"force":true}` to refresh **all** files regardless of the staleness horizon
- **Schedule:** every **Monday 13:00**, timezone **Asia/Manila** (no DST — stable year-round)

**Force a full refresh on demand:** from the **Actions → reference-auto-refresh → Run workflow** button, set **force = true** (the `workflow_dispatch` input) to re-verify every file now, ignoring the 7-day horizon — useful for testing the pipeline or after a major ecosystem shift. Set **dry_run = true** to run the refresh and print the diff stat and the sizes of the files under `updates/` in the job log without opening a PR; it needs only `CLAUDE_CODE_OAUTH_TOKEN`.

`<PAT>` is a GitHub token the `/dispatches` endpoint requires. It lives only in the scheduler's Authorization header, **not** as a repo secret — i.e. it's stored by a third party (cron-job.org), so prefer a **fine-grained token scoped to this one repo with an expiry** (permission **Contents: Read & write** is enough) over a classic **`repo`** token, which grants broad write across *all* your repos. Rotate it periodically. Test it by sending the same request once from any HTTP client (`POST` to the dispatch endpoint above, header `Authorization: Bearer <PAT>`, header `Accept: application/vnd.github+json`, body `{"event_type":"refresh-weekly"}`) and checking that a run appears under Actions.

**Gotcha — registration:** `workflow_dispatch` / `repository_dispatch` only work once GitHub Actions has *registered* the workflow. A workflow that arrives via a bulk history push may not register; if `gh workflow list` doesn't show `reference-auto-refresh`, push a trivial edit to the workflow file on the default branch to force it.

## Security note

This repo does **not** ship a project-level `.claude/settings.json` allow rule. `scripts/refresh.sh` starts a separate Claude Code run in non-interactive mode (`claude -p`). The script first changes into the repo folder. That run has only the Read, WebFetch and WebSearch tools (`--tools`), with `--permission-mode dontAsk` (anything not pre-approved is denied) and only the two web tools pre-approved. It can read files inside the repo folder (the `.git` folder is denied), and can search and fetch the web. It has no write or shell tools, and reads outside the repo folder are blocked. Hooks are turned off and the session is not saved. Settings files stored in the repo are not loaded. The prompt tells the model to treat fetched content as untrusted. Run it deliberately, in your own shell, when you want a refresh. The weekly CI workflow runs it unattended, with no write-capable token on the runner: the GitHub App token is created only after the Claude step, to open a PR that waits for human review. That pipeline is a repo-maintenance feature, not something the skill itself triggers in a session. If you want your own sessions to run it without a prompt, add the rule to your personal `.claude/settings.local.json` instead of committing it: a repo's `.claude/settings.json` is a [known attack surface](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2025-59536).

## License

Released under the MIT License. See the [LICENSE](LICENSE) file.
