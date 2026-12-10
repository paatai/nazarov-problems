"""Paper auditor 1, confirmation of revision 1: apply my nine required replacements (from check_fixes.py) and the
other auditor's four replacements, as described by the coordinator, to main.tex of commit e449fbb2; compare the
result with the current main.tex; then build the current main.tex four times in /tmp and compare its text with the
working-tree main.pdf. Only reads the repository (git show is read-only)."""
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.normpath(os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
from check_fixes import FIXES  # noqa: E402

MINE = [f for f in FIXES if f[0].startswith("R")]
OTHER = [
    ("i",
     r"The verification passes checked this step for $0<\eps\le1$;",
     r"The hostile audit checked this step for this weight for $0<\eps\le1$, the range of the original write-up "
     r"(the blind reconstruction used its own weights, Remark~\ref{rem:blindex});"),
    ("ii",
     r"The zeros of the resulting $f$ sit at the centres $x_j$, with multiplicity $\lceil\theta_j\rceil$.",
     r"Since $|f|\le\mathrm{Const}\cdot e^{-\Om_1}$, the resulting $f$ vanishes at each centre $x_j$ with $j>n_0$ "
     r"to order at least $\lceil\theta_j\rceil$."),
    ("iii",
     r"lemma that would give the energy theorem is false.",
     r"lemma, proposed as a step towards the energy theorem, is false."),
    ("iv", r"1841--1849.", r"1866--1874."),
]


def main():
    old = subprocess.run(["git", "show", "e449fbb2:paper/bm-energy-real-variable/main.tex"], cwd=PAPER,
                         capture_output=True, text=True, check=True).stdout
    new = open(os.path.join(PAPER, "main.tex"), encoding="utf-8").read()
    t = old
    for fid, o, n in MINE + OTHER:
        c = t.count(o)
        print(f"  {fid}: Old occurs {c} time(s) before replacement; New occurs {new.count(n)} time(s) in the new main.tex")
        t = t.replace(o, n)
    print("old main.tex + 13 replacements == new main.tex:", t == new)
    if t != new:
        import difflib
        for line in difflib.unified_diff(t.splitlines(), new.splitlines(), lineterm="", n=0):
            print("   ", line[:300])

    work = tempfile.mkdtemp(prefix="bm-audit1-rev1-")
    open(os.path.join(work, "main.tex"), "w", encoding="utf-8").write(new)
    for k in range(4):
        r = subprocess.run(["nice", "-n", "10", "pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                           cwd=work, capture_output=True, text=True, timeout=300)
        print(f"  pdflatex pass {k + 1}: rc={r.returncode}")
    log = open(os.path.join(work, "main.log"), encoding="latin-1").read()
    errs = len(re.findall(r"^! ", log, re.M))
    warns = re.findall(r"^(?:LaTeX|Package \w+|pdfTeX) warning.*$", log, re.M | re.I)
    over = re.findall(r"^Overfull .*$", log, re.M)
    under = re.findall(r"^Underfull .*$", log, re.M)
    undef = re.findall(r"undefined", log, re.I)
    pages = re.findall(r"Output written on main.pdf \((\d+) pages, (\d+) bytes", log)
    print(f"build in {work}: errors={errs} warnings={len(warns)} overfull={len(over)} underfull={len(under)} "
          f"'undefined' in log={len(undef)} output={pages}")
    for w in warns + over:
        print("   ", w)
    built = subprocess.run(["pdftotext", "-layout", os.path.join(work, "main.pdf"), "-"], capture_output=True,
                           text=True).stdout
    stored = subprocess.run(["pdftotext", "-layout", os.path.join(PAPER, "main.pdf"), "-"], capture_output=True,
                            text=True).stdout
    print("'??' in built PDF text:", "??" in built)
    print("built PDF text == working-tree PDF text:", built == stored)
    info = subprocess.run(["pdfinfo", os.path.join(work, "main.pdf")], capture_output=True, text=True).stdout
    print("  " + "\n  ".join(l for l in info.splitlines() if l.split(":")[0] in ("Title", "Author", "Pages")))
    sp = subprocess.run(["pdfinfo", os.path.join(PAPER, "main.pdf")], capture_output=True, text=True).stdout
    print("  working-tree PDF " + " ".join(l for l in sp.splitlines() if l.startswith("Pages")))

    # proposed fix of replacement (iv): restore the [KK24] pages
    old_s, new_s = "1866--1874.", "1841--1849."
    print(f"proposed fix: Old {old_s!r} occurs {new.count(old_s)} time(s) in the new main.tex")
    fixed = new.replace(old_s, new_s)
    work2 = tempfile.mkdtemp(prefix="bm-audit1-rev1fix-")
    open(os.path.join(work2, "main.tex"), "w", encoding="utf-8").write(fixed)
    for k in range(4):
        subprocess.run(["nice", "-n", "10", "pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                       cwd=work2, capture_output=True, text=True, timeout=300)
    log2 = open(os.path.join(work2, "main.log"), encoding="latin-1").read()
    errs2 = len(re.findall(r"^! ", log2, re.M))
    warns2 = len(re.findall(r"^(?:LaTeX|Package \w+|pdfTeX) warning.*$", log2, re.M | re.I))
    over2 = len(re.findall(r"^Overfull", log2, re.M))
    under2 = len(re.findall(r"^Underfull", log2, re.M))
    undef2 = len(re.findall(r"undefined", log2, re.I))
    pages2 = re.findall(r"Output written on main.pdf \((\d+) pages, (\d+) bytes", log2)
    print(f"build with the fix in {work2}: errors={errs2} warnings={warns2} overfull={over2} underfull={under2} "
          f"'undefined' in log={undef2} output={pages2}")
    t2 = subprocess.run(["pdftotext", "-layout", os.path.join(work2, "main.pdf"), "-"], capture_output=True,
                        text=True).stdout
    import difflib
    d = [l for l in difflib.unified_diff(built.splitlines(), t2.splitlines(), lineterm="", n=0)
         if l[:1] in "+-" and not l.startswith(("+++", "---"))]
    print("text differences between the revision-1 build and the fixed build:")
    for l in d:
        print("   ", l.strip()[:200])


if __name__ == "__main__":
    main()
