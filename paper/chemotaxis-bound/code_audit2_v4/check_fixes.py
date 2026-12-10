"""Paper audit 2, version 4: check that every Old string of the required fixes occurs exactly once in
main.tex, apply all fixes to a copy in a fresh /tmp directory, and build it with four pdflatex passes.

Usage: python3 check_fixes.py [path/to/main.tex]
"""
import hashlib
import os
import re
import subprocess
import sys
import tempfile

FIXES = [
    ("R1a",
     r"For general data we prove $\|\rho(t)\|_\infty\le C\gamma^{3/4}\|\rho_0\|_1$ for $t\ge2$,",
     r"For $\gamma\ge100$ we prove $\|\rho(t)\|_\infty\le C\gamma^{3/4}\|\rho_0\|_1$ for general data and $t\ge2$,"),
    ("R1b",
     r"for data supported in a disk of radius $\varrho$, using",
     r"for data supported in $\{|x|\le\varrho\}$, using"),
    ("R2",
     r"For $s=0$ the inequality fails, since $\vartheta(\cA_0)=\vartheta(0)=\infty$, and with the convention"
     r" $0\cdot\infty=0$ it fails at $t=s=0$ for $f=\one_{\{x\}}$.",
     r"For $s=0$ the right side contains the factor $\vartheta(\cA_0)=\vartheta(0)=\infty$; with the convention"
     r" $0\cdot\infty=0$ the inequality still holds for $t>0$, but it fails at $t=s=0$ for $f=\one_{\{x\}}$."),
    ("R3",
     r"by a simulation of the radial process (Remark~\ref{rem:Lconst}), and repeated the literature search.",
     r"by a simulation of the radial process (neither simulation is reproduced here), and repeated the literature search."),
    ("R4",
     r"The exponent $\frac34$ is an artifact of the decoupling, which multiplies",
     r"The exponent $\frac34$ comes from the decoupling, which multiplies"),
    ("R5",
     r"which did not contain Sections~\ref{sec:kernel} and~\ref{sec:global}, then passed",
     r"which did not contain Sections~\ref{sec:kernel}, \ref{sec:global} and~\ref{sec:nonradial}, then passed"),
]


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "main.tex")
    text = open(src, encoding="utf-8").read()
    print("main.tex md5", hashlib.md5(text.encode("utf-8")).hexdigest())
    ok = True
    for name, old, new in FIXES:
        n_old = text.count(old)
        n_new = text.count(new)
        print(f"{name}: Old occurs {n_old} time(s); New occurs {n_new} time(s) before patching")
        ok &= (n_old == 1)
    if not ok:
        print("FAIL: some Old string does not occur exactly once")
        sys.exit(1)
    patched = text
    for name, old, new in FIXES:
        patched = patched.replace(old, new, 1)
    for name, old, new in FIXES:
        assert patched.count(new) >= 1, name
    d = tempfile.mkdtemp(prefix="chemo_a2v4_fixed_")
    open(os.path.join(d, "main.tex"), "w", encoding="utf-8").write(patched)
    print("patched copy:", d, "md5", hashlib.md5(patched.encode("utf-8")).hexdigest())
    for i in range(1, 5):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                           cwd=d, capture_output=True, text=True)
        print(f"pass {i}: exit {r.returncode}")
    log = open(os.path.join(d, "main.log"), encoding="latin-1").read()
    errors = len(re.findall(r"^!", log, flags=re.M))
    warnings = len(re.findall(r"(LaTeX|Package \S+|Class \S+|pdfTeX|Font) [Ww]arning", log))
    boxes = len(re.findall(r"^(Overfull|Underfull)", log, flags=re.M))
    undef = len(re.findall(r"undefined", log))
    pages = re.search(r"Output written on main\.pdf \((\d+) pages", log)
    txt = subprocess.run(["pdftotext", os.path.join(d, "main.pdf"), "-"], capture_output=True, text=True).stdout
    print(f"errors {errors}, warnings {warnings}, over/underfull boxes {boxes}, 'undefined' {undef}, "
          f"'??' in text {txt.count('??')}, pages {pages.group(1) if pages else '?'}")


if __name__ == "__main__":
    main()
