Curated by Paata Ivanisvili

# Blind reconstruction (N121, third target): boundary centroid, Steiner point, incentre, circumcentre

22 December 2026. Started 10:10 PT. FIRST VERSION. Level 1.
**Read:** the rules, `blind_statements_A.md` of this folder (md5 410f471e235b7939943288f428500994), `centroid-circumcentre-2/blind_statements_A_part4.md` (md5 51e1014684b67e451377445e32ba3838), and my own report on part 3, `centroid-circumcentre-2/blind_reconstruction_A_part3.md` ([P3]). My report on part 4 in the same folder is [P4]. Nothing else in the two folders was listed or opened; the hints were not opened.

## 0. Verdicts

| Statement | Verdict | Where |
|---|---|---|
| Theorem 1 | **VALID**, complete proof | [P3], §§1–3 (it is Theorem 6 there, b(K) = c(∂K)) |
| Theorem 2 | **VALID**, complete proof | §1 |
| Theorem 3(a) | **VALID**, complete proof | §2 |
| Theorem 3(b) | **VALID**, complete proof | [P4], §§3, 4 |
| Theorem 3(c) | **VALID**, complete proof | [P4], §3 |
| Proposition 4 | NOT RECONSTRUCTED so far | – |

For bodies close to a segment, [P3], §3 has the family K_{η,ε} = {(s,y,z): 0 ≤ s ≤ 1, |y| ≤ ηs, |z| ≤ ε(2−s)} ⊂ ℝ×ℝ^{d−2}×ℝ. If first ε → 0 and then η → 0, all incentres tend to 0 and K_{η,ε} tends to the segment [0,e_1]. We quote this as (F).

## 1. Theorem 2

Both sides do not change under translations (s(K+z) = s(K)+z), so let x = 0 ∈ K; then h_K ≥ 0 and w̄(K) = 2∫h_Kdσ. Let e be a unit vector. We show
 (1) ⟨s(K),e⟩ = d∫h_K(u)⟨u,e⟩dσ(u) < (1/γ_d)∫h_Kdσ.
With e in the direction of s(K) this is the claim.

*Reduction.* Let k(θ), 0 ≤ θ ≤ π, be the mean of h_K over the unit vectors u with ⟨u,e⟩ = cos θ. It is the support function of the convex body K′ that is the mean of the images of K under the rotations that fix e. 0 ∈ K′, and K′ is invariant under these rotations. With W(θ) = (1 − dγ_dcos θ)(sin θ)^{d−2}, (1) is the same as ∫_0^πk(θ)W(θ)dθ > 0.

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
