Curated by Paata Ivanisvili

# Paper audit 1 (hostile referee 1): N017, "Two-weight inequalities for Calderon-Zygmund operators: quadratic tests on indicators in all dimensions"

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue; 4 minor issues (1, 2, 3, 5: credits, literature, one false sentence in a remark, one overstatement in the abstract) and 5 cosmetic ones (4, 6-9). All theorems and proofs are VALID as printed; no constant changes. Finished 30 December 2026, 09:17 PT. main.tex md5 `1d5dcdbe2b0dca99206302be683cdf96`, main.pdf md5 `fdb8881042eb2b05adebeb1957a9ff65`. Started 30 December 2026, 08:47 PT.

Order of work: Sections 3-9 first, then 10-12, Proposition 12.4, appendix, introduction, credits, sheet.

## Table of statements

| No. | Statement (line of main.tex) | Verdict |
|---|---|---|
| 1.1 | non-degenerate kernels, all p (126) | VALID |
| 1.2 | all smooth kernels, A + T (135) | VALID |
| 1.3 | p = 2, one-tailed A2 with holes (147) | VALID |
| 1.4 | polynomial times non-degenerate kernel (180) | VALID |
| 1.5 | one Riesz transform (192) | VALID |
| 1.6 | symbols (202) | VALID |
| 1.7 | remark: general position (243) | VALID WITH FIX (issue 4) |
| 2.1 | near field (273) | VALID |
| 2.2 | finiteness (335) | VALID |
| 3.1 | weighted trees (373) | VALID |
| 3.2 | A1 majorant (447) | VALID |
| 3.3 | one weight on each side (464) | VALID |
| 5.1 | A2 conditions for mu, nu (591) | VALID |
| 5.2 | Hardy (613) | VALID |
| 5.3 | tests on nodes (635) | VALID |
| 6.1 | dyadic model (660) | VALID |
| 6.2 | remark: the factor 2^d (676) | VALID |
| 6.4 | core theorem (769) | VALID |
| 7.1 | change of the centre (779) | VALID |
| 7.2 | dual test (798) | VALID |
| 9.1 | main sums (990) | VALID |
| 12.1-12.3 | remarks (1281-1287) | VALID |
| 12.4 | indicators are not enough (1292) | VALID |
| 12.5 | remark (1333) | (a), (b) VALID; (c) VALID WITH FIX (issue 3) |
| A.1 | matrix measures (1353) | VALID |
| A.2-A.7 | (1370-1466) | VALID |
| B.1-B.6 | (1477-1603) | VALID |
| C.1-C.4 | (1640-1712) | VALID |

## Issues

