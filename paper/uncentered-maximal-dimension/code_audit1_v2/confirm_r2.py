"""Confirmation round (version 2, revision 2) of paper audit 1.

Arguments: the revision-1 main.tex (commit aee23b5f), the output path.
The revision-2 main.tex and main.pdf are read from the paper folder (one level up), the second-pass reports from
targets/uncentered-maximal-dimension.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.normpath(os.path.join(HERE, ".."))
RECORD = os.path.normpath(os.path.join(PAPER, "..", "..", "targets", "uncentered-maximal-dimension"))
EXPECTED = {"main.tex": "512dbe8c52cf0969084da84646d5708d", "main.pdf": "c9ec21589c64c185f46244be63cfee68"}

CHANGES = [
    ("1 (l.418, audit 1 R1)",
     r"and with rational corners in exact arithmetic (hostile audit, and the blind reconstruction for inside squares).",
     r"and with rational corners in exact arithmetic (hostile audit and blind reconstruction)."),
    ("2 (l.418, audit 2 R1)",
     r"approached by squares that shrink to a point of $\partial V_*$ \newinpaper;",
     r"approached by squares that shrink to a point of $\partial V_*$ \blindonly;"),
    ("3 (l.425, audit 2 O1)",
     r"(d) Let $C<1+1.454\cdot10^{-5}$. If $n=2$",
     r"(d) Let $1\le C<1+1.454\cdot10^{-5}$. If $n=2$"),
    ("4 (l.425, audit 1 O1)",
     r"Apply Lemma~\ref{lem:lsa}(b) to $w=f$, respectively $w=F$, with $\eps$ so small that $\int f/|(V_*)_\eps|>C$, "
     r"respectively $\int F/|S_\eps|>C$; the function $g=w*\varphi_\eps$ has the required property.",
     r"Apply Lemma~\ref{lem:lsa}(b) with $f$, respectively $F$, in place of $w$, and with $\eps$ so small that "
     r"$\int f/|(V_*)_\eps|>C$, respectively $\int F/|S_\eps|>C$; the function $g=f*\varphi_\eps$, respectively "
     r"$g=F*\varphi_\eps$, has the required property."),
]

LEGEND = (r"Statements marked \auditonly{} were checked by the hostile audit of the relevant pass only, statements marked "
          r"\blindonly{} by its blind reconstruction only, and statements marked \newinpaper{} are new in this write-up; "
          r"unmarked statements were established by both the hostile audit and the blind reconstruction.")

BLIND_QUOTES = [
    (87, 88, "The supremum 0 is approached only by squares shrinking to a point."),
    (184, 185, "For both stored certificates the overall supremum over admissible squares is 0 and is not attained by any "
               "nondegenerate square"),
]


def md5(path):
    with open(path, "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()


def main():
    r1_path, out_path = sys.argv[1], sys.argv[2]
    out = []
    ok = True
    for name, want in EXPECTED.items():
        got = md5(os.path.join(PAPER, name))
        out.append(f"md5 {name}: {got} (expected {want}): {'match' if got == want else 'MISMATCH'}")
        ok &= got == want
    with open(r1_path) as fh:
        r1 = fh.read()
    with open(os.path.join(PAPER, "main.tex")) as fh:
        r2 = fh.read()
    out.append(f"revision-1 source md5: {hashlib.md5(r1.encode()).hexdigest()}")
    a, b = r1.split("\n"), r2.split("\n")
    ok &= len(a) == len(b)
    out.append(f"changed lines (revision 1 -> revision 2): {[k + 1 for k in range(len(a)) if a[k] != b[k]]}")
    t = r1
    for label, old, new in CHANGES:
        counts = (r1.count(old), r2.count(old), r1.count(new), r2.count(new))
        good = counts == (1, 0, 0, 1)
        ok &= good
        out.append(f"change {label}: old in r1/r2 {counts[0]}/{counts[1]}, new in r1/r2 {counts[2]}/{counts[3]}: "
                   f"{'OK' if good else 'BAD'}")
        t = t.replace(old, new)
    same = t == r2
    ok &= same
    out.append(f"revision 1 with exactly these four replacements equals revision 2: {same}")
    for macro in ("newinpaper", "blindonly", "auditonly"):
        out.append(f"\\{macro}: {r1.count(chr(92) + macro)} in revision 1, {r2.count(chr(92) + macro)} in revision 2")
    ok &= r2.count(LEGEND) == 1
    out.append(f"legend (line 204) present once: {r2.count(LEGEND) == 1}")
    with open(os.path.join(RECORD, "blind_reconstruction_B.md")) as fh:
        blind = fh.read().split("\n")
    for lo, hi, quote in BLIND_QUOTES:
        text = " ".join(s.strip() for s in blind[lo - 1:hi])
        found = quote in text
        ok &= found
        out.append(f"blind reconstruction, lines {lo}-{hi}, contains \"{quote}\": {found}")
    with open(os.path.join(RECORD, "audit_hostile_B.md")) as fh:
        hostile = fh.read().lower()
    absent = "supremum" not in hostile and "shrink" not in hostile
    ok &= absent
    out.append(f"hostile audit mentions neither 'supremum' nor 'shrink': {absent}")
    out.append(f"ALL CHECKS: {'PASS' if ok else 'FAIL'}")
    with open(out_path, "w") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
