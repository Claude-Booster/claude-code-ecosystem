# Patch: mcp-servers.md
verified_against: 2026-12-14
searches_run: 13
verdict: CHANGED

## Changed

### Registry count: add a newer full-walk figure that conflicts with the 2026-12-01 figure
- was: **Registries:** the official MCP registry (`[DISPUTED]` about 40,000 servers per a full walk of the registry API on 2026-12-01, which does not state how it removes duplicates; another third-party guide reports 64,935 servers on 2026-11-15, 63,896 of them with an active latest version; counts depend heavily on version collapsing and spam filtering), plus community directories — claudedirectory.org, mcp.directory, LobeHub, awesome-mcp-servers.
- now: **Registries:** the official MCP registry (`[DISPUTED]` about 40,000 servers per a full walk of the registry API on 2026-12-01, which does not state how it removes duplicates; another third-party guide reports 64,935 servers on 2026-11-15, 63,896 of them with an active latest version; a CrawlCheck walk of the registry API on 2026-12-09 reports 86,973 server names with versions collapsed to names and no stated spam filtering, and dates 79,409 of them to 2026-12-01 or earlier; counts depend heavily on version collapsing and spam filtering), plus community directories — claudedirectory.org, mcp.directory, LobeHub, awesome-mcp-servers.
- note: The CrawlCheck walk dates each server by its earliest version, which gives 79,409 servers by 2026-12-01. That directly contradicts the "about 40,000 on 2026-12-01" figure already in the file. The 40,000 figure is close to CrawlCheck's own 2026-10-09 baseline of 40,565, so the existing source may have a stale date. I can't resolve that, so the line keeps its [DISPUTED] tag. The CrawlCheck author discloses that CrawlCheck runs the reader used for the count and has its own server listed. The same walk says 1,288 servers are marked deprecated, and a re-read of 12,083 servers found that 21.3% no longer served the tool list they had served before.
- source: https://dev.to/vsynary/i-read-all-86973-servers-in-the-mcp-registry-it-doubled-in-two-months-i77
- confidence: [DISPUTED]

### CSA / project-server approval: the docs now list more cases with no prompt, and ways to block servers
- was: `[DISPUTED]` The CSA note (2026-07-01) does name Claude Code among IDEs that run project-defined servers automatically. Claude Code's own docs disagree for interactive use: Claude Code asks for approval before using `.mcp.json` servers, and approvals committed in an untrusted cloned repo are ignored. Project servers do load without a prompt in `claude -p` and Agent SDK runs. The process-isolation part of the CSA claim stands for the other tools named.
- now: `[DISPUTED]` The CSA note (2026-07-01) does name Claude Code among IDEs that run project-defined servers automatically. Claude Code's own docs disagree for interactive use: Claude Code asks for approval before using `.mcp.json` servers, and approvals committed in an untrusted cloned repo are ignored. Project servers do load without a prompt in `claude -p` runs, Agent SDK sessions, cloud sessions outside a project's threads, and sessions started in `bypassPermissions` mode with `skipDangerousModePermissionPrompt` set in user or managed settings. `disabledMcpjsonServers`, `--setting-sources` (SDK: `settingSources`) or `--strict-mcp-config` keeps them out. The process-isolation part of the CSA claim stands for the other tools named.
- note: Taken from the primary source's "Project-scoped .mcp.json" section. The tag stays [DISPUTED] because the disagreement with CSA is still there; this edit only completes the list of cases where servers load without a prompt.
- source: https://code.claude.com/docs/en/mcp
- confidence: [DISPUTED]

## Status changes
none found

Checked and unchanged:
- **Serena:** not archived, 32.2k stars, licence split as stated, and the README text about tools disabled in harnesses matches.
- **Playwright MCP:** not archived, and the CLI+SKILLS wording matches.
- **Context7:** active, no archive notice.
- **Postgres MCP Pro:** active, and its restricted (read-only) mode still exists.
- **Mintive:** the MintMCP rebrand is confirmed.
- **MCP Manager:** still owned by Usercentrics.
- **Aptible MCP Gateway:** still early access with a waitlist.
- **Obot:** active, at v0.28.0.
- **Reference and archived server lists:** match the primary source, including the Brave and Zencoder notes.
- **Tool search rules:** match the primary docs, including Opus 4 / Sonnet 4, earlier Agent Platform models, Foundry on Azure, `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS`, HIPAA, a denied `ToolSearch` and `alwaysLoad`.

## New entries

