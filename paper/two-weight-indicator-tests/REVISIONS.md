Curated by Paata Ivanisvili

# Revisions of paper/two-weight-indicator-tests

**Version 1.02 (final), 30 December 2026, 20:09 PT.** Dated note. `main.tex` md5 070b85c1d00126e9b42f2903204fffc2, 40 pages, 34 references. 3 changes against version 1.01; every old text occurs exactly once there. No number of a section, statement or equation has changed. The note was not read by the auditors of this paper. Source: `paper/one-riesz-transform-two-functions`, Theorem 1.1 (final after two paper audits).

*Section 1.7(1) and Remark 12.5(c).*
Old:
```latex
tests on indicators are not enough; we do not know whether tests on indicators times the affine functions of the one variable $x_i$ are enough (Remark~\ref{rem:simple}(c)).
```
New:
```latex
tests on indicators are not enough, but tests on indicators times the affine functions of the one variable $x_i$ are enough. This is proved in the later paper \cite[Theorem~1.1]{OR}; see also Remark~\ref{rem:simple}(c).
```

Old:
```latex
For $n\ge2$ we do not know whether the tests of $T$ on the functions $(c_0+c_1y_i)\one_R$ and of $T^*$ on the functions $(c_0+c_1x_i)\one_R$, for all cubes $R$ and all $c_0,c_1\in\C$, are sufficient for one Riesz transform.
```
New:
```latex
The tests of $T$ on the functions $(c_0+c_1y_i)\one_R$ and of $T^*$ on the functions $(c_0+c_1x_i)\one_R$, for all cubes $R$ and all $c_0,c_1\in\C$, are sufficient for one Riesz transform; this is proved in the later paper \cite[Theorem~1.1]{OR}.
```

Old:
```latex
\bibitem[QL]{QL}
```
New:
```latex
\bibitem[OR]{OR} Curated by Paata Ivanisvili, \emph{One Riesz transform, two arbitrary measures: tests on two functions}, unrefereed preprint, December 2026.
\bibitem[QL]{QL}
```

**Version 1.01 (final), 30 December 2026, 19:47 PT.** Dated notes. `main.tex` md5 8cb07cd93d8a9f7d5bb94f07c7de4cac, 40 pages, 33 references. 2 changes against version 1.0; every old text occurs exactly once there. No number of a section, statement or equation has changed. The notes were not read by the auditors of this paper. Source: `targets/two-weight-all-exponents/AUDIT.md`, texts B13, B14 for (1), B7, B8, B11 for (2) (hostile audit and blind reconstruction).

*Section 1.7(1).*
Old:
```latex
For $p\ne2$ we have no characterization for any degenerate kernel except trivial ones.
```
New:
```latex
For $p\ne2$ we have no characterization for any degenerate kernel except trivial ones. (Note of 30~December 2026: for symbols $\Omega\ge0$ whose zeros are of finite order, comparable with finite sums of powers of linear functions, such a characterization is known now for all $1<p<\infty$, also for one-sided zeros, by tests on $\one_R$ and on such powers times $\one_R$. For $p\ne2$ and symbols that change their sign it is not known. The proof is not contained in this paper.)
```

*Section 1.7(2).*
Old:
```latex
For $n\ge2$ and other kernels we do not prove it.
```
New:
```latex
For $n\ge2$ and other kernels we do not prove it. (Note of 30~December 2026: if bounds for all derivatives of the kernel are assumed, it is true for every non-degenerate kernel, all $n$, all $1<p<\infty$ and all pairs of measures. The proof is not contained in this paper.)
```

