Curated by Paata Ivanisvili

# Blind reconstruction A, level 1: target `large-spaces-3` (problems N141, N142)

*Times (PT, 22 December 2026).* Start 03:31; the proofs of Sections 1–6 were on file at 03:46; numerical work from 03:46; search of the literature from 04:14 (Section 9); final version 04:25.

*Input.* Only `blind_statements_A.md` (md5 283db502f13c30c75c488fe29c5e68b1) and the common rules were read. No other file of the target, no sheet, no paper of this repository on these problems and no git history was opened. The proofs in Sections 1–6 were on file before any search of the literature.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1, with the exponent γ = 2 ln(2+16/c²)/ln(3/2) | **VALID**, complete proof; the smaller exponent 2 ln(4/c²)/ln(3/2) suffices, and every γ > 2 + 4 log₂(1/c) (Remark 3.3) | Sections 1–3 |
| Corollary 2 | **VALID** (reading of the last sentence: Section 4.1) | Section 4.1 |
| Corollary 3 | **VALID** | Section 4.2 |
| Corollary 4 | **VALID**, γ′ = γ(1/(qM)) | Section 4.3 |
| Theorem 5 | **VALID**, with the constant 2.4/(kβ²) in place of 5/(kβ²) | Section 5 |
| Proposition 6 | **VALID**, explicit example | Section 6 |

No correction of a statement is needed. Two by-products that were not asked for are in Section 10.

**Idea of Theorem 1.** For thresholds T_j consider the deficiency D(F) = Σ_j (T_j − |z_j+F_j|)₊². The function (T−|x|)² differs from |x|² only by the concave function T² − 2T|x|. So the mean of D(F+h) and D(F−h) exceeds D(F) by at most Σ|h_j|² ≤ ‖h‖², and it is smaller by 2T_j(|h_j|−|x_j|) at each coordinate where |x_j| is small. Property (D) provides an h for which the gain beats the loss, if T_j is 4/c² times the level that we want to reach. One such stage divides the level by K = 4/c² and brings the weight of the bad coordinates from V to V^{3/2}, with a correction of norm O(V^{1/4}). Hence log log(1/a_j) stages are enough for the coordinate j, and this costs a power of ln(1/a_j).

Notation: K = 4/c² ≥ 4. For F ∈ X put x_j(F) = z_j + F_j. Sums without a range are over J. By the Bessel inequality |f_j| ≤ ‖f‖ for every f ∈ X and j.

## 1. One step

**Lemma 1.** Let x, h ∈ E, T ≥ 0 and φ(y) = (T−|y|)₊² for y ∈ E.
(a) ½(φ(x+h)+φ(x−h)) ≤ φ(x)+|h|².
(b) If |x| ≤ T, then ½(φ(x+h)+φ(x−h)) ≤ φ(x)+|h|²−2T(|h|−|x|)₊.

*Proof.* (b) Since φ(y) ≤ (T−|y|)², |x+h|²+|x−h|² = 2|x|²+2|h|² and |x+h|+|x−h| ≥ 2max(|x|,|h|),
½(φ(x+h)+φ(x−h)) ≤ T² − T(|x+h|+|x−h|) + |x|²+|h|² ≤ T² − 2T max(|x|,|h|) + |x|²+|h|² = (T−|x|)² + |h|² − 2T(|h|−|x|)₊.
(a) For |x| ≤ T this follows from (b). If |x| > T, then φ(x) = 0 and (T−|x±h|)₊ ≤ (|x|−|x±h|)₊ ≤ |h|. ∎

Let α_j ≥ 0 with Σα_j² < ∞. For F ∈ X let
D_α(F) = Σ_j (Kα_j − |x_j(F)|)₊² ≤ K²Σα_j² < ∞.

**Lemma 2 (one step).** Let F ∈ X, and let B be a finite non-empty subset of {j : |x_j(F)| < α_j}. Put w = Σ_{j∈B}α_j² > 0. There is h ∈ X with ‖h‖ ≤ (Kw)^{1/2} and D_α(F+h) ≤ D_α(F) − Kw.

