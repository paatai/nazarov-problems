Curated by Paata Ivanisvili

# Addendum B: the exact formula in short form, almost centred operators, other norms

22 December 2026, PT. Problem N029. Author: the recorder (auditor A), written after the audit was frozen and after the blind reconstruction was final.
**Status:** Section 1 is a shortened form of Section 2 of `blind_reconstruction_A.md`; the statement for s = 1 has passed both checks. Section 1 for s ≠ 1 and Sections 2, 3, 4 were **checked line by line by a second reader** on 22 December 2026 (`second_check_additions.md`: valid with the fixes F1–F5, which are applied below; the version that was checked has md5 9e72fe7a81ba9f0a7a19ba752caaf5bb). There was no blind reconstruction of these parts.

Notation: σ = |S^{n−1}| (n = 1: σ = 2). U ⊂ ℝⁿ is open, 0 < |U| < ∞, d(a) = dist(a, ℝⁿ∖U), so d is bounded, 1-Lipschitz, d = 0 outside U and |∇d| = 1 a.e. in U. ⟨f⟩_B is the average over a ball, ⟨f⟩_{∂B} the average over a sphere. "λ" is the centring parameter: M_λf(x) = sup{⟨f⟩_{B(a,r)} : |x−a| ≤ λr}, 0 < λ ≤ 1.

## 1. The exact formula

ψ(a) = ½(|a|²−d(a)²) = max_{z∉U}(a·z−½|z|²) is convex. ∇ψ(a) = a−d∇d is the point of ℝⁿ∖U nearest to a (a.e.). So m = (1/n)Δψ is a nonnegative measure on U: it is 1/n times the divergence of the nearest-point map.

**Theorem B1.** For every s > 0 and every f ∈ C_c(ℝⁿ)

(1)  s² ∫_U ⟨f⟩_{B(a,sd(a))} dm(a) = ∫_U f + (s²−1) ∫_U ⟨f⟩_{∂B(a,sd(a))} da.

For s = 1 this is ∫_U f = ∫_U ⟨f⟩_{B(a,d(a))} dm(a), the tiling formula. For s ≥ 1 all terms are nonnegative if f ≥ 0, and (1) holds for all Borel functions f ≥ 0 (s > 1: the last term is the integral of f against the image of σ^{−1}dω da under (a,ω) ↦ a+sd(a)ω; s = 1: there is no last term). For 0 < s < 1 the same is true if the last term is moved to the left side. (A null set may be seen by the averages over spheres if s = 1; for s ≠ 1 formula (1) shows that this does not happen.)

*Proof.* Let f ∈ C_c^∞(ℝⁿ).
*Step 1.* For a unit vector ω put f_s(a) = f(a+sd(a)ω). Then ∂_s[f_s(1+s∇d·ω)] = div(f_s d ω) a.e.: both sides are d(ω·∇f)(1+s∇d·ω)+f_s∇d·ω. The field f_s d ω is Lipschitz, has compact support and vanishes outside U. Hence

(2)  ∫_U f(a+sd(a)ω)(1+s∇d(a)·ω) da = ∫_U f da for all s ≥ 0.

*Step 2.* Let v_s(a) = ∫_{B(a,sd(a))} f. If the centre moves by h, the boundary point in the direction ω moves in the normal direction by (ω+s∇d)·h+o(|h|). So ∇v_s = (sd)^{n−1}∫_{S^{n−1}} f(a+sdω)(ω+s∇d) dω, and since |∇d| = 1 and 1+s∇d·ω = s(∇d·ω+s)+(1−s²),

  ∫_{S^{n−1}} f(a+sdω)(1+s∇d·ω) dω = s^{2−n}d^{1−n}∇d·∇v_s + (1−s²)∫_{S^{n−1}} f(a+sdω) dω.

