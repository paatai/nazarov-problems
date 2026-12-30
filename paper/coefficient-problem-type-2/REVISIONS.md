Curated by Paata Ivanisvili

# REVISIONS: "The coefficient problem for Banach spaces whose dual has type 2"

## Version 1.1, 30 December 2026: both paper audits merged, Section 7.2 added

Old version: draft 1, `main.tex` md5 5a83b8d0b8708a9cc6ef71195bc308c5 (commit bbf0e40f6). New version: md5 d65f4b537d02e35be2145ce7e6ef1dbd. Every old text below occurs exactly once in draft 1. A1 = audit 1, A2 = audit 2, addition = the text for Section 7.2 (`merge/coefficient-problem-type-2/THEOREM7_ADDITION.md` in the exchange, md5 a101694f76c7457fa5dea972c749dca7). No number of a statement or of an equation has changed; new are Section 7.2 and Proposition 7.1.

### F0 (merger): date line

Old:

```latex
\date{Version 1.0, 30 December 2026}
```

New:

```latex
\date{Version 1.1, 30 December 2026}
```

### F1 (A1 issue 1): abstract

Old:

```latex
We show by an example that not all bodies with the dual condition contain such ellipsoids.
```

New:

```latex
We show by an example that without the hypothesis on the type this is not true with constants that do not depend on the dimension.
```

### F2 (A2 issue 1, A1 issue 9): abstract, last sentence

Old:

```latex
if the influence of each sign on the other coordinates is bounded in $\ell^1$; here $\gamma>0$ depends only on this bound.
```

New:

```latex
if the influences of each sign on the other coordinates, divided by the numbers $a_i$, have a bounded sum; here $\gamma>0$ depends only on this bound.
```

### F3 (A2 option 2): Section 1.2, after Theorem 3

Old:

```latex
with $36\,\tau(h_K)^2$ in place of $72\,\tau(h_K)$.
```

New:

```latex
with $36\,\tau(h_K)^2$ in place of $72\,\tau(h_K)$, which is better only for $\tau(h_K)<2$.
```

### F4 (A1 issue 1): Section 1.2, before Proposition 5

Old:

```latex
The next result shows that (a) of Theorem~\ref{t:ell} is not true for all bodies with the dual condition, not even for bodies for which $L(K)$ is bounded.
```

New:

```latex
The next result shows that the type~$2$ constant cannot be omitted in (a) of Theorem~\ref{t:ell}: the condition $d(K)\ge c$ alone does not give an ellipsoid $\cE\subset K$ with $d(\cE)\ge c'$, where $c'>0$ depends only on $c$. This is so even for bodies for which $L(K)$ is bounded.
```

### F5 (A1 issue 7): Section 1.2, after Proposition 5

Old:

```latex
Here $K$ is the set of the coefficients of the bounded functions with respect to
```

New:

```latex
Here $K$ is the set of the coefficients of the functions $f$ with $\|f\|_\infty\le1$ with respect to
```

### F6 (A2 option 1): Theorem 6(a), statement

Old:

```latex
then some $v\in\lambda K$ has $|v_i|\ge e^{-r}a_i$ for all $i$.
```

New:

```latex
then some $v\in\lambda K$ has $|v_i|\ge\frac1{1+r}\,a_i$ for all $i$.
```

### F7 (A2 issue 5; addition, Edit 3): Section 1.2, after Theorem 6

Old:

```latex
in which the cube is replaced by a Euclidean ball (Remark~\ref{r:ball}).
```

New:

```latex
in which the cube is replaced by a Euclidean ball (Remark~\ref{r:ball}). For matrices $A$ and the cube see also S.~M.~Rump's work on the sign-real spectral radius, where vectors $x\ne0$ with $|(Ax)_i|\ge\gamma|x_i|$ for all $i$ are constructed \cite[Lemma~2.1]{Ru}, and \cite[Theorem~1.4]{Zh}, where Ball's plank theorem is applied to the cube. Another statement for all bodies, on the functionals that separate a multiple $\Lambda K$ of $K$ from the solutions, is in Section~\ref{ssec:balance}; it is elementary.
```