### Advisory for the Everything reference server (Security section)
- now: `[VERIFIED]` GHSA-mvf5-2qqv-rg3c (published 2026-10-25, CVSS 6.5 moderate): the Everything reference server's SSE and Streamable HTTP transports bound to all interfaces with wildcard CORS and no authentication, and its `get-env` tool returned the whole process environment, so a web page open in the browser could read API keys. Fixed in `@modelcontextprotocol/server-everything` 2.0.1; the default stdio transport is not affected.
- note: Goes in the Security section, after the Hasan et al. line.
- source: https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-mvf5-2qqv-rg3c
- confidence: [VERIFIED]
- argument: The file lists Everything as a current reference server. This is a primary-source advisory published after the last verification, and it exposes credentials.

### MCPhantom: agents install archived reference servers from memory (Archived / do not recommend, or Security)
- now: `[VENDOR]` Glow Labs' MCPhantom research (reported 2026-11-03) found coding agents, Claude Code among them, installing archived `@modelcontextprotocol` packages from training-data memory, in one session even after npm reported the package as deprecated. Deprecated packages still install through `npx`. Glow reports four high-severity flaws without CVEs across the archived servers, including remote code execution in Puppeteer, and the maintainers will not fix the archived code. Use each service owner's own server and add npm deprecation status to approval checks.
- note: Fits after the "Check archive status before recommending any reference server by memory" line, which this finding backs up. It is press coverage of research by a security vendor, with no independent reproduction, so it gets [VENDOR].
- source: https://www.helpnetsecurity.com/2026/11/03/mcphantom-deprecated-mcp-servers/
- confidence: [VENDOR]
- argument: It shows the file's main warning (a dead server presented as live) happening in practice, and it names Claude Code.

### Smithery-hosted server URLs are dead (Archived / do not recommend)
- now: `[VERIFIED]` Smithery shut down its connection management on 2026-10-31. Server URLs on run.tools and server.smithery.ai, the Smithery API, Connect, Toolbox, accounts and API keys all stopped, and the CLI and SDKs are deprecated. smithery.ai stays up as a public directory that no longer proxies servers. Replace any Smithery-hosted URL with the vendor's official MCP URL.
- note: The source is the operator's own shutdown notice, which is the primary source for its own service status; that is why the tag is [VERIFIED] rather than [VENDOR]. Third-party reports say Arcade.dev acquired Smithery on 2026-08-05, but I did not confirm that from a primary source, so it is left out.
- source: https://smithery.ai/future
- confidence: [VERIFIED]
- argument: Old configs and guides still point at Smithery URLs, and a dead hosted endpoint shown as usable is the highest-severity error in this bundle.

## Could not verify

- **Exa as the "most-used" web-search server for coding agents** (`[REPORTED]`, Second tier line): I searched for 2026 usage or ranking data. I found only Exa's own marketing, about 5,200 GitHub stars in a directory snapshot from Oct–Nov 2026 (a measure of interest, not use), and a comparison by a competing vendor (Firecrawl) that lists Exa next to Tavily and Brave without ranking usage. No independent usage data supports "most-used", so this should become [DISPUTED] or lose the superlative.
- **Serena v2 "REPL-based agent interface":** the Serena README now says Serena v2 has been released. The releases section showed no version or date, so I could not tell whether this changes the tool-surface or scoping advice in the essential-set row.
- **Context7 hosted endpoint authentication:** a third-party page (releases.sh) says the hosted `/mcp` endpoint now requires credentials by default. The Context7 README still says only "API Key Recommended". The file makes no claim about this, but a reviewer may want to watch it.
- No fetched page contained instructions aimed at this task.

## No longer relevant
none

Sources:
- https://github.com/modelcontextprotocol/servers
- https://code.claude.com/docs/en/mcp
- https://github.com/oraios/serena
- https://github.com/microsoft/playwright-mcp
- https://github.com/upstash/context7
- https://github.com/crystaldba/postgres-mcp
- https://dev.to/vsynary/i-read-all-86973-servers-in-the-mcp-registry-it-doubled-in-two-months-i77
- https://www.helpnetsecurity.com/2026/11/03/mcphantom-deprecated-mcp-servers/
- https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-mvf5-2qqv-rg3c
- https://adversa.ai/blog/top-mcp-security-resources-november-2026/
- https://smithery.ai/future
- https://www.aptible.com/docs/mcp-gateway
- https://www.mintmcp.com/docs
- https://usercentrics.com/us/press/usercentrics-acquires-mcp-manager/
- https://obot.ai/blog/
- https://exa.ai/mcp
- https://www.firecrawl.dev/blog/best-web-search-mcp
