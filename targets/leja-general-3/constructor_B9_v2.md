Curated by Paata Ivanisvili

# N162, part B9, version 2: a continuum with a τ_0-Leja sequence whose Lebesgue constants are not of polynomial growth

Constructor B, 30 December 2026. Version 2 of `constructor_B9.md`, prepared by the integrator: the five small remarks of the hostile audit are carried out (list in Section 9).
**STATUS.** Hostile audit (`audit_hostile_B9.md`): Theorems 1 and 2 VALID, no fatal gap. Blind reconstruction (`blind_reconstruction_B9.md`): both theorems PROVED at level 1, with τ_0 = e^{−6} and with another construction of the polynomial w and another rule. Numerical test of the mechanism of Section 5: `code_B/rule_circle.py`; tests of the auditor: `code_audit_B9/`.

## 0. Statements

K ⊂ ℂ compact and infinite, 0 < τ ≤ 1. A (finite or infinite) sequence x_0, x_1, … ∈ K is a *τ-Leja sequence* of K if |w_t(x_t)| ≥ τ‖w_t‖_K for all t ≥ 1 (for which x_t is defined), w_t(z) := ∏_{l<t}(z−x_l), ‖·‖_K the maximum on K. Λ_n is the Lebesgue constant of x_0, …, x_{n−1} on K. A *continuum* is a compact connected set with more than one point.

> **Theorem 1.** There is an absolute constant τ_0 ∈ (0,1) such that for every A ≥ 1 there are a closed Jordan domain K with analytic boundary, a number n ≥ A and a finite τ_0-Leja sequence x_0, …, x_n of K with
>  min_{0≤k<n}|w_n′(x_k)| ≤ n^{−A}‖w_n‖_K.
>
> **Theorem 2.** There are a continuum K ⊂ ℂ and *one* infinite τ_0-Leja sequence of K (τ_0 as in Theorem 1) such that for every A > 0 there are infinitely many n with
>  min_{0≤k<n}|w_n′(x_k)| ≤ n^{−A}‖w_n‖_K, and hence Λ_n ≥ τ_0n^A/diam K.

So a bound |w_n′(x_k)| ≥ c·n^{−C}‖w_n‖_K, c, C depending only on K and τ, is false for connected compact sets K, if τ is a small absolute constant. (The upper bound Λ_n ≤ exp(C(log n)²(log log n)^7) is true for all continua and all τ-Leja sequences; constructor_B8.md.) The theorems say nothing about τ = 1, and they do not give a *quasidisc* with a sequence of more than polynomial growth: the sets in Theorem 1 depend on A, and their geometry (a labyrinth with corridors of relative width ≈ 1/A) becomes worse for A → ∞. See Section 7.

**Relation to other work.** The mechanism (a wave that runs outward through layers of sites, a corridor which makes the harmonic measure of the centre large, a polynomial w = Q−(prescribed function) for the first N nodes) and the lemmas of Section 1 are those of constructor A2 (`constructor_A2_up.md`, for a totally disconnected set and τ = 1). New here: the set is connected; the landscape is given by an explicit analytic function; the nodes are chosen by a rule with a margin τ_0; the unvisited nodes are controlled by an identity for a sum of Green functions; a contact lemma and a weak Harnack inequality replace the estimates in the discs around the clusters.

**Conventions.** B(z,r) is an open disc. c_a, C_a > 0 are absolute constants. W is planar Brownian motion, P_z, E_z for the start z.

## 1. Layers with a corridor (from A2, with proofs) [PROVED]

**Lemma 1.** Let R ⊂ ℂ be finite, not empty, d_c > 0 (c ∈ R), |c−c′| ≥ max(d_c,d_{c′}) for c ≠ c′. Let v(z) := ∏_{c∈R}(z−c), a := min_{c∈R}d_c|v′(c)|. Then |v(z)| ≥ a/12 for all z outside the discs B_c := B(c,d_c/4).
*Proof.* V := log|v|. The discs B_c are disjoint. Let V_0 := min V on ⋃∂B_c, attained at z_1 ∈ ∂B_{c_1}, d := d_{c_1}. V is harmonic outside R and → +∞ at ∞, so V ≥ V_0 outside ⋃B_c. For c ≠ c_1 the disc B_c does not meet B(c_1,3d/4), because |z−c| > max(d,d_c)−3d/4 ≥ d_c/4 there. So H := V−log|z−c_1|−V_0+log(3d/4), harmonic in B(c_1,3d/4), is ≥ 0 in B(c_1,3d/4)∖B_{c_1}, hence in B(c_1,3d/4). H(z_1) = log3, H(c_1) = log|v′(c_1)|+log(3d/4)−V_0 ≥ log(3a/4)−V_0. As |z_1−c_1| is one third of the radius, H(c_1) ≤ 2H(z_1) = 2log3. So V_0 ≥ log(a/12). ∎

**Lemma 2.** Let in addition R ⊂ {|z| = 1} and d_c ≤ d for all c. If |ω| = 1 and d ≤ t ≤ 1, then |v((1+t)ω)| ≥ (a/12)(t/d)^{c_3} with an absolute constant c_3 ∈ (0,1).
*Proof.* U := log|v|−log(a/12) is ≥ 0 outside the discs B_c, in particular for |z| ≥ 1+d/4. For c, c′ ∈ R, η > 0: |(1+η)c−c′|² = η²+(1+η)|c−c′|² ≥ |c−c′|²; so |v((1+η)c)| ≥ η|v′(c)| ≥ aη/d, U((1+η)c) ≥ log(η/d). Let c ∈ R be closest to ω, D := |ω−c|, z′ := (1+t)ω. If D ≤ 2t, z′ and (1+t)c can be joined by a bounded number of discs of radius t/4 in {|z| > 1+t/4}, and Harnack gives U(z′) ≥ c_a log(t/d). If D > 2t, U is harmonic and ≥ 0 in B(ω,3D/4), since |z−c′| ≥ D/4 > d/2 ≥ d_{c′}/4 there for all c′ ∈ R. So U(z′) ≥ c_aU((1+D/2)ω) ≥ c_a²U((1+D)c) ≥ c_a²log(D/d), the second inequality by a bounded chain in {|z| > 1+D/8}. ∎

**The sites of a layer.** Let p be even, 0 < α < 1, b := cos(α/2) ≥ 3/4, ϑ_r := π(r+½)/p, and let t_r ∈ (α,2π−α) be given by cos(t_r/2) = b·cosϑ_r (0 ≤ r < p). Λ := {e^{it_r}}, P(z) := ∏_r(z−e^{it_r}), d_r := sinϑ_r/(p·sin(t_r/2)).

**Lemma 3.** (a) |P(e^{it})| = 2b^p|T_p(cos(t/2)/b)|, T_p the Chebyshev polynomial. (b) d_r|P′(e^{it_r})| = b^{p−1}. (c) c_a/p² ≤ d_r ≤ 1/p and |e^{it_r}−e^{it_l}| ≥ max(d_r,d_l) for r ≠ l.
*Proof.* (a) t_{p−1−r} = 2π−t_r. With x = cos(t/2), x_r = cos(t_r/2) we have 4|sin((t−t_r)/2)sin((t+t_r)/2)| = 4|x²−x_r²|, so |P(e^{it})| = ∏_{r<p/2}4|x²−x_r²| = 2^p∏_{r<p}|x−b·cosϑ_r| = 2^pb^p2^{1−p}|T_p(x/b)|. (b) Differentiate (a) at t = t_r and use |T_p′(cosϑ_r)| = p/sinϑ_r: |P′(e^{it_r})| = 2b^p(p/sinϑ_r)sin(t_r/2)/(2b). (c) sin²(t_r/2) = 1−b²cos²ϑ_r ≥ sin²ϑ_r gives d_r ≤ 1/p; and d_r ≥ sin(π/2p)/p. Let G(ϑ) := b·sinϑ/(1−b²cos²ϑ)^{1/2}, the derivative of t/2 with respect to ϑ; d_r = G(ϑ_r)/(bp). G is symmetric about π/2 and increasing on (0,π/2), and G/sin is decreasing there; so G ≥ ⅓max(G(ϑ_r),G(ϑ_{r+1})) on [ϑ_r,ϑ_{r+1}], because sinϑ_1/sinϑ_0 ≤ 3 is the largest quotient of neighbours. For r < l put Δ := (t_l−t_r)/2 ∈ (0,π); |e^{it_r}−e^{it_l}| = 2sinΔ ≥ (4/π)min(Δ,π−Δ). [ϑ_r,ϑ_l] contains a step which begins at ϑ_r and a step which ends at ϑ_l, so Δ ≥ (π/3p)max(G(ϑ_r),G(ϑ_l)) and (4/π)Δ ≥ (4b/3)max(d_r,d_l) ≥ max(d_r,d_l). Finally t_r/2 ≥ min(ϑ_r,π/2) ≥ π/(2p) and π−t_l/2 ≥ π/(2p), so (4/π)(π−Δ) ≥ 4/p. ∎

