Curated by Paata Ivanisvili

# N121, Statement T5 (Steiner point and incentre in every dimension): blind reconstruction (level 1)

STATUS: FINAL, 3:43 AM PT, 30 December 2026. Statement read at 3:32 AM PT, 30 December 2026; this file started 3:38 AM PT. Read: `blind_inputs/n121_T5_blind_statements.md` (md5 76ed485ac7b68e43255cfbe24d57261e) and my own report `n121_thm34_blind_reconstruction.md` (md5 ee887a8c64e131248bac6f3e3de39838, called [T34] below); nothing else on N121.

## 0. Result
| Claim | Verdict |
|---|---|
| T5, 3 ≤ d ≤ 7 | proved in [T34], Section 6 |
| T5, both constants best possible, all d ≥ 3 | proved in [T34], Section 5 |
| T5, upper bound with diam K, d ≥ 8 | **PROVED** by hand (Sections 1–7) |
| T5, upper bound with R(K), d ≥ 8 | **PROVED** by hand (Sections 1–7) |
| **T5 for all d ≥ 3** | **PROVED**, level 1 |

**Idea.** Let r be the inradius. If r > E_d−E_{d−1}, the quoted fact for the point i−re ∈ K gives the claim. If r is smaller, K lies in a slab of a width w ≤ S_dr (Steinhagen), S_d ≈ 2√d. In [T34] I used that a slab of the width w raises the bound E_{d−1} by at most w/(2π); this is good only for d ≤ 7. The new point is Lemma 4: the increase is at most ½γ_dw·E'_{d−1} resp. ½γ_dw with the mean width γ_d ≈ (2/(πd))^{1/2} of a unit segment. As ½γ_dS_d → (2/π)^{1/2} = 0.798 < 1, the loss r wins in every dimension.

## 1. Notation and the multipliers
m ≥ 2; u is uniform on S^{m−1}, t the angle between u and a fixed unit vector e; t has the density c_m sin^{m−2}t on [0,π]; P_m(·) and 𝔼_m[·] denote probability and mean for this law. ω(t) = ω_m(t) = cos t sin^{m−2}t, θ_a = (π+a)/2, so sin θ_a = cos(a/2), cos θ_a = −sin(a/2). F_m(a), Π_m(a) are the functions in the definitions of E_m and E'_m. Differentiation gives
(1.1) F_m'(a) = c_m[cos^m(a/2) − sin a∫_a^{θ_a}sin^{m−2}t dt], Π_m'(a) = c_m[cos^{m−1}a − sin a∫_a^{a+π/2}sin^{m−2}t dt].
Let 𝓗 be the class of the functions H(θ), θ ∈ [0,π], which are the support functions of convex bodies in R^m invariant under all orthogonal maps that fix e (θ = angle to e). For such a body ⟨s,e⟩ = mc_m∫_0^πHω ([T34], (2.2)). H_a, H'_a are the support functions of K_a = conv({−e}∪cap_a), K'_a = conv({0}∪cap_a), cap_a the points of the unit sphere with an angle ≤ a to e: H_a = 1, cos(θ−a), −cos θ on [0,a], [a,θ_a], [θ_a,π]; H'_a = 1, cos(θ−a), 0 on [0,a], [a,a+π/2], [a+π/2,π]. We have F_m(a) = 1+mc_m∫H_aω, Π_m(a) = mc_m∫H'_aω. As ∂_aH_a = sin(θ−a) on (a,θ_a) and 0 elsewhere, F_m'(a) = mc_m∫_a^{θ_a}sin(θ−a)ω(θ)dθ, and in the same way Π_m'(a) = mc_m∫_a^{a+π/2}sin(θ−a)ω(θ)dθ.

