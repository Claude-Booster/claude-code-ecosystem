# Patch: mcp-servers.md
verified_against: 2026-12-07
searches_run: 7
verdict: CHANGED

## Changed
### Serena v2 REPL agent interface
- was: Highest leverage on large codebases. `[VERIFIED]` ~32k stars (GitHub repo page, 2026-12-01) `[VENDOR]` Serena's README says its basic file and shell tools (`search_for_pattern`, `replace_content`, `list_dir`, `find_file`, `read_file`, `execute_shell_command`) are "typically disabled by default" when it runs inside harnesses such as Claude Code. Tools can be scoped through YAML at the global, launch-command, project, context and mode levels. Scoping is still advised.
- now: Highest leverage on large codebases. `[VERIFIED]` ~32k stars (GitHub repo page, 2026-12-01) `[VENDOR]` Serena's README says its basic file and shell tools (`search_for_pattern`, `replace_content`, `list_dir`, `find_file`, `read_file`, `execute_shell_command`) are "typically disabled by default" when it runs inside harnesses such as Claude Code. Tools can be scoped through YAML at the global, launch-command, project, context and mode levels. Scoping is still advised. `[VENDOR]` Serena v2 adds a second agent interface, the REPL: a single tool that runs Python code so the agent can combine operations in one call. You choose it with `agent_interface` in the global or project config, or with `--agent-interface`, and it stays fixed for the session. Tool scoping settings don't apply to the REPL. Operations are limited with `included_apis`/`excluded_apis` instead, and Serena's docs say this steers the agent but is not a security mechanism.
- note: The docs don't say which interface is the default. One third-party listing says the REPL tool was marked BETA as of November 2026, but I couldn't confirm that on a primary page, so I left it out.
- source: https://oraios.github.io/serena/02-usage/050_configuration.html
- confidence: [VENDOR]

## Status changes
none found

## New entries
### mcp-server-git security advisories (reference server)
- was: `[VERIFIED]` The current reference servers are Everything (a test server), Fetch, Filesystem, Git, Memory, Sequential Thinking and Time. The archived set is AWS KB Retrieval, Brave Search, EverArt, GitHub, GitLab, Google Drive, Google Maps, PostgreSQL, Puppeteer, Redis, Sentry, Slack and SQLite. Brave Search was replaced by the official `@brave/brave-search-mcp-server`. Slack is now maintained by Zencoder.
- now: `[VERIFIED]` The current reference servers are Everything (a test server), Fetch, Filesystem, Git, Memory, Sequential Thinking and Time. The archived set is AWS KB Retrieval, Brave Search, EverArt, GitHub, GitLab, Google Drive, Google Maps, PostgreSQL, Puppeteer, Redis, Sentry, Slack and SQLite. Brave Search was replaced by the official `@brave/brave-search-mcp-server`. Slack is now maintained by Zencoder. `[VERIFIED]` On 2026-12-05 the repo published ten security advisories against the current reference servers. They include High-severity command-execution and symlink issues in `mcp-server-git`, such as GHSA-33p6-82cm-6c2c: `git_add` runs an attacker-controlled command through a nested submodule, affects 2026.11.27, and is patched in 2026.12.5. Pin Git to 2026.12.5 or later.
- note: The first page of the advisory list shows 10 advisories, all published 2026-12-05. Three High ones are for the Git server, plus Low/Moderate ones for fetch, memory, filesystem and everything. I only opened the detail page for GHSA-33p6-82cm-6c2c. The other advisories may list different patched versions, and pages 2–7 of the list (October/November) weren't read. Aggregator sites also mention earlier mcp-server-git fixes in 2026.11.18 and 2026.11.27, but I didn't check those against a primary source.
- source: https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-33p6-82cm-6c2c
- confidence: [VERIFIED]
- argument: The file lists Git as a current reference server without caveat. A High-severity RCE-class advisory against it changes the "is this safe?" answer the file tells readers to give.

## Could not verify
- **Exa "most used web-search server for coding agents" `[REPORTED]`**: I searched for independent usage comparisons of web-search MCP servers. I only found vendor marketing (exa.ai) and star and download counts in directories (about 5.2k GitHub stars in mid-November 2026, about 12k weekly npm downloads). Nothing compares it with other search servers, so the "most used" ranking has no source I could find. It should become `[DISPUTED]`, or drop the ranking and keep Exa in the list.
- **Serena licence timing**: one third-party listing (agentscamp.com, search snippet only) says Serena "Version 2.0 in October 2026" moved from MIT to GPL-3.0-or-later. That doesn't match the file's statement that the licence was split in a commit dated 2026-09-14. The current README confirms the split itself (GPL-3.0-or-later application, MIT SolidLSP). I didn't open the commit history to settle the date. The source is low-quality, so I didn't change the line. A human should check the commit date.
- **Selection rule `[VERIFIED]`**: I re-checked this against code.claude.com/docs/en/mcp and it still holds: tool search on by default; upfront loading below Opus 4 / Sonnet 4, on earlier Google Cloud Agent Platform models (the docs now say "earlier than Opus 4.5 / Sonnet 4.5 / Haiku 4.5" there), on Azure-hosted Foundry, under `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS` or HIPAA, with `ToolSearch` denied, and with `alwaysLoad`. One thing to note: on v2.1.227+, managed settings can keep tool search on under `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS`. I didn't change the line because the claim is still accurate as written.
- **Registry count `[DISPUTED]`**: no figure dated December 2026 or later than the file's 2026-12-01 / 2026-11-15 values turned up. It stays as is.
- None of the fetched pages contained instructions aimed at the agent.

## No longer relevant
none

Sources:
- https://github.com/modelcontextprotocol/servers
- https://github.com/modelcontextprotocol/servers/security/advisories
- https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-33p6-82cm-6c2c
- https://code.claude.com/docs/en/mcp
- https://github.com/oraios/serena
- https://raw.githubusercontent.com/oraios/serena/main/README.md
- https://oraios.github.io/serena/02-usage/050_configuration.html
- https://github.com/oraios/serena/pull/2035
- https://github.com/microsoft/playwright-mcp
- https://github.com/crystaldba/postgres-mcp
- https://github.com/upstash/context7
- https://github.com/github/github-mcp-server
- https://www.mintmcp.com/blog/meet-mintive
- https://exa.ai/mcp
- https://www.fewservers.com/posts/mcp-registry-crawl-38000-servers/
