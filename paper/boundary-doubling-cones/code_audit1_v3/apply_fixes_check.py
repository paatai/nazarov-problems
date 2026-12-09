"""Paper audit 1 (v3): check that every required fix of AUDIT_paper_1_v3.md has an old text occurring exactly once in
main.tex, apply all of them to a scratch copy under /tmp (main.tex in the repository is not touched), and rebuild the
scratch copy with four pdflatex passes, reporting errors, undefined references and box warnings.
Run: nice -n 10 python3 -B apply_fixes_check.py > apply_fixes_check.txt
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "main.tex")
WORK = "/tmp/audit1_v3_fixes"

FIXES = [
    ("R1 (Section 1.6)",
     r"the proof of Lemma~\ref{lem:trig}, which replaces an incomplete argument of the original write-up,",
     r"the proof of Lemma~\ref{lem:trig}, which replaces the compactness argument of the original write-up"
     r" (confirmed by the adversarial audit) by an explicit lower bound,"),
    ("R2 (proof of Corollary 10.23(a))",
     r"In exact rational arithmetic on the floating-point coordinates, the script checks that every triangle is"
     r" positively oriented, that the outer nodes sorted by angle have positive consecutive cross products, so that"
     r" $P_I$ is star-shaped with respect to $0$, and that the oriented edges of the triangles, after cancelling each"
     r" edge against an oppositely oriented copy, are exactly the $144$ edges of $\partial P_I$.",
     r"In exact rational arithmetic on the floating-point coordinates, the script checks that every triangle is"
     r" positively oriented and that the oriented edges of the triangles, after cancelling each edge against an"
     r" oppositely oriented copy, are exactly the $144$ edges of $\partial P_I$; in double precision it checks that"
     r" the outer nodes sorted by angle have positive consecutive cross products, so that $P_I$ is star-shaped with"
     r" respect to $0$ (these cross products exceed $10^{-2}$, far above the rounding error)."),
    ("R3 (Remark 11.1)",
     r"the Euler defect $\beta\phi(|y'|)|y'|\psi'(\cdot)$ is small but not Dini small, and neither"
     r" Corollary~\ref{cor:iterE} nor Section~\ref{sec:spiralvertex} applies.",
     r"the Euler defect in these coordinates is $\beta\phi(|y'|)|y'|\psi'(\cdot)-|y'|^2\phi'(|y'|)\psi(\cdot)$,"
     r" which for $\beta\ne0$, nonconstant $\psi$ and, say, $\phi(r)=1/\log\log(1/r)$ is small but not Dini small;"
     r" so Corollary~\ref{cor:iterE} does not apply in these coordinates, and Section~\ref{sec:spiralvertex} does"
     r" not apply since the domain is not spiral-invariant."),
    ("R4 (Section 10.4, classical facts (1))",
     r"\cite[Ch.~9]{Si}, \cite[Ch.~IX]{GGK}",
     r"\cite[Ch.~9]{Si}, \cite[Chs.~IX and~XI]{GGK}"),
    ("R5 (proof of Proposition P; overfull hbox)",
     r"gives $\|\Rea(e^{\mu t}\varphi)\|^2=\frac12e^{2at}\|\varphi\|^2+\frac12\Rea(e^{2\mu t}c)$. Integrating,",
     "gives\n\\[\n\\|\\Rea(e^{\\mu t}\\varphi)\\|^2=\\tfrac12e^{2at}\\|\\varphi\\|^2+\\tfrac12\\Rea(e^{2\\mu t}c).\n\\]\n"
     "Integrating,"),
    ("R6 (Section 1.4; uncited [Ke])",
     r"as in Keldysh's completeness theorem (see \cite{Ma})",
     r"as in Keldysh's completeness theorem \cite{Ke} (see also \cite{Ma})"),
]

src = open(SRC).read()
print("main.tex md5:", hashlib.md5(src.encode()).hexdigest())
ok = True
out = src
for name, old, new in FIXES:
    n = src.count(old)
    print(f"{name}: occurrences of old text in main.tex = {n}")
    ok &= (n == 1)
    out = out.replace(old, new)
if not ok:
    print("NOT ALL OLD TEXTS UNIQUE")
    sys.exit(1)

shutil.rmtree(WORK, ignore_errors=True)
os.makedirs(WORK)
open(os.path.join(WORK, "main.tex"), "w").write(out)
for i in range(1, 5):
    r = subprocess.run(["timeout", "600", "nice", "-n", "10", "pdflatex", "-interaction=nonstopmode", "main.tex"],
                       cwd=WORK, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    print(f"pass {i}: exit {r.returncode}")
log = open(os.path.join(WORK, "main.log"), errors="replace").read()
for pat in [r"^! ", r"undefined", r"Overfull", r"Underfull", r"LaTeX Warning", r"Citation .* undefined",
            r"Rerun to get"]:
    hits = [l for l in log.splitlines() if re.search(pat, l)]
    print(f"log lines matching {pat!r}: {len(hits)}" + ("".join("\n    " + h for h in hits[:5]) if hits else ""))
pages = re.search(r"Output written on main.pdf \((\d+) pages", log)
print("pages:", pages.group(1) if pages else "?")
print("main.tex in repository unchanged:", hashlib.md5(open(SRC).read().encode()).hexdigest() == hashlib.md5(src.encode()).hexdigest())
