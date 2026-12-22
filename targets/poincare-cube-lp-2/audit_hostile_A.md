Curated by Paata Ivanisvili

# Hostile audit A of `targets/poincare-cube-lp-2` (N207: lower bounds for c_p and T_p, 1 ≤ p ≤ 4/3)

Audited file: `constructor_A.md`, md5 95976eac8cf6c833acd508580ac44843, with `code_A/`. Started 23:33 PT, finished 23:54 PT, Monday 21 December 2026 (America/Los_Angeles). No `blind_*` file of the target was opened.
Read before: the sheets N207 and N206, `paper/cube-poincare-duality` (Section 7), `paper/poincare-cube-lp` (introduction, revisions). Own code: `code_audit_A/`.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Theorem 1: max\|Tg\| ≤ √(π/2) max\|g\|, real g | **VALID** |
| Lemma 3.1 (identity (3.5)) and positivity of the ten matrices | **VALID**; checked again with own exact code, straight from table (3.3) |
| Theorem 2: \|E g\|⁴ + E\|Tg\|⁴ ≤ E g⁴ | **VALID** |
| Proposition 4.1: \|E g\|^q + (2/π)^{(q−4)/2} E\|Tg\|^q ≤ E\|g\|^q, q ≥ 4 | **VALID** |
| Theorem 3: E\|f\|^p − \|E f\|^p ≤ (π/2)^{(4−3p)/2} E\|∇f\|^p, 1 ≤ p ≤ 4/3 | **VALID** |
| Consequences: (2/π)^{(4−3p)/2} ≤ c_p ≤ T_p ≤ 1; c_1 = T_1 = √(2/π); c_{4/3} = T_{4/3} = 1; c_p, T_p → √(2/π) as p ↓ 1 | **VALID** |
| Section 7 (match with the sheet), Section 8 (credit), Section 10 (sheet text) | **VALID WITH FIXES** (F1–F3, editorial) |

No mathematical gap was found. **Novelty:** Theorem 1 is known (Tomar; Han–Wang). Theorem 2 is a result of this project. Theorem 3 for 1 < p < 4/3 is new as far as we can tell, but it is not new for this project: it is item (6) of the sheet N207 and Remark 7.2 of `paper/cube-poincare-duality`, stated there as a corollary that rests on the two preprints. What this target adds is one complete proof, including both inputs.
The question of the source (the values of c_p and T_p for 1 ≤ p < 2) stays open for 1 < p < 4/3.

## 2. What was checked, step by step

**Section 2, Step 1.** E δ_jζ_j = √(1−ρ²); (√(1−ρ²)/ρ) = (e^{2t}−1)^{1/2}; Tg = ∫∇P_tg dt; the total weight ∫_0^∞(e^{2t}−1)^{−1/2}dt = π/2. The change of variables q = (1−ρ)/2 gives (e^{2t}−1)^{−1/2}dt = dq/√(q(1−q)) and E|Σl_jδ_j| = E|S_q(l)|/√(q(1−q)), hence (2.3). Correct.

**Section 2, Step 2 (signs).** The factor 2/π in (2.5) is right: ½·(2/π)·2. Absolute convergence: ∫_0^∞min(1,ar)²dr/r² = 2a with a = Cq(1−q). The Fourier coefficient 4sin²(c/2)/(c+2πk)² was recomputed by hand; the exceptional case c ∈ 2πℤ is a unit mass at k = −c/2π, so (i) holds there too. In (ii) the empty convolutions are covered (unit mass at 0). The splitting m = s+r needs m(−k) ≥ m(k) for k ≥ 0 only, and this is (i).
The convolution of two sequences that are even and nonincreasing in |k| has the same property (sums of indicator functions of symmetric intervals). I_{nm} = ∫_{2π|n−m|}^{2π(n+m)}(1−cos y)dy/y ≥ 0. The exchange of sum and integral is justified by Σu_n log(2πn) < ∞. Numerically M(k) ≤ M(−k) for 300 random products, including c ∈ 2πℤ, and J(|l|) ≥ J(l) for 60 random l.

**Section 2, Step 3 (nonnegative coefficients).** Substitution q = sin²α, the correspondence F_u(e^{2iα}) = Φ_u(α), F_u(0) = (1+u)e^{−u}, |F_u| ≤ 4 in the disc, dominated convergence at the two exceptional boundary points, and the reflection θ → −θ are correct. (2.7) agrees with (2.3) numerically (relative error < 10⁻⁵, quadrature). (1+u)e^{−u} ≥ e^{−u²/2} for u ≥ 0: correct. The constant √(π/2) in Theorem 1 cannot be lowered, because a smaller one would give c_1 > √(2/π).