*Proof.* By (D) with b_j = α_j w^{−1/2} for j ∈ B and b_j = 0 otherwise, there is f ∈ X with ‖f‖ ≤ 1 and Σ_Bα_j|f_j| ≥ c w^{1/2}. Let h = tf with t = 2w^{1/2}/c = (Kw)^{1/2}. Use Lemma 1 with x = x_j(F), h_j, T = Kα_j; part (b) for j ∈ B, where |x_j(F)| < α_j ≤ Kα_j, and part (a) for the other j. Then
½(D_α(F+h)+D_α(F−h)) ≤ D_α(F) + Σ_j|h_j|² − 2KΣ_Bα_j(|h_j|−|x_j(F)|)₊
≤ D_α(F) + t² − 2K(tΣ_Bα_j|f_j| − Σ_Bα_j²) ≤ D_α(F) + Kw − 2K(tcw^{1/2} − w) = D_α(F) + Kw − 2Kw = D_α(F) − Kw.
So the assertion holds for h or for −h. ∎

## 2. One stage

**Lemma 3.** Let F ∈ X and v > 0. There is F′ ∈ X with
‖F′−F‖ ≤ D_α(F)(Kv)^{−1/2} and Σ{α_j² : |x_j(F′)| < α_j} ≤ v.

*Proof.* Let F₀ = F. If Σ{α_j² : |x_j(F_i)| < α_j} > v, there is a finite subset B_i of this set of indices with w_i = Σ_{B_i}α_j² > v. Take h_i from Lemma 2 and put F_{i+1} = F_i+h_i. Each step decreases D_α by at least Kw_i > Kv, and D_α ≥ 0. So the procedure stops after finitely many steps, and ΣKw_i ≤ D_α(F). Let F′ be the last function. Then ‖F′−F‖ ≤ Σ(Kw_i)^{1/2} ≤ Σ Kw_i(Kv)^{−1/2} ≤ D_α(F)(Kv)^{−1/2}. ∎

## 3. Proof of Theorem 1

**Proposition 3.1.** Let X satisfy (D) with constant c, let a_j ∈ (0,1] with Σa_j² ≤ 1/e, and let z_j ∈ E. Put σ = ln K/ln(3/2) and ℓ = ln(16/(3c)) > 1. There is F ∈ X with ‖F‖ ≤ 8/(3c) and
|z_j+F_j| ≥ ½(6ℓ)^{−σ}(ln(e/a_j))^{−σ}a_j for all j ∈ J.

*Proof.* Let V_s = exp(−(3/2)^s), s = 0,1,2,…; so V₀ = 1/e and V_{s+1} = V_s^{3/2}. We construct F^{(0)} = 0, F^{(1)}, F^{(2)},… in X with
(i)_s Σ{a_j² : |x_j(F^{(s)})| < K^{−s}a_j} ≤ V_s,
(ii)_s ‖F^{(s+1)}−F^{(s)}‖ ≤ K^{1/2}K^{−s}V_s^{1/4}.
(i)₀ holds because Σa_j² ≤ 1/e. Given F^{(s)} with (i)_s, apply Lemma 3 with α_j = K^{−s−1}a_j and v = K^{−2s−2}V_{s+1}. By (i)_s
D_α(F^{(s)}) = Σ_j(K^{−s}a_j−|x_j(F^{(s)})|)₊² ≤ K^{−2s}V_s .
So we get F^{(s+1)} with (i)_{s+1}, and ‖F^{(s+1)}−F^{(s)}‖ ≤ K^{−2s}V_s·K^{−1/2}K^{s+1}V_{s+1}^{−1/2} = K^{1/2}K^{−s}V_s^{1/4}.
As V_s decreases and K ≥ 4,
Σ_{r≥s}‖F^{(r+1)}−F^{(r)}‖ ≤ (4/3)K^{1/2}K^{−s}V_s^{1/4}. (3.1)
So F = lim F^{(s)} exists in X, and ‖F‖ ≤ (4/3)K^{1/2} = 8/(3c).

