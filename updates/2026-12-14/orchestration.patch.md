# Patch: orchestration.md
verified_against: 2026-12-14
searches_run: 18
verdict: CHANGED

## Changed
### ECC repo name and supported harnesses
- was: **ECC / Everything Claude Code** — agent-harness optimization system spanning skills, instincts, memory, and security across Claude Code, Codex, and Cursor.
- now: **ECC / Everything Claude Code** (`affaan-m/ECC`, Claude plugin `ecc@ecc`) — agent-harness optimization system spanning skills, instincts, memory, security and research-first development. `[VERIFIED]` Claude Code is the stable primary target; Codex and Qoder have native plugins; Cursor, OpenCode and GitHub Copilot CLI adapters are beta.
- note: The old `affaan-m/everything-claude-code` URL now resolves to `affaan-m/ECC`. The README calls the long marketplace identifier a "legacy alias". The repo is active (release 2.2.3, dated 2026-10-01) and shows about 323k stars. That star count is far above every other entry here, so I left it out of the `now:` line. Decide whether you want it.
- source: https://github.com/affaan-m/everything-claude-code
- confidence: [VERIFIED]

## Status changes
none found

The tools already marked dead or wound down are still described correctly. Conductor was acquired by Meta on 2026-11-04 and Conductor Cloud shut down on 2026-11-20 (TechCrunch, The Register). Crystal's README still says it was deprecated in Feb 2026 and replaced by Nimbalyst. Terragon's OSS README dates the shutdown snapshot 2026-01-16. Vibe Kanban's shutdown post is dated 2026-04-10. These repos are not archived and have no deprecation notice: Spec Kit (~155.5k stars), OpenSpec (~77.0k), BMAD-METHOD (~56.7k), Task Master (MIT + Commons Clause), GSD (12.2k, MIT), SuperClaude (v4.3.1, 24.0k), Ruflo (84.3k), Claude Squad. Nimbalyst shipped desktop releases 0.82.6 through 0.84.6 between Nov 3 and Dec 3. The star drift is under 2% against the file's "~" figures, so I didn't change those numbers.

## New entries
### First-party agent view in the worktree/session manager table
- now: | **Agent view** (first-party, `claude agents` / `claude --bg`) | Claude Code CLI; background sessions run on your machine | `[VERIFIED]` research preview since 2026-05-11 (Claude Code v2.1.139+) | Each background session moves into its own git worktree under `.claude/worktrees/` before editing; check it before any third-party manager |
- note: This shipped before the last verification on 2026-10-12, so it is missing from the file rather than new since then. The Remote control section has a "check first-party first" rule; this section has nothing like it, and its closing recommendation (Claude Squad / Nimbalyst) skips agent view. Whether to rewrite that recommendation is your call. Separately, the sub-agents docs now cover subagent `isolation: worktree`, nested subagents (default depth 3) and a 20-subagent concurrency limit. Those back the file's "prior question" framing, but I didn't add a line for them.
- source: https://code.claude.com/docs/en/agent-view, https://claude.com/changelog/claude-code-agent-view
- confidence: [VERIFIED]
- argument: Anthropic's own tool covers this category's main problem (N agents on one repo without collisions, using worktrees), and a reader of this table would currently be sent to third-party tools first.

## Could not verify
- **Vibe Kanban "community-maintained since":** The 2026-04-10 shutdown post says the project "will be community maintained" and promises a roadmap. The BloopAI repo README now opens with "Vibe Kanban is sunsetting." I found no community fork or roadmap that shows maintenance is actually happening. The existing cell may overstate how alive it is.
- **Sculptor "each workspace is an isolated git worktree … MIT":** Imbue's product page supports the worktree/branch/terminal/diff wording. rywalker.com and Superset's comparison page describe Docker containers instead. The MIT license is reported by news pieces (alphasignal, hermes-ai), but I couldn't find it in Imbue's own materials. The newest dated item I found was a docs changelog entry for v0.7.0 on 2026-01-20, so I couldn't confirm recent activity.
- **Ruflo 84.8% SWE-bench claim:** The current `ruvnet/ruflo` README (as fetched) no longer mentions SWE-bench. Its benchmark claim is now a "v3.8.0 SOTA matrix" of speed and memory against LangGraph, AutoGen and CrewAI. A course page still attributes "~84.8%" to Ruflo's public claim, and agentwiki describes `simulate_benchmarks.py` as noise added to preset values. I couldn't tell whether Ruflo has withdrawn the claim or just moved it. The `[DISPUTED]` warning still holds either way; you may want to say "claimed" rather than "claims".
- **Conductor "Melty Labs, YC S24":** The acquisition coverage (TechCrunch, The Register, TNW) names Charlie Holtz and Jackson de Campos but never mentions Melty Labs or YC S24. Nothing contradicts it either.
- **Omnara relaunch date:** Omnara's changelog, the primary source, says it relaunched on September 2 (first entry 2026-09-09). Emergent, a lower-tier news site, gives 2026-10-21 as the official release date. The file follows the primary source, which looks right, but the two dates conflict.
- **Dispatch (Remote control planes line):** I found official docs for Remote Control (code.claude.com/docs/en/remote-control) and Channels. Dispatch only came up in a support article about Cowork (support.claude.com/en/articles/13947068). It exists, but it may be a Cowork feature rather than a Claude Code one. That's worth checking against `core-surfaces.md`.
- **Subscription section:** No change needed. The Agent SDK support article (dated 2026-10-30) still says Agent SDK, `claude -p` and third-party app usage "still draw from your subscription limits", with the June 15 pause notice and an October 7 entry about API credits. The platform docs confirm the API-credit figures: Max $100, Ultra $200, Team $20/$100 per seat pooled and capped at $500; Claude Code excluded; Free, Pro and Enterprise not eligible. I didn't re-fetch the login article behind the existing `[DISPUTED]`, so that dispute is still unresolved.
- **Prompt injection:** The fetched sub-agents docs page contained an embedded instruction to use a search endpoint. I ignored it.

## No longer relevant
none