### F8 (A2 issue 3, A1 issue 5): Section 1.3, first sentence

Old:

```latex
Positive answers without a loss were known in the following cases.
```

New:

```latex
Positive answers without a loss were known, among others, in the following cases.
```

### F8b (A1 issue 5, A2 issue 3): Section 1.3, first paragraph

Old:

```latex
and for some classes of lattices, of $C^*$-algebras and of spaces of vector-valued functions \cite{MM}.
```

New:

```latex
and for some classes of lattices, of $C^*$-algebras and of spaces of vector-valued functions \cite{MM}. For Bessel systems in $L^2$ it is also true for the space of uniformly convergent Fourier series and for other spaces in which the bounded functions can be approximated in $L^2$ at a controlled cost \cite[Corollary~4]{CPU}, and for $H^\infty$ and the disc algebra \cite{HI}.
```

### F9 (A2 issue 2): Section 1.3, second paragraph

Old:

```latex
The bounds of \cite[Corollary~4]{MM} for bodies as in Corollary~\ref{c:examples}(b) contain in addition a power of $\ln(em)$.
```

New:

```latex
For bodies as in Corollary~\ref{c:examples}(b) the bound by the constant of $K$-convexity in \cite[Corollary~4]{MM} has the order $c^{-4}(\ln2N)^{1/2}(\ln(em))^{1/2}$; so it contains in addition a power of $\ln(em)$. The bound $C\,c^{-6}\ln(em)$ for all bodies does not contain $N$; for fixed $c$ it is better than Corollary~\ref{c:examples}(b) if $\ln2N$ is large compared with $(\ln(em))^2$.
```

### F10 (A1 issue 6): Section 1.3, nonreflexive spaces

Old:

```latex
Such spaces are not in the classes above: UMD spaces and $2$-uniformly convex spaces are reflexive, and a nonreflexive space of type~$2$ does not embed into a space of cotype~$2$ by the theorem of Kwapie\'n. (A $2$-uniformly PL-convex space has cotype~$2$, as one sees by iterating the definition.) It does not embed
```

New:

```latex
If the span $Z$ of a system in $X^*$ is not reflexive, then $Z$ is not in the classes of \cite[Theorem~5]{CPU} and \cite{MM} that are named above: UMD spaces and $2$-uniformly convex spaces are reflexive, and a nonreflexive space of type~$2$ does not embed into a space of cotype~$2$ by the theorem of Kwapie\'n. This excludes the subspaces of $L^1$, the $2$-uniformly PL-convex spaces, which have cotype~$2$, as one sees by iterating the definition, and the lattices and $C^*$-algebras of \cite{MM}, for which $Z$ embeds into a space of cotype~$2$. A nonreflexive space of type~$2$ does not embed
```

### F11 (A1 issue 2, A2 issue 4): Section 1.3, related results

Old:

```latex
Schechtman, Tomczak-Jaegermann and Vershynin \cite[Theorem~7]{STV} consider operators from $\ell^2_m$ into a space of type~$p$ with a lower estimate for the Gaussian mean of the norm (for equal weights), as in Lemma~\ref{l:gauss} below, and find a lower estimate by the norm of weak $\ell_p$ on a set of coordinates of proportional size.
```

New:

```latex
Under this hypothesis known theorems solve the problem for a set of indices of proportional size. Let $\K=\R$ and $J=\{1,\dots,m\}$. By Lemma~\ref{l:gauss} below, for equal weights, the operator $T\colon\ell^2_m\to Z$, $Te_j=6c^{-2}x_j$, satisfies $\E\|\sum_jg_jTe_j\|\ge m^{1/2}$. So there is a set $\sigma\subset J$ of at least $c_1m$ indices with $\|\sum_{j\in\sigma}y_jx_j\|\ge c_1|y|$ for all $y\in\R^\sigma$, where $c_1>0$ depends only on $c$ and $\tau(Z)$. This follows from a remark of Schechtman, Tomczak-Jaegermann and Vershynin on spaces whose dual has cotype~$2$ \cite[remark after Theorem~7]{STV}, because the dual of a space of type~$2$ has cotype~$2$, and also from a theorem of Rudelson and Vershynin on operators into spaces of type~$2$ \cite[Theorem~1.5]{RV}. (For spaces of type~$p$ there is a lower estimate by the norm of weak $\ell_p$ \cite[Theorem~7]{STV}.) Hence for $|a|\le1$ there is even $F\in X$ with $x_j(F)=a_j$ for all $j\in\sigma$ and $\|F\|\le2/c_1$.
```