**Version 1.0 (final), 30 December 2026, 09:35 PT.** Merge of two independent paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`; both ACCEPT WITH FIXES, no fatal and no major issue). `main.tex` md5 4f66cb81fddea3d53ff98f2f08ef0edd, 40 pages. No theorem and no number of a section, statement or equation has changed. One sentence in a remark was false as printed and is corrected (Remark 12.5(c), change 23), and Remark 12.5(b) has a complete proof now.

**Version 0.9 (draft), 30 December 2026, 08:24 PT.** First version, 39 pages, `main.tex` md5 1d5dcdbe2b0dca99206302be683cdf96. Object of both audits.

## Where a report is not followed, or where the two reports differ
1. *Audit 2, issue 10, for the entry [HV]: not followed.* The report wants the note "numbers as in" deleted, because version 0.9 quoted no number. With change 5, the text of audit 1, the paper quotes (4.8) and Conjecture 4.2 of [HV]; so the note is needed.
2. *Audit 1, optional (d): not applied.* The sentence on [HV, Conjecture 4.2] after Theorem 1.1 would repeat change 5.
3. *Remark 12.5(c) and Section 1.7(1) (changes 10 and 23).* Both reports found the same false sentence with the same counterexample. The text is that of audit 1; the last sentence, with the translation by Je₁ and a constant that does not depend on J, is from audit 2. The merger added the words on 𝒜_P² and on the norm.
4. *Abstract (change 1).* The text of audit 2, shortened by the merger ("if P(t,t) = 0 at every common point mass t"; "its substitute"), because otherwise the first page is 3.4 pt too high.
5. *Section 1.5 (change 5).* "For operators related to Haar multipliers" in place of "for Haar multipliers", which is the wording of the source [V16, Section 1].
6. *Section 2.1(b) (change 13).* The text of audit 2; the limit ℓ(R)+|x−c_R| → |x−t| is from audit 1.

Written by the merger, because the reports give no text: changes 2, 6, 9, 17, 19, 20 (as at the end of Appendix D), 21 and 22. The merger checked the statements about [V16], [V17], [HV] and [Sa19] in the arXiv versions and derived the proof in Remark 12.5(b) and the counterexample in (c) again.

## All changes (A1 = audit 1, A2 = audit 2, with the number of the issue; pages of version 1.0)
| no. | source | class | place | change |
|---|---|---|---|---|
| 1 | A1.5, A2.1 | minor | abstract (p. 1) | P(t,t) = 0 at the common point masses; A₂ is "in general" not necessary |
| 2 | A2 optional 5 | optional | Section 1.2, after (1.2) (p. 1) | what the norm of the derivatives means |
| 3 | A2.2 | minor | Section 1.4, before (1.13) (p. 3) | the kernel of P k₀ need not be bounded; why T_{a,b} is defined |
| 4 | A2.5 | minor | Section 1.4, after Corollary 1.6 (p. 4) | "for n ≥ 2" and "in general" |
| 5 | A1.1, A2 optional 1 | minor (credit) | Section 1.5, first paragraph (p. 4) | quadratic tests and quadratic A_p condition: Vuorinen; Nazarov's example; [HV, Conjecture 4.2] |
| 6 | A2 optional 2 | optional (credit) | Section 1.5, third paragraph (p. 4) | [GK, Theorem 1.2(a)] is named |
| 7 | A1.2 | minor (literature) | Section 1.5, third paragraph (p. 4) | [Sa19, Theorem 3], and why Corollary 1.3 does not follow from it and [LSVW, Theorem 3.1] |
| 8 | A2.6 | minor | Section 1.5, third paragraph (p. 4) | "no earlier characterization" in place of "no earlier result" |
| 9 | A1 optional (e) | optional | Section 1.7(1) (p. 5) | trivial degenerate kernels excepted |
| 10 | A1.3, A2.4 | minor | Section 1.7(1) (p. 5) | the open question is about 1 and x_i together |
| 11 | A1.6 | cosmetic | Section 1.7(2) (p. 5) | all places where the global tests are used |
| 12 | A1.7, A2.11 | cosmetic | Section 1.7(4) (p. 5) | "for the other kernels" |
| 13 | A1.4, A2.3 | minor | Section 2.1(b) (p. 6) | a cube R ∋ t in general position in place of a cube with centre t |
| 14 | A2.3 | minor | proof of Lemma 2.2 (p. 8) | cubes 3Q in general position |
| 15 | A1 optional (b) | optional | proof of Lemma 5.3 (p. 14) | why the number of cubes in S(y) is bounded |
| 16 | A1.9 | cosmetic | Remark 6.2 (p. 15) | m_P = 0 for the smallest cubes |
| 17 | A1 optional (a) | optional | Section 6.3, after (6.9) (p. 16) | λ depends only on the grid |
| 18 | A1 optional (c) | optional | Section 7.1, before (7.2) (p. 18) | ρ_P = 0 if a(P) = 0 |
| 19 | A2 optional 3 | optional | Section 10.1 (p. 24) | interpolation on the functions that vanish off K₀ |
| 20 | A2 optional 3 | optional | Section 10.3 (p. 25) | remark on measurability |
| 21 | A2 optional 6 | optional | Remark 12.1 (p. 28) | what the example shows and what it does not show |
| 22 | A2 optional 4 | optional | Appendix A, (A.2) (p. 30) | 0/0 = 0 |
| 23 | A1.3, A2.4, A2.7 | minor | Remark 12.5 (p. 30) | (b): complete proof; (c): a sentence that was false as printed is corrected |
| 24 | A1.1; A1.8, A2.10 | credit; cosmetic | References (p. 38–40) | two new entries, [V16] and [V17]; notes left over from the older papers deleted in [LT], [Sa22], [SW23], [SW25]; "(numbers as there)" in [LSU] |

## Old and new texts

**1. abstract** (A1.5, A2.1; minor). Old:
```latex
and of all operators whose kernel is the product of a polynomial and a non-degenerate kernel, by tests on polynomials times indicators of cubes. For these kernels the $A_2$ condition is not necessary, and we determine the condition that takes its place.
```
New:
```latex
and of all operators whose kernel is the product of a polynomial $P(x,y)$ and a non-degenerate kernel, by tests on polynomials times indicators of cubes, if $P(t,t)=0$ at every common point mass $t$. Here the $A_2$ condition is in general not necessary, and we determine its substitute.
```

**2. Section 1.2, after (1.2)** (A2 optional 5; optional). Old:
```latex
Nothing is assumed about mixed derivatives, and no cancellation is assumed.
```
New:
```latex
Here $|D_x^jk(x,y)|$ is the norm of the $j$-linear form of the derivatives of order $j$. Nothing is assumed about mixed derivatives, and no cancellation is assumed.
```

**3. Section 1.4, before (1.13)** (A2.2; minor). Old:
```latex
For an operator $T$ with a truncated kernel let $\cB_P(T)$ be the least constant such that for all cubes $R$
```
New:
```latex
The kernels $k_{a,b}$ need not be bounded, but they are bounded on bounded sets and vanish for $|x-y|\ge b$; so $T_{a,b}f$ and $T_{a,b}^*g$ are defined by \eqref{eq:T} for all $f\in L^2(\sigma)$, $g\in L^2(w)$. For such an operator $T$ let $\cB_P(T)$ be the least constant such that for all cubes $R$
```

**4. Section 1.4, after Corollary 1.6** (A2.5; minor). Old:
```latex
The usual $A_2$ condition is not necessary here. For example, let
```
New:
```latex
For $n\ge2$ the usual $A_2$ condition is in general not necessary here. For example, let
```

**5. Section 1.5, first paragraph** (A1.1, A2 optional 1; minor (credit)). Old:
```latex
For $p\ne2$ tests on one cube at a time are not sufficient \cite{AST25,AST26}. The quadratic tests and the quadratic $A_p$ conditions were introduced by Hyt\"onen and Vuorinen \cite{HV}.
```
New:
```latex
For $p\ne2$ tests on one cube at a time are not sufficient \cite{AST25,AST26}; for operators related to Haar multipliers this was observed by Nazarov (unpublished, see \cite[Section~1]{V16}). The quadratic tests and the quadratic $A_p$ condition were introduced by Vuorinen \cite{V16,V17} for dyadic operators; a quadratic condition of Poisson type is \cite[(4.8)]{HV}. Hyt\"onen and Vuorinen \cite[Conjecture~4.2]{HV} conjectured that the quadratic tests \eqref{eq:test}, \eqref{eq:testdual} characterize the boundedness of the Hilbert transform for all $1<p<\infty$; this is the case $n=1$, $k(x,y)=1/(x-y)$ of Theorem~\ref{thm:nondeg}, and it was proved in \cite{LSSW2}.
```

**6. Section 1.5, third paragraph** (A2 optional 2; optional (credit)). Old:
```latex
another proof is in \cite{GK}, where also matrix measures are treated.
```
New:
```latex
another proof is in \cite{GK}, where also matrix measures are treated. So for $p=2$ and non-degenerate kernels the tests on polynomials alone characterize the boundedness \cite[Theorem~1.2(a)]{GK}.
```

**7. Section 1.5, third paragraph** (A1.2; minor (literature)). Old:
```latex
uses the normal component of the Riesz kernel.
```
New:
```latex
uses the normal component of the Riesz kernel. For arbitrary measures Sawyer \cite[Theorem~3]{S19} deduced from the tests on indicators, up to a small multiple of the norm of $T$, the estimates $\norm{T(\one_Rh)}_{L^2(w)}\le C\,\sigma(R)^{1/2}\sup_R|h|$ for polynomials $h$. For doubling measures these are the tests on polynomials. In general $\norm{\one_Rh}_{L^2(\sigma)}$ can be much smaller than $\sigma(R)^{1/2}\sup_R|h|$, and \cite[Theorem~3.1]{LSVW} needs the tests with $\norm{\one_Rh}_{L^2(\sigma)}$ on the right-hand side; so Corollary~\ref{cor:two} does not follow from these two results.
```

**8. Section 1.5, third paragraph** (A2.6; minor). Old:
```latex
and arbitrary measures we know of no earlier result.
```
New:
```latex
and arbitrary measures we know of no earlier characterization.
```

**9. Section 1.7(1)** (A1 optional (e); optional). Old:
```latex
For $p\ne2$ we have no characterization for any degenerate kernel.
```
New:
```latex
For $p\ne2$ we have no characterization for any degenerate kernel except trivial ones.
```

**10. Section 1.7(1)** (A1.3, A2.4; minor). Old:
```latex
we do not know whether tests on indicators and on one linear function times indicators are enough (Remark~\ref{rem:simple}(c)).
```
New:
```latex
we do not know whether tests on indicators times the affine functions of the one variable $x_i$ are enough (Remark~\ref{rem:simple}(c)).
```

**11. Section 1.7(2)** (A1.6; cosmetic). Old:
```latex
We use the global tests for pairs of cubes of comparable size and in Section~\ref{sec:nondeg}.
```
New:
```latex
We use the global tests for pairs of cubes of comparable size, for the top cubes, in Lemma~\ref{lem:nodes} (common point masses), and in Section~\ref{sec:nondeg}.
```

**12. Section 1.7(4)** (A1.7, A2.11; cosmetic). Old:
```latex
We know of no analogue for the kernels in this paper.
```
New:
```latex
We know of no analogue for the other kernels in this paper.
```

**13. Section 2.1(b)** (A1.4, A2.3; minor). Old:
```latex
We use \eqref{eq:Ap} for one cube $R$ with centre $t$ and let $\ell(R)\to0$. For $x\ne t$ we have $\sigma(R\setminus\{x\})\ge\sigma_t$, and $\sigma(R)\to\sigma_t$.
```
New:
```latex
We use \eqref{eq:Ap} for one cube $R\ni t$ in general position (Remark~\ref{rem:closed}) and let $\ell(R)\to0$. For $x\ne t$ we have $\sigma(R\setminus\{x\})\ge\sigma_t$ and $\ell(R)+|x-c_R|\to|x-t|$, and $\sigma(R)\to\sigma_t$.
```

**14. proof of Lemma 2.2** (A2.3; minor). Old:
```latex
and a decomposition of $\R^n$ into cubes $Q$ of side $b$: for $x\in Q$
```
New:
```latex
and a decomposition of $\R^n$ into half-open cubes $Q$ of side $b$ for which all cubes $3Q$ are in general position: for $x\in Q$
```

**15. proof of Lemma 5.3** (A1 optional (b); optional). Old:
```latex
and therefore $\ell(S)\ge c|y-t|$; hence $\cS(y)$ has at most $C$ elements.
```
New:
```latex
and therefore $\ell(S)\ge c|y-t|$. Hence $\cS(y)$ has at most $C$ elements, because these cubes are disjoint, have side at least $c|y-t|$ and meet a ball of radius $\frac12|y-t|$.
```

**16. Remark 6.2** (A1.9; cosmetic). Old:
```latex
$m_P=e(S)-e(P)$ and $\zeta_\eta=-e(Q(\eta))$.
```
New:
```latex
$m_P=e(S)-e(P)$, $m_P=0$ for the smallest cubes, and $\zeta_\eta=-e(Q(\eta))$.
```

**17. Section 6.3, after (6.9)** (A1 optional (a); optional). Old:
```latex
\quad(S,P)\text{ not inside}.
\end{equation}
```
New:
```latex
\quad(S,P)\text{ not inside}.
\end{equation}
This number depends only on $S_1$ and the grid $\cG$, not on a stopped tree.
```

**18. Section 7.1, before (7.2)** (A1 optional (c); optional). Old:
```latex
we obtain $\rho_P\le C_2$ for all $P\in\cS$ and
```
New:
```latex
we obtain $\rho_P\le C_2$ for all $P\in\cS$ ($\rho_P=0$ if $a(P)=0$) and
```

**19. Section 10.1** (A2 optional 3; optional). Old:
```latex
We interpolate the linear operator $f\mapsto f^{\mathrm{bad}}$, considered as a map
```
New:
```latex
We interpolate the linear operator $f\mapsto f^{\mathrm{bad}}$ on the functions that vanish off $K_0$, considered as a map
```

**20. Section 10.3** (A2 optional 3; optional). Old:
```latex
\emph{The order of the constants.}
```
New:
```latex
\emph{Measurability.} The functions of $\omega,\omega'$ whose expectations we take are Borel functions, because $\ip{\wT\Delta_If}{\Delta_J'g}$ and the norms of $\Delta_If$ and $\Delta_J'g$ are Borel functions of the shifts for every fixed position of $I$ and $J$ in their grids.

