# Curated by Paata Ivanisvili
# Paper audit 2 (N131, two intervals): the cosmetic change F1 and the optional changes O1-O3 as exact replacements.
# Usage: python3 fixes2.py in.tex out.tex [fixes|all]    (in.tex: md5 36ded7e64548f58e32abcaa5cb68e94f). Every old text must occur exactly once.
import sys
FIX = [
("F1", r"On $[d_0,\frac k{1+k}]$ the function $\mathcal Z'(d)=q+(1-q)d$ is linear, so it suffices to consider the end points.",
       r"If $d_0<\frac k{1+k}$, then $\mathcal Z'(d)=q+(1-q)d$ on $[d_0,\frac k{1+k}]$. This is linear, so it suffices to consider the end points."),
]
OPT = [
("O1", r"The heights of the slits are the maxima of $u_E$ on the components of $E$.",
       r"The heights of the slits are the maxima of $u_E$ on the components of $E$. In the spectral theory of periodic operators $E$ is the union of the gaps of the spectrum, in the momentum variable; there Kargaev and Korotyaev \cite{KK} compare the lengths of the components with the heights of the slits, for single slits and for sums, and show that the intervals between the components become shorter if the slits grow \cite[Theorem~3.2]{KK}."),
("O1, reference", r"\bibitem{N93}",
       r"\bibitem{KK} P.~Kargaev, E.~Korotyaev, \emph{Effective masses and conformal mappings}, Comm.\ Math.\ Phys.\ \textbf{169} (1995), no.~3, 597--625, doi:10.1007/BF02099314." + "\n" + r"\bibitem{N93}"),
("O2", r"so the second inequality in \eqref{four} follows from $2a(1+\tau)\ge1+k$, and the third one",
       r"so the second inequality in \eqref{four} follows from $2a(1+\tau)\ge1+k$ (which is clear, since $2a\ge2a(0.2)>1.39$ and $\tau\ge\frac12$ or $2a=2a(0.36)>1.62$), and the third one"),
("O3", r"The running time is less than one second.",
       r"The running time is less than one second. A second program, \texttt{own\_cert.cpp}, was written by another reader. It uses its own interval arithmetic in place of FLINT, other variables and no values at corners, and it proves \eqref{HN2} for $\frac1{10}\le q\le\frac12$ and \eqref{four} with the same numbers $D$, too."),
]
if __name__ == "__main__":
    s = open(sys.argv[1]).read(); which = sys.argv[3] if len(sys.argv) > 3 else "all"
    for name, old, new in FIX + (OPT if which == "all" else []):
        n = s.count(old); assert n == 1, (name, n)
        print(name, "old text found once, line", s[:s.index(old)].count("\n") + 1); s = s.replace(old, new)
    open(sys.argv[2], "w").write(s)
