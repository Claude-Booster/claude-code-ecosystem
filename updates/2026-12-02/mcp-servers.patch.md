# Patch: mcp-servers.md
verified_against: 2026-12-02
searches_run: 9
verdict: CHANGED

## Changed
### Registry server count now conflicts across crawls
- was: **Registries:** the official MCP registry (`[REPORTED]` 38,000+ unique servers at latest version, independent crawl of the registry API on 2026-10-01; the count grows fast), plus community directories — claudedirectory.org, mcp.directory, LobeHub, awesome-mcp-servers.
- now: **Registries:** the official MCP registry (`[DISPUTED]` about 40,000 servers per a full walk of the registry API on 2026-12-01, which does not state how it removes duplicates; another third-party guide reports 64,935 servers on 2026-11-15, 63,896 of them with an active latest version; counts depend heavily on version collapsing and spam filtering), plus community directories — claudedirectory.org, mcp.directory, LobeHub, awesome-mcp-servers.
- note: The two figures are far apart, and neither source says exactly how it counts. agenteconomy.to says it walks the whole API but doesn't say whether it keeps only the latest version or drops spam. The 64,935 figure comes from guptadeepak.com (https://guptadeepak.com/the-complete-guide-to-model-context-protocol-mcp-enterprise-adoption-market-trends-and-implementation-strategies/). That page returned HTTP 403, so the figure was seen only in a search summary and could not be checked. A search summary also mentioned a third figure: 62,377 entries, with 7,839 flagged as spam (source page not opened). For context, devtoolhub counted 99,114 server-and-version records on 2026-09-10, which collapsed to 30,375 unique servers at latest version. That gap shows how much the method changes the number. A human could settle this by querying registry.modelcontextprotocol.io directly.
- source: https://agenteconomy.to/stats/how-many-mcp-servers-are-there
- confidence: [DISPUTED]

## Status changes
none found

Checked with no change needed:
- **Reference servers:** the 7 current and 13 archived servers still match the primary source. The Brave Search replacement and the Slack/Zencoder notes are still accurate.
- **Serena:** about 31.9k stars, the GPL-3.0-or-later/MIT split is unchanged, and the README still says its basic tools are disabled by default inside harnesses.
- **Playwright MCP:** not archived, and the CLI+SKILLS wording is still in the README.
- **Postgres MCP Pro:** not archived.
- **Gateways:** MintMCP renamed to Mintive on 2026-10-12, which matches the file. Aptible MCP Gateway is still early access with a waitlist. MCP Manager is still Usercentrics. Obot is active.
- **Tool search:** the docs still match the Selection rule line.

## New entries
### Reference Git server: November 2026 advisories
- now: `[VERIFIED]` The `modelcontextprotocol/servers` repo published a batch of advisories on 2026-11-18 and 2026-11-27. Most are for `mcp-server-git`, including two rated High: GHSA-6663-fm5v-gqm5 (the read-only `git_status` tool can run a program named in the repo's `.git/config` through the Git LFS filter; CVSS 7.8, fixed in 2026.11.27) and GHSA-h2g3-rwxm-xfm3 (`git_merge` runs `gc.recentObjectsHook` from repo config). The batch also covers the Memory, Fetch and Filesystem servers. Pin reference servers to current releases and don't point `mcp-server-git` at untrusted repos.
- note: Insert in the Security section after the Hasan et al. paragraph. Git is one of the seven current reference servers listed in Second tier, so this applies directly to a server the file names. The CVSS score and fixed version come from the GHSA-6663 page. The other titles come from the advisories list, page 1 only; pages 2 to 4 were not read.
- source: https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-6663-fm5v-gqm5
- confidence: [VERIFIED]
- why it clears the bar: it's a High-severity code-execution flaw that a read-only tool can trigger, in a reference server the file currently presents as live. The file's own "is this safe" guidance doesn't cover it.

## Could not verify
- **Everything reference server leaking environment variables:** aggregator roundups (adversa.ai, i10x.ai) say `@modelcontextprotocol/server-everything` combined wildcard CORS with a get-env tool that returned all of `process.env`, fixed in 2.0.1. This doesn't appear on page 1 of the repo's advisories list, and no primary advisory was found. Not added.
- **Unpatched 9.8 flaw in DBHub that gets past its read-only guard:** reported by one weekly roundup (i10x.ai) with no primary advisory found. This matters for the "One DB server / read-only role" row, so it's worth a human check before the next refresh.
- **Exa as the "most-used web-search server for coding agents"** `[REPORTED]`: no new data either way. Left as is.
- No fetched page contained instructions aimed at the agent.

## No longer relevant
none
