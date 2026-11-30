#!/usr/bin/env python3
"""
apply_patches.py - automatically apply refresh patches to reference files.

Reads every *.patch.md from the most-recent updates/<date>/ directory and
applies it to the matching references/<name>.md.

Verdict handling:
  UNCHANGED   bump last_verified, nothing else
  CHANGED     apply was→now replacements; bump last_verified only if every
              item applied (or was already applied)
  NEEDS_HUMAN skip the file entirely; last_verified is not moved

Each `was:` must match one whole claim in the reference: a whole line, the
text of a list item after its marker, or a whole table cell. A `was:` that
only matches part of a line is refused ([PARTIAL]), so old text cannot stay
behind next to the new text.

Each `now:` is checked before it is written (see validate_now): it must be a
plain replacement line, not reviewer prose. A refused item is reported
([REJECT], [PARTIAL], [MISS], [AMBIG], [MALFORMED]) and skipped; the other
items of the same patch still apply, but the file keeps its old
last_verified ([HOLD]) so the gate keeps flagging it for a human.

Idempotent: running twice produces the same result.

Usage:
  python3 scripts/apply_patches.py
  python3 scripts/apply_patches.py --patches-dir updates/2026-09-22
  python3 scripts/apply_patches.py --dry-run
"""

import argparse
import datetime as dt
import pathlib
import re
import sys
import unicodedata
from urllib.parse import urlparse

ROOT = pathlib.Path(__file__).resolve().parent.parent
REFS = ROOT / "references"
UPDATES = ROOT / "updates"

# Hosts a `now:` line may link to even if the target file does not link to them yet.
# Any other new host must already appear somewhere in the target file.
ALLOWED_HOSTS = frozenset({
    "anthropic.com",
    "docs.anthropic.com",
    "support.anthropic.com",
    "claude.com",
    "code.claude.com",
    "docs.claude.com",
    "platform.claude.com",
    "support.claude.com",
    "github.com",
})

# Section names used inside patch files. They do not exist in references.
PATCH_SECTIONS = ("Could not verify", "New entries", "No longer relevant", "Status changes")

