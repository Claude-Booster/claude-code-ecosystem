# Patch: mcp-servers.md
verified_against: 2026-12-14
searches_run: 12
verdict: CHANGED

## Changed

### Tool-search upfront-loading conditions
- was: `[VERIFIED]` Claude Code turns tool search on by default. MCP tool definitions are held back until needed, and only tool names and server instructions load at session start. All tools still load upfront with `ENABLE_TOOL_SEARCH=false`, on models earlier than Opus 4 / Sonnet 4 (and earlier Google Cloud Agent Platform models), on Azure-hosted Microsoft Foundry deployments, under `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` or the HIPAA configuration, when `ToolSearch` is denied, and for servers or tools marked `alwaysLoad`. This means:
- now: `[VERIFIED]` Claude Code turns tool search on by default. MCP tool definitions are held back until needed, and only tool names and server instructions load at session start. All tools still load upfront with `ENABLE_TOOL_SEARCH=false`, below the context threshold under `ENABLE_TOOL_SEARCH=auto` (10% by default, or `auto:N`), on models earlier than Opus 4 / Sonnet 4, on Google Cloud Agent Platform models earlier than Opus 4.5 / Sonnet 4.5 / Haiku 4.5, on Azure-hosted Microsoft Foundry deployments, under `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` (unless the organization's managed settings keep tool search on, v2.1.227+) or the HIPAA configuration, when `ToolSearch` is denied or left out of `--tools`, and for servers or tools marked `alwaysLoad`. This means:
- note: Nothing here contradicts the old line. The docs are just more specific now in four places: the Agent Platform model cutoff is named (Opus 4.5 / Sonnet 4.5 / Haiku 4.5), `auto` threshold mode exists, managed settings can override `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS`, and leaving `ToolSearch` out of `--tools` also forces upfront loading. The docs confirm that HIPAA still forces tool search off with no override. They also say a per-tool `"anthropic/alwaysLoad": false` can keep a tool deferred on some server types (v2.1.285+). I left that out as too detailed for this file.
- source: https://code.claude.com/docs/en/mcp
- confidence: [VERIFIED]

### Official registry server count
- was: **Registries:** the official MCP registry (`[DISPUTED]` about 40,000 servers per a full walk of the registry API on 2026-12-01, which does not state how it removes duplicates; another third-party guide reports 64,935 servers on 2026-11-15, 63,896 of them with an active latest version; counts depend heavily on version collapsing and spam filtering), plus community directories — claudedirectory.org, mcp.directory, LobeHub, awesome-mcp-servers.
- now: **Registries:** the official MCP registry (`[DISPUTED]` about 40,000 servers per a full walk of the registry API on 2026-12-01, which does not state how it removes duplicates; another third-party guide reports 64,935 servers on 2026-11-15, 63,896 of them with an active latest version; a third-party census that walked `GET /v0/servers` on 2026-12-09 counted 86,956 distinct server names, 85,667 with an active latest version, deleted servers excluded and names compared exactly; counts depend heavily on version collapsing and spam filtering), plus community directories — claudedirectory.org, mcp.directory, LobeHub, awesome-mcp-servers.
- note: All three sources are third-party. The Dec 9 census is the only one that documents its method (one record per name, flagged `isLatest`, 2,559 deleted servers counted separately). It gives about twice the Dec 1 figure taken eight days earlier, so this stays `[DISPUTED]`. I did not query the registry myself.
- source: https://www.stingrai.io/blog/mcp-server-registry-census-2026
- confidence: [DISPUTED]

## Status changes
none found

I checked each of these and found no archiving, shutdown, rename or breaking change:
- **Serena:** about 32.2k stars, licence still split GPL-3.0-or-later / MIT, README wording on default-disabled tools and YAML scoping unchanged.
- **Playwright MCP:** not archived, "CLI+SKILLS" wording unchanged.
- **Context7:** no shutdown found.
- **GitHub MCP:** no November 2026 breaking change found. The v2.0.0 / stateless-spec change dates from July 2026.
- **Postgres MCP Pro:** not archived, no deprecation notice.
- **Gateways:** Mintive was renamed from MintMCP on 2026-10-12, which the file already reflects. MCP Manager is still with Usercentrics. Aptible MCP Gateway is still early access with a waitlist. Obot was not acquired.
- **Second tier:** the reference-server current/archived split, the Brave replacement and the Slack/Zencoder notes are unchanged. Linear dropped SSE transport earlier in 2026, which is not a status change for the server.

## New entries

### Everything reference server: cross-origin environment-variable exfiltration (GHSA-mvf5-2qqv-rg3c)
- was: (new line in Security, after the Hasan et al. paragraph)
- now: `[VERIFIED]` GHSA-mvf5-2qqv-rg3c (published 2026-10-25, CVSS 6.5, no CVE): `@modelcontextprotocol/server-everything` over SSE or StreamableHTTP listened on all interfaces with wildcard CORS and no auth, and its `get-env` tool returned the full process environment, so any web page the developer visited could read API keys. Affected >= 2025.9.24, <= 2026.8.31 and >= 1.0.0, < 2.0.1. Fixed in 2.0.1. The default stdio transport is not affected. Test servers are not safe to leave running.
- note: Published after the last verification date. It affects one of the seven current reference servers this file names.
- source: https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-mvf5-2qqv-rg3c
- confidence: [VERIFIED]
- why it clears the bar: it is a first-party advisory against a server the file lists as current, and it is a concrete case of the "isolate servers holding sensitive credentials" control.

## Could not verify

- **Exa "most-used web-search server for coding agents" `[REPORTED]`:** I searched for 2026 Exa MCP news and found only product pages and directory listings. Nothing confirms or contradicts the usage ranking. Keep the existing tag. Re-check next cycle.
- **Postgres MCP Pro maintenance activity:** the repo is not archived and has 54 open issues and 40 open PRs. The repo page showed no commit dates or releases, though, and one aggregator (hexmos) gives the last update as 2026-02-19. I could not tell from a primary source whether it is actively maintained. It is still fine to recommend as a non-archived option, but a human should look at the commit history.
- **November 2026 MCP CVE roundups** (nxdevsolutions.com, texial.net): these list many CVE IDs (Dynatrace, AWS Serverless/API MCP servers, IBM ContextForge and others) without linking to NVD or vendor advisories, and one gives 2025 CVE numbers a November 2026 date. None involve servers this file names, so I added none of them.
- **Prompt injection:** none of the fetched pages contained instructions aimed at the agent.

## No longer relevant
none

The patch makes two changes and adds one entry; the rest of the file still holds up:
- **Tool search:** the line now matches the current Claude Code docs, which add four conditions the old line didn't spell out.
- **Registry count:** a Dec 9 census found 86,956 servers. That is about twice the Dec 1 figure, so the count stays `[DISPUTED]` with all three numbers.
- **New security entry:** a first-party advisory dated 2026-10-25 against the Everything reference server. It applies only when the server runs over HTTP; the default stdio setup isn't affected.

No named tool turned out to be archived, renamed or shut down.

Sources:
- [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)
- [Claude Code MCP docs](https://code.claude.com/docs/en/mcp)
- [GHSA-mvf5-2qqv-rg3c](https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-mvf5-2qqv-rg3c)
- [Adversa Nov 2026 MCP security roundup](https://adversa.ai/blog/top-mcp-security-resources-november-2026/)
- [Stingrai registry census](https://www.stingrai.io/blog/mcp-server-registry-census-2026)
- [oraios/serena](https://github.com/oraios/serena)
- [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp)
- [crystaldba/postgres-mcp](https://github.com/crystaldba/postgres-mcp)
- [Mintive rename announcement](https://www.mintmcp.com/blog/meet-mintive)
- [Aptible MCP Gateway docs](https://www.aptible.com/docs/mcp-gateway)
- [Usercentrics acquires MCP Manager](https://usercentrics.com/press/usercentrics-acquires-mcp-manager/)
- [Obot](https://github.com/obot-platform/obot)
- [GitHub MCP Server changelog (2026-07-23)](https://github.blog/changelog/2026-07-23-github-mcp-server-supports-the-next-mcp-specification/)
- [Exa MCP](https://exa.ai/mcp)
- [Linear MCP changelog](https://linear.app/changelog/2026-02-05-linear-mcp-for-product-management)
- [Context7 releases](https://releases.sh/upstash/context7-releases.md)
- [nxdevsolutions CVE roundup](https://nxdevsolutions.com/blog/mcp-server-cve-november-2026)
- [texial.net MCP vulnerabilities](https://texial.net/news/mcp-server-vulnerabilities-command-execution/)
- [hexmos postgres-mcp listing](https://hexmos.com/freedevtools/mcp/databases/crystaldba--postgres-mcp/)
