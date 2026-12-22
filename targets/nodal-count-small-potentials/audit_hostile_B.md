Curated by Paata Ivanisvili

# Hostile audit B: Theorem B (almost all eigenfunctions of a cluster have few nodal domains) and the uniformity in t

Audited text: Section 6 of `audit_hostile_A.md` (md5 fc4e23b36c36bb722f30b177d257d1a9): Theorem B, its Corollary, the remark on uniformity as the potential tends to 0, and the sheet text (B) in Section 8. Statement also in `blind_statements_B.md` (md5 6ac71054183de4447f44b33c302fdfa6). Work: Monday 21 December 2026, 22:40–23:06 PT. I wrote `constructor_A.md`, not Theorem B. Not opened: `blind_reconstruction_B.md`. My code: `code_audit_B/` (nothing shared with `code_audit_A/`), output `code_audit_B/results_check.txt`, `results_clusters.txt`.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| (a) averages of V_p over great circles | VALID (recomputed by hand and in exact arithmetic) |
| (b) level sets of b_p, condition (g1) | VALID |
| (c) limit b_∞ = cos 2φ, derivative and difference formula | VALID (recomputed by hand) |
| (d) good triples for large p | VALID; the poles ±e₂ do no harm; C¹-convergence is enough |
| (e) order of choices r → η → p → 𝒰, use of Lemmas 8.1, 8.2 and Theorem A | VALID |
| **Theorem B** | **VALID** |
| **Corollary** | **VALID** |
| **Uniformity in t ∈ (0,1]** (Theorem 1 and Theorem B) | **VALID**; complete argument in Section 3; also for t ∈ (0,T] with any fixed T |
| Consequence "at most a δ-portion of the eigenfunctions can have the random-wave count" | VALID WITH FIX: only for δ < a (fix B1) |

No gap. The required fixes concern wording only (Section 5).

## 1. The proof, step by step

**(a)** Let ω = (sinθ cosφ, cosθ, sinθ sinφ), u = ∂_θω, v = (−sinφ,0,cosφ), x(s) = u cos s+v sin s. Then x₂ = −sinθ cos s and x₁²−x₃² = cos2φ(cos²θ cos²s−sin²s)−cosθ sin2φ sin2s. The last term is odd in s. With I_k = mean of cos^{2k}s = 4^{−k}binom(2k,k), I_{k+1} = I_k(2k+1)/(2k+2) and c = cos²θ, the mean of (x₁²−x₃²)x₂^{2k} is cos2φ·(1−c)^k[(1+c)I_{k+1}−I_k] = cos2φ·(1−c)^k I_k((2k+1)c−1)/(2k+2). Since ω₁²−ω₃² = (1−c)cos2φ this is the formula of the text, also for k = 0. The coefficient of c^k in g_k is (−1)^{k−1}I_k(2k+1)/(2k+2) ≠ 0, so the system is triangular and solvable. For p = 2: (8/3)·(3/8)[(1−ω₃²)²−(1−ω₁²)²] = (ω₁²−ω₃²)(1+ω₂²). Correct. Exact rational test for p = 1, 2, 3, 4, 7, 10: correct.
*Shorter:* by the Funk–Hecke formula the mean of a spherical harmonic Y of even degree l over ω^⊥ is P_l(0)Y(ω), P_l(0) ≠ 0; so every even polynomial on S² is the average of exactly one even polynomial. No explicit coefficients are needed.

**(b)** b_p = f(θ)cos2φ with f = 1−cos^{2p}θ. For μ ∈ (0,1): b_p = μ needs f(θ) ≥ μ, i.e. θ ∈ [θ_μ,π−θ_μ], cosθ_μ = (1−μ)^{1/(2p)} ∈ (0,1). There ψ = ½arccos(μ/f) ∈ [0,π/4), and ψ = 0 exactly at the two end points. So each of the two pieces {φ = ±ψ(θ)}, {φ = π±ψ(θ)} is one closed curve, they are disjoint because ψ < π/4 < π/2, and the antipodal map (θ,φ) ↦ (π−θ,φ+π) exchanges them. If ψ > 0, ∂_φb_p = −2f sin(±2ψ) ≠ 0. If ψ = 0, ∂_θb_p = 2p cos^{2p−1}θ sinθ ≠ 0 at θ_μ and at π−θ_μ, because θ_μ ∈ (0,π/2). The poles are not on the level set (b_p = 0 there). μ < 0 follows by the rotation φ ↦ φ+π/2, which maps b_p to −b_p. So (g1) holds for every μ ∈ (−1,1)∖{0} and every finite p.

