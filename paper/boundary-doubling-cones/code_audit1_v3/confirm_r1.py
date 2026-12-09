"""Confirmation round (v3 revision 1): required fixes R1-R6 present, clean build in /tmp, formalities."""
import hashlib, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.dirname(HERE)
BUILD = "/tmp/audit1_v3r1_confirm"

def md5(p):
    return hashlib.md5(open(p, "rb").read()).hexdigest()

src = open(os.path.join(PAPER, "main.tex")).read()
print("main.tex md5", md5(os.path.join(PAPER, "main.tex")))
print("main.pdf md5", md5(os.path.join(PAPER, "main.pdf")))

CHECKS = [
    ("R1", "which replaces an incomplete argument of the original write-up",
     "was proved in the original write-up by a compactness argument on a torus and confirmed by both checks"),
    ("R2", "the script checks that every triangle is positively oriented, that the outer nodes sorted by angle",
     "in double precision it checks that the outer nodes sorted by angle have positive consecutive cross products, "
     "so that $P_I$ is star-shaped with respect to $0$ (these cross products exceed $10^{-2}$, far above the rounding error)"),
    ("R3", r"and neither Corollary~\ref{cor:iterE} nor Section~\ref{sec:spiralvertex} applies",
     r"the Euler defect in these coordinates is $\beta\phi(|y'|)|y'|\psi'(\cdot)-|y'|^2\phi'(|y'|)\psi(\cdot)$, which for "
     r"$\beta\ne0$, nonconstant $\psi$ and, say, $\phi(r)=1/\log\log(1/r)$ is small but not Dini small; so "
     r"Corollary~\ref{cor:iterE} does not apply in these coordinates, and Section~\ref{sec:spiralvertex} does not apply "
     r"since the domain is not spiral-invariant."),
    ("R4", r"\cite[Ch.~IX]{GGK}", r"\cite[Chs.~IX and~XI]{GGK}"),
    ("R5", r"gives $\|\Rea(e^{\mu t}\varphi)\|^2=\frac12e^{2at}",
     "gives\n\\[\n\\|\\Rea(e^{\\mu t}\\varphi)\\|^2=\\tfrac12e^{2at}\\|\\varphi\\|^2+\\tfrac12\\Rea(e^{2\\mu t}c).\n\\]\nIntegrating,"),
    ("R6", "as in Keldysh's completeness theorem (see \\cite{Ma})",
     "as in Keldysh's completeness theorem \\cite{Ke} (see also \\cite{Ma})"),
]
ok = True
for name, old, new in CHECKS:
    o, n = src.count(old), src.count(new)
    print(f"{name}: old text occurrences {o}, new text occurrences {n}")
    ok &= (o == 0 and n == 1)

shutil.rmtree(BUILD, ignore_errors=True)
os.makedirs(BUILD)
shutil.copy(os.path.join(PAPER, "main.tex"), BUILD)
for i in range(4):
    r = subprocess.run(["timeout", "600", "nice", "-n", "10", "pdflatex", "-interaction=nonstopmode", "main.tex"],
                       cwd=BUILD, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f"pass {i+1} exit {r.returncode}")
    ok &= r.returncode == 0
log = open(os.path.join(BUILD, "main.log"), errors="replace").read()
for pat in [r"^! ", r"undefined", r"Overfull", r"Underfull", r"LaTeX Warning", r"Rerun to get"]:
    print(f"log /{pat}/: {len(re.findall(pat, log, re.M))}")
ok &= not re.search(r"^! |undefined|Overfull|LaTeX Warning|Rerun to get", log, re.M)
pages = re.search(r"Output written on main\.pdf \((\d+) pages", log).group(1)
print("pages", pages)
info = subprocess.run(["pdfinfo", os.path.join(BUILD, "main.pdf")], capture_output=True, text=True).stdout
author = re.search(r"^Author:\s*(.*)$", info, re.M).group(1)
print("pdfinfo Author:", author)
ok &= author == "Curated by Paata Ivanisvili" and pages == "36"

keys = re.findall(r"\\bibitem\[[^\]]*\]\{([^}]+)\}", src)
cited = {k.strip() for m in re.finditer(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", src) for k in m.group(1).split(",")}
print(f"bibitems {len(keys)}; uncited {[k for k in keys if k not in cited]}; missing {sorted(cited - set(keys))}")
ok &= set(keys) == cited
fl = {
    "author line": src.count(r"\author{\NoCaseChange{Curated by Paata Ivanisvili}}"),
    "pdfauthor": src.count("pdfauthor={Curated by Paata Ivanisvili}"),
    "acknowledgment": src.count("This work was done with Grok Bot and Cursor agents."),
}
print("formalities", fl)
ok &= all(v == 1 for v in fl.values())

subprocess.run(["pdftotext", "-layout", "main.pdf", "fresh.txt"], cwd=BUILD)
subprocess.run(["pdftotext", "-layout", os.path.join(PAPER, "main.pdf"), "repo.txt"], cwd=BUILD)
fresh = open(os.path.join(BUILD, "fresh.txt")).read()
same = fresh == open(os.path.join(BUILD, "repo.txt")).read()
print("working-tree main.pdf text equals fresh build:", same)
ok &= same
company = re.compile(r"openai|anthropic|\bxai\b|x\.ai|deepmind|google|microsoft|nvidia|claude|chatgpt|gemini", re.I)
hits = company.findall(fresh) + company.findall(src)
print("company/product-name hits (PDF text and source):", hits)
ok &= not hits
print("ALL CHECKS PASS" if ok else "SOME CHECK FAILED")
sys.exit(0 if ok else 1)
