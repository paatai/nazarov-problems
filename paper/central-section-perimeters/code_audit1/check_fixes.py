"""Check that every 'old' string of AUDIT_paper_1.md occurs exactly once in main.tex,
apply all fixes to a scratch copy, and print the scratch path (build it separately)."""
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "main.tex")

FIXES = [
    ("R1", r"so $B(l)\le B(201)=1.1029674\ldots<1.103$ for $l\ge201$.",
     r"so $B(l)\le B(201)=1.1029673\ldots<1.103$ for $l\ge201$."),
    ("R2", r"and a slightly better pointwise bound for the weight (Lemma~\ref{lem:weight}), which gives the constant $0.2743$ in Theorem~\ref{thmA}.",
     r"and a slightly better pointwise bound for the weight (Lemma~\ref{lem:weight}), with which the proof of Theorem~\ref{thmA} gives the constant $0.2743$; the theorem states the weaker value $0.2772$, which already follows from the blind reconstruction's bound."),
    ("R3", r"\item[(b)] A star body of revolution whose radial function is $C^1$ on $\Sp$ minus the two poles,",
     r"\item[(b)] An origin-symmetric star body of revolution whose radial function is $C^1$ on $\Sp$ minus the two poles,"),
    ("R4", r"Consequently a body whose radial function is within $0.09$ of a constant in $C^2$ and whose central sections have equal perimeters $c$",
     r"Consequently a body whose radial function $\rho$ satisfies $\|\rho/r-1\|_{C^2}\le0.09$ for some $r>0$ and whose central sections have equal perimeters $c$"),
    ("R5", r"that would settle the Hausdorff-local question for convex bodies.",
     r"that would settle the Hausdorff-local existence question for convex bodies."),
    ("R6", r"the same holds for star bodies of revolution with $C^1$ radial functions, a case due to",
     r"the same holds for origin-symmetric star bodies of revolution with $C^1$ radial functions, a case due to"),
    ("R7", r"and scaling the steep slope by $1.5$ produces deviations of order $10^{-2}$.",
     r"and scaling the slope on $(a+\eta,1]$ by $1.5$ produces deviations of order $10^{-2}$."),
    ("R8", r"stays above $0.61$ times that of $R$",
     r"stays above $0.60$ times that of $R$"),
    ("R9", r"Lemma~\ref{lem:diff} and Lemma~X have analogues for the X-ray transform on Grassmannians, which we have not pursued.",
     r"Lemma~\ref{lem:diff} and Lemma~X presumably have analogues for the X-ray transform on Grassmannians; we have not pursued this."),
    ("R10a", r"Gardner's book asks whether origin-symmetric convex bodies are determined by these perimeters \cite[Problem~7.6, p.~289]{Gar06} (Problem~7.5, p.~258 of the first edition, according to \cite[\S1]{Yas10}).",
     r"Gardner's book asks whether origin-symmetric bodies in $\R^3$ are determined by these perimeters \cite[Problem~7.6, p.~289]{Gar06} (Problem~7.5, p.~258 of the first edition, according to \cite[\S1]{Yas10}). Yaskin \cite[\S1]{Yas10} and the authors quoted below state the problem for convex bodies; Gardner has also stated it for origin-symmetric star bodies \cite[Problem~2]{Gar17}."),
    ("R10b", r"Formulations of Gardner's question for star bodies without regularity assumptions are answered negatively by Theorem~\ref{thmC}; Gardner's convex formulation and the formulation for $C^1$ star bodies are not affected.",
     r"Formulations of Gardner's question for star bodies without regularity assumptions, such as \cite[Problem~2]{Gar17}, are answered negatively by Theorem~\ref{thmC}; the convex formulation of \cite{Yas10,RY13,ANRY23} and the formulation for $C^1$ star bodies are not affected."),
    ("R10c", r"\bibitem[Gar26]{Gar26} R.~J.~Gardner,",
     "\\bibitem[Gar17]{Gar17} R.~J.~Gardner, \\emph{Duality in convex geometry\\ldots\\ well, geometric tomography, actually!}, lecture slides, April 30, 2017.\n\n\\bibitem[Gar26]{Gar26} R.~J.~Gardner,"),
    ("R11", r"\bibitem[GN17]{GN17} F.~Goncharov and R.~Novikov, \emph{An example of non-uniqueness for Radon transforms with continuous positive rotation invariant weights}, preprint, arXiv:1709.09954.",
     r"\bibitem[GN18]{GN17} F.~O.~Goncharov and R.~G.~Novikov, \emph{An example of non-uniqueness for Radon transforms with continuous positive rotation invariant weights}, J. Geom. Anal. \textbf{28} (2018), 3807--3828."),
]

