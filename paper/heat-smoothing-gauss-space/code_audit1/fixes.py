# Curated by Paata Ivanisvili
# replacement texts of paper audit 1 (N213, main.tex md5 1aee0571...), applied to a scratch copy only
import hashlib
s=open('orig.tex',encoding='utf8').read()
assert hashlib.md5(open('orig.tex','rb').read()).hexdigest()=='1aee0571cd15b8e3e5694af460f46137'
F=[]
def r(tag,old,new):
    global s
    assert s.count(old)==1,(tag,s.count(old)); s=s.replace(old,new); F.append((tag,old,new))
# 1 Janson, Lieb, Hu
r('1',r"""The first inequality in \eqref{eq:sandwich} is related to the complex hypercontractivity of Weissler \cite{Wei79} and Janson \cite{Jan97}.""",
r"""The first inequality in \eqref{eq:sandwich} is a case of complex hypercontractivity, which goes back to Weissler \cite{Wei79}. It is contained in a theorem of Janson on linear maps between complexified Gaussian Hilbert spaces \cite[Theorem~2]{Jan97}, see also Lieb \cite{Lie90}: for the map $x_j\mapsto e^{-\frac p2\tau}\zeta_j$ the condition of Janson is $A+(p-1)B\le e^{p\tau}$, and this is Bernoulli's inequality $1+\frac p2(e^{2\tau}-1)\le e^{p\tau}$. We give a direct proof, which includes the torus. It is a computation along the heat flow, like Hu's version of Janson's proof \cite[Section~7.1]{Hu16}.""")
# 2 the measures w_tau
r('2a',r"""because in $L^2(w_\tau)$ the functions $H_\alpha(\zeta)$ are orthogonal with norms $(\alpha!)^{1/2}e^{|\alpha|\tau}$.""",
r"""because in $L^2(w_\tau)$ the functions $H_\alpha(\zeta)$ are orthogonal with norms $(\alpha!)^{1/2}e^{|\alpha|\tau}$; this is a theorem of van Eijndhoven and Meyers \cite{EM90}.""")
r('2b',r"""The use of the central limit theorem in Remark~\ref{rem:transfer} is as in \cite{EI23,HI26}.""",
r"""The measure $w_\tau$ is the law of $X\cosh s+iY\sinh s$, where $X$, $Y$ are independent with law $\gamma$ and $e^{2\tau}=\cosh 2s$. Complex Gaussian vectors of this kind were used recently for the opposite question, in the proofs of the Bernstein--Markov inequalities for polynomials of degree at most $d$ and $p\ge2$, see \cite{Iva26} and Chen, Chewi, Lu and Zhang \cite[Section~4]{CCLZ26}. The use of the central limit theorem in Remark~\ref{rem:transfer} is as in \cite{EI23,HI26}.""")
# 3 the source of the problem, bounds from complex hypercontractivity
r('3a',r"""in \cite[Conjecture~1.1]{HMO17} it is stated for all $1<p<\infty$.""",
r"""in \cite[Conjecture~1.1]{HMO17} it is stated for all $1<p<\infty$; see also Ivanisvili and Nazarov \cite[Section~1.3]{IN22}.""")
r('3b',r"""in place of $t$, see \cite[Lemma~5.4]{MN14}. Cortooms""",
r"""in place of $t$, see \cite[Lemma~5.4]{MN14}. For $2<p<4+2\sqrt2$ complex hypercontractivity gives more, namely $\min\{t,t^{1/\beta_p}\}$ in place of $t$ with $\beta_p=\frac2\pi\arcsin\frac{2\sqrt{p-1}}p>\frac12$, see Eskenazis and Ivanisvili \cite[Theorem~11]{EI20} and Ivanisvili and Nazarov \cite[Corollary~1.1]{IN22}. Cortooms""")
# 4 what is open
r('4',r"""It is also open which constants are best for a fixed dimension or a fixed $d$. For $d=1$ better constants than $\frac2p$ are known: \cite[Theorem~1.2]{HMO17} gives $\frac{2(p-1)}{p^2-2p+2}$ in place of $\frac{2d}p$ in the lower bound for $\|Nf\|_p$.""",
r"""It is also open which constant is best in Theorem~\ref{thm:gauss} for a fixed $d$, and in Theorem~\ref{thm:flat} for a fixed dimension. (In Gauss space the constant $\frac2p$ is best possible for all $d$ together in every fixed dimension, by Theorem~\ref{thm:gauss}(a), (c).) For $d=1$ better constants than $\frac2p$ are known: \cite[Theorems~1.2 and~1.6]{HMO17} give $\frac{2(p-1)}{p^2-2p+2}$ in place of $\frac{2d}p$ in Theorem~\ref{thm:gauss}(a), (b).""")
# 5 exponents below 2
i=s.index(r"\emph{Exponents below $2$.}"); j=s.index(r"\end{remark}",i); old=s[i:j]
r('5',old,r"""\emph{Exponents below $2$.} Let $1<p<2$, so $r=p'>2$. Lemmas~\ref{lem:upper} and~\ref{lem:decay} hold without change, and Lemma~\ref{lem:lower} holds with $e^{-\frac r2\tau N}$ in place of $e^{-\frac p2\tau N}$, by the same computation. But in Lemma~\ref{lem:key} the function $(1-\frac r2)\log(|K_0|^2+\eps)$ is no longer plurisubharmonic, and this cannot be repaired. Indeed, if Theorem~\ref{thm:conv} were true in all dimensions for some $r>2$, then we would get \eqref{eq:HS} in Gauss space for $p=r'$ with $c_p=\frac2r$, as in Section~\ref{ss:scalar}, and this is false by \cite{HI26}. So for every $r>2$ Theorem~\ref{thm:conv} is false in some dimension. For $1<p<2$ what remains true is the dual statement in Corollary~\ref{cor:dual}. For $p=r=2$ the formulas hold with equality, and $\cN_\tau^*(f)=\|e^{-\tau N}f\|_2$ in both cases.
""")
# 6 best constant in the corollary
r('6',r"""The constant $\frac2{q'}=\frac{2(q-1)}q$ is best possible, already for $n=1$. If""",
r"""The constant $\frac2{q'}=\frac{2(q-1)}q$ is best possible for all $d$ together, already for $n=1$. If""")
# 7 constants
r('7',r"""Constants never depend on $n$ or on $\cH$, unless we say so.""",
r"""The constants in the theorems do not depend on $n$ or on $\cH$. In the proofs in Sections~\ref{sec:notation}--\ref{sec:conv} the dimension $n$ is fixed, and auxiliary constants may depend on it.""")
# 8 q = 2
r('8',r"""By duality Theorem~\ref{thm:gauss} is a statement on exponents $q\le2$, where \eqref{eq:HS} is false.""",
r"""By duality Theorem~\ref{thm:gauss} is also a statement on the exponents $q\le2$, although \eqref{eq:HS} is false for $q<2$.""")
# 9 scalar functions
r('9',r"""In Sections~\ref{sec:notation}--\ref{sec:conv} all functions are scalar, $1<r<2$ and $p=\frac r{r-1}$.""",
r"""In Sections~\ref{sec:notation}, \ref{sec:ends}, \ref{ss:scalar}, \ref{sec:second} and~\ref{sec:conv} all functions are scalar, $1<r<2$ and $p=\frac r{r-1}$.""")
# 10 flat space
r('10a',r"""Bounds as in Theorem~\ref{thm:flat}(b), with a constant that may depend on $n$, are due to Planchon \cite{Pla00} for $p>2$ and to Danchin \cite[Lemma~A.5]{Dan01} for $1<p<2$; see Li \cite{Li13} for further results and references.""",
r"""Bounds as in Theorem~\ref{thm:flat}(b), with a constant that may depend on $n$, are due to Planchon \cite{Pla00} for $p>2$ and, for frequencies in an annulus, to Danchin \cite[Lemma~A.5]{Dan01} for $1<p<2$; see Li \cite{Li13} for further results and references.""")
r('10b',r"""On a proper subspace such an interpolation is not available in general.""",
r"""On a proper subspace such an interpolation is not available in general; Li and Sire \cite[Remark~4.2]{LS23} discuss this difficulty and prove such bounds on the torus with constants that depend on the dimension.""")
# 11 Jackson inequalities
r('11a',r"""This is the last line of Corollary~\ref{cor:dual}. (iii)""",
r"""This is the last line of Corollary~\ref{cor:dual}. That an inequality of this kind is equivalent to a lower bound for $\|Nf\|_{q'}$ is noted in \cite[Section~1]{HI26}. (iii)""")
r('11b',r"""For $2<q<\infty$ no such constant exists. Indeed, for the exponent""",
r"""For $2<q<\infty$ no such constant exists, see \cite[Theorem~1]{HI26a}. This also follows from \cite{HI26}: for the exponent""")
# 12 positivity
r('12a',r"""For large $R$ and all $\tau\in I$ it is positive; this will also follow from \eqref{eq:limit}.""",
r"""It is positive for all $R\ge2$ and $\tau\in I$: the function $K(\zeta)=\overline{f(\bar\zeta)}$ is holomorphic and equal to $\overline f$ on $M$, so $\ell_R(K)>0$.""")
r('12b',r"""Let $R$ be so large that $\cN^*_{\tau,R}(f)>0$ on $I$, and let""",r"""Let $R\ge2$ and""")
r('12c',r"""There is a polynomial $K$ with $\ell(K)\ne0$, so $\cN_\tau^*(f)>0$.""",r"""For $K(\zeta)=\overline{f(\bar\zeta)}$ we have $\ell(K)=\int_M|f|^2d\mu>0$, so $\cN_\tau^*(f)>0$.""")
# 13 title
r('13',r"""\emph{Sur un in\'egalit\'e de type Poincar\'e}""",r"""\emph{Sur une in\'egalit\'e de type Poincar\'e}""")
# 14 AIM, MN
r('14a',r"""asked, for real functions on the Hamming cube""",r"""asked, for scalar functions on the Hamming cube""")
r('14b',r"""is its weaker form $\|Nf\|_p\ge c_pd\|f\|_p$. We prove""",r"""is its weaker form $\|Nf\|_p\ge c_pd\|f\|_p$. (The list has the powers $x^k$ in place of the Hermite polynomials; this is corrected in the remarks there.) We prove""")
# 15 Cortooms
r('15',r"""in a more precise form with an error term for each $d$. We give""",r"""in a more precise form with an error term for each $d$ (the theorem there is on the cube, and its proof starts on the Gaussian line). We give""")
# bibliography
def bib(before,new):
    global s
    assert s.count(before)==1,before; s=s.replace(before,new+"\n\n"+before)