**Section 3.** (3.1), (3.2), and the passage from (3.5) to (3.4): the three pairings contribute equally, and the quadruple of empty sets contributes 0 to K. *Certificate:* `code_audit_A/check_certificate.py` reads the ten matrices from the printed text, checks positive definiteness by exact elimination and the printed minors, builds the vectors of table (3.3) for explicit finite sets, and sums over all index tuples; the reduced formulas (3.6), (3.7) are not used.
Both sides of (3.5) are polynomials of total degree ≤ 5 in the seven region sizes (no empty set). They agree at the 792 points (1+k_1,…,1+k_7), k_i ≥ 0, Σk_i ≤ 5, which determine such a polynomial. The case of one empty set was done in the same way (56 points, three variables), two empty sets by hand and by program, and all quadruples of subsets of {1,…,n}, n ≤ 4, by brute force. Everything agrees exactly. The constructor's program was run on a copy and gives the stored output.
**3.4:** the derivative of e^{−16t}𝓕(t) is −4e^{−16t}(−¼𝓕′+4𝓕) ≤ 0 and 𝓕 is bounded. Correct.

**Section 4.** |g_1| ≤ λ gives |E g_1| ≤ λ and |Tg_1| ≤ κλ (Theorem 1), so (4.1) is right; the integral ∫(y−μλ)_+⁴λ^{q−5}dλ = Bμ^{−(q−4)}y^q converges because q > 4. Numerically the ratio of the two sides is ≤ 1 for n ≤ 4, q = 4, 4.5, 6, 10, 30 (value 1 at constants; with E g = 0 the largest value found is that of x_1).

**Section 5.** The duality identity, Hölder's inequality on Ω together with one point of mass 1, and the exponent γp = (q−4)(p−1) = 4−3p are correct; p = 1 is treated separately and correctly (ψ = 0 where f = 0). T_p ≥ c_p, T_p ≤ 1. The limit computation for T_1 ≤ √(2/π) (Taylor bound |R_j| ≤ max|h_ε″|/n, central limit theorem, ε → 0) and the semicontinuity argument for p ↓ 1 are correct.

**Consistency with upper bounds.** `code_audit_A/gauss_upper_bound.py` computes the best constant λ_p for odd functions of one Gaussian variable; T_p ≤ min(1,λ_p). Lower bound of Theorem 3 / upper bound: p = 1.01: 0.803 / 0.834; 1.05: 0.825 / 0.917; 1.1: 0.854 / 0.984; 1.1122: 0.861 / 0.997; λ_p = 1 at p ≈ 1.1156 (this agrees with the numerical value in `paper/poincare-cube-lp`). No contradiction. For n ≤ 5 a direct search on the cube finds no ratio below 1 for 1 ≤ p ≤ 4/3. (Numerics, not proof.)

**Scope.** Real-valued f only, as stated. For complex-valued f neither Theorem 1 (with this constant) nor Theorem 2 is claimed.

## 3. Fixes (all editorial)

- **F1 (Sections 7 and 8, status of the sheet).** Since 21 December 2026 the sheet N207 has the bound of Theorem 3 as item (6) ("a corollary, derived by two readers of this project"), and Remark 7.2 of `paper/cube-poincare-duality` states it. Section 7, "It improves the bound (2/π)^{4−3p} on the sheet by a square root", and Section 8, "with the constant (π/2)^{4−3p} is item (5) of the sheet; the better constant comes from Theorem 1", should read: "Theorem 3 is item (6) of the sheet; here it gets a proof that does not rest on the two preprints."
- **F2 (Section 8, credit for Theorem 1).** (a) The first public proof is Tomar's (21 October 2026); the proof of Han and Wang (6 November 2026) is independent. (b) "Step 3 uses the mean value property instead of Hurwitz' identity" is true only in comparison with Han–Wang. Step 3 is Tomar's proof (Lemmas 3.3–3.5 and Theorem 3.6 of version 4, DOI 10.5281/zenodo.24644680): the same function on the disc, the same bound 4, the same limit R → 1. The bound for T itself is in his Appendix A; in Han–Wang it follows from Proposition 3.2, Example 3.3 and Theorem 5.2.
  (c) The representation of ∇P_t by biased signs is Lemma 2.1 of Ivanisvili–van Handel–Volberg, Ann. of Math. 192 (2020), and the dual approach is from Ivanisvili–Li–van Handel–Volberg, arXiv:1811.05584.
- **F3 (Section 10, sheet text).** The text should replace items (5) *and* (6) of the sheet together with steps (e) and (f) of the proof; see Section 5 below.

## 4. Literature search (21 December 2026, 23:34–23:53 PT)

