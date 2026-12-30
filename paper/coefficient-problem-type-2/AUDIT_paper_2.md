Curated by Paata Ivanisvili

# N141/N142 paper audit, referee 2: "The coefficient problem for Banach spaces whose dual has type 2"

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue. All theorems, propositions, corollaries and remarks are proved; every constant is right. Five fixes, three minor and two cosmetic, all in the abstract and in Sections 1.2 and 1.3 (one imprecise sentence in the abstract, one wrong comparison, credits). One stronger form of Theorem 6(a) with a shorter proof is offered as an option.

- Audited: `paper/coefficient-problem-type-2/main.tex`, commit bbf0e40f6, md5 5a83b8d0b8708a9cc6ef71195bc308c5 (10 pages); `main.pdf` md5 390101e28f2ccc6f16b3993c33e8cc1f.
- Started 2026-12-30 11:43 PT, finished 2026-12-30 12:07 PT. Not read: `n142_AUDIT_paper_T2_1.md`.
- N141, N142 and FD-Q3 stay open; the paper says so correctly.

## Table of statements

| Statement | Result | Comment |
|---|---|---|
| Lemma 2.1 | VALID | contraction without moduli rechecked; 0.28/0.5694 - 0.28 = 0.2117 and 0.21 are both > 0.2089 |
| Proposition 3.1 | VALID | compactness and minimax for a finite I, then all J; phi >= 0 is subadditive; equal tensors give equal variances of all functionals, so equal Gaussian laws; type 2 is used only for the u_l; without the second condition delta^2/tau^2 |
| Proposition 4.1, finite systems | VALID | Bang's argument |
| **Proposition 4.1, infinite systems** | **VALID** | read before by one person only; see point 1 below |
| Theorem 1, Sections 5.1, 5.2 | VALID | 72; 72(pi/2)^4 = 438.34 < 439 |
| Corollary 2 | VALID | all implications, both scalar fields; Ru - iR(iu) is complex-linear and its norm is at least that of Ru |
| Theorem 3 (a), (b) | VALID | d(K)^2/(6 tau), 72 tau d(K)^-4; also (6.1) and L(E) <= d(E)^-2 |
| Corollary 4 (a), (b) | VALID | p^(1/2), (2 ln 2N)^(1/2) |
| Proposition 5 and the claim after its proof | VALID | also N = 1 (equality N(2N+1)/(6(N+1)) = N/4) |
| Theorem 6 (a), (b) | VALID | (a) can be improved to 1/(1+r), see Option 1 |
| Remark 1.1 | VALID | Dunford, disjoint sets, Rosenthal |
| Remarks 6.1, 6.2 | VALID | Ball's Theorem 8 read in the source (arXiv math/9201218, p. 12); the change of the normalization is right |
| Abstract | VALID WITH FIX | Issue 1 |
| Section 1.3 | VALID WITH FIX | Issues 2 to 5 |
| Section 8 | VALID | [MM, Corollary 4] and [CPR] are quoted correctly |
| Sheets N141 (xxv), (xxvi), N142 (vii), (xii) | VALID | agree with the paper; two small additions are recommended below |

### The seven points of STATUS.md

1. *Proposition 4.1, infinite J.* The order is r, m_k, D, n_k, f_sigma; D = (2 rho + rho^2)|r| uses only |r| and rho. For i in I_l the errors E of the blocks k >= l vanish, because i <= m_l <= n_k; so E_i(s) does not depend on the signs of I_l or later. A change of s_i, i in I_k, changes E_l only for l > n_k, and the second sum is at most 2D|r 1_(n_k,inf)|. The f_sigma do not depend on k_0; so finitely many choices per block and a dominating convergent series give a limit in the norm of X. Correct.
2. *Proposition 3.1.* Correct as described in the table.
3. *Lemma 2.1.* Correct.
4. *Complex scalars.* In Section 5.2 the real span of the u_j is used, in Section 5.3 (c) => (d) the whole space Z as a real space; both are correct.
5. *Proposition 5.* The mean over the translations and the statement on ellipsoids in CK are correct.
6. *Theorem 6(b), |t_j| = 1.* t_j dTheta/dt_j >= 0 at the maximum gives alpha <= Gamma/2, which is excluded. Correct.
7. *Section 1.3.* The comparison with the classes and Remark 1.1 are correct, except for the sentence in Issue 2.

## Issues

**Issue 1 (minor; abstract).** The weights 1/a_i are missing. Theorem 6(b) bounds sum_i |F(s)_i - F(s^j)_i|/a_i. Without the weights the sentence would claim the theorem for all maps: replace F and a by tF and ta with a small t.

Old (main.tex, line 44):
```latex
if the influence of each sign on the other coordinates is bounded in $\ell^1$; here $\gamma>0$ depends only on this bound.
```
New:
```latex
if the influences of each sign on the other coordinates, divided by the numbers $a_i$, have a bounded sum; here $\gamma>0$ depends only on this bound.
```

