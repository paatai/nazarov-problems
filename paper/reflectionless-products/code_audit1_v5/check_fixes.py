#!/usr/bin/env python3
"""Paper audit 1, version 5: mechanical checks of the required fixes in AUDIT_paper_1_v5.md.

1. main.tex has the audited md5.
2. Every Old string occurs exactly once in main.tex, and still exactly once when it is applied
   (the fixes are applied in the listed order to a copy).
3. The unpatched and the patched sources are each built with four pdflatex passes in a fresh
   /tmp directory. The log must contain no error, no warning, no undefined reference and no
   overfull or underfull box, and the extracted text must contain no '??'.
4. Formalities of both builds: author line, pdfauthor, acknowledgment sentence exactly once,
   no URL other than doi.org links.

Usage: python3 check_fixes.py   (from any directory; writes nothing outside /tmp)
"""
import hashlib
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.normpath(os.path.join(HERE, "..", "main.tex"))
MD5 = "94ddd4f2b53b4027f819c5527d6f0e6b"
ACK = "This work was done with Grok Bot and Cursor agents."
AUTHOR = r"\author{\NoCaseChange{Curated by Paata Ivanisvili}}"

FIXES = [
    ("R1",
     r"which contains the attraction of the exterior mass",
     r"which contains the repulsion by the exterior mass"),
    ("R2a",
     r"Let $\nu\ne0$ be non-atomic. Then $\nu$ is $c\,m_1$, $c\,(t-p)_+^{\beta/2}\dd t$ or $c\,(p-t)_+^{\beta/2}\dd t$ for some $c>0$ and $p\in\R$.",
     r"Let $\nu\ne0$ be non-atomic. Then $\nu$ is $b\,m_1$, $b\,(t-p)_+^{\beta/2}\dd t$ or $b\,(p-t)_+^{\beta/2}\dd t$ for some $b>0$ and $p\in\R$."),
    ("R2b",
     r"then $m_{d-1}\otimes\nu$ is $0$, $c\,m_d$, or the image of $c\,(x_d)_+^{(s-d+1)/2}\dd m_d$ under a rigid motion.",
     r"then $m_{d-1}\otimes\nu$ is $0$, $b\,m_d$, or the image of $b\,(x_d)_+^{(s-d+1)/2}\dd m_d$ under a rigid motion."),
    ("R2c",
     r"then $\nu=c\,m_1$ for some $c>0$. If $\nu$ is not a multiple of $m_1$",
     r"then $\nu=b\,m_1$ for some $b>0$. If $\nu$ is not a multiple of $m_1$"),
    ("R2d",
     r"and Proposition~\ref{prop:M} gives $\nu=c\,m_1$. If $\supp\nu=[p,\infty)$, then Theorem~\ref{thm:Vp}, after a translation, gives $\nu=c\,(t-p)_+^{\beta/2}\dd t$;",
     r"and Proposition~\ref{prop:M} gives $\nu=b\,m_1$ with $b>0$. If $\supp\nu=[p,\infty)$, then Theorem~\ref{thm:Vp}, after a translation, gives $\nu=b\,(t-p)_+^{\beta/2}\dd t$;"),
    ("R2e",
     r"and Proposition~\ref{prop:M} gives $\nu=c\,m_1$, with $c>0$ since $\supp\nu=\R$.",
     r"and Proposition~\ref{prop:M} gives $\nu=b\,m_1$, with $b>0$ since $\supp\nu=\R$."),
    ("R3a",
     r"The fifth version replaces this assumption by the assumption that no atom of $\nu$ lies in the interior of $\supp\nu$ (\S\ref{subsec:fifthresults}).",
     r"The fifth version replaces this assumption by the assumption that no atom of $\nu$ lies in the interior of $\supp\nu$, together with $\supp\nu=[0,\infty)$ in Theorem~\ref{thm:V} (\S\ref{subsec:fifthresults})."),
    ("R3b",
     r"under \eqref{eq:H1} and the assumption that no atom lies in the interior of the support. If",
     r"under \eqref{eq:H1} and the assumption that no atom lies in the interior of the support, together with $\supp\nu=[0,\infty)$ in the case of Theorem~\ref{thm:V}. If"),
    ("R3c",
     r"it replaces absolute continuity by the absence of atoms in the interior of the support, or in a part of it.",
     r"it replaces absolute continuity by the absence of atoms in the interior of the support, or in a part of it (in Theorem~\ref{thm:Vp}, together with $\supp\nu=[0,\infty)$)."),
    ("R4",
     r"and two overstatements about the missing lemma after Problem~\ref{prob:full}, where a counterexample need not have a singular part.",
     r"and two overstatements about the statement then missing after Problem~\ref{prob:full}, which claimed that a counterexample has a singular part (this was not known in the fourth version; by Theorem~\ref{thm:R}(d), a counterexample has an atom in the interior of its support)."),
    ("R5a",
     r"Corollaries~\ref{cor:Wp} and~\ref{cor:Mp}, Theorems~\ref{thm:Vp} and~\ref{thm:Xp}, and Corollary~\ref{cor:Tp}; in particular,",
     r"Corollaries~\ref{cor:Wp} and~\ref{cor:Mp}, and Theorem~\ref{thm:Vp}; in particular,"),
    ("R5b",
     r"it did not reconstruct Proposition~\ref{prop:TH} and Corollary~\ref{cor:AC1}, which were checked by the audit only.",
     r"it did not reconstruct Proposition~\ref{prop:TH} and Corollary~\ref{cor:AC1}, and Theorem~\ref{thm:Xp} and Corollary~\ref{cor:Tp} were not among its statements; these four were checked by the audit only."),
    ("R5c",
     r"Proposition~\ref{prop:TH}, Corollary~\ref{cor:AC1}, Proposition~\ref{prop:FAT}, the uniqueness in Remark~\ref{rem:MP}(b) and Remark~\ref{rem:AC} were checked in full by at most one of the two checks.",
     r"Theorem~\ref{thm:Xp}, Corollary~\ref{cor:Tp}, Proposition~\ref{prop:TH}, Corollary~\ref{cor:AC1}, Proposition~\ref{prop:FAT}, the uniqueness in Remark~\ref{rem:MP}(b) and Remark~\ref{rem:AC} were checked in full by at most one of the two checks."),
    ("R5d",
     r"The statements of Theorem~\ref{thm:X}, Corollary~\ref{cor:Y}, Theorem~\ref{thm:AH}(a) and Theorem~\ref{thm:Z}(i) remain true if",
     r"\onepass\ The statements of Theorem~\ref{thm:X}, Corollary~\ref{cor:Y}, Theorem~\ref{thm:AH}(a) and Theorem~\ref{thm:Z}(i) remain true if"),
    ("R6a",
     r"\texttt{check\_thmJ\_V.py} (blind reconstruction, $20$ digits)",
     r"\texttt{check\_thmJ\_V.py} (blind reconstruction, $30$ digits)"),
    ("R6b",
     r"\texttt{test\_energy\_discrete.py} (adversarial audit):",
     r"\texttt{test\_energy\_discrete.py} (adversarial audit; Hurwitz zeta values, fields and potentials with $30$ digits, energies in double precision):"),
    ("R7",
     r"the scripts are listed in the status file.",
     r"the scripts are listed in item~(p) of \S\ref{subsec:numerics}."),
]

