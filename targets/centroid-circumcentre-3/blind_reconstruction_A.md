Curated by Paata Ivanisvili

# Blind reconstruction (N121, third target): boundary centroid, Steiner point, incentre, circumcentre

22 December 2026. Started 10:10 PT. First version with Theorems 1, 2, 3: 10:50 PT; all proofs on file 11:05 PT. FINAL VERSION, 11:09 PT. Level 1.
**Read:** the rules, `blind_statements_A.md` of this folder (md5 410f471e235b7939943288f428500994), `centroid-circumcentre-2/blind_statements_A_part4.md` (md5 51e1014684b67e451377445e32ba3838), and my own report on part 3, `centroid-circumcentre-2/blind_reconstruction_A_part3.md` ([P3]). My report on part 4 in the same folder is [P4]. Nothing else in the two folders was listed or opened; the hints were not opened.

## 0. Verdicts

| Statement | Verdict | Where |
|---|---|---|
| Theorem 1 | **VALID**, complete proof | [P3], §§1–3 (it is Theorem 6 there, b(K) = c(∂K)) |
| Theorem 2 | **VALID**, complete proof | §1 |
| Theorem 3(a) | **VALID**, complete proof | §2 |
| Theorem 3(b) | **VALID**, complete proof (with more: the half-disc is the only case of equality) | [P4], §5 (d = 2) and §6 |
| Theorem 3(c) | **VALID**, complete proof | [P4], §5 |
| Proposition 4 (i), (ii), (iii) | **VALID**, complete proof; (iii) by hand for all d ≥ 5, no computer needed | §3 |

No correction of the statements is needed.

For bodies close to a segment, [P3], §3 has the family K_{η,ε} = {(s,y,z): 0 ≤ s ≤ 1, |y| ≤ ηs, |z| ≤ ε(2−s)} ⊂ ℝ×ℝ^{d−2}×ℝ. If first ε → 0 and then η → 0, all incentres tend to 0 and K_{η,ε} tends to the segment [0,e_1]. We quote this as (F).

## 1. Theorem 2

Both sides do not change under translations (s(K+z) = s(K)+z), so let x = 0 ∈ K; then h_K ≥ 0 and w̄(K) = 2∫h_Kdσ. Let e be a unit vector. We show
 (1) ⟨s(K),e⟩ = d∫h_K(u)⟨u,e⟩dσ(u) < (1/γ_d)∫h_Kdσ.
With e in the direction of s(K) this is the claim.

*Reduction.* Let k(θ), 0 ≤ θ ≤ π, be the mean of h_K over the unit vectors u with ⟨u,e⟩ = cos θ. It is the support function of the convex body K′ that is the mean of the images of K under the orthogonal maps that fix e. 0 ∈ K′, and K′ is invariant under these maps. With W(θ) = (1 − dγ_dcos θ)(sin θ)^{d−2}, (1) is the same as ∫_0^πk(θ)W(θ)dθ > 0.

*Monotonicity.* Let 0 ≤ θ < ψ < π/2, let ω ⊥ e be a unit vector, u = cos θ e + sin θ ω and v_± = cos ψ e ± sin ψ ω. Then u = α_+v_+ + α_−v_− with α_± = ½(cos θ/cos ψ ± sin θ/sin ψ) ≥ 0. As h_{K′} is sublinear and h_{K′}(v_+) = h_{K′}(v_−) = k(ψ), we get k(θ) ≤ (cos θ/cos ψ)k(ψ). So q(θ) = k(θ)/cos θ ≥ 0 is non-decreasing on [0,π/2).

*Conclusion.* On (π/2,π) W > 0 and k ≥ 0. On (0,π/2) the function W changes its sign once, from − to +, at θ_0 with cos θ_0 = 1/(dγ_d) (0 < 1/(dγ_d) < 1, because γ_d = 2∫⟨u,e⟩_+dσ > 2∫⟨u,e⟩_+²dσ = 1/d). Moreover ∫_0^{π/2}cos θ W(θ)dθ is a positive multiple of ∫⟨u,e⟩_+dσ − dγ_d∫⟨u,e⟩_+²dσ = γ_d/2 − dγ_d/(2d) = 0. Hence
 ∫_0^{π/2}kW dθ = ∫_0^{π/2}(q(θ)−q(θ_0))cos θ W(θ)dθ ≥ 0.
Equality in (1) would imply k = 0 on (π/2,π) and that q is constant on (0,π/2). Then K′ is a segment [0,te], and so is K. But K has interior points. ∎

*Optimality for incentres.* For the bodies (F) s(K) → e_1/2, i → 0 and w̄(K) → γ_d, so |s(K)−i|/w̄(K) → 1/(2γ_d). ∎

## 2. Theorem 3(a): d = 2, Steiner point and incentre

