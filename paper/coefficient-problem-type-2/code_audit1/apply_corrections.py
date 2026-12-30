# Curated by Paata Ivanisvili
# Applies the corrections of n142_AUDIT_paper_T2_1.md (issues 1-10; with --optional also O1-O3) to a COPY of main.tex
# (md5 5a83b8d0b8708a9cc6ef71195bc308c5). Usage: python3 apply_corrections.py main.tex out.tex [--optional]
import sys,hashlib
src,out=sys.argv[1:3]; opt='--optional' in sys.argv
t=open(src,encoding='utf-8').read()
assert hashlib.md5(t.encode()).hexdigest()=='5a83b8d0b8708a9cc6ef71195bc308c5','other version of main.tex'
def rep(tag,a,b):
    global t
    assert t.count(a)==1,(tag,t.count(a),a[:70]); t=t.replace(a,b); print('ok',tag)
rep('1a',r'''The next result shows that (a) of Theorem~\ref{t:ell} is not true for all bodies with the dual condition, not even for bodies for which $L(K)$ is bounded.''',
r'''The next result shows that the type~$2$ constant cannot be omitted in (a) of Theorem~\ref{t:ell}: the condition $d(K)\ge c$ alone does not give an ellipsoid $\cE\subset K$ with $d(\cE)\ge c'$, where $c'>0$ depends only on $c$. This is so even for bodies for which $L(K)$ is bounded.''')
rep('1b',r'''We show by an example that not all bodies with the dual condition contain such ellipsoids.''',
r'''We show by an example that without the hypothesis on the type this is not true with constants that do not depend on the dimension.''')
rep('2',r'''Schechtman, Tomczak-Jaegermann and Vershynin \cite[Theorem~7]{STV} consider operators from $\ell^2_m$ into a space of type~$p$ with a lower estimate for the Gaussian mean of the norm (for equal weights), as in Lemma~\ref{l:gauss} below, and find a lower estimate by the norm of weak $\ell_p$ on a set of coordinates of proportional size.''',
r'''Under this hypothesis the problem was solved for a set of indices of proportional size. Let $\K=\R$ and $J=\{1,\dots,m\}$. By Lemma~\ref{l:gauss} below, for equal weights, the operator $T\colon\ell^2_m\to Z$, $Te_j=6c^{-2}x_j$, satisfies $\E\|\sum_jg_jTe_j\|\ge m^{1/2}$. So by a theorem of Rudelson and Vershynin on operators into spaces of type~$2$ \cite[Theorem~1.5]{RV} there is a set $\sigma\subset J$ of at least $c_1m$ indices with $\|\sum_{j\in\sigma}y_jx_j\|\ge c_1|y|$ for all $y\in\R^\sigma$, where $c_1>0$ depends only on $c$ and $\tau(Z)$. Hence for $|a|\le1$ there is even $F\in X$ with $x_j(F)=a_j$ for all $j\in\sigma$ and $\|F\|\le2/c_1$. An earlier theorem of this kind, for spaces of type~$p$ and with the norm of weak $\ell_p$, is due to Schechtman, Tomczak-Jaegermann and Vershynin \cite[Theorem~7]{STV}.''')
rep('3',r'''The tools, Gaussian averages, a minimax argument for quadratic forms and Bang's choice of signs, are standard; bounds for $2$-summing norms by Gaussian averages in spaces of type~$2$ are classical. As far as we know, Theorems~\ref{t:main}, \ref{t:ell} and \ref{t:infl} are new; only a short search was made.''',
r'''The tools, Gaussian averages, a minimax argument for quadratic forms and Bang's choice of signs, are standard. The last statement of Proposition~\ref{p:form}, and so Theorem~\ref{t:ell}(a), is a combination of Lemma~\ref{l:gauss} with known facts. Let $u\colon\ell^2_m\to Z$ be linear. By the definition of the $2$-summing norm, $\pi_2(u^*)^2$ is the supremum of $\sum_j\beta(ue_j,ue_j)$ over all positive forms $\beta$ of finite rank on $Z$ with $\beta(w,w)\le\|w\|^2$, and $\E\|\sum_jg_jue_j\|\le\tau(Z)\,\pi_2(u^*)$; see \cite[Theorem~12.2(i)]{TJ}, where second moments are used. One takes $ue_j=q_j^{1/2}x_j$ and applies the minimax theorem. We give a complete proof, because we also need the second condition in \eqref{eq:form}. As far as we know, Theorems~\ref{t:main} and~\ref{t:infl} and the use of Theorem~\ref{t:ell}(a) for the coefficient problem are new; only a short search was made.''')
rep('2,3 bib',r'''\bibitem{STV}''',r'''\bibitem{RV}
M.~Rudelson, R.~Vershynin, \emph{Combinatorics of random processes and sections of convex bodies}, Ann. of Math. (2) \textbf{164} (2006), no.~2, 603--648.

\bibitem{STV}''')
rep('3 bib',r'''\end{thebibliography}''',r'''\bibitem{TJ}
N.~Tomczak-Jaegermann, \emph{Banach--Mazur distances and finite-dimensional operator ideals}, Pitman Monographs and Surveys in Pure and Applied Mathematics \textbf{38}, Longman Scientific \& Technical, Harlow, 1989.

\end{thebibliography}''')
rep('4',r'''is in Ball's proof of the plank theorem for infinitely many planks \cite[Section~3]{Ball}.''',
r'''is in Ball's proof of the plank theorem for infinitely many planks \cite[Section~3]{Ball}. For $X=C(T)$ Nazarov \cite[Part~3]{Na} overcomes the same difficulty in another way, by a weighted sum of functionals.''')
rep('5',r'''and for some classes of lattices, of $C^*$-algebras and of spaces of vector-valued functions \cite{MM}.''',
r'''and for some classes of lattices, of $C^*$-algebras and of spaces of vector-valued functions \cite{MM}. For Bessel systems in $L^2$ it is also true for the space of uniformly convergent Fourier series and for other spaces in which the bounded functions can be approximated \cite[Corollary~4]{CPU}, and for $H^\infty$ and the disc algebra \cite{HI}.''')
rep('5 bib',r'''\bibitem{dLKK}''',r'''\bibitem{HI}
Curated by Paata Ivanisvili, \emph{On the largeness of $H^\infty$ in $H^2$: an answer to a question of Nazarov}, companion preprint, version~2.1, 2026.

\bibitem{dLKK}''')
rep('6',r'''Such spaces are not in the classes above: UMD spaces and $2$-uniformly convex spaces are reflexive, and a nonreflexive space of type~$2$ does not embed into a space of cotype~$2$ by the theorem of Kwapie\'n. (A $2$-uniformly PL-convex space has cotype~$2$, as one sees by iterating the definition.) It does not embed''',
r'''If the span $Z$ of a system in $X^*$ is not reflexive, then $Z$ is not in the classes above: UMD spaces and $2$-uniformly convex spaces are reflexive, and a nonreflexive space of type~$2$ does not embed into a space of cotype~$2$ by the theorem of Kwapie\'n. This excludes the subspaces of $L^1$, the $2$-uniformly PL-convex spaces, which have cotype~$2$, as one sees by iterating the definition, and the lattices and $C^*$-algebras of \cite{MM}, for which $Z$ embeds into a space of cotype~$2$. A nonreflexive space of type~$2$ does not embed''')
rep('7',r'''Here $K$ is the set of the coefficients of the bounded functions with respect to the first $m$ trigonometric functions, and $L(K)\le C$ is a theorem of Nazarov.''',
r'''Here $K$ is the set of the coefficients of the functions $f$ with $\|f\|_\infty\le1$ with respect to the first $m$ trigonometric functions, and $L(K)\le C$ is a theorem of Nazarov.''')
rep('8',r'''(3) Are the hypotheses on the influences in Theorem~\ref{t:infl} necessary? That is, is there''',r'''(3) Can the hypotheses on the influences in Theorem~\ref{t:infl} be omitted? That is, is there''')
rep('9',r'''if the influence of each sign on the other coordinates is bounded in $\ell^1$; here $\gamma>0$ depends only on this bound.''',
r'''if the influence of each sign on the other coordinates, relative to the numbers $a_i$, is bounded in $\ell^1$; here $\gamma>0$ depends only on this bound.''')
rep('10',r'''(This is the contraction principle \cite[Theorem~4.12]{LT}.)''',r'''(This is the main step in the proof of the contraction principle \cite[Theorem~4.12]{LT}.)''')
if opt:
    rep('O1',r'''because a space of type~$2$ does not contain $\ell^1$.''',
r'''because a space of type~$2$ does not contain $\ell^1$. There are such systems with \eqref{eq:B} and \eqref{eq:D}: let $Z_0$ be separable, let $(w_k)$ be a dense sequence in its unit ball, let $X$ be the $\ell^2$-sum of $Z_0^*$ and $\ell^2$, and let $x_{2k-1}(f,h)=2^{-k-1}f(w_k)+\frac12h_k$ and $x_{2k}(f,h)=2^{-k-1}f(w_k)-\frac12h_k$. Then $c=\frac12$, and $Z$ is the $\ell^2$-sum of $Z_0$ and $\ell^2$.''')
    rep('O2',r'''So $d(K)\ge0.6$. Nazarov's theorem for bounded functions \cite[Part~2]{Na} gives $L(K)\le C$.''',
r'''So $d(K)\ge0.6$. Nazarov's theorem for bounded functions \cite[Part~2]{Na} gives $L(K)\le5\beta^{-2}<7$, where $\beta=\min_j\|\psi_j\|_1=2\sqrt2/\pi$.''')
    rep('O3',r'''By induction $x_l\le\prod_{i\ne l}(1+I_{li})\le e^r$ for all $l$.''',
r'''By induction $x_l\le\prod_{i\ne l}(1+I_{li})\le e^r$ for all $l$. (By the inequality between the arithmetic and the geometric mean one can replace $e^r$ by $(1+\frac r{m-1})^{m-1}$ here and in the theorem, if $m\ge2$.)''')
open(out,'w',encoding='utf-8').write(t); print('written',out)
