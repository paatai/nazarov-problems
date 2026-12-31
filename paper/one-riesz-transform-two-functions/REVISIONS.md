Curated by Paata Ivanisvili

# Revisions of paper/one-riesz-transform-two-functions

**Version 1.01 (final), 30 December 2026, 20:03 PT.** Dated note. `main.tex` md5 500baf7b347367aefa0897d1ae9f5c9a, 23 pages, 13 references. 1 change against version 1.0; every old text occurs exactly once there. No number of a section, statement or equation has changed. The note was not read by the auditors of this paper. Source: `targets/two-weight-all-exponents/constructor_B9_v3.md`, Theorem B20 (two hostile audits and a blind reconstruction).

*Section 1.5.*
Old:
```latex
We did not study tests with the norms on the left-hand sides of \eqref{eq:test} restricted to $Q$.
```
New:
```latex
We did not study tests with the norms on the left-hand sides of \eqref{eq:test} restricted to $Q$. (Note of 30~December 2026: these weaker tests are sufficient, too. In the proof the number $\cA$ in \eqref{eq:A} can be replaced by its part on one scale, and this part is bounded by the restricted tests. The proof is not contained in this paper.)
```

**Version 1.0 (final), 30 December 2026, 11:44 PT.** Merge of two independent paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`; both ACCEPT WITH FIXES, no fatal and no major issue). `main.tex` md5 474f945e429a56e2534250ccaf8f9e50, 23 pages. No theorem, no proof and no number of a statement has changed; new are Section 2.6 (proof of (1.5), before only quoted) and the example in Section 1.5.

**Version 0.9 (draft), 30 December 2026, 11:02 PT.** 22 pages, `main.tex` md5 fa7fb6c6922bafc44da4eaa51e29af1d. Object of both audits.

## Where the two reports differ, or where a report is not followed
1. *Section 1.5, kernels that change their sign (change 7).* Both reports give the same kind of example. The measures are those of audit 1. The merger defines P as the smallest dyadic cube that contains x and (0,-1), and assumes that it contains (0,3/10) but not (0,8); in audit 2 P is only assumed to contain the three points, and then Z_P(x) can be 0. The last sentence is from audit 1.
2. *Section 1.2, one doubling measure (change 4).* The text is that of audit 2, with the reference.
3. *Section 2.6 (new).* The proof is that of audit 1, Section 4.1, written out by the merger. So Theorem 1.1 does not depend on an unrefereed text any more. The only quoted theorem in the proofs is Carleson's embedding theorem.
4. *Audit 1, issue 4, second part:* the remark in [IT] is changed in version 1.01 of that paper (package n017v5).
5. *Audit 2, optional 4:* unused macros are removed.
Nothing is declined.

## All changes (A1 = audit 1, A2 = audit 2, with the number of the issue)
| no. | source | class | place | change |
|---|---|---|---|---|
| 1 | A1.6 | cosmetic | abstract | both statements are uniform in the truncations |
| 2 | A1.3, A1 optional 4.3, A2 optional 2 and 3 | minor (credit) | Section 1.2, first sentences | earlier results of Lacey and Wick and of Sawyer, Shen and Uriarte-Tuero; common point masses; n = 1 |
| 3 | A1.4, A2.3 | minor | Section 1.2 | the theorem answers a question that was open in the first versions of two companion papers |
| 4 | A1.1, A2.1 | minor, had to be made | Section 1.2 | for p different from 2 and one doubling measure the tests are quadratic; reference [ALSU] |
| 5 | A1 optional 4.1, A2 optional 1 | optional | Section 1.3, after (1.5) | reference to the new Section 2.6 |
| 6 | A1 optional 4.2 | optional | Section 1.4 | the case e_1 = 0 occurs only for n >= 2 |
| 7 | A1.2, A2.2 | minor | Section 1.5 | example of a kernel that changes its sign, for which Lemma 8.1 is false |
| 8 | A1.5 | cosmetic | Lemma 8.1 | w(J) > 0 |
| 9 | A2.1 |  | references | [ALSU] |
| 10 | A1.3 |  | references | [LW] |
| 11 | A1.3 |  | references | [SSU16] |
| 12 | A1 optional 4.1, A2 optional 1 | optional | new Section 2.6 | the tests imply A < infinity: complete proof, (2.8) and (2.9) |

## Old and new texts

**1.** Old:
```latex
where $Q$ is a cube and $c_1,c_2$ are numbers. So for every cube two functions have to
```
New:
```latex
where $Q$ is a cube and $c_1,c_2$ are numbers; both statements are meant uniformly for smooth truncations. So for every cube two functions have to
```

**2.** Old:
```latex
an $A_2$ condition with tails \cite{LSSUT,L,Hy}, and for the vector $(R_1,\dots,R_n)$ of all Riesz transforms tests on indicators of cubes are sufficient \cite{LSVW}.
```
New:
```latex
an $A_2$ condition with tails, \cite{LSSUT,L} (no common point masses) and \cite{Hy} (all measures), and for the vector $(R_1,\dots,R_n)$ of all Riesz transforms tests on indicators of cubes are sufficient \cite{LSVW}. Earlier results for Riesz transforms need more hypotheses. Lacey and Wick treat the vector if both measures are uniformly of full dimension \cite[Theorem~1.4]{LW}. Sawyer, Shen and Uriarte-Tuero treat all standard kernels, also one Riesz transform, if in addition to the tests the $A_2$ conditions, energy conditions and the weak boundedness property hold \cite{SSU16}. For one Riesz transform and two doubling measures see \cite[Theorem~1.2(c)]{GK} and the literature there. If $n=1$, then the kernel in Theorem~\ref{thm:main} has no zeros, and tests on indicators alone are enough \cite[Theorem~1.1]{IT}; so the theorem is of interest for $n\ge2$.
```

**3.** Old:
```latex
that affine functions of the one variable $x_1$ are enough.
```
New:
```latex
that affine functions of the one variable $x_1$ are enough; this was an open question in the first versions of \cite[Remark~12.5(c)]{IT} and \cite[Section~1.4]{DC}.
```

**4.** Old:
```latex
is doubling, then tests on indicators alone are sufficient, for all $1<p<\infty$ \cite[Theorem~1.1]{DC};
```
New:
```latex
is doubling, then tests on indicators alone are sufficient for $p=2$ \cite[Theorem~1.1]{DC}; for $p\ne2$ this holds for quadratic tests on indicators \cite[Theorem~1.1]{DC}, but not for tests on one cube at a time, not even if both measures are doubling \cite{ALSU};
```

**5.** Old:
```latex
This is proved in \cite[Section~12.4]{IT}, where only functions $q\one_Q$ with $q\in\cX$ are tested.
```
New:
```latex
This is a special case of \cite[Section~12.4]{IT}; a short proof is given in Section~\ref{ss:Anec}.
```

**6.** Old:
```latex
If $e_1\ge1$, the old argument still works. If $e_1=0$, then the coefficient
```
New:
```latex
If $e_1\ge1$, the old argument still works. If $e_1=0$, which is possible only for $n\ge2$, then the coefficient
```

**7.** Old:
```latex
is false for some kernels $K$ that change their sign.
```
New:
```latex
is false for some kernels $K$ that change their sign (with $|K|$ in place of $K$ in the definition of $Z_P$). An example for $n=2$ is
\[
K(x,y)=\frac{x_2-y_2}{|x-y|^4},\qquad\sigma=\delta_{(0,-1)}+m\,\delta_{(0,8)},\qquad w=\tau^{-2}\delta_{(\tau,0)}+W\delta_{(0,3/10)},
\]
where $\tau>0$ is small and $m$ is chosen such that $T\one=0$ at the point $x=(\tau,0)$. The mass $W$ contributes neither to $\norm T$ nor to the number $\cA$ in \eqref{eq:A}, since $k(x,y)=0$ if $x_1=y_1$. Let $P$ be the smallest dyadic cube that contains $x$ and $(0,-1)$, and suppose that $P$ contains $(0,\frac3{10})$, but not $(0,8)$. Then $P$ is a peak for all $B\subsetneq P$ with $x\in B$, and we have $T_B(x)=T_S(x)=0$ and $Z_P(x)\ge\tau/2$, whereas $\varsigma_R\to0$ for $W\to\infty$ and all $R\supseteq P$. So for large $W$ none of the three statements of the lemma holds. We do not know whether Theorem~\ref{thm:one} is true for such kernels.
```

**8.** Old:
```latex
Let $Q(J)\subseteq B\subsetneq P$, $x\in J$,
```
New:
```latex
Let $w(J)>0$, $Q(J)\subseteq B\subsetneq P$, $x\in J$,
```

**9.** Old:
```latex
\bibitem[CT]{CT}
```
New:
```latex
\bibitem[ALSU]{ALSU} M.~Alexis, J.~L. Luna-Garcia, E.~Sawyer, and I.~Uriarte-Tuero, \emph{The scalar $T1$ theorem for pairs of doubling measures fails for Riesz transforms when $p$ not $2$}, J. Lond. Math. Soc. (2) \textbf{113} (2026), no.~1, Paper No.~e70385, \doi{10.1112/jlms.70385}; arXiv:2308.15739.
\bibitem[CT]{CT}
```

**10.** Old:
```latex
\bibitem[NTV03]{NTV03}
```
New:
```latex
\bibitem[LW]{LW} M.~Lacey and B.~Wick, \emph{Two weight inequalities for Riesz transforms: uniformly full dimension weights}, preprint, arXiv:1312.6163.
\bibitem[NTV03]{NTV03}
```

**11.** Old:
```latex
\end{thebibliography}
```
New:
```latex
\bibitem[SSU16]{SSU16} E.~Sawyer, C.-Y. Shen, and I.~Uriarte-Tuero, \emph{A two weight theorem for $\alpha$-fractional singular integrals with an energy side condition, quasicube testing and common point masses}, preprint (2016), arXiv:1505.07816v3.
\end{thebibliography}
```

**12.** New, at the end of Section 2:
```latex
\subsection{The tests imply \texorpdfstring{$\cA<\infty$}{A < infinity}}\label{ss:Anec}
Here we prove \eqref{eq:Anec}. Let $k$ be as in Theorem~\ref{thm:main} and $\cT_0=\sup_{a,b}\cT(T_{a,b})<\infty$. Constants $C$ in this section depend on $n,C_0,c_0$.

