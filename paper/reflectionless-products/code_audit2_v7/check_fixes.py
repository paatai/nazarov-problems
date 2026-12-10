"""Paper audit 2, version 7: mechanical checks of the proposed replacements, and of the stored outputs of item (r).

1. Every Old string of AUDIT_paper_2_v7.md occurs exactly once in main.tex, and every New string occurs zero times.
2. Copies of main.tex with the required fixes only, with all replacements, and with R2 and the one-edit alternative to R1
   (line 481, replacing R1(a) and R1(b)) are built with four pdflatex passes in fresh
   temporary directories (SOURCE_DATE_EPOCH=1796791200, FORCE_SOURCE_DATE=1, as in STATUS.md); the logs are checked for
   errors, warnings, undefined references and over/underfull boxes, and pdftotext for '??'.
3. Item (r): the two short scripts check_windows.py and check_prop78.py are rerun unchanged in a fresh temporary directory
   and compared byte for byte with the stored outputs; the numbers quoted in Remark 14.28 and item (r) are read off the
   stored outputs (window_defect.py, about ten minutes, is not rerun). No new numerical computation.

Run from any directory: python3 check_fixes.py  (about 15 s; output in check_fixes_output.txt next to this file).
"""
import hashlib
import os
import re
import shutil
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.join(HERE, "..")
TEX = os.path.join(PAPER, "main.tex")
CODE = os.path.join(PAPER, "code")
EXPECTED_MD5 = "041ab09f85a27e5f0003c655647b28a2"