**Sections 2-11, result: no gap.** What was rederived by hand: the identity (3.3), (3.4), (3.5) and both telescoping sums in Lemma 3.1; the two minimax arguments in Lemma 3.3 (one u works for both families because (3.11) is monotone in u; values +infinity only on {u=0, phi>0}); s=(1+r)/2 gives 1-1/s=1/(p-1); (P4) in all four cases, with N_1-B>=3/4 (p>2) and =1/4 (p=2); Lemma 7.1 for pairs that are not inside (gamma'/gamma=16(N+1)>4N_1 beats the count of generations); Step A (Jensen, stopping, (7.2)-(7.6)) and the membership of the new data in C_{m+1}; Step B, (7.7)-(7.9), and the theta_P argument; heavy/light cubes; (9.5)-(9.9), Parts (i)-(iii); Section 10; Section 11. Numerical attack on Proposition 6.1 (hill climbing, depth 2-5, D=1,2): the quotient found is at most 3.3 and shows no clear growth with the depth; the example of Remark 6.2 gives >= m/6 without the factor and tends to 0 with it.

### Issue 1 (minor, credits; must be repaired before publication). Section 1.5, line 210, last sentence; the same sentence in the sheet
"The quadratic tests and the quadratic $A_p$ conditions were introduced by Hyt\"onen and Vuorinen [HV]" is not correct. Both are due to E. Vuorinen alone, for dyadic operators: the tests ("square function testing condition", display (1.1)-(1.2) there, exactly (1.6)-(1.7) for dyadic cubes) in arXiv:1412.2127, the quadratic $A_{p,q}$ condition in arXiv:1504.05759 ("We call these new testing conditions quadratic testing conditions. Similarly we interpret the $A_2$-condition as a special case of a quadratic $A_{p,q}$-condition"). [HV, Section 4] says itself that this testing "was introduced by the second author in [11, 12]". What is in [HV] is Conjecture 4.2: the global quadratic tests characterize the boundedness of the Hilbert transform. This is Theorem 1.1 for n = 1 and k = 1/(x-y), and it is not mentioned. Vuorinen also reports an unpublished example of F. Nazarov (Haar multipliers) that single tests do not suffice for p <> 2; it is older than [AST25, AST26] and belongs into a paper on Nazarov's question. Replacement for the last two sentences of the first paragraph of Section 1.5:
```latex
For $p\ne2$ tests on one cube at a time are not sufficient \cite{AST25,AST26}; for Haar multipliers this was observed by Nazarov (unpublished, see \cite[Section~1]{V16}). The quadratic tests and the quadratic $A_p$ condition were introduced by Vuorinen \cite{V16,V17} for dyadic operators; a quadratic condition of Poisson type is \cite[(4.8)]{HV}. Hyt\"onen and Vuorinen \cite[Conjecture~4.2]{HV} conjectured that the quadratic tests \eqref{eq:test}, \eqref{eq:testdual} characterize the boundedness of the Hilbert transform for all $1<p<\infty$; this is the case $n=1$, $k(x,y)=1/(x-y)$ of Theorem~\ref{thm:nondeg}, and it was proved in \cite{LSSW2}.
```
New bibliography entries:
```latex
\bibitem[V16]{V16} E.~Vuorinen, \emph{$L^p(\mu)\to L^q(\nu)$ characterization for well localized operators}, J. Fourier Anal. Appl. \textbf{22} (2016), no.~5, 1059--1075, \doi{10.1007/s00041-015-9453-7}; arXiv:1412.2127.
\bibitem[V17]{V17} E.~Vuorinen, \emph{Two-weight $L^p$-inequalities for dyadic shifts and the dyadic square function}, Studia Math. \textbf{237} (2017), no.~1, 25--56, \doi{10.4064/sm8288-9-2016}; arXiv:1504.05759.
```

### Issue 2 (minor, literature; must be repaired). Section 1.5, line 214: the relation to [Sa19, Theorem 3]
[Sa19] is cited only in the list "For doubling measures see also". But [Sa19, Theorem 3] is stated for ALL pairs of locally finite measures (and for every bounded operator T): the global tests on indicators of cubes imply "polynomial testing" up to a small multiple of the norm (abstract: "the familiar T1 testing conditions over indicators of cubes, together with the one-tailed A2 conditions, imply polynomial testing"). Together with [LSVW, Theorem 3.1] a reader will conclude that Corollary 1.3 is known. It is not: in [Sa19, (1.6)] the right-hand side is $\sigma(Q)^{1/2}\sup_Q|p|$, not $\|1_Qp\|_{L^2(\sigma)}$, and for measures that are not doubling the second can be much smaller (sigma concentrated near the zero set of p); [LSVW, Theorem 3.1] needs the second. This has to be said. Insert after "uses the normal component of the Riesz kernel.":
```latex
For arbitrary measures Sawyer \cite[Theorem~3]{S19} deduced from the tests on indicators, up to a small multiple of the norm of $T$, the estimates $\norm{T(\one_Rh)}_{L^2(w)}\le C\,\sigma(R)^{1/2}\sup_R|h|$ for polynomials $h$. For doubling measures these are the tests on polynomials. In general $\norm{\one_Rh}_{L^2(\sigma)}$ can be much smaller than $\sigma(R)^{1/2}\sup_R|h|$, and \cite[Theorem~3.1]{LSVW} needs the tests with $\norm{\one_Rh}_{L^2(\sigma)}$ on the right-hand side; so Corollary~\ref{cor:two} does not follow from these two results.
```

### Issue 3 (minor, a false sentence if it is read literally). Remark 12.5(c), lines 1334; Section 1.7(1), line 232; sheet, "What remains open" (1)
"we do not know whether the tests of T and T* on 1_R and y_i 1_R, respectively x_i 1_R, are sufficient for one Riesz transform. They imply A_P < infinity: only these functions were used in Section 12.4." In Section 12.4 the functions are $1_S\beta^{\mathsf T}e_i$, that is, ALL linear combinations $1_S(c_0+c_1y_i)$. For the two functions separately both sentences are false. Counterexample: the example of Remark 12.5(a) translated by $\tau e_1$, $\tau\to\infty$. Norm and $\cA_P$ do not change (norm^2 >= cJ, $\cA_P^2$ >= cJ), but $x_11_R$ is then almost a multiple of $1_R$, so the tests on $1_R$ and on $x_11_R$ (and $y_1 1_R$) hold with the constant of the tests on $1_R$, uniformly in J. (Computed in `n017_AUDIT_paper_1_code/remark125.py`: n=2, J=12, tau=10^6: norm^2 = 23.9, $\cA_P^2$ >= 16.4, separate tests <= 3.0, tests on all $c_0+c_1x_1$: 23.9.) A sum of such pairs, far from each other, gives one pair of measures. Replacement in Remark 12.5(c):
```latex
For $n\ge2$ we do not know whether the tests of $T$ on the functions $(c_0+c_1y_i)\one_R$ and of $T^*$ on the functions $(c_0+c_1x_i)\one_R$, for all cubes $R$ and all $c_0,c_1\in\C$, are sufficient for one Riesz transform. They imply $\cA_P<\infty$: only these functions were used in Section~\ref{ss:PKii}. (Tests on $\one_R$ and $x_i\one_R$ separately are not sufficient, as one sees if one translates the measures in (a) by a long vector in the direction of $e_1$.)
```
Section 1.7(1):
```latex
we do not know whether tests on $\one_R$ times the affine functions of the one variable $x_i$ are enough (Remark~\ref{rem:simple}(c)).
```

### Issue 4 (cosmetic). Remark 1.7, line 244, against Section 2.1(b), line 256
Remark 1.7 says that (1.8), (1.9) are used only for cubes in general position. In Section 2.1(b) they are used for cubes with the centre t, sigma({t}) > 0; such a cube is not in general position, because t lies on the boundaries of its dyadic subcubes. Replace "for one cube $R$ with centre $t$ and let $\ell(R)\to0$" by "for one cube $R\ni t$ and let $\ell(R)\to0$" (nothing else changes: $\sigma(R\setminus\{x\})\ge\sigma_t$ and $\ell(R)+|x-c_R|\to|x-t|$ for $x\ne t$).

### Issue 5 (minor, overstatement). Abstract, line 73
"we also characterize the boundedness of ... all operators whose kernel is the product of a polynomial and a non-degenerate kernel": Theorem 1.4(ii) proves this only if $P(t,t)=0$ at every common point mass t of $\sigma$ and w (otherwise $\cA_P=\infty$ and (i) is empty). Replace by
```latex
and of all operators whose kernel is the product of a polynomial and a non-degenerate kernel (if the polynomial vanishes at the common point masses), by tests on polynomials times indicators of cubes.
```

### Issue 6 (cosmetic). Section 1.7(2), line 234
The global tests are used at two more places: for the top cube $Q_0$ (Section 10.2, $\nu$ lives on $Q_0'\not\subset Q_0$) and in Lemma 5.3 (the sum over $\cS(y)$ contains cubes S with y outside S). Replace the last sentence by
```latex
We use the global tests for pairs of cubes of comparable size, for the top cubes, in Lemma~\ref{lem:nodes} (common point masses), and in Section~\ref{sec:nondeg}.
```

### Issue 7 (cosmetic). Section 1.7(4), line 238
The Hilbert transform is one of the kernels of the paper. "We know of no analogue for the kernels in this paper" should read "We know of no analogue for the other kernels in this paper".

### Issue 8 (cosmetic). Bibliography
Notes that belong to the older papers, no number is quoted here: [LT] "(theorem number as there)", [Sa22] "(theorem number as there)", [SW23] "(lemma number as there)", [SW25] "(theorem number as in the arXiv versions 5 and 6)": delete. [LSU] "(lemma number as there)": "(numbers as there)", because Conjecture 1.17 and Remark 1.18 are quoted. All DOIs, volumes and pages were compared with Crossref: correct.

### Issue 9 (cosmetic). Remark 6.2, line 677
(6.1) is a condition for all $P\in\cS$, but $m_P$ is defined only for cubes with children. Add "and $m_P=0$ for the smallest cubes" after "$m_P=e(S)-e(P)$".

## The sheet (problem_P.tex; problem_S.tex differs only in three places: label, "Not answered"/"Not covered", first line of Section 3)
Theorems 5 (= Theorems 1.1, 1.2, Corollary 1.3) and 6 (= Theorem 1.4, Corollaries 1.5, 1.6, Proposition 12.4) agree with the paper and are correct; the proofs in brief are correct. To repair:
- S1 (minor, = Issue 1). "Credits for Theorems 5 and 6": replace "Quadratic tests and quadratic $A_p$ conditions were introduced by Hyt\"onen and Vuorinen \cite{HV};" by "Quadratic tests and the quadratic $A_p$ condition were introduced by Vuorinen \cite{V16,V17} for dyadic operators; for the Hilbert transform see \cite[Section~4]{HV};". Section 2, item "$p\ne2$", add in front: "For well localized operators, which are the subject of \cite{NTV08}, Vuorinen \cite{V16} proved that quadratic tests characterize the boundedness for all $1<p<\infty$; he quotes an unpublished example of Nazarov, related to Haar multipliers, which shows that tests on single cubes do not suffice for $p\ne2$."
- S2 (minor, = Issue 3). "What remains open" (1): replace "whether tests on $\mathbf 1_Q$ and on one linear function times $\mathbf 1_Q$ suffice" by "whether tests on $(c_0+c_1x_i)\mathbf 1_Q$, $c_0,c_1\in\R$, suffice".
- S3 (minor, = Issue 2). Same credits paragraph, after "uses the normal component of the Riesz kernel.": add "For arbitrary measures \cite[Theorem~3]{S19} bounds $\|T(p\mathbf 1_Q)\|_{L^2(w)}$ by $\sigma(Q)^{1/2}\sup_Q|p|$, not by $\|p\mathbf 1_Q\|_{L^2(\sigma)}$, which (H) requires; so Theorem~\ref{t:all}(iii) does not follow from these two results."
- S4 (cosmetic). After Theorem 6: "every even or odd $\Omega\in C^\infty(S^1)$": "every real even or odd" (the theorem is stated for real kernels).
- S5 (cosmetic). After Theorem 5: "polynomials are needed for the tests; ... indicators are enough": "polynomials are used in the tests; ... indicators are enough".
- The sentence "The blind reconstruction of Theorem 5 is not finished yet" and the label "passed ... blind reconstruction" contradict each other until it is finished.

## Section 12 and the appendix, result: no gap
Section 12.1: $\beta^{\mathsf T}\mathcal T^*G=T_{a,b}^*(\alpha^{\mathsf T}G)$ checked with all conjugations. 12.2: on the support $|(z,z')|\le\sqrt{17}|z|$; $M(n+m,2)=n+m+1$ is exactly what (1.12) gives; $\widehat k$ vanishes near $z=0$, $z'\ne0$. 12.4: $\sum_iMe_ie_i^*M=M$, $r\eps^2=\frac14$, the constant $\Lambda_0$, $\sum_j2^{jn-j(2n+2m)}\le2$ recomputed. Proposition 12.4: (1)-(5) rederived line by line (uniqueness of Q in (1): the smallest Cantor interval that contains two of them has its centre between them; $4\epsilon\le|u-v|$; $(\int_E|t|)^2\le\frac8J\varpi(E)$; the lower bound $2^{-\mathsf N}4^{\mathsf N}J=2^{n+1}J$), and all constants computed for n=2, J<=6 and n=3, J<=5 (`prop124.py`): for n=2, J=3,4,5,6 the constant in (1) is 1257, 1271, 1272, 1272, the one in (2) divided by J is 683, 708, 724, 738, the tests of T 1257, 1271, 1272, 1272, those of T* 796, 937, 1020, 1072 (they level off), and norm^2/J is 724, 756, 774, 785 (>= 8 is claimed). Appendix: Lemmas A.2-A.7, B.1-B.4, B.6, C.1, C.2, Propositions C.3, C.4 and D rederived; the two exponents in (A.9) ($n+\frac12$ and $\ge n$, constant independent of $\kappa$), $\eta=\frac1{2(n+1)^2}$, and the telescoping sums with $q_P$ are right. The restriction from [GK] and the hand edits leave no gap.

## The points of STATUS.md
1. (3.9)-(3.13), one u for two families: correct (monotonicity in u; compactness; the values +infinity are handled by u' and eta).
2. (P4): p=2 with exponent 1/2, p>2 with exponent 1: correct. Lemma 7.1 for pairs that are not inside: correct; it uses (K1) at the cube $Q(\eta)$ itself and $\gamma'/\gamma=16(N+1)$.
3. Stopping cubes and (7.2)-(7.6): correct; the leaves in the stopping cubes keep the old $Q(\eta)$ in $m_P(\eta)$ and get the new cube $Q''(\eta)$, the difference is in $Y'$.
4. The new data of Step B are in the class with m+1: correct; $\lambda(S)$ depends on the grid only, not on the stopped tree.
5. Heavy and light cubes: correct; $N_1>B$ is used in the two terms of III only.
6. Common point masses in the dual sum: correct; Part (ii) needs $2l_k>h(t)$ and k>=1, the case k=0 is separate.
7. Lift: correct. 8. Proposition 12.4: correct. 9. Appendix: no gap. 10. Credits: issues 1 and 2.
Direct attack on Corollary 1.3 (`theorem12.py`: hill climbing over pairs of measures on grids, n=1 Hilbert, n=2 one Riesz transform and Beurling-Ahlfors): the quotient norm/(A_2 + tests) does not grow with the size of the grid (<= 0.63). Lemma 3.1 (`lemma31.py`, random non-doubling trees): largest constant in (b) for depth 2, 4, 6, 8: 10.9, 10.7, 13.7, 13.1 for $A_0\le5$ and 37.8, 45.5, 53.4, 56.5 for $A_0\le20$; consistent with a bound C($A_0$), which is proved in the text. These programs are only sanity checks; the verdict rests on the derivation by hand.

## Quoted results
Verbatim quotations of [NTV08] and [NRTV13]: correct (p. 1 of both arXiv PDFs). [LSU, Conjecture 1.17, Remark 1.18], [SSU14, Remark 1], "general T1 conjecture" and "no known counterexample" in [ASU24], [LSVW, Theorems 1.1, 3.1, Section 3 (regular cubes)], [LSSW2, Theorem 1.1, Corollary 5.5], [LT], [LW], [TTV], [CT], [GK, Theorems 1.2(c), 1.4, 1.5]: the statements agree with the use in the paper. Wrong or incomplete: [HV] (issue 1), [Sa19] (issue 2). Of [LW], [TTV], [Sa22], [SW23], [SW25], [Sa26], [ALSU25], [ALSU26] only the abstract and the first pages were read. Not opened: [CS], [GR], [AHMTT], [Mu], [NTV03], [L], [LSSU], [Hy]; they are quoted for well-known facts. In the arXiv listing (math.CA, "two-weight", the 60 newest entries up to 30 December 2026, titles only) no other paper on general kernels was found.

## Formal points
First page, running head and pdfauthor "Curated by Paata Ivanisvili": yes. Acknowledgment sentence: yes, verbatim. No e-mail addresses, no other product names. No undefined or doubled labels, all 31 entries cited.

## Optional improvements
(a) Definition 6.3: say that $\lambda(S)$ depends on $\cG$ only (used silently for $\cS_{T'}$). (b) Lemma 5.3, "hence $\cS(y)$ has at most C elements": add "because these cubes are disjoint, have side at least $c|y-t|$ and meet a ball of radius $\frac12|y-t|$" (their sides are not bounded from above). (c) After (7.2): $\rho_P=0$ if $a(P)=0$. (d) After Theorem 1.1: for n=1, k=1/(x-y) this is [HV, Conjecture 4.2]. (e) Section 1.7(1): "for any degenerate kernel" - "for any degenerate kernel that is not trivial".

## Log

- 09:00 PT: first pass finished (main.tex line by line, compiled PDF beside it). 09:16 PT: second pass finished (points of STATUS.md, programs, sources, sheet). Reports of the other auditor and the blind reconstruction of A were not opened; the audits in the target folder were not used.
- Sources opened (arXiv PDF): NTV08, NRTV13, LSU, SSU14, AST24 (= 2111.06277v5), HV, LSVW, LSSW2, LT, TTV, Sa19, Sa22, AST25, AST26, CT, RSW, and (not cited in the paper) Vuorinen 1412.2127, 1504.05759. Two credit problems found, see issues 1 and 2 (origin of the quadratic conditions; relation of Corollary 1.3 to [Sa19, Theorem 3]).
