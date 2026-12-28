# Patch: core-surfaces.md
verified_against: 2026-12-07
searches_run: 5
verdict: CHANGED

## Changed
### Opus 4.5 deprecated with a retirement date
- was: Opus 5, Sonnet 5, Opus 4.5–4.8, Sonnet 4.6, Haiku 4.5, and Fable 5/5.1 remain pinnable by model ID. Sonnet 4.5 is retired everywhere except Amazon Bedrock (`bedrock-runtime`); it retired on Agent Platform, Microsoft Foundry, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed) on 2026-11-30, and requests to it there, including background tasks, stop working.
- now: Opus 5, Sonnet 5, Opus 4.5–4.8, Sonnet 4.6, Haiku 4.5, and Fable 5/5.1 remain pinnable by model ID. Opus 4.5 was deprecated 2026-11-23 and retires 2027-01-22 on Anthropic-operated platforms (Claude API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed), Microsoft Foundry), with `claude-opus-5-5` as the recommended replacement; Amazon Bedrock and Claude Models on Google Cloud (Google managed) set their own dates. Sonnet 4.5 is retired everywhere except Amazon Bedrock (`bedrock-runtime`); it retired on Agent Platform, Microsoft Foundry, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed) on 2026-11-30, and requests to it there, including background tasks, stop working.
- note: The deprecations page confirms the Sonnet 4.5 retirement on 2026-11-30, with Bedrock `bedrock-runtime` as the only remaining route, so that sentence is unchanged. The page also lists Haiku 4.5 as Active with "Not sooner than October 15, 2026". That date has passed, but no deprecation has been announced, so Haiku 4.5 stays in the pinnable list.
- source: https://platform.claude.com/docs/en/about-claude/model-deprecations
- confidence: [VERIFIED]

### CVE-2026-88066 publication date conflicts between sources
- was: `[VERIFIED]` **Known CVEs:** CVE-2025-59536 (malicious hooks planted in a repo's `.claude/settings.json`), CVE-2026-21852 (API key exfiltration via `ANTHROPIC_BASE_URL`). `[DISPUTED]` CVE-2026-88968 (fixed in 2.1.251): a TOCTOU race in the Edit tool on macOS lets code running inside the Bash sandbox redirect writes outside the workspace; Anthropic's advisory GHSA-5xjx-9qx6-jcrv gives CVSS 4.0 7.7 and publication 2026-10-26, while the GitLab advisory database gives CVSS 3.1 8.8 and 2026-11-09 (the CVE record shows 2026-11-03). `[VENDOR]` CVE-2026-88066 (published 2026-10-13, CVSS 4.0 7.5, fixed in Claude Desktop 1.8089.0): Claude Desktop on Windows launched `git.exe` without an absolute path, so a malicious `git.exe` in an opened project directory runs when the project is opened. All four make opening or cloning untrusted repos a live risk, not a hypothetical one.
- now: `[VERIFIED]` **Known CVEs:** CVE-2025-59536 (malicious hooks planted in a repo's `.claude/settings.json`), CVE-2026-21852 (API key exfiltration via `ANTHROPIC_BASE_URL`). `[DISPUTED]` CVE-2026-88968 (fixed in 2.1.251): a TOCTOU race in the Edit tool on macOS lets code running inside the Bash sandbox redirect writes outside the workspace; Anthropic's advisory GHSA-5xjx-9qx6-jcrv gives CVSS 4.0 7.7 and publication 2026-10-26, while the GitLab advisory database gives CVSS 3.1 8.8 and 2026-11-09 (the CVE record shows 2026-11-03). `[VENDOR]` CVE-2026-88066 (CVSS 4.0 7.5, fixed in Claude Desktop 1.8089.0): Claude Desktop on Windows launched `git.exe` without an absolute path, so a malicious `git.exe` in an opened project directory runs when the project is opened. `[DISPUTED]` Its publication date: Anthropic's advisory GHSA-4p2j-qj3c-6x84 gives 2026-10-13, while the CVE record and NVD give 2026-11-03. All four make opening or cloning untrusted repos a live risk, not a hypothetical one.
- note: The CVSS score (7.5), the fixed version and the description match across GHSA, the CVE record and OpenCVE, so the `[VENDOR]` tag on the substance stays. Only the date is disputed. NVD analysis is still pending. Separately, OSV gives 2026-11-09 for GHSA-5xjx-9qx6-jcrv, while the GitHub advisory page shows 2026-10-26. The existing `[DISPUTED]` note on CVE-2026-88968 already covers that, so I left it alone.
- source: https://github.com/anthropics/claude-code/security/advisories ; https://app.opencve.io/cve/CVE-2026-88066
- confidence: [DISPUTED]

## Status changes
none found

## New entries
none found

## Could not verify
- **Cowork Audit Log / Data Export coverage:** The file already calls this unconfirmed. The current "How to access audit logs" support article (support.claude.com/en/articles/9970975) does not mention Cowork in its body, and the Compliance API announcement (claude.com/blog/compliance-api-cowork-and-claude-code) covers only the Compliance API. Coverage is still unconfirmed in either direction, so the wording should stay as it is.
- **Claude Mythos 5.2 (released 2026-11-09 alongside Fable 5.2, same $8/$40 pricing, limited availability):** The model-config page lists no Claude Code alias or default for it, and I found no primary source saying it can be selected in Claude Code. Search results suggest Claude Code users get the same model through Fable 5.2. That comes from secondary sources (zapier.com, eesel.ai), so I did not propose it as a new entry.
- **Changelog for 2026-10-12 to 2026-11-30:** The changelog page is about 1.58M characters, and only the newest part (v2.1.334–2.1.337, Dec 1–4) was read. That part shows no rename or removal of `/review`, `/usage`, `/stats`, `/rewind` or `/workflows`, and no change to Channels or Dispatch. Changes to the built-in commands list or the Remote Control table in earlier releases from that window were not checked directly.

## No longer relevant
none
