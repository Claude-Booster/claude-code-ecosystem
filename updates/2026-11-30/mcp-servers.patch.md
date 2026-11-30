# Patch: mcp-servers.md
verified_against: 2026-11-30
searches_run: 9
verdict: CHANGED

## Changed

### Tool-search sentence is truncated (line 24)
- was: `[VERIFIED] Claude Code turns tool search on by default. MCP tool definitions are held back until needed, and only tool names and server instructions load at session start. All tools still load upfront in these cases: This means:`
- now: `[VERIFIED]` Claude Code turns tool search on by default. MCP tool definitions are held back until needed, and only tool names and server instructions load at session start. All tools still load upfront in these cases:
  - `ENABLE_TOOL_SEARCH=false` is set.
  - The model is older than Opus 4 / Sonnet 4.
  - On Google Cloud's Agent Platform, the model is older than the 4.5 generation.
  - The deployment is on Microsoft Foundry and hosted on Azure. The server side rejects tool search there, and the env var can't override that.
  - `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` is set, unless managed settings override it.
  - The session gets the HIPAA configuration.
  - `ToolSearch` is denied or left out of `--tools`.
  - `ENABLE_TOOL_SEARCH=auto` is set and the tool definitions come to less than 10% of the context window.

  Separately, a server set to `alwaysLoad: true`, or a tool marked `_meta["anthropic/alwaysLoad"]`, always loads upfront. Behind an LLM gateway, tool search is now on by default (v2.1.304+), and v2.1.305+ retries without it after a 400 or 422. Then comes "This means:" and the existing list.
- source: https://code.claude.com/docs/en/mcp (sections "Scale with MCP tool search", "Configure tool search", "Exempt a server from deferral")
- confidence: [VERIFIED]

### Orphaned table row is missing its server name (line 39)
- was: `| [VENDOR] The project is still active and not archived. Its README now says "If you are using a coding agent, you might benefit from using the CLI+SKILLS instead", and keeps MCP for long-running or exploratory work that needs persistent browser state. |`
- now: `| **Playwright MCP** | Microsoft | browser automation | [VENDOR] Not archived (~40k stars). The README says "If you are using a coding agent, you might benefit from using the CLI+SKILLS instead" and says Playwright MCP "is not a security boundary". |`
  - The quoted sentence comes word for word from microsoft/playwright-mcp, so this is the row's missing subject.
  - Restoring it also makes "Five servers is already a lot" match the table. Right now only four rows are named.
- source: https://github.com/microsoft/playwright-mcp
- confidence: [VENDOR]

### Serena star count
- was: `~30k stars (GitHub repo page, 2026-10-12)`
- now: `~32k stars (31.8k, GitHub repo page, 2026-11-30)`. The licence split is unchanged: the application is GPL-3.0-or-later and `src/solidlsp` is MIT. The repo is not archived.
- source: https://github.com/oraios/serena
- confidence: [VERIFIED]

### Serena install warning (add to the Serena note)
- was: (absent; the Serena note covers only default-disabled tools and YAML scoping)
- now: `[VENDOR]` Serena's README says: "Do not install Serena via an MCP or plugin marketplace! They contain outdated and suboptimal installation commands." Install from the project's Quick Start instead.
- source: https://github.com/oraios/serena
- confidence: [VENDOR]

### Project-scope `.mcp.json` approval: more no-prompt cases (line 73)
- was: `Project servers do load without a prompt in claude -p and Agent SDK runs.`
- now: `[DISPUTED]` (the CSA conflict remains). Per Claude Code docs `[VERIFIED]`:
  - Project-scoped servers load without a prompt in `claude -p` runs, Agent SDK sessions, and cloud sessions outside a project's threads.
  - They also load without a prompt in a session started in `bypassPermissions` mode with `skipDangerousModePermissionPrompt` set in user or managed settings.
  - To keep a server out in those modes, use `disabledMcpjsonServers` (blocks it in every mode), `--setting-sources` / `settingSources`, or `--strict-mcp-config` (v2.1.246+).
  - In an untrusted folder, a committed `enableAllProjectMcpServers` / `enabledMcpjsonServers` is ignored. Since v2.1.207, so is an untracked `.claude/settings.local.json`.
- source: https://code.claude.com/docs/en/mcp
- confidence: [VERIFIED] for the Claude Code half; the overall line stays [DISPUTED]

## Status changes