### F12 (A1 issue 3): Section 1.3, what is new

Old:

```latex
The tools, Gaussian averages, a minimax argument for quadratic forms and Bang's choice of signs, are standard; bounds for $2$-summing norms by Gaussian averages in spaces of type~$2$ are classical. As far as we know, Theorems~\ref{t:main}, \ref{t:ell} and \ref{t:infl} are new; only a short search was made.
```

New:

```latex
The tools, Gaussian averages, a minimax argument for quadratic forms and Bang's choice of signs, are standard. The last statement of Proposition~\ref{p:form}, which together with Lemma~\ref{l:gauss} gives Theorem~\ref{t:ell}(a), is a combination of known facts. Let $u\colon\ell^2_m\to Z$ be linear. By the definition of the $2$-summing norm, $\pi_2(u^*)^2$ is the supremum of $\sum_j\beta(ue_j,ue_j)$ over all positive forms $\beta$ of finite rank on $Z$ with $\beta(w,w)\le\|w\|^2$, and $\E\|\sum_jg_jue_j\|\le\tau(Z)\,\pi_2(u^*)$; see \cite[Theorem~12.2(i)]{TJ}, where second moments are used. One takes $ue_j=q_j^{1/2}x_j$ and applies the minimax theorem. We give a complete proof, because we also need the second condition in \eqref{eq:form}. As far as we know, Theorems~\ref{t:main} and~\ref{t:infl} and the use of Theorem~\ref{t:ell}(a) for the coefficient problem are new; only a short search was made.
```

### F13 (A1 issue 10): Section 2, proof of Lemma 2.1

Old:

```latex
(This is the contraction principle \cite[Theorem~4.12]{LT}.)
```

New:

```latex
(This is the main step in the proof of the contraction principle \cite[Theorem~4.12]{LT}.)
```

### F14 (A1 issue 4): Section 4, last paragraph

Old:

```latex
is in Ball's proof of the plank theorem for infinitely many planks \cite[Section~3]{Ball}.
```

New:

```latex
is in Ball's proof of the plank theorem for infinitely many planks \cite[Section~3]{Ball}. For $X=C(T)$ Nazarov \cite[Part~3]{Na} overcomes the same difficulty in another way, by a weighted sum of functionals.
```

### F15 (addition, Edit 1): Section 7, headings

Old:

```latex
\section{Maps with bounded influences}\label{sec:infl}

\begin{proof}[Proof of Theorem~\ref{t:infl}]
```

New:

```latex
\section{Two results for all bodies}\label{sec:infl}

\subsection{Maps with bounded influences}
\begin{proof}[Proof of Theorem~\ref{t:infl}]
```

### F16 (A2 option 1): Section 7.1, proof of Theorem 6

Old:

