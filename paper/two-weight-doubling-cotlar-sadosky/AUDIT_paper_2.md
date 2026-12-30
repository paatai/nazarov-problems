Curated by Paata Ivanisvili

# N017 paper audit, referee 2: "Two weights for Calderon-Zygmund operators: one doubling measure, and the condition of Cotlar and Sadosky"

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 5 (issues 1-5). Cosmetic: 2 (issues 6, 7).
main.tex md5 5b9741ac7294dff3ba3d0ab716eff352 (commit 5e4da5c36, version 0.96, 14 pages; the same file in EX/integration/n017v4). The text of the PDF is identical with that of a new compilation with the same fonts; all pages were looked through.
Time: started 2026-12-30 10:43 PT, finished 2026-12-30 11:10 PT.
Not read: the report of the first auditor, the audit records and the blind reconstructions named in STATUS.md, exchange/literature_check_N162_N017.md.

All theorems, corollaries, propositions, lemmas and remarks are true as printed, and the proofs are complete, given the quoted theorems. The issues concern one missing source, general sentences that say more than the one example proves, and references.

## Table of statements

| Statement | Result | Comment |
|---|---|---|
| Theorem 1.1, Corollary 1.2 (one doubling measure, all p) | VALID | given [IT, Theorem 1.2]; Sections 2.2, 2.3 derived again |
| Proposition 1.3 (one Riesz transform, moment condition) | VALID | given [IT, Theorem 1.4(ii) with Section 12.4, Corollary 1.3] |
| (1.6), class of h, (1.7), (1.8) | VALID | exact source on the line missing: issue 1 |
| Definition 1.4 | VALID | "for all f in S_0"; polarization in Section 4.2 is correct |
| Theorem 1.5 (one operator) | VALID | in (iii) also the converse holds: optional 2 |
| Theorem 1.6 (vector of Riesz transforms) | VALID | |
| Theorem 1.7 (systems in the plane) | VALID | the comment after it needs independence: issue 3 |
| Theorem 1.8 (Haar multipliers) | VALID | |
| Corollary 1.9 | VALID | |
| Theorem 2.1, (D1)-(D3), (2.4), (2.5) | VALID | quotation of [IT] exact |
| (2.6), (2.7), reverse doubling | VALID | |
| Proposition 3.1 | VALID | K = 22 is generous; quotation of the model: issue 6 |
| Section 4.1; annihilators of H for n = 1; Lemmas 4.1, 4.2 | VALID | |
| Sections 5.1-5.3, Remarks 5.1, 5.2 | VALID | |
| Proposition 6.1, both parts | VALID | the remark after it: issue 5 |
| Abstract, introduction | VALID WITH FIX | issues 1, 2, 4, 7 |

## Issues

Every old text below occurs once in main.tex. All replacements, also those of the optional improvements, were applied to a copy; it compiles without warnings (14 pages).

**1 (minor, credit). Section 1.3, line 148.** The theorem is quoted "in the form given in [NTV08]". There h is in H^1, which on the line is not correct, as the paper itself says two lines later. The form that is used here, two measures with finite integral of 1/(1+x^2) and h(x)(x+i)^(-2) in H^1(R), is in M. Dominguez, Studia Math. 95 (1990), Section III (take t = 0 there: lifting theorem and the proposition after it). I compared the statements. New texts:
```latex
By the theorem of Cotlar and Sadosky \cite{CS1}, which is quoted in \cite{NTV08}, the inequality
```
```latex
Here ``analytic'' means that $h(x)(x+i)^{-2}$ belongs to the Hardy class $H^1(\R)$; in this form, for measures on the line, the theorem is contained in \cite[Section~III]{Dom}. (In \cite{CS1}
```
```latex
\bibitem[D]{Dom} M.~Dom\'inguez, \emph{Weighted inequalities for the Hilbert transform and the adjoint operator in the continuous case}, Studia Math. \textbf{95} (1990), no.~3, 229--236, \doi{10.4064/sm-95-3-229-236}.
```

**2 (minor). Abstract, line 78; line 204; line 505.** "For larger systems ... such conditions are not trivial" is proved for one system only. In the plane it is false for all systems of Theorem 1.7, and for the n Riesz transforms in R^n it is false by Theorem 1.6. New texts:
```latex
For the system of all Riesz transforms of order two in $\R^3$ such conditions are not trivial, but they are only sufficient.
```
```latex
For larger systems in $\R^n$, $n\ge3$, this rigidity can fail, and certificates can be of use.
```
```latex
For systems of more operators in $\R^n$, $n\ge3$, there can be more annihilators, and they can be of use for weights. The following example shows this. It also shows that the existence of a certificate need not be necessary for the weighted inequality.
```

