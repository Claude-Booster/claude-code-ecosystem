I've finished checking the sources and am now writing the patch.

# Patch: mcp-servers.md
verified_against: 2026-12-01
searches_run: 10
verdict: CHANGED

## Changed

### Tool-search sentence is truncated; fill in the upfront-load cases
- was: `[VERIFIED]` Claude Code turns tool search on by default. MCP tool definitions are held back until needed, and only tool names and server instructions load at session start. All tools still load upfront in these cases: This means:
- now: `[VERIFIED]` Claude Code turns tool search on by default. MCP tool definitions are held back until needed, and only tool names and server instructions load at session start. All tools still load upfront with `ENABLE_TOOL_SEARCH=false`, on models earlier than Opus 4 / Sonnet 4 (and earlier Google Cloud Agent Platform models), on Azure-hosted Microsoft Foundry deployments, under `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` or the HIPAA configuration, when `ToolSearch` is denied, and for servers or tools marked `alwaysLoad`. This means:
- note: The current file has a sentence that ends at "in these cases:" with no list, which looks like an earlier merge error. The cases come from the "Scale with MCP tool search" / "Configure tool search" sections of the docs.
- source: https://code.claude.com/docs/en/mcp
- confidence: [VERIFIED]

### Broken table row under Context7 (Playwright MCP row lost its first cells)
- was: | `[VENDOR]` The project is still active and not archived. Its README now says "If you are using a coding agent, you might benefit from using the CLI+SKILLS instead", and keeps MCP for long-running or exploratory work that needs persistent browser state. |
- now: | **Playwright MCP** | Microsoft | browser automation via accessibility snapshots | `[VENDOR]` The project is still active and not archived. Its README now says "If you are using a coding agent, you might benefit from using the CLI+SKILLS instead", and keeps MCP for long-running or exploratory work that needs persistent browser state. |
- note: This row's text quotes the microsoft/playwright-mcp README word for word, but the server-name, maintainer and description cells are missing. As written, it reads as if it describes Context7. On 2026-12-01 the repo was confirmed not archived and still contains the quoted README text. Restoring the row also brings the table to five servers, which matches "Five servers is already a lot."
- source: https://github.com/microsoft/playwright-mcp
- confidence: [VENDOR]

### Serena star count
- was: Highest leverage on large codebases. `[VERIFIED]` ~30k stars (GitHub repo page, 2026-10-12) `[VENDOR]` Serena's README says its basic file and shell tools (`search_for_pattern`, `replace_content`, `list_dir`, `find_file`, `read_file`, `execute_shell_command`) are "typically disabled by default" when it runs inside harnesses such as Claude Code. Tools can be scoped through YAML at the global, launch-command, project, context and mode levels. Scoping is still advised.
- now: Highest leverage on large codebases. `[VERIFIED]` ~32k stars (GitHub repo page, 2026-12-01) `[VENDOR]` Serena's README says its basic file and shell tools (`search_for_pattern`, `replace_content`, `list_dir`, `find_file`, `read_file`, `execute_shell_command`) are "typically disabled by default" when it runs inside harnesses such as Claude Code. Tools can be scoped through YAML at the global, launch-command, project, context and mode levels. Scoping is still advised.
- note: The repo page showed 31.9k. The licence split (GPL-3.0-or-later for the app, MIT for SolidLSP, plus a CLA) and the "typically disabled by default" README text were both re-confirmed with no change.
- source: https://github.com/oraios/serena
- confidence: [VERIFIED]