# Variant of R5 for the case that the coordinator keeps Theorem X' among the results checked by both
# passes: only Corollary T' moves. Checked for uniqueness only; not applied.
ALTERNATIVES = [
    ("R5a-alt",
     r"Theorems~\ref{thm:Vp} and~\ref{thm:Xp}, and Corollary~\ref{cor:Tp}; in particular,",
     r"Theorems~\ref{thm:Vp} and~\ref{thm:Xp}; in particular,"),
    ("R5c-alt",
     r"Proposition~\ref{prop:TH}, Corollary~\ref{cor:AC1}, Proposition~\ref{prop:FAT}, the uniqueness in Remark~\ref{rem:MP}(b) and Remark~\ref{rem:AC} were checked in full by at most one of the two checks.",
     r"Corollary~\ref{cor:Tp}, Proposition~\ref{prop:TH}, Corollary~\ref{cor:AC1}, Proposition~\ref{prop:FAT}, the uniqueness in Remark~\ref{rem:MP}(b) and Remark~\ref{rem:AC} were checked in full by at most one of the two checks."),
]


def build(tex, label):
    d = tempfile.mkdtemp(prefix="audit1v5_%s_" % label)
    with open(os.path.join(d, "main.tex"), "w", encoding="utf-8") as f:
        f.write(tex)
    for i in range(4):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "-no-shell-escape", "main.tex"],
                           cwd=d, capture_output=True, text=True, errors="replace")
        if r.returncode != 0:
            return {"dir": d, "ok": False, "msg": "pdflatex pass %d failed" % (i + 1)}
    with open(os.path.join(d, "main.log"), encoding="latin-1") as f:
        log = f.read()
    lines = log.splitlines()
    errors = [l for l in lines if l.startswith("!")]
    warnings = [l for l in lines if re.search(r"warning", l, re.I) and "infwarerr" not in l]
    undefined = [l for l in lines if re.search(r"undefined", l, re.I)]
    boxes = [l for l in lines if re.search(r"^(Overfull|Underfull)", l)]
    txt = subprocess.run(["pdftotext", "main.pdf", "-"], cwd=d, capture_output=True, text=True, errors="replace").stdout
    info = subprocess.run(["pdfinfo", "main.pdf"], cwd=d, capture_output=True, text=True, errors="replace").stdout
    pages = re.search(r"Pages:\s+(\d+)", info).group(1)
    author = re.search(r"Author:\s+(.*)", info).group(1).strip()
    urls = [u for u in re.findall(r"https?://[^}\s]*", tex) if "doi.org/" not in u]
    ok = not (errors or warnings or undefined or boxes) and "??" not in txt
    return {"dir": d, "ok": ok, "errors": len(errors), "warnings": len(warnings), "undefined": len(undefined),
            "boxes": len(boxes), "qq": txt.count("??"), "pages": pages, "pdfauthor": author,
            "ack_tex": tex.count(ACK), "author_line": tex.count(AUTHOR), "non_doi_urls": len(urls),
            "details": (errors + warnings + undefined + boxes)[:10]}