**3 (minor). Line 193, after Theorem 1.7.** The theorem assumes that 1, m_1, ..., m_M are linearly independent. "Finite systems of iterated Riesz transforms" can be dependent: R_1^2 + R_2^2 = -1. Then not every annihilator is a polynomial. The statement on certificates is still true. New text, checked:
```latex
have the symbols $\cos2\varphi$, $-\sin2\varphi$, and finite systems of iterated Riesz transforms whose symbols are linearly independent together with $1$. (If $1,m_1,\dots,m_M$ are linearly dependent, for example because of $R_1^2+R_2^2=-1$, let $c\ne0$ be a real vector with $c\cdot F=0$ for all $f$. Then $\rho(x)\,cc^{\mathsf T}$ is an annihilator for every function $\rho$. But if $m_1$ is not constant, the statement on certificates remains true: choose a basis of the span of $1,m_1,\dots,m_M$ among these functions that contains $1$ and $m_1$, write $F=EF'$ with a constant real matrix $E$, and apply the theorem to $E^{\mathsf T}NE$.)
```

**4 (minor). Line 129.** "There are measures sigma, w ... for which the tests hold and the operators are not uniformly bounded [IT, Proposition 12.4]." That proposition gives a sequence of pairs; one pair is in Remark 12.5(b) of [IT], version 1.0. New text:
```latex
and the operators $T_{a,b}$ are not uniformly bounded \cite[Proposition~12.4 and Remark~12.5(b)]{IT}.
```

**5 (minor, misleading). Line 532.** "By Theorem 1.5 there is none without auxiliary operators if a is not 0." For a = 0 there is none either: the symbol of R_jR_k is real and not constant, so case (i) applies, and v = 0 would be necessary. New text:
```latex
By Theorem~\ref{thm:one}(i) there is none without auxiliary operators, for any $a$.
```

**6 (cosmetic). Line 327.** In [IT, (6.1)] the sum is over all leaves in P, also those with Q(eta) = P; (3.1) omits them. (The proof in [IT] works without them, with the mass of the leaves strictly below P in the definition of rho_P; but this is not what is quoted.) New text:
```latex
holds with $\beta=1$ for each of the $D$ terms $m_P^i\xi_\eta^i$ in place of $X_\eta(P)$, where now the sum is over all $\eta\in P$, and if
```

**7 (cosmetic). Line 206.** Banuelos does not determine the multipliers; (2.7) there is the condition equivalent to Cotlar's identity, taken from Cotlar's proof. New text:
```latex
Cotlar's identity is equivalent to a condition on the multiplier that is written down in \cite[(2.7)]{Ban}; the identity fails for the Riesz transforms and for the Beurling--Ahlfors transform.
```

## Optional improvements

1. After Corollary 1.9 one should say how far the criterion is from working. In the cases (i), (ii) of Theorem 1.5, so for one Riesz transform, there is no certificate even without weights:
```latex
In the cases (i) and (ii) of Theorem~\ref{thm:one}, for example for one Riesz transform, there is no certificate even for $u=v=1$, although the inequality is then Plancherel's theorem.
```
2. Theorem 1.5(iii): "only if" can be "if and only if" (line 180), with this end of the proof in Section 5.1:
```latex
Conversely, let $v\le b\le Cu$. Then $2bN^0$ is a certificate with the constant $C'=2C(s^2+\varrho^2)$, because $2b-v\ge b$ and $(C'u+2b(s^2-\varrho^2))\,b\ge4s^2b^2$.
```
3. Line 512: "every smooth vector field $X$ for which $X$ and $DX$ have polynomial growth".
4. Theorem 1.7: linear independence over R and over C is the same here, because m_j(-xi) is the conjugate of m_j(xi). Section 5.3 uses it over C.
5. Section 1.4, "For the product Hilbert transform": [S98, Theorem 3.5] is for one weight; two weights are in [CS90].
6. An earlier source for the remark quoted from [CMP]: D. Cruz-Uribe and C. Perez, Ann. Sc. Norm. Super. Pisa (5) 1 (2002), 821-849, introduction: the results of Cotlar and Sadosky "do not extend to higher dimensions or more general operators".

## What was checked, and how