REQUIRED = [
    ("R1(a) (line 494)",
     r"Let $\nu$ be $k$-reflectionless and not a single atom. There is a unique $c\in\R$ such that",
     r"Let $\nu\ne0$ be $k$-reflectionless and not a single atom. There is a unique $c\in\R$ such that"),
    ("R1(b) (line 545)",
     r"\onepass\ If $\nu([-R,R])=o(R^{\beta/2})$, then $\nu$ is a single atom (Proposition~\ref{prop:slowgrowth});",
     r"\onepass\ If $\nu\ne0$ and $\nu([-R,R])=o(R^{\beta/2})$, then $\nu$ is a single atom "
     r"(Proposition~\ref{prop:slowgrowth});"),
    ("R2(a) (line 501)",
     r"its blind reconstruction proved the identity in its own form, for intervals whose endpoints have finite upper "
     r"density or are screened by a gap (Remark~\ref{rem:blindroutes}).",
     r"its blind reconstruction proved the identity in its own form, for intervals whose endpoints have finite upper "
     r"density or are screened by a gap (Remark~\ref{rem:blindroutes}). \onepass\ In the generality stated here, "
     r"Proposition~\ref{prop:WI} was checked by the audit only."),
    ("R2(b) (line 582)",
     r"along the way it proved Theorem~\ref{thm:Ts}(i),(ii), the window identity in its own form, and all conclusions "
     r"of Corollary~\ref{cor:ACs}.",
     r"along the way it proved Theorem~\ref{thm:Ts}(i),(ii), the window identity in its own form, for intervals whose "
     r"endpoints have finite upper density or are screened by a gap, and all conclusions of Corollary~\ref{cor:ACs}."),
    ("R2(c) (line 582)",
     r"So Proposition~\ref{prop:WI}, Theorems~\ref{thm:IPs} and~\ref{thm:Ts}, Corollaries~\ref{cor:ACs} "
     r"and~\ref{cor:Ms}, the first statement of Corollary~\ref{cor:Vs} and Proposition~\ref{prop:FE} were confirmed "
     r"by both checks",
     r"So Proposition~\ref{prop:WI} for these intervals, Theorems~\ref{thm:IPs} and~\ref{thm:Ts}, "
     r"Corollaries~\ref{cor:ACs} and~\ref{cor:Ms}, the first statement of Corollary~\ref{cor:Vs} and "
     r"Proposition~\ref{prop:FE} were confirmed by both checks"),
    ("R2(d) (line 582)",
     r"the reconstruction proved these three statements without them, so they carry no marker.",
     r"the reconstruction proved Corollary~\ref{cor:ACs}, Proposition~\ref{prop:FE} and Proposition~\ref{prop:WI} "
     r"for these intervals without them, so they carry no marker; in its stated generality, "
     r"Proposition~\ref{prop:WI} was checked by the audit only (\S\ref{subsec:seventhresults})."),
]
OPTIONAL = [
    ("O1 (line 508)",
     r"Let $\nu$ not be a single atom, let $c$ be as in Proposition~\ref{prop:WI},",
     r"Let $\nu$ be neither $0$ nor a single atom, let $c$ be as in Proposition~\ref{prop:WI},"),
    ("O2 (line 2787)",
     r"\onepass\ The blind reconstruction of the seventh pass proved Proposition~\ref{prop:WI}, "
     r"Theorems~\ref{thm:IPs} and~\ref{thm:Ts},",
     r"\onepass\ The blind reconstruction of the seventh pass proved Proposition~\ref{prop:WI} for the intervals "
     r"described in (b), Theorems~\ref{thm:IPs} and~\ref{thm:Ts},"),
    ("O3 (line 315)",
     r"The hypothesis \eqref{eq:H1} is a genuine restriction.",
     r"The hypothesis \eqref{eq:H1} is a genuine restriction on the measures to which the proof applies; whether it "
     r"excludes any $k$-reflectionless measure is open (\S\ref{subsec:problems})."),
    ("O4 (line 2721)",
     r"\onepass\ Let $\supp\nu=[0,\infty)\setminus(G_1\cup\dots\cup G_n)$, where",
     r"\onepass\ Let $\supp\nu$ be a translate of $[0,\infty)\setminus(G_1\cup\dots\cup G_n)$, where"),
    ("O5 (line 547)",
     r"Sections~\ref{sec:gaps}--\ref{sec:isolated} as they are stated, whose proofs use Lemma~\ref{lem:pointwise}.",
     r"Sections~\ref{sec:gaps}--\ref{sec:isolated} that assume \eqref{eq:H1}, as they are stated, whose proofs use "
     r"Lemma~\ref{lem:pointwise}."),
    ("O6 (line 2773)",
     r"Hence $C(s)\le(c-W^\Omega(b))\int_\Omega g\dd\nu\le(c-W^\Omega(b))\,s\,\nu((p,b])$.",
     r"Hence $C(s)\le(c-W^\Omega(b))\int_\Omega g\dd\nu\le(c-W^\Omega(b))\,s\,\nu((p,b])$; for the second "
     r"inequality, $C(s)\ge0$ gives $c\ge W^\Omega(b)$ if $\int_\Omega g\dd\nu>0$, and otherwise $\nu((p,b])=0$."),
    ("O7 (line 2791)",
     r"exactly by the defect $\Theta g(0)$ of Lemma~\ref{lem:defect}",
     r"exactly by the defect $A^2\Theta g(0)$ of Lemma~\ref{lem:defect}"),
]
ALTERNATIVE = [
    ("R1-alt (line 481)",
     r"In this subsection $\nu$ is $k$-reflectionless, with no further assumption,",
     r"In this subsection $\nu\ne0$ is $k$-reflectionless, with no further assumption,"),
]


def md5(path):
    with open(path, "rb") as f:
        return hashlib.md5(f.read()).hexdigest()


def line_of(text, s):
    return text[: text.index(s)].count("\n") + 1


def build(src_text, label):
    d = tempfile.mkdtemp(prefix="audit2_v7_%s_" % label)
    with open(os.path.join(d, "main.tex"), "w") as f:
        f.write(src_text)
    env = dict(os.environ, SOURCE_DATE_EPOCH="1796791200", FORCE_SOURCE_DATE="1")
    for _ in range(4):
        subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=d, env=env,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    log = open(os.path.join(d, "main.log"), encoding="latin-1").read()
    errors = len(re.findall(r"^!", log, re.M))
    warnings = len(re.findall(r"LaTeX Warning|Package \w+ Warning|Class \w+ Warning|pdfTeX warning", log))
    undefined = len(re.findall(r"undefined", log, re.I))
    boxes = len(re.findall(r"Overfull|Underfull", log))
    txt = subprocess.run(["pdftotext", os.path.join(d, "main.pdf"), "-"], capture_output=True, text=True).stdout
    qq = txt.count("??")
    info = subprocess.run(["pdfinfo", os.path.join(d, "main.pdf")], capture_output=True, text=True).stdout
    pages = re.search(r"Pages:\s+(\d+)", info).group(1)
    author = re.search(r"Author:\s+(.*)", info).group(1).strip()
    print("  build %-9s errors=%d warnings=%d undefined=%d over/underfull=%d '??'=%d pages=%s author=%r md5=%s"
          % (label, errors, warnings, undefined, boxes, qq, pages, author, md5(os.path.join(d, "main.pdf"))))
    shutil.rmtree(d)


