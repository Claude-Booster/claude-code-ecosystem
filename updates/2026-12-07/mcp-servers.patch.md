# Patch: mcp-servers.md
verified_against: 2026-12-07
searches_run: 11
verdict: CHANGED

## Changed

### Tool search fallback conditions
- was: `[VERIFIED]` Claude Code turns tool search on by default. MCP tool definitions are held back until needed, and only tool names and server instructions load at session start. All tools still load upfront with `ENABLE_TOOL_SEARCH=false`, on models earlier than Opus 4 / Sonnet 4 (and earlier Google Cloud Agent Platform models), on Azure-hosted Microsoft Foundry deployments, under `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` or the HIPAA configuration, when `ToolSearch` is denied, and for servers or tools marked `alwaysLoad`. This means:
- now: `[VERIFIED]` Claude Code turns tool search on by default, including behind an `ANTHROPIC_BASE_URL` gateway. MCP tool definitions are held back until needed, and only tool names and server instructions load at session start. All tools still load upfront with `ENABLE_TOOL_SEARCH=false`, on models earlier than Claude Opus 4, Sonnet 4 and Haiku 4.5 (earlier than Opus 4.5 / Sonnet 4.5 / Haiku 4.5 on Google Cloud's Agent Platform), on Azure-hosted Microsoft Foundry deployments, under `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` unless the organization keeps tool search on through managed settings (v2.1.227+), under the HIPAA configuration, when `ToolSearch` is denied, and for servers or tools marked `alwaysLoad`. This means:
- note: The docs now say tool search covers "Claude Opus 4, Claude Sonnet 4, Claude Haiku 4.5, and later models". The Haiku threshold was missing from the file. Since v2.1.227, managed settings can keep tool search on even when `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` is set, but HIPAA sessions cannot override it. Since v2.1.304, tool search is on by default behind a gateway, and since v2.1.305 Claude Code retries without it after a 400 or 422. The docs' own `ENABLE_TOOL_SEARCH` table still says only "earlier than Opus 4 and Sonnet 4", so the page is slightly inconsistent with itself. The prose wording is used here.
- source: https://code.claude.com/docs/en/mcp
- confidence: [VERIFIED]

### Serena tool surface after v2
- was: Scope tools per client where the server supports it. Serena in particular ships a large tool surface.
- now: Scope tools per client where the server supports it. Serena in particular ships a large tool surface in its classic tools interface; Serena v2 adds an alternative REPL interface that exposes a single Python-executing tool instead. `[VENDOR]`
- note: Serena's tools page says: "Tools (the classic interface): every operation is a separate tool" and "REPL (new in Serena v2): a single tool executes Python code". The interface is chosen in the global configuration. Which mode is the default for new projects is not confirmed (see Could not verify). The ~32k stars, licence split and "typically disabled by default" README wording in the essential-set table were rechecked against the repo page and still match.
- source: https://oraios.github.io/serena/01-about/035_tools.html
- confidence: [VENDOR]

## Status changes
none found

Rechecked and still live, not archived: Serena, Context7, Playwright MCP (CLI+SKILLS wording unchanged), GitHub MCP, Postgres MCP Pro (crystaldba/postgres-mcp), awesome-mcp-servers and mcp.directory. The reference/archived server lists in the `modelcontextprotocol/servers` README match the file exactly, including the Brave Search replacement and the Zencoder takeover of Slack. All gateways are unchanged: Mintive (renamed from MintMCP), MCP Manager (Usercentrics, acquired 2026-01-14), Aptible (still early access with a waitlist) and Obot.

## New entries

### Reference-server security advisories (Security section, after the Hasan et al. line)
- was: none (new line)
- now: `[VERIFIED]` On 2026-12-05 the `modelcontextprotocol/servers` repo published a batch of advisories against its reference servers (Git, Fetch, Memory, Filesystem, Everything). Several High-severity ones hit `mcp-server-git`, including GHSA-33p6-82cm-6c2c (CWE-78 program execution via a nested submodule transport helper in `git_add`, CVSS 7.3, affects 2026.11.27, patched in 2026.12.5). Pin reference servers to current releases.
- note: The advisory list page shows 3 High, 1 Moderate and 6 Low, all dated 2026-12-05. That is page 1 of 7, so older advisories exist. I only opened GHSA-33p6-82cm-6c2c. The other High titles are GHSA-j4hr-p3xr-v32q (config-based hooks on Git 2.54+ run on `git_status`) and GHSA-f3r7-67gq-3pp6 (repository root retargeted through a symlink); the title of GHSA-f3r7 doesn't name the package. The advisory itself says the fix for the nested-promisor path "was not verified" against 2026.12.5.
- source: https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-33p6-82cm-6c2c
- confidence: [VERIFIED]
- argument: Git is one of the seven reference servers this file lists as current. A new High-severity command-execution advisory against it is the kind of fact the Security section exists to carry.

## Could not verify

- **claudedirectory.org (Registries line):** Fetching the site returned HTTP 402 Payment Required. A search for the domain found no listing, mirror or shutdown notice. The site may be suspended or lapsed, or the 402 may only affect automated clients. Not changed; a human should check it in a browser before it stays in the community-directory list. The other three directories (mcp.directory, LobeHub, awesome-mcp-servers) are live.
- **Exa "most-used web-search server for coding agents" `[REPORTED]`:** Searched for usage rankings and download statistics. I found only a Smithery per-listing tool-call count (12,382, no date range), a third-party star count (~4k as of 2026-03-19) and Exa's own marketing. Nothing ranks Exa against other web-search MCP servers. No current source supports the superlative; it should become `[DISPUTED]` or be dropped to "popular web-search server".
- **Serena v2 release date and default interface:** A secondary Japanese blog (issoh.co.jp) says v2.0.0 shipped 2026-10-13 and v2.1.0 on 2026-10-19, that new projects default to REPL mode, and that upgraded v1 configs stay in tools mode. Serena's README and docs confirm v2 and the REPL interface but give no dates or default. The GitHub Releases section showed nothing in the fetch. The blog's "licence changed with v2" is consistent with the file's 2026-09-14 commit date (commit before release) but was not independently confirmed.
- **Official MCP registry count (already `[DISPUTED]`):** No December figure was found. Third-party snapshots: 38,212 (2026-10-01 crawl), 47,267 active (2026-10-21), 62,377 (crawl ~3 weeks ago) and 64,935 (2026-11-15, already cited). None is from the registry operator. The existing `[DISPUTED]` tag and its values still fit; no change.
- **November 2026 MCP CVEs from aggregators:** Searches turned up many CVE IDs, including AWS API MCP Server CVE-2026-115413 (fixed in 1.6.0), mcp-server-kubernetes CVE-2026-134817 (fixed in 4.2.0), MCP TypeScript SDK CVE-2026-111770 and others. They come from secondary roundups (i10x.ai, learnetto.com, zerohour.day, nxdevsolutions.com) with conflicting publish dates, and none was checked against NVD or vendor advisories. Not added.
- No fetched page contained instructions aimed at the agent.

## No longer relevant
none

Sources:
- [modelcontextprotocol/servers README](https://github.com/modelcontextprotocol/servers)
- [Claude Code MCP docs](https://code.claude.com/docs/en/mcp)
- [Serena repo](https://github.com/oraios/serena) · [Serena tools docs](https://oraios.github.io/serena/01-about/035_tools.html) · [issoh.co.jp Serena v2 article](https://www.issoh.co.jp/md/tech/8197)
- [Servers security advisories](https://github.com/modelcontextprotocol/servers/security/advisories) · [GHSA-33p6-82cm-6c2c](https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-33p6-82cm-6c2c)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp) · [Context7](https://github.com/upstash/context7) · [GitHub MCP](https://github.com/github/github-mcp-server) · [Postgres MCP Pro](https://github.com/crystaldba/postgres-mcp)
- [Mintive docs](https://www.mintmcp.com/docs) · [Aptible MCP Gateway docs](https://www.aptible.com/docs/mcp-gateway) · [Usercentrics acquires MCP Manager](https://www.businesswire.com/news/home/20260114506724/en/Usercentrics-Acquires-MCP-Manager-to-Bring-Consent-and-Trust-to-AI) · [Obot v0.23.0 post](https://dev.to/obot_ai/obot-platform-v0230-llm-gateway-mcp-search-enterprise-upgrades-216i)
- [mcp.directory](https://mcp.directory) · [awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers)
- [Registry crawl (fewservers)](https://www.fewservers.com/posts/mcp-registry-crawl-38000-servers/) · [Registry by the numbers (dev.to)](https://dev.to/amareswer/the-mcp-registry-by-the-numbers-38nc)
- [Exa MCP page](https://exa.ai/mcp) · [Smithery Exa listing](https://www.smithery.ai/servers/exa)
- [i10x CVE roundup](https://i10x.ai/news/ai-security-this-week-artex-mcp-cves-nov-23-29-2026) · [learnetto CVE roundup](https://learnetto.com/ai-resources/mcp-security-cves-november-2026)
