# Patch: mcp-servers.md
verified_against: 2026-12-14
searches_run: 12
verdict: CHANGED

## Changed

### Tool search fallbacks: Agent Platform model floor, `--tools`, managed-settings override
- was: `[VERIFIED]` Claude Code turns tool search on by default. MCP tool definitions are held back until needed, and only tool names and server instructions load at session start. All tools still load upfront with `ENABLE_TOOL_SEARCH=false`, on models earlier than Opus 4 / Sonnet 4 (and earlier Google Cloud Agent Platform models), on Azure-hosted Microsoft Foundry deployments, under `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` or the HIPAA configuration, when `ToolSearch` is denied, and for servers or tools marked `alwaysLoad`. This means:
- now: `[VERIFIED]` Claude Code turns tool search on by default. MCP tool definitions are held back until needed, and only tool names and server instructions load at session start. All tools still load upfront with `ENABLE_TOOL_SEARCH=false`, on models earlier than Opus 4 / Sonnet 4 (on Google Cloud's Agent Platform, models earlier than Opus 4.5 / Sonnet 4.5 / Haiku 4.5), on Azure-hosted Microsoft Foundry deployments, under `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` (unless the organization keeps tool search on through managed settings, v2.1.227+) or the HIPAA configuration, when `ToolSearch` is denied or left out of `--tools`, and for servers or tools marked `alwaysLoad`. This means:
- note: The "Configure tool search" section of the docs now gives the exact Agent Platform floor (Opus 4.5, Sonnet 4.5, Haiku 4.5). It also says organizations can keep tool search on under `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` through managed settings, but the HIPAA configuration cannot be overridden. And leaving `ToolSearch` out of `--tools` has the same effect as denying it.
- source: https://code.claude.com/docs/en/mcp
- confidence: [VERIFIED]

### Project `.mcp.json` servers: more cases with no approval prompt
- was: `[DISPUTED]` The CSA note (2026-07-01) does name Claude Code among IDEs that run project-defined servers automatically. Claude Code's own docs disagree for interactive use: Claude Code asks for approval before using `.mcp.json` servers, and approvals committed in an untrusted cloned repo are ignored. Project servers do load without a prompt in `claude -p` and Agent SDK runs. The process-isolation part of the CSA claim stands for the other tools named.
- now: `[DISPUTED]` The CSA note (2026-07-01) does name Claude Code among IDEs that run project-defined servers automatically. Claude Code's own docs disagree for interactive use: Claude Code asks for approval before using `.mcp.json` servers, and approvals committed in an untrusted cloned repo are ignored. Project servers do load without a prompt in `claude -p` runs, Agent SDK sessions, cloud sessions outside a project's threads, and `bypassPermissions` sessions with `skipDangerousModePermissionPrompt` set in user or managed settings; `disabledMcpjsonServers`, `--setting-sources`/`settingSources`, or `--strict-mcp-config` keep them out. The process-isolation part of the CSA claim stands for the other tools named.
- note: The primary docs now list two more no-prompt cases: cloud sessions outside a project's threads, and bypassPermissions with skipDangerousModePermissionPrompt. They also list three ways to keep project servers out. The [DISPUTED] tag stays because it covers the CSA-vs-docs disagreement, not this detail.
- source: https://code.claude.com/docs/en/mcp
- confidence: [VERIFIED]

### Registry count: new crawl roughly doubles the figure
- was: **Registries:** the official MCP registry (`[DISPUTED]` about 40,000 servers per a full walk of the registry API on 2026-12-01, which does not state how it removes duplicates; another third-party guide reports 64,935 servers on 2026-11-15, 63,896 of them with an active latest version; counts depend heavily on version collapsing and spam filtering), plus community directories — claudedirectory.org, mcp.directory, LobeHub, awesome-mcp-servers.
- now: **Registries:** the official MCP registry (`[DISPUTED]` about 40,000 servers per a full walk of the registry API on 2026-12-01, which does not state how it removes duplicates; another third-party guide reports 64,935 servers on 2026-11-15, 63,896 of them with an active latest version; a CrawlCheck walk of the registry API on 2026-12-09 counts 86,973 unique server names at latest version, including 1,288 marked deprecated, and puts the 2026-12-01 count at 79,409 or more; counts depend heavily on version collapsing and spam filtering), plus community directories — claudedirectory.org, mcp.directory, LobeHub, awesome-mcp-servers.
- note: The CrawlCheck figure for 2026-12-01 (at least 79,409) is about twice the file's "about 40,000" for the same date. Both values are kept, as the rules require. The ~40,000 figure matches what fewservers.com found on 2026-10-01 (38,212), so the file's 2026-12-01 date may be wrong. The registry API returns no total field (checked `/v0/servers?limit=1`), so I couldn't get an authoritative count. CrawlCheck's author runs a competing registry reader.
- source: https://dev.to/vsynary/i-read-all-86973-servers-in-the-mcp-registry-it-doubled-in-two-months-i77
- confidence: [DISPUTED]

### Gateways: Obot security advisories
- was: **Gateways** (worth it past ~5 servers or any multi-user setup): Mintive (formerly MintMCP), MCP Manager (Usercentrics), Aptible MCP Gateway (early access, waitlist), Obot. They centralize the trust boundary: server allowlisting, tool-level access control, audit logging, credential management.
- now: **Gateways** (worth it past ~5 servers or any multi-user setup): Mintive (formerly MintMCP), MCP Manager (Usercentrics), Aptible MCP Gateway (early access, waitlist), Obot (`[VERIFIED]` published two Critical and several High advisories on 2026-11-20 and 2026-12-09, including an authorization bypass by renaming a user to "anonymous" and stored script injection through server and tool descriptions; run a current release). They centralize the trust boundary: server allowlisting, tool-level access control, audit logging, credential management.
- note: The advisory IDs are GHSA-cp2w-pc8v-r54p (Critical, "anonymous" rename bypass), GHSA-9c8h-62wc-j78p (Critical, script in descriptions), GHSA-j4vr-8r3p-jmp9, GHSA-jwgp-hqmv-m4p6 and GHSA-gjv5-3gxw-g748 (High). The listing page doesn't give patched versions. Secondary sources say versions before 0.28.2 are affected (CVE-2026-145654), but I didn't confirm that on a primary page. The other three gateways checked out: the Mintive rename on 2026-10-12 is already in the file, MCP Manager is still Usercentrics, and Aptible still shows early access with a waitlist.
- source: https://github.com/obot-platform/obot/security/advisories
- confidence: [VERIFIED]

## Status changes
none found

## New entries
none found

## Could not verify
- **Obot patched version:** Secondary aggregators (cve.threatint.com, thehackerwire.com) give "0.21.1 before 0.28.2" for CVE-2026-145654. The primary GitHub advisory listing doesn't show versions, so no version number went into the patch.
- **Exa "most-used web-search server for coding agents" `[REPORTED]`:** I didn't find any independent usage data after 2026-10-12, either supporting or contradicting it. Exa's server is active, with registry version 3.4.1 per apitracker.io, and there's no sign of an acquisition or deprecation.
- **NSA/CISA-adjacent guidance (June 2026) and Microsoft's state-of-MCP-security (2026):** Not searched again this run. I found no evidence of a superseding version.
- **Hasan et al. (arXiv:2506.13538):** This is a fixed paper, so I didn't re-check it.
- **Serena, Playwright MCP, Context7, GitHub MCP, Postgres MCP Pro:** All repos are live and not archived. Serena is at 32.2k stars, its licence split matches the file, and its README wording on default-disabled tools and YAML scoping matches. The Playwright README still has the "CLI+SKILLS" sentence. Postgres MCP Pro still has `--access-mode=restricted`, but its README roadmap just says "TBD" and the page shows no recent release, so its maintenance level is unclear. A third-party summary says GitHub MCP released v2.3.0 on 2026-11-24; I didn't confirm that on GitHub.
- **Second-tier transport notices (no change to the file):** Notion's legacy SSE endpoint shuts down on 2027-02-23 (per a third-party blog, matthiasfrank.de). A user report in the Claude Code issue tracker says Linear's `/sse` transport is deprecated. Neither is from the vendor. Neither server is going away.
- **Injected instructions:** No fetched page tried to give instructions.

## No longer relevant
none

Sources:
- https://github.com/modelcontextprotocol/servers
- https://code.claude.com/docs/en/mcp
- https://github.com/oraios/serena
- https://github.com/microsoft/playwright-mcp
- https://github.com/upstash/context7
- https://github.com/github/github-mcp-server
- https://github.com/crystaldba/postgres-mcp
- https://github.com/obot-platform/obot/security/advisories
- https://dev.to/vsynary/i-read-all-86973-servers-in-the-mcp-registry-it-doubled-in-two-months-i77
- https://www.fewservers.com/posts/mcp-registry-crawl-38000-servers/
- https://registry.modelcontextprotocol.io/v0/servers?limit=1
- https://www.mintmcp.com/docs
- https://www.aptible.com/docs/mcp-gateway
- https://www.businesswire.com/news/home/20260114506724/en/Usercentrics-Acquires-MCP-Manager-to-Bring-Consent-and-Trust-to-AI
- https://cve.threatint.com/CVE/CVE-2026-145654
- https://labs.cloudsecurityalliance.org/wp-content/uploads/2026/07/CSA_research_note_mcp_tool_poisoning_auto_execution_20260701-csa-styled.pdf
- https://apitracker.io/mcp-server/registry/ai.exa/exa
- https://matthiasfrank.de/en/notion-updates/notion-mcp-the-legacy-sse-endpoint-shuts-down-on-february-23-2027/