### Official registry server count is stale
- was: **Registries:** the official MCP registry (`[REPORTED]` 17,000+ servers), plus community directories — claudedirectory.org, mcp.directory, LobeHub, awesome-mcp-servers.
- now: **Registries:** the official MCP registry (`[REPORTED]` 38,000+ unique servers at latest version, independent crawl of the registry API on 2026-10-01; the count grows fast), plus community directories — claudedirectory.org, mcp.directory, LobeHub, awesome-mcp-servers.
- note: The fewservers crawl paged through `registry.modelcontextprotocol.io/v0/servers?version=latest` and counted 38,212 servers, 37,744 of them active. A separate crawl dated 2026-09-10 counted 30,375 unique servers out of 99,114 server-and-version records (https://devtoolhub.com/mcp-registry-by-the-numbers/). The two crawls fit together as a growth curve, so they don't conflict. A figure of 64,935 for 2026-11-15 shows up in one third-party guide that gives no method, so it is not used here. The registry UI did not load when fetched, so it gave no first-party count.
- source: https://www.fewservers.com/posts/mcp-registry-crawl-38000-servers/
- confidence: [REPORTED]

## Status changes

### MintMCP renamed to Mintive; MCP Manager acquired by Usercentrics
- was: **Gateways** (worth it past ~5 servers or any multi-user setup): MintMCP, MCP Manager, Aptible MCP Gateway, Obot. They centralize the trust boundary: server allowlisting, tool-level access control, audit logging, credential management.
- now: **Gateways** (worth it past ~5 servers or any multi-user setup): Mintive (formerly MintMCP), MCP Manager (Usercentrics), Aptible MCP Gateway (early access, waitlist), Obot. They centralize the trust boundary: server allowlisting, tool-level access control, audit logging, credential management.
- note: Mintive's CEO announced "MintMCP is now Mintive" on 2026-10-12, which is the same day as the last verification. The MCP Gateway product continues under the new name, and mintmcp.com now 308-redirects to mintive.com. Usercentrics acquired MCP Manager on 2026-01-14 (https://www.businesswire.com/news/home/20260114506724/en/Usercentrics-Acquires-MCP-Manager-to-Bring-Consent-and-Trust-to-AI); the product is still sold. Aptible's docs say its MCP Gateway is "in early access" behind a waitlist (https://www.aptible.com/docs/mcp-gateway). Obot is still shipping releases (Platform v0.28.0). Nothing found shows any of these four is defunct.
- source: https://www.mintive.com/blog/meet-mintive
- confidence: [VENDOR]

## New entries

### Skills over MCP (servers can now ship skills)
- was: Prefer a **Skill** if the workflow doesn't need live external data. Skills load only on description match.
- now: Prefer a **Skill** if the workflow doesn't need live external data. Skills load only on description match. `[VERIFIED]` MCP servers can now also deliver skills (Skills over MCP, public beta, Claude Code v2.1.331+); these are named `<server>:<skill>`, can direct Claude to run code, can change at any time, and are not scanned by Anthropic unless they come from a claude.ai Directory connector or an Enterprise-scanned custom connector.
- note: This is written as an extension of the existing list item, not a new line. The docs also say MCP skills are not supported in `claude -p`, the Agent SDK, cloud sessions, or with cloud providers.
- source: https://code.claude.com/docs/en/mcp
- confidence: [VERIFIED]
- argument: This changes the file's Skill-vs-MCP advice. A server can now push instructions that run code through a channel separate from tool descriptions, and that matters to the Security section.

## Could not verify

- **Exa "most-used web-search server for coding agents" (`[REPORTED]`, line 47):** I found no usage ranking, primary or independent. The search only returned directory boilerplate. One directory lists exa-mcp-server v3.4.1 (2026-11-04), which suggests it is still active. The claim has nothing current behind it and should become `[DISPUTED]`.
- **November 2026 MCP advisories:** Vendor roundups mention a malicious npm package `@ifasn/ms-doc-mcp` (GHSA-556m-xfwj-7wff) and token-audience / authorization-server confusion flaws in MCP SDKs (Red Hat CVE-2026-111771, CVE-2026-104850). Red Hat's entries had no dates. I did not confirm any of these against NVD or GHSA, so nothing was added. They do support the existing "audience-bound tokens" control, which is worth a human follow-up.
- **Official registry count:** registry.modelcontextprotocol.io showed "Loading servers..." when fetched, so I got no first-party count. The updated figure above comes from independent crawls of the registry API.
- **Prompt-injection notes:** A search snippet from a LinkedIn page contained embedded text telling the reader to post a specific comment. I ignored it. Other pages contained only user-facing example rules and prompts (Context7, Postgres MCP Pro's "AI agents should read the product specification"), and I did not act on any of them.

## No longer relevant

none found

Sources:
- [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)
- [Claude Code MCP docs](https://code.claude.com/docs/en/mcp)
- [oraios/serena](https://github.com/oraios/serena)
- [upstash/context7](https://github.com/upstash/context7)
- [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp)
- [crystaldba/postgres-mcp](https://github.com/crystaldba/postgres-mcp)
- [github/github-mcp-server](https://github.com/github/github-mcp-server)
- [fewservers registry crawl](https://www.fewservers.com/posts/mcp-registry-crawl-38000-servers/)
- [devtoolhub registry by the numbers](https://devtoolhub.com/mcp-registry-by-the-numbers/)
- [Meet Mintive](https://www.mintive.com/blog/meet-mintive)
- [Usercentrics acquires MCP Manager](https://www.businesswire.com/news/home/20260114506724/en/Usercentrics-Acquires-MCP-Manager-to-Bring-Consent-and-Trust-to-AI)
- [Aptible MCP Gateway docs](https://www.aptible.com/docs/mcp-gateway)
- [Obot v0.28.0 release](https://obot.ai/blog/obot-platform-v0-28-0-release/)
- [Corgea Nov 2026 CVE roundup](https://corgea.com/research/cve-2026-120338-115878-120306-62331-prefab-ui-stanza-beta9-praktor-ms-doc-mcp-november-2026)
- [Red Hat CVE-2026-111771](https://access.redhat.com/security/cve/CVE-2026-111771)
