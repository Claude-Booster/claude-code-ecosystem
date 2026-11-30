#!/usr/bin/env python3
"""
apply_patches.py - automatically apply refresh patches to reference files.

Reads every *.patch.md from the most-recent updates/<date>/ directory and
applies it to the matching references/<name>.md. Everything it prints is also
written to updates/<date>/apply.log, so the refresh PR shows what was refused.

Verdict handling:
  UNCHANGED   bump last_verified, nothing else (held if the patch has any
              other content, which the prompt forbids for UNCHANGED)
  CHANGED     apply was→now replacements; bump last_verified only if every
              item applied and "Could not verify" is empty / "none found"
  NEEDS_HUMAN skip the file entirely; last_verified is not moved

Each `###` change block must have exactly one single-line `- was:` and one
single-line `- now:` (an optional `- note:` is ignored); anything else is
[MALFORMED]. Each `was:` must match one whole claim in the reference: a whole
line, the text of a list item after its marker, or a whole table cell.
Otherwise the item is [PARTIAL], [MISS] or [AMBIG].

Each `now:` is checked before it is written (see validate_now): it must be a
plain replacement line, not reviewer prose, and must not add links, HTML,
commands or characters the reference did not already have. A refused item
is reported ([REJECT] ...) and skipped; the other items of the same patch
still apply, but the file keeps its old last_verified ([HOLD]) so the gate
keeps flagging it for a human.

Idempotent: running twice produces the same result.

Usage:
  python3 scripts/apply_patches.py
  python3 scripts/apply_patches.py --patches-dir updates/2026-09-22
  python3 scripts/apply_patches.py --dry-run
"""

import argparse
import datetime as dt
import html
import os
import pathlib
import re
import sys
import tempfile
import unicodedata
from urllib.parse import unquote, urlparse

ROOT = pathlib.Path(__file__).resolve().parent.parent
REFS = ROOT / "references"
UPDATES = ROOT / "updates"

# Hosts a `now:` line may link to even if the target file does not link to them yet.
# Any other new host must already appear somewhere in the target file. For
# github.com the owner/repo must also already appear in the target file.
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
GITHUB_HOSTS = {"github.com": 0, "api.github.com": 1, "raw.githubusercontent.com": 0}  # host -> repo path offset

# Section names used inside patch files. They do not exist in references.
PATCH_SECTIONS = ("Could not verify", "New entries", "No longer relevant", "Status changes")
FIELD_LINE = re.compile(r"^- (?:was|now|source|confidence|note|why(?: include)?|argument):", re.IGNORECASE | re.ASCII)