OPTIONAL = [
    ("O1", r"Convexity, i.e. $zR'\ge-R$, excludes $\Phi_-$",
     r"Convexity, which implies $zR'\ge-R$, excludes $\Phi_-$"),
    ("O2", r"``locally Lipschitz'' in \S\ref{sec:revolution} and Theorems~\ref{thmB}, \ref{thmBp}",
     r"``locally Lipschitz'' in \S\ref{sec:revolution} and Theorem~\ref{thmB}"),
    ("O3", r"$1.7\times10^{-7}$, $5.7\times10^{-8}$, $1.4\times10^{-8}$ (with $\sup|R-1|=0.19$, $0.040$, $0.0075$ and $\min(zR)'=-1.12$, $-1.04$, $-1.01$), decreasing like the square of the mesh size.",
     r"$1.7\times10^{-7}$, $5.7\times10^{-8}$, $1.4\times10^{-8}$ (with $\sup|R-1|=0.19$, $0.040$, $0.0075$ and $\min(zR)'=-1.12$, $-1.04$, $-1.01$); for $\eta=0.05$, refining the mesh by a factor $4$ lowers the deviation from $2.8\times10^{-6}$ to $1.7\times10^{-7}$, as expected for a second-order scheme."),
    ("O4", r"Lemma~\ref{lem:abel} ($10^{-9}$ and $3.5\times10^{-17}$)",
     r"Lemma~\ref{lem:abel} ($10^{-9}$ and $1.1\times10^{-16}$)"),
    ("O5", r"With $h=(\eps_2/M)^{1/(2+\alpha)}$ (assume $\eps_2\le M$)",
     r"With $h=(\eps_2/M)^{1/(2+\alpha)}$ (we may take $M>0$, and we choose $\eps_2\le M$, so that $0<h\le1$)"),
    ("O6", r"The ball is also isolated, in the Hausdorff metric, among constant-perimeter bodies with a uniform bound on a Hölder norm of the second derivatives.",
     r"The ball is also isolated, in the sense of $(1-\eps)B\subset K\subset(1+\eps)B$, among constant-perimeter bodies with a uniform bound on a Hölder norm of the second derivatives."),
    ("O7", r"\emph{NIST Digital Library of Mathematical Functions}, F.~W.~J.~Olver et al., eds., \S14.5(i).",
     r"\emph{NIST Digital Library of Mathematical Functions}, F.~W.~J.~Olver, A.~B.~Olde Daalhuis, D.~W.~Lozier, B.~I.~Schneider, R.~F.~Boisvert, C.~W.~Clark, B.~R.~Miller, B.~V.~Saunders, H.~S.~Cohl and M.~A.~McClain, eds., Release 1.2.8 of 2026-09-15, \S14.5(i)."),
    ("O8", r"Encyclopedia Math. Appl. \textbf{58}, Cambridge Univ. Press, Cambridge, 2006.",
     r"Encyclopedia Math. Appl. \textbf{58}, Cambridge Univ. Press, New York, 2006."),
    ("O9", r"Adv. Anal. Geom. \textbf{9}, De Gruyter, Berlin, 2023, 445--468.",
     r"Adv. Anal. Geom. \textbf{9}, De Gruyter, Berlin, 2023, 445--468, DOI 10.1515/9783110775389-011."),
]


def main():
    text = open(SRC, encoding="utf-8").read()
    ok = True
    for group, fixes in (("required", FIXES), ("optional", OPTIONAL)):
        for name, old, new in fixes:
            n = text.count(old)
            print("%-9s %-5s occurrences of old text in main.tex: %d %s" % (group, name, n, "OK" if n == 1 else "PROBLEM"))
            ok &= (n == 1)
    which = sys.argv[1] if len(sys.argv) > 1 else "required"
    fixed = text
    for name, old, new in FIXES + (OPTIONAL if which == "all" else []):
        fixed = fixed.replace(old, new, 1)
    out = tempfile.mkdtemp(prefix="csp_paper1_fixed_")
    open(os.path.join(out, "main.tex"), "w", encoding="utf-8").write(fixed)
    print("all old texts unique:", ok)
    print("fixed copy (%s fixes) written to %s/main.tex" % (which, out))


if __name__ == "__main__":
    main()
