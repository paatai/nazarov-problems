# Curated by Paata Ivanisvili
# Paper audit def_1 of N027: applies the corrections of the report (Issues 1 to 4 and 6) to main.tex. Every old text must occur exactly once.
# usage: python3 apply_corrections.py main.tex main_new.tex
import sys
s=open(sys.argv[1],encoding='utf-8').read()
def r(old,new):
    global s
    n=s.count(old)
    if n!=1: sys.exit('old text found %d times: %s'%(n,old[:80]))
    s=s.replace(old,new)
# Issue 1
r(r"If $p=0$, the error term is $O(\kappa\delta A(u)\ell^C\Lambda^{-1}+\delta^4)$.",
  r"If $p=0$ and $|k(u)|\le\ell^CA(u)$, the error term at $u$ is $O(\kappa\delta A(u)\ell^C\Lambda^{-1}+\delta^4)$.")
r(r"for $p=0$ they contain a factor $u$, except for squares of $O(\delta^2)$.",
  r"for $p=0$ and $|k(u)|\le\ell^CA(u)$ they contain a factor $u$, except for squares of $O(\delta^2)$.")
r(r"Lemma~\ref{lem:expand} applies to $\Sigma^\natural$ on $[u,1]$.",
  r"Lemma~\ref{lem:expand} applies to $\Sigma^\natural$ on $[u,1]$, and $|k^\natural|\le\ell^CA$ there.")
# Issue 2
r(r"with a margin for the rounding errors in $f$, and that",
  r"with a margin for the rounding errors, and that")
r(r"(On the axes the two functions are equal.)",
  r"(On the axes the two functions are equal.) If $y_j$ is $t_*$ or one of the eight points, \eqref{eq:latconc} for $\Phi$ is decided by a formula, see (i) below, and for $W$ it holds up to rounding errors only. At the nodes $(x,y_j)\notin\mathcal C$ of this kind, and at $(y_j,x)$, the number $W$ is therefore replaced by one that is larger by less than $3\cdot10^{-17}p_1$, such that \eqref{eq:latconc} holds. The program checks that \eqref{eq:latconc} is still true at the neighbouring nodes, and the change is smaller than the slack in \eqref{eq:pair}. If $(x,y_j)\in\mathcal C$, then the node before it belongs to $\mathcal C$ too, so $W=\Phi$ at the three nodes in question.")
# Issue 3
r(r"The error of one evaluation of \eqref{eq:pair} is smaller than $10^{-17}p$.",
  r"In one evaluation of \eqref{eq:pair} the errors of $g$, $g'$ and $\mu$ are smaller than $10^{-17}p$.")
r(r"Apart from the identities, all conditions hold with a slack of at least $2\cdot10^{-17}p$; for $\Phi$ the smallest slack is $3.4\cdot10^{-15}p$.",
  r"Apart from the identities, $g$ and $g'$ are at least $2\cdot10^{-17}p$, and the third inequality in \eqref{eq:pair} holds also with $g-2\cdot10^{-17}p$, $g'-2\cdot10^{-17}p$ and $\mu+2\cdot10^{-17}p$ in place of $g$, $g'$ and $\mu$; so the rounding errors do no harm. For $\Phi$ the smallest slack is $3.4\cdot10^{-15}p$.")
# Issue 4
r(r"and let $G_i(t)$, $0\le i\le n$, be absolutely continuous on $[\tau,1]$ with $G_i(1)\ge0$.",
  r"and let $G_i(t)$, $0\le i\le n$, be functions on $[\tau,1]$ with $G_i(1)\ge0$ that are absolutely continuous except for finitely many jumps with $G_i(t-)\ge G_i(t+)$.")
r(r"and Lemma~\ref{lem:LP}(a) gives the claim. If $\hat G\le G",
  r"and Lemma~\ref{lem:LP}(a) gives the claim; the jumps do no harm, because they increase $G_\rho$ when $t$ decreases. If $\hat G\le G")
r(r"If $G_\rho(t)$ is only within $\eps_0$ of a convex function of $\rho$, the same is true if",
  r"If $G_\rho(t)$ is only within $\eps_0$ of a convex and nonincreasing function of $\rho$, the same is true if")
r(r"with $\hat G$ convex in $\rho$, then",
  r"with $\hat G$ convex and nonincreasing in $\rho$, then")
r(r"The distance of $G_\rho$ from its convex hull in $\rho$ is measured; it is $\le\eps_0=6.6\cdot10^{-15}$ on all steps.",
  r"On every step the program checks that $c_\rho$ increases in $\rho$, and it measures the distance of $G_\rho$ from the largest convex and nonincreasing function of $\rho$ below it; this is $\le\eps_0=6.6\cdot10^{-15}$ on all steps. At the ends of the steps $G_\rho$ is only raised.")
# Issue 6
r(r"is due to Lerner, Ombrosi and P\'erez \cite{LOP}, and Os\k{e}kowski \cite{Os17} found explicit special functions for it. Lower bounds are in \cite{NRVV15,NRVV18,IV17,Os21}, following ideas of \cite{LNO} for the Hilbert transform.",
  r"is due to Lerner, Ombrosi and P\'erez \cite{LOP}; Os\k{e}kowski \cite{Os17} proved it with explicit special functions. The first lower bounds, of order $Q(\log Q)^p$ with $p\le\frac13$, are in \cite{NRVV15,NRVV18}. The order $Q\log Q$ is in \cite{IV17}, following the ideas of \cite{LNO} for the Hilbert transform, and in \cite{Os21}, with an explicit construction.")
open(sys.argv[2],'w',encoding='utf-8').write(s)
print('13 replacements done')