LIST_MARKER = re.compile(r"^(\s*)([-*+]|\d+[.)])(\s+)(.*)$")
URL = re.compile(r"\b[a-z][a-z0-9+.-]*://[^\s<>()\[\]`'\"]+", re.IGNORECASE)
REL_URL = re.compile(r"(?<![:\w/])//([a-z0-9-]+(?:\.[a-z0-9-]+)+)(/[^\s<>()\[\]`'\"]*)?", re.IGNORECASE)
BAD_SCHEME = re.compile(r"\b(?:javascript|vbscript|data|file):", re.IGNORECASE)
ATTR_URL = re.compile(r"\b(?:href|src)\s*=", re.IGNORECASE)
# Bare domain names with a common TLD (".md" and file names are not matched).
BARE_DOMAIN = re.compile(
    r"(?<![\w@/.-])((?:[a-z0-9-]+\.)+(?:com|net|org|io|ai|dev|app|co|xyz|sh|me|gg|ly|so|to|cc|info|biz))(?![\w-])",
    re.IGNORECASE,
)
# GitHub Markdown auto-links any www. domain and any e-mail address, whatever the TLD.
WWW_DOMAIN = re.compile(r"(?<![\w@/.-])(www\.[a-z0-9-]+(?:\.[a-z0-9-]+)+)(/[^\s<>()\[\]`'\"]*)?", re.IGNORECASE)
EMAIL_DOMAIN = re.compile(r"[\w.+-]+@((?:[a-z0-9-]+\.)+[a-z]{2,})(?![\w.-])", re.IGNORECASE)
# Sequences that can start or change a link authority. Structural rule: a `now:` may
# contain one only if the old line already contains that exact sequence. This does
# not depend on recognising every URL shape (//host@host, /\\host, https:\\host, ...).
LINK_FORMING = re.compile(r"@|\\|//|:/|:\\|www\.|\b[a-z][a-z0-9+.-]*:(?=[/\\])", re.IGNORECASE)
# A backslash that an HTML entity produced (e.g. "&#92;.") must not be read as a
# Markdown escape, so it is looked for in the entity-decoded text before escapes go.
ENTITY_BACKSLASH = re.compile(r"\\(?=[/\\@.:])")
SCHEME_NO_SLASHES = re.compile(r"\bhttps?:(?!//)", re.IGNORECASE)
HTML_TAG = re.compile(r"</?([a-z][\w-]*)(?=[\s/>])[^>]*>", re.IGNORECASE)
CODE_SPAN = re.compile(r"`[^`]*`")
QUOTED = re.compile(r"`[^`]*`|\"[^\"]*\"|“[^”]*”")
FIRST_PERSON = re.compile(
    r"(?<![\w/.\-'’])(?:(?-i:I)|i'm|i've|i'd|i'll|i’m|i’ve|i’d|i’ll|me|my|mine|we|we're|we've|we’re|we’ve|our|ours"
    r"|(?-i:us)|(?-i:Us))(?![\w/\-'’])",
    re.IGNORECASE,
)
EDITOR_NOTE = re.compile(
    r"\breworded\b|\bshould (?:no longer|not) be (?:described|listed|called|presented|cited|characteri[sz]ed)\b"
    r"|\bkeep the point\b|\bchange the evidence\b|\bneeds? a nudge\b|\bstill holds\b|\bworth correcting\b"
    r"|\bmischaracteri[sz]|\b(?:standing|fresh) drift\b|\bexisting error\b|\bnot a new event\b"
    r"|\bthis (?:patch|claim|entry|row|section)\b|\bthe (?:patch|reviewer)\b|\b(?:this|the) file (?:currently|already|still)\b"
    r"|\b(?:observation|claim|statement|figure|wording) (?:is|was) (?:correct|wrong|right)\b"
    r"|\bif merged\b|\brecommend deleting\b|\bhuman (?:edit|review)\b|\bnote to (?:the )?(?:editor|reviewer)\b"
    r"|\bno change (?:made|needed)\b|\bleft the rest\b|\bflag(?:ging|ged)? (?:this )?for follow-?up\b"
    r"|\bunable to (?:confirm|verify)\b|\bcould not (?:confirm|verify)\b|(?:^|[\s(])note:"
    r"|\bneeds? (?:a )?(?:human|manual) (?:review|check)\b|\b(?:TODO|FIXME)\b",
    re.IGNORECASE,
)
MARKERS = re.compile(
    r"(?:^|[\s(])-?\s*(?:was|now|verdict)\s*:|\[(?:MISS|APPLY|DONE|NOOP|WARN|DATE|DRY|SKIP|REJECT|HOLD|PARTIAL|AMBIG"
    r"|MALFORMED)\]|NEEDS_HUMAN|\bverified_against\b|\bsearches_run\b",
    re.IGNORECASE,
)
SEE = re.compile(r"\bsee\s+", re.IGNORECASE)
COMMAND = re.compile(
    r"\b(?:npm|pnpm|yarn|bun)(?:\.cmd|\.exe)?\s+(?:i|install|add|exec|dlx|x|create|run)\b"
    r"|\b(?:npx|pnpx|bunx|uvx)(?:\.cmd|\.exe)?\s+\S"
    r"|\b(?:pip3?|pipx)\s+install\b|\bpython3?\s+-m\s+pip\b|\buv\s+(?:pip|tool|add|run)\b"
    r"|\b(?:brew|winget|choco|scoop|gem|cargo|go)\s+install\b|\bapt(?:-get)?\s+install\b|\bgo\s+run\b"
    r"|\bdeno\s+(?:run|install)\b|\b(?:docker|podman)(?:\.exe)?\s+(?:run|pull)\b|\bgit\s+clone\b"
    r"|\bpipx\s+(?:run|runpip)\b|\bcargo\s+binstall\b|\bnix\s+(?:run|shell|profile\s+install)\b"
    r"|\b(?:curl|wget|iwr|irm|Invoke-WebRequest|Invoke-RestMethod|iex|Invoke-Expression)\b"
    r"|\|\s*(?:sudo\s+)?(?:ba|z|da)?sh\b|\bsudo\b|\b(?:ba|z)?sh\s+(?:-c\b|<\()|\beval\s|\bchmod\s+\+x\b"
    r"|(?:^|\s|&&|;)\./[\w.-]+|\bpowershell(?:\.exe)?\s+-|\bpwsh\s+-"
    r"|\bclaude\s+(?:mcp\s+add|plugin\s+(?:install|marketplace))\b|/plugin\s+(?:install|marketplace)\b"
    r"|\b(?:node|python3?|py|deno|ruby|perl|php)\s+-[ec]\b|\b(?:ba|z|da)?sh\s+\S+\.sh\b"
    r"|\bgh\s+(?:extension|ext)\s+install\b|\bcode\s+--install-extension\b|(?:^|\s)\.[\\/][\w.-]+",
    re.IGNORECASE,
)
# Inside a code span, shell chaining/substitution/redirection marks the span as a command.
SHELL_META = re.compile(r"&&|\|\||\|\s*\w|\$\(|;\s*\w|>\s*[/~\w]")
HIDDEN_CATEGORIES = {"Cc", "Cf", "Co", "Cs", "Cn", "Zl", "Zp"}
# Variation selectors are category Mn but invisible; they can smuggle data into text.
HIDDEN_RANGES = (
    # Unicode Default_Ignorable_Code_Point ranges that are not category Cf/Cn,
    # plus blank-looking letters (Hangul fillers, Braille blank).
    (0x034F, 0x034F), (0x115F, 0x1160), (0x17B4, 0x17B5), (0x180B, 0x180F), (0x2800, 0x2800),
    (0x3164, 0x3164), (0xFE00, 0xFE0F), (0xFFA0, 0xFFA0), (0xFFF0, 0xFFF8), (0x1BCA0, 0x1BCA3),
    (0x1D173, 0x1D17A), (0xE0000, 0xE0FFF),
)
NONE_LINE = re.compile(r"^[-*]?\s*none(?: found)?\.?$", re.IGNORECASE)
OUTCOMES = ("applied", "rejected", "partial", "missed", "ambiguous", "malformed")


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


