Curated by Paata Ivanisvili

# Hostile audit A — `targets/jacobi-higher-order-general/constructor_A.md` (N149)

Tuesday 22 December 2026, 08:54–09:25 PT. Audited: `constructor_A.md`, md5 c2fbd3816f7d83d7347292151ed3d2e4; statements `blind_statements_A.md`, md5 5a4305cd118e1656778d878b86a71ca5. Not opened: `blind_hints_A.md`, any blind reconstruction. `constructor_A2.md` is in the folder as well; it is not part of the task and was not read. Code: `code_audit_A/` (own code; the constructor's scripts were not used).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Theorem A (block matrices, weight x⁴), with the ℓ³ bounds | **VALID** |
| Gauge for general blocks, (1.1), local form (1.2) | **VALID** |
| Lemma 6 (Φ_{A_m} = Φ∘T_m + const, a_0(A_m) = 4m), Lemma 7 (truncation) | **VALID** |
| Theorem B (exact condition for all J ∈ 𝒥) | **VALID** |
| Corollary 1 (m = 1 is Theorem 8 of the sheet), Corollary 2 (m = 2) | **VALID** |
| Corollary 3 (one-sided versions) | **VALID** |
| Quotations of [NPVY] and [D] | **correct**, hypotheses satisfied |

No fatal or major point, and no change of a statement or proof is required. Section 7 has three optional remarks on wording and credit.

**Novelty:** new as far as I can tell (Section 6). The problem N149 stays partially solved.

## 2. Line-by-line check of the proof of Theorem A

I recomputed every formula by hand; the steps where an error would be fatal:

- **Lemma 1.** The closed 3-paths are (three equal sites), (two equal, one different; 3 orders), (i, i+1, i+2; 6 orders, the two orientations give transposed products). The linear terms cancel. In the quadratic part 2tr ΛΛᵀ + 2tr Λ² = 4tr h² for non-symmetric Λ, and Σ4tr h_i² = Σ(|h_i+h_{i−2}|² + |h_i−h_{i−2}|²). Correct.
- **Folding.** ε_iε_{i+1} = (−1)^i, ε_iε_{i+2} = −1; Φ = y³/6+y²/2−y−8/3 for y = x²−2; hence F = Q/2. Correct.
- **Lemma 2(4), (7).** The sign (−1)^{i+1} occurs twice in [w_i,s_i] and cancels. (7) uses only that B, D, u, v are symmetric: P*P = (v−√−1u)(S+√−1[B,D])(v+√−1u), and traces of symmetric times antisymmetric matrices vanish. Correct. This is the only place where non-commutativity could destroy the sign, and it does not.
- **Lemma 3.** Hölder exponents (6, 3, 2) and (6, 6, 3/2); both cases of the final inequality are right. The constant is absolute.
- **Lemma 4.** No circular argument: s and b come from Lemma 3 with D, B, Y, Z only; then a, h, σ, W, ρ, w, μ, k, Λ from exact relations.
- **Lemma 5.** After the substitution every remaining cubic term contains X, Y or Z. The W-terms give 2Σtr(h_{i+2}−h_i)W_i² = 2Σtr Y_{i+2}W_i². The bound (6.1) is right (‖g‖_4⁴ ≤ ‖g‖_∞‖g‖_3³).
- **Section 7.** The expansion of −8tr(−S/4+e)³ etc. is right. tr Se² ≥ 0 because e is symmetric (X_i and Y_i are). All errors are O(η_0^{1/2})·(M+Σ).

*Uniformity.* All sums are over i with Hölder's inequality; m enters through (tr S)³ ≤ m²tr S³ and the smallness of η_0. The number of perturbed blocks does not enter. So the constants do not depend on the length.

## 3. The attack points of the task

1. **Scalar J → blocks and back.** For i ≥ 1 the blocks A_i, B_i of T_m(J) (half line) are the same polynomials as for the two-sided matrix; A_i is lower triangular with diagonal p_{n+1}⋯p_{n+m}; the indices of the coefficients lie in [im−m, im+2m−1] (checked symbolically for m ≤ 4). So T_m(J) is a block Jacobi matrix, and its blocks are close to I and 0 for large i. "Back" is not needed: Theorem A is applied to T_m(J^{(n_0,N)}), and Lemma 6 is an identity.
2. **Gauge.** G̃ is G conjugated by a block diagonal orthogonal matrix, so tr Φ(G)_{ii} and |det A_i| do not change. By (1.2) the size of each term depends only on the blocks i−2,…,i+2. So the terms for J and for its truncation agree in the interior without any comparison of the rotations, and (8.1) holds.
3. **Finite perturbations → all J.** Necessity: Denisov's theorem gives p_n → 1, q_n → 0; Theorem 1.4 of [NPVY] gives bounded Λ_{A_m}(J(N)); Lemma 7 has an error C(J,n_0) uniform in N. Sufficiency: Corollary 2.3 of [NPVY]. Both parts of Λ_A are bounded below separately, so Step 0 (exchange of A and A_m) is legitimate; it needs A(±2) ≠ 0 or, in Corollary 3, the inequality near ±2.
4. **m = 1 against Theorem 8.** h_i = l_i, μ_i = −m_i, S_i = 4δ_i. The condition is the one in part (c) of the sheet's outline. I derived again that it is equivalent to the four conditions of Theorem 8 (with u = p−1 and r_n = u_n+u_{n+1} ∈ ℓ³ one has u_n²+u_{n+1}²+2u_{n−1}u_n ∈ ℓ²).
5. **m = 2, independent proof of a special case.** Let q ≡ 0. Then J²−2 is the direct sum of two scalar Jacobi matrices J′, J″ (even and odd sites), all blocks are diagonal, and the condition of Theorem B is the condition of Theorem 8 for J′ and for J″. On the other hand y = x²−2 maps the weight 2x²(x²−2)⁴√(4−x²)dx to a multiple of y⁴√(4−y²)dy and σ′_ac to |x|σ′_{J′}; the factor has an integrable logarithm. So Λ_{A_2}(J) < ∞ iff Λ_{y⁴}(J′) < ∞, and the spectral measure of J″ is a multiple of (y+2)σ_{J′}, so the same holds for J″. This confirms Theorem B in this case from Theorem 8 alone.
6. **Zeros at ±2** are excluded in Theorem B, because T_m(±2) and U_m(±2) are not 0. In the sufficiency part of Corollary 3 they are admissible.

## 4. Black boxes

- **[NPVY]** (compared with the source of arXiv:math/0311469v3). Theorem 1.4, formulas (9), (10), Corollary 2.3 and the definition of Φ_A′ are quoted correctly; ±2 are the only accumulation points of X there as well. For x⁴ I get Φ = x⁶/6−x⁴/2−x², a_0 = 4.
- **[D]** I could not open the paper itself. The statement agrees with its quotation in Damanik–Killip–Simon, arXiv:math/0702388v2, Section 1, item (2): σ_ess = Σ_ac = [−2,2] implies a_n → 1, b_n → 0. It applies, since Λ_A(J) < ∞ gives σ′_ac > 0 a.e. on [−2,2].
- **Block case.** Both theorems are used for the scalar half-line matrix J only. No sum rule or Rakhmanov theorem for block matrices is needed: Theorem A is an algebraic estimate for finite perturbations.

## 5. Numerical attacks (evidence only)

| File | Test | Result |
|---|---|---|
| `aud1_identities` | F = Q/2, gauge invariance, (1.2) for random non-symmetric blocks, m ≤ 4; Lemma 2(1)–(7) | rounding errors |
| `aud2_ratio` | extremes of F/(M+Σ), up to 160 blocks, m = 1, 2, 3, from non-commuting slowly varying starts | [0.065, 1.04]; no decay with the length |
| `aud10_l3` | supremum of Σ(\|h\|³+\|μ\|³+\|k\|³)/(M+Σ), n = 20,…,160 | ≤ 1.2, no growth |
| `aud3_sumrule` | (10) of [NPVY] for A_1, A_2, A_3 from the Jost function and the eigenvalues; Lemma 6 | relative error ≤ 10^{−11} |
| `aud4_periodic` | 2m-periodic J with exactly one gap or edge displaced by ε, against Theorem 6 of the sheet, m ≤ 3 | orders of 2H and of M+tr S³: 6 at zeros of T_m, 4 at zeros of U_m, 2 at ±2; quotient bounded |
| `aud5_scalarJ` | extremes of 2H_{A_m}(J)/(M+Σ) over scalar J; linear part of M | bounded, extremizers confirmed by separate code; linear part = ⟨A_m(J_0)dj,dj⟩, that is, (r2) |
| `aud6_tuned` | m = 2: the wave of Theorem 3 at √2, and the same wave with the local correction | pure wave: M and 2H grow like log N (M = 1.3, 2.8, 4.2 for N = 2000, 8000, 30000). With the correction tr S³ converges (increments halve when N grows by the factor 4), M ≤ 5·10^{−6}, mostly interpolation error (it falls when the table of the correction is refined), and 2H/(M+Σ) = 0.20, the value for the frozen matrix |
| `aud7_nls` | density of 2F on non-commuting plateaus; continuum limit for m = 1 | ⅛tr(ψ*ψ)³ with ψ = y+√−1z, which is ≥ ⅛tr S³; 2F → 4E_5 (fifth integral of the defocusing NLS) with error O(e²) |
| `aud8_locality`, `aud9_m2_q0` | index claims; the special case in 3.5 | exact |

The limit in `aud7_nls` was computed by hand before the run, so it tests the coefficients of the normal form (Lemma 5, Lemma 2(7)) independently.

*Two false alarms, for later readers.* (i) A first version of `aud5` reported a quotient 0 for m = 3; it computed (AAᵀ)^{1/2} by a series that diverged there. With a convergent iteration the minimum is 0.46. (ii) Partial sums of the local terms of H contain a boundary term of the size of the coefficients, so 2H cannot be compared with M+Σ for a sequence that is cut sharply; with complete sums the quotient of the corrected wave is 0.20.

## 6. Literature (09:03–09:15 PT)

Searched: arXiv (15 queries: higher-order Szegő, sum rules, Killip–Simon, block Jacobi, matrix measures, Case sum rules), the works citing [NPVY] and Damanik–Killip–Simon since 2016 (OpenAlex), two web searches.

- *Block Jacobi matrices, weight 1:* the sum rule and the condition "Hilbert–Schmidt" are known: Damanik–Killip–Simon, Ann. of Math. 171 (2010), Theorem 10.1 and Remark 4; for infinite multiplicity B. Missaoui, arXiv:2612.15714 (9 December 2026, unrefereed), where the gauge A_n → |A_n| appears as well. I found no block result for a weight with zeros in (−2,2).
- *Scalar J:* nothing beyond the references on the sheet. All results on multiplicity ≥ 4 for all J that I found are on the circle.
- The use of T_m(J) is due to [NPVY] (A = U_m²) and Damanik–Killip–Simon; the constructor says so.

New as far as I can tell: Theorem A for m ≥ 2, the identity (7), Theorem B for m ≥ 2.

## 7. Optional remarks

1. *Section 7, "Remark (the constant)".* The number ⅛ refers to Q; for F = Q/2 in Theorem A it is 1/16. For non-commuting z, y the plateau has the density ⅛[tr S³+3tr S[y,z][y,z]ᵀ] ≥ ⅛tr S³, so the remark is right in general.
2. *Credit.* Add Damanik–Killip–Simon, Theorem 10.1, and arXiv:2612.15714 for the block case with weight 1.
3. *Useful consequence, already contained in Corollary 3.* If the only zero of A in [−2,2] is x_0 = 2cos(π(2k+1)/(2m)), with multiplicity 4, then A ≥ cA_m near [−2,2], so the condition of Theorem B with this m is necessary for Λ_A(J) < ∞. For q ≡ 0 and m = 2 the condition is explicit (3.5).

## 8. Wording that I accept for the sheet

*Theorem.* Let m ≥ 1, T_m(2cos φ) = 2cos mφ, U_m(2cos φ) = sin mφ/sin φ, and let A ≥ 0 be a polynomial whose zeros in [−2,2] are the zeros of T_m, each with multiplicity 4, and the zeros of U_m, each with multiplicity 2 (for example T_m⁴U_m²). Let J ∈ 𝒥. Then Λ_A(J) < ∞ if and only if p_n → 1, q_n → 0 and Σ_i(|X_i|²+|Y_i|²+|Z_i|²+tr S_i³) < ∞, where the m×m matrices X_i, Y_i, Z_i, S_i are formed by (1.2) from the blocks of T_m(J); up to signs they are fixed real-analytic functions of the coefficients p_n, q_n with |n−im| ≤ 4m. If A ≥ 0 and A ≤ CT_m⁴U_m² near [−2,2], this condition is sufficient; if A ≥ cT_m⁴U_m² near [−2,2], c > 0, it is necessary.

*Comments that should stand next to it.* m = 1 is Theorem 8. In first order the conditions on X, Y, Z are (r2); the corrections are of second and higher order. For m ≥ 2 the condition is explicit and local, but it is not written in closed form in p_n and q_n (except for special cases). There is one configuration of zeros for each m. "New as far as we can tell."

*Status:* still **partial**. Open: zeros of multiplicity ≥ 4 in other positions, at ±2, and multiplicities > 4, for all J.
