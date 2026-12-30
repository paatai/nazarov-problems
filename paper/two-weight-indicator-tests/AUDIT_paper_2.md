Curated by Paata Ivanisvili

# N017 paper audit, referee 2: "Two-weight inequalities for Calderon-Zygmund operators: quadratic tests on indicators in all dimensions"

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 9 (issues 1-9). Cosmetic: 2 (issues 10, 11).
main.tex md5 1d5dcdbe2b0dca99206302be683cdf96 (39 pages; the source was read completely, line by line; the text of the PDF is identical with that of a new compilation of this source with the same fonts, and all pages were looked through for the layout). Sheet: problem_P.tex md5 5b7ba18111dcf05f7295be9192d789a3, problem_S.tex 986f44c36ea222d057b246be9a186dfa (they differ in three lines about the label only).
Time: started 2026-12-30 08:45 PT, finished 2026-12-30 09:28 PT.
Not read: n017_AUDIT_paper_1.md, n017_A_blind_reconstruction.md.

All theorems, lemmas and propositions are true as printed and their proofs are complete. The one false sentence is in a remark (issue 4: Remark 12.5(c), if the tests are read as printed). The other issues are wording in the abstract, the introduction, two remarks and the sheet.

## Table of statements

| Statement | Result | Comment |
|---|---|---|
| Theorem 1.1 (non-degenerate kernels, all p, n) | VALID | Section 11; also n = 1, p < 2, values in C^q |
| Theorem 1.2 (all smooth kernels) | VALID | Sections 2-10, every step derived again |
| Corollary 1.3 (p = 2, one-tailed A_2 with holes) | VALID | |
| Theorem 1.4 (polynomial times kernel) | VALID | the kernel P k_0 is not "truncated" in the sense of 1.2: issue 2 |
| Corollaries 1.5, 1.6 | VALID | the text after 1.6 needs n >= 2: issue 5 |
| Remark 1.7 (closed cubes) | VALID WITH FIX | cubes with centre t in (2.2) are not in general position: issue 3 |
| Lemmas 2.1, 2.2 | VALID | |
| Lemmas 3.1, 3.2, 3.3 | VALID | values in (-inf, inf] in 3.3 are handled correctly |
| Section 4, (4.1)-(4.4) | VALID | N_1 - B >= 1/4 also for p = 2 |
| Lemmas 5.1, 5.2, 5.3 | VALID | |
| Proposition 6.1, Remark 6.2 | VALID | m/6 recomputed; not used later |
| (P1)-(P5), Theorem 6.4 | VALID | |
| Lemma 7.1, Proposition 7.2, Step B | VALID | new data are in the class with m+1 |
| Section 8 (heavy and light cubes) | VALID | |
| Proposition 9.1 | VALID | common point masses in 9.3: correct |
| Section 10 | VALID | |
| Remarks 12.1-12.3 | VALID | |
| Proposition 12.4 (new) | VALID | derived again and computed |
| Remark 12.5(a) | VALID | computed: norm^2 = 2J, tests <= 3 |
| Remark 12.5(b) | VALID, proof too short | the sheet uses it as Theorem 6(iii): issue 7 |
| Remark 12.5(c) | VALID WITH FIX | literal reading false: issue 4 |
| Theorem A.1, Lemmas A.2-A.7, B.1-B.4, B.6, C.1, C.2, Propositions C.3, C.4 | VALID | the restriction from [GK] leaves no gap |
| Sheet, Theorems 5 and 6 | VALID | wording: issues 1, 4, 8, 9 |

## Issues

Line numbers are those of main.tex (md5 above). All replacements for main.tex were applied to a copy; each old text occurs once, and the result compiles without errors (40 pages; one page is 2.6 pt too high).

**1 (minor). Abstract, line 73; sheet, line 44; QUESTION.md, row 2 of the table.** "All operators whose kernel is the product of a polynomial and a non-degenerate kernel" is more than Theorem 1.4(ii) proves: there P(t,t) = 0 is needed at the common point masses. And "the A_2 condition is not necessary" is false for some of these kernels (P = 1; the Hilbert kernel for n = 1). New text in the abstract:
```latex
and of all operators whose kernel is the product of a polynomial $P(x,y)$ and a non-degenerate kernel, by tests on polynomials times indicators of cubes; here $P(t,t)=0$ is assumed at every common point mass $t$. For these kernels the $A_2$ condition is in general not necessary, and we determine
```
New text on the sheet:
```latex
The same is true for every kernel that is the product of a polynomial $P(x,y)$ and a kernel without zeros, if $P(t,t)=0$ at every common point mass $t$. The $A_2$ condition is in general not necessary here, and the condition that takes its place
```