### MintMCP renamed to Mintive
- was: `**Gateways** (...): MintMCP, MCP Manager, Aptible MCP Gateway, Obot.`
- now: `Mintive (formerly MintMCP)`. mintmcp.com now 308-redirects to mintive.com, whose About page says "in 2026 MintMCP became Mintive". The MCP gateway is still offered ("The Mintive MCP gateway puts approved servers behind SSO and logs each tool call"). The page gives no exact date. Third-party sources say 2026-10-12 (Dealroom) and 2026-10-15 (blog banner).
- source: https://www.mintive.com/about
- confidence: [VERIFIED] (the company's own page, for its own name; the date is unverified)

## New entries

### Security advisories against current reference servers (Nov 2026)
- now: `[VERIFIED]` modelcontextprotocol/servers published at least 10 GHSAs between 2026-11-18 and 2026-11-27.
  - **mcp-server-git, two High:** GHSA-h2g3-rwxm-xfm3 (`git_merge` runs `gc.recentObjectsHook` from repo config) and GHSA-6663-fm5v-gqm5 (repo config can run programs through the Git LFS filter).
  - **mcp-server-git, Moderate:** credential redaction bypass, env-var disclosure, and `git_show` reading outside `--repository`.
  - **Memory server, Moderate:** temp-path race in `saveGraph`.
  - **mcp-server-fetch, Low:** incomplete fix for GHSA-3rxj-6jhw-qfv7.
  - **Unnamed packages:** a symlink-swap escape from `allowedDirectories` and repo-root retargeting.
  - Pin to patched releases. Treat the Git server with repo-supplied config as code execution.
- source: https://github.com/modelcontextprotocol/servers/security/advisories
- confidence: [VERIFIED]
- why include: The file lists these reference servers as current and has a Security section. High-severity code execution in the Git server changes the "is this safe?" answer for a server the file presents as current.

### Skills over MCP (public beta)
- now: `[VERIFIED]` Since Claude Code v2.1.331, MCP servers can provide Skills alongside their tools (public beta).
  - Requirements: a supported model and a direct Anthropic connection.
  - Not supported in `claude -p`, cloud sessions, the Agent SDK, or GitHub Actions.
  - Anthropic scans skills only from Directory connectors added on claude.ai, and from custom connectors when an Enterprise organization's scanning setting is on.
  - Permission rule syntax: `Skill(mcp__<server>__*)`.
- source: https://code.claude.com/docs/en/mcp (section "Use skills from MCP servers")
- confidence: [VERIFIED]
- why include: It weakens the selection rule's "Skill vs. MCP" split, and it adds an attack surface the Security section should name: servers can change skills at any time.

## Could not verify

- **Official registry "17,000+ servers" `[REPORTED]`:** registry.modelcontextprotocol.io showed no count; its list was stuck on "Loading servers…". Secondary sources disagree: 30,375 (2026-09-10), 31,486 (a mirror, 2026-09-15), and 39,238 (2026-10-04, via the registry API, dev.to/devtoolhub). Mark it `[DISPUTED]` with "17,000+ (file) vs 30k–39k (third-party API reads, Sep–Oct 2026)" until someone queries the registry API directly.
- **Exa "most-used web-search server for coding agents" `[REPORTED]`:** I found no usage ranking, only GitHub stars (~5.2k, Nov 2026, from a directory). There is still no source for "most-used".
- **Aptible MCP Gateway:** The gateway search returned no results for it. I couldn't confirm the product still exists.
- **MCP Manager:** A single third-party profile (ai-market-watch.com) says Usercentrics acquired it on 2026-01-14. That predates the last verification and has no primary source, so a human should check it.
- **Postgres MCP Pro (crystaldba/postgres-mcp):** The repo is not archived and still has `--access-mode=restricted` (read-only transactions). I couldn't establish recent commit activity: the page shows no dates, and a third-party listing reports "last push 90 days ago" with no snapshot date. Its README also says the SSE and Streamable HTTP transports have no authentication, which is worth adding if the recommendation stays.
- **CVE-2026-134492 (Anthropic mcp-server-fetch IPv6 SSRF):** This appeared on one aggregator (radar.offseq.com). A follow-up search found no NVD, OSV or GHSA record, and it isn't in the servers repo's advisory list I could see. I left it out.
- **CSA note (2026-07-01) and "NSA/CISA-adjacent guidance (June 2026)":** The file gives no URL for either, so I couldn't re-check them.
- **Prompt-injection check:** No fetched page tried to instruct this agent. The Context7 README has a sample user rule, and postgres-mcp has a note to "AI agents" to read its spec; both are documentation, and I ignored them.

## No longer relevant

none found

Sources:
- https://github.com/modelcontextprotocol/servers
- https://github.com/modelcontextprotocol/servers/security/advisories
- https://code.claude.com/docs/en/mcp
- https://github.com/oraios/serena
- https://github.com/upstash/context7
- https://github.com/microsoft/playwright-mcp
- https://github.com/github/github-mcp-server
- https://github.com/crystaldba/postgres-mcp
- https://www.mintive.com/about
- https://arxiv.org/abs/2506.13538
- https://registry.modelcontextprotocol.io/
- https://dev.to/amareswer/the-mcp-registry-by-the-numbers-38nc
- https://devtoolhub.com/mcp-registry-by-the-numbers/
- https://www.ai-market-watch.com/company/mcp-manager
- https://radar.offseq.com/threat/cve-2026-134492-cwe-918-server-side-request-forgery-in-anthropic-mcp-server-fetch-4a9f73a85da9e60f
- https://enterprisedna.co/directories/mcp/crystaldba-postgres-mcp