*Step 3.* ∫_U d^{1−n}∇d·∇v_s da = n∫_U d^{−n}v_s dm. For Lipschitz v with compact support in U this is −∫∇ψ·∇(d^{−n}v) = ∫(d∇d−a)·∇(d^{−n}v) = ∫d^{1−n}∇d·∇v. The function v_s is Lipschitz on ℝⁿ with bounded support and |v_s| ≤ C dⁿ; insert the cut-off χ_ε = min(1,(d/ε−1)₊). The additional term is ∫d^{1−n}v_s∇d·∇χ_ε, at most C·2ε·ε^{−1}|{ε < d < 2ε}| → 0. (Let f ≥ 0 first; then monotone convergence on the side of m. The general case by linearity.)
Integrate the identity of Step 2 over U, use (2) and v_s = (σ/n)sⁿdⁿ⟨f⟩_{B(a,sd)}, and divide by σ. This is (1) for f ∈ C_c^∞(ℝⁿ). For s = 1 and f ↑ 1 we get m(U) = |U| < ∞. So both sides of (1) are continuous for uniform convergence with supports in a fixed compact set, and (1) holds for all f ∈ C_c(ℝⁿ). ∎

**Lemma B2.** For s ≥ 0 and Borel functions f ≥ 0: ∫_U ⟨f⟩_{∂B(a,sd(a))} da ≥ (1+s)^{−1}∫_U f.

*Proof.* Fix ω and Φ(a) = a+sd(a)ω. Every y ∈ U is a value of Φ on U: r−sd(y−rω) is negative or zero at r = 0 and positive for r > s·sup d; at a zero r put a = y−rω; then sd(a) = r, and a ∈ U (if r = 0, then s = 0 and a = y). The Jacobian of Φ is |1+s∇d·ω| ≤ 1+s. By the area formula (1+s)∫_U f(Φ(a)) da ≥ ∫_U f. Average over ω. ∎

## 2. Almost centred operators over Euclidean balls

**Theorem B3.** Let 0 < λ ≤ 1. For every n ≥ 1, 0 ≤ f ∈ L¹_loc(ℝⁿ) and t > 0

  ∫_{M_λf>t} f ≤ λ^{−1} t |{M_λf > t}|.

Hence, for every n ≥ 1 and 1 < p < ∞, **λ·p/(p−1) ≤ inf_f ‖M_λf‖_p^p/‖f‖_p^p ≤ p/(p−1)**.

*Proof.* U = {M_λf > t} is open; let 0 < |U| < ∞ and s = 1/λ. For a ∈ U let z ∉ U with |a−z| = d(a). Then |z−a| = λ·sd(a), so ⟨f⟩_{B(a,sd(a))} ≤ M_λf(z) ≤ t. By (1), Lemma B2 and m(U) = |U|

  s²t|U| ≥ ∫_U f + (s²−1)(1+s)^{−1}∫_U f = s∫_U f.

The lower bound follows as for λ = 1 (M_λf ≥ f a.e., multiply by pt^{p−2}, integrate). The upper bound: M_λ ≤ M₁. ∎

*Remarks.* (a) So the best constant tends to p/(p−1) as λ → 1, uniformly in the dimension. The constructor's remark (§8, 2) has λⁿ instead of λ. Item (vi) of the sheet has, for every body, γ_n(λ) instead of λ, and γ_n(λ) → λ/(1+λ) as n → ∞; for small n and small λ, γ_n(λ) is larger than λ (n = 2: λ < 0.397). So for balls the infimum is at least max(λ, γ_n(λ))·p/(p−1).
(b) The bound is larger than 1 only for p < 1/(1−λ); for the other p see item (viii) of the sheet (balls, every p, constant not explicit).
(c) *The order 1/λ is optimal among constants that do not depend on n:* if ∫_{M_λf>t} f ≤ C(λ)·t|{M_λf > t}| holds for balls in all dimensions, then C(λ) ≥ 1/(3eλ) for 0 < λ ≤ 1/3. Let n ≥ 3, f(x) = |x|^{2−n}. Then M_λf = c f with c ≤ (1+λ)^{n−1}: let |x| = 1 and |x−a| ≤ λr. If r ≤ |a|, then |a| ≥ 1/(1+λ) and ⟨f⟩_{B(a,r)} = |a|^{2−n} ≤ (1+λ)^{n−2}. If r > |a|, then ⟨f⟩_{B(a,r)} = r^{2−n}(1+½(n−2)(1−|a|²/r²)); write r = ρ/(1+λ), ρ ≥ 1; from |a| ≥ 1−λr one gets 1−|a|²/r² ≤ 2(1+λ)(ρ−1), and ρ^{n−2} ≥ 1+(n−2)(ρ−1) gives ⟨f⟩_{B(a,r)} ≤ (1+λ)^{n−1}. The set {M_λf > t} is a ball, and ∫_{M_λf>t}f = (n/(2c))·t|{M_λf > t}|. For n = ⌊1/λ⌋ ≥ 3 we have c ≤ (1+λ)^{n−1} < e, and the factor is at least n/(2e) ≥ (1/λ−1)/(2e) ≥ 1/(3eλ).
(d) For n = 1 a single interval gives the better constant 2/(1+λ): if (0,ℓ) is a component of U, use the interval with centre ℓλ/(1+λ) and half length ℓ/(1+λ). For n = 2 and a ball U one ball gives (2/(1+λ))² ≤ 1/λ. The sharp constants for λ < 1 are open.

