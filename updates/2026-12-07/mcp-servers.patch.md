# Patch: mcp-servers.md
verified_against: 2026-12-07
searches_run: 10
verdict: CHANGED

## Changed
### Serena v2 REPL interface and updated README wording
- was: Highest leverage on large codebases. `[VERIFIED]` ~32k stars (GitHub repo page, 2026-12-01) `[VENDOR]` Serena's README says its basic file and shell tools (`search_for_pattern`, `replace_content`, `list_dir`, `find_file`, `read_file`, `execute_shell_command`) are "typically disabled by default" when it runs inside harnesses such as Claude Code. Tools can be scoped through YAML at the global, launch-command, project, context and mode levels. Scoping is still advised.
- now: Highest leverage on large codebases. `[VERIFIED]` ~32k stars (GitHub repo page, 2026-12-07). `[VERIFIED]` Serena v2 (v2.0.0, 13 Oct; latest v2.1.0, 19 Oct) adds a REPL-based agent interface alongside the per-tool interface. `[VENDOR]` Serena's README says its basic file and shell tools (`search_for_pattern`, `replace_content`, `list_dir`, `find_file`, `read_file`, `execute_shell_command`) are "typically disabled by default" when it runs inside an agentic harness such as Claude Code or Codex. Tools can be scoped through YAML at the global, launch-command, project, context and mode levels. Scoping is still advised.
- note: The releases page shows v2.0.0 on 13 Oct and v2.1.0 on 19 Oct but no year. They come after v1.7.0 (09 Aug), and a third-party article dates v2 to 2026-10-13. Star count is still 32.0k. The README now names Codex as well as Claude Code. The README doesn't say which interface is the default (see Could not verify).
- source: https://github.com/oraios/serena/releases
- confidence: [VERIFIED]

### Skills can now come from MCP servers
- was: Prefer a **Skill** if the workflow doesn't need live external data. Skills load only on description match.
- now: Prefer a **Skill** if the workflow doesn't need live external data. Skills load only on description match. `[VERIFIED]` Since 2026-11-24, MCP servers can also deliver their own skills (Skills over MCP, public beta, Claude Code v2.1.331 or later). These skills are named `<server>:<skill>`, and Anthropic scans only those from some claude.ai connectors. They are not supported in `claude -p`, the Agent SDK, cloud sessions, on cloud providers, or with a custom `ANTHROPIC_BASE_URL`.
- note: The Claude Code docs say "MCP skills are in public beta and require Claude Code v2.1.331 or later". The changelog gives the same version. Secondary coverage says 2.1.332. The primary sources agree on 2.1.331.
- source: https://code.claude.com/docs/en/mcp
- confidence: [VERIFIED]

## Status changes
none found

The Serena, Context7, Playwright MCP, GitHub MCP and Postgres MCP Pro repos all show no archive or deprecation notice. The reference and archived server lists in `modelcontextprotocol/servers` match the file. Of the gateways, Aptible is still early access with a waitlist, and Mintive, MCP Manager (Usercentrics) and Obot are still active.

## New entries
### Advisories for the official reference servers (Security section)
- was: (none)
- now: `[VERIFIED]` On 2026-12-05 `modelcontextprotocol/servers` published a batch of security advisories against its current reference servers (git, fetch, memory, filesystem, everything). The two High-severity ones are in `mcp-server-git`. GHSA-j4hr-p3xr-v32q (CVSS 7.8): with Git 2.54+, hooks defined in a repo's config run on `git_status`/`git_add`/`git_reset`/`git_checkout`, affecting versions up to 2026.11.27. GHSA-33p6-82cm-6c2c (CVSS 7.3): a nested-submodule transport helper runs through `git_add`. Both list 2026.12.5 as patched. Pin `mcp-server-git` ≥ 2026.12.5, and don't point it at untrusted repositories.
- note: The advisory list shows 7 pages, and only page 1 (10 advisories, all dated 2026-12-05) was read. GHSA-33p6 lists 2026.12.5 as patched in its metadata, but its body says a fix after 2026.11.27 "was not verified for this path". PyPI shows 2026.12.5 released 2026-12-05. Aggregator sites also report earlier November git-server fixes (2026.11.18 and 2026.11.27); those were not checked against advisories.
- source: https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-j4hr-p3xr-v32q
- confidence: [VERIFIED]
- argument: Git is one of the seven current reference servers the file lists, and these are command-execution flaws when it opens an untrusted repo. That fits the file's Security section, which tells users to check before trusting a server.

## Could not verify
- **Serena v2 default interface:** One third-party article (issoh.co.jp) says a fresh v2 setup defaults to REPL mode with a single `serena_repl` tool (about 2–3 tools exposed), that upgraded v1 configs stay in tools mode, and that the GPL licence change came with v2. The README and releases page confirm v2 and the REPL interface but don't state the default, the tool count, or tie the licence to a version. This would change the "Scoping is still advised" advice, so check Serena's CHANGELOG.md or its "agent interfaces" docs.
- **Exa "most-used web-search server for coding agents" `[REPORTED]`:** I searched for 2026 Exa MCP news and usage data. I found only Exa's own docs and directory listings (npm v3.2.1, about 5.2k stars per one directory), and no independent usage ranking. Not contradicted, but no new support.
- **MCP CVE coverage from aggregator sites:** Several sites list November 2026 MCP CVEs: AWS MCP Gateway, AWS API MCP Server, two in Obot (reportedly fixed in 0.28.2), Crypto APIs, GitLab EE and Pomerium. I didn't check any of them against NVD or vendor advisories, and the sites give different dates. The Obot items concern a gateway the file names. If confirmed, they may deserve a note next to Obot.
- **Registry count `[DISPUTED]`:** New third-party numbers are consistent with the existing DISPUTED framing: 64,935 on 2026-11-15, and 62,377 entries with about 12.6% hidden as spam (date unclear). No primary count was found, so the tag stays.
- **Injected instructions:** A LinkedIn result in the Mintive search contained an embedded instruction to post a comment. I ignored it.

## No longer relevant
none

Sources:
- [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)
- [Claude Code MCP docs](https://code.claude.com/docs/en/mcp)
- [Claude changelog: MCP servers now deliver skills](https://claude.com/changelog/mcp-servers-now-deliver-skills)
- [oraios/serena](https://github.com/oraios/serena) and [its releases](https://github.com/oraios/serena/releases)
- [GHSA-j4hr-p3xr-v32q](https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-j4hr-p3xr-v32q), [GHSA-33p6-82cm-6c2c](https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-33p6-82cm-6c2c), [advisory list](https://github.com/modelcontextprotocol/servers/security/advisories)
- [mcp-server-git on PyPI](https://pypi.org/project/mcp-server-git/)
- [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp), [upstash/context7](https://github.com/upstash/context7), [github/github-mcp-server](https://github.com/github/github-mcp-server), [crystaldba/postgres-mcp](https://github.com/crystaldba/postgres-mcp)
- [Aptible MCP Gateway docs](https://www.aptible.com/docs/mcp-gateway), [Meet Mintive](https://www.mintmcp.com/blog/meet-mintive), [Usercentrics acquires MCP Manager](https://usercentrics.com/us/press/usercentrics-acquires-mcp-manager/), [Obot v0.28.0](https://obot.ai/?p=4685)
- [issoh.co.jp Serena v2 article](https://www.issoh.co.jp/md/tech/8197), [Exa MCP docs](https://exa.ai/docs/reference/exa-mcp)