```latex
(a) \emph{An order of the indices.} We build a list of the indices from its end to its beginning. Suppose that the last places are occupied by the elements of a set $A$, and that numbers $x_i$ are defined for $i\in A$. For $l\notin A$ let $\Lambda_l(A)=1+\sum_{i\in A}I_{li}x_i$. The next index, which is placed before all elements of $A$, is an $l$ with the smallest value of $\Lambda_l(A)$, and we put $x_l=\Lambda_l(A)$. If $l'$ is another index outside of $A$, then
\[
\Lambda_{l'}(A\cup\{l\})=\Lambda_{l'}(A)+I_{l'l}\Lambda_l(A)\le\Lambda_{l'}(A)(1+I_{l'l}) .
\]
By induction $x_l\le\prod_{i\ne l}(1+I_{li})\le e^r$ for all $l$. So we have
\begin{equation}\label{eq:order}
x_l=1+\sum_{i\text{ after }l}I_{li}x_i,\qquad1\le x_l\le e^r .
\end{equation}

\emph{The choice of $t$.} Let $t=0$ at first. We go through the list from its beginning to its end. When it is the turn of $l$, we replace $t_l=0$ by $\pm e^{-r}x_l$, with the sign of the number $H_l(t)$ at this moment (with any sign if it is $0$). Then $|V_l(t)|=|t_l+H_l(t)|\ge e^{-r}x_l$ at this moment. The later steps do not change $t_l$, and by \eqref{eq:Dij} they change $H_l(t)$ by at most $\sum_{i\text{ after }l}I_{li}e^{-r}x_i$. So by \eqref{eq:order} at the end $|V_l(t)|\ge e^{-r}$ for all $l$, and $v=V(t)$ has the required property.

(b) By hypothesis $\sum_i|D_{ij}(t)|\le\Gamma/2$ for all $j$ and $t$. Let $0<\eps<2/\Gamma$ and $\Gamma/2<\alpha<1/\eps$. The function
\[
u(x)=\frac{x^2}{2\eps}\ \text{ for }|x|\le\eps,\qquad u(x)=|x|-\frac\eps2\ \text{ for }|x|\ge\eps,
\]
is convex and continuously differentiable, and $|u'|\le1$. Let $t$ be a maximum point of
\[
\Theta(t)=\sum_iu(V_i(t))-\frac\alpha2\sum_jt_j^2
\]
on $[-1,1]^m$. Suppose that $|V_j(t)|<\eps$ for some $j$. If $|t_j|=1$, then $t_j\,\partial\Theta/\partial t_j\ge0$ at the maximum point, that is,
\[
\alpha\le t_j\sum_iu'(V_i(t))D_{ij}(t)\le\sum_i|D_{ij}(t)|\le\frac\Gamma2,
\]
a contradiction. If $|t_j|<1$, we consider $\Theta$ as a function of $t_j$ alone. The $V_i$ are affine functions of $t_j$; so $u(V_i)$ is convex, and near the maximum point $u(V_j)=V_j^2/(2\eps)$ has the second derivative $1/\eps>\alpha$. So $\Theta$ is strictly convex near an interior maximum point, a contradiction. Hence $|V_i(t)|\ge\eps$ for all $i$. We let $\eps$ tend to $2/\Gamma$ and use that the cube is compact and $V$ is continuous.
```

New:

```latex
We show: \emph{if there are numbers $p_i>0$ and $R>0$ with
\begin{equation}\label{eq:weights}
\sum_ip_i|D_{ij}(t)|\le R\,p_j\qquad(1\le j\le m,\ t\in[-1,1]^m),
\end{equation}
then for some $t\in[-1,1]^m$ we have $|V_i(t)|\ge1/R$ for all $i$.} Let $0<\eps<1/R$ and $R<\alpha<1/\eps$. The function
\[
u(x)=\frac{x^2}{2\eps}\ \text{ for }|x|\le\eps,\qquad u(x)=|x|-\frac\eps2\ \text{ for }|x|\ge\eps,
\]
is convex and continuously differentiable, and $|u'|\le1$. Let $t$ be a maximum point of
\[
\Theta(t)=\sum_ip_i\,u(V_i(t))-\frac\alpha2\sum_jp_jt_j^2
\]
on $[-1,1]^m$. Suppose that $|V_j(t)|<\eps$ for some $j$. If $|t_j|=1$, then $t_j\,\partial\Theta/\partial t_j\ge0$ at the maximum point, that is,
\[
\alpha p_j\le t_j\sum_ip_i\,u'(V_i(t))D_{ij}(t)\le\sum_ip_i|D_{ij}(t)|\le R\,p_j,
\]
a contradiction. If $|t_j|<1$, we consider $\Theta$ as a function of $t_j$ alone. The $V_i$ are affine functions of $t_j$; so $u(V_i)$ is convex, and near the maximum point $p_j\,u(V_j)=p_jV_j^2/(2\eps)$ has the second derivative $p_j/\eps>\alpha p_j$. So $\Theta$ is strictly convex near an interior maximum point, a contradiction. Hence $|V_i(t)|\ge\eps$ for all $i$. We let $\eps$ tend to $1/R$ and use that the cube is compact and $V$ is continuous.

(a) Let $R>1+r$. The sums of the rows of the matrix $I=(I_{ij})$ are at most $1+r$. So the entries of $I^k$ are at most $(1+r)^k$, and the series $p_j=\sum_{k\ge0}R^{-k}\sum_i(I^k)_{ij}$ converge. We have $p_j\ge1$ and $\sum_ip_iI_{ij}=R(p_j-1)\le Rp_j$. By \eqref{eq:Dij} this gives \eqref{eq:weights}, and we find $v=V(t)$ with $|v_i|\ge1/R$ for all $i$. We let $R$ tend to $1+r$ and use the compactness of the cube again.

(b) By hypothesis $\sum_i|D_{ij}(t)|\le\Gamma/2$ for all $j$ and $t$. This is \eqref{eq:weights} with $p_i=1$ and $R=\Gamma/2$.
```