## 3. Other norms

Let ‖·‖ be a norm that is C¹ away from 0 and strictly convex, K its unit ball. For x ≠ 0 let x° = ∇‖·‖(x), so x°·x = ‖x‖ and |y·x°| ≤ ‖y‖. Put

  C(K) = sup{(1−e°·θ)/(1−θ°·e) : e, θ ∈ ∂K, e ≠ θ} ∈ [1,∞].

**Theorem B4.** For the uncentered maximal function M of K, every 0 ≤ f ∈ L¹_loc and t > 0: ∫_{Mf>t} f ≤ C(K)·t|{Mf > t}|; so inf_f‖Mf‖_p^p/‖f‖_p^p ≥ p/((p−1)C(K)).
For the unit ball of ℓ_q^n, 1 < q < ∞, C(K) ≤ γ(q) with γ(q) < ∞ independent of n, and γ(q) → 1 as q → 2.

*Proof.* Let d be the distance to ℝⁿ∖U in the norm and κ the cone measure on ∂K, κ(∂K) = n|K|. Where d is differentiable, the nearest point π(a) is unique, a−π(a) = d(a)e with e = e(a) ∈ ∂K, and ∇d(a) = e°. As in Step 1, ∫_U∫_{∂K}φ(a+dω)(1+e°·ω)dκ(ω)da = n|K|∫_Uφ for φ ∈ C_c^∞(U). As in Step 2, with v(a) = ∫_{a+d(a)K}φ and N dS = ω°dκ on ∂K: e·∇v = d^{n−1}∫_{∂K}φ(a+dω)(1+e·ω°)dκ(ω). As in Step 3 (with the field d^{1−n}e = d^{−n}(a−π(a)))

  ∫_U d^{1−n}e·∇v da = ∫_U d^{−n}v d(div π).

*div π ≥ 0:* for finite ℝⁿ∖U = Z the map π is constant on the cells, and across the wall between the cells of z_i and z_j it jumps by z_j−z_i = d(e_i−e_j), while the normal is a positive multiple of e_i°−e_j° ≠ 0; and (e_i−e_j)·(e_i°−e_j°) = (1−e_i·e_j°)+(1−e_j·e_i°) ≥ 0. (Three cells meet in dimension n−2 only, because the dual ball is strictly convex.) In general approximate ℝⁿ∖U by finite nets; the nearest points converge a.e. and stay locally bounded.
So m_K = (1/n)div π is a nonnegative measure and ∫_U∫_{∂K}φ(a+dω)(1+e·ω°)dκda = n|K|∫_U⟨φ⟩_{a+dK}dm_K. Letting φ ↑ 1_U and using ∫ω°dκ = ∫N dS = 0 gives m_K(U) = |U|. With θ = −ω, 1+e°·ω ≤ C(K)(1+e·ω°). Hence ∫_Uf ≤ C(K)∫_U⟨f⟩_{a+dK}dm_K ≤ C(K)t|U| for U = {Mf > t}.
*ℓ_q:* for ‖e‖_q = ‖θ‖_q = 1, 1−e°·θ = Σ_i h(θ_i,e_i) with h(x,y) = |x|^q/q+(1−1/q)|y|^q−|y|^{q−2}yx ≥ 0, and 1−θ°·e = Σ_i h(e_i,θ_i). The quotient h(x,y)/h(y,x) is homogeneous of degree 0, positive, and extends continuously to x = y with the value 1; so its supremum γ(q) is finite, and it tends to 1 as q → 2. ∎

