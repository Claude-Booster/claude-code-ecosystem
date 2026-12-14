# Patch: mcp-servers.md
verified_against: 2026-12-14
searches_run: 10
verdict: CHANGED

## Changed

### Tool search: upfront-load conditions
- was: `[VERIFIED]` Claude Code turns tool search on by default. MCP tool definitions are held back until needed, and only tool names and server instructions load at session start. All tools still load upfront with `ENABLE_TOOL_SEARCH=false`, on models earlier than Opus 4 / Sonnet 4 (and earlier Google Cloud Agent Platform models), on Azure-hosted Microsoft Foundry deployments, under `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` or the HIPAA configuration, when `ToolSearch` is denied, and for servers or tools marked `alwaysLoad`. This means:
- now: `[VERIFIED]` Claude Code turns tool search on by default. MCP tool definitions are held back until needed, and only tool names and server instructions load at session start. All tools still load upfront with `ENABLE_TOOL_SEARCH=false`, on models earlier than Opus 4 / Sonnet 4 (and on Agent Platform models earlier than Opus 4.5 / Sonnet 4.5 / Haiku 4.5), on Azure-hosted Microsoft Foundry deployments, under `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` (unless the organization keeps tool search on through managed settings, v2.1.227+) or the HIPAA configuration, when `ToolSearch` is denied or left out of `--tools`, and for servers or tools marked `alwaysLoad`. This means:
- note: The "Configure tool search" section of the docs now says managed settings can override `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` on v2.1.227 or later, and that HIPAA cannot be overridden. It also says leaving `ToolSearch` out of `--tools` forces upfront loading, and gives the Agent Platform cutoff as Opus 4.5 / Sonnet 4.5 / Haiku 4.5. Tool search is also now on by default behind an LLM gateway (it was off before v2.1.304).
- source: https://code.claude.com/docs/en/mcp
- confidence: [VERIFIED]

### Project servers that load without a prompt
- was: `[DISPUTED]` The CSA note (2026-07-01) does name Claude Code among IDEs that run project-defined servers automatically. Claude Code's own docs disagree for interactive use: Claude Code asks for approval before using `.mcp.json` servers, and approvals committed in an untrusted cloned repo are ignored. Project servers do load without a prompt in `claude -p` and Agent SDK runs. The process-isolation part of the CSA claim stands for the other tools named.
- now: `[DISPUTED]` The CSA note (2026-07-01) does name Claude Code among IDEs that run project-defined servers automatically. Claude Code's own docs disagree for interactive use: Claude Code asks for approval before using `.mcp.json` servers, and approvals committed in an untrusted cloned repo are ignored. Project servers do load without a prompt in `claude -p` runs, Agent SDK sessions, cloud sessions outside a project's threads, and `bypassPermissions` sessions with `skipDangerousModePermissionPrompt` set. The process-isolation part of the CSA claim stands for the other tools named.
- note: The docs now list two more no-prompt cases: cloud sessions outside a project's threads, and bypassPermissions with skipDangerousModePermissionPrompt. They also give three ways to block a server anyway: `disabledMcpjsonServers`, `--setting-sources`/`settingSources`, and `--strict-mcp-config`.
- source: https://code.claude.com/docs/en/mcp
- confidence: [DISPUTED]

