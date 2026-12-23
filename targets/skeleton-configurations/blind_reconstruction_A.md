Curated by Paata Ivanisvili

# Blind reconstruction A — finite configurations in the skeleton of the gradient flow (N068)

Level 1 reconstruction (hypotheses and claimed conclusions only). Version of 22 December 2026, 00:40 PT.

## 0. Verdicts and reading record

| Claim | Verdict | Proof |
|---|---|---|
| Theorem 1 | **VALID** | complete, Sections 2–9 |
| Corollary 2 | **VALID** | complete, Section 11 |
| Theorem 3 | **VALID** | complete, Section 10. The parameter N does not occur in the conclusion of the statement and can be deleted; here every large integer N works, with R = T√N |

**Reading record** (Pacific time, 22 December 2026). Repository: only `targets/skeleton-configurations/blind_statements_A.md` (00:13). Outside the repository: the rules file (00:12). No constructor, audit or code file of this target, no problem sheet, no `skeleton-topology` file or paper, no git history was opened. All proofs were written and saved (00:38) before any literature was consulted; afterwards I read only Section 12 of arXiv:math/0510654 and lists of titles (Section 13).

**Used:** the almost sure facts listed in the statements file; Schoenflies' theorem (every homeomorphism between two Jordan curves in the plane extends to a homeomorphism of the closed domains bounded by them) and the θ-curve lemma (a crosscut divides a closed Jordan domain into two closed Jordan domains); the stable manifold theorem (uniqueness of the separatrices of a nondegenerate saddle); positivity of the probability of sup_{|z|≤R}|f−g| < η; stationarity and ergodicity. Kato's inequality and the Riesz decomposition are not needed.

**Idea.** Write z = √N w. In the variable w the potential is U_f(w) = log|f(√N w)| − (N/2)|w|². We construct a function û with Δû ≥ −2 whose critical points near a given graph are exactly the prescribed maxima and saddles, and we replace the measure (N/2π)(2+Δû)dm by well separated unit masses. This gives a polynomial g_N with log|g_N| − (N/2)|w|² = Nû + const + (small error). Where |∇û| ≥ c > 0, a critical point can only occur within distance O(1/N) of a single zero, and there it is a saddle. So a closed disc P_v around the "star" of a vertex v contains exactly one local maximum, although it contains many zeros and saddles. The ascending separatrices of the designated saddles enter these discs, cannot leave them (one-way gates and low levels on the rest of the boundary), and converge to a local maximum by the almost sure facts; so they converge to the only one there. It is not necessary to follow them past the zeros. The topology follows from the uniqueness of stars in a disc.

## 1. Notation

B(p,r) is the open disc, B̄(p,r) the closed disc, dm the area measure. For a function g holomorphic near w with g(w) ≠ 0 let F = log g (a local branch), and U_g = log|g| − (N/2)|w|². Then ∇U_g = 0 if and only if F' = N w̄, and the Hessian of U_g has the eigenvalues

(1.1) −N ± |F''(w)|.

So a critical point is a nondegenerate saddle if |F''| > N and a nondegenerate local maximum if |F''| < N, and a local maximum must satisfy |F''| ≤ N. "Ascending trajectory" means an integral curve of dZ/dτ = +∇U; as a set it is a trajectory in the sense of the statements file, with reversed time. U increases strictly along it, so it stays away from the zeros. If f is the random function and f_N(w) = f(√N w), then U_{f_N}(w) = U(√N w), and z = √N w maps trajectories to trajectories, critical points to critical points, and the skeleton of U_{f_N} onto K_f. A homeomorphism of ℂ which is the identity outside a compact set preserves the orientation.

*Piecewise C¹ edges.* The closure of an edge has a parametrisation γ : [0,1] → ℂ, continuous, injective except that γ(0) = γ(1) for a loop, such that for a finite partition of [0,1] γ is C¹ on each closed subinterval with one-sided derivatives different from 0. (For edges that are only topological arcs one can first apply the theorem that finite plane graphs are tame, i.e. equivalent to polygonal ones.)

## 2. Nice representatives

**Lemma 1.** Every finite plane multigraph Γ = (V,E) with piecewise C¹ edges is equivalent, by a homeomorphism of compact support that fixes V, to a multigraph Γ_0 with the same vertices such that every edge has a C^∞ parametrisation γ : [0,1] → ℂ with γ' ≠ 0 which is affine near t = 0, near t = 1 and near some t_e ∈ (0,1), and such that different edge ends at the same vertex leave it in different directions.

*Proof.* *Step 1.* Let W be the union of V and of all partition points (corners) of the edges. If a C¹ arc starts at p with γ'(0) ≠ 0, then |γ(t)−p| has a positive derivative for small t > 0. So for p ∈ W there is r_p > 0 such that the discs B̄(p,r_p) are disjoint and |Γ| ∩ B̄(p,r_p) consists of p and of finitely many arcs ("branches") from p to ∂B(p,r_p), each of which meets every circle |w−p| = r, 0 < r ≤ r_p, exactly once and with positive radial speed. Write the branches as p + re^{iθ_j(r)} with continuous θ_1 < θ_2 < … < θ_k < θ_1+2π on (0,r_p]. Let H_p be the map of B̄(p,r_p) that preserves every circle |w−p| = r and is on it, in the angular variable, the piecewise linear orientation preserving homeomorphism with θ_j(r) ↦ θ_j(r_p). H_p is a homeomorphism (continuity at p holds because |H_p(w)−p| = |w−p|), it is the identity for r = r_p, and it maps the branches to radial segments in different directions. After applying all H_p, the edges are piecewise C¹, affine near the points of W, and have no cusps: at every point the one-sided unit tangents satisfy T_+ ≠ −T_− (at a corner p ∈ W∖V two different radial directions meet, and at the circles both tangents have positive radial components).