For cubes C(K) = ∞, in accordance with item (ii) of the sheet. By item (vii) of the sheet every body has a gain that does not depend on n, so Theorem B4 is of interest near ellipsoids only: there the constant is close to p/(p−1), for ℓ_q^n uniformly in n.

## 4. Attainment on the line and for parallelepipeds (problem N024)

For Euclidean balls in every dimension the infima are not attained: `blind_reconstruction_A.md`, Section 7. For n = 1 there is a short proof, and it settles Problem 6.1 ("Attainment") of `paper/maximal-lower-bound`.

**Proposition B5.** For n = 1 the infimum p/(p−1) of ‖Mf‖_p^p/‖f‖_p^p is not attained. For the maximal function over all parallelepipeds with sides parallel to n fixed vectors it is not attained either, for every n.

*Proof.* n = 1: let 0 ≤ f ∈ L^p, f ≠ 0, with equality. Since ‖Mf‖_p^p ≥ ∫_0^∞ pt^{p−2}∫_{Mf>t}f dt = (p/(p−1))∫f(Mf)^{p−1} ≥ (p/(p−1))‖f‖_p^p, there is t ∈ (0,‖Mf‖_∞) with ∫_U f = t|U|, U = {Mf > t}, 0 < |U| < ∞. For a component (a,b) of U and a < x < b the intervals [a,x] and [x,b] contain points where Mf ≤ t, so ∫_a^x f ≤ t(x−a) and ∫_x^b f ≤ t(b−x). The sum over all components is an equality, so both are equalities for every x, and f = t a.e. on U. Outside U, f ≤ Mf ≤ t a.e. So f ≤ t a.e., Mf ≤ t everywhere and U = ∅, a contradiction. n ≥ 2: after a linear change of variables the sides are parallel to the axes; by the slicing lemma of that paper (Lemma 2.5 there: M_S f(x₁,x') ≥ M[f(·,x')](x₁) for a.e. x' and all x₁) equality for f would give equality for almost every slice f(·,x'); so all slices vanish and f = 0. ∎

*Addition (second reader).* For the same family 𝒬 of parallelepipeds and 0 < t < 1, inf_E |{M_𝒬1_E > t}|/|E| = 1/t, and this infimum is not attained. Upper bound: `blind_reconstruction_A.md`, Section 5.1. Lower bound: by slicing and the case n = 1, |{M_𝒬1_E > t}| ≥ ∫|{M1_{E_{x'}} > t}| dx' ≥ |E|/t. If equality holds, then almost every slice has equality, and the argument for n = 1 gives 1_{E_{x'}} ≤ t < 1 a.e., so |E| = 0.

## 5. Numerics

`code_record/check_formula.py`, output `.txt` (plane; an irregular region with two holes on a 900×900 grid, exact distance transform, five-point Laplacian of ψ, exact lens and arc formulas): the two sides of (1) agree within 1.6 per cent (grid error) for s = 0.5, 1, 1.25, 1.6, 2.5, 6 and five discs, some of them partly outside U; m(U)/|U| = 1.003; Lemma B2 holds with room.
`code_record/gamma_q.py`: γ(1.8) = 1.31, γ(1.9) = 1.13, γ(2.1) = 1.12, γ(2.2) = 1.24, γ(3) = 2.30, γ(4) = 3.73.
`code_record/check_lq.py` (plane, a square with seven points removed, 360×360 grid, 300 test points): for q = 1.5, 2, 4, 8 the divergence of the nearest-point map is nonnegative, m_K(U)/|U| = 1.006, and the coverage by the bodies a+d(a)K stays between 1/γ(q) and γ(q), with room for q ≠ 2.