**(c)** For x₂ ≠ 0 the circle C_x does not pass through ±e₂. The e₂-component of ω×ω′ is −sin²θ·φ′, and ω×ω′ = ±x, so |φ′| = |x₂|/sin²θ > 0. The projection of C_x along e₂ is an ellipse around the origin that is run through once, so φ is a diffeomorphism of C_x onto the circle. From x·ω = 0: cotθ = −(x₁cosφ+x₃sinφ)/x₂ and 1/sin²θ = 1+cot²θ. Hence |∂_τb_∞| = 2|sin2φ||x₂|(1+(x₁cosφ+x₃sinφ)²/x₂²), which is the formula of the text. For φ = ±ψ, cos2ψ = μ: the difference of the squares is 4x₁x₃ sinψ cosψ = 2x₁x₃(1−μ²)^{1/2}, so the difference of the derivatives is 4(1−μ²)x₁x₃/|x₂|. Correct, including the constant. The points φ = π±ψ are the antipodes and give the same values.

**(d)** On K_r×J_±: |∂_τb_∞| ≥ 2(1−(1−η)²)^{1/2}r, and the gap in (g3) is at least 4(1−(1−η)²)r. If ω ⊥ x, then |ω₂| = |ω·(e₂−x₂x)| ≤ (1−x₂²)^{1/2} ≤ (1−r²)^{1/2}. So all circles C_x, x ∈ K_r, lie in the compact set A_r = {|ω₂| ≤ (1−r²)^{1/2}}, on which b_∞ is smooth and b_p−b_∞ = −cos^{2p}θ cos2φ tends to 0 with all derivatives (like p^k(1−r²)^{p−k}). I went through the proof of Lemma 8.2: for (g2) it uses b₀, b and their derivatives along C_x, x ∈ K, only; for (g3) in addition that ∂_τb₀ is uniformly continuous on these circles. Nothing is used at the poles, where b_∞ has no limit. (g1) is not obtained by passing to the limit but from (b) for the given p. So (b_p,J_±,K_r) is good for p ≥ p₁(r,η). The sign of x₁x₃, hence the sign of the gap, differs between the parts of K_r; this is allowed.

**(e)** r depends on δ; η on δ; p on (r,η,δ); 𝒰 on (r,η,p). S²∖K_r decreases to {x₂ = 0}∪{x₁x₃ = 0}, a null set. The level sets {|cos2φ| = 2η}, {|cos2φ| = 1−2η} are null and b_p → b_∞ off the poles, so the proportion of {2η ≤ |b_p| ≤ 1−2η} tends to (2/π)(arcsin(1−2η)−arcsin 2η), which tends to 1 as η → 0. If ‖V̄−b_p‖_∞ < η, then {2η ≤ |b_p| ≤ 1−2η} ⊂ {V̄ ∈ J₊∪J₋}. Lemma 8.1 needs null level sets at the end points of tJ_±: they are regular values of tV̄ by (g1). Theorem A is applied to tJ₊ and tJ₋ separately and gives limsup D/n² ≤ (2/π)σ(S²∖K_r) ≤ δ/2 < δ; Lemma 8.1 gives the proportion ≥ 1−δ/2 > 1−δ in the limit. Both strict inequalities give n₀.