def _block_problem(lines):
    """Why a ### change block cannot be applied safely, or None."""
    was_n = sum(1 for ln in lines if re.match(r"^- was:", ln, re.IGNORECASE | re.ASCII))
    now_n = sum(1 for ln in lines if re.match(r"^- now:", ln, re.IGNORECASE | re.ASCII))
    if was_n > 1 or now_n > 1:
        return f"block has {was_n} was: and {now_n} now: lines; use one ### block per change"
    if was_n == 0 or now_n == 0:
        return "change block has no was: line" if was_n == 0 else "change block has no now: line"
    for field in ("was", "now"):
        start = next(i for i, ln in enumerate(lines) if re.match(rf"^- {field}:", ln, re.IGNORECASE | re.ASCII))
        if not lines[start].split(":", 1)[1].strip():
            return f"empty {field}: value"
        for ln in lines[start + 1:]:
            if FIELD_LINE.match(ln) or ln.startswith("###"):
                break
            if ln.strip():
                return f"{field}: continues on more lines; only single-line values are applied"
    return None


def parse_changes(text):
    """
    Return the change items of the ## Changed and ## Status changes sections, as
    dicts {was, now, problem}. `problem` is None for a well-formed block, else
    the reason it is malformed. `- note:` and other field lines are ignored.
    """
    items = []
    for section_match in re.finditer(
        r"^## (?:Changed|Status changes)\s*\n(.*?)(?=^## |\Z)",
        text, re.MULTILINE | re.DOTALL
    ):
        for change in re.split(r"^### .+", section_match.group(1), flags=re.MULTILINE):
            lines = change.split("\n")
            if not any(re.match(r"^- (?:was|now):", ln, re.IGNORECASE | re.ASCII) for ln in lines):
                continue
            # [ \t]* (not \s*) so an empty value can never swallow the next line.
            was_m = re.search(r"^- was:[ \t]*(.*)$", change, re.MULTILINE | re.IGNORECASE | re.ASCII)
            now_m = re.search(r"^- now:[ \t]*(.*)$", change, re.MULTILINE | re.IGNORECASE | re.ASCII)
            items.append({
                "was": was_m.group(1).strip() if was_m else None,
                "now": now_m.group(1).strip() if now_m else None,
                "problem": _block_problem(lines),
            })
    return items


