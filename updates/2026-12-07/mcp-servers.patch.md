# Patch: mcp-servers.md
verified_against: 2026-12-07
searches_run: 11
verdict: CHANGED

## Changed

### Tool-search fallbacks: managed-settings override and `--tools`
- was: `[VERIFIED]` Claude Code turns tool search on by default. MCP tool definitions are held back until needed, and only tool names and server instructions load at session start. All tools still load upfront with `ENABLE_TOOL_SEARCH=false`, on models earlier than Opus 4 / Sonnet 4 (and earlier Google Cloud Agent Platform models), on Azure-hosted Microsoft Foundry deployments, under `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` or the HIPAA configuration, when `ToolSearch` is denied, and for servers or tools marked `alwaysLoad`. This means:
- now: `[VERIFIED]` Claude Code turns tool search on by default. MCP tool definitions are held back until needed, and only tool names and server instructions load at session start. All tools still load upfront with `ENABLE_TOOL_SEARCH=false`, on models earlier than Opus 4 / Sonnet 4 (and earlier Google Cloud Agent Platform models), on Azure-hosted Microsoft Foundry deployments, under `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` (unless an organization keeps tool search on through managed settings, v2.1.227+) or the HIPAA configuration, when `ToolSearch` is denied or left out of `--tools`, and for servers or tools marked `alwaysLoad`. This means:
- note: Everything else on this line still matches the docs' "Configure tool search" section word for word in substance: Opus 4 / Sonnet 4 / Haiku 4.5 on the Anthropic API, Opus 4.5+ on Agent Platform, the Foundry rejection, and the HIPAA rule that can't be overridden. The two additions are the managed-settings override for the betas-disable variable, and leaving `ToolSearch` out of `--tools`, which now has the same effect as denying it.
- source: https://code.claude.com/docs/en/mcp
- confidence: [VERIFIED]

## Status changes

### Serena v2 ships a REPL-based agent interface
- was: Highest leverage on large codebases. `[VERIFIED]` ~32k stars (GitHub repo page, 2026-12-01) `[VENDOR]` Serena's README says its basic file and shell tools (`search_for_pattern`, `replace_content`, `list_dir`, `find_file`, `read_file`, `execute_shell_command`) are "typically disabled by default" when it runs inside harnesses such as Claude Code. Tools can be scoped through YAML at the global, launch-command, project, context and mode levels. Scoping is still advised.
- now: Highest leverage on large codebases. `[VERIFIED]` ~32k stars (GitHub repo page, 2026-12-07) `[VENDOR]` The README announces that "Serena v2 with the new REPL-based agent interface has been released"; in REPL mode the agent gets a single Python-executing tool instead of many discrete tools, so check which interface a given install uses. `[VENDOR]` Serena's README says its basic file and shell tools (`search_for_pattern`, `replace_content`, `list_dir`, `find_file`, `read_file`, `execute_shell_command`) are "typically disabled by default" when it runs inside harnesses such as Claude Code. Tools can be scoped through YAML at the global, launch-command, project, context and mode levels. Scoping is still advised.
- note: The repo is not archived, the star count (32.0k) and the per-component licence (GPL-3.0-or-later for the app, MIT for SolidLSP) are unchanged, and the "typically disabled by default" wording is still there. One secondary source (issoh.co.jp) gives v2.0.0 as 2026-10-13 and v2.1.0 as 2026-10-19, and says new configs default to REPL mode while upgraded v1 projects keep tools mode. The official repo doesn't confirm those dates or defaults, so they are left out of `now:`. The REPL-mechanics description comes from Greptile's auto-generated docs, not from Oraios. Consider tightening it if the reviewer wants the line to carry only README text.
- source: https://github.com/oraios/serena
- confidence: [VENDOR]

## New entries

### Reference-server security advisories (2026-12-05)
- was: (none: insert as a new paragraph directly after the Hasan et al. 2025 paragraph in "Security")
- now: `[VERIFIED]` On 2026-12-05 the `modelcontextprotocol/servers` repo published a batch of security advisories against its own reference servers. They include two High-severity `mcp-server-git` issues (a nested submodule transport helper run through `git_add`, and config-based hooks on Git 2.54+ running on `git_status` despite hook hardening), a High-severity repository-root retarget through a symlink, plus lower-severity issues in Fetch, Memory, Filesystem and Everything. The reference servers are not production-hardened, so pin to patched releases or don't use them.
- note: The advisories list has 7 pages and only page 1 was read, so there may be more. The page shows no CVE IDs. Aggregators report other November 2026 MCP CVEs (AWS API MCP Server CVE-2026-115413, mcp-server-kubernetes CVE-2026-134817, TypeScript SDK CVE-2026-111770), but I only saw those on secondary sites and did not confirm them against NVD, so they are not included.
- source: https://github.com/modelcontextprotocol/servers/security/advisories
- confidence: [VERIFIED]
- argument: The file recommends reference servers (Git, Fetch, Filesystem, Memory) and has a Security section. High-severity advisories against those exact servers, published after the last verification, belong in it.