**2 (minor). Section 1.4, line 169.** (1.13) is defined "for an operator T with a truncated kernel", and then used for the cut-off of P k_0. If P is unbounded (for example P = x_1), this kernel is unbounded, so it is not truncated in the sense of Section 1.2. The proof is not affected (it uses the bounded kernel (12.3)). New text:
```latex
The kernels $k_{a,b}$ need not be bounded, but they are bounded on bounded sets and vanish for $|x-y|\ge b$; so $T_{a,b}f$ and $T_{a,b}^*g$ are defined by \eqref{eq:T} for all $f\in L^2(\sigma)$, $g\in L^2(w)$. For such an operator $T$ let $\cB_P(T)$ be the least constant such that for all cubes $R$
```

**3 (minor). Section 2.1(b), line 257, and Lemma 2.2, line 343, against Remark 1.7.** The remark says that (1.8), (1.9) are used only for cubes in general position. (2.2) uses cubes with centre t, sigma_t > 0; then t is a vertex of the dyadic subcubes, so these cubes are never in general position. This is fix I6(b) of the hostile audit of text A; STATUS.md lists it as done. New text, line 257 and line 343:
```latex
(b) Let $\sigma_t>0$. We use \eqref{eq:Ap} for one cube $R\ni t$ in general position (Remark~\ref{rem:closed}) and let $\ell(R)\to0$.
```
```latex
and a decomposition of $\R^n$ into half-open cubes $Q$ of side $b$ for which all cubes $3Q$ are in general position:
```

**4 (minor; false as printed). Remark 12.5(c), line 1334; Section 1.7(1), line 232; sheet, line 397.** "The tests of T and T* on 1_R and y_i 1_R, respectively x_i 1_R ... imply A_P < infinity." Section 12.4 uses the functions 1_R beta^T e_i, that is, all combinations 1_R (c_1 + c_2 y_i). For the two functions separately the claim is false: translate the measures of Remark 12.5(a) by J e_1. On supp sigma we have y_1 = J, so the test on y_1 1_R is the test on 1_R; on supp w we have |x_1 - J| <= 1/2, and ||T*(x_1 1_R)|| <= J ||T* 1_R|| + ||T|| w(R)^(1/2) with ||T||^2 <= 2J. So all these tests hold with one constant, but A_P^2 >= cJ and ||T||^2 >= cJ. Computed (n = 2, J = 4, 8, 16, 24): squares of the test constants <= 3.0, norm^2 = 7.9, 15.9, 32.0, 48.0. In this reading the "open" question of Section 1.7(1) has the answer no. New texts, line 1334, line 232, sheet:
```latex
For $n\ge2$ we do not know whether the tests of $T$ on all functions $\one_R(y)(c_1+c_2y_i)$ and of $T^*$ on all functions $\one_R(x)(c_1+c_2x_i)$, $c_1,c_2\in\C$, are sufficient for one Riesz transform. They imply $\cA_P<\infty$: only these functions were used in Section~\ref{ss:PKii}. It is not enough to test $\one_R$ and $y_i\one_R$, respectively $\one_R$ and $x_i\one_R$, separately: if the measures in (a) are translated by $Je_1$, then these tests hold with a constant that does not depend on $J$.
```
```latex
we do not know whether tests on the functions $c_1+c_2x_i$ times indicators are enough (Remark~\ref{rem:simple}(c)).
```
```latex
it is not known whether tests on the functions $c_1+c_2x_i$ times $\mathbf 1_Q$ suffice.
```

**5 (minor). Section 1.4, line 205.** For n = 1 the hyperplane {x_i = 0} is a point, sigma = w is a common point mass, (1.10) is 0, and for the Hilbert kernel (1.10) is necessary (Section 11). It is necessary as well if Omega_m has no real zero. New text:
```latex
For $n\ge2$ the usual $A_2$ condition is in general not necessary here. For example, let
```

**6 (minor). Section 1.5, line 214.** "We know of no earlier result" for one Riesz transform contradicts the first sentence of the same paragraph: [LSVW, Theorem 3.1] is a sufficient condition for each component. New text:
```latex
For a single Riesz transform in $\R^n$, $n\ge2$, and arbitrary measures we know of no earlier characterization.
```