\emph{The order of the constants.}
```

**21. Remark 12.1** (A2 optional 6; optional). Old:
```latex
for $P=1$ and $\sigma=w=\delta_0$ all $T_{a,b}$ are $0$, but $\cA_P=\infty$.
```
New:
```latex
for $P=1$ and $\sigma=w=\delta_0$ all $T_{a,b}$ are $0$, but $\cA_P=\infty$. This example concerns the inequality $\cA_P\le C\sup_{a,b}\cB_P(T_{a,b})$, not the two-sided estimate of the norm; for $P=1$, $m=0$ the latter holds without the hypothesis, by Theorem~\ref{thm:nondeg}.
```

**22. Appendix A, (A.2)** (A2 optional 4; optional). Old:
```latex
\cB_{T^*}=\sup_{Q,\,p\in\cP}\frac{\norm{T^*(\one_Qp)}_\sigma}{\norm{\one_Qp}_w} .
\end{gathered}
\end{equation}
```
New:
```latex
\cB_{T^*}=\sup_{Q,\,p\in\cP}\frac{\norm{T^*(\one_Qp)}_\sigma}{\norm{\one_Qp}_w} ,
\end{gathered}
\end{equation}
where $0/0=0$.
```

**23. Remark 12.5** (A1.3, A2.4, A2.7; minor). Old:
```latex
\begin{remark}\label{rem:simple}
(a) If the condition $\cA_P\le C$ is omitted, then there is a simpler example: $\sigma=\sum_{j=1}^J4^{(n+1)j}\delta_{2^je_2}$ and $w=\frac1J\sum_{i=1}^J4^i(\delta_{2^{-i}e_1}+\delta_{-2^{-i}e_1})$. (b) If one adds translates of the measures $\sigma_J$, $w_J$ by vectors orthogonal to $e_1$ whose distances grow very fast, then one gets one pair of locally finite measures for which the constants in \eqref{eq:noind} are finite and the norm is infinite, since the parts of $T_{a,b}$ that connect different translates have a finite sum of Hilbert--Schmidt norms. (c) By Corollary~\ref{cor:two} the $A_2$ condition fails in these examples. The test that fails is the one of $T^*$ on $x_1\one_R$. For $n\ge2$ we do not know whether the tests of $T$ and $T^*$ on $\one_R$ and $y_i\one_R$, respectively $x_i\one_R$, are sufficient for one Riesz transform. They imply $\cA_P<\infty$: only these functions were used in Section~\ref{ss:PKii}. For doubling measures the tests on indicators are sufficient \cite[Theorem~1.2(c)]{GK}.
\end{remark}
```
New:
```latex
\begin{remark}\label{rem:simple}
(a) \emph{A simpler example.} If the condition $\cA_P\le C$ is omitted, then one can take $\sigma=\sum_{j=1}^J4^{(n+1)j}\delta_{2^je_2}$ and $w=\frac1J\sum_{i=1}^J4^i(\delta_{2^{-i}e_1}+\delta_{-2^{-i}e_1})$.