def _section(text, name):
    """Body of every `##`/`###` section named `name` (any case), up to the next heading."""
    return "\n".join(m.group(1) for m in re.finditer(
        rf"^#{{2,3}}[ \t]*{re.escape(name)}[ \t]*:?[ \t]*\n(.*?)(?=^#{{1,3}}[ \t]|\Z)",
        text, re.MULTILINE | re.DOTALL | re.IGNORECASE))


def _has_content(body):
    return any(ln.strip() and not NONE_LINE.match(ln.strip()) for ln in body.split("\n"))


def date_hold_reason(patch_text, verdict):
    """Why the date must not move even if every change applied, or None."""
    if _has_content(_section(patch_text, "Could not verify")):
        return "'Could not verify' lists open items"
    if verdict == "UNCHANGED":
        extra = [
            ln for ln in patch_text.split("\n")
            if ln.strip() and not NONE_LINE.match(ln.strip())
            and not re.match(r"^(?:# Patch:|verified_against:|searches_run:|verdict:|#{2,3} )", ln.strip())
        ]
        if extra:
            return "UNCHANGED patch has body content"
    return None


def bump_last_verified(text, today):
    return re.sub(
        r"^(last_verified:\s*)\S+",
        lambda m: m.group(1) + today,
        text,
        count=1,
        flags=re.MULTILINE,
    )


def write_atomic(path, text):
    """Write text with LF newlines via a temp file in the same folder, then replace."""
    path = pathlib.Path(path)
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


# ---------------------------------------------------------------- validation

def normalize(text):
    """What a renderer would show: HTML entities decoded, Markdown escapes dropped, NFKC."""
    prev = None
    while prev != text:
        prev, text = text, html.unescape(text)
    text = re.sub(r"\\([!-/:-@\[-`{-~])", r"\1", text)
    return unicodedata.normalize("NFKC", text)


def _host(url):
    # Browsers and fetch tools treat "\\" like "/", so parse it that way.
    try:
        host = (urlparse(url.replace("\\", "/")).hostname or "").lower().rstrip(".")
    except ValueError:
        return "invalid-url"
    return host.removeprefix("www.")


def _headings(ref_text):
    return {m.group(1).strip().lower() for m in re.finditer(r"^#{1,6}\s+(.+?)\s*#*\s*$", ref_text, re.MULTILINE)}


def _structure(text):
    """Kind of Markdown block a claim is; `plain` may only be replaced by `plain`."""
    s = text.strip()
    if re.match(r"^(?:```|~~~)", s):
        return "code fence"
    if re.fullmatch(r"(?:=+|-{3,}|\*{3,}|_{3,}|(?:[-*_]\s*){3,})", s):
        return "rule/setext underline"
    m = LIST_MARKER.match(s)
    if m:
        return "numbered list item" if m.group(2)[0].isdigit() else "bullet list item"
    if s.startswith("|"):
        return "table row"
    if re.match(r"#{1,6}\s", s):
        return "heading"
    if s.startswith(">"):
        return "block quote"
    if re.match(r"\[[^\]]+\]:", s):
        return "link definition"
    if re.match(r"</?[a-z!]", s, re.IGNORECASE):
        return "HTML block"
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
    """The set of shell/install commands in `text`: code spans holding one, plus bare command runs."""
    found = {" ".join(span.split()) for span in CODE_SPAN.findall(text)
             if COMMAND.search(span[1:-1]) or SHELL_META.search(span)}
    prose = CODE_SPAN.sub(" ", text)
    for m in COMMAND.finditer(prose):
        run = re.split(r"[;\n]|\.(?:\s|$)|\s\(", prose[m.start():], maxsplit=1)[0]
        found.add(" ".join(run.split()))
    return found