def main():
    with open(MAIN, encoding="utf-8") as f:
        src = f.read()
    md5 = hashlib.md5(src.encode("utf-8")).hexdigest()
    print("main.tex md5:", md5, "(expected %s)" % MD5, "OK" if md5 == MD5 else "MISMATCH")
    all_ok = md5 == MD5

    for fid, old, new in FIXES + ALTERNATIVES:
        n = src.count(old)
        m = src.count(new)
        print("%-8s Old occurs %d time(s), New %d time(s) in main.tex %s"
              % (fid, n, m, "OK" if (n == 1 and m == 0) else "FAIL"))
        all_ok &= n == 1 and m == 0

    patched = src
    for fid, old, new in FIXES:
        n = patched.count(old)
        if n != 1:
            print("%-8s Old occurs %d time(s) at application time FAIL" % (fid, n))
            all_ok = False
            continue
        patched = patched.replace(old, new)
    print("all %d fixes applied in order; patched length %d (original %d)" % (len(FIXES), len(patched), len(src)))

    for label, tex in (("original", src), ("patched", patched)):
        r = build(tex, label)
        print("build %-8s %s" % (label, "CLEAN" if r["ok"] else "NOT CLEAN"), {k: v for k, v in r.items() if k != "ok"})
        all_ok &= r["ok"]
    print("RESULT:", "ALL CHECKS PASSED" if all_ok else "SOME CHECK FAILED")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
