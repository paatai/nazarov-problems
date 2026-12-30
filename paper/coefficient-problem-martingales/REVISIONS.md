Curated by Paata Ivanisvili

# Revisions of paper/coefficient-problem-martingales

**Version 1.1 (final), 30 December 2026.** Merge of two independent paper audits of version 1.0 (`AUDIT_paper_1.md` = A1, `AUDIT_paper_2.md` = A2; both ACCEPT WITH FIXES, no fatal and no major issue, no mathematical error found). The changes are in the abstract, in Sections 1 and 2, in the first sentences of Section 8 (complex scalars) and in the references; one false sentence of the introduction is replaced, and Remark 9.2 with its proof is new. All other proofs are unchanged. Theorem 9(a) is stated with the dependence on D that its proof gives. No number of a theorem, lemma, remark or equation has changed; the numbers of the references have changed (two new entries).

**Version 1.0 (draft), 30 December 2026, 00:30 PT.** First version, 19 pages, `main.tex` md5 0a95187139530e05add63a7511327c6c.

## Where the two reports differ

1. *The sentence "The last class does not follow from the criterion".* A2 finds it unclear; A1 finds it false for finite families. The new text says that Bang's method is used and that for finite families the criterion can be used, too; the proof is the new Remark 9.2 (A1, recommendation 1, written out). It uses Theorem 1.1(a) of Junge and Parcet, *Rosenthal's theorem for subspaces of noncommutative L_p*. A second reader, who had not seen the text before, derived the remark again and read the quoted theorem: VALID (`SECOND_CHECK_remark_9_2.md`, which also covers the other new sentences).
2. *Abstract.* The text of A2 is taken: it also says that the criterion is for finite families and that an approximation is needed for infinite ones.
3. *Section 1.1, the equivalence in [RED].* Both texts are joined ("for all Banach spaces over K", "absolutely convex bodies in K^m").
4. *Section 1.3, "Tools".* The text of A2 with the words "up to the absolute constant" of A1.
5. *Theorem 10 for complex scalars.* A1 changes Section 2.2 only, A2 also the first sentence of Section 8; the text of A2 is taken.

## All changes of main.tex, old and new text
The line numbers are those of version 1.0. The three optional changes of the second reader are built in (numbers 14 and 17).

**1. Date** (merge; line 38). Old:
```latex
\date{Version 1.0, 30 December 2026}
```
New:
```latex
\date{Version 1.1, 30 December 2026}
```

**2. Abstract** (A1.1, A2.1; minor; line 44). Text of audit 2. Old:
```latex
More generally it is enough that some norm between the norm of $X^*$ and a geometric mean of this norm and the Euclidean norm of the coefficients has one of two martingale properties. This gives the conjecture for the spaces $C(T;Y)$ with a UMD space $Y$, and for real scalars also for the self-adjoint part of every $C^*$-algebra and for the Banach lattices whose dual has cotype~$2$.
```
New:
```latex
More generally, for finite families it is enough that some norm between the norm of $X^*$ and a geometric mean of this norm and the Euclidean norm of the coefficients has one of two martingale properties. This criterion, together with an approximation by finite-dimensional spaces, gives the conjecture for the spaces $C(T;Y)$ with a UMD space $Y$ and, for real scalars, for the Banach lattices whose dual has cotype~$2$. With Bang's method we prove it, for real scalars, also for the self-adjoint part of every $C^*$-algebra.
```

**3. Section 1.1, last paragraph but one** (A1.5, A2.5(a); cosmetic; line 66). Both texts joined. Old:
```latex
By \cite{RED} the conjecture is equivalent to a statement on convex bodies in $\R^m$ with constants that do not depend on $m$,
```
New:
```latex
By \cite{RED} the conjecture for all Banach spaces over $\K$ is equivalent to a statement on absolutely convex bodies in $\K^m$ with constants that do not depend on $m$,
```