### F17 (addition, Edit 2, with three changes of the merger): Section 7.2 (new)

Old:

```latex
\section{Open questions}\label{sec:open}
```

New:

```latex
\subsection{Balancing separating functionals}\label{ssec:balance}
Let $K\subset B^m$ be compact, convex and symmetric, and suppose that no $v\in\Lambda K$ has $|v_j|\ge a_j$ for all $j$. Then separation gives one functional for every vector of signs, see below. The following elementary statement says that these functionals can be balanced.

\begin{proposition}\label{p:balance}
Let $\lambda_j(\sigma)>0$ for $\sigma\in\{-1,1\}^m$ and $1\le j\le m$. There are numbers $t(\sigma)\in[0,1]$, with $t(\sigma)=1$ for at least one $\sigma$, such that for every $j$
\[
\max_{\sigma:\,\sigma_j=1}t(\sigma)\lambda_j(\sigma)=\max_{\sigma:\,\sigma_j=-1}t(\sigma)\lambda_j(\sigma)=:g_j>0 .
\]
\end{proposition}

Let $w^\sigma=(\sigma_j\lambda_j(\sigma))_j$; this is one vector in every open orthant. The proposition says that the vectors $t(\sigma)w^\sigma$ lie in the box $\prod_j[-g_j,g_j]$, and that each of the $2m$ facets of the box contains at least one of them.

\begin{proof}
Let $p\ge1$. The convex hull of the vectors $(\sigma_j\lambda_j(\sigma)^p)_j$ contains $0$. Otherwise some $\xi\in\R^m$ would satisfy $\sum_j\xi_j\sigma_j\lambda_j(\sigma)^p>0$ for all $\sigma$; but this is false if $\sigma_j\xi_j\le0$ for all $j$. So there are $T_p(\sigma)\ge0$ with $\max_\sigma T_p(\sigma)=1$ and $\sum_\sigma T_p(\sigma)\sigma_j\lambda_j(\sigma)^p=0$ for all $j$. With $t_p(\sigma)=T_p(\sigma)^{1/p}$ this is
\[
\sum_{\sigma:\,\sigma_j=1}\bigl(t_p(\sigma)\lambda_j(\sigma)\bigr)^p=\sum_{\sigma:\,\sigma_j=-1}\bigl(t_p(\sigma)\lambda_j(\sigma)\bigr)^p\qquad(1\le j\le m).
\]
Each of the two sums is at least the $p$th power of its largest base and at most $2^{m-1}$ times this power. Hence the two largest bases differ at most by the factor $2^{(m-1)/p}$. We let $p$ tend to infinity along a sequence for which all $t_p(\sigma)$ converge, and call the limits $t(\sigma)$. Then the two maxima are equal. Since $\max_\sigma t_p(\sigma)=1$ for all $p$, we have $t(\sigma)=1$ for some $\sigma$, and so $g_j>0$.
\end{proof}

For the coefficient problem this means the following. Let $K$ be as above, $a_j>0$, $|a|=1$, and suppose that no $v\in\Lambda K$ has $|v_j|\ge a_j$ for all $j$. For every $\sigma$ the sets $\Lambda K$ and $\{v:\sigma_jv_j\ge a_j\text{ for all }j\}$ are disjoint. So there are $\lambda_j(\sigma)\ge0$ with $\sum_ja_j\lambda_j(\sigma)=1$ and $h_K(w^\sigma)<1/\Lambda$, and after a small change all $\lambda_j(\sigma)$ are positive. With $t$ and $g$ from the proposition we still have $h_K(t(\sigma)w^\sigma)<1/\Lambda$. Moreover $\sum_ja_jg_j\ge1$, because $t(\sigma)=1$ for some $\sigma$; hence $|g|\ge1$. If for every $s\in\{-1,1\}^m$ the vector $(s_jg_j)_j$ were a combination of the vectors $t(\sigma)w^\sigma$ with nonnegative coefficients whose sum is at most $C$, then we would get
\[
d(K)\le d(K)\,|g|\le\max_{v\in K}\sum_jg_j|v_j|=\max_sh_K\bigl((s_jg_j)_j\bigr)\le\frac C\Lambda,\qquad\text{that is,}\quad\Lambda\le\frac C{d(K)} .
\]
So question (1) of Section~\ref{sec:open} would have a positive answer if this were always possible with a number $C$ that depends only on $d(K)$. (It is not always possible with an absolute constant $C$, because $L(K)\,d(K)$ is not bounded, not even for ellipsoids \cite[Part~2]{Na}.) The proposition gives much less: for every $s$ and every \emph{single} $j$ one of the vectors $t(\sigma)w^\sigma$ has the $j$th coordinate $s_jg_j$, and the moduli of its other coordinates are at most $g_i$.

\section{Open questions}\label{sec:open}
```

