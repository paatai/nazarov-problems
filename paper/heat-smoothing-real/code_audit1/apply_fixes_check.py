"""Paper audit 1: check that every required fix of AUDIT_paper_1.md has an old text occurring exactly once in
main.tex, apply all fixes to a scratch copy under /tmp, and build the copy (4 pdflatex passes).
main.tex itself is only read.
Run:  python3 apply_fixes_check.py /workspace/paper/heat-smoothing-real/main.tex > apply_fixes_check.txt
"""
import os, re, sys, shutil, subprocess, hashlib

SRC = sys.argv[1] if len(sys.argv) > 1 else "/workspace/paper/heat-smoothing-real/main.tex"
OUT = "/tmp/audit1-fixcheck"

FIXES = [
    ("R1a", r"Heilman, Mossel and Oleszkiewicz \cite[Theorem~1.1]{HMO17} settled $d=1$",
            r"Heilman, Mossel and Oleszkiewicz \cite[Theorem~1.2]{HMO17} settled $d=1$"),
    ("R1b", r"Trans. Amer. Math. Soc. \textbf{369} (2017); arXiv:1406.7855.",
            r"Trans. Amer. Math. Soc. \textbf{369} (2017), no.~7, 4843--4863; arXiv:1406.7855. (Numbering of the arXiv version.)"),
    ("R2a", r"Eskenazis and Ivanisvili \cite{EI20} proved, for $p\notin(\frac32,2)\cup(2,3)$ and complex $f\in\cT^n_d$, the bound with constant one",
            r"Eskenazis and Ivanisvili \cite[Theorem~11]{EI20} proved, for complex $f\in\cT^n_d$, the bound with constant one"),
    ("R2b", r"and Ivanisvili and Nazarov extended it to all $p>1$ \cite[Corollary~1.1]{IN22}.",
            r"where for $p\in(\frac32,2)\cup(2,3)$ the proof uses the complex hypercontractivity theorem of Ivanisvili and Nazarov \cite{IN22} (the first arXiv version of \cite{EI20} excluded these $p$)."),
    ("R3", r"The proof above avoids complex functions in $V$ and gives better constants.",
           r"The proof above avoids complex functions in $V$; it gives the smaller constant $2<e\le C_p'$ and, unless $1.94<p<2.06$, the larger rate ($\kappa_6=0.173$ against $\kappa_6'=0.129$)."),
    ("R4a", r"the Hamming weights between the $5\%$ and $50\%$ quantiles of the $L^6$ mass of $F_0$ (the other half of the mass sits near the mirror images $n-|x|$)",
            r"the Hamming weights between the $5\%$ and $95\%$ quantiles of the $L^6$ mass $\binom nj F_0(j)^6$ restricted to $j<n/2$ (the weights $j<n/2$ carry between $0.493$ and $0.502$ of the mass, and the rest sits near the mirror images $n-j$)"),
    ("R4b", r"& $5$--$12$\\", r"& $5$--$10$\\"),
    ("R4c", r"& $14$--$17$\\", r"& $13$--$21$\\"),
    ("R4d", r"& $33$--$37$\\", r"& $32$--$42$\\"),
    ("R4e", r"& $73$--$93$\\", r"& $71$--$84$\\"),
    ("R4f", r"& $154$--$162$\\", r"& $152$--$169$\\"),
    ("R4g", r"& $53$--$69$\\", r"& $52$--$62$\\"),
    ("R4h", r"& $156$--$162$\\", r"& $154$--$169$\\"),
]

tex = open(SRC, encoding="utf-8").read()
print("source md5", hashlib.md5(tex.encode()).hexdigest())
ok = True
for name, old, new in FIXES:
    c = tex.count(old)
    print(f"{name}: occurrences of old text = {c}")
    ok &= c == 1
for name, old, new in FIXES:
    tex = tex.replace(old, new, 1)
for name, old, new in FIXES:
    print(f"{name}: occurrences of new text after applying = {tex.count(new)}")
print("all old texts unique:", ok)

shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(OUT)
open(os.path.join(OUT, "main.tex"), "w", encoding="utf-8").write(tex)
for i in range(4):
    r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=OUT,
                       capture_output=True, text=True)
    if r.returncode:
        print("pdflatex failed on pass", i + 1)
        print(r.stdout[-2000:])
        sys.exit(1)
log = open(os.path.join(OUT, "main.log"), encoding="latin-1").read()
print("LaTeX warnings:", len(re.findall(r"LaTeX Warning", log)))
print("undefined references/citations:", len(re.findall(r"undefined", log)))
info = subprocess.run(["pdfinfo", os.path.join(OUT, "main.pdf")], capture_output=True, text=True).stdout
print("\n".join(l for l in info.splitlines() if l.split(":")[0] in ("Author", "Pages", "Title")))
