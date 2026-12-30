Curated by Paata Ivanisvili

# Revisions of paper/two-weight-quadratic-tests-line

**Version 1.01, 30 December 2026, 09:40 PT.** One dated note before the Acknowledgments and three bibliography items, [IT], [V16], [V17] (the note also names Vuorinen as the origin of the quadratic tests); nothing else has changed. `main.tex` md5 ac577f884d5e3e1849ef4286d902b85a.

**Version 1.0 (final), 30 December 2026.** Merge of two independent paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`; both ACCEPT WITH FIXES, no fatal and no major issue). Theorems 1.1 and 1.2 are unchanged, and so are all numbers of statements and equations; in the proofs there are only short additions (changes 6 to 10). One statement is stronger: Proposition 8.1, a model example that the theorems do not use, now covers all p ≠ 2; version 0.9 excluded p′−1 ∈ {2,…,N}, although the sentence before it spoke of all p ≠ 2. Lemma 5.1 (values of b) and Lemma 7.1 (p = 2 is included) are stated more exactly. In the proof of Proposition 4.2 one hypothesis of Lemma 4.1 is now checked. The credits are more exact: the Hilbert transform for p = 2, [AST26], real-valued kernels in the new step, the local Tb theorem of Sawyer, Shen and Uriarte-Tuero (new reference [SSU]).

**Version 0.9 (draft), 30 December 2026, 00:12 PT.** First version, 14 pages, `main.tex` md5 7ee221316a5f23594905f14702ad395b.

## Where the two reports propose different texts for one place

1. *Proposition 8.1 (changes 12 to 16).* Both reports found the same gap and the same repair: x^j with j = 1 for p > 2 and j = N for p < 2. The text of audit 2 is used, because its letter j does not collide with the truncation parameter a.
2. *The case p = 2 in Section 7 (changes 9 and 10).* Audit 1 speaks of the proof of Lemma 7.2, audit 2 of the statement of Lemma 7.1. The two changes do not overlap; both are made.
3. *Section 8.1, first paragraph (change 11).* The sentence of audit 2, with the word "nonconstant" of audit 1.
4. *What is new (change 4).* Audit 2 (optional 1) and audit 1 (optional 1) name two different limits of the claim; both are entered. The wording of the first sentence is by the merger: "complex and vector-valued kernels, whose direction may turn" in place of "kernels whose direction turns".

Written by the merger, because the reports give no text: the bracket on the local Tb theorem (change 5; checked against the abstract, arXiv:1709.09595, and the DOI record) and the bracket on countable unions (change 6).

Audit 2 counts Section 1.4 as 1.3 and Section 1.5 as 1.4; the numbers of the paper are used here.

## All changes of main.tex, old and new text (A1 = audit 1, A2 = audit 2)

**1. Section 1.1** (A1.2; minor (credit)). Hilbert transform, p = 2: a Muckenhoupt condition and tests in [LSSUT, L, Hy]; the tests alone: Sawyer and Wick. Old:
```latex
For the Hilbert transform and $p=2$ the answer is given by tests on indicators of intervals \cite{LSSUT,L,Hy,S26}.
```
New:
```latex
For the Hilbert transform and $p=2$ the answer is given by a condition of Muckenhoupt type and tests on indicators of intervals \cite{LSSUT,L,Hy}; the tests alone are enough (Sawyer and Wick, see \cite[Corollary~4]{S26}).
```

**2. Section 1.3, after Theorem 1.2** (A2 optional 2; optional). The global tests characterize the boundedness, too (the form of [HV, Conjecture 4.2]). Old:
```latex
so the same argument applies to them. For $p=2$ Theorem~\ref{thm:nondeg} is
```
New:
```latex
so the same argument applies to them. By \eqref{eq:MZ} the tests without the factors $\one_{I_i}$ on the left characterize the boundedness as well. For $p=2$ Theorem~\ref{thm:nondeg} is
```

**3. Section 1.4, first paragraph** (A2.4; cosmetic (credit)). [AST26] improves the theorem of [SW25]. Old:
```latex
all $n$ and all $1<p<\infty$; see also \cite{AST26}.
```
New:
```latex
all $n$ and all $1<p<\infty$; for the vector of the Riesz transforms it was improved in \cite{AST26}.
```

**4. Section 1.4, last paragraph** (A2 optional 1, A1 optional 1; optional (credit)). The new step is easy for real-valued kernels; the case p = 2, u = v = 1 is in the companion paper. Old:
```latex
if $I$ and $R$ are adjacent intervals, then $T\one_I=T\one_{I\cup R}-T\one_R$ on $R$.
```
New:
```latex
if $I$ and $R$ are adjacent intervals, then $T\one_I=T\one_{I\cup R}-T\one_R$ on $R$. A real-valued non-degenerate $k$ has a constant sign on each side of the diagonal, and then this step is close to \cite[Lemma~3]{S26}; the iteration is needed for complex and vector-valued kernels, whose direction may turn. For $\sigma,w$ themselves and $p=2$ the $A_2$ condition is contained in \cite[Theorem~1.3(i)]{GK}, with a different proof.
```

**5. Section 1.5** (A2 optional 3; optional (credit)). The local two-weight Tb theorem on the line of Sawyer, Shen and Uriarte-Tuero is named. Old:
```latex
so one needs a $Tb$ theorem for $p=2$ with these two functions. It is proved in Section~\ref{sec:change} by a change of the measure:
```
New:
```latex
so one needs a $Tb$ theorem for $p=2$ with these two functions. (A local two-weight $Tb$ theorem on the line for elliptic and gradient elliptic kernels is due to Sawyer, Shen and Uriarte-Tuero \cite{SSU}; we do not use it.) The theorem that we need is proved in Section~\ref{sec:change} by a change of the measure:
```

**6. proof of Lemma 4.1, Step 1** (A1 optional 2; optional). Why countably many intervals are enough. Old:
```latex
It is the union of countably many of these intervals, and every finite union
```
New:
```latex
It is the union of countably many of these intervals (their interiors have a countable subcover, and every other point of $O$ is an end point of a component of the union of the interiors), and every finite union
```

**7. proof of Proposition 4.2** (A2.2; minor). The hypothesis f in L^2 of Lemma 4.1 is checked in the second application. Old:
```latex
with the given constants in the role of $\fB$.
```
New:
```latex
with the given constants in the role of $\fB$; for these pairs $g\in L^2(\alpha)$, by \eqref{eq:R} for an interval that contains the support of $\alpha$.
```

**8. Lemma 5.1** (A1.3; cosmetic). B is a Borel function and may be infinite on a null set. Old:
```latex
There is a function $b\ge b_0+\eps_1$ with
```
New:
```latex
There is a Borel function $b\colon\R\to(0,\infty]$, finite $\eta$-almost everywhere, with $b\ge b_0+\eps_1$ and
```

**9. Lemma 7.1** (A2.6; cosmetic). The lemma is used for p = 2, too. Old:
```latex
satisfy \eqref{eq:F} and \eqref{eq:G}, respectively, with $CK$ in place of $K$.
\end{lemma}
```
New:
```latex
satisfy \eqref{eq:F} and \eqref{eq:G}, respectively, with $CK$ in place of $K$, also for $p=2$.
\end{lemma}
```

**10. Section 7.2, after (7.3)** (A1.4; cosmetic). (5.2) and (5.3) are trivial for u = v = 1, so the proof includes p = 2. Old:
```latex
For $u=v=1$ this is \eqref{eq:hypE} itself.
```
New:
```latex
For $u=v=1$ this is \eqref{eq:hypE} itself, and \eqref{eq:mu} and \eqref{eq:nu} are trivial with $C=\vartheta=1$; so the proof below includes the case $p=2$.
```

**11. Section 8.1, first paragraph** (A2.5, A1 optional 3; cosmetic). Where the order of the line is used; a constant function has no or many zeros. Old:
```latex
We use the order of the line at two places. An affine function has only one zero, and therefore
```
New:
```latex
There are two places where we do not know how to do without the order of the line. A nonconstant affine function has only one zero, and therefore
```

**12. Section 8.1, before Proposition 8.1** (A1.1, A2.1; minor). Degree bounded; the example is on the line. Old:
```latex
where $q$ is a polynomial and $S$ a cube. For $p\ne2$ this is false, even for linear functionals and quadratic tests.
```
New:
```latex
where $q$ is a polynomial of bounded degree and $S$ a cube. For $p\ne2$ this is false, even on the line and for linear functionals and quadratic tests.
```

**13. Proposition 8.1** (A1.1, A2.1; minor). The functional with x^j in place of x: all p other than 2 are covered. Old:
```latex
Let $1<p<\infty$, $N\ge1$, $p'-1\notin\{0,1,\dots,N\}$, $\sigma_M=\sum_{m=0}^M2^{mp'}\delta_{2^{-m}}$ and $\ell(f)=\int f(x)\,x\,d\sigma_M(x)$.
```
New:
```latex
Let $1<p<\infty$, $p\ne2$ and $N\ge1$. Let $j=1$ if $p>2$ and $j=N$ if $p<2$, and let $\sigma_M=\sum_{m=0}^M2^{mjp'}\delta_{2^{-m}}$ and $\ell(f)=\int f(x)\,x^j\,d\sigma_M(x)$.
```

**14. proof of Proposition 8.1** (A1.1, A2.1; minor). The exponent theta = j(p'-1). Old:
```latex
For a function $f$ let $F_m=2^{m(p'-1)}f(2^{-m})$, $0\le m\le M$. Then $\norm f_{L^p(\sigma_M)}=\norm F_{\ell^p}$, because $p(p'-1)=p'$, and
```
New:
```latex
Let $\theta=j(p'-1)$, and for a function $f$ let $F_m=2^{m\theta}f(2^{-m})$, $0\le m\le M$. Then $\norm f_{L^p(\sigma_M)}=\norm F_{\ell^p}$, because $p\theta=jp'$, and
```

**15. proof of Proposition 8.1** (A1.1, A2.1; minor). The same. Old:
```latex
$F_m=\sum_{l=0}^Nc_l2^{m(p'-1-l)}$
```
New:
```latex
$F_m=\sum_{l=0}^Nc_l2^{m(\theta-l)}$
```

**16. proof of Proposition 8.1** (A1.1, A2.1; minor). Why P(1) is not 0, now for all p other than 2. Old:
```latex
$P(\tau)=\prod_{l=0}^N(\tau-2^{p'-1-l})$. By assumption $P(1)\ne0$.
```
New:
```latex
$P(\tau)=\prod_{l=0}^N(\tau-2^{\theta-l})$. Then $P(1)\ne0$, because $\theta\notin\{0,1,\dots,N\}$: if $p>2$, then $\theta=p'-1\in(0,1)$, and if $p<2$, then $\theta=N(p'-1)>N$.
```

**17. Section 8.2** (A2.3; cosmetic). [GK, Theorem 1.3(ii)] is stated for the truncations T_a. Old:
```latex
such an estimate is false \cite[Theorem~1.3(ii)]{GK}.
```
New:
```latex
such an estimate is false: see \cite[Theorem~1.3(ii)]{GK}, where the truncations $T_a$ are used; the proof there uses only the size of the kernel, so it holds for $T_{a,b}$ too.
```

**18. References** (A2 optional 3; optional (credit)). New entry [SSU]. Old:
```latex
\bibitem[SW25]{SW} E.~T. Sawyer and B.~D. Wick,
```
New:
```latex
\bibitem[SSU]{SSU} E.~T. Sawyer, C.-Y. Shen, and I.~Uriarte-Tuero, \emph{A two weight local $Tb$ theorem for the Hilbert transform}, Rev. Mat. Iberoam. \textbf{37} (2021), no.~2, 415--641, \doi{10.4171/rmi/1209}.
\bibitem[SW25]{SW} E.~T. Sawyer and B.~D. Wick,
```