**Corollary.** The indices n² < j ≤ (n+1)² form the n-th cluster for n > ‖V‖_∞; N ≤ D−1; δn² ≤ δλ_j as soon as n ≥ ‖V‖_∞. Σ_{n₀≤n<m}(1−δ)(2n+1) = (1−δ)(m²−n₀²) and J < (m+1)² give the liminf. The set 𝒱_δ = ∪_{t>0}t𝒰° is open and invariant under multiplication by t > 0. The basis is arbitrary, because δ-poor is a property of all real eigenfunctions of the eigenvalue. Correct.

## 2. Attacks that failed

1. *Limit p → ∞ near the poles.* θ_μ → 0 as p → ∞, so the level curves run into the poles in the limit. This would matter only for circles C_x through a neighbourhood of ±e₂, that is for x₂ near 0; these x are outside K_r. For every finite p the level curves are regular.
2. *Hidden dependence of c or δ on t or on higher derivatives of V.* None: r, η, p, 𝒰 are chosen from the averages in C¹; t and the higher derivatives enter n₀ only.
3. *Two intervals instead of one.* Theorem A and Lemma 8.1 are used for each interval; the shift 0 (where the level set of b_p is singular and passes through the poles) is excluded.
4. *Forbidden region.* For |μ| close to 1 the circles near which nothing is known fill a large set for small p. For large p and |μ| ≤ 1−η every circle with |x₂| ≥ r meets the level set four times. Consistent.
5. *Contradiction with symmetric eigenfunctions.* V_p is even in each coordinate, so there are eigenfunctions odd in x₁ and x₃, with true crossings on {x₁ = 0}, {x₃ = 0}. These sets are outside K_r. Consistent with (g3), which fails exactly for x₁x₃ = 0.
6. *p too small.* For (r,η,p) = (0.2,0.1,4) and (0.1,0.05,20) my checker reports 202 and 173 violations in 720 cases, so it is able to see failures; for (0.2,0.1,200), (0.1,0.05,800), (0.05,0.03,3500) there are none on the boundary of K_r with μ at the end points of J_±, and the smallest derivative and gap agree with the bounds in (d).

## 3. Uniformity in t (complete argument)

Let T > 0, t ∈ (0,T], φ a normalized eigenfunction of −Δ+tV in the n-th cluster, λ = n(n+1)+tμ′; min–max gives |μ′| ≤ ‖V‖_∞. Replace V−μ by t(V−μ′) in Section 4 of `constructor_A.md` and put 𝒲′(s) = e^{−isA}(V−μ′)e^{isA}. I list every formula that changes.

- Lemma 4.1: (i) (A−ħ⁻¹)φ = −ħtG(V−μ′)φ; (ii) φ(s) = φ+iħt∫₀^sG𝒲′(r)φ(r)dr; (iii) φ(2π) = φ gives tG∫₀^{2π}𝒲′φ(s)ds = 0, hence, as t ≠ 0 and G is injective, ∫₀^{2π}𝒲′(s)φ(s)ds = 0 **without** the factor t; (iv) the k-th term carries (iħt)^{k−1}, the remainder is ≤ C(T)ħ^K.
- Lemma 4.2: P₁ = ħ²(−Δ+tV−λ), symbol |ξ|²−1, all seminorms bounded for t ≤ T. Lemma 4.4: Q = Q_{ħ,μ′,t} is a polynomial in t with coefficients in Ψ^comp, bounded uniformly; principal symbol V̄∘ω−μ′; ‖Qφ‖ ≤ C_K(T)ħ^K.
- (4.2): 2π(V_av−μ′)φ = −iħtR′φ+O(ħ²), R′+R′* = (2π)²(V_av−μ′)G(V_av−μ′). In Prop. 4.5(3) the right side becomes (iħt/2π)⟨(R′*B+BR′)φ,φ⟩+O(ħ²) = o(ħ). So for sequences t_j ∈ (0,T], μ′_j → μ′, the four properties hold on {V̄∘ω = μ′}.
- Sections 5–7: only Q, P₁ and the measure are used. In Lemma 7.3, Λ = λ+T‖V‖_∞. So Theorem A holds with the supremum taken also over t ∈ (0,T] (take sequences n_j, t_j, φ_j).
- Lemma 8.1: Σ_kf(μ′_{n,k}(t)) = tr(Π_nf(V_av))+O(1) uniformly in t ≤ T for every polynomial f, and the main term does not depend on t. A sequence t_n for which the proportion in J does not converge would contradict this.