For almost every direction θ let x(θ) be the point of K with ⟨x(θ),θ⟩ = h_K(θ). Then s(K) is the mean of x(θ) over all directions. Let i = 0, v = e_1, a = h_K(v), b = h_K(−v), so a, b ≥ r. We show
 (2) s_1 < (a+b)/2.
If a ≤ b, then s_1 < a ≤ (a+b)/2. Let a > b. By the maximality of r, 0 is in the convex hull of the outer normals n of the common supporting lines of K and B(0,r); so there are either two opposite normals ±n, or three normals n_1,n_2,n_3 with 0 in the interior of their triangle. The points rn (rn_j) belong to K.

**Two normals.** K lies in the strip |⟨x,n⟩| ≤ r. If n = ±v, then a = r = b, which was excluded. So we may choose the unit vector m ⊥ n with m_1 < 0. For θ with ⟨θ,m⟩ > 0 the inequalities ⟨x(θ),θ⟩ ≥ ⟨±rn,θ⟩ give ⟨x(θ),m⟩⟨θ,m⟩ ≥ r|⟨n,θ⟩| − ⟨x(θ),n⟩⟨n,θ⟩ ≥ 0. So x(θ) = τn+τ′m with |τ| ≤ r, τ′ ≥ 0, and x_1(θ) ≤ r|n_1| < r ≤ b. This holds for half of all directions; for the others x_1(θ) ≤ a. So s_1 < (a+b)/2.

**Three normals.** K lies in the triangle T bounded by the lines ⟨x,n_j⟩ = r. Let V_3 be the vertex of T on the lines number 1 and 2, and let A_3 be the angle of T there; the arc of the directions between n_1 and n_2 has length π−A_3. *Claim:* for θ in this open arc, x(θ) lies in the triangle with the vertices rn_1, rn_2, V_3. Let θ = αn_1+βn_2 with α, β > 0, κ = ⟨n_1,n_2⟩, and δ_j = r − ⟨x(θ),n_j⟩ ≥ 0. From ⟨x(θ),θ⟩ ≥ ⟨rn_j,θ⟩, j = 1, 2, we get αδ_1+βδ_2 ≤ r(1−κ)min(α,β), and so δ_1+δ_2 ≤ r(1−κ). This says ⟨x(θ),n_1+n_2⟩ ≥ r(1+κ): x(θ) is not on the inner side of the line through rn_1 and rn_2. This is the claim.
At most one of the vertices V_j has a first coordinate > r. Indeed, between two vertices there is a point rn_j, and its first coordinate is at most r. All points rn_j have first coordinates ≤ r ≤ b. So x_1(θ) ≤ b for all directions, except those in at most one arc of length π−A_j < π, where x_1(θ) ≤ a. Hence s_1 ≤ qa+(1−q)b with q < ½, and this is < (a+b)/2 because a > b. ∎

(2) for v and −v is the first inequality of (a). With v in the direction of s(K)−i it gives |s(K)−i| < ½w_K(v) ≤ ½diam K ≤ R. *Optimality:* for the bodies (F), d = 2: s(K)−i → e_1/2, w_K(e_1) = 1, diam K → 1, R → ½. ∎

## 3. Proposition 4

Let o = 0, D = diam K, g = g(K).

**(i)** There are P_j ∈ K with |P_j| = R and 0 = Σλ_jP_j, λ_j > 0. So ⟨P_j,g⟩ ≤ 0 for some j, and
 D² ≥ |g−P_j|² = |g|²+R²−2⟨g,P_j⟩ ≥ |g|²+R² > 2|g|²,
because g is an interior point of K ⊂ B(0,R). ∎

**The bodies for (ii) and (iii).** Let n ≥ 1, d ≥ n+2, let D_n ⊂ ℝⁿ be the regular simplex with the vertices P_0,…,P_n, |P_j| = 1, ΣP_j = 0; then ⟨P_i,P_j⟩ = −1/n for i ≠ j, and so ⟨x′,z′⟩ ≥ −1/n for all x′,z′ ∈ D_n. Let
 L_n = {(t,x′) ∈ ℝ×D_n: t ≥ 0, t²+|x′|² ≤ 1}, K_ε = {(t,x′,y) ∈ ℝ×ℝⁿ×ℝ^{d−n−1}: (t,x′) ∈ L_n, |y| ≤ εt}.
These sets are convex. For (t,x′), (τ,z′) ∈ L_n the square of the distance is at most 2−2tτ−2⟨x′,z′⟩ ≤ 2+2/n, and |P_i−P_j|² = 2+2/n. So diam L_n = (2+2/n)^{1/2}. The circumcentre of L_n is 0, since L_n lies in the unit ball and contains the points (0,P_j). For ε → 0 the diameter and the circumcentre of K_ε tend to those of L_n. The centroid of K_ε is (G,0,0) with
 G = G_{d,n} = ∫_{L_n}t^{d−n}dt dx′ / ∫_{L_n}t^{d−n−1}dt dx′,