Fix j, and let s be the least integer s ≥ 0 with (3/2)^s ≥ 4 ln(8K^{1/2}/(3a_j)), that is, V_s ≤ (3a_j/(8K^{1/2}))⁴. Then V_s < a_j², because a_j ≤ 1 and 3/(8K^{1/2}) < 1. So (i)_s excludes |x_j(F^{(s)})| < K^{−s}a_j. By the Bessel inequality and (3.1)
|F_j−F^{(s)}_j| ≤ ‖F−F^{(s)}‖ ≤ (4/3)K^{1/2}K^{−s}·3a_j/(8K^{1/2}) = ½K^{−s}a_j,
hence |x_j(F)| ≥ ½K^{−s}a_j. Since 8K^{1/2}/3 = 16/(3c) = e^ℓ and ℓ ≥ ln(16/3) > 1, we have 4 ln(e^ℓ/a_j) > 1; so s ≥ 1, and by the minimality of s
(3/2)^s < 6 ln(e^ℓ/a_j) = 6(ℓ+ln(1/a_j)) ≤ 6ℓ ln(e/a_j).
Therefore K^s = ((3/2)^s)^σ ≤ (6ℓ)^σ(ln(e/a_j))^σ. ∎

**3.2. Proof of Theorem 1.** Let γ = 2 ln(2+16/c²)/ln(3/2) and Σa_j²(ln(e/a_j))^γ ≤ 1, a_j ∈ (0,1]. Since 2σ = 2 ln(4/c²)/ln(3/2) ≤ γ and ln(e/a_j) ≥ 1, also Σa_j²(ln(e/a_j))^{2σ} ≤ 1. Put A_j = e^{−1/2}a_j(ln(e/a_j))^σ. Then ΣA_j² ≤ 1/e; in particular A_j ≤ 1. Since A_j ≥ e^{−1/2}a_j, we have ln(e/A_j) ≤ ln(e/a_j)+½ ≤ (3/2)ln(e/a_j). Let κ = ½e^{−1/2}(9ℓ)^{−σ}, and apply Proposition 3.1 to the numbers A_j and κz_j. We get G ∈ X with ‖G‖ ≤ 8/(3c) and
|κz_j+G_j| ≥ ½(6ℓ)^{−σ}((3/2)ln(e/a_j))^{−σ}e^{−1/2}a_j(ln(e/a_j))^σ = κa_j .
So F = G/κ satisfies |z_j+F_j| ≥ a_j for all j and ‖F‖ ≤ C(c) := 8/(3cκ). For z = 0 this is the first assertion. ∎

*No compactness is used, and F is in X, also if J is infinite and X is not reflexive.*

**Remark 3.3 (smaller exponents).** Every γ > 2+4 log₂(1/c) is sufficient. Take any K > 2/c² in the definition of D_α and t = Kcw^{1/2} in Lemma 2. The same computation gives ½(D_α(F+h)+D_α(F−h)) ≤ D_α(F)+t²−2K(tcw^{1/2}−w) = D_α(F)−μw with μ = K(Kc²−2) > 0. So Lemma 3 holds with ‖F′−F‖ ≤ (Kc/μ)D_α(F)v^{−1/2}. For 0 < ε < 1 let V_s = exp(−(2−ε)^s). Then the s-th correction has norm at most C K^{−s}V_s V_{s+1}^{−1/2} = CK^{−s}V_s^{ε/2}, C = C(c,K), and the coordinate j is settled as soon as V_s ≤ (C′a_j)^{2/ε}, that is, for (2−ε)^s ≥ C″ln(e/a_j). This gives the exponent 2 ln K/ln(2−ε), which tends to 2 log₂(2/c²) as K → 2/c² and ε → 0.

## 4. The corollaries

**4.1. Corollary 2.** Let X be finitely C₀-large, and let (b_j) be finitely supported, b_j ≥ 0, Σb_j² = 1. There is F ∈ X with ‖F‖ ≤ C₀ and |F_j| ≥ b_j on the support of b. So f = F/C₀ satisfies ‖f‖ ≤ 1 and Σb_j|f_j| ≥ 1/C₀. This is (D) with c = 1/C₀; here C₀ ≥ 1, because 1 = Σb_j² ≤ Σ|F_j|² ≤ C₀². Theorem 1 applies.

