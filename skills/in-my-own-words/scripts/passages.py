#!/usr/bin/env python3
"""Pick a few of the author's own passages to write next to. No model involved.

    passages.py --genre essay                 4 passages from essays
    passages.py --genre linkedin,blog --lang es --out bank.md

A description of a voice, used alone, makes the model show the author's
traits more often than the author does. Real passages fix that, and the
genre matters more than the topic: a launch post written next to the
author's essays comes out as an essay, or as the model's idea of a launch
post. So the passages are chosen by the genre column of sources/index.md,
in the order the genres are given, and never by subject.

Only `hand` sources count. If a genre has none, `assisted` ones are used
and the output says so, because then the passages partly show the model.

Reads config.yaml (`passages:`) and sources/index.md from the profile.
Standard library only.
"""

import argparse
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from measure import paragraphs, profile_home, prose, words  # noqa: E402

TRUST = ["hand", "assisted"]          # never drafted or unknown
WINDOW = (80, 220)                    # words per passage


def settings(home: pathlib.Path) -> dict:
    """`passages:` from config.yaml, read without a YAML parser."""
    out = {"count": 4, "min_provenance": "hand"}
    cfg = home / "config.yaml"
    if not cfg.exists():
        return out
    text = cfg.read_text(encoding="utf-8")
    m = re.search(r"^passages:[ \t]*(\{.*?\}|\n(?:[ \t]+.*\n?)+)", text, re.M)
    if m:
        for key, val in re.findall(r"(count|min_provenance)\s*:\s*([\w-]+)", m.group(1)):
            out[key] = int(val) if key == "count" else val
    return out


def index(home: pathlib.Path):
    """Rows of the sources/index.md table, keyed by lower-case header."""
    path = home / "sources" / "index.md"
    if not path.exists():
        sys.exit(f"no source index at {path}")
    rows, head = [], None
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip().startswith("|"):
            if head:
                break                 # first table only
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if head is None:
            head = [c.lower() for c in cells]
        elif not set("".join(cells)) <= set("-: "):
            rows.append(dict(zip(head, cells)))
    return rows


def raw_file(row: dict, home: pathlib.Path):
    """The raw/ file a row points at, if it names one."""
    for cell in (row.get("source", ""), row.get("title", "")):
        m = re.search(r"(?:raw/)?([\w.-]+\.(?:md|txt))", cell)
        if m:
            f = home / "sources" / "raw" / m.group(1)
            if f.is_file():
                return f
    return None


def windows(text: str):
    """Runs of whole paragraphs inside the word window, in reading order."""
    out, cur, n = [], [], 0
    for p in paragraphs(prose(text)):
        w = words(p)
        if cur and n + w > WINDOW[1]:
            if n >= WINDOW[0]:
                out.append("\n\n".join(cur))
            cur, n = [], 0
        cur.append(p)
        n += w
    if cur and n >= WINDOW[0]:
        out.append("\n\n".join(cur))
    return out


def pick(genres, lang, count, floor, home):
    rows = index(home)
    allowed = TRUST[: TRUST.index(floor) + 1] if floor in TRUST else TRUST[:1]
    notes, chosen = [], []

    for genre in genres:
        if len(chosen) >= count:
            break
        pool = [r for r in rows
                if r.get("genre", "").lower() == genre
                and (not lang or r.get("lang", "").lower() == lang)]
        if not pool:
            notes.append(f"no sources tagged genre `{genre}`")
            continue
        for level in TRUST:
            usable = [r for r in pool if r.get("provenance", "").lower() == level]
            if usable:
                break
        else:
            notes.append(f"`{genre}`: no `hand` or `assisted` sources")
            continue
        if level not in allowed:
            notes.append(f"`{genre}`: only `{level}` sources — passages partly show the model")
        files = [(r, raw_file(r, home)) for r in usable]
        missing = [r.get("title") or r.get("source") for r, f in files if f is None]
        if missing:
            notes.append(f"`{genre}`: no raw/ file for {', '.join(missing)}")
        per_source = [(r, f, windows(f.read_text(encoding="utf-8", errors="replace")))
                      for r, f in files if f]
        # round-robin across sources, so one long piece can't fill the bank
        depth = 0
        while len(chosen) < count and any(depth < len(w) for _, _, w in per_source):
            for r, f, w in per_source:
                if depth < len(w) and len(chosen) < count:
                    chosen.append((genre, level, f, w[depth]))
            depth += 1

    if len(chosen) < count:
        notes.append(f"found {len(chosen)} of {count} passages")
    return chosen, notes


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--genre", required=True,
                    help="comma-separated, closest genre first (e.g. linkedin,blog)")
    ap.add_argument("--lang", help="only sources in this language")
    ap.add_argument("--count", type=int, help="overrides passages.count")
    ap.add_argument("--out", help="also write the bank here, for measure.py --bank")
    a = ap.parse_args()

    home = profile_home()
    cfg = settings(home)
    count = a.count or cfg["count"]
    genres = [g.strip().lower() for g in a.genre.split(",") if g.strip()]
    chosen, notes = pick(genres, (a.lang or "").lower(), count, cfg["min_provenance"], home)

    parts = ["Reference text for rhythm and moves. Not content: copy nothing.\n"]
    for genre, level, f, text in chosen:
        parts.append(f"<!-- {f.name} · {genre} · {level} -->\n\n{text}\n")
    bank = "\n---\n\n".join(parts)
    print(bank)
    for n in notes:
        print(f"  ! {n}", file=sys.stderr)
    if a.out:
        pathlib.Path(a.out).write_text(bank, encoding="utf-8")
    return 0 if chosen else 1


if __name__ == "__main__":
    raise SystemExit(main())