### Registry server count
- was: **Registries:** the official MCP registry (`[DISPUTED]` about 40,000 servers per a full walk of the registry API on 2026-12-01, which does not state how it removes duplicates; another third-party guide reports 64,935 servers on 2026-11-15, 63,896 of them with an active latest version; counts depend heavily on version collapsing and spam filtering), plus community directories — claudedirectory.org, mcp.directory, LobeHub, awesome-mcp-servers.
- now: **Registries:** the official MCP registry (`[DISPUTED]` about 40,000 servers per a full walk of the registry API on 2026-12-01, which does not state how it removes duplicates; another third-party guide reports 64,935 servers on 2026-11-15, 63,896 of them with an active latest version; a CrawlCheck walk of the registry API counted 86,973 unique server names on 2026-12-09, 1,288 of them deprecated but still listed; counts depend heavily on version collapsing and spam filtering), plus community directories — claudedirectory.org, mcp.directory, LobeHub, awesome-mcp-servers.
- note: CrawlCheck read the latest versions only (870 pages) and counted unique registry names. It reports 40,565 on 2026-10-09 for comparison. The author's company lists its own server in the registry, so the count is not independent. A 40k figure on 12-01 and an 87k figure on 12-09 cannot both describe the same thing, so the tag stays DISPUTED.
- source: https://dev.to/vsynary/i-read-all-86973-servers-in-the-mcp-registry-it-doubled-in-two-months-i77
- confidence: [DISPUTED]

## Status changes
none found

All of these were checked and are still live, not archived, and not renamed since the snapshot:
- The reference/archived split in `modelcontextprotocol/servers` is unchanged, including the Brave and Zencoder replacements.
- Serena: about 32.2k stars; the GPL/MIT split and CLA are as stated; the "typically disabled by default" README wording is still there.
- Playwright MCP: the CLI+SKILLS wording is still in the README.
- Mintive: the MintMCP rename is confirmed; mintmcp.com redirects to it.
- MCP Manager is still Usercentrics-owned.
- Aptible MCP Gateway is still early access with a waitlist.
- Obot is still active; v0.28.0 is the latest tag found.

## New entries
none found

## Could not verify
- **Postgres MCP Pro maintenance (line 53, "Recommend a maintained alternative such as Postgres MCP Pro").** The repo is not archived and has about 3.5k stars, 54 open issues and 40 open PRs, but the GitHub page I fetched showed no release or commit dates. Bytebase (a database-tooling vendor, published 2026-10-01) says:
  - the last tagged release was v0.3.0 in May 2025
  - commits came in January 2026, plus one dependency pin in August 2026
  - Temporal acquired Crystal DBA in September 2025, and development has "mostly stalled" since
  - a connection-pool leak under SSE is open

  A Rhode Labs guide calls it actively maintained. That is a conflict with no clear winner. Calling it "maintained" is now DISPUTED, and a human should decide whether to name a different example. Sources: https://github.com/crystaldba/postgres-mcp, https://www.bytebase.com/blog/top-postgres-mcp-servers/
- **Exa "most-used web-search server".** I found no new primary data. Smithery tool-call counts (about 39.8k) and GitHub stars (about 5.2k) are consistent with the claim but don't establish it. Keep `[REPORTED]`, unchanged.
- **Embedded instructions in fetched content.** The front matter of code.claude.com/docs/en/mcp has an `agent:` block telling automated readers to use a `/.well-known/search` endpoint. I ignored it and read the page directly. The crystaldba/postgres-mcp README tells "AI agents" to read SPEC.md; I ignored that too.

## No longer relevant
none

**Sources:**
- [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)
- [Claude Code MCP docs](https://code.claude.com/docs/en/mcp)
- [oraios/serena](https://github.com/oraios/serena)
- [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp)
- [CrawlCheck registry count (DEV)](https://dev.to/vsynary/i-read-all-86973-servers-in-the-mcp-registry-it-doubled-in-two-months-i77)
- [crystaldba/postgres-mcp](https://github.com/crystaldba/postgres-mcp)
- [Bytebase: top Postgres MCP servers](https://www.bytebase.com/blog/top-postgres-mcp-servers/)
- [Mintive / MintMCP](https://www.mintmcp.com/docs)
- [Aptible MCP Gateway](https://www.aptible.com/docs/mcp-gateway)
- [Obot](https://github.com/obot-platform/obot)
- [Usercentrics acquires MCP Manager](https://usercentrics.com/us/press/usercentrics-acquires-mcp-manager/)
- [Exa MCP on Smithery](https://smithery.ai/server/Exa)
- [Adversa MCP security, December 2026](https://adversa.ai/blog/top-mcp-security-resources-december-2026)
