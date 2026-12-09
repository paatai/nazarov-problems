"""Auditor 2: check that every old string of AUDIT_paper_2.md occurs exactly once in
main.tex, apply all required fixes (variant (a) of F3) to a scratch copy under /tmp,
and rebuild it.  Usage: python3 a2_fix_check.py > a2_fix_check.txt"""
import hashlib
import os
import shutil
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "main.tex")
WORK = "/tmp/csp_audit2_fixed"

REQUIRED = [
    ("F1a Cor B.1(b)",
     r"\item[(b)] A star body of revolution whose radial function is $C^1$ on $\Sp$ minus the two poles, and all of whose central sections have the same perimeter, is a ball.",
     r"\item[(b)] An origin-symmetric star body of revolution whose radial function is $C^1$ on $\Sp$ minus the two poles, and all of whose central sections have the same perimeter, is a ball."),
    ("F1b Sec 1.2",
     r"Comparing with a ball, a $C^1$ star body of revolution with constant section perimeters is a ball.",
     r"Comparing with a ball, an origin-symmetric $C^1$ star body of revolution with constant section perimeters is a ball."),
    ("F2 abstract",
     r"Consequently a body whose radial function is within $0.09$ of a constant in $C^2$ and whose central sections have equal perimeters $c$ is the ball of radius $c/2\pi$",
     r"Consequently a body whose radial function $\rho$ satisfies $\|\rho/r-1\|_{C^2}\le0.09$ for some constant $r>0$ and whose central sections have equal perimeters $c$ is the ball of radius $c/2\pi$"),
    ("F3a abstract",
     r"$\|\rho_1-\rho_2\|_{L^2}\le0.2772\,\|\per_{\rho_1}-\per_{\rho_2}\|_{H^{1/2}}$",
     r"$\|\rho_1-\rho_2\|_{L^2}\le0.2743\,\|\per_{\rho_1}-\per_{\rho_2}\|_{H^{1/2}}$"),
    ("F3b Theorem A",
     r"\|\rho_1-\rho_2\|_{L^2(\sigb)}\le0.2772\,\|\per_{\rho_1}-\per_{\rho_2}\|_{H^{1/2}(\Sp)} .",
     r"\|\rho_1-\rho_2\|_{L^2(\sigb)}\le0.2743\,\|\per_{\rho_1}-\per_{\rho_2}\|_{H^{1/2}(\Sp)} ."),
    ("F3c proof of Theorem A",
     r"With the blind reconstruction's bound $\delta^2\le0.045356$ the same computation gives $0.27717\ldots\le0.2772$. \qed",
     r"With the blind reconstruction's cruder bound $\delta^2\le0.045356$ the same computation gives $0.27717\ldots$. \qed"),
    ("F3d Sec 1.5",
     r"which gives the constant $0.2743$ in Theorem~\ref{thmA}.",
     r"which improves the constant $0.2772$ of the blind reconstruction to the constant $0.2743$ of Theorem~\ref{thmA}."),
    ("F4 Lemma 3.5",
     r"so $B(l)\le B(201)=1.1029674\ldots<1.103$ for $l\ge201$.",
     r"so $B(l)\le B(201)=1.1029673\ldots<1.103$ for $l\ge201$."),
    ("F5 Sec 1.3",
     r"The bodies of Theorem~\ref{thmC} have $\|\nabla\rho\|_\infty/\min\rho\approx2\sqrt{1-a^2}/a$, which is not small, so there is no conflict with Theorem~\ref{thmA}.",
     r"The radial functions of Theorem~\ref{thmC} are not $C^1$: the slope of the profile jumps from $0$ to about $-2/a$ at $|\theta_3|=a$, so they violate the $C^2$ hypotheses of Theorem~\ref{thmA} and there is no conflict with it."),
    ("F6 Remark 6.4",
     r"The profiles exist up to the pole even for $\eta=0.1$ ($\sup|R-1|=0.35$), beyond the range of the proof.",
     r"The profiles exist up to the pole even for $\eta=0.1$ ($\sup|R-1|=0.35$). All these values of $\eta$ lie far outside the range of the proof: for $a=\frac12$ the conditions \eqref{eq:etaconds} require $\eta\le1/(256c_a)\approx2.1\cdot10^{-6}$."),
    ("F7 abstract scope",
     r"We isolate the a priori curvature estimate that would settle the Hausdorff-local question for convex bodies.",
     r"We isolate an a priori curvature estimate for convex near-solutions that, together with (A), would settle the existence question for convex bodies in a Hausdorff neighbourhood of the ball."),
    ("F9 Sec 8.1 evidence",
     r"functions of degree at most $16$ stays above $0.61$ times that of $R$",
     r"functions of degree at most $16$ stays above $0.6$ times that of $R$ (the minimum over the runs is $0.609$, for $k=4$)"),
    ("F8 bibliography GN17",
     r"\bibitem[GN17]{GN17} F.~Goncharov and R.~Novikov, \emph{An example of non-uniqueness for Radon transforms with continuous positive rotation invariant weights}, preprint, arXiv:1709.09954.",
     r"\bibitem[GN18]{GN17} F.~O.~Goncharov and R.~G.~Novikov, \emph{An example of non-uniqueness for Radon transforms with continuous positive rotation invariant weights}, J. Geom. Anal. \textbf{28} (2018), 3807--3828; arXiv:1709.09954."),
]

OPTIONAL_OLD = [
    ("S Remark 6.3", r"Convexity, i.e. $zR'\ge-R$, excludes $\Phi_-$"),
    ("S Lemma 5.1", r"=4\int_0^s\sqrt{\frac{R(z)^2}{s^2-z^2}+R'(z)^2}\dd z ."),
    ("S Theorem C", r"There is $\eta_0=\eta_0(a)>0$ such that for every $\eta\in(0,\eta_0)$"),
]


def main():
    tex = open(SRC, encoding="utf-8").read()
    print("main.tex md5", hashlib.md5(tex.encode("utf-8")).hexdigest())
    ok = True
    for name, old, new in REQUIRED:
        n = tex.count(old)
        print(f"{name:26s} occurrences of old text: {n}")
        ok &= n == 1
    for name, old in OPTIONAL_OLD:
        n = tex.count(old)
        print(f"{name:26s} occurrences of old text: {n}")
        ok &= n == 1
    print("all old strings unique:", ok)
    fixed = tex
    for name, old, new in REQUIRED:
        fixed = fixed.replace(old, new, 1)
    if os.path.isdir(WORK):
        shutil.rmtree(WORK)
    os.makedirs(WORK)
    open(os.path.join(WORK, "main.tex"), "w", encoding="utf-8").write(fixed)
    for i in range(3):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
                           cwd=WORK, capture_output=True, text=True)
        print(f"pdflatex pass {i + 1}: exit {r.returncode}")
    log = open(os.path.join(WORK, "main.log"), encoding="latin-1").read()
    for key in ["Warning", "Overfull", "Underfull", "undefined", "Error"]:
        print(f"log lines containing {key!r}: {sum(key in line for line in log.splitlines())}")
    pages = subprocess.run(["pdfinfo", "main.pdf"], cwd=WORK, capture_output=True, text=True).stdout
    print([line for line in pages.splitlines() if line.startswith(("Pages", "Author"))])


if __name__ == "__main__":
    main()