for every ε. Hence
 (3.1) Δ_d ≥ G_{d,n}·(2+2/n)^{−1/2} for d ≥ n+2.

**(ii)** Fix n and let d → ∞. Then G_{d,n} tends to the maximum of t on L_n, which is 1. So liminf Δ_d ≥ (2+2/n)^{−1/2} for every n, that is liminf Δ_d ≥ 1/√2. By (i) Δ_d ≤ 1/√2. ∎

**(iii)** Let n = 2 and d ≥ 5. Integrate over t first: with I_p = ∫_{D_2}(1−|x′|²)^pdx′
 G_{d,2} = ((d−2)/(d−1))·I_{(d−1)/2}/I_{(d−2)/2}.
By Hölder's inequality log I_p is convex in p. So I_{p+1/2}/I_p is non-decreasing in p, and for p = (d−2)/2 ≥ 3/2
 I_{p+1/2}/I_p ≥ I_2/I_{3/2} ≥ (I_2/I_1)^{1/2}.
For x′ = Σα_jP_j with barycentric coordinates α_j we have 1−|x′|² = 3e, e = α_0α_1+α_0α_2+α_1α_2. For the uniform distribution on the triangle the mean of e is 3·(1/12) = 1/4, and the mean of e² is 3·(1/90)+6·(1/180) = 1/15. So I_1 = ¾|D_2|, I_2 = (9/15)|D_2| and I_2/I_1 = 4/5. By (3.1), with (2+2/n)^{1/2} = √3,
 (3.2) Δ_d ≥ ½γ*_d, γ*_d := (4/√15)·(d−2)/(d−1).
It remains to show c_d < γ*_d.
*d ≥ 9.* (d−2)(d+1)/((d−1)d) = 1−2/(d(d−1)) ≥ 35/36 and 4/√15 > 1.032, so γ*_d > 1.032·(35/36)·d/(d+1) > d/(d+1) > c_d.
*d = 5, 6, 7, 8.* Let F_d(γ) = ∫_h^1(t−γ)t^{d−2}(1−t²)^{1/2}dt − h^d/((d−1)d(d+1)), h = (d+1)γ/d. F_d is continuous and positive for small γ > 0, and c_d is its only zero in (0,d/(d+1)). So it is enough that γ*_d < d/(d+1) and F_d(γ*_d) < 0. For h ≤ t ≤ 1 we have 0 ≤ t−γ ≤ 1−γ and t^{d−2} ≤ t. So the integral is at most (1−γ)(1−h²)^{3/2}/3.

| d | γ*_d | d/(d+1) | h² | (1−γ)(1−h²)^{3/2}/3 | h^d/((d−1)d(d+1)) |
|---|---|---|---|---|---|
| 5 | 0.7746 | 0.8333 | 0.8640 | < 0.0038 | > 0.0057 |
| 6 | 0.8262 | 0.8571 | 0.9292 | < 0.0011 | > 0.0038 |
| 7 | 0.8607 | 0.8750 | 0.9675 | < 0.0003 | > 0.0026 |
| 8 | 0.8853 | 0.8889 | 0.9918 | < 0.0001 | > 0.0019 |

So F_d(γ*_d) < 0, c_d < γ*_d and Δ_d ≥ ½γ*_d > ½c_d. ∎

*Remark.* For d = 4 this family gives only 0.3423, less than c_4/2 = 0.3448.

## 4. Checks and literature

*Numerical tests* (not used in any proof, except for the simple decimals in the table of §3; the code is not in the repository).
- Theorem 2, x a vertex: for 4000 random polygons (exact formulas) all quotients of the two sides were below 1; for 400 random polytopes in dimension 3 the largest was 0.998, with a sampling error of about 0.003.
- Theorem 3(a): the largest quotient of the two sides for 4000 random polygons was 0.98. Theorem 3(b), (c): see [P4], §7.
- Proposition 4: numerical integration gives c_3 = 0.59708, c_5 = 0.74812, as in the statement, and G_{d,2}/√3 = 0.3895, 0.4193, 0.4401, 0.4555 for d = 5, 6, 7, 8, against c_d/2 = 0.3741, 0.3942, 0.4089, 0.4201.

*Literature.* See [P3], §5 and [P4], §8 (searches after the proofs were on file). In the plane the maximum of |g(K)−o|/diam K is known (Eggleston 1969, about 0.214). For d ≥ 3 I found nothing on Δ_d. Inequalities between the Steiner point and the incentre, the circumcentre or an arbitrary point of K were not found. As far as I can tell Theorems 1, 2, 3 and Proposition 4 are new; the proofs are short and use standard tools.