\emph{Step 1.} There is $\Lambda=\Lambda(n,C_0)\ge\sqrt n$ such that for all cubes $S$
\begin{equation}\label{eq:farpart}
\begin{aligned}
\int_{|x-c_S|\ge\Lambda\ell(S)}\int_S\frac{(x_1-y_1)^2}{|x-c_S|^{2N}}\,d\sigma(y)\,dw(x)&\le C\cT_0^2,\\
\int_{|y-c_S|\ge\Lambda\ell(S)}\int_S\frac{(x_1-y_1)^2}{|y-c_S|^{2N}}\,dw(x)\,d\sigma(y)&\le C\cT_0^2 .
\end{aligned}
\end{equation}
By \eqref{eq:K} the function $\log K(x,\cdot)$ has a gradient of size at most $C_0/|x-y|$. So, if $\Lambda$ is large, $|K(x,y)-K(x,c_S)|\le\frac14K(x,c_S)$ for $|x-c_S|\ge\Lambda\ell(S)$ and $y\in S$. The functions $q\one_S$, $q\in\cX$, form a subspace of $L^2(\sigma)$ of dimension at most $2$; let $(\phi_i)$ be an orthonormal basis of it that consists of real functions. For every $x$ the function $y\mapsto(x_1-y_1)\one_S(y)$ belongs to this subspace. Let $A(x)^2=\int_S(x_1-y_1)^2d\sigma(y)$. By the identities of Parseval and Bessel
\[
\sum_i\Bigl(\int(x_1-y_1)\phi_i\,d\sigma\Bigr)^2=A(x)^2,\qquad\sum_i\Bigl(\int(x_1-y_1)\bigl(K(x,y)-K(x,c_S)\bigr)\phi_i\,d\sigma\Bigr)^2\le\tfrac1{16}K(x,c_S)^2A(x)^2 .
\]
If $\Lambda\ell(S)\le|x-c_S|\le b/4$ and $a\le\ell(S)/8$, then $T_{a,b}\phi_i(x)=\int(x_1-y_1)K(x,y)\phi_i(y)\,d\sigma(y)$, and hence $\sum_i|T_{a,b}\phi_i(x)|^2\ge\frac9{16}K(x,c_S)^2A(x)^2$. We integrate over these $x$ with respect to $w$, use $\norm{T_{a,b}\phi_i}_{L^2(w)}\le\cT_0$ and $K(x,c_S)\ge c_0|x-c_S|^{-N}$, and let $b\to\infty$. This is the first inequality in \eqref{eq:farpart}. The second one is proved in the same way with $T^*_{a,b}$.