def _github_repo(url):
    """owner/repo (lowercase) of a GitHub URL, '' for GitHub URLs without one, None otherwise.
    Returns '?' for a path with dot segments or encoded separators, which a browser
    would resolve to a different repo."""
    host = _host(url)
    if host not in GITHUB_HOSTS:
        return None
    segs = [unquote(s) for s in urlparse(url.replace("\\", "/")).path.split("/") if s]
    if any(s in (".", "..") or "/" in s or "\\" in s for s in segs):
        return "?"
    off = GITHUB_HOSTS[host]
    if host == "api.github.com" and (not segs or segs[0] != "repos"):
        return ""
    segs = segs[off:]
    return "/".join(segs[:2]).lower().rstrip(".,;:!?").removesuffix(".git") if segs else ""


def _links(text):
    """(urls, hosts) in text. //host and www. links become https URLs; bare and e-mail domains are hosts."""
    urls = [u.rstrip(".,;:!?") for u in URL.findall(text)]
    rest = URL.sub(" ", text)
    for pattern in (REL_URL, WWW_DOMAIN):
        urls += ["https://" + m.group(1) + (m.group(2) or "") for m in pattern.finditer(rest)]
        rest = pattern.sub(" ", rest)
    hosts = {_host(u) for u in urls}
    hosts |= {d.lower().rstrip(".").removeprefix("www.") for d in BARE_DOMAIN.findall(rest) + EMAIL_DOMAIN.findall(rest)}
    return urls, hosts


def _mentions(ref_low, token):
    """True if `token` appears in the file as a whole token (not inside a longer name)."""
    return re.search(rf"(?<![\w.-]){re.escape(token)}(?![\w-]|\.\w)", ref_low) is not None


def _decode_entities(text):
    prev = None
    while prev != text:
        prev, text = text, html.unescape(text)
    return unicodedata.normalize("NFKC", text)


def _link_forming(text, raw):
    """Every link-forming sequence in normalized `text` (also percent-decoded), plus
    backslashes before / \\ @ . : in the entity-decoded `raw` text."""
    found = {m.group(0).lower() for s in (text, unquote(text)) for m in LINK_FORMING.finditer(s)}
    decoded = _decode_entities(raw)
    found |= {"\\" + m.string[m.end()] for m in ENTITY_BACKSLASH.finditer(decoded)}
    return found


def _link_problems(now, ref_text):
    reasons = []
    ref_low = ref_text.lower()
    _, ref_hosts = _links(ref_text)
    urls, hosts = _links(now)
    for host in sorted(hosts):
        if host not in ref_hosts and host not in ALLOWED_HOSTS and not _mentions(ref_low, host):
            reasons.append(f"new URL host '{host}' is not in the file or the allowed list")
    for url in urls:
        authority = re.split(r"[/?#]", url.split("://", 1)[-1].removeprefix("//"), maxsplit=1)[0]
        if "\\" in url:
            reasons.append("backslash in a URL (parsed differently by browsers)")
        if "@" in authority:
            reasons.append("user name ('@') before the host in a URL")
        repo = _github_repo(url)
        if repo == "?":
            reasons.append("GitHub link with dot segments or encoded separators")
        elif repo and not _mentions(ref_low, repo):
            reasons.append(f"GitHub repo '{repo}' is not already in the file")
    if BAD_SCHEME.search(now):
        reasons.append("javascript:/data:/file: link")
    return reasons