- *Read at the source:* Han–Wang, arXiv:2611.09620v1 (Theorems 2.4, 4.5, 5.2, Proposition 3.2, Example 3.3, Corollary 6.1; only L¹ norms on the left side); Tomar, version 4 (Sections 1–4, Appendix A; only p = 1); Fu–Gao, arXiv:2612.30314 (18 December 2026; L¹, vector-valued, constant π/2 on the cube; quotes both proofs of the sharp L¹ bound); the source, Section 3.5.1.
- *Citing works* (second citation database): of the source (9), of Ben-Efraim–Lust-Piquard (55), of Ivanisvili–Li–van Handel–Volberg (11), of Ivanisvili–Stone (2), of Han–Wang (1), of Durcik–Ivanisvili–Roos (8), of Durcik–Ivanisvili–Roos–Xie (9), of Ivanisvili–Volberg on the exponent 3/2 (7). Opened because of title or abstract: arXiv:2610.25277 (noncommutative L_p-Poincaré inequalities; order of constants for p ≥ 2), 2607.08322 (Riesz estimates and Poincaré inequalities; not sharp constants), 2609.09040 and 2609.03993 (fractional Riesz estimates for 1 < p < 2), 2606.20289 and 2609.12238 (Riesz transforms, p ≥ 2), 2609.15768, 2612.16899, 2608.29367, 2606.31961, 2612.30196. None has a bound for c_p or T_p.
- *arXiv queries* (hits): Poincaré inequality with Hamming cube [7], discrete cube [1]; titles with Poincaré and cube [4]; cube with L^p and Poincaré [3]; Hamming cube with sharp [12], with gradient [3], with Riesz transform [1]; Pisier's inequality on the cube [4]; sharp Gaussian L^p Poincaré [4]; Rademacher with Poincaré inequality [8]; sum of squares with Poincaré inequality [6]. *Web search:* four phrasings.
- Result: no bound for 1 < p < 4/3 better than the published ones listed on the sheet was found, and no paper that treats 1 < p < 4/3 after the solution of the case p = 1. The Gaussian reference in Section 8 of the report (Bobkov–Volzone, Electron. J. Probab. 29 (2024)) exists as cited.

## 5. Accepted wording for the sheet N207

Replace items (5) and (6) by one item, and steps (e), (f) by one step:

```latex
\item[(5)] \emph{A lower bound for $1<p<\frac43$.} For all $1\le p\le\frac43$, all $n\ge1$ and all $f:\{-1,1\}^n\to\R$,
\[
\E|f|^p-|\E f|^p\le\Bigl(\frac\pi2\Bigr)^{(4-3p)/2}\,\E|\nabla f|^p .
\]
Hence $(2/\pi)^{(4-3p)/2}\le c_p\le T_p\le1$. At both ends the lower bound is the exact value: $c_1=T_1=\sqrt{2/\pi}$ (Tomar \cite{Tom}, Han and Wang \cite{HW}) and
$c_{4/3}=T_{4/3}=1$. Moreover $c_p,T_p\to\sqrt{2/\pi}$ as $p\downarrow1$. For $1<p<\frac43$ the lower bound is larger than the published bounds
$T_p\ge\max\{(2/\pi)^p,s_{p'}^p\}$ and $c_p\ge\max\{\frac12(2/\pi)^p,s_{p'}^p\}$; we do not know whether it is sharp for any of these $p$.
```

```latex
\item[(e)] \emph{Statement (5).} For real $g$ one has $\|Tg\|_\infty\le\sqrt{\pi/2}\,\|g\|_\infty$ \cite{Tom,HW}; a proof is on the sheet of N206. Let $q>4$ and $\lambda>0$, and write
$g=g_0+g_1$, where $g_1$ is $g$ cut off at the heights $\pm\lambda$. Then (2) with $q=4$ for $g_0$ gives
$(|\E g|-\lambda)_+^4+\E(|Tg|-\sqrt{\pi/2}\,\lambda)_+^4\le\E(|g|-\lambda)_+^4$. Multiply by $\lambda^{q-5}$ and integrate over $\lambda>0$. The result is
$|\E g|^q+(\frac2\pi)^{(q-4)/2}\,\E|Tg|^q\le\E|g|^q$ for all $q\ge4$, and the argument in (a), with $q=\frac p{p-1}$ and $(q-4)(p-1)=4-3p$, gives (5).
```

In the head: "for $1<p<\frac43$ the lower bound $c_p,T_p\ge(2/\pi)^{(4-3p)/2}$, which is the exact value at $p=1$ and at $p=\frac43$". In the credits: the bound for T on L^∞ is due to Tomar and to Han and Wang; the combination with (2) and the resulting bound for 1 < p < 4/3 are new as far as we can tell. The status stays PARTIALLY SOLVED / partial. The sheet already says that numerical experiments suggest c_p = 1 for p ≥ 1.12; if this is true, the lower bound is not sharp for 1.12 ≤ p < 4/3. The upper bounds in Section 2 do not decide this.

## 6. Points where the audit is least independent

The certificate of Section 3 was found and checked twice before in this project (`targets/cube-poincare-duality`); I verified the printed version anew but did not look for another proof. For Theorem 1, I compared the text with Tomar's and Han–Wang's proofs after I had checked it line by line.