Together: n₀ depends on V and T only. (The route with the two first-order equations Op_ħ(v)φ = μ′φ+O(ħ), −ħ²Δφ = φ+O(ħ²) gives the same at once, because t cancels in Π_n(V−μ′)φ = 0.)

## 4. Numerics (evidence only)

`check_theorem_B.py`: Section 1 (a), (c), (d), (e) as reported above. `cluster_counts_B.py`: number of nodal domains for the eigenfunctions of Π_nV_pΠ_n (limit t → 0), whole clusters, own Legendre recurrence, own treatment of near-crossings (sign of the bilinear saddle value; exact crossings are not joined), regions with |φ| ≤ 10⁻¹⁰max|φ| not counted:

| functions | n | number of functions | D/n²: mean | median | 90 % | largest | D/n: mean |
|---|---|---|---|---|---|---|---|
| Gaussian spherical harmonics | 60 / 120 | 12 / 6 samples | 0.060 / 0.061 | | | 0.073 / 0.064 | |
| V_p, p = 2 | 60 | all 121 | 0.040 | 0.041 | 0.059 | 0.066 | 2.4 |
| V_p, p = 2 | 120 | 81 of 241 | 0.020 | 0.022 | 0.028 | 0.030 | 2.4 |
| V_p, p = 10 | 60 | all 121 | 0.040 | 0.041 | 0.059 | 0.066 | 2.4 |
| V_p, p = 10 | 120 | 81 of 241 | 0.020 | 0.021 | 0.030 | 0.033 | 2.4 |
| V_p, p = 30 | 120 | 81 of 241 | 0.020 | 0.021 | 0.030 | 0.033 | 2.4 |
| V_p, p = 2 | 240 | 29 of 481 | 0.009 | 0.011 | 0.014 | 0.014 | 2.2 |
| V_p, p = 10 | 240 | 29 of 481 | 0.010 | 0.010 | 0.015 | 0.016 | 2.4 |

(40 grid points per wavelength, 36 for n = 240; for p = 2, n = 240 on average 10 % of the sphere lies below the threshold and is not counted, in the other cases at most 1–5 %; the count depends little on the shift: D/n² = 0.016–0.022 in all bins of the shift for n = 120.)

The count for V_p grows like n (about 2.4·n) for all shifts, so D/n² falls, as Theorem B predicts, while the value for Gaussian harmonics stays at 0.060. This is seen already for p = 2, while Theorem B is a statement for large p. (The rows for n = 240 were added at 23:15 PT.)

## 5. Required fixes (wording only)

- **B1.** "So at most a δ-portion of the eigenfunctions can have the random-wave count aλ" (Section 0, item 2, and the last sentence of the sheet text (B)) is true only for δ < a, because "at most δλ" does not exclude aλ if δ ≥ a (a ≈ 0.06). Write: "for δ < a, every set of indices j along which N(φ_j)/λ_j → a has upper density at most δ".
- **B2 (done).** In the version of `audit_hostile_A.md` that I audited the table in Section 4 was a placeholder. The version of 22:58 PT (md5 ec09149c9ae3857e594a64fb66f665b0) contains the table and the condition δ < a of B1; its Section 6 is unchanged.
- **B3 (recommended).** State Theorem B with a C¹-neighbourhood: 𝒰 enters only through ‖V̄−b_p‖_{C¹} ≤ ‖V−V_p‖_{C¹}. State the uniformity in the theorem itself: n₀ = n₀(V,T) for all t ∈ (0,T].
- **B4 (recommended).** Existence of V_p by Funk–Hecke in one line; give p = 2 as an example.

What Theorem B does not decide, for the paper and the sheet: whether for a fixed V a positive portion smaller than δ has the random-wave count; limsup N(φ_j) = ∞; metrics.