def main():
    m = md5(TEX)
    print("main.tex md5 %s (expected %s): %s" % (m, EXPECTED_MD5, "OK" if m == EXPECTED_MD5 else "MISMATCH"))
    text = open(TEX).read()

    print("\n1. Old strings occur exactly once, New strings zero times")
    ok = True
    for name, old, new in REQUIRED + OPTIONAL + ALTERNATIVE:
        n_old, n_new = text.count(old), text.count(new)
        where = line_of(text, old) if n_old else None
        good = n_old == 1 and n_new == 0
        ok &= good
        print("  %-18s Old x%d (line %s), New x%d: %s" % (name, n_old, where, n_new, "OK" if good else "FAIL"))
    print("  all pairs: %s" % ("OK" if ok else "FAIL"))

    print("\n2. Builds of the patched copies (four pdflatex passes each)")
    build(text, "original")
    req = text
    for _, old, new in REQUIRED:
        req = req.replace(old, new, 1)
    build(req, "required")
    full = req
    for _, old, new in OPTIONAL:
        assert full.count(old) == 1
        full = full.replace(old, new, 1)
    build(full, "all")
    alt = text
    for _, old, new in REQUIRED[2:] + ALTERNATIVE:
        alt = alt.replace(old, new, 1)
    build(alt, "R1-alt")

    print("\n3. Item (r)")
    d = tempfile.mkdtemp(prefix="audit2_v7_rerun_")
    for script, out in [("check_windows.py", "check_windows_output.txt"), ("check_prop78.py", "check_prop78_output.txt")]:
        shutil.copy(os.path.join(CODE, script), d)
        res = subprocess.run(["python3", script], cwd=d, capture_output=True, text=True)
        stored = open(os.path.join(CODE, out)).read()
        print("  rerun %-16s identical to stored %s: %s" % (script, out, res.stdout == stored))
    shutil.rmtree(d)

    wd = open(os.path.join(CODE, "window_defect_output.txt")).read()
    errs = [float(x) for x in re.findall(r"rel\.err=\s*([0-9.eE+-]+)", wd)]
    thetas = re.findall(r"Theta = ([0-9.]+)", wd)
    print("  window_defect_output.txt: %d cases, max rel.err %.3g (stated max line: %s), Theta = %s"
          % (len(errs), max(errs), re.search(r"max relative error: (\S+)", wd).group(1), ", ".join(thetas)))
    gt = re.findall(r"\(A,B\)=\((1,[01])\) Omega=(\([^]]*\]) g=t ", wd)
    print("  windows with g=t: %s" % sorted(set(gt)))
    row = [l for l in wd.splitlines() if "(A,B)=(1,3) Omega=(-1.0,2.5] g=1" in l]
    print("  beta=0.5, (A,B)=(1,3), Omega=(-1,2.5]: %s" % row[1].strip())
    print("  c = 2A/beta - 2B/(2-beta) at beta=1/2, (A,B)=(1,3): %s" % (2 * 1 / 0.5 - 2 * 3 / 1.5))
    cw = open(os.path.join(CODE, "check_windows_output.txt")).read()
    d1 = [float(x) for x in re.findall(r"\|Q\([^)]*\)-Theta\|=([0-9.eE+-]+)", cw)]
    print("  check_windows: max |Q - Theta| = %.3g" % max(d1))
    diffs = re.findall(r"W\(-1\)-W\(0\)=(\S+) W\(0\.7\)-W\(0\)=(\S+)", cw)
    print("  check_windows: W(-1)-W(0) = %s" % [a for a, _ in diffs])
    print("  check_windows: max |W(0.7)-W(0)| = %.3g" % max(abs(float(b)) for _, b in diffs))
    splits = re.findall(r"W\(0\)=(\S+) W\(0\.7\)=\S+ \| W_f\(0\)-C_n-near=(\S+)", cw)
    print("  check_windows: W(0) equals the split W_f(0)-C_n-near in all six cases: %s"
          % all(a == b for a, b in splits))
    print("  check_prop78: %s" % open(os.path.join(CODE, "check_prop78_output.txt")).read().strip())


if __name__ == "__main__":
    main()
