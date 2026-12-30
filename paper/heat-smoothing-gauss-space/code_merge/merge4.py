# Curated by Paata Ivanisvili
# step 4 of the merge: small corrections by the merger
p="/tmp/n213w/v1/main.tex"; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
rep(r"If it were true for $n=1$ with a larger constant $\lambda$ in place of $\frac2{q'}$, then in the same way Theorem~\ref{thm:gauss}(a) would hold for $n=1$ with $\lambda$ in place of $\frac2p$,",r"If it were true for $n=1$ and all $d$ with a larger constant $\lambda$ in place of $\frac2{q'}$, then in the same way Theorem~\ref{thm:gauss}(a) would hold for $n=1$ and all $d$ with $\lambda$ in place of $\frac2p$,")
rep(r"For the functions in Theorem~\ref{thm:flat}(b) it would give the rate $\frac{2d}p$,",r"For the functions in Theorem~\ref{thm:flat}(b) the interpolation would give the rate $\frac{2d}p$,")
rep(r"\begin{thebibliography}{HMO17}",r"\begin{thebibliography}{CCLZ26}")
open(p,"w").write(s)
import re
s=open(p).read()
for a,b in ((r"\subsection{Scalar polynomials, $p>2$}",r"\subsection{Scalar polynomials, \texorpdfstring{$p>2$}{p > 2}}"),
            (r"\section{Second variation and a $\db$-estimate}",r"\section{Second variation and a \texorpdfstring{$\db$}{d-bar}-estimate}"),
            (r"\subsection{Extremal functions on $\Omega_R$}",r"\subsection{Extremal functions on \texorpdfstring{$\Omega_R$}{bounded domains}}"),
            (r"\subsection{Gauss space, $n=1$}",r"\subsection{Gauss space, \texorpdfstring{$n=1$}{n = 1}}")): rep(a,b)
open(p,"w").write(s)