**4. Section 1.2, after (1.5)** (A2.5(b), A2 optional 3; cosmetic; line 100). Text of audit 2. Old:
```latex
where $a$ and $b$ run through the vectors with positive coordinates and Euclidean norm $1$. If $V$ is the set of the vectors $(x_j(f))_{j\le m}$, $\|f\|\le1$, then $d(V)\ge c$ is the dual condition, and $L(V)$ is the best bound in the coefficient problem with $z_j=0$.
```
New:
```latex
where $a$ and $b$ run through the vectors with positive coordinates and Euclidean norm $1$, and $\min\emptyset=\infty$. If $V$ is the closure of the set of the vectors $(x_j(f))_{j\le m}$, $\|f\|\le1$, then $d(V)\ge c$ is the dual condition, and $L(V)$ is the infimum of the bounds with which the coefficient problem with $z_j=0$ is solvable.
```

**5. Theorem 9(a)** (A1 recommendation 2; optional; line 165). This is what the last line of the proof gives; the proof is unchanged. Old:
```latex
Then the coefficient problem is solvable with the bound $C(Y,D)c^{-4}$.
```
New:
```latex
Then the coefficient problem is solvable with the bound $C(Y)D^8c^{-4}$.
```

**6. Section 1.2, after Theorem 10** (A1.2 with recommendation 1, A2.4; minor; line 174). The false sentence is replaced; the statement on finite families is proved in the new Remark 9.2. Old:
```latex
Then Theorem~\ref{thm:proj} gives another proof of a result of \cite{HI}. The last class does not follow from the criterion; here we use Bang's method.
```
New:
```latex
Then Theorem~\ref{thm:proj} gives another proof of the theorem of \cite{HI} that $H^\infty$ is large if $\inf_j\|x_j\|>0$, with a bound of the order $c^{-4}$; the best bound in \cite{HI} has the order $c^{-2}$.

For the next class of spaces we use Bang's method. For finite families the criterion can be used, too, together with an interpolation theorem of Junge and Parcet \cite{JP}; see Remark~\ref{rem:JP}.
```

**7. Section 1.3, "All Banach spaces"** (A1.6, A2.5(c); cosmetic; line 190). Old:
```latex
and $L(V)\le C(\ln(em))^{C\eps}$ of \cite[Theorem~8]{RED} are better.
```
New:
```latex
and, for $\K=\R$, $L(V)\le C(\ln(em))^{C\eps}$ of \cite[Theorem~8]{RED} are better.
```

**8. Section 1.3, "Random signs"** (A2.7; cosmetic; line 192). Text of audit 2. Old:
```latex
For $q>2$ Talagrand proves that both properties are equivalent, and for $q=2$ that they are not.
```
New:
```latex
Talagrand proves that the corresponding two properties with an exponent $q>2$ in place of $2$ are equivalent \cite{TalQ}, and that the Orlicz property does not imply cotype~$2$ \cite{TalO}.
```

**9. Section 1.3, "Tools"** (A1.3, A2.2; minor, credit. Garling: A1 recommendation 3; line 194). Text of audit 2, with "up to the absolute constant" of audit 1. Old:
```latex
The random walk in Section~\ref{sec:walk} was used in \cite[Proposition~11]{CPB} for another purpose. The one-sided constants $\beta_+$ were introduced by Garling, see \cite[Section~4.2]{HNVW}.
```
New:
```latex
The random walk in Section~\ref{sec:walk} is that of \cite[Proposition~11]{CPB}, in continuous time. Up to the absolute constant that proposition contains, for real scalars, $z_j=0$ and linearly independent $x_j$, the case $\theta=0$ of Theorem~\ref{thm:crit}(b) for the norm $N(y)=\|\sum_jy_jx_j\|$. New here are the use of \eqref{eq:D} by means of random signs in Theorem~\ref{thm:crit}(a), and the comparison with a power $\theta>0$ of the Euclidean norm. The one-sided constants $\beta_+$ were introduced by Garling \cite{Gar}, see also \cite[Section~4.2]{HNVW}.
```