*The last sentence.* Let first a_j ∈ (0,1] with M = Σa_j²(ln(e/a_j))^γ < ∞. For 0 < ε ≤ 1 we have ln(e/(εa_j)) ≤ (1+ln(1/ε))ln(e/a_j), so Σ(εa_j)²(ln(e/(εa_j)))^γ ≤ ε²(1+ln(1/ε))^γM ≤ 1 if ε is small. Theorem 1 gives G ∈ X with |G_j| ≥ εa_j, and F = G/ε. A general square-summable family of non-negative numbers is bounded; indices with a_j = 0 give no condition, and if some a_j > 1 (only finitely many), divide the family by its maximum first; this does not change the convergence of the sum over the other indices. For a_j = j^{−s}, s > ½: Σj^{−2s}(1+s ln j)^γ < ∞. ∎

**4.2. Corollary 3.** Let X = span K with the norm whose unit ball is K, and x_j*(v) = v_j. This is a finite-dimensional Banach space, since K is compact, convex and symmetric. K ⊂ B₂^m is the Bessel inequality, and d(K) ≥ c is (D) with constant c. Let a ≥ 0, Σa_j² = 1. Put L = ln(em) ≥ 1, ã_j = max(a_j,m^{−1/2}) and a′_j = ϱã_j with ϱ = κL^{−γ/2}, 0 < κ ≤ 1. Then ã_j ∈ [m^{−1/2},1], Σã_j² ≤ 2, and
ln(e/a′_j) ≤ ln(em^{1/2})+ln(1/κ)+(γ/2)ln L ≤ (1+ln(1/κ)+γ/2)L .
So Σa′_j²(ln(e/a′_j))^γ ≤ 2κ²(1+ln(1/κ)+γ/2)^γ ≤ 1 for a suitable κ = κ(γ). Theorem 1 gives F ∈ C·K with |F_j| ≥ ϱa_j. So v = F/ϱ ∈ (C/ϱ)K satisfies |v_j| ≥ a_j, and L(K) ≤ (C/κ)(ln(em))^{γ/2}. ∎

**4.3. Corollary 4.** We may assume that J ≠ ∅. Then q ≥ 1 (one vector). Let X = Y* and x_j*(y*) = y*(y_j)/M, a bounded functional on X. *Bessel:* for finitely supported λ with Σ|λ_j|² = 1, |Σλ_jy*(y_j)| = |y*(Σλ_jy_j)| ≤ M‖y*‖; the supremum over λ gives Σ|y*(y_j)|² ≤ M²‖y*‖². *(D):* let b_j ≥ 0 be finitely supported, Σb_j² = 1. By cotype 2, 1 ≤ Σ‖b_jy_j‖² ≤ q²E‖Σε_jb_jy_j‖². So there are signs with ‖Σε_jb_jy_j‖ ≥ 1/q. By the Hahn–Banach theorem there is y* with ‖y*‖ = 1 and y*(Σε_jb_jy_j) = ‖Σε_jb_jy_j‖, and Σb_j|x_j*(y*)| ≥ M^{−1}Σε_jb_jy*(y_j) ≥ 1/(qM). So (D) holds with c = 1/(qM) ∈ (0,1]. Theorem 1 with γ′ = γ(1/(qM)) gives y* ∈ Y* with ‖y*‖ ≤ C(1/(qM)) and |y*(y_j)| ≥ Ma_j ≥ a_j. ∎

## 5. Theorem 5

*The space.* Let a_j ≥ 0, Σa_j² ≤ 1, not all a_j = 0. Choose 0 = n₀ < n₁ < n₂ < … with Σ_{j>n_i}a_j² ≤ 16^{−i} for i ≥ 1. Let Λ_i = 2^{1−i} and λ_i = 2^{−i/2}; so Σ_{r≥i}λ_r² = Λ_i, and Λ₁ = 1. Let Y be the ℓ²-sum of the spaces Y_{n_i}, i ≥ 1. By the duality of ℓ²-sums Y* is the ℓ²-sum of the Y_{n_i}*, and Y is reflexive. Y is 2-uniformly PL-convex with constant k: integrate the sum Σ_i‖z_i+e^{it}h_i‖² term by term.