**7 (minor). Remark 12.5(b), line 1334.** Theorem 6(iii) of the sheet (one pair with bounded tests, finite suprema and N = infinity) has no other proof than this sentence, and the sentence does not treat A_P. The claim is true. Complete text, checked:
```latex
(b) \emph{One pair of measures.} Let $\sigma=\sum_J\sigma_J'$ and $w=\sum_Jw_J'$, where $\sigma_J'$, $w_J'$ are the translates of $\sigma_J$, $w_J$ by $8^{J+1}e_2$. These measures are locally finite. For $J\ne J'$ the supports of $\sigma_J'$ and $w_{J'}'$ have a distance of at least $2^{J+J'}$; since $\int x_1^2\,dw_{J'}'=1$ and $\sigma_J'(\R^n)\le2$, the part of $T_{a,b}$ from $L^2(\sigma_J')$ to $L^2(w_{J'}')$ has a Hilbert--Schmidt norm of at most $2\cdot2^{-(n+1)(J+J')}$. The sum of these numbers is finite, and the parts with $J=J'$ are orthogonal to each other. So the tests on indicators hold for $\sigma,w$ with a constant $C$. In $\cA_P^2$ the terms with $J\ne J'$ are at most $C2^{-(2n+2)(J+J')}$, because $\ell(R)+|y-c_R|\ge c|x-y|$ for $x\in R$. If $R$ meets the supports of several of the $w_J'$, then $\ell(R)\ge8^J$ for all these $J$, and the terms with $J=J'$ are at most $2\cdot8^{-(2n+2)J}$; if $R$ meets only one of them, we use \eqref{eq:noind}. The second integral is similar. So $\cA_P<\infty$, but $\sup_{a,b}\norm{T_{a,b}}=\infty$.
```

**8 (minor). Sheet, lines 227-228; the same in targets/two-weight-all-exponents/INTEGRATION.md, part (b).** Conjecture 1.17 of [LSU] has the classical A_p condition (averages over the same cube); Theorem 5(iii) has the one-tailed A_2 conditions, which are stronger. The paper says this correctly (Section 1.5). New text:
```latex
For $p=2$ part (iii) proves the sufficiency in Conjecture~1.17 of Lacey, Sawyer and Uriarte-Tuero \cite{LSU}, called the general $T1$ conjecture in \cite{AST24}, for kernels with $n+1$ derivatives, if the classical $A_2$ condition is replaced by the one-tailed conditions and the local tests by global ones.
```

**9 (minor). Sheet, line 160.** "For one Riesz transform and p = 2 they are one too": "they" are "the tests alone"; tests on indicators are not a characterization for n >= 2, by Theorem 6(iii). New text:
```latex
for one Riesz transform and $p=2$ the tests on polynomials of degree at most $n+2$ are one, by Theorem~\ref{t:oneR}.
```

**10 (cosmetic). Bibliography, lines 1792-1812.** Notes left over from the older papers: no lemma or theorem number of [LT], [Sa22], [SW23], [SW25], [HV] is quoted here. Delete "(theorem number as there)" in [LT] and [Sa22], "(lemma number as there)" in [SW23], "(theorem number as in the arXiv versions 5 and~6)" in [SW25], "numbers as in" in [HV]; in [LSU] write "(numbers as there)".

**11 (cosmetic). Section 1.7(4), line 238.** The Hilbert kernel is one of the kernels of this paper. New text:
```latex
We know of no analogue for the other kernels in this paper.
```

## Optional improvements

1. Section 1.5: [HV, Conjecture 4.2] says that the global quadratic tests characterize the boundedness of the Hilbert transform; it is proved in [LSSW], and Theorem 1.1 is this statement for all non-degenerate kernels in all dimensions. One sentence.
2. Section 1.5, "General kernels": for non-degenerate kernels and p = 2 the tests on polynomials alone characterize the boundedness [GK, Theorem 1.2(a)]. This is the older answer to the printed question for p = 2, and it should be named.
3. Section 10: add the remark on measurability that stands at the end of Appendix D. In 10.1 "good" is defined only for cubes that meet K_0, so interpolate on functions that vanish off K_0.
4. (A.2): add "0/0 = 0".
5. (1.2), (1.12): say that |D^j k| is the norm of the j-linear form; Section 12.4 uses exact constants.
6. Remark 12.1: the example refutes A_P <= C sup B_P without the hypothesis P(t,t) = 0, not the two-sided estimate of the norm (for P = 1, m = 0 this holds by Theorem 1.1). One sentence.