**10. Section 1.3, end** (A2 optional 1; line 194). Text of audit 2. Old:
```latex
The other tools are named at the places where they are used.
```
New:
```latex
The other tools are named at the places where they are used.

\emph{A question of Ball.} For real scalars, Theorem~\ref{thm:latt}(a) with $X=Y^*$ and a weak$^*$ limit, and Theorem~\ref{thm:cstar}, give positive answers to the question of Ball that is discussed in \cite[Corollary~4]{CPB}, for the Banach lattices $Y$ of cotype~$2$ and for the closed subspaces $Y$ of $\fA^*_\sa$.
```

**11. Section 1.4, first paragraph** (A2 optional 4; line 197). Old:
```latex
Suppose that the coefficient problem has no solution with $\|F\|\le\Lambda$. By separation
```
New:
```latex
Let $z_j=0$, and suppose that the coefficient problem has no solution with $\|F\|\le\Lambda$. By separation
```

**12. Section 1.5** (A2.5(d); cosmetic; line 202). Text of audit 2. Old:
```latex
By Theorem~\ref{thm:crit} a counterexample needs bodies $V_n$ with $d(V_n)\ge c$ such that for all $A$ and $\theta<1$ the constants in the two martingale inequalities tend to infinity for all seminorms $N_n$ with $h_n\le N_n\le A\,h_n^{1-\theta}|\cdot|^\theta$, where $h_n(y)=\max_{v\in V_n}\sum_jy_jv_j$.
```
New:
```latex
By \cite{RED} and Theorem~\ref{thm:crit} a counterexample needs bodies $V_n$ with $d(V_n)\ge c$ and $L(V_n)\to\infty$, and then for all $A$ and $\theta<1$ the numbers $\beta_+(N_n)$ and $1/\gamma(N_n)$ tend to infinity for every choice of seminorms $N_n$ with $h_n\le N_n\le A\,h_n^{1-\theta}|\cdot|^\theta$, where $h_n(y)=\max_{v\in V_n}|\sum_jy_jv_j|$.
```

**13. Section 2.1, "Finite families"** (A2 optional 5; line 215). Old:
```latex
on $E$ maps the open unit ball of $X$ onto the open unit ball of $X_0$.
```
New:
```latex
on $E$ maps the open unit ball of $X$ onto the open unit ball of $X_0$ (Helly's theorem).
```

**14. Section 2.2, last sentences** (A1.4, A2.3, second reader; minor; line 218). Text of audit 2; the last half-sentence as proposed by the second reader, since the complex case can also be deduced from the real one by doubling the measure space. Old:
```latex
\ref{thm:crit}, \ref{thm:inf}, \ref{thm:ct} or~\ref{thm:proj} holds for real scalars, it also holds for complex scalars, with another absolute constant. (The seminorms in Theorems~\ref{thm:crit} and~\ref{thm:inf} are used for real $y$ only.)
```
New:
```latex
\ref{thm:crit}, \ref{thm:inf} or~\ref{thm:ct} holds for real scalars, it also holds for complex scalars, with another absolute constant. (The seminorms in Theorems~\ref{thm:crit} and~\ref{thm:inf} are used for real $y$ only. In Theorem~\ref{thm:proj} the projection $P$ is linear over $\K$, so that the real case does not apply directly; see Section~\ref{sec:proj}.)
```

**15. Section 4, proof of Theorem 1** (A2.6; cosmetic; line 313). Text of audit 2. Old:
```latex
UMD spaces are superreflexive (Maurey \cite{Mau}, Aldous \cite{Ald}; see \cite[Theorem~4.3.3]{HNVW}).
```
New:
```latex
UMD spaces are reflexive, and even superreflexive (Maurey \cite{Mau}, Aldous \cite{Ald}; see \cite[Theorem~4.3.3 and Corollary~4.3.8]{HNVW}).
```