**Issue 2 (minor; Section 1.3, second paragraph).** The sentence is not true for all bounds of [MM, Corollary 4]. It is true for the bound with the constant kappa of K-convexity (h_K is the norm of a subspace of l_infinity^N, so kappa <= C(ln 2N)^(1/2)). The bound C d(K)^-6 ln(em) does not contain N at all, and for ln 2N >> (ln(em))^2 and fixed c it is better than Corollary 4(b). The bound with the UMD constant does not contain ln(em).

Old (main.tex, line 144):
```latex
The bounds of \cite[Corollary~4]{MM} for bodies as in Corollary~\ref{c:examples}(b) contain in addition a power of $\ln(em)$.
```
New:
```latex
For bodies as in Corollary~\ref{c:examples}(b) the bound by the constant of $K$-convexity in \cite[Corollary~4]{MM} has the order $c^{-4}(\ln2N)^{1/2}(\ln(em))^{1/2}$; so it contains in addition a power of $\ln(em)$. The bound $C\,c^{-6}\ln(em)$ for all bodies does not contain $N$; for fixed $c$ it is better than Corollary~\ref{c:examples}(b) if $\ln2N$ is large compared with $(\ln(em))^2$.
```

**Issue 3 (cosmetic; Section 1.3, first sentence).** The list is not complete: [CPU, Theorem 1] settles the space of uniformly convergent Fourier series.

Old (main.tex, line 142):
```latex
Positive answers without a loss were known in the following cases.
```
New:
```latex
Positive answers without a loss were known, among others, in the following cases (for uniformly convergent Fourier series see \cite[Theorem~1]{CPU}).
```

**Issue 4 (cosmetic, credit; Section 1.3, Related results).** The remark after [STV, Theorem 7] is closer to Theorem 3(a) than the theorem itself: for p = 2, if the dual has cotype 2, it gives a lower l_2 estimate on a proportional set of coordinates.

Old (main.tex, line 155):
```latex
and find a lower estimate by the norm of weak $\ell_p$ on a set of coordinates of proportional size.
```
New:
```latex
and find a lower estimate by the norm of weak $\ell_p$ on a set of coordinates of proportional size; for $p=2$ they also note a lower estimate by the norm of $\ell_2$, if the dual space has cotype~$2$ (remark after Theorem~7 there).
```

**Issue 5 (minor, credit; Section 1.2 after Theorem 6, bibliography).** For linear maps F(s) = As and the cube there is a literature that is not cited: S. M. Rump's sign-real spectral radius (vectors x != 0 with |Ax| >= gamma|x|). The proof of his Lemma 2.1 has the scheme of the present proof of (a): signs are chosen one after another, and weights dominate the later terms. T. Zhang (arXiv 2603.07423, 2026) applies Ball's plank theorem to the cube. I did not find Theorem 6 there, not even for linear maps; so the claim of novelty can stay.

Old (main.tex, line 139):
```latex
in which the cube is replaced by a Euclidean ball (Remark~\ref{r:ball}).
```
New:
```latex
in which the cube is replaced by a Euclidean ball (Remark~\ref{r:ball}). For matrices $A$ and the cube see also S.~M.~Rump's work on the sign-real spectral radius, where vectors $x\ne0$ with $|(Ax)_i|\ge\gamma|x_i|$ for all $i$ are constructed by a choice of signs one after another \cite[Lemma~2.1]{Ru}, and \cite[Theorem~1.4]{Zh}, where Ball's plank theorem is applied to the cube.
```
Old (main.tex, line 481):
```latex
\bibitem{STV}
G.~Schechtman
```
New:
```latex
\bibitem{Ru}
S.~M.~Rump, \emph{Almost sharp bounds for the componentwise distance to the nearest singular matrix}, Linear and Multilinear Algebra \textbf{42} (1997), no.~2, 93--107.

\bibitem{STV}
G.~Schechtman
```
Old (main.tex, line 485):
```latex
Studia Math. \textbf{58} (1976), 197--208.

\end{thebibliography}
```
New:
```latex
Studia Math. \textbf{58} (1976), 197--208.

\bibitem{Zh}
T.~Zhang, \emph{Plank theorems, Gaussian probabilistic estimates and Rump's 100 Euro conjecture}, preprint, arXiv:2603.07423, 2026.

\end{thebibliography}
```

## Optional improvements

**Option 1 (stronger Theorem 6(a), shorter proof; recommended).** The proof of (b) works with weights p_i > 0. If sum_i p_i|D_ij| <= R p_j for all j, then |v_i| >= a_i/R. So (a) holds with 1/(1+r) in place of e^(-r), and more generally with 1/rho(I), where rho(I) is the spectral radius of the matrix I_ij = max_s|F(s)_i - F(s^j)_i|/(2a_i). The list of the indices is not needed. This text is new and should be read by one more person. With it the second half of the credit in Issue 5 (the scheme of the proof) is no longer needed, but the references are.

