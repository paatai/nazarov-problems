"""Check the required fixes of AUDIT_paper_2_v2.md against main.tex.

Every Old string must occur exactly once in main.tex.  The script prints the line number of each Old string,
applies all replacements to a copy (main.tex itself is never written) and writes the patched copy to the path given
on the command line, so that it can be compiled.

Usage: python3 check_fixes.py path/to/main.tex path/to/patched_main.tex
"""
import sys

FIXES = [
    ("F1",
     r"The scalar equation has nonconstant real-analytic solutions that change sign, so positivity is essential.",
     r"Numerically, the scalar equation has nonconstant real-analytic solutions that change sign, so positivity is essential."),
    ("F2",
     r"for zonoids of revolution the reverse inequality would imply that only ellipsoids occur.",
     r"for zonoids of revolution with generating density in $L^p$, $p>2$, the reverse inequality would imply that only ellipsoids occur."),
    ("F3",
     r"For a body $K$ as in Theorem~\ref{thmE} with $\Pi K=2\pi^2K$, the curvature function of $K/2\pi$ is $\psi(v_3^2)$,",
     r"For a body $K$ as in Theorem~\ref{thmE} with $\Pi K=2\pi^2K$ and $\psi$ continuous and positive (for instance $\psi\in L^p$, $p>2$, by Theorem~\ref{thmE}(ii)), the curvature function of $K/2\pi$ is $\psi(v_3^2)$,"),
    ("F4",
     r"the principal radii $\pi U$, $\pi W$ and the relation $U=W+2sW'$",
     r"the eigenvalues $\pi U$, $\pi W$ of $M_g$, which give the principal radii $2\pi U$, $2\pi W$, and the relation $U=W+2sW'$"),
    ("F5",
     r"The trace identity is due to Goodey and Weil \cite{GW92}, and the lemma is known in substance; see also \cite{Wei76}.",
     r"The trace identity is \cite[Proposition~2.1]{GW92}, where Goodey and Weil note that for $d=3$ it was observed by Blaschke; the lemma is known in substance; see also \cite{Wei76}."),
    ("F6",
     r"then convexity gives $0\le F(\alpha_0)\le\frac43\alpha_0F(\frac34)$, so $F(\frac34)=0$, equality holds in the affine isoperimetric inequality, $K$ is an ellipsoid, and the only ellipsoid with $\Pi E=\pi E$ is $B^3$.",
     r"then convexity gives $0\le F(\alpha_0)\le\frac43\alpha_0F(\frac34)\le0$, so the convex function $F$ vanishes at $0$, $\alpha_0$ and $\frac34$, hence on $[0,\frac34]$; then $F'(0)=0$, and $K=B^3$ by Theorem~\ref{thm:jensen}."),
    ("F7",
     r"Equivalently, if $K=Z(g)$ solves $\Pi K=2\pi^2K$ and $g$ is the restriction to $\Sp$ of a polynomial, then $K=2\pi B^3$.",
     r"Equivalently, if a zonoid of revolution $K=Z(g)$ about $\R e_3$ solves $\Pi K=2\pi^2K$ and $g$ is the restriction to $\Sp$ of a polynomial, then $K=2\pi B^3$."),
    ("F8",
     r"is invertible, with eigenvalues $1-2P_{2k}(0)$ of modulus at least $\frac14$ (degree $4$); the discrete Jacobian has condition number $15.7$.",
     r"is invertible: both factors preserve the polynomials of degree at most $k$, on which the reflection acts on the top degree by $(-1)^k$ and $I-\pi^{-1}\cF$ by $1-2P_{2k}(0)$, so the eigenvalues are $(-1)^k(1-2P_{2k}(0))$, of modulus at least $\frac14$ (degree $4$); the discrete Jacobian has condition number about $16$ ($15.5$ to $16.7$ for $24\le N\le256$)."),
    ("F9a",
     r"$S_4$ & $28.5801478930871$ &",
     r"$S_4$ & $28.58014789312917$ &"),
    ("F9b",
     r"The digits of $\psi(0)$ for $S_1$, $S_2$, $S_3$ come from the $40$-digit refinement,",
     r"The digits of $\psi(0)$ come from the $40$-digit refinement (for $S_4$ at $N=320$ and $N=384$, which agree to $10^{-16}$),"),
    ("F9c",
     r"; $S_4$ is stable to $13$ digits between $N=256$ and $N=320$.",
     r"; in double precision $\psi(0)$ of $S_4$ is $28.5801478930875$ at $N=256$ and $28.5801478930871$ at $N=320$, stable to $13$ digits but correct only to $11$."),
    ("F9d",
     r"the $40$-digit refinement of $S_1,S_2,S_3$ with their Chebyshev coefficients",
     r"the $40$-digit refinement of $S_1,\dots,S_4$, with the Chebyshev coefficients of $S_1,S_2,S_3$"),
    ("F10",
     r"the positivity of $\psi$ is essential in Theorems~\ref{thmE} and~\ref{thmF}(b),(c).",
     r"the positivity of $\psi$ is used in Theorems~\ref{thmE} and~\ref{thmF}(b),(c)."),
    ("F11",
     r"differences of at most $10^{-13}$ in double-precision diagnostics of \texttt{signed\_solution.json} and \texttt{r8\_refine\_N32\_seed0.txt},",
     r"rounding-level differences in double-precision diagnostics of \texttt{signed\_solution.json} and \texttt{r8\_refine\_N32\_seed0.txt} (at most $10^{-13}$ in $\psi(0)$ and $10^{-12}$ in $\psi(1)-\psi(0)^2$; the jet residuals of the latter, which are not used, are rounding-dominated and change by up to $1.4\times10^{-3}$),"),
]


def main():
    src, dst = sys.argv[1], sys.argv[2]
    text = open(src, encoding="utf-8").read()
    ok = True
    for name, old, new in FIXES:
        n = text.count(old)
        line = text[: text.find(old)].count("\n") + 1 if n else None
        print(f"{name}: occurrences of Old = {n}, line {line}")
        ok &= n == 1
    patched = text
    for name, old, new in FIXES:
        patched = patched.replace(old, new, 1)
    for name, old, new in FIXES:
        if patched.count(new) != 1:
            print(f"{name}: New text occurs {patched.count(new)} times after patching")
            ok = False
    open(dst, "w", encoding="utf-8").write(patched)
    print("all Old strings unique:", ok)


if __name__ == "__main__":
    main()