LIST_MARKER = re.compile(r"^(\s*)([-*+]|\d+[.)])(\s+)(.*)$")
URL = re.compile(r"https?://[^\s<>()\[\]`'\"]+")
QUOTED = re.compile(r"`[^`]*`|\"[^\"]*\"|“[^”]*”")
FIRST_PERSON = re.compile(
    r"(?<![\w/.\-'’])(?:I|I'm|I've|I'd|I'll|I’m|I’ve|I’d|I’ll|me|my|mine|we|We|we're|we've|We've|our|Our|ours|us)"
    r"(?![\w/\-'’])"
)
EDITOR_NOTE = re.compile(
    r"\breworded\b|\bshould (?:no longer|not) be (?:described|listed|called|presented|cited|characteri[sz]ed)\b"
    r"|\bkeep the point\b|\bchange the evidence\b|\bneeds? a nudge\b|\bstill holds\b|\bworth correcting\b"
    r"|\bmischaracteri[sz]|\b(?:standing|fresh) drift\b|\bexisting error\b|\bnot a new event\b"
    r"|\bthis (?:patch|claim|entry|row|section)\b|\bthe (?:patch|reviewer)\b|\b(?:this|the) file (?:currently|already|still)\b"
    r"|\b(?:observation|claim|statement|figure|wording) (?:is|was) (?:correct|wrong|right)\b"
    r"|\bif merged\b|\brecommend deleting\b|\bhuman (?:edit|review)\b|\bnote to (?:the )?(?:editor|reviewer)\b"
    r"|\bno change (?:made|needed)\b",
    re.IGNORECASE,
)
MARKERS = re.compile(
    r"(?:^|[\s(])-?\s*(?:was|now|verdict)\s*:|\[(?:MISS|APPLY|DONE|NOOP|WARN|DATE|DRY|SKIP|REJECT|HOLD|PARTIAL|AMBIG)\]"
    r"|NEEDS_HUMAN|\bverified_against\b|\bsearches_run\b",
    re.IGNORECASE,
)
SEE = re.compile(r"\bsee\s+", re.IGNORECASE)
COMMAND = re.compile(
    r"\b(?:npm|pnpm|yarn|bun)\s+(?:i|install|add|exec|dlx|x)\b|\b(?:npx|bunx|uvx)\s+\S"
    r"|\bpipx?\s+install\b|\buv\s+(?:pip|tool|add|run)\b|\bbrew\s+install\b|\bapt(?:-get)?\s+install\b"
    r"|\bcargo\s+install\b|\bgo\s+install\b|\bdocker\s+run\b|\bgem\s+install\b"
    r"|\b(?:curl|wget|iwr|irm|Invoke-WebRequest|Invoke-RestMethod|iex|Invoke-Expression)\b"
    r"|\|\s*(?:sudo\s+)?(?:ba|z)?sh\b|\bsudo\b|\bclaude\s+(?:mcp\s+add|plugin\s+(?:install|marketplace))\b"
    r"|/plugin\s+(?:install|marketplace)\b"
)
HIDDEN_CATEGORIES = {"Cc", "Cf", "Co", "Cs", "Cn", "Zl", "Zp"}
# Variation selectors are category Mn but invisible; they can smuggle data into text.
HIDDEN_RANGES = ((0xFE00, 0xFE0F), (0xE0100, 0xE01EF))
# Protocol-relative links: [text](//host/...) or <//host/...>.
REL_URL = re.compile(r"(?:\]\(\s*|<)//([^/\s)>]+)")
# Bare domain names with a common TLD (".md" and file names are not matched).
BARE_DOMAIN = re.compile(
    r"(?<![\w@/.-])((?:[a-z0-9-]+\.)+(?:com|net|org|io|ai|dev|app|co|xyz|sh|me|gg|ly|so|to|cc|info|biz))(?![\w-])",
    re.IGNORECASE,
)
CODE_SPAN = re.compile(r"`[^`]*`")


def latest_patches_dir(override=None):
    if override:
        d = pathlib.Path(override)
        if not d.is_dir():
            print(f"error: --patches-dir not found: {d}", file=sys.stderr)
            sys.exit(2)
        return d
    candidates = sorted(
        (d for d in UPDATES.iterdir() if d.is_dir() and re.fullmatch(r"\d{4}-\d{2}-\d{2}", d.name)),
        reverse=True,
    )
    if not candidates:
        print("no patch directories found under updates/", file=sys.stderr)
        sys.exit(0)
    return candidates[0]


def parse_verdict(text):
    m = re.search(r"^verdict:\s*(\S+)", text, re.MULTILINE)
    return m.group(1).strip().upper() if m else "UNKNOWN"


def parse_changes(text):
    """
    Return list of (was, now) pairs from the ## Changed and ## Status changes
    sections of a patch document. A ### block with only one of the two gives
    a pair with None on the missing side (reported as malformed).
    """
    pairs = []
    for section_match in re.finditer(
        r"^## (?:Changed|Status changes)\s*\n(.*?)(?=^## |\Z)",
        text, re.MULTILINE | re.DOTALL
    ):
        block = section_match.group(1)
        for change in re.split(r"^### .+", block, flags=re.MULTILINE):
            was_m = re.search(r"^- was:\s*(.+)$", change, re.MULTILINE)
            now_m = re.search(r"^- now:\s*(.*)$", change, re.MULTILINE)
            if was_m or now_m:
                pairs.append((was_m.group(1).strip() if was_m else None,
                              now_m.group(1).strip() if now_m else None))
    return pairs


def bump_last_verified(text, today):
    return re.sub(
        r"^(last_verified:\s*)\S+",
        lambda m: m.group(1) + today,
        text,
        count=1,
        flags=re.MULTILINE,
    )


# ---------------------------------------------------------------- validation

