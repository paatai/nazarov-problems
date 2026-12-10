#!/usr/bin/env python3
"""Required fixes of paper audit 1 (version 3), as (name, line, old, new).

  python3 fixes_v3.py check  MAIN_TEX          each Old occurs exactly once, on the stated line, and no New occurs yet
  python3 fixes_v3.py apply  MAIN_TEX OUT_TEX  writes the fixed file to OUT_TEX (never in place)
"""
import sys

FIXES = [
    ("F1", 773,
     "So there are no positive solutions near the cube, and",
     "So, to leading order, there are no positive solutions near the cube, and"),
    ("F2", 1283,
     "For this version, every script added below was rerun",
     "For version~2, every script added in that version was rerun"),
]


def check(text):
    lines = text.split("\n")
    ok = True
    for name, line, old, new in FIXES:
        n_old, n_new = text.count(old), text.count(new)
        on_line = old in lines[line - 1]
        good = n_old == 1 and n_new == 0 and on_line
        ok &= good
        print(f"{name}: Old occurs {n_old} time(s), on line {line}: {on_line}; New occurs {n_new} time(s) -- "
              f"{'OK' if good else 'PROBLEM'}")
    return ok


def apply(text):
    for name, line, old, new in FIXES:
        assert text.count(old) == 1, name
        text = text.replace(old, new)
    return text


if __name__ == "__main__":
    mode, src = sys.argv[1], sys.argv[2]
    text = open(src, encoding="utf-8").read()
    if mode == "check":
        sys.exit(0 if check(text) else 1)
    elif mode == "apply":
        if not check(text):
            sys.exit(1)
        out = sys.argv[3]
        assert out != src
        open(out, "w", encoding="utf-8").write(apply(text))
        print("written", out)
