"""Paper audit 2 (version 4): check that every Old string of AUDIT_paper_2_v4.md occurs exactly once in main.tex, apply
the fixes to a copy in a fresh directory under /tmp, and build it with four pdflatex passes.  Two builds: the required
fixes only, and the required fixes together with the optional ones.  main.tex itself is not touched.
Run: python3 check_fixes.py /workspace/paper/busemann-petty-5/main.tex"""
import os
import re
import subprocess
import sys
import tempfile

REQUIRED = [
    ("R1 Section 8.9: number of polygons and of vertices in test_D1",
     r"For $300$ random convex polygons with $6$ to $60$ vertices near the unit circle and $20$ random arcs each,",
     r"For $299$ random convex polygons near the unit circle with $5$ to $37$ vertices (of $300$ drawn, one did not"
     r" contain the origin in its interior and was skipped) and $20$ random arcs each,"),
    ("R2 abstract: hypothesis of Proposition 7.15(a) is needed near a and near pi/2 - a",
     r"In $\R^4$ the same argument excludes interior accumulation points near which the support function is twice"
     r" continuously differentiable.",
     r"In $\R^4$ the same argument excludes interior accumulation points near which and near whose mirror images the"
     r" support function is twice continuously differentiable."),
    ("R3 introduction after Theorem H: same point",
     r"there it excludes interior accumulation points near which $h$ is twice continuously differentiable"
     r" (Proposition~\ref{prop:n4}(a))",
     r"there it excludes interior accumulation points $a$ such that $h$ is twice continuously differentiable near $a$"
     r" and near $\frac\pi2-a$ (Proposition~\ref{prop:n4}(a))"),
]
OPTIONAL = [
    ("S1 abstract: the free parameters belong to the local equations, not to solutions",
     r"For even $n=2k+2\ge6$ the Taylor coefficients of a solution at the pole and at the equator leave exactly $k-1$"
     r" parameters free,",
     r"For even $n=2k+2\ge6$ the equations for the Taylor coefficients at the pole and at the equator leave exactly"
     r" $k-1$ parameters free,"),
    ("S2 after Theorem E: Theorem H(a) is only about n >= 6",
     r"Part (c) is the case $n\ge6$ of Theorem~\ref{thmH}(a) below;",
     r"Part (c) is Theorem~\ref{thmH}(a) below;"),
    ("S3 Results added in version 3: 'They' could include Proposition 7.4, which was kept",
     r"Lemma~M$_6$. They are superseded by Theorem~\ref{thmH} and have been removed.",
     r"Lemma~M$_6$. These four statements are superseded by Theorem~\ref{thmH} and have been removed."),
    ("S4 Remark 7.14: F(nu) of the write-up is a maximum over the windows about a and about pi/2 - a",
     r"if $F(\nu)$ is the supremum of $|h^{(k)}|$ on the window of radius $\nu$ about $a$,",
     r"if $F(\nu)$ is the larger of the suprema of $|h^{(k)}|$ on the windows of radius $\nu$ about $a$ and about"
     r" $\frac\pi2-a$,"),
]


def build(tex, label):
    d = tempfile.mkdtemp(prefix=f"bp5_audit2_v4_fix_{label}_")
    with open(os.path.join(d, "main.tex"), "w") as f:
        f.write(tex)
    for _ in range(4):
        subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], cwd=d,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=240)
    log = open(os.path.join(d, "main.log"), encoding="latin-1").read()
    errors = len(re.findall(r"^! ", log, re.M))
    warnings = len(re.findall(r"Warning", log))
    overfull = len(re.findall(r"Overfull", log))
    underfull = len(re.findall(r"Underfull", log))
    undefined = len(re.findall(r"undefined", log, re.I))
    pages = re.search(r"Output written on main\.pdf \((\d+) pages", log)
    txt = subprocess.run(["pdftotext", os.path.join(d, "main.pdf"), "-"], capture_output=True, text=True).stdout
    qq = txt.count("??")
    print(f"  build [{label}] in {d}: errors {errors}, warnings {warnings}, overfull {overfull}, underfull {underfull},"
          f" 'undefined' {undefined}, '??' in text {qq}, pages {pages.group(1) if pages else 'NONE'}")
    return txt


def main(path):
    tex = open(path).read()
    ok = True
    for group, fixes in (("required", REQUIRED), ("optional", OPTIONAL)):
        for name, old, new in fixes:
            n_old, n_new = tex.count(old), tex.count(new)
            print(f"[{group}] {name}: Old occurs {n_old} time(s); New occurs {n_new} time(s) before the fix")
            ok = ok and n_old == 1 and n_new == 0
    print("all Old strings unique:", ok)
    fixed_req = tex
    for _, old, new in REQUIRED:
        fixed_req = fixed_req.replace(old, new, 1)
    fixed_all = fixed_req
    for _, old, new in OPTIONAL:
        assert fixed_all.count(old) == 1
        fixed_all = fixed_all.replace(old, new, 1)
    t1 = build(fixed_req, "required")
    t2 = build(fixed_all, "all")
    for label, t in (("required", t1), ("all", t2)):
        flat = re.sub(r"\s+", " ", t)
        for probe in ("For 299 random convex polygons", "near whose mirror images", "near a and near"):
            print(f"  [{label}] probe '{probe}' found in PDF text: {probe in flat}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "/workspace/paper/busemann-petty-5/main.tex")
