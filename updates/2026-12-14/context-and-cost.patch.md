# Patch: context-and-cost.md
verified_against: 2026-12-14
searches_run: 14
verdict: CHANGED

## Changed

### Large-monorepo CLAUDE.md guidance now says root plus per-directory files
- was: **Initialize in subdirectories, not repo root**, for large monorepos — `/init` in the directory you're working in
- now: **Layer CLAUDE.md by directory** in large monorepos — a root file for repo-wide rules plus one per package or subsystem; starting Claude in a subdirectory loads that directory's file and the root file
- note: Anthropic's "Monorepos and large repos" page now recommends a two-level split. The root `CLAUDE.md` holds rules that apply everywhere, and each package or subsystem gets its own file. It no longer tells you to skip the repo root. Subdirectory files load on demand.
- source: https://code.claude.com/docs/en/large-codebases#layer-claude-md-files-by-directory
- confidence: [VERIFIED]

### Model routing guidance flipped to Opus-first
- was: Model routing — Haiku for fan-out, Sonnet daily, Opus for genuinely hard reasoning
- now: Model routing — Opus (the default) for most coding, Sonnet for lighter well-scoped tasks, Haiku for simple subagent fan-out
- note: The cost docs now say "Start with Opus for most coding and other complex, multi-step work, and switch to Sonnet, which costs less than Opus, for lighter, well-scoped tasks." They suggest `model: haiku` for simple subagent tasks. The best-practices page names Opus 5.5 at medium effort as the default on most plans. The line had no tag, but it now contradicts the primary source.
- source: https://code.claude.com/docs/en/costs#choose-the-right-model
- confidence: [VERIFIED]

### claude-mem: Cloud Sync trial terms are more specific, and they sharpen the existing dispute
- was: `[VERIFIED]` Still active and not archived (v17.x). The installer asks for a browser sign-in and offers a 30-day trial, on a checkout page that asks for a payment method. The README calls cloud sync to cmem.ai opt-in. The README endorses a third-party crypto token ($CMEM). For a privacy-sensitive repo, warn the user that the install flow pushes toward hosted services, and point to the local observer (`--provider host`). `[DISPUTED]` Which plan the installer trial is for: the README ties it to the hosted "CMEM Pro" observer, but cmem.ai's pricing page says hosted-token plans have no trial and only Cloud Sync does. `[VENDOR]` cmem.ai's pricing page lists hosted-token plans Pro $30/mo, Heavy $70/mo and CMEM Max $100/mo, all paid from day one with no trial. Cloud Sync is a separate plan at $12/mo with a 30-day trial, or $99/yr. The page lists no $20/mo or $199/yr option.
- now: `[VERIFIED]` Still active and not archived (v17.x). The installer asks for a browser sign-in and offers a 30-day trial, on a checkout page that asks for a payment method. The README calls cloud sync to cmem.ai opt-in. The README endorses a third-party crypto token ($CMEM). For a privacy-sensitive repo, warn the user that the install flow pushes toward hosted services, and point to the local observer (`--provider host`). `[DISPUTED]` Which plan the installer trial is for, and whether it needs a card: the README ties it to the hosted "CMEM Pro" observer on a checkout page that asks for a payment method, but cmem.ai's pricing page says hosted-token plans have no trial and only monthly Cloud Sync does, with "No credit card needed". `[VENDOR]` cmem.ai's pricing page lists hosted-token plans Pro $30/mo, Heavy $70/mo and CMEM Max $100/mo, all paid from day one with no trial. Cloud Sync is a separate plan at $12/mo with a 30-day trial that needs no card, or $99/yr with no trial. The page lists no $20/mo or $199/yr option.
- note: The README is unchanged: v17.4.1, and the trial is still "on a checkout page that asks for a payment method". The pricing page now adds that the monthly Cloud Sync trial needs no card and that the annual plan has no trial. That makes the README and the pricing page disagree on two points, not one.
- source: https://cmem.ai/pricing
- confidence: [DISPUTED]

## Status changes

### Serena v2: license change and new agent interface
- was: Also the top MCP pick — see `mcp-servers.md`
- now: Also the top MCP pick — see `mcp-servers.md`. `[VERIFIED]` v2.0.0 (2026-10-13) moved the application from MIT to GPL-3.0-or-later (SolidLSP stays MIT; earlier releases stay MIT) and added a REPL-based agent interface that sharply reduces the exposed tool set.
- note: This is a breaking change in licensing and in the interface. Repos with GPL concerns should pin to v1.x. The latest release is v2.1.0 (2026-10-19). The repo still has cross-session memory management. Check whether `mcp-servers.md` needs the same update.
- source: https://github.com/oraios/serena/blob/main/CHANGELOG.md
- confidence: [VERIFIED]