*The operator.* T(φ) = Σ_iλ_iT_{n_i}φ_i for φ = (φ_i) ∈ Y*. The series converges absolutely in X and ‖Tφ‖ ≤ Σλ_i‖φ_i‖ ≤ ‖φ‖. Let y_j = (λ_iT_{n_i}*x_j*)_i. Since Y_{n_i}** = Y_{n_i}, this is an element of Y, and x_j*(Tφ) = φ(y_j) for all φ ∈ Y*. If n_{i−1} < j ≤ n_i, then j ≤ n_r for all r ≥ i, so ‖y_j‖² ≥ β²Σ_{r≥i}λ_r² = β²Λ_i. For finitely supported (c_j)
‖Σc_jy_j‖ = sup_{‖φ‖≤1}|Σc_jx_j*(Tφ)| ≤ (Σ|c_j|²)^{1/2} (5.1)
by the Bessel inequality for Tφ.

*The extremal vector.* Put α_j = a_j/Λ_i for n_{i−1} < j ≤ n_i. Then
Σα_j² ≤ 1+Σ_{i≥2}4^{i−1}Σ_{j>n_{i−1}}a_j² ≤ 1+Σ_{i≥2}4^{i−1}16^{−(i−1)} = 4/3 .
By (5.1) the series u(ε) = Σε_jα_jy_j converges in Y uniformly for ε ∈ 𝕋^ℕ, so u is continuous on this compact space. Let ε° be a maximum point of ‖u(ε)‖, u = u(ε°). By (5.1) ‖u‖ ≤ (4/3)^{1/2}.

*Lower bounds.* Let α_j > 0 and h = ε°_jα_jy_j. The vectors u−h+e^{it}h are values of u(·), so their norms are at most ‖u‖. PL-convexity at the point u−h gives
‖u−h‖²+k‖h‖² ≤ ‖u‖² . (5.2)
As h ≠ 0, u ≠ 0. Let φ ∈ Y* with ‖φ‖ = 1 and φ(u) = ‖u‖ (Hahn–Banach). Then ‖u‖ ≤ |φ(u−h)|+|φ(h)| ≤ ‖u−h‖+|φ(h)|, and by (5.2)
|φ(h)| ≥ ‖u‖−‖u−h‖ = (‖u‖²−‖u−h‖²)/(‖u‖+‖u−h‖) ≥ k‖h‖²/(2‖u‖), that is, |φ(y_j)| ≥ kα_j‖y_j‖²/(2‖u‖) .
Put F = (2‖u‖/(kβ²))Tφ ∈ X. For n_{i−1} < j ≤ n_i with a_j > 0: |F_j| = (2‖u‖/(kβ²))|φ(y_j)| ≥ α_j‖y_j‖²/β² ≥ α_jΛ_i = a_j. Moreover ‖F‖ ≤ 2(4/3)^{1/2}/(kβ²) < 2.4/(kβ²) ≤ 5/(kβ²). ∎

(With 16^{−i} replaced by smaller numbers every constant larger than 2/(kβ²) is possible.)

## 6. Proposition 6

*The space.* X = ℝ ⊕ c₀, F = (t,(u_n)_{n≥1}), ‖F‖ = max(|t|,sup|u_n|).

*The functionals.* Let η_n = 2^{−n}/(16n), and let θ_{n,1},…,θ_{n,r_n} be points of [−1,1] such that every point of [−1,1] has distance at most η_n/(2n) from one of them; r_n ≤ 2n/η_n+1 points are enough. The index set is {0} ∪ {(n,i) : n ≥ 1, 1 ≤ i ≤ r_n}, and
x₀*(F) = t, x*_{n,i}(F) = u_n−θ_{n,i}t; a₀ = 2^{−1/2}, a_{n,i} = η_n .
These functionals have norm at most 2. Σa² ≤ ½+Σ_n(2n/η_n+1)η_n² ≤ ½+Σ_n(2^{−n}/8+4^{−n}/256) < 1. For F = (0,e_n) the sum of |x*_{n,i}(F)|² over i is r_n, which is not bounded. So there is no Bessel inequality, with any constant.

*(i)* Let S be finite and Σ_Sa′_j² ≤ 1. Let t = 1, u_n = 2 if S contains an index (n,i), and u_n = 0 otherwise. Then F ∈ X, ‖F‖ ≤ 2, |x₀*(F)| = 1 ≥ a′₀, and |x*_{n,i}(F)| = |2−θ_{n,i}| ≥ 1 ≥ a′_{n,i} for (n,i) ∈ S.