*Step 2.* Let γ parametrise an edge after Step 1, affine on [0,3t_*] and on [1−3t_*,1], and I = [t_*,1−t_*]. Since there are no cusps, the vector i(T_−+T_+) is on the positive side of both one-sided tangents, and by a partition of unity there is a C¹ field n : I → ℂ, constant near the ends of I, and constants c_0, ω_0 > 0 with det(γ'(t'±), n(t)) ≥ c_0 whenever |t−t'| ≤ ω_0. Let Θ(t,s) = γ(t)+s·n(t). For small s_0 the map Θ is injective on I×[−s_0,s_0]: if Θ(t,s) = Θ(t',s') with 0 < t'−t ≤ ω_0, apply det(·,n(t)) to γ(t')−γ(t) = (s−s')n(t) − s'(n(t')−n(t)); the left side gives at least c_0(t'−t), the right side at most C|s'|(t'−t), a contradiction for small s_0; and if t'−t ≥ ω_0, then |γ(t)−γ(t')| is bounded below. So Θ is a homeomorphism onto a closed strip 𝒮, and for small s_0 the strips of different edges are disjoint and 𝒮∩|Γ| = γ(I). Let γ̂ be obtained from γ by mollification at a small scale and then, near one interior point t_e and at a much smaller scale, by a C¹-small change that makes it affine near t_e. Then γ̂ is C^∞, γ̂ = γ near [0,2t_*] and [1−2t_*,1], γ̂ is uniformly close to γ, and γ̂'(t) is close to a convex combination of values γ'(t'±) with |t'−t| small; so det(γ̂'(t'),n(t)) ≥ c_0/2 for |t−t'| ≤ ω_0/2, and γ̂' ≠ 0. Write γ̂(t) = Θ(ω(t),ς(t)) for t ∈ I. Then ω is close to the identity, and it is injective: if ω(t) = ω(t') = τ with t < t', then t'−t is small, γ̂(t')−γ̂(t) is a multiple of n(τ), and det(·,n(τ)) gives 0 ≥ (c_0/2)(t'−t). So γ̂(I) is the graph s = ς(ω^{−1}(t)) in the strip, with ς = 0 near the ends. The homeomorphism of 𝒮 which on every segment t = const is piecewise linear in s, fixes s = ±s_0 and maps s = 0 to s = ς(ω^{−1}(t)) is the identity on ∂𝒮 and maps γ(I) onto γ̂(I). Extend it by the identity and do this for all edges. ∎

**Reduction to degrees ≥ 2.** Apply Lemma 1 to Γ, add at every vertex a small triangular loop inside a sector free of edges, and apply Lemma 1 again. We get a multigraph Γ_0 with the properties of Lemma 1 in which every vertex has degree at least 2 (loops count twice), and Γ is equivalent to a subgraph Γ_1 of Γ_0. Every bounded face of Γ_1 contains a bounded face of Γ_0. *It is therefore enough to realise Γ_0 with at least M zeros in every bounded face:* if a homeomorphism Ψ maps Γ_0 onto a finite subgraph of K_f, it maps Γ_1 onto a finite subgraph of K_f. From now on Γ_0 = (V,E) is fixed. For every bounded face F of Γ_0 choose a closed disc B_F ⊂ F. For e ∈ E let γ_e : [0,ℓ_e] → ℂ be the parametrisation by arc length and s_e = γ_e(t_e).

## 3. The model function

**3.1. Choice of scales.** Choose r_0 > 0 such that the discs B̄(v,2r_0) (v ∈ V) and B̄(s_e,2r_0) (e ∈ E) are pairwise disjoint and disjoint from all B_F, |Γ_0|∩B̄(v,2r_0) consists of deg(v) radii in different directions, and |Γ_0|∩B̄(s_e,2r_0) is a diameter. Let Θ_e(t,n) = γ_e(t)+inγ_e'(t). Choose n_0 ≤ r_0/100 so small that Θ_e is a diffeomorphism near the rectangle r_0/8 ≤ t ≤ ℓ_e−r_0/8, |n| ≤ n_0, that the images T_e of these rectangles ("tubes") are pairwise disjoint and disjoint from all B_F, and that T_e meets a disc B̄(v,r_0) only in points Θ_e(t,n) for which γ_e(t) lies on one of the radii at v. Let k_0 = 1/(4r_0²) and K = 4/n_0² (so K > k_0). Let p_e ∈ C^∞([0,ℓ_e]) satisfy 1 ≤ p_e ≤ 2, p_e' < 0 on [0,t_e), p_e' > 0 on (t_e,ℓ_e], and p_e(t) = 1+½k_0(t−t_e)² for |t−t_e| ≤ 2r_0. Put

E_e(Θ_e(t,n)) = p_e(t) − Kn² on T_e, R_v(w) = 3 − 5|w−v|²/r_0² on B̄(v,r_0).

**3.2. The base function.** Let max_* : ℝ³ → ℝ be the convolution of max(t_1,t_2,t_3) with an even smooth probability density supported in [−1/20,1/20]³ (even in each variable). It is C^∞, convex, nondecreasing in each variable, max_*(t+a(1,1,1)) = max_*(t)+a, so its partial derivatives are ≥ 0 with sum 1; max ≤ max_* ≤ max + 1/20; it does not depend on t_i as long as t_i ≤ max_{j≠i}t_j − 1/10, and it equals t_i if t_i ≥ max_{j≠i}t_j + 1/10. Let E(w) = E_e(w) on T_e and E = −2 elsewhere, R(w) = R_v(w) on B̄(v,r_0) and R = −2 elsewhere, and

u_0 = max_*(E, R, 0).

*u_0 is C^∞ with compact support.* At the lateral sides |n| = n_0 of T_e we have E_e ≤ 2−4 = −2, and at |w−v| = r_0 we have R_v = −2; there the third argument 0 dominates. The ends t ≈ r_0/8 of the tubes lie in B(v,r_0/4), where R_v ≥ 3−5/16 > 2+1/10 ≥ E+1/10. So the jumps of E and R are invisible. Away from tubes and discs u_0 = 0. Moreover

(3.1) u_0 = R_v on B(v,r_0/4); and u_0 = E_e at the points of T_e outside the discs B(v,r_0) where E_e ≥ 1/10; in particular u_0 = 1+½k_0x²−Ky² near s_e, where (x,y) = (t−t_e,n) are Euclidean coordinates centred at s_e.

*Critical points.* On {u_0 ≥ 1/2} the maximum of the arguments is ≥ 9/20, so the third argument plays no role and ∇u_0 is a convex combination of ∇E and ∇R. If only ∇E occurs, then ∇E_e = 0 only for n = 0 and p_e'(t) = 0, that is, at s_e. If only ∇R occurs, ∇R_v = 0 only at v. If both occur with positive weights, the point lies in T_e∩B(v,r_0), at v+(t+in)ω, where ω is the direction of a radius of e and t > 0; then ∂_tR_v = −10t/r_0² < 0, and ∂_tE_e < 0 because p_e decreases with the distance from v until s_e. So ∂_tu_0 < 0. Hence

(3.2) the critical points of u_0 in {u_0 ≥ 1/2} are exactly the points of V and the points s_e; u_0(v) = 3, u_0(s_e) = 1.

In the same way, with polar coordinates at v: ∂_rR_v < 0, and at a point v+re^{iφ}ω of T_e∩B̄(v,r_0) (|φ| < π/2) ∂_rE_e = −|p_e'|cosφ − 2Kr sin²φ < 0. So

(3.3) on B̄(v,r_0)∖{v} the function u_0 is strictly decreasing in r wherever u_0 ≥ 1/2.

**3.3. The region Q and its pieces.** Let Q = {u_0 ≥ 3/4} and ν_e(t) = ((p_e(t)−3/4)/K)^{1/2}; as K = 4/n_0², n_0/4 ≤ ν_e ≤ 0.6n_0. Outside the discs B̄(v,r_0) the set Q consists of the points Θ_e(t,n) with |n| ≤ ν_e(t) (by (3.1), since there u_0 ≥ 3/4 is equivalent to E_e ≥ 3/4). By (3.3), Q∩B̄(v,r_0) = {v+re^{iφ} : 0 ≤ r ≤ ρ_v(φ)} with a continuous function 0 < ρ_v ≤ r_0; it is a closed Jordan domain, whose boundary contains the arcs of ∂B(v,r_0) in which Q leaves the disc along the edges at v.

Let 0 < ρ < n_0/2 be a number that will be fixed in 3.4. Cut Q along the segments {x = ±ρ/2}∩Q near every s_e (coordinates at s_e). The part {|x| ≤ ρ/2}∩Q near s_e is called D_e^*; it is {|x| ≤ ρ/2, |y| ≤ ν_e}. The closure of the remaining part is the disjoint union of closed sets P_v, v ∈ V: P_v is the union of Q∩B̄(v,r_0) and, for every edge end at v, of the half tube {|n| ≤ ν_e(t)} from ∂B(v,r_0) to the cut. As a closed Jordan domain with finitely many closed Jordan domains attached along disjoint boundary arcs, P_v is a closed Jordan domain. So

(3.4) Q = ⋃P_v ∪ ⋃D_e^*; all pieces are closed Jordan domains; the P_v are pairwise disjoint, the D_e^* are pairwise disjoint, and D_e^* meets the P_v exactly in its two sides {x = ±ρ/2, |y| ≤ ν_e}. (Both sides may belong to the same P_v; this is the case of a loop.) Q∩B_F = ∅.

The *gates* are G_e^± = {x = ±ρ/2, |y| < ρ/2}, and D_e = {|x| ≤ ρ/2, |y| ≤ ρ/2} ⊂ D_e^*. Let 𝔅 be the union of all ∂P_v minus all gates; this is a compact set. The set P_v∩|Γ_0| is the union of deg(v) arcs from v to the centres (±ρ/2,0) of the gates on ∂P_v, disjoint except for v and otherwise contained in the interior of P_v; D_e^*∩|Γ_0| is the segment {y = 0}.

**3.4. Steepening near the critical points.** Choose r_3 < n_0/4 with u_0 > 2 on B(v,r_3) ⊂ B(v,r_0/4) and with Kr_3² < 1/4; so (3.1) holds on B(s_e,r_3), and u_0 > 3/4 there. Choose ε ∈ (0,1/4) with ε·sup|Δu_0| ≤ 1/2, 10ε/r_0² ≤ 1/4 and ε(K+k_0) ≤ 1/4. In the discs we have, with r = |w−p|,

εu_0 = 3ε − ½a_Vr² on B(v,r_3), εu_0 = ε − ½a_Er² + ½b_E(x²−y²) on B(s_e,r_3),

a_V = 10ε/r_0², a_E = ε(K−½k_0), b_E = ε(K+½k_0), all in (0,1/4], and b_E−a_E = εk_0. Let Y : ℝ → [0,1] be C^∞ and nonincreasing, Y = 1 on (−∞,0], Y = 0 on [1,∞), and C_Y = (3/2)max(sup|Y'|,sup|Y''|). For a ∈ {a_V,a_E} and Λ ≥ 1 put, with τ = log(r/ρ),

α(r) = 1 for τ ≤ 0, α(r) = max(1−τ, a) for τ ≥ 0; σ(r) = b_E + (3/2−b_E)Y(τ/Λ).

Define û = εu_0 outside the discs B(v,r_3), B(s_e,r_3), and inside them

û = 3ε + c_V − ∫_0^r α(s)s ds (at v, a = a_V), û = ε + c_E − ∫_0^r α(s)s ds + ½σ(r)(x²−y²) (at s_e, a = a_E),

c_V, c_E = ∫_0^∞(α(s)−a)s ds ≥ 0 (with the respective a). If ρe^Λ < r_3, then û = εu_0 for r ≥ ρe^Λ, so û is well defined; ∇û is Lipschitz, so û ∈ C^{1,1}, with compact support. For the Laplacian we use r²Δ = ∂_τ²+∂_θ²:

(3.5) Δû = −2α − α_τ at v, Δû = −2α − α_τ + ½(σ_ττ+4σ_τ)cos2θ at s_e.

For r < ρ this is −2. For r > ρ we have −2α−α_τ ≥ −1: either α = 1−τ and −2α−α_τ = −1+2τ, or α = a ≤ 1/4 and −2α−α_τ = −2a ≥ −1/2. The last term in (3.5) is at most (5/2)C_Y/Λ in absolute value. Near s_e we also have, since x²−y² = r²cos2θ,

(3.6) û_x = x(σ−α+½σ_τcos2θ), û_y = −y(σ+α−½σ_τcos2θ).

Here σ−α ≥ εk_0 always: for τ ≤ 0 it is 1/2; for τ > 0 with α = 1−τ it is at least 1/2+τ(1−C_Y/Λ); and if α = a_E it is at least b_E−a_E = εk_0. Now fix Λ ≥ max(5C_Y, C_Y/(εk_0)). Then |½σ_τ| ≤ ½εk_0, so both brackets in (3.6) are positive, and Δû ≥ −3/2 for r > ρ. Finally fix ρ with ρe^Λ < r_3 (hence ρ < n_0/2).

**Proposition 2.** Let 𝒪 be the union of the discs B(v,ρ) and B(s_e,ρ), h_* = û(s_e) = ε+c_E (the same number for all e), and 𝒟 = 2+Δû. There are constants C_1, c_0, c_1 > 0 with
- (M1) û ∈ C^{1,1} has compact support, 𝒟 = 0 on 𝒪 and 1/2 ≤ 𝒟 ≤ C_1 almost everywhere on ℂ∖𝒪;
- (M2) û = û(v) − ½|w−v|² on B(v,ρ), û = h_* + ¼x² − (5/4)y² on B(s_e,ρ);
- (M3) |∇û| ≥ c_0 on P_v∖B(v,ρ/2) for all v;
- (M4) û ≤ h_* − c_1 on 𝔅.

*Proof.* (M1) inside the discs of radius r_3 was shown; outside them 𝒟 = 2+εΔu_0 ≥ 3/2. (M2): α = 1, σ = 3/2 for r < ρ. (M3): by (3.2) and (3.6), and since ∇û = −α(r)(w−v) near v, the only critical points of û in Q are the points v and s_e, and s_e ∉ P_v; P_v∖B(v,ρ/2) is compact and ∇û is continuous. (M4): 𝔅 consists of points of ∂Q, where û = εu_0 = 3ε/4 ≤ h_*−ε/4 (∂Q does not meet the discs of radius r_3), and of the points of the sides {x = ±ρ/2} with |y| ≥ ρ/2. On these sides û is decreasing in |y|, inside B(s_e,r_3) by (3.6) and outside because û = ε(1+½k_0x²−Ky²) there; and at |y| = ρ/2 (still in B(s_e,ρ)) û = h_*+ρ²/16−5ρ²/16 = h_*−ρ²/4. So c_1 = min(ε/4,ρ²/4) works. ∎

## 4. Discretisation

Fix T ∈ ℕ such that the support of û, Q and all B_F are contained in B(0,T−1). In the following N ∈ ℕ; C and c denote positive constants that do not depend on N (they may change from line to line), and "N large" means N ≥ N_0 for some N_0. Let

dν_N = (N/2π)·𝒟·1_{|w|<T} dm.

As ∫Δû = 0, ν_N(ℂ) = NT² =: n ∈ ℕ. Since (1/2π)∫log|w−ζ|Δû(ζ)dm(ζ) = û(w) and (1/π)∫_{|ζ|<T}log|w−ζ|dm(ζ) = ½|w|²+C_T for |w| ≤ T with C_T = T²log T−½T²,

(4.1) ∫log|w−ζ|dν_N(ζ) = N(½|w|² + C_T + û(w)) for |w| ≤ T.

**Lemma 3.** For N large there are measures ν_1,…,ν_n ≥ 0 of mass 1 with ν_N = Σν_j, and points ζ_1,…,ζ_n ∈ B(0,T)∖𝒪, such that |ζ−ζ_j| ≤ CN^{−1/2} for ζ ∈ supp ν_j, and |ζ_i−ζ_j| ≥ cN^{−1/2} for i ≠ j.

*Proof.* Take the grid of closed squares of side a = κN^{−1/2}, where κ is a constant with κ² ≥ 80π. Let 𝒮 be the set of squares contained in B(0,T)∖𝒪̄; each of them has ν_N-mass at least (N/2π)·½·a² ≥ 20. If a square S' ∉ 𝒮 has positive mass, it contains a point y with |y| < T, y ∉ 𝒪, and it meets one of the finitely many boundary circles; moving y by 3a away from this circle, into B(0,T)∖𝒪, we get a point whose grid square belongs to 𝒮 (N large). So S' has distance ≤ 3a from some S ∈ 𝒮, and we assign S' to such an S. For S ∈ 𝒮 let ν_S be the restriction of ν_N to S and to the squares assigned to it. Then ν_N = Σ_Sν_S, 20 ≤ ν_S(ℂ) ≤ C, and supp ν_S lies within 5a of S.

Join S, S' ∈ 𝒮 by an edge if their distance is at most 10a. This graph is connected: the set {|w| ≤ T−3a} minus the discs of radius ρ+3a around the centres of 𝒪 is path connected and covered by squares of 𝒮, consecutive squares along a path touch each other, and every S ∈ 𝒮 has distance ≤ 5a from a square of 𝒮 that meets this set. Choose a rooted spanning tree. Going from the leaves to the root, every square S passes the sub-measure λ_S = r_Sν_S/ν_S(ℂ) of its own ν_S to its parent, where r_S ∈ [0,1) is the fractional part of the total mass of ν_S and of the measures received from its children. After this the measure at every S ≠ root has integer mass n_S, hence also at the root, since n ∈ ℕ. A square has at most C neighbours, so 1 ≤ n_S ≤ C, and the final measure ν̃_S at S is supported within 20a of S. Since the ν̃_S are sums of disjointly used parts of ν_N, Σν̃_S = ν_N. Divide ν̃_S into n_S equal multiples ν̃_S/n_S, and choose the corresponding n_S points ζ_j in S with mutual distances and distances to ∂S at least ca. ∎

Let g_N(w) = ∏_{j=1}^n(w−ζ_j), E_N = log|g_N| − N(½|w|²+C_T+û), and d(w) = min_j|w−ζ_j|. By (4.1), E_N(w) = Σ_j∫(log|w−ζ_j|−log|w−ζ|)dν_j(ζ), and

(4.2) U_{g_N} = Nû + E_N + NC_T on |w| ≤ T.

**Lemma 4.** For N large and |w| ≤ T, w ∉ {ζ_j}:
- (a) |∇E_N(w)| ≤ C√N·log N + C/d(w);
- (b) E_N(w) ≤ C√N;
- (c) if d(w) ≥ ρ/8, then |E_N(w)|, |∇E_N(w)| and ‖Hess E_N(w)‖ are at most C√N;
- (d) Σ|w−ζ_j|^{−2} over all j with |w−ζ_j| ≥ c'N^{−1/2} is at most C(c')N log N.

*Proof.* Let b = CN^{−1/2} with the constant C of Lemma 3. By the separation of the ζ_j a disc of radius R contains at most C(1+NR²) of them; summing over dyadic annuli gives (d), and also Σ_{|w−ζ_j|≥2b}b/|w−ζ_j| ≤ CbNT ≤ C√N. If |w−ζ_j| ≥ 2b and ζ ∈ supp ν_j, then |w−ζ| ≥ ½|w−ζ_j|, and

|log|w−ζ_j|−log|w−ζ|| ≤ 2b/|w−ζ_j|, |(w−ζ_j)^{−1}−(w−ζ)^{−1}| ≤ 2b/|w−ζ_j|², |(w−ζ_j)^{−2}−(w−ζ)^{−2}| ≤ Cb/|w−ζ_j|³.

By (d) the terms with |w−ζ_j| ≥ 2b contribute at most Cb·N log N ≤ C√N log N to |∇E_N| and at most C√N to |E_N|. There are at most C further terms. For them 1/|w−ζ_j| ≤ 1/d(w), and since ν_j has mass 1 and density at most CN, ∫|w−ζ|^{−1}dν_j ≤ CN·∫_{|ζ−w|<N^{−1/2}}|w−ζ|^{−1}dm + N^{1/2} ≤ C√N. This proves (a). For the upper bound (b), log|w−ζ_j| ≤ log(2b) and −∫log|w−ζ|dν_j ≤ ½log N + CN∫_{|ζ−w|<N^{−1/2}}log(N^{−1/2}/|w−ζ|)dm ≤ ½log N+C, so each of these terms is at most C. If d(w) ≥ ρ/8, all terms are of the first kind for N large, and since |w−ζ_j| ≥ ρ/8 their sums are at most Cnb ≤ C√N. ∎

## 5. The property (S)

For an entire function f consider the following properties of U_f on B̄(0,T).
- (S0) All zeros of f in B̄(0,T) are simple, and none lies on |w| = T.
- (S1) For every v ∈ V, U_f has exactly one local maximum m_v = m_v(f) in P_v; it is nondegenerate and lies in B(v,ρ/2). Every other critical point of U_f in P_v is a nondegenerate saddle.
- (S2) For every e ∈ E, in the coordinates centred at s_e, on D_e: f ≠ 0, |∇U_f−N(½x,−(5/2)y)| < Nρ/100 and ‖Hess U_f−N·diag(½,−5/2)‖ < N/100.
- (S3) sup_𝔅U_f < min_e U_f(s_e(f)), where s_e(f) is the critical point of U_f in D_e, see Lemma 5.
- (S4) Every B_F contains at least M zeros of f in its interior.

**Lemma 5.** If (S2) holds, U_f has exactly one critical point s_e(f) in D_e; it is a nondegenerate saddle with |s_e(f)−s_e| ≤ ρ/50. On the closed gates {x = ±ρ/2, |y| ≤ ρ/2} we have ±∂_xU_f > 0. The two ascending trajectories that start (at time −∞) at s_e(f) stay in the cone |y−y(s_e(f))| ≤ ½|x−x(s_e(f))|, in the interior of D_e, until they leave D_e, one through G_e^+ and one through G_e^−; in between x is strictly monotone.

*Proof.* Let A = diag(½,−5/2), and measure w from s_e. The map w ↦ w−(NA)^{−1}∇U_f(w) has norm at most 2ρ/100 on D_e and Lipschitz constant at most 2/100; so it has exactly one fixed point, and |s_e(f)| ≤ ρ/50. The Hessian there has negative determinant. On x = ±ρ/2, ±∂_xU_f ≥ N(ρ/4−ρ/100) > 0. Let (ξ,υ) = w−s_e(f). Integrating the Hessian along the segment from s_e(f) to w, the ascending flow is ξ̇ = N(½ξ+e_1), υ̇ = N(−(5/2)υ+e_2) with |e_1|,|e_2| ≤ |w−s_e(f)|/100. In the cone |υ| ≤ ½|ξ| we have |w−s_e(f)| ≤ 1.2|ξ|, so |ξ| grows, with |ξ|˙ ≥ 0.48N|ξ|, and on its boundary (|υ|−½|ξ|)˙ < 0. So a trajectory in the cone stays there until it leaves D_e, and |ξ| increases exponentially. The positive eigenvector of Hess U_f(s_e(f)) has slope at most 0.01, so both branches of the unstable manifold of s_e(f) start in the cone. In the cone |y| ≤ ½(ρ/2+ρ/50)+ρ/50 < 0.3ρ, so they leave D_e through the two open gates. ∎

**Lemma 6.** g_N has the properties (S0)–(S4) if N is large.

*Proof.* (S0) is clear. (S4): 𝒟 ≥ 1/2 on B_F, and the number of ζ_j in the interior of B_F is at least the ν_N-mass of the points of B_F with distance > CN^{−1/2} from its boundary, which is at least cN. (S2): D_e has distance > ρ/4 from the complement of B(s_e,ρ), hence from all ζ_j; use (M2) and Lemma 4(c).

(S1) *In B(v,ρ/2):* by (M2) and Lemma 4(c), ∇U_{g_N} = −N(w−v)+O(√N) and Hess U_{g_N} = −N·Id+O(√N) there. So U_{g_N} is strictly concave in this disc with inward gradient near its boundary, and has exactly one critical point in it, a nondegenerate maximum.
*In P_v∖B(v,ρ/2):* let w be a critical point of U_{g_N}. By (4.2), (M3) and Lemma 4(a), c_0N ≤ N|∇û(w)| = |∇E_N(w)| ≤ C√N log N + C/d(w), so d(w) ≤ C/N for N large. As the zeros have mutual distances ≥ cN^{−1/2}, exactly one of them, ζ_i, is at distance d(w), and the others have distance ≥ (c/2)N^{−1/2} from w. For F = log g_N we have F'' = −Σ_j(w−ζ_j)^{−2}, so by Lemma 4(d)

|F''(w)| ≥ d(w)^{−2} − C·N log N ≥ cN² − C·N log N > N.

By (1.1) w is a nondegenerate saddle.

(S3): by (M4) and Lemma 4(b), sup_𝔅U_{g_N} ≤ N(h_*−c_1)+NC_T+C√N. By (S2), Lemma 4(c) and (M2), |s_e(g_N)−s_e| ≤ CN^{−1/2} and U_{g_N}(s_e(g_N)) ≥ Nh_*+NC_T−C√N. ∎

This is the main point: in P_v there are of the order of N zeros and saddles, but only one local maximum.

## 6. Stability of (S)

**Lemma 7.** Let g be entire with (S0)–(S4). There is η > 0 such that every entire f with sup_{|w|≤T}|f−g| < η has (S0)–(S4). Moreover m_v(f) → m_v(g) and s_e(f) → s_e(g) as η → 0.

*Proof.* Let ζ_1,…,ζ_n be the zeros of g in B(0,T). Choose r_5 > 0 such that the discs B̄(ζ_j,2r_5) are pairwise disjoint, contained in B(0,T), disjoint from the D_e and from the points m_v(g), contained in the interior of B_F if ζ_j is there, and such that h_j = g/(w−ζ_j) has no zeros on B̄(ζ_j,2r_5). Let C_2 = max_j sup_{B(ζ_j,r_5)}|(log h_j)''| and choose r_4 ∈ (0,r_5) with (2r_4)^{−2} > N+C_2+1. Now let f → g uniformly on B̄(0,T).

*Zeros.* By Hurwitz' theorem, for small η, f has exactly one zero ζ_j^f in each B(ζ_j,r_4), it is simple, and there are no other zeros in B̄(0,T). This gives (S0) and (S4). The quotients f/(w−ζ_j^f) converge to h_j uniformly on B̄(ζ_j,2r_5) (on the circle this is clear; inside use the maximum principle). So for small η and w ∈ B(ζ_j,r_4)∖{ζ_j^f}, |(log f)''(w)| ≥ |w−ζ_j^f|^{−2} − C_2 − 1 > N, and by (1.1) all critical points of U_f in B(ζ_j,r_4) are nondegenerate saddles.

*Away from the zeros,* on 𝒜 = B̄(0,T−½)∖⋃B(ζ_j,r_4), log(f/g) → 0 with all derivatives, uniformly; so U_f → U_g in C²(𝒜). Hence (S2) for f, and s_e(f) → s_e(g). Choose r_6 > 0 such that B̄(m_v(g),r_6) is contained in B(v,ρ/2)∩𝒜, Hess U_g is negative definite on it, and ∇U_g points strictly inwards on its boundary. These properties persist for f, so U_f has exactly one critical point in B(m_v(g),r_6), a nondegenerate maximum; as r_6 can be taken arbitrarily small, it converges to m_v(g). On the compact set (P_v∩𝒜)∖B(m_v(g),r_6) the continuous function max(|∇U_g|, |(log g)''|−N) is positive by (S1) for g (every critical point there is a nondegenerate saddle), so it is bounded below by a positive constant, and the same holds for f and small η. So U_f has only nondegenerate saddles as critical points there. This gives (S1) for f.

*(S3):* U_f(s_e(f)) → U_g(s_e(g)). On the compact set 𝔅, U_f ≤ log(|g|+η)−(N/2)|w|², and the supremum of the right side over 𝔅 decreases to sup_𝔅U_g as η ↓ 0 (decreasing limit of continuous functions on a compact set). ∎

## 7. The separatrices of the designated saddles

For a gate G_e^± let P(e,±) be the disc P_v whose boundary contains it, and v(e,±) = v.

**Lemma 8.** Let f have (S0)–(S4). After leaving D_e through G_e^±, the ascending trajectory from s_e(f) of Lemma 5 stays in the interior of P(e,±) for all later times. If it converges to a local maximum of U_f, the limit is m_{v(e,±)}(f).

*Proof.* At the exit point ∇U_f points into P = P(e,±). Suppose the trajectory meets ∂P again and let q be the first such point. If q lies on a closed gate, then by Lemma 5 ∇U_f(q) points strictly from D_{e'} into P, so shortly before the trajectory was outside P, a contradiction. Otherwise q ∈ 𝔅, but U_f(q) > U_f(s_e(f)) > sup_𝔅U_f by (S3), a contradiction. So the limit lies in P, and by (S1) the only local maximum in P is m_{v(e,±)}(f). ∎

If all these trajectories converge to local maxima, let Γ_f be the graph with the vertices m_v(f), v ∈ V, and the edges ê_e consisting of s_e(f) and of its two ascending separatrices, e ∈ E. By Lemma 8, ê_e joins m_{v(e,−)}(f) and m_{v(e,+)}(f). Different trajectories are disjoint, so Γ_f is a finite plane multigraph. (Each edge closure is an arc or a Jordan curve: U_f is strictly monotone on each separatrix.)

## 8. Topology

A *k-star* in a closed Jordan domain P, k ≥ 2, is the union S of k arcs from a point c ∈ int P (the centre) to k different points of ∂P, which are disjoint except for c and lie in int P except for their ends.

**Lemma 9.** Let S, S' be k-stars in P, k ≥ 2, with centres c, c', and let β be an orientation preserving homeomorphism of ∂P that maps the ends of S to the ends of S'. Then β extends to a homeomorphism of P that maps S to S' and c to c'.

*Proof.* Number the ends p_1,…,p_k of S in their cyclic order on ∂P. The arcs of S from c to p_i and p_{i+1} and the positively oriented arc p_ip_{i+1} of ∂P (it contains no other end) form a Jordan curve J_i. The first two arcs of S form a crosscut of P, and each further arc is a crosscut of one of the domains obtained before; so by the θ-curve lemma S divides P into k closed Jordan domains, bounded by J_1,…,J_k. The same holds for S' and the ends β(p_i), which are in the same cyclic order. Choose homeomorphisms between corresponding arcs of S and S' that extend β at the ends, and extend the resulting homeomorphisms J_i → J_i' to the closed domains by Schoenflies' theorem. ∎

**Proposition 3.** Let f have (S0)–(S4) and let the ascending separatrices of all s_e(f) converge to local maxima. There is a homeomorphism Ψ of ℂ, equal to the identity outside Q, with Ψ(V) = {m_v(f)}, Ψ(|Γ_0|) = |Γ_f|, and Ψ(e) = ê_e for all e. In particular Γ_f is equivalent to Γ_0, and every bounded face of Γ_f contains at least M zeros of f.

*Proof.* Let q_e^± ∈ G_e^± be the points where the separatrices of s_e(f) leave D_e. By Lemmas 5 and 8, |Γ_f|∩D_e^* is a 2-star with centre s_e(f) and ends q_e^−, q_e^+, and |Γ_f|∩P_v is a k-star with centre m_v(f), k = deg(v) ≥ 2, whose ends are the points q_e^± on ∂P_v. By (3.4) and the sentence after it, |Γ_0|∩D_e^* is a 2-star with centre s_e and ends (±ρ/2,0), and |Γ_0|∩P_v is a k-star with centre v whose ends are the centres of the gates on ∂P_v. On every side {x = ±ρ/2, |y| ≤ ν_e} of D_e^* choose an increasing homeomorphism (in y) of the side that maps (±ρ/2,0) to q_e^±. On the boundary of every D_e^* and every P_v let β be given by these maps on the sides and by the identity elsewhere. Lemma 9 gives homeomorphisms of all pieces of Q. They agree on common sides by construction, and they are the identity on ∂Q. So together with the identity outside Q they form a homeomorphism Ψ of ℂ with the required properties. It preserves the orientation, since it has compact support.

If F' is a bounded face of Γ_f, then F' = Ψ(F) for a bounded face F of Γ_0. As B_F ⊂ F and Ψ is the identity on B_F (B_F∩Q = ∅), B_F ⊂ F'. Use (S4). ∎

Loops need no special treatment: for a loop e at v both gates G_e^± lie on ∂P_v and both q_e^± are ends of the star in P_v. Different components of Γ_0 and their nesting are taken care of by the fact that Ψ is the identity outside Q.

## 9. Proof of Theorem 1

Let Γ and M be given and construct Γ_0, û, T as above. Fix N ∈ ℕ so large that Lemma 6 holds, and let η be the number given by Lemma 7 for g = g_N. Let f be the random function and f_N(w) = f(√N w). The event

𝒵 = { sup_{|w|≤T}|f_N(w)−g_N(w)| < η } = { sup_{|z|≤T√N}|f(z)−g_N(z/√N)| < η }

has positive probability, because z ↦ g_N(z/√N) is a polynomial. On 𝒵, f_N has (S0)–(S4). By the almost sure facts, almost surely on 𝒵 all ascending separatrices converge to local maxima. By Proposition 3 the skeleton of U_{f_N} contains the finite subgraph Γ_{f_N} = Ψ(Γ_0), with at least M zeros of f_N in every bounded face. By the reduction in Section 2 it contains the finite subgraph Ψ(Γ_1), which is equivalent to Γ, and every bounded face of Ψ(Γ_1) contains a bounded face of Ψ(Γ_0), hence at least M zeros. The map w ↦ √N w transports this to K_f (Section 1). **Theorem 1 is proved.** ∎

## 10. Proof of Theorem 3

Let N ∈ ℕ be large, as in Section 9. Almost every realisation f of the random function in the event 𝒵 has the following properties: G := f_N satisfies (S0)–(S4), and the ascending separatrices of all s_e(G) converge to local maxima, hence (Lemma 8) to the maxima m_{v(e,±)}(G). Fix one such realisation and call it g; so g is entire and G(w) = g(√N w). Let R = T√N.

**Claim.** There is η' > 0 such that for every entire f with sup_{|z|≤R}|f−g| < η' the function f_N has (S0)–(S4) and the ascending separatrices of all s_e(f_N) converge to the maxima m_{v(e,±)}(f_N).

*Proof.* Consider entire functions φ (in the variable w) with φ → G uniformly on B̄(0,T). By Lemma 7, φ has (S0)–(S4) if it is close to G. Fix a gate, say G_e^+, let Z be the ascending separatrix of s_e(G) through it, and v = v(e,+).

(1) *The exit points converge.* Let Z_φ be the separatrix of s_e(φ) through G_e^+ and q_φ its exit point. By Lemma 5 and its proof, the part of Z_φ in D_e is a graph υ = υ_φ(ξ) over 0 < ξ ≤ ρ/2−x(s_e(φ)), with |υ_φ| ≤ ½ξ and |υ_φ'| ≤ (1.25+0.012)/0.48 < 3. By the Arzelà–Ascoli theorem every sequence φ → G has a subsequence along which these graphs converge uniformly to the graph of a Lipschitz function through s_e(G), and since ∇U_φ → ∇U_G uniformly on D_e, the limit is, for ξ > 0, an integral curve of ∇U_G in the cone of s_e(G) that tends to s_e(G) as ξ ↓ 0. By the stable manifold theorem there is only one such trajectory leaving s_e(G) with ξ > 0, namely Z. So q_φ → q_G.

(2) *Capture.* Let r_6 be as in the proof of Lemma 7: for φ close to G the function U_φ is strictly concave on B̄(m_v(G),r_6), ∇U_φ points strictly inwards on its boundary, and m_v(φ) is its only critical point there. So every ascending trajectory of U_φ that enters this disc stays in it and converges to m_v(φ). The trajectory Z from q_G reaches B(m_v(G),r_6/2) after a finite time τ_1. On [0,τ_1] it has a positive distance from the zeros of G, because U_G is increasing on it. Hence ∇U_φ → ∇U_G in C¹ on a neighbourhood of this compact arc, and by continuous dependence on the initial point and on the vector field the ascending trajectory of U_φ from q_φ is in B(m_v(G),r_6) at time τ_1, if φ is close to G. So it converges to m_v(φ). ∎

By the claim and Proposition 3, for every such f the potential log|f|−½|z|² has in B(0,R) the nondegenerate maxima √N m_v(f_N) and the nondegenerate saddles √N s_e(f_N), both ascending separatrices of each of these saddles converge to such maxima, and the graph formed by them is equivalent to Γ_0, with at least M zeros of f in every bounded face. Selecting the vertices and edges that correspond to Γ_1 gives the statement for Γ. As N runs through all large integers, g, R = T√N and η' depend on N. **Theorem 3 is proved.** ∎

Remark. The function g can be taken arbitrarily close, on B̄(0,R), to the polynomial g_N(z/√N). The passage to a typical g is used only to exclude that a designated separatrix of g ends in one of the many other saddles of P_v, which was not checked for g_N itself.

## 11. Proof of Corollary 2

**Countably many classes.** By Theorem 3 every equivalence class c of finite plane multigraphs has an entire function g_c, R_c ∈ ℕ and η_c > 0 (R may be enlarged) such that every entire f with sup_{|z|≤R_c}|f−g_c| < η_c has, in the sense of Theorem 3, a finite subgraph of class c in B(0,R_c). Suppose there were uncountably many classes. Then uncountably many of them have the same R_c = R', and since the space of entire functions with locally uniform convergence is second countable, there is a nonempty basic open set contained in the sets {sup_{|z|≤R'}|f−g_c| < η_c} for uncountably many c. This open set has positive probability. So with positive probability K_f has, inside B(0,R'), finite subgraphs of uncountably many classes. But almost surely U has only finitely many saddles in B(0,R') (critical points are locally finite), so K_f has only finitely many finite subgraphs contained in B(0,R'). Contradiction.

**One class.** Fix Γ and M, and take g, R, η from Theorem 3. For a ∈ ℂ let f_a(z) = f(z+a)e^{−zā−|a|²/2}. Then |f_a(z)|e^{−|z|²/2} = |f(z+a)|e^{−|z+a|²/2}, so U_{f_a}(z) = U_f(z+a) and K_{f_a} = K_f − a. Let 𝒰_a be the event that there is a unimodular constant θ with sup_{|z|≤R}|θf_a−g| < η. It depends only on the field U_f (which determines f up to a unimodular constant) and 𝒰_a is the translate of 𝒰_0; P(𝒰_0) > 0. By stationarity, ergodicity and the ergodic theorem for the translations by ℂ, almost surely

lim_{S→∞} (πS²)^{−1}·area{a ∈ B(0,S) : 𝒰_a occurs} = P(𝒰_0) > 0.

So almost surely the set {a : 𝒰_a occurs} is unbounded, and we can choose a_1, a_2, … in it with |a_i−a_j| > 2R for i ≠ j. By Theorem 3 applied to θ_if_{a_i} (a unimodular factor does not change U), K_f contains finite subgraphs Γ'_i ⊂ B(a_i,R) equivalent to Γ whose bounded faces contain at least M zeros each. They are pairwise disjoint. Taking the intersection over the countably many classes and over M ∈ ℕ we get Corollary 2. ∎

## 12. Attempts to refute; degenerate cases

- *Is the statement trivially false because of the maximum principle?* No. The only constraint on the large-scale profile û is Δû ≥ −2, and it is satisfied by every smooth profile after multiplication by a small constant. A region enclosed by edges of K must contain zeros (their number is its area divided by π in the variable z), which is no topological restriction. For the graph itself no condition appears, because "finite subgraph" says nothing about the other edges at the chosen vertices. In the construction each P_v contains about cN further saddles, whose separatrices are further edges of K, many of them loops at m_v around single zeros.
- *Loops, multiple edges, isolated vertices, several components, nesting.* A loop is an edge with both gates on the same ∂P_v. Isolated vertices and vertices of degree one are covered by the reduction to degrees ≥ 2: the auxiliary loops are edges of K that are not selected. Nesting is encoded in Γ_0 and is preserved since Ψ = id outside Q. The number of zeros in a bounded face is large because of the fixed disc B_F, also for a face that lies inside a loop or between two parallel edges.
- *The empty edge set, |V| = 1*: there is no bounded face and the claim says that K_f has a vertex.
- *Stability.* Local maxima close to zeros are excluded for all f near g_N by (1.1), not only for g_N. The barrier (S3) uses an upper bound of U only, so zeros on 𝔅 are harmless. The separatrix can pass arbitrarily close to other saddles in P_v; this does not matter for Theorem 1 and is excluded for the typical g of Theorem 3.
- *A cross-check for simple graphs.* If Γ is a simple graph, the circle packing theorem gives an equivalent picture by discs B(c_v,r_v) with disjoint interiors that are tangent exactly for adjacent vertices. The function u = max_v ½(r_v²−|w−c_v|²) is positive exactly in these discs, has its maxima at the c_v, and passes from disc to disc at level 0 exactly through the points of tangency. The corresponding entire function is the exponential sum Σ_v exp(N(w c̄_v − ½|c_v|² + ½r_v²)). This simple picture does not cover loops and parallel edges that enclose other vertices, for which the construction of Section 3 was made.

**Corrections to the statements:** none is necessary. In Theorem 3 the words "and all sufficiently large real N in some unbounded set" can be deleted, since N does not occur afterwards.

## 13. The question on the sheet; literature

**Wording.** I checked the source (arXiv:math/0510654, Section 12.4, "The skeleton topology"): "By the skeleton of the gradient flow we mean the connected planar graph with vertices at local maxima of U and edges corresponding to the boundary curves of the basins. The graph may have multiple edges and loops. Our question is: *Question 12.5. Are there any non-trivial topological restrictions on finite parts of the skeleton that hold almost surely?*" The notion of a "finite part" is not defined there.

**Does Theorem 1 answer it?** In the reading of the sheet, yes, completely: a finite part is a finite subgraph with its embedding in the plane up to orientation preserving homeomorphisms, and every finite plane multigraph occurs, with positive probability by Theorem 1 and almost surely (infinitely often) by Corollary 2. So there is no restriction, and one can even prescribe that all bounded faces contain many zeros. The answer depends on this reading. Theorem 1 gives subgraphs that are in general not induced: in the construction the chosen vertices carry very many further edges of K. If a "finite part" is meant to contain the information that a vertex has no further edges, or that a face of the finite part is a face of K (a basin, with exactly one zero and area π), Theorem 1 says nothing, in agreement with the section "Not claimed".

**In print?** The question is open in the source. Between 00:38 and 00:41 PT, after the proofs had been saved, I looked at arXiv listings (10 queries on gradient flows and critical points of random entire functions) and at the titles of the 62 papers that cite the source in a public citation index. They treat allocation, transport, rigidity, sampling, percolation and critical points; I found no paper that addresses Question 12.5, and none of Theorem 1, Corollary 2 and Theorem 3 in print. I did not run a general web search, because an older public copy of this project might appear in it. So the literature verdict is: apparently not in print; a search of this kind cannot exclude an overlooked source.