**16. Section 8, first sentence** (A2.3; minor; line 497). Text of audit 2. Old:
```latex
Let first the family be finite and the scalars real; for complex scalars see Section~\ref{ssec:complex}, where the seminorm $N$ below is used for real coefficients and the functionals $\re x_j$.
```
New:
```latex
Let first the family be finite. If $\K=\C$, we regard $X$ as a real space and solve the problem for the functionals $\re x_j$ and the numbers $\re z_j$; this is enough, and by Section~\ref{ssec:complex} the $\re x_j$ satisfy \eqref{eq:B} and $\|\sum_jy_j\re x_j\|=\|\sum_jy_jx_j\|$ for real $y_j$. So in both cases Theorem~\ref{thm:crit}(b) for real scalars will be applied, and the seminorm $N$ below is used for $y\in\R^m$. The spaces $L^p(\mu)$ and the projections $P$, $P'$ are those over $\K$.
```

**17. Section 9, end: new Remark 9.2** (A1.2 with recommendation 1; line 584). Recommendation 1 of audit 1, written out with all details; no numbered equation, so all other numbers are unchanged. Old:
```latex
$\Lambda=D$ and for all sequences $(a_j)$ at once. So $\|F\|\le3D/\kappa_0=C\,D^{15}c^{-6}$.
\end{proof}
```
New:
```latex
$\Lambda=D$ and for all sequences $(a_j)$ at once. So $\|F\|\le3D/\kappa_0=C\,D^{15}c^{-6}$.
\end{proof}

\begin{remark}\label{rem:JP}
\emph{Finite families and the criterion.} Let $J=\{1,\dots,m\}$. Under the hypotheses of Theorem~\ref{thm:cstar} the criterion, together with an interpolation theorem of Junge and Parcet, shows that the coefficient problem is solvable with the bound $C\,D^8c^{-4}$; so here the $z_j\in\R$ are arbitrary. Let $y(s)=\sum_js_jy_j$ for $s\in\R^m$. With $\psi=\frac12(\omega_1+\omega_2)$ Haagerup's inequality gives, as for \eqref{eq:G1}, $\sum_j|y_j(b)|^2\le4D^2\psi(b^*b+bb^*)$ for all $b\in\fM$. Let $\omega$ be the normal state that is a multiple of $\psi+\sum_j|y_j|$, and let $p$ be its support. Then $\psi(b)=\psi(pbp)$ and $y_j(b)=y_j(pbp)$ for $b\in\fM$, and the normal state $\varphi=\frac12(\psi+\omega)$ of $\fN=p\fM p$ is faithful, with $\psi\le2\varphi$. Let $h$ be the density of $\varphi$ in Haagerup's space $L^1(\fN)$, and for $b\in\fN$ and $q=2,4$ let $\|b\|_{(q)}=\max(\|h^{1/q}b\|_{L^q(\fN)},\|bh^{1/q}\|_{L^q(\fN)})$. Since $\varphi(b^*b)=\|bh^{1/2}\|_{L^2}^2$ and $\varphi(bb^*)=\|h^{1/2}b\|_{L^2}^2$, we have
\[
|y(s)(b)|\le\|y(s)\|\,\|b\|\qquad\text{and}\qquad|y(s)(b)|\le4D|s|\,\|b\|_{(2)}\qquad(b\in\fN) .
\]
By \cite[Theorem~1.1(a)]{JP} the norm of the complex interpolation space with the exponent $\frac12$ between $\fN$ and the completion of $\fN$ with respect to $\|\cdot\|_{(2)}$ is equivalent to $\|\cdot\|_{(4)}$ on $\fN$, with absolute constants. Hence $|y(s)(b)|\le C(D|s|\,\|y(s)\|)^{1/2}\|b\|_{(4)}$. Let
\[
\|b\|_\oplus=\bigl(\|h^{1/4}b\|_{L^4}^4+\|bh^{1/4}\|_{L^4}^4\bigr)^{1/4},\qquad N(s)=2^{1/4}D\,\sup\{|y(s)(b)|:\ b\in\fN,\ \|b\|_\oplus\le1\} .
\]
Since $\|b\|_{(4)}\le\|b\|_\oplus\le2^{1/4}\|b\|$ and $D^{-1}\|\sum_js_jx_j\|\le\|y(s)\|\le D\|\sum_js_jx_j\|$, the seminorm $N$ satisfies \eqref{eq:between} with $\theta=\frac12$ and $A=CD^2$. For $u$, $v$ in the space $L^4$ of a von Neumann algebra we have $|u\pm v|^2=(u^*u+v^*v)\pm(u^*v+v^*u)$, and the parallelogram identity in $L^2$ gives
\[
\tfrac12\bigl(\|u+v\|^4+\|u-v\|^4\bigr)=\|u^*u+v^*v\|_{L^2}^2+\|u^*v+v^*u\|_{L^2}^2\le(\|u\|^2+\|v\|^2)^2+4\|u\|^2\|v\|^2\le(\|u\|^2+3\|v\|^2)^2 .
\]
For the algebra $\fN\oplus\fN$ this shows that $\frac12(\|b+b'\|_\oplus^2+\|b-b'\|_\oplus^2)\le\|b\|_\oplus^2+3\|b'\|_\oplus^2$. By duality $\frac12(N(s+t)^2+N(s-t)^2)\ge N(s)^2+\frac13N(t)^2$, so that $\gamma(N)\ge\frac16$ by Lemma~\ref{lem:subgrad}. Theorem~\ref{thm:crit}(b) gives the bound $(CD^4c^{-2})^2$. For infinite families this argument gives only a solution in $X^{**}$, as a weak$^*$ limit; if $X$ is a dual space and the $x_j$ are weak$^*$ continuous, the limit can be taken in $X$.
\end{remark}
```