*(ii)* Let F = (t,(u_n)) ∈ X with |t| ≥ a₀. Since u_n → 0, there is n ≥ |t| with |u_n| ≤ a₀. Then u_n/t ∈ [−1,1], and there is i with |u_n/t−θ_{n,i}| ≤ η_n/(2n). So |x*_{n,i}(F)| = |t||u_n/t−θ_{n,i}| ≤ η_n/2 < a_{n,i}. If |t| < a₀, the condition for x₀* fails. So no F ∈ X satisfies all conditions. ∎

## 7. Search for counterexamples and numerical evidence

Theorem 1 is proved in Sections 1–3, so there is no counterexample. The following runs were made as asked. They are evidence only; code and outputs are in `code_blind_A/`.

* `small_m.py`: hill climbing over symmetric polytopes K ⊂ B₂^m with at most 14 vertices (12 for m = 4). d(K) and, for given a, inf{λ : …} are computed from vertices of dual polytopes, and a runs over a grid with refinement. The largest values of L(K)d(K) found are in the table.

| m | largest L(K)d(K) found | d(K), L(K) there | upper bound √m |
|---|---|---|---|
| 2 | 1.2071 | 0.88–0.92, 1.31–1.38 | 1.4142 |
| 3 | 1.630 | 0.82–0.85, 1.92–1.98 | 1.7321 |
| 4 | 1.623 | 0.51–0.68, 2.38–3.18 | 2 |

  Always 1 ≤ L(K)d(K) ≤ √m: take for a the minimizing b in the definition of d(K), respectively use Ball's plank theorem with Σ_ja_j ≤ √m. For m = 2 the value is (1+√2)/2, attained by the square with the vertices ±(sin θ, cos θ), ±(cos θ, −sin θ), θ = π/8, for which d = cos θ and L = √2 cos θ. So L(K) = 1/d(K) is false already for m = 2. For m = 4 the best bodies found are essentially three-dimensional (the last entry of a is almost 0), and the search has not converged (the supremum for m = 4 is at least the one for m = 3). The table says nothing about large m.
* `lemma2.py`: Lemma 1 on 2·10⁶ random triples (real and complex); the inequality in Lemma 2 on random configurations. In the extremal configuration (x_j = α_j and f_j = cb_j on B, the remaining mass of f on coordinates with |h_j| ≤ |x_j| ≤ Kα_j−|h_j|) the gain is Kw up to rounding. So Lemma 2 is sharp for this choice of t and D_α.
* `stages.py`: the complete construction of Proposition 3.1 for 400 coordinates, c = 1, 0.7, 0.4, three families a_j, three families z_j, real and complex, against four oracles that return an f with Σ|f_j|² ≤ 1 and Σb_j|f_j| ≥ c and put the remaining mass where it hurts. In all 216 runs every inequality of Lemmas 2 and 3 and of Proposition 3.1 holds.

## 8. Checks and limits

* *Degenerate cases.* J finite; X not reflexive; z_j arbitrary large (D_α is finite because only coordinates with |x_j| < Kα_j count); K with empty interior in Corollary 3 (X = span K); a_j equal to 0 or 1.
* *Where the hypotheses are used.* The Bessel inequality: Σ|h_j|² ≤ ‖h‖² in Lemma 2, and |f_j| ≤ ‖f‖ at the end of Proposition 3.1. Property (D): once per step, with weights proportional to the current levels on a finite set of bad coordinates. Convexity of the unit ball is used only through (D) and the triangle inequality.
* *Not proved here and not claimed:* that (D) or finite largeness implies "large". Each stage of the proof divides the level by a constant K (4/c², and by Remark 3.3 any K > 2/c²), and about ln ln(1/a_j) stages are needed; the method gives no more than a power of the logarithm.

## 9. Literature (consulted only after the proofs were on file)

*Disclosure.* At 04:14 PT the first query returned, among third-party results, an extract from the start page of an older public copy of this repository: the lines of its table for N134 and N139–N142. For N141 and N142 the extract contained the titles, the key words, the title of a paper and the word "partial", but no statement of a result and no proof. I did not open that result, and I stopped this query. The other queries did not return the repository.

