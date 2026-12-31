Curated by Paata Ivanisvili

# Paper audit 2 (hostile, independent): `paper/one-riesz-transform-two-functions` (N017), version 0.9

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 2, both in the introduction (one sentence on the literature is false for p != 2; one claim on kernels that change their sign has no proof). Cosmetic: 1. The theorems, all lemmas and all proofs are correct as printed; no constant has to be changed.

- Text read: `EX/integration/n017v5/paper/one-riesz-transform-two-functions/main.tex`, md5 fa7fb6c6922bafc44da4eaa51e29af1d (986 lines), `main.pdf`, md5 207c4b03a1786025e8a1f6cc41a85c11 (22 pages).
- Time: 30 December 2026, 11:24 to 11:40 PT. The report `_1.md` of the other auditor and the files `n017_B3_blind*` were not opened. In the hostile audit of the source text I read only the passages on kernels that change their sign, after my own check of Section 8.
- Method: every line was derived by hand in the order of the text, with all constants. Own programs: small examples, margins of all exponents (Section 4).

## 1. Statements

| Statement | Result | What was checked in particular |
|---|---|---|
| Theorem 1.1 | VALID | Section 2.1: comparison of T_(a,b) with the smooth kernel K_(a,b), Hilbert-Schmidt blocks <= C A; (1.5) see below |
| Theorem 1.2 | VALID | follows from Proposition 3.1; the norm is finite before the absorption 2 delta^(1/2) norm T <= norm T/2 |
| (1.5), quoted from [IT, Section 12.4] | VALID | source opened, Steps 1-3 derived again; only the functions c_0+c_1 y_1 are tested there; P(t,t) = 0 |
| Lemma 2.1, (2.3)-(2.7) | VALID | probability of bad cubes 8n 2^i (l(J)+2 rho)/L; N_1 >= N+2 |
| Proposition 3.1 and Section 3 | VALID | (3.1) kills affine functions of x_1; pairs (I), (II), (III); shells with bounded overlap; (3.4) |
| Definition 4.1, (4.1)-(4.4), Section 4.5 | VALID | derivatives of order at most N_0+2 = n+5; pairs that are not inside have d <= C_kappa; (K1)-(K3) for the data of T |
| Theorem 4.2 | VALID | m = D: Section 5; step: Section 6 |
| Lemmas 5.1, 5.2, 5.3, 9.1 | VALID | (9.1); L_P <= m-hat_P for beta = 1/2; Y_P is a contraction for the form sigma-hat(P); polynomials of degree 1 |
| Lemma 5.4, (5.4)-(5.6) | VALID | decomposition of z_P; the matrices M_(P') have a sum <= 3 m-hat_P |
| Lemma 6.1 | VALID | (ii): the exponent eps_0 gamma'/(2 gamma) is far above 2 N_1; W_Q sees only deep J |
| Proposition 6.2 | VALID | e_1 >= 1: Section 7.1; e_1 = 0: Sections 7.2 to 8.4 |
| Sections 6.3 to 6.5 | VALID | (K1) for v' in both cases of e_1; data on the stopped trees; telescoping of f^(U); parts and orthogonality; (6.10) |
| Proposition 7.1 (key estimate) | VALID | see Section 2 |
| Lemma 8.1 (chain) | VALID | see Section 2 |

There is no circular use: Lemma 2.1 needs Lemma 9.1 only; Section 9 uses nothing from Sections 5.2 to 8.

## 2. The points to attack (list in STATUS.md)

1. *Far field, (8.15)-(8.17).* z lies in R_I, y outside R_(I''), so z != y and K(z,y) > 0; the inequality is multiplied by K(z,y) and not by K(x,y). The error in (8.16) is relative to K(x,y), because log K is Lipschitz at the scale |x-y| on the segment from x to z. gamma d(J,R_I) <= eps (i-I) uses i-I > C_4(R_I). Result -1/4 + 1/8 = -1/8, as claimed.
2. *Alternative (1b).* The points z with z_1 > x_1 see the mass {y_1 < x_1} of A_(P_l) at least as far away as x; with (2.2) for R_I one gets the factor 2^(2NI), which is allowed in (8.10).
3. *Case 2.* The maximal value of 2^(-(1-3 eps) i) Z_(R_i) gives (8.11) for l+1 between R_(I'') and R_i; below, all terms together are at most (3+C_5) c_kappa^(-1) 2^(-(1-3 eps) C_4) z_(l+1). C_5 depends on C_3 and s only, so C_4 can be chosen last.
4. *Exit with I'' >= i_*.* i_* <= I+C_4(R_I) turns 2^(2N i_*) into C_kappa 2^(2NI) 2^(2N (gamma/eps) d(J,R)); (2.5) covers this.
5. *Section 8.4.* The product of the three estimates has the exponents (worst case over n <= 12 and all mu) -0.85 for E, -31 for I, -1.97 for delta_0, -0.25 for j. The factor 2^(2 mu E) from (8.6) enters only with the power theta. For a pattern B determines all P_l, so the sum over P in (ii) is a sum over disjoint cubes.
6. *Classes (V), (U) with nested J.* For fixed x and B there is one J per generation, and (8.5) gives a geometric sum before the sum over B; cubes of B_2 are disjoint, cubes of B_1 belong to R, where the sum of the rho_B is at most 3 C_2.
7. *Section 7.4.* The averages over P\P' are averages of averages over the other children; the hypothesis of (2.4) also holds for children that do not belong to R, since R is closed upwards.
8. *Section 6.5.* v_pi(x^e) = 1-1 = 0; (K1) for the parts costs a factor 8; (K3) is the variance identity.

## 3. Changes

**1 (minor, has to be made). Section 1.2, line 120.** "If one of the two measures is doubling, then tests on indicators alone are sufficient, for all 1<p<infinity". In [DC, Theorem 1.1] the tests for p != 2 are *quadratic* (families of cubes, (1.3), (1.4) there). For tests on single indicators the sentence is false: for every p != 2 Alexis, Luna-Garcia, Sawyer and Uriarte-Tuero constructed two *doubling* measures on R^2 with the scalar A_p condition and all scalar tests for one Riesz transform R_j, for which R_j is not bounded (J. Lond. Math. Soc. 113 (2026), e70385; arXiv:2308.15739). The sheet N017 says this correctly.

OLD:
```latex
If one of the two measures is doubling, then tests on indicators alone are sufficient, for all $1<p<\infty$ \cite[Theorem~1.1]{DC};
```
NEW:
```latex
If one of the two measures is doubling, then tests on indicators alone are sufficient for $p=2$ \cite[Theorem~1.1]{DC}; for $p\ne2$ this holds for quadratic tests on indicators (loc.\ cit.), but not for tests on single indicators, not even if both measures are doubling \cite{ALSU};
```
OLD:
```latex
\bibitem[CT]{CT} A.~Culiuc and S.~Treil,
```
NEW:
```latex
\bibitem[ALSU]{ALSU} M.~Alexis, J.~L. Luna-Garcia, E.~T. Sawyer, and I.~Uriarte-Tuero, \emph{The scalar $T1$ theorem for pairs of doubling measures fails for Riesz transforms when $p$ not $2$}, J. Lond. Math. Soc. (2) \textbf{113} (2026), no.~1, Paper No.~e70385, \doi{10.1112/jlms.70385}; arXiv:2308.15739.
\bibitem[CT]{CT} A.~Culiuc and S.~Treil,
```

**2 (minor). Section 1.5, last sentence (line 154).** The claim that Lemma 8.1 is false for some K that change their sign is not proved in the paper, and it is not clear what Z_P means for such K. The claim is right with |K| in Z_P; a short example (I checked it: norm of T and A are at most 1.5, independent of W) can be given.

OLD:
```latex
The present proof does not apply to them, because Lemma~\ref{lem:chain} is false for some kernels $K$ that change their sign.
```
NEW:
```latex
The present proof does not apply to them: Lemma~\ref{lem:chain} is false for some kernels $K$ that change their sign, with $|K|$ in place of $K$ in the definition of $Z_P$. An example for $n=2$ is $K(x,y)=(x_2-y_2)|x-y|^{-4}$, $\sigma=\delta_{(0,-1)}+m\,\delta_{(0,M)}$ and $w=\tau^{-2}\delta_x+W\delta_{(0,3/10)}$ with $x=(\tau,0)$, a small $\tau>0$ and a large $M$, where $m$ is chosen such that $T\one(x)=0$. The mass $W$ contributes neither to $\norm T$ nor to $\cA$, and both numbers are bounded. If $P$ contains $x$, $(0,-1)$ and $(0,\frac3{10})$ but not $(0,M)$, then $Z_P(x)\ge\tau/2$, while $T_B(x)=T_S(x)=0$ and $\varsigma_R^2\le(1+m)/W$ for $R\supseteq P$. So none of the three statements holds if $W$ is large.
```

**3 (cosmetic). Section 1.2.** The theorem answers a question that two companion papers leave open; this should be said (and these papers need a dated note).

OLD:
```latex
Theorem~\ref{thm:main} says that affine functions of the one variable $x_1$ are enough.
```
NEW:
```latex
Theorem~\ref{thm:main} says that affine functions of the one variable $x_1$ are enough; this was left open in \cite[Remark~12.5(c)]{IT} and \cite[Section~1.4]{DC}.
```

## 4. Own examples and programs

- *The measures of [IT, Proposition 12.4]* (n = 2, J = 1, 2, 3; all squares): ||T||^2 = 352, 1330, 2172; best constant^2 for the functions (c_1+c_2x_1)1_Q: 352, 1187, 2046; for indicators: 352, 1087, 1257. So the affine tests see the norm (quotient at most 1.06), the indicators lose it.
- *Random search* (2 to 5 points on each side, positions and masses optimized, 60 starts): largest quotient norm / affine test constant 1.15.
- *Exponents:* all conditions on the parameters in Sections 4 to 8 for n = 1,...,12 and all mu, with C_1 = 50: all margins are positive.

## 5. Quoted theorems, credits, formal points

- *What is used in proofs from outside:* (1.5) from [IT, Section 12.4] and Carleson's embedding theorem (2.4). Both are right in the form used. Everything else is proved in the text.
- *Quoted in the introduction and compared with the sources:* [LSVW] arXiv:2612.32079v1, Theorem 1.1 (vector of all Riesz transforms, arbitrary Radon measures, tests on indicators); [Hy] Theorem 1.1 (general measures, conditions with tails and holes); [CT] (cofactor argument); [GK, Theorem 1.3(ii), Lemmas 5.1, 5.3, 5.4]; [IT, Theorem 1.4, Corollary 1.5, Proposition 12.4, Sections 6 to 8]; [DC, Proposition 1.3, Section 3]. All as described, except fix 1. [RSW] arXiv:1808.01223 (wavelets orthogonal to polynomials, polynomial testing). Not opened again: [LSSUT], [L] (known statements), [NTV03] (quoted only for the method of random grids).
- *Named in the task, but not cited in the paper:* Sawyer-Shen-Uriarte-Tuero, Lacey-Wick, Hytonen-Vuorinen. No proof uses them. They treat the vector transform or elliptic kernels under side conditions, or p != 2.
- *What the paper does not prove* (Section 1.5): correct after fix 2. It says rightly that p != 2, local tests and the smallest degree for higher order transforms are open.
- *Bibliography* agrees with Crossref. *Formal:* title page, metadata and acknowledgments as prescribed; no names of companies, no e-mail addresses; no undefined, double or uncited references; nothing outside the margins.

## 6. Optional improvements

1. Include the half page with the proof of (1.5) (Steps 1 to 3 of [IT, Section 12.4] for P = x_1-y_1). Then Theorem 1.1 does not depend on an unrefereed text.
2. Section 1.2: one sentence on the earlier theorems with side conditions (energy conditions, measures of full dimension) and on arXiv:2612.37913 (vector transform, all p, quadratic tests).
3. Section 1.1: say that for n = 1 the theorem is weaker than the known one, because there indicators are enough.
4. Remove the unused macros in the preamble (`\cG`, `\cK`, `\cL`, `\cM`, `\cN`, `\cU`, `\cW`, `\cY`, `\fN`, `\fX`, `\sD`, `\wT`, `\wk`, `\arxiv`).
