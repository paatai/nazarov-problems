Curated by Paata Ivanisvili

# Paper audit 2 (hostile): `paper/riesz-comparable-balls` (N041, N045, N050), version 1.0

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 1 (one sentence of the introduction is false for a point mass; "without atoms" is missing). Cosmetic: 3. No proof, no constant and no theorem has to be changed.

- Text read: `main.tex`, md5 23dfeea21c0bfa26762b94289dda09c3 (1535 lines), `main.pdf`, md5 f63c287aa2c60591e08a8dd4790513cd (33 pages), commit babe29bbb. At the newest commit of the branch (f804dd44f) `main.tex` and the sheets N041, N045, N050 are the same files.
- Time: 30 December 2026, 06:01 to 06:30 PT. The report of the other auditor was not opened.
- Method: first reading from the last section to the first one, every proof derived by hand, every constant computed again. Then a second complete reading in the order 4, 5, 11, 9, 10, 6, 7, 8, 2, 3, 12, again with all constants and with the original statements of all quoted lemmas next to the proof. The proofs were checked as they stand in the paper; the sources D, D2, D3 were used only for the comparison in Section 3. Short programs with random data tried to refute single identities and lemmas (Section 6).
- Numbers of statements and formulas are those of the PDF.

## 1. Statements

| Statement | Result | What was checked in particular |
|---|---|---|
| Theorem 1.1 (all s in (0,d)) | VALID | assembly: finite and comparable balls up to r_0 gives comparable balls for all r with another constant; non-integer s > 1 from Theorem 1.2, integers from Theorem 1.7, s <= 1 from Remark 12.1 |
| Theorem 1.2, both inequalities, also for infinite measures | VALID | growth 2^s n r^s (needs only s >= 1); the restriction mu' to B(x_0,R), R >= 4Nb, has the same balls in (Z1) and smaller ones in (Z2); constants independent of a, b |
| Theorem 1.3, Corollaries 1.4, 1.5 | VALID | (8.3); in 1.4(ii) the sign of the Fourier transform of K, the decay of Psi (homogeneity d-s > 0), truncations at every point |
| Theorem 1.6 (local form, all finite measures with growth) | VALID | measurability of Z; Lemma 7.1 by compactness; mu_Q <= A(6N)^(s+1) mu(B(x_Q,r_Q)) |
| Theorem 1.7 (integers) with the second part for sets | VALID | order of the constants in Proposition 10.5; Lebesgue points and density points |
| Theorem 1.8 (rigidity), Theorem 1.9 (local dimensions) | VALID | c_* depends only on d and C_0; kappa = 1/C_4 |
| Lemmas 2.1, 2.2, 2.3; formulas (2.1)-(2.10) | VALID | the constant D; independence of the pairing of a and rho; 2 Gamma((s+1)/2) = (s-1) Gamma((s-1)/2) |
| Lemmas 3.2, 3.3, 3.4, Proposition 3.1 for non-integer s | VALID | c_1 = (s-1)/C_0, C_1 = s C_0, q = 0; closedness of the class S; number of positive eigenvalues >= s-1 |
| Lemmas 4.2-4.6, Proposition 4.1 | VALID | see Section 2, points 1 and 2 |
| Proposition 5.1 | VALID | both cases; 2 D_0 >= 4 max(A_0,B_0) |
| Lemmas 6.1-6.7, Corollary 6.8 | VALID | see point 3 |
| Lemmas 7.1, 7.2, 8.1 | VALID | exponents 1/m <= 1/4; bounded overlap; lambda^(s+1) = 2^(1/2) |
| Lemma 9.1, Proposition 9.2, Lemmas 9.3-9.6, Corollary 9.7 | VALID | see point 4 |
| Lemmas 10.1, 10.2, Proposition 10.5 | VALID | Schur test with the factor 2^(-p/2); c_6 = 2^(-n) c_*/(2 C_0 D); see point 5 |
| Theorems 10.3, 10.4 (quoted) | QUOTED CORRECTLY | arXiv:1612.08052, Corollary 2.13 (U) with Definition 2.5, both extra terms equal to 0; arXiv:1501.01572, Theorem 1.1 |
| Lemmas 11.1-11.8, Corollary 11.9, Lemmas 11.10-11.12, Proposition 3.1 for integers | VALID | see points 6 to 8 |
| Remarks 12.1-12.5 | VALID, 12.5 with fix 3 | s = 1: upper density gives H^1(F) < infinity, finite curvature on {f > c}, theorem of Leger |