* F. L. Nazarov, *The Bang solution of the coefficient problem* (1997). Contains the conjecture "X is large if and only if (D) holds" (with the remark that many people do not believe it) and the question on finite subsystems. It also contains the theorem of de Leeuw, Kahane and Katznelson in an abstract form (Section 10.2 below), and a result with a logarithm: for X = U(𝕋) and Bessel systems with ∫|ψ_j| ≥ β, |(F,ψ_j)| ≥ a_j is solvable in U(𝕋) if Σa_j²|ln a_j|^γ < ∞ for some γ > 2. So the form of the conclusion of Theorem 1 is known for this space, with an exponent that does not depend on β. The method there (approximation of the standard sets of L^∞ by elements of U(𝕋)) is different and uses more than (D).
* F. Lust-Piquard, J. Funct. Anal. 1997, doi:10.1006/jfan.1997.3111. Writes (D) as ‖b‖₂ ≤ K‖b‖_{X→ℓ¹}, which means that ℓ² is contained in the smallest Banach lattice of sequences that contains X, and formulates the general problem whether, for a given X, inf{‖f‖_X : |g| ≤ |f|} is equivalent to a norm. No general answer is given there.
* S. V. Kislyakov, Ann. Inst. Fourier 38 (1988), 147–183, Part II, Section 1.3 ("Theorem on Massiveness"): largeness if for suitable signs the sums Σε_nc_nφ_n, Σ|c_n|² = 1, can be approximated in L² with error O(t^{−β}) by elements of X of norm at most t.
* K. Ball: the plank theorem in every Banach space with Σt_j < 1 (1991), and in complex Hilbert spaces with Σt_j² = 1 (2001).

*Verdict.* I found no result for all Banach spaces with (D), and nothing that contains Theorem 1, Theorem 5 or Proposition 6. The search was short (04:14–04:18 PT, seven queries). Nazarov's result for U(𝕋) should be quoted next to Theorem 1.

## 10. By-products (not asked; they need their own check before any use)

**10.1. (D) is a statement about random signs.** *If X satisfies the Bessel inequality and (D) with constant c, then for all finitely supported b_j ≥ 0 and independent random signs ε_j*
E‖Σ_jε_jb_jx_j*‖_{X*} ≥ (c²/32)(Σb_j²)^{1/2}.
Conversely such an estimate with a constant c₁ gives (D) with c₁, because |Σε_jb_jf_j| ≤ Σb_j|f_j|.

*Proof.* Let Σb_j² = 1, let A₀ be the support of b, ϱ the left-hand side, and g_j(f) = |Re f_j|+|Im f_j|, so |f_j| ≤ g_j ≤ 2^{1/2}|f_j|. All suprema are over ‖f‖ ≤ 1. For A ⊂ A₀ we have E sup_f|Σ_Aε_jb_jf_j| ≤ ϱ (average over the signs outside A), and by the contraction principle for t ↦ |t| (Ledoux–Talagrand, Theorem 4.12), used for the real and for the imaginary parts, E sup_f|Σ_Aε_jb_jg_j(f)| ≤ 4ϱ. Given A_i, choose signs on A_i for which this supremum is at most 4ϱ, and let A_{i+1} be that one of the sets {ε_j = 1}, {ε_j = −1} in A_i with the larger sum of b_j². Then Σ_{A_i}b_j² ≥ 2^{−i}, and G_i = sup_fΣ_{A_i}b_jg_j(f) satisfies G₀ ≤ 2^{1/2} and G_{i+1} ≤ ½(G_i+4ϱ). So G_i ≤ 2^{1/2}2^{−i}+4ϱ. By (D) G_i ≥ c2^{−i/2}. Choose i with c/4 < 2^{−i/2} ≤ c/(2·2^{1/2}). Then 4ϱ ≥ 2^{−i/2}(c−2^{1/2}2^{−i/2}) ≥ (c/4)(c/2) = c²/8. ∎

