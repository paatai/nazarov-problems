"""Are the required fixes of the two version-2 paper audits still present in version 3?

For every (Old, New) pair of code_audit1_v2/fixes_v2.py, code_audit1_v2/fixes_v2r1.py and
code_audit2_v2/check_fixes.py, count the occurrences of Old and New in the final version-2 text
and in the version-3 text.  A fix is preserved if New occurs in v2-final and still occurs in v3
(and Old does not reappear).  Pairs whose New is absent from v2-final were not applied verbatim
there (variants, merged edits) and are listed separately for a manual look.

Usage: python3 check_v2_fixes_preserved.py V2FINAL.tex V3.tex
Reads only; writes nothing.
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.join(HERE, "..")


def load(path):
    spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.FIXES


def expand(label, old, new):
    """A New given as a dict holds alternative variants (e.g. {"A": ..., "B": ...})."""
    if isinstance(new, dict):
        return [(label + "/" + k, old, v) for k, v in new.items() if v is not None]
    return [(label, old, new)]


def pairs():
    out = []
    for rel in ("code_audit1_v2/fixes_v2.py", "code_audit1_v2/fixes_v2r1.py"):
        for f in load(os.path.join(PAPER, rel)):
            out += expand(rel.split("/")[-1] + ":" + f[0], f[-2], f[-1])
    for f in load(os.path.join(PAPER, "code_audit2_v2/check_fixes.py")):
        out += expand("check_fixes.py:" + f[0], f[-2], f[-1])
    return out


def main():
    v2 = open(sys.argv[1], encoding="utf-8").read()
    v3 = open(sys.argv[2], encoding="utf-8").read()
    preserved, lost, unapplied = [], [], []
    for name, old, new in pairs():
        n2, n3 = v2.count(new), v3.count(new)
        # occurrences of Old outside occurrences of New (Old may be a substring of New)
        o2 = v2.replace(new, "\0").count(old)
        o3 = v3.replace(new, "\0").count(old)
        if n2 >= 1:
            (preserved if (n3 >= 1 and o3 == 0) else lost).append((name, n2, n3, o3))
        else:
            unapplied.append((name, "New v2/v3", n2, n3, "Old v2/v3", o2, o3))
    print("pairs:", len(preserved) + len(lost) + len(unapplied))
    print("preserved (New in v2-final and in v3, Old absent from v3):", len(preserved))
    for r in preserved:
        print("   ", r)
    print("LOST (New in v2-final but not in v3, or Old back in v3):", len(lost))
    for r in lost:
        print("   ", r)
    print("not verbatim in v2-final (variants / merged edits; checked by hand):", len(unapplied))
    for r in unapplied:
        print("   ", r)


if __name__ == "__main__":
    main()