## New entries

none found

## Could not verify

- **cc-budget** (Usage monitors table, last row): searched GitHub and PyPI for "cc-budget" alongside claude-token-lens. I found no project by that exact name. Similar names exist, such as cc-guard, claude-code-tokenbudget and cc-lens, but I can't tell which one was meant. claude-token-lens does exist (PyPI, Yaminie-Hsu/claude-token-lens). Recommend [DISPUTED] for cc-budget until a URL is attached.
- **Max/Ultra "shared across Claude Code, Claude.ai chat, and Cowork"**: the Ultra and Max help articles confirm the multipliers ($100 for 5× Pro per 5 hours and per week; $200 for 10× Pro per week), the lack of a 5-hour cap for verified Ultra accounts, and the separate weekly Fable limit. However, neither article spells out that the limits are shared with Cowork. The cost docs state that sharing only for Team and Enterprise seats. The claim is probably still true, but I found no primary source for individual plans.
- **Serena "REPL is the default for new configs"**: only one secondary source (issoh.co.jp) says this, and the official changelog doesn't. I left it out of the Serena change above.
- **LiteLLM advisories after 2026-10-12**: stack.watch, an aggregator, lists CVE-2026-136540 (OIDC resolver info disclosure, 2026-11-24) and a missing-authorization flaw dated 2026-12-08. I didn't find a primary GitHub advisory for either. The file only claims that LiteLLM enforces budgets, which still holds, but a reviewer may want a security caveat. Anthropic's cost docs already note it "has not been audited for security."
- **Microsoft licence cancellation (REPORTED)**: coverage from May and June 2026 is consistent: the Experiences and Devices division, a June 30 cutoff, and a move to Copilot CLI. I found nothing confirming whether the cutoff actually happened. The tag can stay [REPORTED].
- No fetched page contained instructions aimed at the agent.

## No longer relevant

- `[VERIFIED]` **The v2.1.89 release (March 2026) caused widely-reported 3–50× faster rate-limit consumption**, with some Max 20× users exhausting quota within ~70 minutes of reset. If a user reports sudden limit problems, check their CLI version. — Recommend deletion. The release is about 190 versions old (the current docs cite v2.1.305), and "Max 20×" was renamed Ultra on 2026-10-30, so the advice to check for that version almost never applies.

Sources:
- [Claude Code docs: Best practices](https://code.claude.com/docs/en/best-practices)
- [Claude Code docs: Manage costs effectively](https://code.claude.com/docs/en/costs)
- [Claude Code docs: Monorepos and large repos](https://code.claude.com/docs/en/large-codebases)
- [Claude Help Center: What is the Ultra plan?](https://support.claude.com/en/articles/17728952-what-is-the-ultra-plan)
- [Claude Help Center: What is the Max plan?](https://support.claude.com/en/articles/11049741-what-is-the-max-plan)
- [cmem.ai pricing](https://cmem.ai/pricing)
- [claude-mem repo](https://github.com/thedotmack/claude-mem)
- [ccusage repo](https://github.com/ccusage/ccusage)
- [Serena changelog](https://github.com/oraios/serena/blob/main/CHANGELOG.md)
- [Serena LICENSE](https://github.com/oraios/serena/blob/main/LICENSE)
- [Terse cost tracker page](https://www.terseai.org/claude-code-cost-tracker)
- [Claude changelog: Claude Code reads AGENTS.md](https://claude.com/changelog/claude-code-reads-agents-md)
- [ccflare repo](https://github.com/snipeship/ccflare)
- [CCSeva repo](https://github.com/Iamshankhadeep/ccseva)
- [ccstatusline repo](https://github.com/sirmalloc/ccstatusline)
- [Claude-Code-Usage-Monitor repo](https://github.com/Maciek-roboblog/Claude-Code-Usage-Monitor)
- [claude-token-lens on PyPI](https://pypi.org/project/claude-token-lens/)
- [stack.watch: LiteLLM](https://stack.watch/product/litellm/litellm/)
- [The Next Web: Claude Max plans renamed, Ultra five-hour limit dropped](https://thenextweb.com/news/claude-ultra-max-plan-rename-five-hour-limit)
- [TechRadar: Microsoft may discontinue Claude Code internally](https://www.techradar.com/pro/microsoft-may-discontinue-claude-code-internally-as-it-looks-to-push-users-towards-github-copilot)