There is no circular use: Section 11 uses Section 2, Lemma 3.2, Lemma 9.3 (and the argument for (9.8)) and the computation in Lemma 6.2; none of them uses Proposition 3.1. Section 4 does not use Section 3 or 11.

## 2. The points to attack (list in STATUS.md)

1. *Lemma 4.3:* the contradiction is C_9 r'^m <= 3^d C_0 D r'^m, for each fixed M, so C_9 = 2*3^d C_0 D does not depend on M; only eps(M) does. The second inequality needs 1 + C_9/2 <= C_9. *Lemma 4.5:* the induction runs up to i_*+1, because C_9^i b(r) <= eps_3 T(r)/(4K) for i <= i_*; T(r) - T(t_(i+1)) <= 2K C_9^i b(r) <= T(r)/2; the tail is (r/t_*) T(t_*) <= C (b/T)^4 T. *Lemma 4.6:* with L = 3C_9 the value b(Lt) is at most (1/9 + 1/16) beta_j/C_9 < beta_j/(2C_9); after the dilation by j the range is [1/j, j/L].
2. *Lemma 4.4 for integers:* W_j is spanned by eigenvectors of P_j, so A_j maps W_j to W_j. In (4.2) the trace over an (n+1)-dimensional space is (n+1)|z - P_W z|^2/|z|^(n+3) >= 0 (also checked numerically), and div V_0 = +omega f. If |B_j| + |c_j| were unbounded, B'x = c' on the support near 0, so c' = 0 (0 is in the support) and B' = 0 (nu has a density on W). The limit is taken in C^1 for E_j, so the sign of (4.2) survives.
3. *Lemma 6.3:* at each end either the lower limit of theta is 0, and |I_r(phi_r)| <= C theta(r) is enough, or theta >= c_0, and the blow-up lies in e^perp because the integral in (6.3) converges. *Lemma 6.5:* translates, not dilates; so the bounded density and the function h survive, and the diagonal argument for repeated limits is correct.
4. *(9.8):* for 2^i > N_j one has delta_j^2 >= 1/(2N_j) >= 2^(-i-1), so the trivial bound is enough. *Lemma 9.5:* the term with a(y) uses that the integral of psi^2 a is 0; the integral over |y| > 4 rho is C rho |a(y)| |y|^(-n-2). *End of Proposition 9.2:* the error C tau is uniform in j, the denominators are >= c tau^n.
5. *Proposition 10.5:* c_7 depends on c_6 and C_12 only, C_12 on Lambda, n, d, C_0; eps_F, i_0, eps_1, A, eps are chosen afterwards. The contradiction is c_6 a_0/2 <= c_6 a_0/4. The hypotheses of Theorem 10.3 hold: the closed set is the closure of (G-y)/(2R), the common radius is r_*/R <= 1, and (10.3) gives b = C kappa_1.
6. *Lemma 11.4:* B_a enters only through Gamma; C Gamma <= 1/2 on [Q_1 t_*, 1/Q_1] and the sum of Gamma over dyadic scales is <= 6, with Q_1 independent of B_a. So C_a is fixed before B_a. *Lemma 11.5:* P(r_i) >= c r_i^(a') for every a' > 0 contradicts P(r) <= C r^a for every a > 0.
7. *Lemma 11.6:* at most C A^(1/4) steps of length at most 3 A^(1/2) dyadic scales, so the total length is C A^(3/4), much less than c_a A. The upper bound for the energy density at y uses psi(|z-y|/(lr)) <= psi(|z-x|/r) with l = 1 - 4 eta; it is correct in both cases.
8. *Lemma 11.8, Step 3:* the factor log A comes only from M' <= |y-z| <= 16 rho with M' >= rho/A; both signs of the term with omega are used. *Lemma 11.12:* the bounds for m_l are A^(3/4), A^(1/2), A^(1/4), 1. The final contradiction is c_8 <= 2 A^(-1/2).
9. *Theorem 1.2 for infinite measures, corollaries, Remark 12.1:* correct. *Credits in Section 1.5:* correct (Section 5 below).

## 3. The joints with the sources D, D2, D3

| Place | Result |
|---|---|
| (2.1) with an arbitrary exponent a instead of growth | used only for P(r) -> 0, T(r) -> 0, absence of atoms, absolute convergence, and to stop the procedure in Lemma 11.5; the constants a and Lambda enter no estimate. Lemma 6.1 returns to the class N with a = kappa |
| Section 4 without condition (L) | complete proof for all s; for integers the exponent s+1-m in Lemma 4.3 is 0, and Lemmas 4.5, 4.6 replace the decay |
| Section 6 for non-integer s | the proof needs only Theorem 1.9 and bounded density; the last space has dimension [s] < s |
| Section 9 with the top scale, (9.4) in place of (L) | (9.4) follows from theta >= kappa_1 at the same scale; it is used only up to the top scale |
| Section 10, growth from Section 8 | the first step there holds for s >= 1 |
| Section 11 under (2.1); first order Taylor expansions; Lemma 11.10 | complete; (11.1) for a = 1, 2 covers all error terms |
| Items C1, C7, C8, C10, C11 of the hostile audit of D | done in the paper, except that "without atoms" is still missing in one sentence of Section 1.1 (fix 1) |

## 4. Necessary changes

**1 (minor). Section 1.1, second paragraph, line 73.** For mu = delta_0 all truncations vanish in L^2(mu), so R_mu is bounded, and H^s(supp mu) = 0. The question is meant, and stated in the literature, for measures without atoms.

OLD:
```latex
is $R_\mu$ unbounded for every measure $\mu\ne0$ with $\cH^s(\supp\mu)<\infty$ \cite{ENV14,JN19}?
```
NEW:
```latex
is $R_\mu$ unbounded for every measure $\mu\ne0$ without atoms and with $\cH^s(\supp\mu)<\infty$ \cite{ENV14,JN19}?
```

**2 (cosmetic). Section 1.1, line 85.** Bricchi's gauge functions satisfy h(0+) = 0 (Definition 1.1 in arXiv:1501.02796, which repeats his definition). A finite set carries a measure with comparable balls up to a positive radius, but it is not an h-set in this sense.

OLD:
```latex
The compact supports of the measures with comparable balls up to a positive radius are the \emph{$h$-sets} of Bricchi \cite{Br02,Br03}.
```
NEW:
```latex
The compact supports of the measures without atoms that have comparable balls up to a positive radius are the \emph{$h$-sets} of Bricchi \cite{Br02,Br03}.
```

**3 (cosmetic). Remark 12.5, last sentence, line 1500.** Theorem 1.7 is stated for finite measures.

OLD:
```latex
For instance, if $R_\mu$ is bounded for $\mu=\cH^n|_E$ and $E$ is purely $n$-unrectifiable, then
```
NEW:
```latex
For instance, if $\cH^n(E)<\infty$, $R_\mu$ is bounded for $\mu=\cH^n|_E$ and $E$ is purely $n$-unrectifiable, then
```

**4 (cosmetic). Section 1.1, line 97.** Theorem 1.1(b) uses "rectifiable" for a measure; the definition comes only in Section 1.3.

OLD:
```latex
So for these measures both questions are answered in all dimensions. (If
```
NEW:
```latex
So for these measures both questions are answered in all dimensions. (Rectifiable measures are defined before Theorem~\ref{thm:rect}. If
```

## 5. Introduction, literature, sheets, formal points

- *Introduction.* Every other sentence follows. In particular: products and generation-wise built sets have comparable balls; mu(B) ~ r^(n+a) gives a bounded transform and no rectifiability; the examples of h-sets with vanishing lower density exist and have 0 < H^s(E) < infinity; in codimension one Theorem 1.7 is contained in the theorem of Nazarov, Tolsa and Volberg (mu is comparable to H^n on its support); for the pairs of [SQ] Theorem 1.2 follows from (1.1).
- *Sources opened.* arXiv:1212.5431 (Theorem 1.1, Main Lemma 2.1 in every codimension, the remark on higher codimension), 1507.08329 (Theorem A.1, Question 1.2(a)), 1409.8556, 1612.08052, 1501.01572, 1612.04754 (Section 11, "The cylinder blow-up argument"), 1501.02796, and the text behind the DOI of [UR26] (56 pages; 2 <= n <= d-2; the mechanism is as described: energy of the normal heights, first order equation for their limit, affine limit). Companion papers [SQ], [CI], [NI], [BC], [RA]: the ranges quoted are those of their theorems. Not opened: the papers of Vihtila, Mateu-Prat-Verdera, Leger, Melnikov-Verdera, Mateu-Tolsa, Bricchi, Kirchheim-Preiss; they are described as in the sources above and in the sheets.
- *Bibliography.* All journal data agree with Crossref; the DOI and the dates of [UR26] agree with DataCite.
- *Sheets N041, N045, N050 (and the paragraph on N052).* All statements quoted from this work agree with Theorems 1.1-1.9 and Corollary 1.4 (ranges of s and d, dependence of constants, "no atoms", A = 2 in (Z2) as a special case, labels "partial"). After acceptance "a paper with complete proofs is in preparation" has to be replaced on the three sheets. On N041 the words "Compact supports of such measures are the h-sets" need the same small addition as in change 2.
- *Formal.* First page, pdftitle and pdfauthor correct; acknowledgments sentence as prescribed; no names of companies, no e-mail addresses; no undefined or uncited references, no double labels. One line of the bibliography (last page, [JNRT20]) is 3 pt too long.

## 6. Attempts to refute with programs (random data, all passed)

Identity in Step 2 of Lemma 11.8 (error 1e-17) and the formula for D^2 Phi : sigma (6e-14); Gaussian form in Lemma 2.3 (4000 random fields, smallest value > 0); formula (4.2) (relative error 1e-10); shell identity in Lemma 6.2 (6e-15), formula (6.2) (2e-15), scaling in (9.3) (1e-15); the identity in Lemmas 9.5 and 11.11 (4e-15); Lemma 11.10 for Gaussian mixtures with the constant of the proof (largest quotient 0.68, allowed 1); Lemma 8.1 with the constant of the proof (largest quotient 0.008, allowed 1); Lemma 9.3 (largest constant 2.8, allowed > 80).

## 7. Optional improvements

1. Section 1.4: since today the project has a stronger theorem for s = d-1 (sheet N052, Theorem 1', `targets/reflectionless-codimension-one-growth`): every reflectionless measure with growth is a multiple of H^(d-1) on a hyperplane. One sentence after Theorem 1.8 would say that for s = d-1 the theorem is contained in it.
2. Section 11, first paragraph: add "and the argument for (9.8)" to the list of what is used (it is used in Lemma 11.12).
3. Remark 12.2, last sentence: one line of proof, for instance s = n + eps, an n-disc thickened at the scale exp(-1/eps): the energy is >= c/eps, and the right side of (1.3) stays bounded.
4. Last page: avoid the long line in [JNRT20] (3 pt).