### F18 (A1 issue 8): Section 8, question (3)

Old:

```latex
(3) Are the hypotheses on the influences in Theorem~\ref{t:infl} necessary? That is, is there
```

New:

```latex
(3) Can the hypotheses on the influences in Theorem~\ref{t:infl} be omitted? That is, is there
```

### F19 (A1 issue 5): references

Old:

```latex
\bibitem{dLKK}
```

New:

```latex
\bibitem{HI}
Curated by Paata Ivanisvili, \emph{On the largeness of $H^\infty$ in $H^2$: an answer to a question of Nazarov}, companion preprint, version~2.1, 2026.

\bibitem{dLKK}
```

### F20 (A1 issue 2, A2 issue 5): references

Old:

```latex
\bibitem{STV}
```

New:

```latex
\bibitem{RV}
M.~Rudelson, R.~Vershynin, \emph{Combinatorics of random processes and sections of convex bodies}, Ann. of Math. (2) \textbf{164} (2006), no.~2, 603--648.

\bibitem{Ru}
S.~M.~Rump, \emph{Almost sharp bounds for the componentwise distance to the nearest singular matrix}, Linear and Multilinear Algebra \textbf{42} (1997), no.~2, 93--107.

\bibitem{STV}
```

### F21 (A1 issue 3, A2 issue 5): references

Old:

```latex
\end{thebibliography}
```

New:

```latex
\bibitem{TJ}
N.~Tomczak-Jaegermann, \emph{Banach--Mazur distances and finite-dimensional operator ideals}, Pitman Monographs and Surveys in Pure and Applied Mathematics \textbf{38}, Longman Scientific \& Technical, Harlow, 1989.

\bibitem{Zh}
T.~Zhang, \emph{Plank theorems, Gaussian probabilistic estimates and Rump's 100 Euro conjecture}, preprint, arXiv:2603.07423, 2026.

\end{thebibliography}
```