(b) \emph{One pair of measures.} Let $\sigma=\sum_J\sigma_J'$ and $w=\sum_Jw_J'$, where $\sigma_J'$, $w_J'$ are the translates of $\sigma_J$, $w_J$ by $8^{J+1}e_2$. These measures are locally finite. For $J\ne J'$ the supports of $\sigma_J'$ and $w_{J'}'$ have a distance of at least $2^{J+J'}$; since $\int x_1^2\,dw_{J'}'=1$ and $\sigma_J'(\R^n)\le2$, the part of $T_{a,b}$ from $L^2(\sigma_J')$ to $L^2(w_{J'}')$ has a Hilbert--Schmidt norm of at most $2\cdot2^{-(n+1)(J+J')}$. The sum of these numbers is finite, and the parts with $J=J'$ are orthogonal to each other. So the tests on indicators hold for $\sigma,w$ with a constant $C$. In $\cA_P^2$ the terms with $J\ne J'$ are at most $C2^{-(2n+2)(J+J')}$, because $\ell(R)+|y-c_R|\ge c|x-y|$ for $x\in R$. If $R$ meets the supports of several of the $w_J'$, then $\ell(R)\ge8^J$ for all these $J$, and the terms with $J=J'$ are at most $2\cdot8^{-(2n+2)J}$; if $R$ meets only one of them, we use \eqref{eq:noind}. The second integral in \eqref{eq:AP} is similar. So $\cA_P<\infty$ and the tests on indicators hold, but $\sup_{a,b}\norm{T_{a,b}}=\infty$.

(c) \emph{Which functions are enough?} By Corollary~\ref{cor:two} the $A_2$ condition does not hold uniformly in these examples. The test that fails is the one of $T^*$ on $x_1\one_R$. For $n\ge2$ we do not know whether the tests of $T$ on the functions $(c_0+c_1y_i)\one_R$ and of $T^*$ on the functions $(c_0+c_1x_i)\one_R$, for all cubes $R$ and all $c_0,c_1\in\C$, are sufficient for one Riesz transform. They imply $\cA_P<\infty$: only these functions were used in Section~\ref{ss:PKii}. It is not enough to test $\one_R$ and $y_i\one_R$, respectively $\one_R$ and $x_i\one_R$, separately: if the measures in (a) are translated by $Je_1$, then these tests hold with a constant that does not depend on $J$, but $\cA_P^2$ and the square of the norm are at least $cJ$. For doubling measures the tests on indicators are sufficient \cite[Theorem~1.2(c)]{GK}.
\end{remark}
```