**Lemma 4 (gain of a layer).** There is an absolute constant P_0 ≥ 24 such that for p ≥ P_0, pα² ≤ 4, S ⊊ Λ, R := Λ∖S, u_S(z) := ∏_{c∈S}(z−c), v_S := P/u_S:
 (1.1) max_{c∈R}|u_S(c)|·|v_S(z)| ≥ e^{10} for |z| ≥ 1+P_0/p; (1.2) 2^{−p−1} ≤ max_{c∈R}|u_S(c)| ≤ 2^p.
*Proof.* Let a := min_{c∈R}d_c|v_S′(c)|, attained at c_1. By Lemma 3(b) |u_S(c_1)| = |P′(c_1)|/|v_S′(c_1)| = b^{p−1}/a. Here b^{p−1} ≥ (1−α²/8)^p ≥ 1−pα²/8 ≥ ½ and a ≤ 2^p/p, which gives (1.2) (the upper bound is trivial). |z−c| increases with |z| ≥ 1 for a fixed argument, so we may assume |z| = 1+P_0/p ≤ 2; Lemma 2 with d = 1/p gives |v_S(z)| ≥ (a/12)P_0^{c_3}. So the product in (1.1) is ≥ P_0^{c_3}/24 ≥ e^{10} for a suitable P_0. ∎

## 2. Skeleton, states, landscape [PROVED]

**Parameters.** p ≥ p_0 is even, α := 2p^{−1/2}, X := 1+P_0/p ≤ 2, q_0 := p·logX ∈ [P_0/2,P_0]; M is a large integer (M → ∞ at the end). r_λ := X^{λ−M}, Λ_λ := r_λΛ (0 ≤ λ < M; the "sites of layer λ"), P_λ(z) := ∏_{c∈Λ_λ}(1−z/c).

**Skeleton.** 𝒪 is either empty or an analytic Jordan arc in {Re z ≤ −3} which contains −3, not as an end point. A_λ := {r_λe^{it}: α ≤ t ≤ 2π−α},
 K_0 := 𝒪 ∪ [−3,0] ∪ A_0 ∪ … ∪ A_{M−1}.
K_0 is a tree of analytic arcs, ℂ∖K_0 is connected, K_0 does not meet the rays {|arg z| < α, z ≠ 0}, the sites lie in the interior of the arcs A_λ and not on [−3,0] (p is even), and different sites c, c′ satisfy |c−c′| ≥ c(p)max(|c|,|c′|). Put
 ϱ(z) := max(|z|,r_0), λ(z) := min(M, log(ϱ(z)/r_0)/logX) ("index" of z; all points with |z| ≥ 1 have the index M), V := {z: dist(z,K_0) < ρ_0ϱ(z)}.
**Constants.** C(p), c(p) > 0 depend only on p and 𝒪. The small numbers s, s_1, ρ_0 (Lemma 6) and s_2 (Section 5) will be chosen as functions of p and 𝒪; C, c > 0 may depend on p, 𝒪, s, s_1, ρ_0, s_2, but never on M or on the state.

**States.** A state is a pair (λ,S), 0 ≤ λ < M, S ⊊ Λ_λ. 𝒱 := Λ_0∪…∪Λ_{λ−1}∪S (sites with a second node). Put u_S(z) := ∏_{c∈S}(1−z/c), Π(z) := Σ_{c∈𝒱}log|1−z/c|,
 y = y(λ,S) := −2λ−max_{c∈Λ_λ∖S}log|u_S(c)|, β_c := −2λ+Σ_{λ′<λ}log|P_{λ′}(c)| for c ∈ Λ_λ,
k = k(z) := λ(z)−λ, k^± its positive and negative parts, f(k) := (q_0/2)(k²+k) for k ≥ 0. By (1.2) |y+2λ| ≤ p+1.

**The function Ψ.** L(z) := log(1−z/r_0)/logX (principal branch in ℂ∖[r_0,∞)), Ψ(z) := C_2+Re[(q_0/2)(L²+L)−2L], where C_2 = C_2(p,𝒪) is a large constant.

**Lemma 5.** Let ρ_0 ≤ c(p), z ∈ V, 0 < e < 1, and let C_e depend on p, 𝒪, e.
 (2.1) |∇(Ψ−Π)(z)| ≤ C_e(1+k^+)/ϱ(z), if |z−c| ≥ eϱ(z) for all c ∈ 𝒱. The same is true with Π without the term of one site c ∈ 𝒱, if the condition holds for the other sites.
 (2.2) Ψ−Π−y ≥ 12+|k| and Ψ−Π−y ≥ C_2−C(p)+f(k^+)−C(p)k^+.
 (2.3) Ψ−Π−y ≤ C_2+f(k^+)+2k^−+C_e(1+k^+), if |z−c| ≥ eϱ(z) for all c ∈ 𝒱.