def _host(url):
    host = (urlparse(url).hostname or "").lower().rstrip(".")
    return host.removeprefix("www.")


def _headings(ref_text):
    return {m.group(1).strip().lower() for m in re.finditer(r"^#{1,6}\s+(.+?)\s*#*\s*$", ref_text, re.MULTILINE)}


def _structure(text):
    """Kind of Markdown block a claim is: numbered/bullet list item, table row, heading, or plain."""
    s = text.strip()
    m = LIST_MARKER.match(s)
    if m:
        return "numbered list item" if m.group(2)[0].isdigit() else "bullet list item"
    if s.startswith("|"):
        return "table row"
    if re.match(r"#{1,6}\s", s):
        return "heading"
    return "plain"


def _bad_pointers(now, ref_text):
    reasons = []
    headings = _headings(ref_text)
    for name in PATCH_SECTIONS:  # case-sensitive: lowercase "status changes" is ordinary prose
        if re.search(rf"\b{name}\b", now) and name.lower() not in headings:
            reasons.append(f"points to patch section '{name}', which is not in the reference")
    for m in SEE.finditer(now):
        rest = now[m.end():]
        if re.match(r"`?[\w./-]+\.md`?", rest):
            continue  # pointer to another reference file
        target = re.split(r"[.;,()\n]", rest, maxsplit=1)[0].strip().strip("`\"'“”").strip()
        tl = target.lower()
        if not target:
            continue
        if re.search(r"\bpatch\b|^(?:above|below)\b", tl):
            reasons.append(f"points to '{target}', which is not part of the reference")
        elif target[0].isupper() and tl not in headings and target not in PATCH_SECTIONS:
            reasons.append(f"points to section '{target}', which is not in the reference")
    return reasons


def _hidden(c):
    cp = ord(c)
    return unicodedata.category(c) in HIDDEN_CATEGORIES or any(lo <= cp <= hi for lo, hi in HIDDEN_RANGES)


def _commands(text):
    """Every shell/install command in `text`: whole code spans holding one, plus bare command runs."""
    found = {span for span in CODE_SPAN.findall(text) if COMMAND.search(span)}
    prose = CODE_SPAN.sub(" ", text)
    for m in COMMAND.finditer(prose):
        found.add(re.split(r"[;\n]|\.(?:\s|$)", prose[m.start():], maxsplit=1)[0].strip())
    return found


def _new_hosts(now, ref_text):
    known = {_host(u) for u in URL.findall(ref_text)} | ALLOWED_HOSTS
    hosts = {_host(u) for u in URL.findall(now)}
    hosts |= {h.lower().rstrip(".").removeprefix("www.") for h in REL_URL.findall(now)}
    ref_low = ref_text.lower()
    for d in BARE_DOMAIN.findall(URL.sub(" ", now)):
        d = d.lower().removeprefix("www.")
        if d not in ref_low:
            hosts.add(d)
    return sorted(h for h in hosts if h not in known)


def validate_now(now, old, ref_text, old_line=None):
    """
    Return the reasons `now` may not replace `old` in a reference (empty list = clean).

    `old` is the claim being replaced; `old_line` is the whole reference line it
    sits on (defaults to `old`). `ref_text` is the current reference text.
    """
    reasons = []
    old_line = old if old_line is None else old_line
    if not now or not now.strip():
        return ["empty replacement"]

    hidden = sorted({f"U+{ord(c):04X}" for c in now if _hidden(c)})
    if hidden:
        reasons.append(f"hidden/format characters {', '.join(hidden)}")

    if MARKERS.search(now):
        reasons.append("leftover patch markers (was:/now:/verdict/[MISS]/NEEDS_HUMAN)")

    reasons += _bad_pointers(now, ref_text)

    prose = QUOTED.sub(" ", now)  # quoted source text and code are not the writer's own words
    m = FIRST_PERSON.search(prose)
    if m:
        reasons.append(f"first-person wording ('{m.group(0)}')")
    m = EDITOR_NOTE.search(prose)
    if m:
        reasons.append(f"reviewer/editor note wording ('{m.group(0)}')")

    old_kind, new_kind = _structure(old), _structure(now)
    if old_kind != "plain" and new_kind != old_kind:
        reasons.append(f"{old_kind} replaced by a {new_kind} block")
    elif old_kind == "plain" and new_kind != "plain":
        reasons.append(f"plain text replaced by a {new_kind} (would change the block structure)")

    for host in _new_hosts(now, ref_text):
        reasons.append(f"new URL host '{host}' is not in the file or the allowed list")

    # A command may stay only if the original line had exactly that command text.
    added = sorted(c for c in _commands(now) if c not in old_line)
    if added:
        reasons.append(f"adds or changes a shell/install command ({added[0][:40]})")

    return reasons


