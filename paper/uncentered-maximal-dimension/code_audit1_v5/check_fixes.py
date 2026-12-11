"""Paper audit 1 of version 5: apply the required fixes R1-R5 of AUDIT_paper_1_v5.md to a copy of
main.tex in a fresh /tmp directory, check that each Old string occurs exactly once (also after the
previous fixes), build with four pdflatex passes, and check the log and the PDF text.
Usage: python3 check_fixes.py   (writes nothing in the repository)"""
import hashlib
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TEX = os.path.join(HERE, "..", "main.tex")

FIXES = [
    ("R1",
     r"to $1<p<p_F(\lambda)$, and the range of $\lambda$ in (a) does not depend on $n$;",
     r"to $1<p<p_F(\lambda)$ \auditonly, and the range of $\lambda$ in (a) does not depend on $n$;"),
    ("R2",
     r"and rated all results valid. It checked the statement and the proof of \cite[Theorem~1]{IJN}",
     r"and rated Lemma~\ref{lem:oned} valid with a fix of its equality example and all other results valid. "
     r"It checked the statement and the proof of \cite[Theorem~1]{IJN}"),
    ("R3",
     r"against the bounds $\frac12$ of Proposition~\ref{prop:cubeout} and $1+2\lambda$ of Corollary~\ref{cor:out}(a).",
     r"against the bounds $\frac12$ of Proposition~\ref{prop:cubeout} and $1+2\lambda$ of Corollary~\ref{cor:out}(a); "
     r"at $\lambda=0.99$ the Monte Carlo error of the ratio is about $0.03$, so the values below $\frac12$ are "
     r"consistent with Proposition~\ref{prop:cubeout}."),
    ("R4",
     r"so a proof must use all levels below $t$.",
     r"so a proof cannot rest on one lower level at a fixed ratio."),
    ("R5",
     r"The chain held in all cases within the Monte Carlo error, and the largest values",
     r"The chain held in all cases within the Monte Carlo error, without its last link for $\lambda=0.25$, "
     r"where Corollary~\ref{cor:out}(a) is the trivial bound $\Out_\lambda(U)\le|U|$ and is smaller than the "
     r"bound of Theorem~\ref{thm:out}; the largest values"),
]

ok = True
src = open(TEX).read()
print("main.tex md5", hashlib.md5(src.encode()).hexdigest())
txt = src
for label, old, new in FIXES:
    n0, n1 = src.count(old), txt.count(old)
    line = src[:src.find(old)].count("\n") + 1 if n0 else None
    print("%s: occurrences in main.tex %d, before applying %d, line %s" % (label, n0, n1, line))
    ok &= (n0 == 1 and n1 == 1)
    txt = txt.replace(old, new)

work = tempfile.mkdtemp(prefix="audit1_v5_fixes_")
with open(os.path.join(work, "main.tex"), "w") as fh:
    fh.write(txt)
env = dict(os.environ, SOURCE_DATE_EPOCH="1796791200", FORCE_SOURCE_DATE="1")
for i in range(4):
    r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                       cwd=work, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("pass %d exit %d" % (i + 1, r.returncode))
    ok &= r.returncode == 0
log = open(os.path.join(work, "main.log"), errors="replace").read()
counts = {
    "errors": len(re.findall(r"^!", log, re.M)),
    "warnings": len(re.findall(r"Warning", log)),
    "undefined": len(re.findall(r"undefined", log, re.I)),
    "overfull": log.count("Overfull"),
    "underfull": log.count("Underfull"),
}
print("final log:", counts)
ok &= all(v == 0 for v in counts.values())
info = subprocess.run(["pdfinfo", os.path.join(work, "main.pdf")], capture_output=True, text=True).stdout
pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
print("pages", pages)
subprocess.run(["pdftotext", "main.pdf", "main.txt"], cwd=work)
ptxt = open(os.path.join(work, "main.txt")).read()
flat = re.sub(r"\s+", " ", ptxt.replace("-\n", ""))
print("'??' in PDF text:", "??" in ptxt)
ok &= "??" not in ptxt
for phrase in ("rated Lemma 8.4 valid with a fix of its equality example",
               "consistent with Proposition 8.8",
               "cannot rest on one lower level at a fixed ratio",
               "without its last link for"):
    found = phrase in flat
    print("PDF contains %r: %s" % (phrase, found))
    ok &= found
orig = subprocess.run(["pdftotext", os.path.join(HERE, "..", "main.pdf"), "-"], capture_output=True, text=True).stdout
d0, d1 = orig.count("\u2020"), ptxt.count("\u2020")
print("daggers in PDF text: original %d, fixed %d" % (d0, d1))
ok &= d1 == d0 + 1
print("workdir", work)
print("ALL OK" if ok else "SOME CHECK FAILED")
sys.exit(0 if ok else 1)