**10.2. A weaker condition in the theorem of de Leeuw, Kahane and Katznelson.** For A ≥ 1 let Δ(A) be the supremum, over finitely supported b_j ≥ 0 with Σb_j² = 1, of inf{(Σ_j(|f_j|−b_j)²)^{1/2} : f ∈ X, ‖f‖ ≤ A}. In the form given by Nazarov the theorem says (with a function that is at least as large as Δ) that ∫^∞Δ(A)A^{−1}dA < ∞ implies that X is large. *With the potential of Section 1 the condition ∫^∞Δ(A)(A ln A)^{−1}dA < ∞ is sufficient, also with arbitrary shifts z_j.*

*Proof. One step.* Let 0 < δ ≤ 1, Δ(A) < δ/18^{1/2}, α_j ≥ 0, Σα_j² < ∞, T_j = (1+δ)α_j, D(F) = Σ_j(T_j−|x_j(F)|)₊². Let B be a finite set of indices with |x_j(F)| < α_j, and w = Σ_Bα_j² > 0. *There is h with ‖h‖ ≤ 3Aw^{1/2} and D(F+h) ≤ D(F)−½δ²w.* Take b = α1_B/w^{1/2} and f with ‖f‖ ≤ A, Σ(|f_j|−b_j)² ≤ δ²/18, and h = 3w^{1/2}f, e_j = |h_j|−3α_j1_B(j). So Σe_j² ≤ ½δ²w. For j ∉ B Lemma 1(a) bounds the mean increase of the term by |h_j|² = e_j². For j ∈ B, |x_j±h_j| ≥ |h_j|−|x_j| ≥ 2α_j+e_j and T_j ≤ 2α_j, so the new term is at most e_j², and the old one is at least δ²α_j². Hence the mean of D(F±h) is at most D(F)+½δ²w−δ²w. (Tested on 2·10⁵ random configurations: `lemma10.py`.)
*One stage.* As in Lemma 3: for v > 0 there is F′ with Σ{α_j² : |x_j(F′)| < α_j} ≤ v and ‖F′−F‖ ≤ Σ3Aw_i^{1/2} ≤ 3Av^{−1/2}Σw_i ≤ 6Aδ^{−2}v^{−1/2}D(F).
*Iteration.* Let A_s = exp((3/2)^s), V_s = exp(−8(3/2)^s), δ_s = max(5Δ(A_s),2^{−s}). Since Δ is decreasing, ∫_{A_{s−1}}^{A_s}Δ(A)(A ln A)^{−1}dA ≥ Δ(A_s)ln(3/2), so Σδ_s < ∞. Fix s₀ with δ_s ≤ 1 for s ≥ s₀, let τ_{s₀} = 1, τ_{s+1} = τ_s/(1+δ_s), τ = lim τ_s > 0, and let Σa_j² ≤ V_{s₀}. Start with F^{(s₀)} = 0 and use one stage with A_s, δ_s, α_j = τ_{s+1}a_j, v = τ_{s+1}²V_{s+1}. By induction Σ{a_j² : |x_j(F^{(s)})| < τ_sa_j} ≤ V_s, D(F^{(s)}) ≤ τ_s²V_s and
‖F^{(s+1)}−F^{(s)}‖ ≤ 6A_sδ_s^{−2}τ_s²τ_{s+1}^{−1}V_sV_{s+1}^{−1/2} ≤ 12·4^sA_sV_s^{1/4} = 12·4^s exp(−(3/2)^s).
So F = lim F^{(s)} exists, with a bound for ‖F‖ that depends only on Δ. For fixed j take s so large that V_s < a_j² and the tail of the last series from s on is at most ½τa_j. Then |x_j(F)| ≥ τ_sa_j−½τa_j ≥ ½τa_j. Scaling gives the assertion. ∎

This shows where the logarithm in Theorem 1 comes from: (D) gives only one fixed quality of approximation, so each stage loses a constant factor. It does not settle N141, because (D) does not imply Δ(A) → 0: if the coordinates are tied in pairs, that is, K is the set of all Σ_iλ_i(e_{2i−1}+e_{2i})/2^{1/2} with Σλ_i² ≤ 1, then d(K) = 2^{−1/2}, but Σ_j(|v_j|−b_j)² ≥ ½ for b = e₁ and every v ∈ span K.