**Lemma 1** ([T34], Section 4). (R) Let a ∈ (0,π/2), F_m'(a) = 0. There is γ ≥ 0 such that ∫_a^{θ_a}Hω ≤ γH(a) for all H ∈ 𝓗, with equality for H = H_a. Moreover F_m(a) = E_m.
(D) Let a ∈ (0,π/6], Π_m'(a) = 0. There is γ' ≥ 0 such that ∫_a^{a+π/2}Hω ≤ γ'H(a) for all H ∈ 𝓗, with equality for H = H'_a. Moreover Π_m(a) = E'_m.
*Proof.* (R) is Step 3 and the first line of Step 4 of the proof of Proposition A(R) in [T34]: the number Q(a) there is F_m'(a)/(mc_m), and G(θ) = −∫_θ^{θ_a}sin(τ−θ)ω(τ)dτ on [a,θ_a] is ≥ 0, vanishes with its derivative at θ_a, vanishes at a, and has γ = G'(a+) ≥ 0; the inequality is ∫G d(H''+H) ≥ 0. (D) is the same with a+π/2 in place of θ_a (the case κ = 0 there). The last statements are the results of these proofs. ∎
As H_a = 1 on [0,a], −cos θ on [θ_a,π], and H'_a = 1 on [0,a], 0 on [a+π/2,π], we get
(1.2) E_m−1 = mc_m[∫_0^aω+γ−∫_{θ_a}^πcos θ ω dθ], E'_m = mc_m[∫_0^aω+γ'].