bib(r"\bibitem[CGR10]",r"""\bibitem[CCLZ26]{CCLZ26} F.~Chen, S.~Chewi, J.~Lu, M.~S.~Zhang, \emph{Sharp Gaussian divergence and Bernstein--Markov inequalities}, preprint, 26~September 2026, arXiv:2609.32851.""")
bib(r"\bibitem[EI23]",r"""\bibitem[EI20]{EI20} A.~Eskenazis, P.~Ivanisvili, \emph{Polynomial inequalities on the Hamming cube}, Probab.\ Theory Related Fields \textbf{178} (2020), no.~1--2, 235--287; arXiv:1902.02406 (numbers of the arXiv version).""")
bib(r"\bibitem[HI26]",r"""\bibitem[EM90]{EM90} S.~J.~L.~van Eijndhoven, J.~L.~H.~Meyers, \emph{New orthogonality relations for the Hermite polynomials and related Hilbert spaces}, J.\ Math.\ Anal.\ Appl.\ \textbf{146} (1990), no.~1, 89--98.""")
bib(r"\bibitem[HMO17]",r"""\bibitem[HI26a]{HI26a} S.~Heilman, P.~Ivanisvili (curators), \emph{Markov--Bernstein inequalities and heat smoothing below $L^2$}, online note, 18~November 2026, \url{https://paatai.github.io/ai-proofs/markov-bernstein-heat-smoothing-below-L2/markov-bernstein-heat-smoothing-below-L2.pdf}.""")
bib(r"\bibitem[IA]",r"""\bibitem[Hu16]{Hu16} Y.~Hu, \emph{Analysis on Gaussian spaces}, World Scientific, Hackensack, NJ, 2016.""")
bib(r"\bibitem[Jan97]",r"""\bibitem[IN22]{IN22} P.~Ivanisvili, F.~Nazarov, \emph{On Weissler's conjecture on the Hamming cube I}, Int.\ Math.\ Res.\ Not.\ IMRN \textbf{2022}, no.~9, 6991--7020; arXiv:1907.11359.

\bibitem[Iva26]{Iva26} P.~Ivanisvili (curator), \emph{A covariance proof of Gaussian Markov--Bernstein inequalities for $p\ge2$}, online note, 18~September 2026, \url{https://paatai.github.io/sharp-markov-bernstein-gauss.pdf}.""")
bib(r"\bibitem[Mey84]",r"""\bibitem[Lie90]{Lie90} E.~H.~Lieb, \emph{Gaussian kernels have only Gaussian maximizers}, Invent.\ Math.\ \textbf{102} (1990), no.~1, 179--208.

\bibitem[LS23]{LS23} D.~Li, Y.~Sire, \emph{Remarks on the Bernstein inequality for higher order operators and related results}, Trans.\ Amer.\ Math.\ Soc.\ \textbf{376} (2023), no.~2, 945--967; arXiv:2109.07952 (numbers of the arXiv version).""")
open('main.tex','w',encoding='utf8').write(s)
print(len(F),'replacements applied')