## What was checked, and how

- **Sections 2-10 (main theorems).** Every display derived again. Main points: (2.2)-(2.5) and the recursion for F_m; (2.8), also at common point masses; the case p-1 in (2.11); identity (3.3), (3.4), (3.5) and the telescoping sums, with points of R_S as children; Lemma 3.3 for both families, with values +infinity and with the omitted pairs; 1-1/s = 1/(p-1), N_1 = N+3/4, N_1-B >= 1/4; (4.3) for i <= 2; Lemma 5.1(b), (c), also for t in Q_0 or Q_0' only; number of cubes in S(y) in Lemma 5.3; (P4) in the four cases (F), (B), p = 2, p > 2; (6.7), (6.8); Lemma 7.1 for pairs that are not inside (gamma'/gamma = 16(N+1) > 4N_1); rho_P (Jensen), sparse stopping cubes, (7.4) to Proposition 7.2, membership in the class with m+1 for the trees S_T' and for Step B; Section 8, terms I, II, III; (K1) with lambda(S), (K2) for pairs that are not inside, (9.7), (9.8), the three parts in Section 9.3; interpolation, parts (I)-(III) and the order of the constants in Section 10.
- **Section 11.** Far points, covering by at most C cubes of each size, sum over 2^(-ln), Gaussian variables: correct for all p, n, q.
- **Section 12.** Rank-one measures, adjoint, lift (sqrt 17 < 5; faces of the grid in the new directions miss R^n x {0} for almost all shifts), Lambda_0 with eps = 1/(2 sqrt r), factor 1/4, Steps 2 and 3, the corollaries; Proposition 12.4, (1)-(5), with all constants (4^N J, 8/J, 2^N J).
- **Appendix.** Read as an independent text: no step uses something that was cut out of [GK].
- **Computations** (own short programs). Proposition 12.4, n = 2, 3, J <= 4: norm^2 grows linearly (n = 2: 352, 1329, 2172, 3023), squares of the test constants level off (T: 1257, 1271; T*: 796, 937 for J = 3, 4), A_P^2 too (1203, 1223). Remark 12.5(a): norm^2 = 2J, tests <= 3. Lemma 3.1(b): constant grows with A_0, not with the depth. Proposition 6.1, gradient search over all data, depth 2 to 7: with the factor 2^d the best ratio is 2.66, 3.24, 3.68, 4.00, 4.25, 4.43 for D = 1 and 2.91, 3.72, 4.42, 4.95, 5.47, 5.78 for D = 2 (increments decrease); without the factor it grows linearly (D = 1: 4.98, 5.82, 6.59 for depth 5, 6, 7), as Remark 6.2 says. Lemmas B.1, B.3, B.4 (n = 1, random measures, also nearly singular moment matrices): B.1 has the constant 1, the ratios in B.3 and B.4 stay below 1.4. Lemma 2.1 (n = 1, p = 2, 4000 random nested clusters): norm <= A in all runs. These runs illustrate; they prove nothing.
- **Sources opened** (arXiv PDFs): NTV08 and NRTV13 (both quotations are verbatim), LSU (Conjecture 1.17, Remark 1.18), LSVW (Theorems 1.1, 3.1, regular cubes), LSSW (Theorem 1.1, Corollary 5.5), ASU23, ASU24, ALSU25, ALSU26, HV, SSU14 (Remark 1), LT, TTV, CT, LW, Sa19, Sa26; GK (Theorems 1.2(c), 1.4, 1.5) and QL. The statements agree with their use, up to issues 1, 6, 8. Of most of them only the statements and introductions were read. Not opened: CS1, GCRF, Mu, AHMTT, NTV03; downloaded but not compared: Hy, L, LSSU, RSW, Sa22, SW23, SW25.
- **Novelty.** Search of arXiv (math.CA, two-weight, until 22 December 2026) and of the web: no other result on general kernels or on one Riesz transform with arbitrary measures was found.
- **Formal points.** First page, pdfauthor, acknowledgment sentence: correct. No undefined references, all 31 references are cited, no e-mail addresses, no names of companies or products except in the acknowledgment.
