# Applies the replacements of AUDIT_paper_1.md to a copy of main.tex. Every old text occurs exactly once.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
F=[
# 1 title
(r"""pdftitle={From a square function to singular integrals: a direct proof for measures of dimension at most one}""",
 r"""pdftitle={From a square function to singular integrals: a direct proof for kernels of dimension at most one}"""),
(r"""{From a square function to singular integrals:\\ a direct proof for measures of dimension at most one}""",
 r"""{From a square function to singular integrals:\\ a direct proof for kernels of dimension at most one}"""),
# 2 abstract
(r"""the boundedness of the one-dimensional Riesz transform implies the boundedness of all singular integrals with odd one-dimensional kernels;""",
 r"""the boundedness of the one-dimensional Riesz transform alone implies (i);"""),
# 3 number of derivatives
(r"""We have not tried to find a small number $M$ for $s=1$.""",
 r"""We have not tried to find a small number $M$ for $s=1$; the proof of (iv)$\Rightarrow$(i) in \cite{GS19} needs only two derivatives of the kernel."""),
# 4 comparison with the Jones energy
(r"""For $d=2$ and up to multiples of $\nu(\R^d)$ this integral is comparable with the Jones energy by a theorem of Azzam and Tolsa \cite[Theorem~1.4]{AT15}, but this is not used.""",
 r"""For $d=2$ and measures with compact support and linear growth the integral over all triples is comparable with the Jones energy, up to multiples of the total mass, by a theorem of Azzam and Tolsa \cite[Theorem~1.4]{AT15}; this is not used."""),
# 5 credit: Ahlfors-David regular measures
(r"""For $d\ge3$ we have found no reference for Theorem~\ref{thm:riesz}.""",
 r"""For Ahlfors--David regular measures Theorem~\ref{thm:riesz} was known before, in every dimension: such a measure is uniformly rectifiable if the singular integral with the kernel $x/|x|^2$ is bounded, by a theorem of Mattila, Melnikov and Verdera \cite{MMV96}, and then all smooth odd kernels are bounded \cite{Dav91,DS91}; see \cite[p.~3]{JNT18}. For general measures and $d\ge3$ we have found no reference for Theorem~\ref{thm:riesz}."""),
(r"""\bibitem{MP95}
P.~Mattila and D.~Preiss,""",
 r"""\bibitem{MMV96}
P.~Mattila, M.~S.~Melnikov and J.~Verdera, \emph{The Cauchy integral, analytic capacity, and uniform rectifiability}, Ann. of Math. (2) \textbf{144} (1996), no.~1, 127--136.

\bibitem{MP95}
P.~Mattila and D.~Preiss,"""),
(r"""the proof of Theorem~\ref{thm:riesz} without a corona decomposition, and its statement for $d\ge3$;""",
 r"""the proof of Theorem~\ref{thm:riesz} without a corona decomposition, and its statement for general measures if $d\ge3$;"""),
# 6 one third
(r"""Up to an error of the size $\Lambda^2\nu(\R^d)$ one may replace the integrand by its symmetrization over the three points.""",
 r"""Up to an error of the size $\Lambda^2\nu(\R^d)$ it is one third of the integral of the symmetrization over the three points."""),
# 7 the adjoint in the T1 theorem
(r"""As $K$ is odd, $\int_QT_{K,\delta}(\one_Q\mu)\,d\mu=0$ for every cube $Q$; this is the weak boundedness. The second hypothesis is that $T_{K,\delta}1$ belongs to $\mathrm{BMO}$ uniformly in $\delta$, that is,""",
 r"""As $K$ is odd, $\int_QT_{K,\delta}(\one_Q\mu)\,d\mu=0$ for every cube $Q$; this is the weak boundedness. The second hypothesis is that $T_{K,\delta}1$ and $T_{K,\delta}^*1=-T_{K,\delta}1$ belong to $\mathrm{BMO}$ uniformly in $\delta$, that is,"""),
# 8 b>1
(r"""let $\rho>0$, $b\ge1$, and let $\phi\colon(0,\infty)\to[0,1]$""",
 r"""let $\rho>0$, $b>1$, and let $\phi\colon(0,\infty)\to[0,1]$"""),
# 9 the two factors of I_1
(r"""is an integral of a product of two averages of degree one with the base point $x$, so $|I_1|\le C\int|V_j^*|^2\,d\nu$.""",
 r"""is an integral of a product of two averages of degree one with the base point $x$, because the restrictions of $\varrho'$ and $H$ to $(0,\infty)$ are multiples of functions in $\cH$. So $|I_1|\le C\int|V_j^*|^2\,d\nu$."""),
# 10 Section 8
(r"""\section{What remains open}\label{s:open}

As of 22 December 2026 we know of no proof of (iii)$\Rightarrow$(ii) or of (ii)$\Rightarrow$(i) for any $s\in(1,d)$ that does not go through (iv). The proofs above start from the positivity of the symmetrized Riesz kernel, and this fails for $s>1$ \cite{Far99,MPV05}.""",
 r"""\section{The case \texorpdfstring{$s>1$}{s>1}}\label{s:open}

In this paper we do not treat the implications (iii)$\Rightarrow$(ii) and (ii)$\Rightarrow$(i) for $1<s<d$. The proofs above start from the positivity of the symmetrized Riesz kernel, and this fails for $s>1$ \cite{Far99,MPV05}."""),
]
for old,new in F:
    assert s.count(old)==1,(s.count(old),old[:80])
    s=s.replace(old,new)
open(dst,'w',encoding='utf-8').write(s)
print(len(F),'replacements')