- **The seven places named in STATUS.md, Section 2,** were checked first and are correct (Proposition 1.3 in the stronger form, Proposition 3.1 for every beta > 0, Sections 5.1 and 5.2, Remark 5.1 and the class of h, Proposition 6.1, the upper bounds after (1.2), the credits up to issues 1 and 7).
- **Order of reading:** 6.3, 6.2, 6.1, 5.3, 5.2, 5.1, 4, 3, 2.4, 2.3, 2.2, 2.1, introduction. Every proof was derived again from the text only.
- **6.3.** Piola identity for X = x|x|^(-a) (boundary term eps^(3-a)); cof G = G^2 - (tr G)G + ((tr G)^2 - tr G^2)/2; bounds (1-a)/2 and 1/2 + a/6; high-frequency test; 21 - 15 = 6; coefficients of (xi x eta)^T A^(eta) (xi x eta) = incompatibility of A, also near eta = 0; constants 1 and 4C in (3); cylinder integral at a = 1.
- **6.1, 6.2.** (6.2), (6.3), sign changes, form of A, averages 1 and 4/3. **5.1-5.3.** Limits t -> 0, t -> infinity, r = 0, 1, 2 in (4.3), certificates, Remark 5.1 (Hermitian case, both limits), Remark 5.2 (Killing fields give exactly alpha affine, beta = beta0 + Lx).
- **4.** The class of h is the image of H^1 of the circle under the Cayley transform: f_+ = F_+/(x+i), f_- = F_-/(x+i), so h f_+ conj(f_-) dx = h F_+ conj(F_-) dtheta/2. S_0 is large enough: its closure in L^2((u+v)dx) contains (x+i)^(-1) and its conjugate. "For all f, g": the real bilinear form on S_0 x S_0 extends to all complex f, g with spectra in a compact set without 0. A certificate satisfies |h| <= 2Cu, so h(x)(x+i)^(-2) in L^1 is automatic.
- **3.** Depths, masses, (3.3), (3.4), both conditions, 3/16 >= 1/6. **2.** (D2) with 8R_1, the pointwise bound (2.4), one pair a, b for |x| <= rho_0, theta with 2(1-theta) > 1 and p'(1-theta) > 1 (possible for every p in (1, infinity)), duality with the second line of (1.2); (2.6), (2.7), annuli 2^(j-3), reverse doubling from (1.5).
- **Computations** (own programs). Null space of the polynomial annihilators of degree <= 1, 2, 3 in the plane, random f in S_0: dimension 1 for R_1, 1 for a symbol with |m| = 1, 0 for two generic symbols, 6 for (R_1, R_2), 3 for the Beurling pair. Homogeneous weights: n = 1, u = v = |x|^(-a), -0.8 <= a <= 0.9, h = kappa(-i(x+i0))^(-a) satisfies (1.6), and the integral of <NF,F> tends to 0 with the step. n = 3: minimum of -E:cof G on trace-free matrices = min((1-a)/2, 1/2+a/6), certificates found for -3 < a < 1. Proposition 3.1: beta = 1/4, 1/2, 1, 2, M <= 4, constants in (3.1), (3.2) below 2. Theorem 1.8 at finite levels: no contradiction.
- **Doubling against discrete measures** (p = 2, n = 2; w = |x|^g dx with g = 0, 3/2, -1; R_1, and a smooth Omega that vanishes on a cone of 240 degrees): largest quotient norm/tests 1.24. Proposition 1.3 with w on lines: 1.16. These random searches are weak: on the line orthogonal to e_1, where (1.5) fails, they also give only 1.11. For p different from 2 nothing was computed; the constants in (D3) blow up for p -> 1 and p -> infinity, and M(n,p) as well, in agreement with the statement.
- **Sources opened:** NTV08 (three quotations verbatim), CMP and Sadosky 2008, p. 134 (quotations verbatim), CM (Theorem 1.3), Hytonen 2021 ((1.1)), LSU (Theorem 1.24 and the remark on g = 1), Banuelos (2.7), Sadosky 1998 (Theorem 3.5), Dominguez 1990, Lindberg (introduction), [IT] version 1.0 (Theorems 1.2, 1.4, Corollary 1.3, (6.1), (11.1), Section 12.4, 12.4, 12.5), [GK] (Theorem 1.2(c)). **Could not be opened:** CS1, CS75 (last remark), CS90, GJ, PZ. Not opened: GLY, CF, Janson, Uchiyama, Wittwer.
- **Earlier results.** Short search (arXiv, web): no result on tests of T itself with one doubling and one arbitrary measure, and none that excludes a matrix condition in R^n. Related, not cited, one weight only: I. Vasilyev, arXiv:2402.12582 (log f in BMO(R^n) in terms of Riesz transforms).
- **Formal points.** First page, pdfauthor, acknowledgment sentence: correct; no undefined references; all 26 references cited; no e-mail addresses; no names of companies or products except in the acknowledgment.