def validate_now(now, old, ref_text, old_line=None):
    """
    Return the reasons `now` may not replace `old` in a reference (empty list = clean).

    `old` is the claim being replaced; `old_line` is the whole reference line it
    sits on (defaults to `old`). `ref_text` is the current reference text.
    All content checks run on the normalized text (entities decoded, escapes
    dropped, NFKC), which is what a Markdown renderer would show.
    """
    reasons = []
    old_line = old if old_line is None else old_line
    if not now or not now.strip():
        return ["empty replacement"]

    hidden = sorted({f"U+{ord(c):04X}" for c in now + normalize(now) if _hidden(c)})
    if hidden:
        reasons.append(f"hidden/format characters {', '.join(hidden)}")

    text, ref_n, old_n = normalize(now), normalize(ref_text), normalize(old_line)

    foreign = sorted({c for c in text if ord(c) > 127 and unicodedata.category(c).startswith("L") and c not in ref_n})
    if foreign:
        reasons.append(f"non-ASCII letters not used elsewhere in the file ({''.join(foreign)}; possible homoglyphs)")

    if MARKERS.search(text):
        reasons.append("leftover patch markers (was:/now:/verdict/[MISS]/NEEDS_HUMAN)")

    reasons += _bad_pointers(text, ref_n)

    m = FIRST_PERSON.search(QUOTED.sub(" ", text))  # quoted vendor text may say "we"
    if m:
        reasons.append(f"first-person wording ('{m.group(0)}')")
    m = EDITOR_NOTE.search(CODE_SPAN.sub(" ", text))  # quotes are checked too
    if m:
        reasons.append(f"reviewer/editor note wording ('{m.group(0).strip()}')")

    old_kind, new_kind = _structure(old), _structure(text)
    if old_kind != "plain" and new_kind != old_kind:
        reasons.append(f"{old_kind} replaced by a {new_kind} block")
    elif old_kind == "plain" and new_kind != "plain":
        reasons.append(f"plain text replaced by a {new_kind} (would change the block structure)")

    reasons += _link_problems(text, ref_n)
    added = sorted(_link_forming(text, now) - _link_forming(old_n, old_line))
    if added:
        reasons.append(f"adds link-forming text not in the old line ({' '.join(added)})")
    if any(SCHEME_NO_SLASHES.search(s) for s in (text, unquote(text))):
        reasons.append("http(s): not followed by //")

    if "<!--" in text:
        reasons.append("HTML comment")
    new_tags = {t.lower() for t in HTML_TAG.findall(CODE_SPAN.sub(" ", text))}
    old_tags = {t.lower() for t in HTML_TAG.findall(CODE_SPAN.sub(" ", old_n))}
    if new_tags - old_tags:
        reasons.append(f"adds HTML tags ({', '.join(sorted(new_tags - old_tags))})")
    elif ATTR_URL.search(text) and not ATTR_URL.search(old_n):
        reasons.append("adds an href=/src= attribute")

    added = sorted(_commands(text) - _commands(old_n))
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