\emph{Step 2.} For every cube $R$
\begin{equation}\label{eq:nearpart}
\int_R\int_R(x_1-y_1)^2\,d\sigma(y)\,dw(x)\le C\cT_0^2\,\ell(R)^{2N} .
\end{equation}
We divide $R$ for $j=0,1,\dots$ into $2^{jn}$ disjoint cubes of side $2^{-j}\ell(R)$ in the usual way. For $x\ne y$ in $R$ let $S$ be the largest of these cubes that contains $y$ and satisfies $|x-c_S|\ge\Lambda\ell(S)$. It exists, because small cubes that contain $y$ have this property. As $\Lambda\ge\sqrt n$, we have $S\ne R$; the next larger cube $S'$ satisfies $|x-c_{S'}|<2\Lambda\ell(S)$, and so $|x-c_S|\le3\Lambda\ell(S)$. By \eqref{eq:farpart} the pairs $(x,y)$ that belong to a given $S$ contribute at most $C(3\Lambda\ell(S))^{2N}\cT_0^2$. The sum over all $S$ is at most $C\cT_0^2\sum_j2^{jn}(2^{-j}\ell(R))^{2N}\le C\cT_0^2\ell(R)^{2N}$, since $2N>n$. The pairs with $x=y$ contribute $0$.

\emph{Step 3.} Consider the first term in \eqref{eq:A}. The part $|y-c_Q|\ge\Lambda\ell(Q)$ is at most $C\cT_0^2$ by the second inequality in \eqref{eq:farpart} for $S=Q$. The part $|y-c_Q|<\Lambda\ell(Q)$ is at most $C\cT_0^2$ by \eqref{eq:nearpart} for the cube $R$ with the centre $c_Q$ and the side $2\Lambda\ell(Q)$. The second term is estimated in the same way. This proves \eqref{eq:Anec}.
```
