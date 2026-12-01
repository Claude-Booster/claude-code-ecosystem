#!/usr/bin/env python3
"""Sync every displayed date in the repo to the reference `last_verified` dates.

Run after apply_patches.py. Idempotent; writes a file only when a date changed.

- Each `references/<f>.md` body line `Snapshot <date>` → that file's own `last_verified`.
- Corpus-level surfaces → the OLDEST (min) `last_verified`, so the bundle date
  advances only once every reference file has been re-verified to that date.
  A corpus date already shown is never moved backwards:
    * README badges `snapshot`/`verified` (shields.io escapes a literal dash as `--`,
      so an ISO date appears doubled in the badge URL but plain in alt text),
    * SKILL.md front-matter description (`snapshot <date>`) and body (`Snapshot: **<date>**`),
    * assets/banner.svg (`SNAPSHOT <date>`).
"""
import os
import pathlib
import re
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent


def last_verified(text):
    m = re.search(r"^last_verified:\s*(\d{4}-\d{2}-\d{2})", text, re.MULTILINE)
    return m.group(1) if m else None


changed = []
per_file = []
dates = []
for ref in sorted((ROOT / "references").glob("*.md")):
    text = ref.read_text(encoding="utf-8")
    d = last_verified(text)
    if d:
        per_file.append((ref, text, d))
        dates.append(d)

if not dates:
    print("update_dates: no last_verified dates found in references/", file=sys.stderr)
    sys.exit(1)

corpus = min(dates)  # ISO dates sort lexicographically


def later(shown):
    """The date to display where `shown` is displayed now: never earlier than it."""
    return max(shown, corpus)


def write_if_changed(path, new_text, old_text):
    if new_text != old_text:
        # Atomic LF write: temp file in the same folder, then replace.
        fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp")
        try:
            with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
                f.write(new_text)
            os.replace(tmp, path)
        except BaseException:
            if os.path.exists(tmp):
                os.unlink(tmp)
            raise
        changed.append(path.name)


# 1. Each reference body "Snapshot <date>" → that file's own last_verified.
for ref, text, d in per_file:
    write_if_changed(ref, re.sub(r"(?m)^(Snapshot )\d{4}-\d{2}-\d{2}", rf"\g<1>{d}", text), text)

# 2. SKILL.md — corpus date (description + body).
skill = ROOT / "SKILL.md"
st = skill.read_text(encoding="utf-8")
new = re.sub(r"(snapshot )(\d{4}-\d{2}-\d{2})", lambda m: m.group(1) + later(m.group(2)), st)
new = re.sub(r"(Snapshot: \*\*)(\d{4}-\d{2}-\d{2})(\*\*)", lambda m: m.group(1) + later(m.group(2)) + m.group(3), new)
write_if_changed(skill, new, st)

# 3. assets/banner.svg — corpus date.
banner = ROOT / "assets" / "banner.svg"
if banner.exists():
    bt = banner.read_text(encoding="utf-8")
    write_if_changed(banner, re.sub(r"(SNAPSHOT )(\d{4}-\d{2}-\d{2})", lambda m: m.group(1) + later(m.group(2)), bt), bt)

# 4. README badges + alt text — corpus date.
readme = ROOT / "README.md"
rt = readme.read_text(encoding="utf-8")


def badge(m):
    # shields.io shows a literal dash as `--`, so the badge date is "YYYY--MM--DD".
    return m.group(1) + later(m.group(2).replace("--", "-")).replace("-", "--") + m.group(3)


def alt(m):
    return m.group(1) + later(m.group(2)) + m.group(3)


new = re.sub(r"(badge/(?:snapshot|verified)-)(\d{4}--\d{2}--\d{2})(-)", badge, rt)
new = re.sub(r'(alt="(?:snapshot|last verified) )(\d{4}-\d{2}-\d{2})(")', alt, new)
write_if_changed(readme, new, rt)

if changed:
    print(f"update_dates: corpus date {corpus} (oldest last_verified) — updated {', '.join(changed)}")
else:
    print(f"update_dates: nothing to change (oldest last_verified is {corpus})")