## Could not verify

- **Exa "most-used web-search server for coding agents" `[REPORTED]`**: I searched for usage rankings and telemetry. I found only GitHub stars (about 5.2k, Enterprise DNA directory, Nov 2026), Exa's own marketing, and a Firecrawl (competitor) blog listing Exa next to Tavily and Brave. Nothing measures usage. Recommend `[DISPUTED]`, or drop the "most-used" qualifier.
- **Official MCP registry count (already `[DISPUTED]`)**: There is still no official total. More third-party figures turned up: 52,042 latest-version servers on 2026-10-28 (a third-party API tally); 44,805 distinct names on 2026-10-17 and 53,075 records on 2026-11-01 (apitracker.io); 30,375 servers on 2026-09-10 (a dev.to analysis). These spread even further than the two figures already in the file, so the `[DISPUTED]` tag still fits. I didn't change the text because no figure is authoritative.
- **Gateways line**: Mintive is confirmed as the rebrand of MintMCP (mintmcp.com redirects; vendor docs are titled "Introduction to Mintive"). Several secondary sources date the rebrand to 2026-10-12. Aptible MCP Gateway is still early access with a waitlist, per Aptible's docs. MCP Manager is still Usercentrics, acquired 2026-01-14. Obot is active, with v0.28.0 as the latest seen. No change needed; I'm noting this only to show the line was checked.
- **Postgres MCP Pro**: Bytebase and directory listings say the project is barely maintained (last tagged release v0.3.0 in May 2025). But the GitHub commits page shows commits through 2026-11-30, and the README still documents `--access-mode=restricted`, which is read-only. The primary source wins, so the recommendation stands. Release cadence is still unclear because the releases list didn't render.
- **Chrome DevTools MCP, Figma, Sentry, Linear, Jira/Atlassian, Notion, Supabase, Slack, Firecrawl**: A search for deprecation or shutdown news after 2026-10-12 found nothing for these vendors. The hits were Google Cloud API Registry MCP (shut down 2026-07-30), Sanity's local server (archived 2026-07-01), and the Salesforce DX MCP server (reportedly no releases after 2026-11-02, single third-party source). None of those are in the file. I didn't fetch each vendor's repo individually.
- No fetched page contained instructions aimed at the agent.

## No longer relevant

none found

Sources:
- [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)
- [modelcontextprotocol/servers security advisories](https://github.com/modelcontextprotocol/servers/security/advisories)
- [Claude Code MCP docs](https://code.claude.com/docs/en/mcp)
- [oraios/serena](https://github.com/oraios/serena)
- [issoh.co.jp Serena article](https://www.issoh.co.jp/md/tech/8197)
- [Greptile Serena REPL docs](https://www.greptile.com/grepository/oraios/serena/docs/serena-repl-and-api)
- [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp)
- [upstash/context7](https://github.com/upstash/context7)
- [github/github-mcp-server](https://github.com/github/github-mcp-server)
- [crystaldba/postgres-mcp commits](https://github.com/crystaldba/postgres-mcp/commits/main)
- [Mintive docs](https://www.mintmcp.com/docs)
- [Aptible MCP Gateway docs](https://www.aptible.com/docs/mcp-gateway)
- [Usercentrics acquires MCP Manager](https://www.businesswire.com/news/home/20260114506724/en/Usercentrics-Acquires-MCP-Manager-to-Bring-Consent-and-Trust-to-AI)
- [Obot v0.28.0](https://newreleases.io/project/github/obot-platform/obot/release/v0.28.0)
- [apitracker.io MCP statistics 2026-11-01](https://apitracker.io/mcp-statistics/2026-11-01)
- [Exa MCP directory listing](https://enterprisedna.co/directories/mcp/exa-labs-exa-mcp-server)
- [Firecrawl web search MCP roundup](https://www.firecrawl.dev/blog/best-web-search-mcp)