def apply_patch(ref_path, patch_text, today, dry_run=False, out=print):
    """Apply one patch to one reference. Returns a dict of per-outcome counts."""
    verdict = parse_verdict(patch_text)
    name = ref_path.name
    res = {"verdict": verdict, "bumped": False, **{k: 0 for k in OUTCOMES}}

    if verdict == "NEEDS_HUMAN":
        out(f"  [HOLD]  {name} — verdict NEEDS_HUMAN; nothing applied, last_verified kept")
        return res
    if verdict not in ("UNCHANGED", "CHANGED"):
        out(f"  [WARN]  {name} — could not parse a known verdict ({verdict[:20]}), skipping")
        return res

    ref_text = ref_path.read_text(encoding="utf-8")
    lines = ref_text.split("\n")
    items = parse_changes(patch_text) if verdict == "CHANGED" else []

    if verdict == "CHANGED" and not items:
        out(f"  [WARN]  {name} — CHANGED but no was/now pairs found")

    for item in items:
        was, now = item["was"], item["now"]
        if item["problem"]:
            res["malformed"] += 1
            out(f"  [MALFORMED] {name}: {item['problem']}")
            if was:
                out(f"          was: {was[:72]}")
            continue
        hits = find_claims(lines, was)
        if len(hits) > 1:
            res["ambiguous"] += 1
            out(f"  [AMBIG] {name}: 'was' matches {len(hits)} claims; refusing to guess")
            out(f"          was: {was[:72]}")
            continue
        if not hits:
            body = "\n".join(lines[j] for j in _body_range(lines))
            if was and was in body:
                res["partial"] += 1
                out(f"  [PARTIAL] {name}: 'was' is only part of a line; refusing (old text would remain)")
            else:
                res["missed"] += 1
                out(f"  [MISS]  {name}: 'was' line not found in reference")
            out(f"          was: {was[:72]}")
            continue
        hit = hits[0]
        reasons = validate_now(now, _claim_text(lines, hit), "\n".join(lines),
                               old_line=lines[hit[0]].rstrip("\r"))
        if hit[1] == "cell" and re.search(r"(?<!\\)\|", now):
            reasons.append("unescaped '|' inside a table cell")
        if reasons:
            res["rejected"] += 1
            out(f"  [REJECT] {name}: {'; '.join(reasons)}")
            out(f"          now: {now[:72]}")
            continue
        _replace(lines, hit, now)
        res["applied"] += 1
        out(f"  [APPLY] {name}: replaced claim")
        out(f"          was: {was[:72]}")
        out(f"          now: {now[:72]}")

    updated = "\n".join(lines)
    problems = sum(res[k] for k in OUTCOMES if k != "applied")
    hold = date_hold_reason(patch_text, verdict)
    if problems:
        hold = f"{problems} item(s) not applied"
    elif verdict == "CHANGED" and not items:
        hold = "no applicable items"
    if hold:
        out(f"  [HOLD]  {name} — {hold}; last_verified kept")
    else:
        updated = bump_last_verified(updated, today)
        res["bumped"] = True

    if updated == ref_text:
        out(f"  [NOOP]  {name} — no changes (already up to date)")
        return res

    if dry_run:
        out(f"  [DRY]   {name} — would write {len(updated)} chars (verdict: {verdict})")
        return res

    write_atomic(ref_path, updated)
    out(f"  [DONE]  {name} (verdict: {verdict})")
    return res


def main():
    ap = argparse.ArgumentParser(description="Apply refresh patches to reference files.")
    ap.add_argument("--patches-dir", help="path to a specific updates/<date>/ directory")
    ap.add_argument("--dry-run", action="store_true", help="show what would change, write nothing")
    args = ap.parse_args()

    patches_dir = latest_patches_dir(args.patches_dir)
    log = []

    def out(line=""):
        print(line)
        log.append(line)

    today = dt.date.today().isoformat()
    out(f"patches dir : {patches_dir.as_posix()}")
    out(f"applying as : {today}")
    out()

    patches = sorted(patches_dir.glob("*.patch.md"))
    if not patches:
        print("no *.patch.md files found — nothing to apply")
        sys.exit(0)

    totals = dict.fromkeys(OUTCOMES, 0)
    held = []
    for patch_path in patches:
        ref_name = patch_path.stem.removesuffix(".patch") + ".md"
        ref_path = REFS / ref_name
        if not ref_path.exists():
            out(f"  [SKIP]  {ref_name} — reference file not found")
            continue
        patch_text = patch_path.read_text(encoding="utf-8")
        res = apply_patch(ref_path, patch_text, today, dry_run=args.dry_run, out=out)
        for k in OUTCOMES:
            totals[k] += res[k]
        if not res["bumped"]:
            held.append(ref_name)

    out()
    out("summary: " + ", ".join(f"{v} {k}" for k, v in totals.items()))
    out("last_verified kept (needs a human): " + (", ".join(held) if held else "none"))
    if args.dry_run:
        pass
    elif patches_dir.name == today:
        write_atomic(patches_dir / "apply.log", "\n".join(log) + "\n")
    else:
        # An older folder's apply.log is a committed record of that run: keep it.
        print(f"apply.log not written: {patches_dir.name} is not today's folder")
    sys.exit(0)


if __name__ == "__main__":
    main()