## 2. Where the maxima are
**Lemma 2.** Let m ≥ 7. (i) F_m' < 0 on [π/4,π/2]. So F_m attains its maximum in some a_m ∈ (0,π/4), and F_m'(a_m) = 0. (ii) Π_m'(π/6) < 0. So there is a'_m ∈ (0,π/6) with Π_m'(a'_m) = 0, and Π_m(a'_m) = E'_m by Lemma 1.
*Proof.* F_m'(0) = Π_m'(0) = c_m > 0, so only the signs have to be shown.
(i) Let Φ(a) = sin a∫_a^{θ_a}sin^{m−2}t dt/cos^m(a/2); F_m'(a) < 0 iff Φ(a) > 1.
*a ∈ [π/3,π/2].* Here sin a = 2 sin(a/2)cos(a/2) ≥ cos(a/2), so sin t ≥ cos(a/2) = sin θ_a on [a,θ_a], and Φ(a) ≥ sin a·½(π−a)/cos²(a/2) = (π−a)tan(a/2). This function is increasing on [π/3,π/2], because its derivative ½(π−a)/cos²(a/2)−tan(a/2) is ≥ ½·(π/2)·(4/3)−1 > 0. Its value at π/3 is 2π/(3√3) = 1.209 > 1.
*a = π/4.* Let p = m−2 ≥ 5 and J(p) = ∫_{π/4}^{5π/8}(sin t/cos(π/8))^pdt. Then Φ(π/4) = sin(π/4)J(p)/cos²(π/8), and we need J(p) > √2cos²(π/8) = (1+√2)/2 = 1.2072 (rounded up). Exact integration gives
J(5) = 0.85372…/0.67309… > 1.268, J(6) = 0.81360…/0.62185… > 1.308 > J(5)
(∫sin^5 = −cos t+(2/3)cos³t−(1/5)cos^5t, ∫sin^6 = (60t−45 sin 2t+9 sin 4t−sin 6t)/192; J(5) < 1.269). J is a convex function of p, so J(p) ≥ J(6) > J(5) for p ≥ 6. Hence Φ(π/4) > 1 for all m ≥ 7.
*a ∈ (π/4,π/3].* Suppose that Φ takes the value 1 in (π/4,π/3], for the first time at a. Then Φ'(a) ≤ 0. But at this point ∫_a^{θ_a}sin^{m−2} = cos^m(a/2)/sin a, sin a ≤ cos(a/2), and
(ln Φ)'(a) = cot a+(m/2)tan(a/2)+[½cos^{m−2}(a/2)−sin^{m−2}a]·sin a/cos^m(a/2) ≥ cot(π/3)+(7/2)tan(π/8)−1/cos(π/6) > 0.577+1.449−1.155 > 0,
a contradiction. So Φ > 1 on [π/4,π/3].
(ii) By (1.1) we need √3 < ∫_{π/6}^{2π/3}(sin t/sin(π/3))^{m−2}dt. On [π/3,2π/3] the integrand is ≥ 1 and nondecreasing in m. For m = 7 this part is 2(1/2−1/12+1/160)/(√3/2)^5 = 0.845833…/0.487139… > 1.736 > √3. ∎

**Lemma 3.** Let a ∈ (0,π/2) with F_m'(a) = 0, γ as in Lemma 1, 𝒦_m := mc_m(∫_0^aω+γ). Then 𝒦_m ≤ 1−P_m(t > θ_a) < 1.
*Proof.* Let s = sin(a/2), T = P_m(t > θ_a), P_2 = P_m(a < t < θ_a). By (1.2) 𝒦_m = E_m−1+m𝔼_m[cos²t; t > θ_a], and by the definition of F_m, E_m−1 = 𝔼_m[cos t; t < a]+P_2cos a−T. With z = −cos t and one integration by parts, m∫_s^1z²(1−z²)^{(m−3)/2}dz = s(1−s²)^{(m−1)/2}+∫_s^1(1−z²)^{(m−3)/2}dz. So m𝔼_m[cos²t; t > θ_a] = c_ms cos^{m−1}(a/2)+T. By F_m'(a) = 0, c_mcos^m(a/2) = P_2sin a, hence c_ms cos^{m−1}(a/2) = P_2sin a tan(a/2) = P_2(1−cos a). The sum is 𝒦_m = 𝔼_m[cos t; t < a]+P_2 ≤ P_m(t < a)+P_2 = 1−T. ∎

## 3. Bodies in a slab (the main step)
Let d ≥ 8, m = d−1 ≥ 7, a = a_m, a' = a'_m from Lemma 2, 𝒦_m from Lemma 3, γ_d = E|u_1| = 2c_d/(d−1) the mean width of a unit segment in R^d.

**Lemma 4.** Let K ⊂ R^d be a convex body, B(i,r) ⊂ K, v a unit vector and −α ≤ ⟨x−i,v⟩ ≤ β for x ∈ K; w = α+β. Let e ⊥ v be a unit vector.
(R) If K lies in a ball of radius 1, then ⟨s(K)−i,e⟩ ≤ E_{d−1}+½γ_dw𝒦_{d−1}−r.
(D) If diam K ≤ 1, then ⟨s(K)−i,e⟩ ≤ E'_{d−1}+½γ_dwE'_{d−1}−r.
*Proof.* *Step 1 (symmetry).* Let ϱ be the reflection in the hyperplane 𝖧 = {x: ⟨x−i,v⟩ = 0} and K_1 = ½(K+ϱK). Then ⟨s(K_1),e⟩ = ⟨s(K),e⟩, B(i,r) ⊂ K_1, |⟨x−i,v⟩| ≤ w/2 on K_1; in (R) K_1 lies in a ball of radius 1 with the centre in 𝖧, in (D) diam K_1 ≤ 1. So we assume ϱK = K and |⟨x−i,v⟩| ≤ w/2 on K. The point Y = i−re lies in K∩𝖧, and ⟨s−i,e⟩ = ⟨s−Y,e⟩−r.
*Step 2 (rotation).* (R) Let the centre of the ball be 0 ∈ 𝖧, so 𝖧 = v^⊥ and K ⊂ B(0,1). Let K_2 be the Minkowski mean of K over all orthogonal maps that fix e and v. It is symmetric about v^⊥, lies in B(0,1) and in the slab, and contains the mean −ye of Y, y = −⟨Y,e⟩ ∈ [−1,1]. Let K_3 = conv(K_2∪{−e}). As in [T34] (proof of Proposition A(R), Step 1; only h(u) ≥ −yu_1 is used) ⟨s(K_3),e⟩+1 ≥ ⟨s(K_2),e⟩+y = ⟨s−Y,e⟩. The body K_3 has the same symmetries and lies in B(0,1) and in the slab. (D) Let Y = 0 and K_3 = K_2 the same mean; 0 ∈ K_3, diam K_3 ≤ 1. So it remains to show
(3.1) 1+⟨s(K_3),e⟩ ≤ E_m+½γ_dw𝒦_m in (R), ⟨s(K_3),e⟩ ≤ E'_m+½γ_dwE'_m in (D).
*Step 3 (reduction to dimension m = d−1).* Write x = x'+x_vv, x' ∈ v^⊥ = R^m. For κ ≥ 0 and ν ∈ S^{m−1} let h_κ(ν) = h_{K_3}(ν+κv) = max_{x∈K_3}(⟨x',ν⟩+κ|x_v|) (by the symmetry the sign of x_v is free). *This is the support function of a convex body in R^m*, namely of M_κ = conv∪_{x∈K_3}B_m(x',κ|x_v|), which is invariant under the maps that fix e. So h_κ(ν) = H_κ(θ) with H_κ ∈ 𝓗, θ the angle between ν and e. Let u be uniform on S^{d−1}, u = |u'|ν+u_vv. Then ν is uniform on S^{m−1} and independent of (|u'|,|u_v|), and h_{K_3}(u) = |u'|h_κ(ν) with κ = |u_v|/|u'|. Hence
(3.2) ⟨s(K_3),e⟩ = dE h_{K_3}(u)⟨u,e⟩ = E[(d/m)|u'|²·⟨s(M_κ),e⟩], where E (d/m)|u'|² = 1.
*Step 4 (the bound for one κ).* Let δ = ½κw. As |x_v| ≤ w/2, and |x'| ≤ 1 on K_3 (in (D) because 0 ∈ K_3 and diam K_3 ≤ 1), H_κ ≤ 1+δ on [0,π].
(R) As −e ∈ K_3, H_κ(θ) ≥ −cos θ. Now ω ≥ 0 on [0,a], ω ≤ 0 on [θ_a,π], and Lemma 1(R) applies to H_κ. So
⟨s(M_κ),e⟩ = mc_m[∫_0^aH_κω+∫_a^{θ_a}H_κω+∫_{θ_a}^πH_κω] ≤ mc_m[(1+δ)∫_0^aω+γ(1+δ)−∫_{θ_a}^πcos θ ω dθ] = E_m−1+δ𝒦_m by (1.2).
(D) As 0 ∈ K_3, H_κ ≥ 0, so the integral over [a'+π/2,π] is ≤ 0, and by Lemma 1(D) ⟨s(M_κ),e⟩ ≤ mc_m(1+δ)[∫_0^{a'}ω+γ'] = (1+δ)E'_m.
*Step 5.* We insert this into (3.2). The mean of (d/m)|u'|²·½κw = ½w(d/m)|u'||u_v| is ½wγ_d, because E|u'||u_v| = c_d∫_{−1}^1|z|(1−z²)^{1/2}(1−z²)^{(d−3)/2}dz = 2c_d/d and (d/m)·2c_d/d = 2c_d/(d−1) = γ_d. This proves (3.1). ∎

(Compare Lemma 4 of [T34]: there the increase is w/(2π), here it is ≤ ½γ_dw ≤ w/(2πd)^{1/2}·(1+O(1/d)). The gain comes from the convexity of ν ↦ h_κ(ν) after the symmetrization in Step 1.)

## 4. The slab of Steinhagen
**Lemma 5.** Let K ⊂ R^d be a convex body and B(i,r) a ball of maximal radius in K. There are a unit vector v and α, β, τ ≥ 0 with −α ≤ ⟨x−i,v⟩ ≤ β on K, α+β = τr, max(α,β) = Br, where
τ ≤ S_d, B² ≤ B_d²; S_d² = 4d, B_d² = d+1 for odd d; S_d² = 4(d+1)²/(d+2), B_d² = d+3 for even d.
*Proof.* As in the proof of Lemma 3 of [T34] there are unit vectors u_1,…,u_n, 2 ≤ n ≤ d+1, and λ_j > 0, Σλ_j = 1, Σλ_ju_j = 0 with ⟨x−i,u_j⟩ ≤ r on K. For I ⊂ {1,…,n} let v_I = Σ_Iλ_ju_j, λ_I = Σ_Iλ_j; if v_I ≠ 0, then v = v_I/|v_I| satisfies the claim with τ = 1/|v_I|, β = λ_Iτr, α = (1−λ_I)τr, B = max(λ_I,1−λ_I)τ. It is also shown there that for a random set I with k elements the mean of |v_I|²−(λ_I−k/n)² is k(n−k)/(n²(n−1)).
*n even.* For k = n/2 some I has |v_I|² ≥ 1/(4(n−1))+y², y = |λ_I−½|. So τ² ≤ 4(n−1), and B² = (½+y)²τ² ≤ (½+y)²/(1/(4(n−1))+y²) ≤ (n−1)+1 = n by the Cauchy–Schwarz inequality ½·1+y·1 ≤ ((n−1)+1)^{1/2}(1/(4(n−1))+y²)^{1/2}.
*n odd, d odd* (so n ≤ d). For k = (n−1)/2 the mean of |v_I|²−(λ_I−½)² is (n+1)/(4n²)−1/(4n²) = 1/(4n). So some I has |v_I|² ≥ 1/(4n)+y², and as before τ² ≤ 4n, B² ≤ n+1.
*n odd, d even.* For k = (n−1)/2 some I has |v_I|² ≥ (n+1)/(4n²)+y², y = |λ_I−k/n|. So τ² ≤ 4n²/(n+1), and since max(λ_I,1−λ_I) ≤ ½+1/(2n)+y = (n+1)/(2n)+y, B² ≤ ((n+1)/(2n))²·4n²/(n+1)+1 = n+2.
If d is odd: n even gives τ² ≤ 4d, B² ≤ d+1; n odd gives τ² ≤ 4d, B² ≤ d+1. If d is even: n even (n ≤ d) gives τ² ≤ 4(d−1) ≤ S_d², B² ≤ d; n odd (n ≤ d+1) gives τ² ≤ S_d², since n²/(n+1) is increasing, and B² ≤ d+3. ∎

## 5. The differences E_d − E_{d−1}
**Lemma 6.** (i) c_{d−1}c_d = (d−2)/(2π), γ_d < (2/(π(d−½)))^{1/2} and 1−c_{d−1}/c_d < d/(2(d−1)²) for d ≥ 3. (ii) For d ≥ 8 with a = a_d, a' = a'_d from Lemma 2 (for m = d)
E_d−E_{d−1} ≤ 4 sin(a/2)tan(a/2)(1−c_{d−1}/c_d) < 0.63406·d/(2(d−1)²), E'_d−E'_{d−1} ≤ tan²a'·(1−c_{d−1}/c_d) < d/(6(d−1)²).
*Proof.* (i) c_m = Γ(m/2)/(√πΓ((m−1)/2)), so c_{d−1}c_d = Γ(d/2)/(πΓ(d/2−1)) = (d−2)/(2π). Let x = (d−1)/2. *Claim (Watson):* q(x) := Γ(x+1)²/(Γ(x+½)²(x+¼)) > 1 for x > 0. Indeed q(x+1)/q(x) = (x+1)²(x+¼)/((x+½)²(x+5/4)) < 1, because the two products are x³+(9/4)x²+(3/2)x+1/4 and x³+(9/4)x²+(3/2)x+5/16; and q(x+k) → 1 for k → ∞. Now c_d = Γ(x+½)/(√πΓ(x)) = xΓ(x+½)/(√πΓ(x+1)) < x/(π(x+¼))^{1/2}. So γ_d = c_d/x < (π(x+¼))^{−1/2}, and c_{d−1}/c_d = (d−2)/(2πc_d²) > (d−2)(x+¼)/(2x²) = (d−2)(d−½)/(d−1)² = 1−d/(2(d−1)²).
(ii) Let u be uniform on S^{d−1}, u_v a coordinate orthogonal to e, ρ = (1−u_v²)^{1/2}. Then z = ⟨u,e⟩ has the law of cos t in dimension d, and z' = z/ρ the law of cos t in dimension d−1, and z' is independent of ρ.
Let s = sin(a/2) and ψ(z) = z for z ≥ cos a, cos a for −s ≤ z < cos a, −1 for z < −s. This function is nondecreasing, and F_m(a) = 1+𝔼_m[ψ(cos t)]. As E_{d−1} ≥ F_{d−1}(a) and E_d = F_d(a), E_d−E_{d−1} ≤ E[ψ(z)−ψ(z')]. For z ≥ 0 we have z' ≥ z, the difference is ≤ 0. For z < 0 it is 1+cos a if z' < −s ≤ z, and 0 otherwise. The density c_{d−1}(1−y²)^{(d−4)/2} of z' is decreasing on [0,1], so
P(z' < −s ≤ z) = P(s < −z' ≤ s/ρ) ≤ c_{d−1}(1−s²)^{(d−4)/2}s·E(1/ρ−1) = s cos^{d−4}(a/2)(c_d−c_{d−1}),
since E1/ρ = c_d∫_{−1}^1(1−y²)^{(d−4)/2}dy = c_d/c_{d−1}. By F_d'(a) = 0, c_dcos^d(a/2) = sin a·P_d(a < t < θ_a) ≤ 2s cos(a/2), so c_dcos^{d−4}(a/2) ≤ 2s/cos³(a/2). With 1+cos a = 2cos²(a/2) we get E_d−E_{d−1} ≤ 2cos²(a/2)·2s²/cos³(a/2)·(1−c_{d−1}/c_d), the first claim. By Lemma 2 a < π/4, and 4 sin(π/8)tan(π/8) = 0.634051….
In the case (D) let s' = sin a' and ψ(z) = z for z ≥ cos a', cos a' for −s' ≤ z < cos a', 0 for z < −s'. As before E'_d−E'_{d−1} ≤ cos a'·P(s' < −z' ≤ s'/ρ) ≤ cos a'·s'cos^{d−4}a'·(c_d−c_{d−1}) (Π_{d−1}(a') ≤ E'_{d−1} because a' < π/6), and Π_d'(a') = 0 gives c_dcos^{d−1}a' ≤ sin a'. So the bound is sin²a'/cos²a'·(1−c_{d−1}/c_d), and tan²a' < 1/3. ∎

## 6. Two inequalities for the constants, d ≥ 8
Put g_d = ½γ_dS_d, T = P_{d−1}(t > θ_{a_{d−1}}), A = 1−g_d(1−T), A' = 1−g_dE'_{d−1}. **Claim.**
(6.1) (E_d−E_{d−1})(A²+B_d²) < 2A·E_{d−1}, (6.2) (E'_d−E'_{d−1})(A'²+B_d²) < 2A'·E'_{d−1}.
(All decimals below are checked in interval arithmetic by `n121_T5_blind_code/check_T5.py`, md5 ba204ea4b7a9a322d733cf3162f2fc3d, output check_T5.out; the values can also be found by hand.)

*Preparations.* By Lemma 6(i) g_d < (2/π)^{1/2}G_d^{1/2}, G_d = d/(d−½) for odd d, G_d = (d+1)²/((d+2)(d−½)) = 1+(½d+2)/(d²+(3/2)d−1) for even d. In each parity class G_d decreases for d ≥ 8. G_8 = 27/25, G_9 = 18/17, so g_d < 0.8292 for all d ≥ 8. Hence A, A' ∈ (0,1).
E_m is nondecreasing in m, because E_{d−1} ≤ sup|s−i|/R ≤ E_d by [T34], Section 5, and the quoted fact. So E_{d−1} ≥ E_7 ≥ F_7(π/4) > 1.4107 for d ≥ 8, and E_9 ≥ F_9(π/4) > 1.4730.
For 0 < A_0 ≤ A (< B_d) it is enough to prove (6.1) with A_0 in place of A, since y ↦ 2y/(y²+B_d²) increases on [0,B_d].

*Proof of (6.2).* Let x = E'_{d−1}. ½ ≤ x < 1, because Π_{d−1}(0) = ½. By concavity 2A'x = 2x(1−g_dx) ≥ min(1−g_d/2, 2(1−g_d)) > 2(1−0.8292) = 0.3416. By Lemma 6 and A' < 1 the left side is < d(B_d²+1)/(6(d−1)²), that is d(d+2)/(6(d−1)²) for odd and d(d+4)/(6(d−1)²) for even d. Both decrease in d; for d = 9 and d = 8 they are 0.2579 and 0.3266. ∎
*Proof of (6.1).* By Lemma 6 the left side is < 0.31703·d(B_d²+A_0²)/(d−1)². Let first A_0 = 1−(2/π)^{1/2}G_d^{1/2} ≤ A; A_0 increases with d in each parity class, and A_0 < 1−(2/π)^{1/2} < 0.2022. So the left side is at most 0.31703·d(B_d²+0.0409)/(d−1)², which decreases in d in each parity class.
– Odd d ≥ 9: left ≤ (value for d = 9) 0.4477, right ≥ 2A_0(9)·1.4107 > 0.5049.
– Even d ≥ 12: left ≤ (d = 12) 0.4730, right ≥ 2A_0(12)·1.4107 > 0.5149.
– d = 10: left ≤ 0.5105, right ≥ 2A_0(10)·1.4730 > 0.5243.
– d = 8: here we use T. By Lemma 2 a_7 < π/4, so θ_{a_7} < 5π/8 and T ≥ P_7(t > 5π/8) = (15/16)∫_{sin(π/8)}^1(1−y²)²dy > 0.1747. So A ≥ A_0 := 1−(2/π)^{1/2}(27/25)^{1/2}·0.8253 > 0.3156; left ≤ 0.5746, right ≥ 2A_0·1.4107 > 0.8904. ∎

## 7. Proof of T5 for d ≥ 8
Let K ⊂ R^d be a convex body, scaled so that R(K) = 1 (case R) or diam K = 1 (case D), and let B(i,r) be any ball of maximal radius in K. Write E, E_+, 𝐀 for E_{d−1}, E_d, A in the case R and for E'_{d−1}, E'_d, A' in the case D.
*Case 1: r > E_+−E.* Let s ≠ i, e = (s−i)/|s−i|. The point i−re lies in K, so |s−i|+r = |s−(i−re)| ≤ E_+ by the quoted fact, and |s−i| ≤ E_+−r < E.
*Case 2: r ≤ E_+−E.* Let v, α, β, τ, B be as in Lemma 5, w = α+β = τr ≤ S_dr, and let P be the orthogonal projection to v^⊥. By Lemma 4 and Lemma 3, for every unit vector e ⊥ v
⟨s−i,e⟩ ≤ E+½γ_dS_dr·𝒦−r, 𝒦 ≤ 1−T in the case R, 𝒦 = E'_{d−1} in the case D,
that is ⟨s−i,e⟩ ≤ E−𝐀r. Hence |P(s−i)| ≤ E−𝐀r. As s ∈ K, |⟨s−i,v⟩| ≤ max(α,β) = Br ≤ B_dr. So
|s−i|² ≤ (E−𝐀r)²+B_d²r² = E²−r[2𝐀E−r(𝐀²+B_d²)].
By (6.1), (6.2) and r ≤ E_+−E the bracket is positive, and r > 0. So |s−i| < E. ∎

*Best constants, not attained.* For every d ≥ 3 [T34], Section 5, gives convex bodies K_ε ⊂ R^d for which |s−i|/R → E_{d−1}, and others for which |s−i|/diam → E'_{d−1}, for every choice of the centre i. Together with the strict inequalities (d ≥ 8 above, 3 ≤ d ≤ 7 in [T34], Section 6) this proves T5: for all d ≥ 3 the suprema are exactly E_{d−1} and E'_{d−1}, and they are not attained. ∎

**Used without proof:** the fact quoted in the statement; the results of [T34] (Sections 2.1, 4, 5, and 6.1 for the contact normals); Carathéodory's theorem. The proof for d ≥ 8 needs no numerical search: only 20 comparisons of explicit numbers.
**Tests (not part of the proof):** `plan_check.py` (the inequalities (6.1), (6.2) and Lemma 6 with the true values of E_m, E'_m for d = 8,…,20, 25, 30, 40, 60, 100, 150: true with a wide margin), `test_lemma4.py` (Lemma 4(R) for thickened extremal bodies, d = 3, 5, 9, 17, w ≤ 0.8: consistent up to the sampling error 0.002; for small w the bound is close to the values found).
**Level:** 1 (no hint used).