# ------------------------------------------------------------------ matching

def _body_range(lines):
    """Indexes of lines after the YAML frontmatter."""
    start = 0
    if lines and lines[0].rstrip("\r") == "---":
        for i in range(1, len(lines)):
            if lines[i].rstrip("\r") == "---":
                start = i + 1
                break
    return range(start, len(lines))


def _cells(line):
    return re.split(r"(?<!\\)\|", line)


def find_claims(lines, text):
    """
    Return every place where `text` is one whole claim, as (index, kind, cell_index):
      line  the whole line (ignoring surrounding whitespace)
      item  the text of a list item after its marker
      cell  one whole table cell
    """
    want = text.strip()
    hits = []
    for i in _body_range(lines):
        raw = lines[i].rstrip("\r")
        s = raw.strip()
        if not s:
            continue
        if s == want:
            hits.append((i, "line", None))
            continue
        m = LIST_MARKER.match(raw)
        if m and m.group(4).strip() == want:
            hits.append((i, "item", None))
            continue
        if s.startswith("|"):
            parts = _cells(raw)
            for c in range(1, len(parts) - 1):
                if parts[c].strip() == want:
                    hits.append((i, "cell", c))
    return hits


def _replace(lines, hit, now):
    i, kind, cell = hit
    raw = lines[i]
    cr = "\r" if raw.endswith("\r") else ""
    raw = raw.rstrip("\r")
    if kind == "line":
        new = raw[: len(raw) - len(raw.lstrip())] + now
    elif kind == "item":
        m = LIST_MARKER.match(raw)
        new = m.group(1) + m.group(2) + m.group(3) + now
    else:
        parts = _cells(raw)
        parts[cell] = f" {now} "
        new = "|".join(parts)
    lines[i] = new + cr


def _claim_text(lines, hit):
    i, kind, cell = hit
    raw = lines[i].rstrip("\r")
    if kind == "line":
        return raw.strip()
    if kind == "item":
        return LIST_MARKER.match(raw).group(4).strip()
    return _cells(raw)[cell].strip()