*Proof.* Let μ := log(ϱ(z)/r_0)/logX, so 0 ≤ μ ≤ λ(z)+C(p), and μ = λ(z) for |z| ≤ 1; it suffices to prove the estimates with μ−λ instead of k (up to changing C(p)). *One layer:* put x := μ−λ″. From |P_{λ″}(z)| ≤ (1+|z|/r_{λ″})^p we get log|P_{λ″}(z)| ≤ q_0x^++C(p)X^{−|x|}, and from |1−z/c| ≥ |1−|z|/r_{λ″}| for |x| ≥ 1 and |z−c| ≥ eϱ(z) for |x| < 1 we get log|P_{λ″}(z)| ≥ q_0x^+−C_eX^{−|x|}, if |z−c| ≥ eϱ(z) on Λ_{λ″}. Further Σ_{0≤λ″<λ}(μ−λ″)^+ equals (μ²+μ)/2+O(1) for μ ≤ λ, and λμ−λ(λ−1)/2 = (μ²+μ)/2−((μ−λ)²+(μ−λ))/2 for μ ≥ λ. The factor u_S: log|u_S(z)| ≤ C(p)(1+k^+), and |log|u_S(z)|| ≤ C_e(1+k^+) if |z−c| ≥ eϱ(z) for c ∈ S. *Ψ:* V stays away from [r_0,∞): |1−z/r_0| ≥ c(p)ϱ(z)/r_0 in V; so |L(z)−μ| ≤ C(p), |Re L(z)−μ| ≤ C(p)X^{−μ}, and Ψ = C_2+(q_0/2)(μ²+μ)−2μ+O(C(p)). Together: Ψ−Π−y is, up to O(C(p)(1+k^+)) from above under the condition in (2.3), and always from below, equal to C_2+2k^−+f(k^+). For the first claim in (2.2) the loss must be specified: for k ≥ 0 the factor u_S costs at most log(1+X^k)^{|S|} ≤ q_0k+C(p), and all other errors are C(p); so Ψ−Π−y ≥ C_2−C(p)+(q_0/2)(k²−k)−2k ≥ C_2−C(p)−3+k for k ≥ 1, because q_0/2 ≥ 6 and 6(k²−k)−3k+3 = 3(2k−1)(k−1) ≥ 0; for 0 ≤ k ≤ 1 the terms with k are bounded; for k < 0 the difference is ≥ C_2−C(p)+2|k|. Now C_2 is chosen. (2.1): ∂log|P_{λ″}| corresponds to Σ_{c∈Λ_{λ″}}1/(z−c), which is p/z+O(C_eX^{−|x|}/ϱ(z)) for x > 0 and O(C_eX^{−|x|}/ϱ(z)) for x ≤ 0; Ψ corresponds to (q_0L+q_0/2−2)L′, L′ = 1/((z−r_0)logX), and this is pμ/z+O(C(p)/ϱ(z)) [for |z| ≤ 2r_0 both are O(C(p)/r_0)]. The difference is p(μ−#{λ″ < λ: λ″ < μ})/z+O(C_e/ϱ(z)) = O(C_e(1+k^+)/ϱ(z)). ∎

**Wells.** D_c := Ψ(c)−β_c. As β_c = y(λ,∅)+Π_{(λ,∅)}(c) for c ∈ Λ_λ, (2.2) and (2.3) give 12 ≤ D_c ≤ D_max = D_max(p,𝒪). For s ∈ (0,½) and a site c let
 Y_c(z) := 4s²cz/(s²(z+c)²−4(z−c)²), χ_c := Re Y_c, H := C_2+(q_0/2)(L²+L)−2L−Σ_cD_cY_c (sum over all sites), B := Re H = Ψ−Σ_cD_cχ_c.
Y_c(c) = 1; on the circle |z| = |c| Y_c is real, equal to s²/(s²+(4−s²)sin²(θ/2)), θ = arg(z/c). So B has a well of depth D_c and of width ≈ s|c| at each site.

**Lemma 6 (landscape).** One can choose s, s_1, ρ_0 (functions of p and 𝒪) such that H is analytic in V and the following holds for M ≥ M_0, every state (λ,S) and arbitrary points c′ ∈ B(c,M^{−7}|c|), c ∈ 𝒱. Let ℓ(z) := B(z)−Σ_{c∈𝒱}log|1−z/c′|. The discs B(c,4s_1|c|) are disjoint. |H| ≤ CM² and |H′| ≤ CM/ϱ(z) in V. For z ∈ V, k = k(z):
 (a) if c ∈ Λ_λ∖S, then |ℓ(c)−y−max_{Λ_λ∖S}log|u_S|+log|u_S(c)|| ≤ 1/5, and ℓ ≥ ℓ(c)−1 in V∩B(c,s_1|c|);
 (b) ℓ(z) ≥ y+5, if z lies outside the discs B(c,s_1|c|), c ∈ Λ_λ∖S;
 (c) ℓ(z) ≥ y+f(k^+)−C(1+k^+);
 (d) ℓ(z) ≤ y+f(k^+)+2k^−+C(1+k^+)+Σ_{c∈𝒱}log^+(s_1|c|/|z−c′|);
 (e) |∇ℓ(z)| ≤ C(1+k^+)/ϱ(z), if |z−c| ≥ s_1|c| for all c ∈ 𝒱.
*Proof.* *Estimates for Y_c.* For z = ce^η, η = ξ+iθ, Y_c = s²/(s²−(4−s²)sinh²(η/2)), −sinh²(η/2) = (1−coshξ·cosθ−i·sinhξ·sinθ)/2. Let |ξ| ≤ 2ρ_0 ≤ s/10, |θ| ≤ 1, a_0 := s²+(4−s²)sin²(θ/2) ≥ s²+0.8θ². The denominator differs from a_0 by at most 2(ξ²+1.1|ξθ|) ≤ (4|ξ|/s)a_0; so |Y_c−s²/a_0| ≤ 8|ξ|/s ≤ 16ρ_0/s. If |z−c| ≥ s_1|c| and s_1 ≥ 4s, then s|z+c| ≤ s(2|c|+|z−c|) ≤ |z−c|, the denominator is ≥ 3|z−c|² and |Y_c(z)| ≤ (4/3)s²|c||z|/|z−c|². Summation over all c with |z−c| ≥ s_1|c|: at most two layers have |z|/X < r_λ < X|z|, and in each of them at most one site has |z−c| < c(p)|c|; for the sites of the other layers |z−c| ≥ c(p)max(|z|,|c|). Hence
 (2.4) Σ_{c:|z−c|≥s_1|c|}D_c|Y_c(z)| ≤ 2D_max(8/3)(s/s_1)²+C(p)s² ≤ 1/10
with s_1 := 11D_max^{1/2}s, if s ≤ c(p).
*Choice of the constants.* s is so small that (2.4) holds, that the discs B(c,4s_1|c|) are disjoint and have distances ≥ c(p)|c| from all sites ≠ c and from K_0∖A_λ (c ∈ Λ_λ), that C_*s_1 ≤ 1/40 with the constant C_* of (2.1) for a certain e = c(p) (points of V∩B(c,s_1|c|) are joined with c by paths in V of length ≤ 2s_1|c|), and that log(1/(2s_1)) ≥ C_{**}(p) (see (b) below). Then ρ_0 ≤ s/(320D_max), so that −1/20 ≤ D_cχ_c ≤ D_c+1/20 in V∩B(c,s_1|c|) (here |ξ| ≤ 2ρ_0). *Analyticity:* L is analytic in V. The poles of Y_c are c(2±s)/(2∓s); they lie near c, where V is the tube |ξ| ≤ 2ρ_0 < s, so they are not in V. The bounds for H and H′ follow from |L| ≤ CM, |L′| ≤ C/ϱ, (2.4) and Cauchy's estimate for Y_c (decrease ρ_0 slightly).
*Passing from c′ to c.* If |z−c| ≥ s_1|c|, then |log|1−z/c′|−log|1−z/c|| ≤ CM^{−7}; there are ≤ pM sites. If |z−c| < s_1|c|, then log(|c|/|z−c′|) ≥ log(1/(2s_1)). So we can prove (a)–(e) for ℓ_0 := B−Π, with a reserve M^{−5} and with the last remark for the visited wells.
(a) ℓ_0(c) = β_c−Π(c)+O(1/10) by (2.4), and β_c−Π(c) = −2λ−log|u_S(c)|. In V∩B(c,s_1|c|), (2.1) gives ℓ_0(z) ≥ (Ψ−Π)(c)−2C_*s_1−D_c−1/20−1/10 ≥ ℓ_0(c)−1/2.
(b) *z in no disc B(c,s_1|c|):* ℓ_0(z) ≥ (Ψ−Π)(z)−1/10 ≥ y+11 by (2.2). *z ∈ B(c,s_1|c|), c ∈ Λ_{λ′}, j := λ′−λ ≥ 1:* as in (a), ℓ_0(z) ≥ β_c−Π(c)−2C_*(1+j)s_1−3/20, and by (1.1), used in the layer λ for S and in the layers between for S = ∅,
 β_c−Π(c)−y = −2j+log|(P_λ/u_S)(c)|+max_{Λ_λ∖S}log|u_S|+Σ_{λ<λ″<λ′}log|P_{λ″}(c)| ≥ −2j+10j = 8j;
so ℓ_0(z) ≥ y+7. *z ∈ B(c,s_1|c|), c ∈ 𝒱∩Λ_{λ′}, j := λ−λ′ ≥ 0:* let Π^{(c)} be Π without the term of c. As before ℓ_0(z) ≥ β_c−Π^{(c)}(c)+log(1/(2s_1))−1/4, and β_c−Π^{(c)}(c)−y ≥ 2j−C(p), because the sites of the layers ≥ λ′ contribute at most p·log2+Σ_{i≥1}p·log(1+X^{−i})+p·log2 to Π^{(c)}(c)−Σ_{λ″<λ′}log|P_{λ″}(c)|, and max_{Λ_λ∖S}log|u_S| ≥ −p−1. With C_{**}(p) := C(p)+8 we get ℓ_0(z) ≥ y+7.
(c), (d), (e) follow from (2.2), (2.3), (2.1) and (2.4), because at most one site has |z−c| < s_1|c|, and there −1/20 ≤ D_cχ_c ≤ D_max+1/20, |∇χ_c| ≤ C/ϱ; for z ∈ B(c,s_1|c|), c ∈ 𝒱, use (2.3) for Π^{(c)} [same proof] and log(|c|/|z−c′|) = log(1/s_1)+log(s_1|c|/|z−c′|). ∎

## 3. The polynomial w and the set K [PROVED]

g_0 is the Green function of ℂ∖K_0 with pole ∞, φ the conformal map of ℂ̂∖K_0 onto {|ξ| > 1} with φ(∞) = ∞, g_0 = log|φ|, ψ := φ^{−1}. R_out := 4+2max_{K_0}|z| (a number C(p)). For 0 < e < 1 let 𝓕_e := {z: |z| ≤ R_out, dist(z,K_0) ≥ eϱ(z)} (the "free" points).

**Lemma 7 (geometry).** There is e_0 = e_0(p,𝒪) such that:
 (a) If z ∉ K_0, |z| ≤ R_out, d := dist(z,K_0) < e_0ϱ(z), there is z^* ∈ 𝓕_{e_0} with |z^*−z| ≤ C_ae_0ϱ(z) such that h(z^*) ≤ C_a(e_0ϱ(z)/d)^8h(z) and h(z) ≤ C_a(e_0ϱ(z)/d)^8h(z^*) for every positive harmonic function h in {ζ ∈ B(z,C_ae_0ϱ(z)): dist(ζ,K_0) > d/2}.
 (b) For 0 < e ≤ e_0 two points z, z′ ∈ 𝓕_e with λ(z) ≤ λ(z′) can be joined by a chain of at most C_e(1+λ(z′)−λ(z)) discs B(ζ,cϱ(ζ)e), whose doubles lie in {|ζ| ≤ 2R_out, dist(ζ,K_0) ≥ c_eϱ(ζ)}, and in {r_0X^{λ(z)−1/4} < |ζ| < r_0X^{λ(z′)+1/4}} if 1/4 ≤ λ(z), λ(z′) ≤ M−1/4 (without the lower bound for |ζ|, if λ(z) < 1/4; without the upper bound, if λ(z′) > M−1/4).
 (c) γ_0 := inf{g_0(z): dist(z,K_0) ≥ ρ_0ϱ(z)/16} ≥ exp(−C_aP_0M/√p−C), and g_0(z) ≥ cγ_0(dist(z,K_0)/ϱ(z))^8 for |z| ≤ R_out.
*Proof.* (a) On the scale ≤ e_0ϱ(z), K_0 is up to a small relative perturbation a straight line, a ray, four rays from one point with right angles (at −r_λ, where [−3,0] crosses A_λ), or three rays with the angles π/2, π/2, π (at −3, if 𝒪 is not empty). In a sector of the opening π/2 the distance grows along the bisector with the speed sin(π/4) = 0.707. In each component of the complement there is a direction in which the distance from K_0 grows with speed ≥ 0.7. A step of length d_j/10 from a point z_j at the distance d_j, in the disc B(z_j,d_j/2), changes h by a factor in [2/3,3/2] and multiplies the distance by ≥ 1.065; as log(3/2)/log1.065 < 8, a sequence of such steps up to the distance e_0ϱ(z) proves (a).
 (b) The sets 𝓕_e∩{r_0X^{j/4} ≤ |z| ≤ r_0X^{(j+1)/4}}, 1 ≤ j < 4M−1, are, up to dilations, only four different compact sets [the picture is periodic in log|z| with the period logX]; the parts |z| ≤ r_0X^{1/4} and |z| ≥ X^{−1/4} are two more. In each of them, and in the unions of two neighbours, points of 𝓕_e can be joined in the complement of K_0: every ring {r_λ < |z| < r_{λ+1}} minus [−3,0] is connected, neighbouring rings are connected through the corridor |arg z| < α, and ℂ∖K_0 is connected in the outer part.
 (c) The point x = R_out satisfies g_0(x) ≥ c(p) [K_0 ⊂ {|z| ≤ 1}∪[−3,0]∪𝒪]. For x ∈ [r_0/2,R_out] the disc B(x,x·sinα) does not meet K_0; so a chain of ≤ C_a(M·logX+C(p))/α ≤ C_aP_0M/√p+C(p) steps leads from R_out to any such x, and (b) with (λ(z′)−λ(z) ≤ 1) leads from there to the other points. The second claim follows from (a), (b). ∎

**The numbers.** N := ⌈M^{80}/γ_0⌉, m := M³. By Lemma 7(c), log N ≤ C_aP_0M/√p+C+81·log M. We assume p ≥ p_0 (absolute), so that log N ≤ M/16 for M ≥ M_0. By Lemma 7(c)
 (3.1) Ng_0(z) ≤ 2m implies dist(z,K_0) ≤ M^{−8}ϱ(z), i.e. z ∈ 𝒯 := {z: dist(z,K_0) ≤ M^{−8}ϱ(z)}.

**The polynomial Q.** Q(z) := e^{−m}cap(K_0)^{−N}∏_{l=1}^N(z−ψ(Re^{2πil/N})), R := e^{m/(2N)}. Then
 (3.2) Q = e^{−m}φ^N(1+ε_1), |ε_1| ≤ e^{−m/5}, if Ng_0(z) ≥ 3m/4; |Q(z)| ≤ 2e^{−m/4}, if Ng_0(z) ≤ 3m/4.
*Proof.* log[(ψ(ξ)−ψ(ζ))/(cap(K_0)(ξ−ζ))] = −Σ_{j,k≥1}γ_{jk}ξ^{−j}ζ^{−k} with |Σγ_{jk}x_jy_k|² ≤ Σ|x_j|²/j·Σ|y_k|²/k (Grunsky). Sum over ζ = Re^{2πil/N}: only k = iN remain, y_{iN} = NR^{−iN}, x_j = ξ^{−j}. So the sum of the logarithms is at most [log(1/(1−|ξ|^{−2}))·N·log(1/(1−e^{−m}))]^{1/2} ≤ (4N·log N·e^{−m})^{1/2} ≤ e^{−m/4} for |ξ| ≥ e^{3m/(4N)}, since log N ≤ M. And ∏_l(ξ−Re^{2πil/N}) = ξ^N−R^N, |R^N/ξ^N| ≤ e^{−m/4}. The second claim is the maximum principle. ∎

**The polynomial w.** U_0 := {g_0 < 2γ_0/5}, Γ_1 := {g_0 = γ_0/2}, Γ_2 := {g_0 = γ_0/4}; by the definition of γ_0 these sets lie in V, where H is analytic. On Γ_1∪Γ_2 we have |Q| ≥ ½exp(M^{80}/4−m) and |e^{−H}| ≤ e^{CM²}. By Koebe's theorem the length of Γ_i is ≤ C/γ_0, and dist(Γ_1,Γ_2), dist(U_0,Γ_1), dist({g_0 > 3γ_0/10},Γ_2) ≥ cγ_0². Put
 J(z) := (1/2πi)∮_{Γ_i}e^{−H(ξ)}(Q(ξ)−Q(z))/(Q(ξ)(ξ−z))dξ, 𝒦_i(z) := (1/2πi)∮_{Γ_i}e^{−H(ξ)}dξ/(Q(ξ)(ξ−z)), w := Q−J.
J is a polynomial of degree ≤ N−1 and does not depend on i. Inside Γ_i J = e^{−H}−Q𝒦_i, outside J = −Q𝒦_i. Using i = 1 in U_0 and i = 2 in {g_0 > 3γ_0/10} we get, with a function 𝒦 (= 𝒦_1 or 𝒦_2), |𝒦| ≤ e^{−M^{30}},
 (3.3) w = e^{−H}(q−1), q := (1+𝒦)Qe^H in U_0; w = (1+𝒦)Q in {g_0 > 3γ_0/10}.

**Lemma 8 (the set K).** Let M ≥ M_0. (a) There is a set 𝒞 ⊂ 𝒯 (the "collar") on which log q is defined modulo 2πi, and 𝓏 := log q maps 𝒞 conformally onto {|Re 𝓏| ≤ m/5} modulo 2πiN. (b) K := {z ∈ U_0: |q(z)| ≤ 1} and K^− := {z ∈ U_0: |q(z)| ≤ ½} are closed Jordan domains with the analytic boundaries {Re 𝓏 = 0}, {Re 𝓏 = −log2}, and K_0 ⊂ K^− ⊂ K ⊂ 𝒯. (c) w has exactly the N zeros x_{(l)} := {𝓏 = 2πil}, 0 ≤ l < N; they are simple and lie on ∂K. (d) |w| = e^{−B}|q−1| in U_0. (e) δ_l := |dz/d𝓏|(x_{(l)}) satisfies N^{−2} ≤ δ_l ≤ M^{−8}ϱ(x_{(l)}). (f) For every site c there is a point c′ ∈ ∂K with q(c′) = −1 and |c′−c| ≤ M^{−7}|c|.
*Proof.* (a) Let Z := N·log φ(z), so z = ψ(e^{Z/N}), 3m/4 < Re Z < 2m. By (3.1) these points z lie in 𝒯. Z′ ↦ z is univalent in |Z′−Z| < Re Z and omits K_0; hence |dz/dZ| ≤ 4dist(z,K_0)/Re Z ≤ 8M^{−8}ϱ(z)/m, and |dH/dZ| ≤ CM·M^{−8}. By (3.2), log q = Z−m+H+ε_2 with an analytic ε_2, |ε_2| ≤ 2e^{−m/5}. So 𝓏(Z) = Z−m+O(M²), 𝓏(Z+2πiN) = 𝓏(Z)+2πiN and |d𝓏/dZ−1| ≤ M^{−6} for 3m/4+1 < Re Z < 2m−1. Hence 𝓏 is univalent there, and its image contains |Re 𝓏| ≤ m/5.
 (b) For Ng_0 ≤ 3m/4+1 we have |q| ≤ e^{−m/5}, for Ng_0 ≥ 2m−1 in U_0 |q| ≥ e^{m/2}. So K∖{Ng_0 ≤ 3m/4+1} is the part Re 𝓏 ≤ 0 of the collar region; the same for K^−. (c), (d): (3.3); w ≠ 0 outside U_0, q = 1 only for 𝓏 ∈ 2πiℤ, deg w = N.
 (e) The upper bound: |dz/d𝓏| ≤ 2|dz/dZ|. The lower bound: |ψ′(ξ)| ≥ cap(K_0)(1−|ξ|^{−2}), cap(K_0) ≥ 3/4 and |ξ| ≥ e^{3m/(4N)} give |dz/dZ| = |ξψ′(ξ)|/N ≥ m/(2N²).
 (f) K ⊂ 𝒯 has empty intersection with the points of B(c,3M^{−8}|c|) whose distance from K_0 is larger than M^{−8}ϱ, and c ∈ K; so there is a point of ∂K in this disc; from there one reaches a point with q = −1 on ∂K, if 𝓏 is changed by at most π; since |dz/d𝓏| ≤ 2M^{−8}ϱ, we get (f). ∎

**The unvisited zeros.** For σ ⊂ {0,…,N−1} let 𝔤^−(z,x) be the Green function of ℂ̂∖K^− and S_σ(z) := Σ_{l∈σ}𝔤^−(z,x_{(l)}). D_l(r) := {|𝓏−2πil| < r} (r ≤ 3) are neighbourhoods of the zeros; they lie in 𝒯, D_l(3)∩D_{l′}(3) = ∅ for l ≠ l′, and D_l(½)∩K^− = ∅.

**Lemma 9.** S_σ(z) ≤ log(1+1/|q(z)−1|)+2 for z ∈ U_0∖K^−, and S_σ(z) ≤ 2 for z ∉ U_0. In particular S_σ ≤ C_a outside ⋃_{l∈σ}D_l(½).
*Proof.* The function S := log|Q/w| is harmonic in ℂ̂∖(K^−∪{x_{(l)}}) [the zeros of Q satisfy Ng_0 = m/2, so they lie in K^−; S(∞) = 0 because deg J < N], with the singularities log(1/|z−x_{(l)}|) at the zeros. On ∂K^− we have |Q/w| = |q|/(|1+𝒦||q−1|) ∈ [1/4,2]. So Σ_l𝔤^−(z,x_{(l)}) is S minus the bounded harmonic function with the same values on ∂K^−, which is ≥ −log4: Σ_l𝔤^−(z,x_{(l)}) ≤ S(z)+log4. By (3.3) S ≤ log|q/(q−1)|+e^{−M} ≤ log(1+1/|q−1|)+e^{−M} in U_0 and |S| ≤ e^{−M} outside U_0. For the last claim: for l ∉ σ and z ∈ D_l(½) use the maximum principle for S_σ, harmonic in D_l(½). ∎

## 4. Two lemmas on Brownian motion and subharmonic functions [PROVED]

T is the hitting time of K^− by W. Recall that c′ ∈ ∂K are the points of Lemma 8(f).

**Lemma 10.** (a) P_z(λ(W_T) ≥ λ(z)+j) ≤ Ce^{−cj} and P_z(λ(W_T) ≤ λ(z)−j) ≤ Ce^{−cj} for all z ∈ ℂ, j ≥ 0. (b) If |z−c| ≥ s_1|c| for all sites c of a set 𝒱 of sites, then Σ_{c∈𝒱}E_z[log^+(s_1|c|/|W_T−c′|)] ≤ C.
*Proof.* (a) From a point of the circle |ζ| = r_μX^{1/2} W hits K_0 ⊂ K^− before the circles |ζ| = r_{μ±1}X^{1/2} with a probability ≥ c, and by scaling c does not depend on μ. (b) K^− is connected, has diameter ≥ 1, and in the coordinate 𝓏 the distance of c′ from K^− is log2; so K^− meets all circles |ζ−c′| = r with C_aδ′ ≤ r ≤ |c|, δ′ := |dz/d𝓏|(c′), and it has distance ≥ c_aδ′ from c′. By Beurling's projection theorem P_ζ(|W_T−c′| ≤ e|c|) ≤ Ce^{1/2} for all e ∈ (0,1) and |ζ−c| ≥ s_1|c|. So each term of the sum is ≤ C. Let D := B(c,2s_1|c|), D′ := B(c,4s_1|c|). If z ∉ D, then a term is ≤ C·P_z(W hits D before T) ≤ C²P_z(W_T ∈ D′), since from ∂D W hits K_0 in D′ with probability ≥ c before it leaves D′. The discs D′ are disjoint; so the sum over the c with z ∉ D is ≤ C, and at most one c is left. ∎

**Lemma 11 (weak Harnack inequality).** There is e_1 = e_1(p,𝒪) with the following property. Let z_1 ∈ K_0, r = eϱ(z_1), M^{−1} ≤ e ≤ e_1, and let B(z_1,8r) contain no junction and no end point of K_0. Let h be subharmonic in B(z_1,4r), h ≤ e^{M²}, and let h be harmonic and ≥ 0 in B(z_1,4r)∖𝒯. Let z_± be the two points on the normal of K_0 in z_1 with |z_±−z_1| = r. Then
 r^{−2}∫_{B(z_1,r)}h^+dA ≤ C_a(h(z_+)+h(z_−))+e^{−M}.
*Proof.* In B(z_1,4r) K_0 is C²-close to a diameter, and 𝒯 is a tube of width ≤ d_1 := 3M^{−8}ϱ(z_1) around it. (i) On each side of the tube there is a Jordan domain G^± ⊂ B(z_1,4r)∖𝒯, up to dilation and small C²-perturbations one fixed rounded rectangle, which contains all points of B(z_1,2r)∖𝒯 of this side. Its Poisson kernel satisfies P_{G^±}(z_±,ξ) ≥ c_a/r and ∫_{G^±}P_{G^±}(z,ξ)dA(z) ≤ C_ar. The Poisson representation of the positive harmonic function h gives ∫_{G^±}h dA ≤ C_ar²h(z_±). (ii) Let ρ′ := r/M², I(r′) := ∫_{𝒯∩B(z_1,r′)}h^+dA. For ζ ∈ 𝒯∩B(z_1,r′), r′ ≤ 2r−ρ′, h^+(ζ) ≤ (πρ′²)^{−1}∫_{B(ζ,ρ′)}h^+dA. Integrate over ζ; as |𝒯∩B(z,ρ′)| ≤ C_ad_1ρ′ for every z, we get by (i)
 I(r′) ≤ C_a(d_1/ρ′)∫_{B(z_1,r′+ρ′)}h^+dA ≤ M^{−4}(C_ar²(h(z_+)+h(z_−))+I(r′+ρ′)).
After M²−1 steps, I(r) ≤ C_ar²(h(z_+)+h(z_−))+M^{−4(M²−1)}·16πr²e^{M²}. ∎

> **Dated correction, 30 December 2026 (range of Lemma 11).** The lemma is stated and proved only for M^{−1} ≤ e ≤ e_1, for the tube 𝒯 of the relative width M^{−8} and for functions h ≤ e^{M²} [the proof needs C_aM²d_1/r ≤ M^{−4}, and this holds for e ≥ M^{−1}]. In this text it is used only with e = c(p), in Steps 3 and 4 of Section 5. So all uses are inside the range, and no statement and no other proof of this text changes. The lemma must not be quoted for smaller scales e, for instance for e = N^{−c}; this was done in a later text of the constructor, and the hostile auditor of that text found it. If the number of the unvisited zeros in such a small disc is needed, it can be estimated with the maximum principle in the domain {Ng_0 < (1+c_a)m} and Jensen's formula in place of Lemma 11. (`constructor_B10_v2.md`, Lemma 4, uses a variant of the lemma with other numbers; this was checked in the audit of that text.)

## 5. The process [PROVED]

**The rule.** Let τ ∈ (0,e^{−5}] and M ≥ M_0(p,𝒪,τ). We choose points x_0, x_1, … of K one after the other, as follows. Suppose that x_0, …, x_{t−1} are chosen; let σ be the set of the l for which the zero x_{(l)} := {𝓏 = 2πil} of w has not yet been chosen ("unvisited").
 *First visit:* if there is an l ∈ σ with |w_t(x_{(l)})| ≥ τ‖w_t‖_K, then x_t := x_{(l)} for one such l (any choice is allowed).
 *Second visit:* otherwise x_t := c′ for a site c which Proposition 12 specifies.
At every time the state (λ,S) describes the sites c whose points c′ have been chosen (all sites of 𝒱(λ,S)); it begins with (0,∅).

> **Proposition 12.** Let a second visit be due at the time t, while the state is (λ,S). Then there is a site c ∈ Λ_λ∖S with |w_t(c′)| ≥ e^{−2}‖w_t‖_K; we take x_t := c′ for such a c. So the state after the time t is (λ,S∪{c}), or (λ+1,∅) if S∪{c} = Λ_λ. Moreover all zeros x_{(l)} with λ(x_{(l)}) ≤ λ+7/4 have been visited before t, and if λ = M−1, then all zeros have been visited.

So x_0, x_1, … (up to the second visit number pM) is a τ-Leja sequence of K, and all its points lie on ∂K. The rest of this section is the proof of Proposition 12, by induction on the number of second visits.

**Notation.** ℓ is the function of Lemma 6 for the state (λ,S) and the points c′. Let
 u(z) := Σ_{l∈σ}log(1/|z−x_{(l)}|), F := −log|w|−Σ_{c∈𝒱}log|1−z/c′|. Then −log|w_t| = F−u+const.
y_t := min_K(F−u), v := u+y_t. v is superharmonic in ℂ and harmonic outside {x_{(l)}: l ∈ σ}; v = y_t, if σ = ∅. By Lemma 8(d), F = ℓ−log|q−1| in U_0. Let z_0 ∈ K be a point with |w_t(z_0)| = ‖w_t‖_K. We have ½ ≤ |q−1| on K^−, |q−1| ≤ 2 on K, hence
 (5.1) v ≤ ℓ+log2 on K^−; v ≤ F on K and v(z_0) = F(z_0) ≥ ℓ(z_0)−log2;
and, as no first visit is possible, and log|q−1| = log|𝓏−2πil|+o(1) at x_{(l)},
 (5.2) lim_{z→x_{(l)}}(ℓ−v−log|𝓏−2πil|)(z) = log(‖w_t‖_K/|w_t(x_{(l)})|) ≥ log(1/τ) ≥ 5 for l ∈ σ.
By the induction hypothesis (applied to the preceding second visit, which took place in the layer λ or λ−1)
 (5.3) if (λ,S) ≠ (0,∅), then λ(x_{(l)}) > λ+3/4 for all l ∈ σ; so v is harmonic in {|z| < r_λX^{3/4}}.
𝒢 := ℂ∖⋃_{l∈σ}D_l(½). Recall k(z) = λ(z)−λ.

**Step 1 (growth).** v(z) ≤ y+f(k(z)^+)+C(1+k(z)^+) for z ∈ 𝒢, and for z ∈ D_l(½) the same with the additional term log(1+1/|q(z)−1|) on the right.
*Proof.* First let k(z) ≥ ¼ or (λ,S) = (0,∅); then |z−c| ≥ s_1|c| for all c ∈ 𝒱. For z ∈ K^− use (5.1) and Lemma 6(d). For z ∉ K^− and x ∉ K^−, log(1/|z−x|) = E_zlog(1/|W_T−x|)+𝔤^−(z,x)−𝔤^−(z,∞), hence v(z) ≤ E_zv(W_T)+S_σ(z). Here S_σ(z) is estimated by Lemma 9, and by (5.1), Lemma 6(d) and Lemma 10
 E_zv(W_T) ≤ y+E_z[f(k(W_T)^+)+2k(W_T)^−+C(1+k(W_T)^+)]+C ≤ y+f(k(z)^+)+C(1+k(z)^+),
because f(k+j) ≤ f(k)+C(1+k)(1+j)² for k, j ≥ 0 and the tails of λ(W_T)−λ(z) are exponential. If k(z) < ¼ and (λ,S) ≠ (0,∅), use (5.3) and the maximum principle in {|z| < r_λX^{1/4}}. ∎

**Step 2 (contact at a free point).** Let k := k(z_0) ≥ ½ or (λ,S) = (0,∅). Then there is a point z_b with
 (5.4) |z_b−z_0| ≤ s_2ϱ(z_0), dist(z_b,K_0) ≥ cϱ(z_0)/log(2+k), v(z_b) ≥ ℓ(z_b)−3.
Here s_2 is chosen so small that B(z_0,8s_2ϱ(z_0)) contains no visited site, that in this disc K_0 is up to a small perturbation a line, a ray, or three or four rays from one point, and that all z in it with dist(z,K_0) ≤ s_2ϱ(z_0) lie in V.
*Proof.* Let ϱ_0 := ϱ(z_0), L_0 := C_5log(2+k), d := s_2ϱ_0/L_0, U := {z ∈ B(z_0,s_2ϱ_0): dist(z,K_0) < d}, U′ := U∪⋃{D_l(3): l ∈ σ, D_l(3)∩U ≠ ∅}. The sets D_l(3) are pairwise disjoint and lie in 𝒯; so for l ∈ σ either D_l(3) ⊂ U′ or D_l(3)∩U′ = ∅, and ∂U′ consists of ∂_1 := {z ∈ ∂U′: dist(z,K_0) = d} and of a set ∂_2 of points with |z−z_0| ≥ s_2ϱ_0/2. ∂U′ ⊂ 𝒢. Let ψ(z) := P_z(W leaves U′ through ∂_2). From every point of U′ W leaves {dist(·,K_0) < d} with probability ≥ c_a before it covers a distance 10d; so ψ ≤ e^{−c_aL_0} in B(z_0,d). By Step 1 and Lemma 6(c), v ≤ ℓ+C_6(1+k) on ∂_2. Put C_7 := C_6(1+k)+3 and f_1 := ℓ+C_7ψ, harmonic in U′; choose C_5 such that C_7ψ ≤ 1 in B(z_0,d).
Suppose that v < ℓ−3 on ∂_1. Then f_1−v ≥ 3 on ∂U′. *Claim:* f_1−v ≥ 3 in U′∖⋃_{l∈σ}D_l(1). Let V_0 be the minimum of f_1−v on the curves ∂D_l(1), l ∈ σ, D_l(3) ⊂ U′. If V_0 ≥ 3 (or if there are no such l), the claim is the minimum principle. Let V_0 < 3 be attained at z_1 ∈ ∂D_l(1). By the minimum principle f_1−v ≥ V_0 in U′∖⋃D_{l′}(1). So G := f_1−v−log|𝓏−2πil|−V_0+log3, harmonic in D_l(3), is ≥ 0 in D_l(3)∖D_l(1), hence in D_l(3). G(z_1) = log3, and G(x_{(l)}) ≥ log(1/τ)−V_0+log3 by (5.2). In the coordinate 𝓏, D_l(3) is a disc and z_1 has one third of the radius, so G(x_{(l)}) ≤ 2G(z_1); i.e. V_0 ≥ log(1/τ)−log3 ≥ 5−log3 > 3, a contradiction. This proves the claim.
If z_0 ∉ ⋃_{l∈σ}D_l(1), we get ℓ(z_0)−v(z_0) ≥ 3−1 > log2, in contradiction to (5.1). If z_0 ∈ D_l(1), l ∈ σ, then D_l(1) ⊂ B(z_0,d), and F−v = ℓ−v−log|q−1| is harmonic in D_l(3) and ≥ 2−log(e−1) > 0 on ∂D_l(1) (|e^ζ−1| ≤ e−1 for |ζ| ≤ 1), hence positive in D_l(1), in contradiction to F(z_0) = v(z_0). So there is z_b ∈ ∂_1 with v(z_b) ≥ ℓ(z_b)−3. ∎

If k(z_0) < ½ and (λ,S) ≠ (0,∅), we put z_b := z_0; v is harmonic in {|z| < r_λX^{3/4}} ∋ z_0, and v(z_b) ≥ ℓ(z_b)−log2 by (5.1). In all cases Lemma 6(c) gives
 (5.5) v(z_b) ≥ y+f(k(z_b)^+)−C(1+k(z_b)^+), |k(z_b)−k(z_0)| ≤ 1/8;
 (5.6) v(z) ≥ −N² for |z| ≤ R_out,
the latter because v(z) = v(z_b)+Σ_{l∈σ}log(|z_b−x_{(l)}|/|z−x_{(l)}|), v(z_b) ≥ −CM and |z_b−x_{(l)}| ≥ cr_0/log M ≥ N^{−2} for l ∈ σ, by (5.4) or (5.3) (r_0 ≥ M^8N^{−2} by Lemma 8(e) for a zero next to 0).

**Step 3 (the contact is not far outside).** There is k_0 = k_0(p,𝒪) with k(z_0) ≤ k_0.
*Proof.* Let k := k(z_0) ≥ 3. By Step 1 there is C_8 such that v ≤ H := y+f(k)+C_8(1+k) at all points of 𝒢 with the index ≤ λ(z_0)+2. h := H−v is subharmonic, and ≥ 0 at these points. By (5.5)
 (5.7) h(z_b) ≤ C(1+k).
*Lower bound for a mean.* A(r) := (2π)^{−1}∫_0^{2π}v(re^{iθ})dθ is nonincreasing in r. By Step 1 the mean of v over the ring {r_λX^{1/4} < |z| < r_λX^{3/4}} with respect to dA is ≤ y+C [the integral of log(1+1/|q−1|) over D_l(½) is ≤ C_aδ_l² ≤ C_a|D_l(½)|]. So A(r) ≤ y+C for r ≥ r_λX^{3/4}. Let μ := min(⌊λ(z_0)⌋,M−1) ≥ λ+2 and 𝓡′ := {r_μX^{3/8} < |z| < r_μX^{5/8}}. The mean of h over 𝓡′ is ≥ H−y−C ≥ f(k)−C(1+k).
*Upper bound for this mean.* 𝓡′ meets K_0 only in a segment of [−3,0], and all points of 𝓡′ have indices in [λ(z_0)−1,λ(z_0)+1]. For a suitable e = c(p) we cover 𝓡′ by points of 𝓕_e and by a bounded number of discs B(z_1,2eϱ(z_1)), z_1 ∈ [−3,0], as in Lemma 11 (h ≤ e^{M²} by (5.6)). So the mean is ≤ C·sup h+e^{−M}, the supremum over the points of 𝓕_e in a neighbourhood of 𝓡′, and by Lemma 7(b) this is ≤ C·h(z^*)+e^{−M}, where z^* belongs to z_b as in Lemma 7(a). By (5.4) and Lemma 7(a), h(z^*) ≤ C(log(2+k))^8h(z_b) [h is harmonic and ≥ 0 where dist(·,K_0) > M^{−8}ϱ]. With (5.7):
 f(k)−C(1+k) ≤ C(1+k)(log(2+k))^8+e^{−M}, f(k) = (q_0/2)(k²+k).
So k is bounded. ∎

**Step 4 (exhaustion).** For every integer k_1 ≥ k_0+3 there is M_1 = M_1(p,𝒪,k_1) such that for M ≥ M_1 all zeros x_{(l)} with λ(x_{(l)}) ≤ min(λ+k_1,M) have been visited before t.
*Proof.* Suppose that l ∈ σ and x := x_{(l)}, λ(x) ≤ min(λ+k_1,M). Constants C_1′, c_1′ > 0 may depend on k_1. By Step 1, v ≤ H := y+C_1′ at the points of 𝒢 with index ≤ λ+k_1+2; h := H−v ≥ 0 there. By (5.3), x is far from the visited sites or 𝒱 = ∅; so ℓ(x) ≤ y+C_1′ (Lemma 6(d)), and (5.2) gives, as log|𝓏−2πil| = log(|z−x|/δ_l)+o(1),
 lim_{z→x}(v(z)+log|z−x|) ≤ ℓ(x)+log δ_l ≤ y+C_1′+log δ_l.
v+log|·−x| is superharmonic; so the mean of v over |z−x| = r is ≤ y+C_1′+log(δ_l/r), and the mean of h over a ring {R < |z−x| < 2R}, R := e′ϱ(x), is ≥ log(R/δ_l)−C_1′ ≥ 7·log M−C_1′ (Lemma 8(e)). Here e′ is one of two fixed numbers e″, e″/100, chosen such that {R/2 < |z−x| < 4R} contains no junction and no end point of K_0 (for small e″ = c(p) at most one such point lies in B(x,4e″ϱ(x))). As in Step 3 the ring is covered by free points and discs of Lemma 11; so there is a free point z″ ∈ 𝓕_e near x with h(z″) ≥ c·log M−C_1′.
Now we compare h(z″) with h(z_b). Let first k(z_0) ≥ ½ or (λ,S) = (0,∅). The indices of x and z_b differ by at most C(k_1) (Step 3 and (5.3)), so Lemma 7 gives h(z_b) ≥ c_1′h(z″) [the chains stay in the region of the indices ≤ λ+k_1+2, where h ≥ 0 is harmonic outside 𝒯]. If k(z_0) < ½ and (λ,S) ≠ (0,∅), take a free point z‴ with |z‴| = r_λX^{1/2}: h(z‴) ≥ c_1′h(z″) by Lemma 7(b), and h(z_0) ≥ c·h(z‴) by Harnack's inequality in {|z| < r_λX^{5/8}}. In this disc h is harmonic by (5.3), and h ≥ 0, because the disc meets no D_l(½), l ∈ σ (their diameters are ≤ M^{−7}ϱ, and by (5.3) the zeros x_{(l)}, l ∈ σ, have |x_{(l)}| > r_λX^{3/4}). In both cases h(z_b) ≥ c_1′log M−C_1′, while h(z_b) = H−v(z_b) ≤ C_1′ by (5.5). For large M this is impossible. ∎

**Step 5 (the place of z_0).** We first show that, for a suitable k_1 = k_1(p,𝒪), which is now fixed, and M ≥ M_1,
 (5.8) |v(z)−v(z′)| ≤ 1/10 for all z, z′ with indices ≤ λ+k_0+1.
If λ+k_1 ≥ M, then σ = ∅ by Step 4, and v is constant. Let λ+k_1 < M. By Step 4 v is harmonic in {|z| < r″}, r″ := r_{λ+k_1}. The disc {|z| < X^{−1/8}r″} meets no D_l(½), l ∈ σ; so by Step 1 h := H−v ≥ 0 in this smaller disc with H := y+C(1+k_1)², C independent of k_1. By (5.5) h(z_b) ≤ C(1+k_1)², and |z_b| ≤ r_{λ+k_0+1} ≤ r″/2. By Harnack h ≤ C(1+k_1)² in {|z| ≤ r″/2}, so |∇v| ≤ C(1+k_1)²/r″ in {|z| ≤ r″/4}, and the oscillation of v over {|z| ≤ r_{λ+k_0+1}} is ≤ C(1+k_1)²X^{−(k_1−k_0−1)}, which is ≤ 1/10 for large k_1.
Let c_* ∈ Λ_λ∖S be a site with maximal |u_S(c_*)|. By Lemma 6(a) ℓ(c_*) ≤ y+1/5, and c_* ∈ K_0 ⊂ K^−; so (5.1), (5.8) give v(z_0) ≤ v(c_*)+1/10 ≤ y+log2+3/10 ≤ y+1, and ℓ(z_0) ≤ v(z_0)+log2 < y+2. By Lemma 6(b) z_0 ∈ B(c,s_1|c|) for a site c ∈ Λ_λ∖S, and by Lemma 6(a) ℓ(c) ≤ ℓ(z_0)+1. As q(c′) = −1, |c′−c| ≤ M^{−7}|c|, Lemma 6(e) gives F(c′) = ℓ(c′)−log2 ≤ ℓ(c)−log2+1/10. Therefore
 log(‖w_t‖_K/|w_t(c′)|) = (F−u)(c′)−y_t = F(c′)−v(c′) ≤ ℓ(z_0)+1−log2+1/10−v(z_0)+1/10 ≤ 1+1/5 < 2.
This is the first claim of Proposition 12. The second one is Step 4 (k_1 ≥ 3; if λ = M−1, then λ+k_1 ≥ M). ∎

## 6. The loss; proof of Theorem 1 [PROVED]

**Proposition 13.** Let 𝒪, p ≥ p_0, τ ≤ e^{−5} be as above and M ≥ M_0(p,𝒪,τ). Let x_n be the second visit number pM. Then n = N+pM−1, x_0, …, x_n is a τ-Leja sequence of K and of ∂K, log n ≤ C_aP_0M/√p+C+82·log M, and there is a k < n with |w_n′(x_k)| ≤ e^{−M}‖w_n‖_K.
*Proof.* At the time n the state is (M−1,S), |S| = p−1, and σ = ∅ by Proposition 12; so n = N+pM−1, u = 0 and v = y_n is constant. As in Step 5, y_n = v(c_*) ≤ y+1 ≤ −2(M−1)+p+2. Let x_k be a zero of w next to 0. As 0 ∈ K_0 and K ⊂ 𝒯, there is a point of ∂K in B(0,2M^{−8}r_0), and as in Lemma 8(f) |x_k| ≤ M^{−7}r_0. With δ_k := |dz/d𝓏|(x_k), F = ℓ−log|z−x_k|+log δ_k+o(1) at x_k gives
 log(‖w_n‖_K/|w_n′(x_k)|) = lim_{z→x_k}(F(z)+log|z−x_k|)−y_n = ℓ(x_k)+log δ_k−y_n.
Here ℓ(x_k) = B(x_k)−Σ_{c∈𝒱}log|1−x_k/c′| ≥ Ψ(x_k)−1/10−4p|x_k|Σ_λr_λ^{−1} ≥ −C, because Ψ(x_k) = C_2+O(C(p)) and Σr_λ^{−1} ≤ C(p)/r_0; and log δ_k ≥ −2·log N ≥ −M/8. So the left side is ≥ 2M−M/8−C ≥ M. ∎

*Proof of Theorem 1.* Let 𝒪 = ∅, τ = τ_0 := e^{−6}. Given A, choose an even p ≥ p_0 with √p ≥ 2C_aP_0A. For large M, log n ≤ 2C_aP_0M/√p ≤ M/A, so e^{−M} ≤ n^{−A}, and n ≥ N ≥ A. K is a closed Jordan domain with an analytic boundary. ∎

## 7. One continuum and one sequence: proof of Theorem 2 [PROVED]

τ_j := e^{−6}(1+2^{−j}) for j ≥ 1; τ_0 = e^{−6} < τ_{j+1} < τ_j ≤ e^{−5}.

**Lemma 14 (one step).** Let G be an analytic Jordan curve, x_0, …, x_ν ∈ G (ν ≥ 0) a finite sequence with |w_t(x_t)| ≥ τ_j‖w_t‖_G for 1 ≤ t ≤ ν, A ≥ 1 and η > 0. There are an analytic Jordan curve G̃, a number n > ν+A and x̃_0, …, x̃_n ∈ G̃ such that
 (i) the Hausdorff distance of G and G̃ is ≤ η, and |x̃_t−x_t| ≤ η for 0 ≤ t ≤ ν;
 (ii) |w̃_t(x̃_t)| ≥ τ_{j+1}‖w̃_t‖_{G̃} for 1 ≤ t ≤ n;
 (iii) min_{k<n}|w̃_n′(x̃_k)| ≤ n^{−A}‖w̃_n‖_{G̃}.
*Proof.* Let a ∈ G be a point with maximal real part; the tangent of G in a is vertical. Let G′ be G without a small open arc which is far from a and contains none of the points x_0, …, x_ν; G′ is an analytic Jordan arc. For ϱ > 0 let 𝒪 := (G′−a)/ϱ−3. Then 𝒪 ⊂ {Re z ≤ −3}, −3 ∈ 𝒪 is not an end point, and we can apply Sections 2–6 to 𝒪; let K be the set of Section 3, G̃ := ϱ(∂K+3)+a. K lies in the M^{−8}ϱ(·)-neighbourhood of K_0 = 𝒪∪[−3,0]∪⋃A_λ, and ∂K meets the corresponding neighbourhood of every point of K_0; the arcs and [−3,0] have distances ≤ 4 from −3. So, if first the removed arc, then ϱ are small and then M is large, the Hausdorff distance of G̃ and G is as small as we like. For t ≤ ν let x̃_t be the images of different zeros x_{(l_t)} of w which are as close as possible to x_t; they converge to x_t [the zeros are M^{−7}ϱ(·)-dense in ∂K]. The finitely many polynomials w̃_t (t ≤ ν) converge to w_t; since |w_t(x_t)| ≥ τ_j‖w_t‖_G > 0 and τ_{j+1} < τ_j, we get |w̃_t(x̃_t)| ≥ τ_{j+1}‖w̃_t‖_{G̃} for 1 ≤ t ≤ ν. So in the process of Section 5 with τ := τ_{j+1} the first ν+1 visits can be chosen as first visits at the zeros x_{(l_t)} (‖·‖_K = ‖·‖_{∂K} by the maximum principle; the condition is invariant under similarities). We continue with the process up to the second visit number pM. (ii) holds by the rule and by Proposition 12. By Proposition 13 and scaling, |w̃_n′(x̃_k)| ≤ ϱ^{−1}e^{−M}‖w̃_n‖ for some k < n; ϱ is fixed before p and M, and for √p ≥ 4C_aP_0A and large M this is ≤ n^{−A}‖w̃_n‖. ∎

*Proof of Theorem 2.* Let G_1 be the unit circle, n_1 := 0, x_0^{(1)} := 1. Suppose that for some j ≥ 1 an analytic Jordan curve G_j and points x_0^{(j)}, …, x_{n_j}^{(j)} ∈ G_j are given with |w_t^{(j)}(x_t^{(j)})| ≥ τ_j‖w_t^{(j)}‖_{G_j} for 1 ≤ t ≤ n_j, and, if j ≥ 2, min_{k<n_j}|(w_{n_j}^{(j)})′(x_k^{(j)})| ≤ n_j^{−j}‖w_{n_j}^{(j)}‖_{G_j}. As n_j is finite, all norms are positive and τ_0 < τ_j, there is a number η_{j+1} ∈ (0,2^{−j−3}], η_{j+1} ≤ η_j/2 (η_1 := 1), such that the following holds:
 (7.1) if G̃ is compact with Hausdorff distance ≤ 2η_{j+1} from G_j, and x̃_t ∈ G̃, |x̃_t−x_t^{(j)}| ≤ 2η_{j+1} for 0 ≤ t ≤ n_j, then |w̃_t(x̃_t)| ≥ τ_0‖w̃_t‖_{G̃} for 1 ≤ t ≤ n_j and (j ≥ 2) min_{k<n_j}|w̃_{n_j}′(x̃_k)| ≤ 2n_j^{−j}‖w̃_{n_j}‖_{G̃}.
Lemma 14 with η = η_{j+1}, A = j+1 gives G_{j+1}, n_{j+1} and the points x_t^{(j+1)}. The curves G_j converge in the Hausdorff metric to a compact set G_∞ with distance ≤ Σ_{i>j}η_i ≤ 2η_{j+1} from G_j; G_∞ is connected, as a limit of continua, and it has more than one point. For every t the points x_t^{(j)} (n_j ≥ t) converge to a point x_t ∈ G_∞ with |x_t−x_t^{(j)}| ≤ 2η_{j+1}. By (7.1), x_0, x_1, … is a τ_0-Leja sequence of G_∞, and min_{k<n_j}|w_{n_j}′(x_k)| ≤ 2n_j^{−j}‖w_{n_j}‖_{G_∞} for all j ≥ 2. This is the claim for K := G_∞ (take j ≥ A+1). By the maximum principle the same sequence has the same properties for the polynomially convex hull of G_∞, which is a continuum with a connected complement. Finally Λ_n ≥ |w_n(x_n)|/(|x_n−x_k||w_n′(x_k)|) ≥ τ_0‖w_n‖_K/(diam K·|w_n′(x_k)|). (With a maximum point of |w_n| in place of x_n one gets Λ_n ≥ ‖w_n‖_K/(diam K·|w_n′(x_k)|), so the factor τ_0 in Theorem 2 can be omitted; blind reader.) ∎

## 8. Remarks

1. *Where the margin τ_0 is used.* Only in (5.2), i.e. in Step 2 (and in Step 4, where any τ > 0 would do), and in the fact that the nodes c′ may be taken instead of the maximum points (e^{−2}). The proof needs only log(1/τ) > 3+log 3, that is τ < e^{−4.1} (hostile auditor). For τ = 1 the first N nodes cannot be prescribed, and nothing follows from this text for τ = 1.
2. *Quasidiscs, John domains.* For fixed p the skeleton with M → ∞ is self-similar, and corridors and arcs have a relative size depending only on p. The ratio loss/log n obtained here is ≈ √p/(C_aP_0). So the example shows no more than polynomial growth for sets with uniformly bounded geometry. If there are polynomial bounds which are uniform for all continua whose geometry has given constants, then the exponent has to grow with these constants, for τ ≤ τ_0. Whether there are such bounds is not decided here. (This remark is heuristic and was not checked by the auditor.)
3. *Smooth curves.* Every K in Theorem 1 is bounded by an analytic curve, and for a fixed smooth curve the growth is polynomial (constructor_B2_curved.md). There is no contradiction: the curve of Theorem 1 depends on M ≈ log n.
4. *Rate.* In Theorem 1 p is fixed and M → ∞, and loss/log n is bounded for fixed p. The proof gives no better rate: Step 4 needs log M ≥ C_2(p), and C_2(p) is at least of the order p²/P_0 (hostile auditor). By `constructor_B8.md` no version of the construction can give a loss larger than (log n)^{2+o(1)}.

## 9. Changes against constructor_B9.md

1. Step 4 (second case) and Step 5: slightly smaller discs for Harnack's inequality (remark 1 of the audit; only constants change). 2. Lemma 7(a) and Step 2: four rays at the crossings (2). 3. Lemma 14: the removed arc contains no node (3). 4. Proof of Theorem 2: η_1 (4). 5. Remark 4 on the rate corrected (5). 6. Remark 1: which τ is needed; remark 2 is neutral now; the factor τ_0 in the bound for Λ_n is not needed. 7. Status lines. Left out: the list for the auditor.
Remarks 2 and 3 of Section 8 were not checked by the auditor.

**Added on 30 December 2026.** (1) The dated correction after Lemma 11, on the range of this lemma. (2) For the Leja sequences themselves (τ = 1) see `constructor_B10_v2.md`: there a continuum and a first point are constructed such that every Leja sequence with this first point has the property of Theorem 2. This contains Theorem 2 of the present text, because a Leja sequence is a τ-Leja sequence for every τ. Theorem 1 of the present text is not contained in it: there the sets are closed Jordan domains with analytic boundary, without teeth. The proofs of the present text use no computation.