Old (main.tex, line 134):
```latex
then some $v\in\lambda K$ has $|v_i|\ge e^{-r}a_i$ for all $i$.
\item[(b)]
```
New:
```latex
then some $v\in\lambda K$ has $|v_i|\ge\frac1{1+r}\,a_i$ for all $i$.
\item[(b)]
```
Old (main.tex, line 400):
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

**Option 2 (Section 1.2).** 
Old (main.tex, line 108):
```latex
with $36\,\tau(h_K)^2$ in place of $72\,\tau(h_K)$.
```
New:
```latex
with $36\,\tau(h_K)^2$ in place of $72\,\tau(h_K)$, which is better only for $\tau(h_K)<2$.
```

**Option 3 (Section 8).** The power of c: for a Hilbert space Bang's argument gives c^-2, Theorem 1 gives c^-4. Is c^-2 possible for spaces of type 2? By the remark in [Na, Part 2] no smaller power is possible.

**Option 4 (question (3) of Section 8).** The answer is not visible in small cases. For linear maps with unit diagonal a local search (value of each map by linear programs) found maps with best value w = 0.828 (m = 2; A = [[1,b],[-b,1]], b = 2^(1/2)-1), 0.750 (m = 3), 0.675 (m = 5, circulant), 0.647 (m = 7, circulant). Heuristic, upper bounds only.

**Option 5 (Section 1.3).** F. Lust-Piquard (J. Funct. Anal. 149 (1997), 352-376) discusses the condition (1.3) for sequence spaces in terms of the envelope; one could cite her next to [Na].

## Sheets

- N141 (xxv), (xxvi), header, credits and open part; N142 (vii), (xii) and the profile of a counterexample: read, consistent with the paper, no wrong sentence found. "For the first m trigonometric functions" in (xxv) is correct for odd m, too.
- N141, credits for (xxvi): add "For linear maps and the cube compare S. M. Rump, Linear and Multilinear Algebra 42 (1997), 93-107, and T. Zhang, arXiv:2603.07423." If Option 1 is accepted, replace e^{-r} by (1+r)^{-1} in (xxvi)(a).
- N141 line 425, N142 line 195 (audit records): the case in which only Z has type 2 has now been checked in this paper audit.

## Own tests (not proofs)

- Theorem 6: 624 random maps, m = 2,...,5 (linear, skew, Gaussian, sign), value computed by 2^m linear programs per map: (a), (b) and the bound 1/rho(I) of Option 1 hold in all cases.
- Lemma 2.1, Proposition 3.1: 24 random polytopes in B^m, m = 2,...,6: delta (from sample means) >= 8.5 c^2/6; a semidefinite program gives min_j P_jj >= 5.0 delta^2/(2 tau^2), with tau replaced by (2 ln 2N)^(1/2).
- Proposition 4.1: 60 random systems, n = 12, four blocks, errors of norm D behind n_k: min s_i(z_i+x_i(F))/a_i = 1.54 >= 1.
- The integrator's `check_paper.py`: rerun, same output (its first line is not printed by the program).
- All replacement texts were applied to a copy (each old text occurs exactly once): three runs, no warnings, no overfull boxes, 10 pages, with and without Options 1 and 2.

## Formal points

Compiles without warnings. No undefined or duplicate labels. All 16 items of the bibliography are cited. The PDF text is identical with an own compilation (`pdftotext -layout` and `-raw`, 0 differing lines). The layout of all pages was looked at in overviews. First page, pdfauthor and acknowledgment sentence are correct. No other names of products, no '@'.

## Sources

- Opened: Ball (arXiv version), Nazarov (author's English text; the quotations in Sections 1.1, 1.3, 6.3 are correct, the page numbers of the Russian original could not be checked), Schechtman, Tomczak-Jaegermann and Vershynin (author's version), MathOverflow 22587 (Johnson's answer is described correctly), Lust-Piquard, Rump 1997 and 1998, Zhang 2026, Ambrus 2022, Verreault's survey of plank theorems, Rudelson and Vershynin (arXiv math/0404192, Corollary 7.8). [CPU], [CPR], [MM] of the same commit: Theorem 5 and Proposition 5.2 (bound 3 Lambda/kappa = 12/kappa), Theorem 2, Theorem 1, Corollary 4, Proposition 6 and Lemma 2.1 are quoted correctly.
- Not opened: [dLKK], [DU], [Ja], [Kw], [LT], [Pi], [Ro], [Sz] (standard results, used as I know them).
- Novelty: a search on arXiv and on the web (type 2, coefficient problem, plank theorems, Gaussian averages) found nothing that contains Theorems 1, 3 or 6. Not a complete search; a specialist for operator ideals was not asked.