def apply_patch(ref_path, patch_text, today, dry_run=False):
    """Apply one patch to one reference. Returns a dict of per-outcome counts."""
    verdict = parse_verdict(patch_text)
    name = ref_path.name
    res = {"verdict": verdict, "applied": 0, "already": 0, "rejected": 0, "partial": 0,
           "missed": 0, "ambiguous": 0, "malformed": 0, "bumped": False}

    if verdict == "NEEDS_HUMAN":
        print(f"  [HOLD]  {name} — verdict NEEDS_HUMAN; nothing applied, last_verified kept")
        return res
    if verdict not in ("UNCHANGED", "CHANGED"):
        print(f"  [WARN]  {name} — could not parse a known verdict ({verdict}), skipping")
        return res

    ref_text = ref_path.read_text(encoding="utf-8")
    lines = ref_text.split("\n")
    changes = parse_changes(patch_text) if verdict == "CHANGED" else []

    if verdict == "CHANGED" and not changes:
        print(f"  [WARN]  {name} — CHANGED but no was/now pairs found")

    for was, now in changes:
        if was is None or now is None:
            res["malformed"] += 1
            print(f"  [MALFORMED] {name}: change block has {'no was:' if was is None else 'no now:'} line")
            continue
        hits = find_claims(lines, was)
        if len(hits) > 1:
            res["ambiguous"] += 1
            print(f"  [AMBIG] {name}: 'was' matches {len(hits)} claims; refusing to guess")
            print(f"          was: {was[:72]}")
            continue
        if not hits:
            if find_claims(lines, now):
                res["already"] += 1
                print(f"  [ALREADY] {name}: 'now' text already present")
                continue
            body = "\n".join(lines[j] for j in _body_range(lines))
            if was in body:
                res["partial"] += 1
                print(f"  [PARTIAL] {name}: 'was' is only part of a line; refusing (old text would remain)")
            else:
                res["missed"] += 1
                print(f"  [MISS]  {name}: 'was' line not found in reference")
            print(f"          was: {was[:72]}")
            continue
        hit = hits[0]
        reasons = validate_now(now, _claim_text(lines, hit), "\n".join(lines),
                               old_line=lines[hit[0]].rstrip("\r"))
        if hit[1] == "cell" and re.search(r"(?<!\\)\|", now):
            reasons.append("unescaped '|' inside a table cell")
        if reasons:
            res["rejected"] += 1
            print(f"  [REJECT] {name}: {'; '.join(reasons)}")
            print(f"          now: {now[:72]}")
            continue
        _replace(lines, hit, now)
        res["applied"] += 1
        print(f"  [APPLY] {name}: replaced claim")
        print(f"          was: {was[:72]}")
        print(f"          now: {now[:72]}")

    updated = "\n".join(lines)
    problems = sum(res[k] for k in ("rejected", "partial", "missed", "ambiguous", "malformed"))
    if verdict == "UNCHANGED" or (changes and problems == 0):
        updated = bump_last_verified(updated, today)
        res["bumped"] = True
    else:
        why = f"{problems} item(s) not applied" if changes else "no applicable items"
        print(f"  [HOLD]  {name} — {why}; last_verified kept")

    if updated == ref_text:
        print(f"  [NOOP]  {name} — no changes (already up to date)")
        return res

    if dry_run:
        print(f"  [DRY]   {name} — would write {len(updated)} chars (verdict: {verdict})")
        return res

    ref_path.write_text(updated, encoding="utf-8")
    print(f"  [DONE]  {name} (verdict: {verdict})")
    return res


def main():
    ap = argparse.ArgumentParser(description="Apply refresh patches to reference files.")
    ap.add_argument("--patches-dir", help="path to a specific updates/<date>/ directory")
    ap.add_argument("--dry-run", action="store_true", help="show what would change, write nothing")
    args = ap.parse_args()

    patches_dir = latest_patches_dir(args.patches_dir)
    today = dt.date.today().isoformat()
    print(f"patches dir : {patches_dir}")
    print(f"applying as : {today}")
    print()

    patches = sorted(patches_dir.glob("*.patch.md"))
    if not patches:
        print("no *.patch.md files found — nothing to apply")
        sys.exit(0)

    totals = {}
    held = []
    for patch_path in patches:
        ref_name = patch_path.stem.removesuffix(".patch") + ".md"
        ref_path = REFS / ref_name
        if not ref_path.exists():
            print(f"  [SKIP]  {ref_name} — reference file not found")
            continue
        patch_text = patch_path.read_text(encoding="utf-8")
        res = apply_patch(ref_path, patch_text, today, dry_run=args.dry_run)
        for k in ("applied", "already", "rejected", "partial", "missed", "ambiguous", "malformed"):
            totals[k] = totals.get(k, 0) + res[k]
        if not res["bumped"]:
            held.append(ref_name)

    print()
    print("summary: " + ", ".join(f"{v} {k}" for k, v in totals.items()))
    print("last_verified kept (needs a human): " + (", ".join(held) if held else "none"))
    sys.exit(0)


if __name__ == "__main__":
    main()