**18. Preamble** (for Remark 9.2; line 29). Old:
```latex
\newcommand{\fM}{\mathfrak{M}}
```
New:
```latex
\newcommand{\fM}{\mathfrak{M}}
\newcommand{\fN}{\mathfrak{N}}
```

**19. References, new: Garling** (A1 recommendation 3; line 802). Old:
```latex
\bibitem{Haa}
```
New:
```latex
\bibitem{Gar}
D.~J.~H.~Garling, \emph{Random martingale transform inequalities}, in: Probability in Banach spaces 6 (Sandbjerg, 1986), Progr. Probab., vol.~20, Birkh\"auser, Boston, 1990, pp.~101--119.

\bibitem{Haa}
```

**20. References: Junge; new: Junge and Parcet** (A2 optional 2; A1 recommendation 1; line 812). Old:
```latex
M.~Junge, \emph{Cotype and summing properties in Banach spaces}, preprint, 1993, arXiv:math/9312206.
```
New:
```latex
M.~Junge, \emph{On cotype and summing properties in Banach spaces}, Illinois J. Math. \textbf{46} (2002), no.~2, 331--356.

\bibitem{JP}
M.~Junge, J.~Parcet, \emph{Rosenthal's theorem for subspaces of noncommutative $L_p$}, Duke Math. J. \textbf{141} (2008), no.~1, 75--122, arXiv:math/0604510.
```

**21. References: [RED]** (merge of the companion paper, item O5; cosmetic; line 797). The companion paper became final (version 1.1) on the same day; Theorems 2 and 8 have kept their numbers. Old:
```latex
\emph{The duality conjecture for the coefficient problem is a finite-dimensional question}, companion preprint, 2026.
```
New:
```latex
\emph{The duality conjecture for the coefficient problem is a finite-dimensional question}, companion preprint, version~1.1, 2026.
```
