Curated by Paata Ivanisvili

# N068: every finite plane multigraph occurs as a finite part (finite subgraph) of the skeleton

Target `skeleton-configurations`. Constructor A, 21–22 December 2026 (Pacific time).

**Status: PROVED (awaiting hostile audit and blind reconstruction).** Theorem 1: for every finite plane multigraph Γ (loops, multiple edges, isolated vertices and several components allowed), with positive probability the skeleton of the gradient flow of the Gaussian entire function has a finite subgraph equivalent to Γ under an orientation-preserving homeomorphism of the plane; one can also ask for any number of zeros in every bounded face. Corollary 2: almost surely this happens for all Γ simultaneously, infinitely often. The proof is explicit and uses no numerics. **This is the complete answer to the "Precise restatement" of the sheet** (a finite part is a finite subgraph with its embedding): *all* finite plane multigraphs occur, there is no almost sure topological restriction. In the finer reading, where one also records that a vertex has no further edges or that a face is a basin, there *are* restrictions (target `skeleton-topology-2`: no vertex of degree one); that reading is not settled here. See Section 10 for the exact relation, including what I could not prove.

---

## 1. Claims

> **Setting.** f = Σζ_kz^k/√k! is the Gaussian entire function, U_f = log|f| − ½|z|². Trajectories are the integral curves of −∇U_f. Almost surely all zeros of f are simple, all critical points of U_f are nondegenerate (local maxima or saddles) and locally finite, trajectories are bounded, no trajectory joins two saddles, and each of the two *ascending separatrices* σ_1(s), σ_2(s) of a saddle s (the trajectories converging to s as τ → +∞) converges to a local maximum m_i(s) as τ → −∞. The *skeleton* K_f has the local maxima as vertices and the edges e_s = σ_1(s)∪{s}∪σ_2(s), s a saddle, joining m_1(s) and m_2(s).
>
> **Definition.** A *finite plane multigraph* is Γ = (V,E): V ⊂ ℂ finite, nonempty; E a finite set of pairwise disjoint edges in ℂ∖V, each an open arc whose closure is an arc joining two points of V or a Jordan curve containing exactly one point of V (a loop). Edges are assumed piecewise C¹, e.g. polygonal. |Γ| = V∪⋃E; the *faces* are the components of ℂ∖|Γ|. Γ, Γ′ are *equivalent* if an orientation-preserving homeomorphism of ℂ maps V onto V′ and |Γ| onto |Γ′|. A *finite subgraph* of K_f is (V′,E′), V′ a finite nonempty set of local maxima, E′ a finite set of edges e_s with both ends in V′.
>
> **Theorem 1.** For every finite plane multigraph Γ and every M ∈ ℕ, with positive probability K_f has a finite subgraph equivalent to Γ, each bounded face of which contains at least M zeros of f.
>
> **Corollary 2.** Almost surely, for every finite plane multigraph Γ and every M, K_f has infinitely many pairwise disjoint finite subgraphs as in Theorem 1.
>
> **Theorem 3 (deterministic).** For every Γ and M there are an entire function g and R, η > 0 such that for every entire f with sup_{|z|≤R}|f−g| < η: in D(0,R) there are finitely many nondegenerate local maxima and nondegenerate saddles of U_f such that both ascending separatrices of each of these saddles converge (backward in time) to one of these maxima, and the graph formed by them is equivalent to Γ and has at least M zeros of f in each bounded face. (g can be taken of the form g(z) = G_N(z/√N), G_N a polynomial times the exponential of a polynomial, with N arbitrarily large.)

## 2. Claim ledger
| Claim | Tag |
|---|---|
| Theorem 3 | [proved], Sections 3–8 |
| Theorem 1 | [proved] from Theorem 3 and the support of the law of f, Section 9 |
| Corollary 2 | [proved], Section 9 |
| Vertex model, Lemma 3 (checked also in floating point, `code_A/check_vertex_model.py`; not needed) | [proved] |
| Classification of finite parts *with* the information which faces are basins | open; see Section 10 |

**Idea.** Put N zeros per unit area of a macroscopic picture, N → ∞. A potential with zeros of density close to that of the uniform lattice can realise every macroscopic function εu_0 (ε small), because the only constraint is ΔU ≥ −2. Near the graph we need exact control, hence a zero-free neighbourhood, where ΔU = −2 exactly. Such a zero-free thin neighbourhood A of width ~δ is cut out by *gluing with a maximum*: Ψ = max(Ψ_in, Ψ_out) is subharmonic, equals the explicit function Ψ_in near Γ and Ψ_out elsewhere. Along an edge Ψ_in−½|z|² = εφ(t)−(1+½εφ″)n²; at a vertex of degree d the model is −½|ξ|²+(½−ε)Re(1+ξ^d)^{2/d}, whose branch cuts are hidden in the region where Ψ_out is active. The rest is structural stability.

**Notation.** D(z,r) discs; ⟨a,b⟩ = Re(ab̄); C ≥ 1 and c ∈ (0,1] denote constants that may change from line to line and depend only on Γ, on the auxiliary functions chosen in Section 4 and on ε, *never on δ or N*. "For small δ" means for 0 < δ < δ_0 with δ_0 depending on the same data (and on K in Section 6).

## 3. Preparations

### 3.1. Normal form
Γ = (V,E) is in *normal form* with parameter r ∈ (0,1/8] if
- (N0) every vertex v has degree d_v ≥ 2 (a loop counts twice);
- (N1) every edge e has a marked point s_e ∈ e; the closed discs D̄(v,3r) (v ∈ V), D̄(s_e,3r) (e ∈ E) are pairwise disjoint;
- (N2) |Γ|∩D(v,3r) consists of v and the d_v equally spaced radii v+ρe^{i(α_v+2πk/d_v)}, 0 < ρ < 3r, 0 ≤ k < d_v;
- (N3) |Γ|∩D(s_e,3r) is a diameter of this disc;
- (N4) edges are embedded C^∞ curves.

**Lemma 1.** Every finite plane multigraph Γ_0 is a subgraph of a finite plane multigraph Γ_1 with the same vertex set that is equivalent to a multigraph in normal form.
*Proof.* To each vertex of degree 0 or 1 add a small loop at this vertex that does not meet the rest of the graph. Now all degrees are ≥ 2. We may assume that the edges are polygonal: every finite graph embedded in the plane is carried onto a polygonal one by an orientation-preserving homeomorphism of ℂ (tame embedding theorem, a consequence of the Schoenflies theorem; E. E. Moise, *Geometric Topology in Dimensions 2 and 3*, Springer 1977, Chapter 10). Near a vertex v the graph then consists of d straight radii with directions θ_0 < … < θ_{d−1}. Let Θ be an orientation-preserving C^∞ diffeomorphism of the circle with Θ(θ_k) = α+2πk/d, Θ_s = (1−s)id+sΘ (for lifts to ℝ), and let h(v+ρe^{iθ}) = v+ρe^{iΘ_{s(ρ)}(θ)} with a smooth s that is 1 for ρ ≤ ρ_0 and 0 for ρ ≥ 2ρ_0. This is an orientation-preserving homeomorphism of ℂ, a diffeomorphism off v, equal to the identity for ρ ≥ 2ρ_0; it makes the directions near v equally spaced. The same map with d = 2, centred at a corner of a polygonal edge, turns the corner into a straight piece; so all edges become C^∞. After a small isotopy near one interior point of every edge the edge contains a straight segment around that point, which we call s_e. For small r all of (N0)–(N4) hold. ∎

If Γ_1 ⊃ Γ_0 have the same vertices, h is a homeomorphism of ℂ and h(Γ_1) is a finite subgraph of K_f, then so is h(Γ_0). Moreover every bounded face O of h(Γ_0) contains a bounded face of h(Γ_1): O∖|h(Γ_1)| is open and nonempty, and the face of h(Γ_1) through one of its points is connected and disjoint from |h(Γ_0)|, hence contained in O. **So it suffices to prove Theorem 3 for Γ in normal form.** We fix such a Γ and r.

*Coordinates.* Parametrise e by arc length, γ_e : (−ℓ_e^−,ℓ_e^+) → e, γ_e(0) = s_e; the parts t > 0 and t < 0 are the two *half-edges* of e. For a half-edge let ρ = ρ(t) be the distance along e to its end vertex (ρ = ℓ_e^±−|t|). F_e(t,n) = γ_e(t)+n iγ_e′(t) are the Fermi coordinates; the metric is J²dt²+dn², J = 1−κ_e(t)n (κ_e the curvature). For w_0 > 0 let T_e = F_e({(t,n) : ρ > r/2 for both ends, |n| < w_0}). We fix w_0 so small that F_e is a diffeomorphism onto T_e, that J ∈ [½,2], that the sets T_e are pairwise disjoint, that T_e∩D(v,2r) consists of points with ρ < 2r near an end of e at v, and that these points are at angle < π/(2d_v) from the corresponding ray. Where ρ < 3r the curve is a straight ray and (ρ,n) are Cartesian coordinates: |z−v|² = ρ²+n².

### 3.2. The vertex model
For d ≥ 2 let P_d(ξ) = (1+ξ^d)^{2/d}, principal branch, on Ω_d = ℂ∖C_d, C_d = {ξ : ξ^d ∈ (−∞,−1]} for d ≥ 3 and C_2 = ∅ (P_2 = 1+ξ²). For d ≥ 3 the set C_d consists of d half-lines on the bisectors of the *rays* L_k = {arg ξ = 2πk/d}. Let m_d(ξ) = |ξ|²−Re P_d(ξ), μ_d = min(1,1−cos(2π/d)) (> 0 also for d = 2: μ_2 = 1).

**Lemma 3.** (a) P_d is holomorphic in Ω_d, P_d(e^{2πi/d}ξ) = P_d(ξ), P_d(ξ̄) = \overline{P_d(ξ)}.
(b) For x ≥ 0, q(x) := P_d(x) satisfies q(x) ≥ x², 0 ≤ q′(x) ≤ 2x, q″(x) ≥ 0.
(c) There is κ > 0 (depending on d) such that Σ = {x+iη : x ≥ 0, |η| ≤ κ} ⊂ Ω_d, and all derivatives of P_d−ξ² of orders 0,…,3 are bounded on Σ.
(d) If ξ ∈ Ω_d, |ξ| ≥ 2 and ξ_k = e^{−2πik/d}ξ with |arg ξ_k| ≤ π/d, then |P_d(ξ)−ξ_k²| ≤ C_d; hence m_d(ξ) ≥ 2(Im ξ_k)²−C_d.
(e) C_d has an open neighbourhood O_d such that m_d > μ_d/2 on O_d∖C_d.
(f) There is κ′ ∈ (0,1) such that for |ξ| ≤ κ′: m_d(ξ) < 0, and the Hessian of Re P_d is ≤ I if d ≥ 3.
*Proof.* (a) ξ^d+1 ∈ ℂ∖(−∞,0] on Ω_d. (b) With y = x^d/(1+x^d) ∈ [0,1): q′ = 2x^{d−1}(1+x^d)^{2/d−1} = 2xy^{(d−2)/d}, and since y′ = dy(1−y)/x, q″ = 2y^{(d−2)/d}[(d−1)−(d−2)y] ≥ 0. (c) Σ avoids the points with ξ^d = −1, hence C_d, for small κ. For large |ξ| in Σ, P_d(ξ) = ξ²(1+ξ^{−d})^{2/d} (both sides are holomorphic and positive on the positive axis), so P_d−ξ² = (2/d)ξ^{2−d}+… with the corresponding bounds for derivatives; the bounded part of Σ is compact in Ω_d. (d) In the closed sector |arg ξ_k| ≤ π/d, |ξ| ≥ 2, P_d(ξ) = ξ_k²(1+ξ^{−d})^{2/d} and |ξ^{−d}| ≤ ¼; and |ξ|²−Re ξ_k² = 2(Im ξ_k)². (e) For d = 2 nothing is to be proved. Let d ≥ 3. At ξ = se^{iπ(2k+1)/d}, s ≥ 1, the two one-sided limits of P_d are (s^d−1)^{2/d}e^{±2πi/d}, so m_d → s²−(s^d−1)^{2/d}cos(2π/d) ≥ μ_ds² ≥ μ_d (if the cosine is ≥ 0 use (s^d−1)^{2/d} ≤ s²; if it is negative the value is ≥ s²). Near bounded parts of C_d (including the branch points, where P_d → 0) the claim follows by continuity from each side and compactness. For |ξ| ≥ 2 and arg ξ_k close to ±π/d, (d) gives m_d ≥ |ξ|²(1−cos(2arg ξ_k))−C_d, which is > μ_d/2 for |ξ| large. (f) P_d(0) = 1, and for d ≥ 3 P_d″(0) = 0 if d ≥ 3 (P_d = 1+(2/d)ξ^d+…), so |P_d″| ≤ 1 near 0. ∎
(For d = 2: Re P_2 = 1+x²−η², m_2 = 2η²−1.)

## 4. The two potentials
*Along the edges.* Choose φ_e ∈ C^∞ on (−ℓ_e^−,ℓ_e^+) with φ_e(t) = −1+t² for |t| ≤ 2r, φ_e = −ρ² where ρ ≤ 3r, and φ_e′(t) sgn t > 0 for t ≠ 0 (possible, because −1+4r² < −9r²). Choose a smooth cut-off a_e(t) ∈ [0,1], a_e = 1 where ρ ≤ 2r, a_e = 0 where ρ ≥ 3r.
Let N_0 = ⋃_vD(v,r)∪⋃_eT_e, an open neighbourhood of |Γ|, and define w ∈ C^∞(N_0) by
 w = −|z−v|² on D(v,r), w = φ_e(t)−a_e(t)n² on T_e
(consistent on the overlaps, where ρ < 2r, φ_e = −ρ², a_e = 1). Let χ_0 ∈ C_c^∞(N_0) be equal to 1 in a neighbourhood N_1 of |Γ|, 0 ≤ χ_0 ≤ 1. **Fix ε ∈ (0,1/8] with ε|Δ(χ_0w)| ≤ 1 and ε|φ_e″| ≤ 1**, and put
 u_0 = εχ_0w ∈ C_c^∞(ℂ), so that 2+Δu_0 ≥ 1 in ℂ.

*Inner potential.* Let 0 < δ < r/4. For v ∈ V, d = d_v, let ξ = e^{−iα_v}(z−v)/δ and
 u_v(z) = δ²[−½|ξ|²+(½−ε)Re P_d(ξ)] for z ∈ D(v,2r), ξ ∉ C_d. (4.1)
On T_e let u_e = εφ_e(t)−b_e(t)n², b_e = 1+½εφ_e″ ∈ [½,3/2]. Let χ : [0,∞) → [0,1] be smooth and nonincreasing, χ = 1 on [0,5/4], χ = 0 on [7/4,∞), and χ_e(t) = χ(ρ/r). Let C_v be the set of z with ξ ∈ C_d and G = N_0∖⋃_vC_v (open). Define u_1 ∈ C^∞(G) by
 u_1 = u_v on D(v,r)∖C_v, u_1 = u_e+χ_e·(u_v−u_e) on T_e (4.2)
(the last product is 0 where χ_e = 0; where χ_e ≠ 0 the point lies in D(v,2r), at angle < π/(2d_v) from a ray, so u_v is defined. On T_e∩D(v,r) we have ρ < r, so χ_e = 1).

*Facts.* Let θ = εw−u_1 on G.
- (4.3) On D(v,r)∖C_v: θ = (½−ε)δ²m_d(ξ), because εw = −εδ²|ξ|².
- (4.4) On T_e: εw−u_e = β_en², β_e = b_e−εa_e ∈ [3/8,3/2]; and where χ_e ≠ 0 we have a_e = 1 and εw = −ε|z−v|²; so θ = (1−χ_e)β_en²+χ_e(½−ε)δ²m_d(ξ).
- (4.5) Δu_v = −2.
- (4.6) On T_e, Δu_e = J^{−1}∂_t(J^{−1}∂_tu_e)+J^{−1}∂_n(J∂_nu_e) = εφ_e″−2b_e+O(|n|) = −2+O(|n|), with a constant C; and Δu_e = −2 exactly where |t| ≤ 2r or ρ ≤ 3r (there e is straight and φ_e″ and b_e are constant).
- (4.7) Where 5r/4 ≤ ρ ≤ 7r/4 and |n| ≤ Cδ: u_v−u_e = (½−ε)δ²[Re P_d(ξ)−Re ξ_k²] with k the index of the ray, since u_e = −ερ²−(1−ε)n² = −½|z−v|²+(½−ε)δ²Re ξ_k². By P_d(ξ) = ξ_k²(1+ξ^{−d})^{2/d} (|ξ| ≥ r/δ) this function and its derivatives up to order 3 are O(δ²).

**Lemma 4.** Let μ_* = min_vμ_{d_v}, c_2 = μ_*/8, τ = c_2δ², A = {z ∈ G : θ(z) < τ}. For small δ:
(a) Ā is a compact subset of G∩N_1, A ⊂ {dist(z,|Γ|) ≤ Cδ}, |A| ≤ Cδ;
(b) {z : dist(z,|Γ|) < c_3δ} ⊂ A for a constant c_3 > 0;
(c) 2+Δu_1 = 0 on A∩D(v,r) and on A∩D(s_e,2r), and |2+Δu_1| ≤ Cδ on A.
*Proof.* (a) Let z ∈ A∩D(v,r). By (4.3), m_d(ξ) < c_2/(½−ε) ≤ (8/3)c_2 = μ_*/3 < μ_d/2, so ξ ∉ O_d (Lemma 3(e)), and by Lemma 3(d) |ξ| < 2 or |Im ξ_k| ≤ C: z has distance ≤ Cδ from |Γ|. Let z ∈ A∩T_e. By (4.4) θ is a convex combination of β_en² and (½−ε)δ²m_d(ξ), so one of them (with nonzero weight) is < τ, and in both cases |n| ≤ Cδ (in the second case |ξ| ≥ r/(2δ) ≥ 2 and Lemma 3(d) applies with Im ξ_k = ±n/δ). So A ⊂ {dist(z,|Γ|) ≤ Cδ}, which is contained in N_1 for small δ and has area ≤ Cδ. The closure of A does not meet C_v because the preimage of O_d is a neighbourhood of C_v∩D(v,2r) which is disjoint from A∩D(v,r), and T_e has positive distance from C_v.
(b) Let dist(z,|Γ|) < c_3δ. If z ∈ T_e and |n| < c_3δ, or if z ∈ D(v,r) is at distance < c_3δ from the ray k (then Re ξ_k ≥ 0 may be assumed: every point is at angle ≤ π/2 from some ray, and its nearest point of |Γ|∩D(v,3r) lies on such a ray or is v), then with ξ_k = x+iη, x ≥ 0, |η| < c_3 ≤ κ, Lemma 3(b),(c) and the symmetry P_d(ξ̄) = \overline{P_d(ξ)} give m_d(ξ) = m_d(x)+O(η²) ≤ Cη², since m_d(x) = x²−q(x) ≤ 0 and ∂_ηm_d(x) = 0. So θ ≤ C|n|² ≤ Cc_3²δ² < τ if c_3 is small.
(c) On D(v,r) use (4.5). On D(s_e,2r)∩A ⊂ T_e∩{|t| < 2r} we have χ_e = 0 and (4.6). On the rest of A∩T_e: where χ_e = 0, (4.6) and |n| ≤ Cδ; where χ_e = 1, (4.5); where 5r/4 ≤ ρ ≤ 7r/4, Δu_1 = Δu_e+Δ[χ_e(u_v−u_e)] = −2+O(δ²) by (4.6), (4.7). ∎

## 5. Gluing
Let E = 1_A·(2+Δu_1) and p(z) = (1/2π)∫E(a)log|z−a|dA(a). Let
 Ψ = ½|z|²+u_0−τ+(τ−θ)^+·1_G−p. (5.1)

**Lemma 5.** For small δ: (a) p ∈ C¹(ℂ), Δp = E, |∇p| ≤ K_0δ^{3/2} on ℂ, p is harmonic in D(v,r) and in D(s_e,2r), and |D²p| ≤ K_0δ^{3/2} on D(v,r/2) and D(s_e,r), with a constant K_0 independent of δ. (b) Ψ is continuous and subharmonic in ℂ; its Laplacian satisfies ΔΨ ≥ 1_{ℂ∖A}dA; in the open set A, Ψ is harmonic and Ψ−½|z|² = u_1−p.
*Proof.* (a) |∇p(z)| ≤ (1/2π)‖E‖_∞∫_A|z−a|^{−1}dA(a) ≤ ‖E‖_∞(|A|/π)^{1/2} ≤ Cδ·δ^{1/2}, because the integral of |z−a|^{−1} over a set of area |A| is at most its value 2(π|A|)^{1/2} for the disc centred at z. E vanishes on D(v,r) and on D(s_e,2r) by Lemma 4(c), so p is harmonic there, and the bound for D²p follows from the mean value property applied to ∇p.
(b) (τ−θ)^+ is supported in Ā, a compact subset of the open set G, so (τ−θ)^+1_G is continuous on ℂ. In G, Kato's inequality gives Δ(τ−θ)^+ ≥ 1_{θ<τ}Δ(τ−θ) = 1_A(Δu_1−εΔw), and u_0 = εw on A ⊂ N_1. So in the sense of distributions on ℂ
 ΔΨ ≥ 2+Δu_0+1_A(Δu_1−Δu_0)−E = 1_{ℂ∖A}(2+Δu_0) ≥ 1_{ℂ∖A}.
In A, Ψ = ½|z|²+εw−θ−p = ½|z|²+u_1−p and ΔΨ = 2+Δu_1−E = 0. ∎

## 6. The graph of a small perturbation of u_1
Let A′ = {z : dist(z,|Γ|) ≤ ½c_3δ}, a compact subset of A.

**Proposition 6.** For every K ≥ 1 there is δ_0 = δ_0(K) such that for 0 < δ < δ_0 the following holds. Let p̃ ∈ C²(A′) (C² in a neighbourhood) with
 |∇p̃| ≤ Kδ^{3/2} on A′, |D²p̃| ≤ Kδ^{3/2} on A′∩(⋃_vD(v,r/2)∪⋃_eD(s_e,r)), (6.1)
and ũ = u_1−p̃. Then there are nondegenerate local maxima v* (v ∈ V) and nondegenerate saddles s_e* (e ∈ E) of ũ in A′ such that the two trajectories of ż = ∇ũ that leave s_e* (converge to s_e* as time → −∞) stay in A′ and converge to v*, v′*, where v, v′ are the ends of e; the graph Γ_ũ formed by the points v* and the edges {s_e*}∪(these two trajectories) is a finite plane multigraph, and there is an orientation-preserving homeomorphism H of ℂ, equal to the identity off {dist(z,|Γ|) ≤ Cδ}, with H(v) = v* and H(|Γ|) = |Γ_ũ|.

*Proof.* C_K denotes constants that depend also on K. Let κ, κ′ be the minimum over d ∈ {d_v} of the constants of Lemma 3, c_6 = min(κ′,½c_3), ϱ = ¼c_6δ.

**Step 1: vertices.** In D(v,c_6δ) ⊂ A′ the Hessian of u_v is −I+(½−ε)D²Re P_d(ξ) ≤ −2εI (for d ≥ 3 it is ≤ −½I by Lemma 3(f); for d = 2 it is diag(−2ε,−2+2ε)), and ∇u_v(v) = 0. So, for small δ, D²ũ ≤ −εI there and |∇ũ(v)| ≤ Kδ^{3/2}. Therefore ⟨∇ũ(z),z−v⟩ ≤ Kδ^{3/2}|z−v|−ε|z−v|² < 0 for |z−v| > Kδ^{3/2}/ε, so ũ has a maximum over D̄(v,½c_6δ) at an interior point v*, |v*−v| ≤ C_Kδ^{3/2}. It is nondegenerate, it is the only critical point in D(v,c_6δ), and
 ⟨∇ũ(z),z−v*⟩ ≤ −ε|z−v*|² for z ∈ D(v,c_6δ) ⊃ D̄(v*,2ϱ). (6.2)
So a trajectory of ż = ∇ũ that enters D̄(v*,ϱ) stays there, |z−v*| decreases strictly along it, and it converges to v*.

**Step 2: saddles.** On B = {|t| < r, |n| ≤ ½c_3δ} ⊂ D(s_e,2r)∩A′ (Cartesian coordinates) u_1 = u_e = ε(−1+t²)−(1+ε)n². The critical points of ũ in B∩D(s_e,r) are the solutions of (t,n) = (∂_tp̃/(2ε),−∂_np̃/(2+2ε)); for small δ the right-hand side maps the disc of radius C_Kδ^{3/2} around s_e into itself and is a contraction there by (6.1). Let s* = s_e* be the fixed point. D²ũ(s*) = diag(2ε,−2−2ε)+O(Kδ^{3/2}): a nondegenerate saddle. Write z = s*+(x,y). For |x| ≤ r/2, |y| ≤ ¼c_3δ,
 ẋ = 2εx+O(Kδ^{3/2}(|x|+|y|)), ẏ = −(2+2ε)y+O(Kδ^{3/2}(|x|+|y|)). (6.3)
In the cone {x > 0, |y| ≤ x}, ẋ ≥ εx, and on its boundary |y| = x the function x−|y| increases; so trajectories do not leave the cone through |y| = x. The tangent line at s* of the curve of points that converge to s* as time → −∞ (stable manifold theorem) is the eigenline of the positive eigenvalue, which makes an angle O(Kδ^{3/2}) with the t-axis. So one of the two trajectories leaving s*, call it σ_+, starts in this cone; it stays in it, x increases, and from d|y|/dt ≤ −2|y|+C_Kδ^{3/2} (as long as x ≤ r/2) we get |y| ≤ C_Kδ^{3/2}. So σ_+ reaches x = r/4 with |n| ≤ K′δ^{3/2}, K′ = K′(K), and is a graph over the t-axis up to there. The other trajectory σ_− behaves in the same way for x < 0.

**Step 3: along a half-edge.** Consider the half-edge t > 0 of e, with end v (the other one is similar); near v continue the coordinates (t,n) along the straight ray up to ρ = 0. Let S = {0 < t < ℓ_e^+, |n| ≤ c_8δ} with c_8 ≤ min(κ,½c_3). For a suitable constant c_8 and small δ:
 (6.4) ∂_nu_1(t,0) = 0; (6.5) ∂_tu_1(t,0) ≥ c·min(t,ρ); (6.6) ∂_n²u_1 ≤ −½ on S; (6.7) |∂_tu_1(t,n)−∂_tu_1(t,0)| ≤ Cn²/δ on S.
(6.4): u_e is even in n and u_v is symmetric about the ray. (6.5): where ρ ≥ 7r/4, u_1(t,0) = εφ_e(t). Where ρ ≤ 7r/4, u_1(t,0) = −ερ²+(½−ε)χ(ρ/r)[δ²q(ρ/δ)−ρ²] by (4.1), (4.2); the bracket is ≥ 0 and nonincreasing in ρ by Lemma 3(b), and χ ≥ 0 is nonincreasing; so −∂_ρu_1(t,0) ≥ 2ερ. (6.6): at n = 0: where χ_e = 0, ∂_n²u_1 = −2b_e ≤ −1; where ρ ≤ 5r/4, ∂_n²u_1 = −2−∂_ρ²u_v = −1−(½−ε)q″(ρ/δ) ≤ −1; where 5r/4 ≤ ρ ≤ 7r/4, by (4.7) ∂_n²u_1 = −2(1−ε)+O(δ²) ≤ −1. The third derivatives of u_1 are bounded by C on T_e∩{|n| ≤ Cδ} and by C/δ on S∩D(v,r) (by (4.1) and Lemma 3(c)), so ∂_n²u_1 ≤ −1+C|n|/δ ≤ −½ if c_8 is small. (6.7) follows from ∂_n∂_tu_1(t,0) = 0 (by (6.4)) and the same bounds for third derivatives.
In these coordinates ż = ∇ũ reads ṫ = J^{−2}∂_tũ, ṅ = ∂_nũ, with J ∈ [½,2]. Let K′ > 2K be at least as large as in Step 2. By (6.4), (6.6), sgn(n)ṅ ≤ −½|n|+Kδ^{3/2} < 0 at |n| = K′δ^{3/2}; and for |n| ≤ K′δ^{3/2}, by (6.5), (6.7), ṫ ≥ ¼[c·min(t,ρ)−CK′²δ²−2Kδ^{3/2}] > 0 if min(t,ρ) ≥ C_Kδ^{3/2}. So σ_+, once it has reached t ≥ r/8 with |n| ≤ K′δ^{3/2} (Step 2), stays in {|n| ≤ K′δ^{3/2}}, t increases, until ρ < C_Kδ^{3/2}, and then its distance from v* is ≤ C_Kδ^{3/2} < ϱ. Hence it enters D̄(v*,ϱ), and by Step 1 it converges to v*. All this happens in A′.

*Summary.* For every half-edge the corresponding trajectory is, outside D(v*,ϱ), a graph n = ν(t), |ν| ≤ K′δ^{3/2}, over an interval of t; it meets ∂D(v*,ϱ) in exactly one point, and inside D̄(v*,ϱ) the distance to v* decreases strictly to 0. Different trajectories are disjoint, and they do not contain critical points. So Γ_ũ is a finite plane multigraph (its edges are C¹ at s_e* and analytic or C¹ elsewhere).

**Step 4: the homeomorphism.** Let d̂ = max d_v and W = w_2δ with w_2 = c_6 sin(π/d̂)/16. For small δ, C_Kδ^{3/2} < W/4.
*(i)* Let h be the identity off ⋃_vD(v,2ϱ) and h(z) = z+λ(|z−v|)(v*−v) in D(v,2ϱ), λ = 1 on [0,ϱ], linear on [ϱ,2ϱ], λ(2ϱ) = 0. As |v*−v| < ϱ/2, h is a homeomorphism (identity plus a Lipschitz map with constant < 1). It maps D̄(v,ϱ) onto D̄(v*,ϱ) and radii to radii. Outside the discs D(v*,ϱ), h(|Γ|) is in the coordinates of each edge a graph over t with |n| ≤ W/4.
*(ii)* Let Q_e be the set of points F_e(t,n), |n| ≤ W (coordinates continued along the rays), that lie between the two discs D(v*,ϱ), D(v′*,ϱ) at the ends of e and outside their interiors. Since W ≤ ϱ/4 and |v*−v| ≤ W/4, each of these circles meets the strip |n| ≤ W (on the side of e) in an arc that is a graph over n; so Q_e is a closed disc bounded by two curves |n| = W and two circular arcs. The Q_e are pairwise disjoint: near v, two different rays are at angle ≥ 2π/d̂, and at distance ≥ ϱ/2 from v points within W of one ray are not within W of another. Both h(e)∩Q_e and Γ_ũ∩Q_e are cross-cuts of Q_e from one circular arc to the other, inside |n| < W. By the Schoenflies theorem, applied to the two closed discs into which such a cross-cut divides Q_e, there is a homeomorphism of Q_e that is the identity on |n| = W, maps the two circular arcs onto themselves and h(e)∩Q_e onto Γ_ũ∩Q_e. Do this for every e. On every circle ∂D(v*,ϱ) this defines a homeomorphism β_v (the identity off the Q_e); extend it radially, v*+ϱ′e^{iθ} ↦ v*+ϱ′e^{iβ_v(θ)}, 0 ≤ ϱ′ ≤ ϱ, to the disc, and by the identity to the rest of the plane. The result H_2 is a homeomorphism of ℂ, and H_2(h(|Γ|)) coincides with |Γ_ũ| outside the discs D(v*,ϱ) and consists of d_v radii in D̄(v*,ϱ) with the same end points on the circle as Γ_ũ.
*(iii)* In D̄(v*,ϱ), Γ_ũ consists of v* and d_v curves which in polar coordinates are θ = θ_k(ϱ′), 0 < ϱ′ ≤ ϱ, with continuous θ_k (|z−v*| is strictly monotone along them); for every ϱ′ the points θ_0(ϱ′),…,θ_{d−1}(ϱ′) are different and keep their cyclic order. Let Θ_{ϱ′} be the piecewise linear homeomorphism of the circle that maps θ_k(ϱ) to θ_k(ϱ′), depending continuously on ϱ′, Θ_ϱ = id. Then v*+ϱ′e^{iθ} ↦ v*+ϱ′e^{iΘ_{ϱ′}(θ)}, v* ↦ v*, is a homeomorphism of the disc, the identity on its boundary, that maps the radii onto the curves. Let H_3 be the resulting homeomorphism of ℂ.
H = H_3∘H_2∘h has the required properties; it is the identity near ∞, hence orientation-preserving. ∎

## 7. Zeros instead of a density
Let δ be fixed, so small that Lemmas 4, 5 hold and Proposition 6 holds with K = 2K_0. Choose R_1 with supp u_0∪Ā ⊂ D(0,R_1/2). Let μ = (1/2π)ΔΨ, a positive measure, finite on D = D(0,R_1), with μ(A) = 0 and μ ≥ (1/2π)1_{ℂ∖A}dA. By Riesz's theorem Ψ = ∫_Dlog|z−a|dμ(a)+Re Q(z) in D, Q holomorphic in D. Let m = μ(D) > 0.

**Lemma 7.** For j ∈ ℕ put N_j = j/m. There are entire functions G_j (a polynomial of degree j times the exponential of a polynomial), without zeros in A, such that u^{(j)}(z) := N_j^{−1}log|G_j(z)|−½|z|² converges to u_1−p in C²(A′) as j → ∞; and if O is an open disc with Ō ⊂ D and |O∖Ā| > 0, |∂O|_μ = 0, then the number of zeros of G_j in O tends to ∞.
*Proof.* Choose points a_1^{(j)},…,a_j^{(j)} in D∖A such that j^{−1}Σ_iδ_{a_i^{(j)}} → μ/m weakly as measures on D̄ (for instance, almost every sample of independent points with law μ/m, which gives no mass to A, works). Let Q_j be a polynomial with |Q−Q_j| ≤ (jN_j)^{−1} on D(0,R_1/2), and G_j(z) = e^{N_jQ_j(z)}Π_i(z−a_i^{(j)}). For z in a compact neighbourhood of A′ in A the functions a ↦ log|z−a|, a ∈ D̄∖A, are uniformly bounded and equicontinuous, uniformly in z; so N_j^{−1}Σ_ilog|z−a_i^{(j)}| = m·j^{−1}Σ_ilog|z−a_i^{(j)}| → ∫log|z−a|dμ(a) uniformly there. Hence N_j^{−1}log|G_j| → Ψ uniformly on this neighbourhood; these functions are harmonic there, so the convergence holds in C²(A′), and Ψ−½|z|² = u_1−p on A. Finally μ(O) ≥ |O∖Ā|/2π > 0 and the number of zeros in O is j(μ(O)/m+o(1)). ∎

## 8. Proof of Theorem 3
Γ is in normal form. For each bounded face O of Γ choose an open disc O′ with Ō′ ⊂ O∩D, disjoint from {dist(z,|Γ|) ≤ Cδ} (the set outside which H is the identity; decrease δ if necessary; a bounded face lies in D for R_1 large) and with μ(∂O′) = 0. By Lemma 5(a) and Lemma 7, for large j the function p̃_j = u_1−u^{(j)} satisfies (6.1) with K = (3/2)K_0 (note p̃_j → p in C²(A′)), and G_j has at least M zeros in each O′ and none on ∂O′ (for the last point change O′ slightly, for the fixed j). Fix such a j, write N = N_j, G = G_j, and let g(z) = G(z/√N). Let R = R_1√N.
Let f be entire with sup_{|z|≤R}|f−g| < η, and F(z) = f(√Nz), so |F−G| < η on D̄(0,R_1). G has no zeros on a compact neighbourhood of A′; so for small η, F has none there and u_F := N^{−1}log|F|−½|z|² is as close as we like to u^{(j)} in C²(A′) (Cauchy's estimates). So for small η, u_1−u_F satisfies (6.1) with K = 2K_0, and by Rouché's theorem F has at least M zeros in each O′. Proposition 6 applies to ũ = u_F: it gives the graph Γ_{u_F} ⊂ A′, equivalent to Γ by H. For a bounded face O of Γ, H(O) is the corresponding face of Γ_{u_F}, and O′ = H(O′) ⊂ H(O).
Now N·u_F(z/√N) = log|f(z)|−½|z|² = U_f(z). So the dilation z ↦ √Nz maps the critical points of u_F, their types and the trajectories of ∇u_F to those of U_f (up to the speed). The trajectories of ż = ∇u_F that leave the saddle s_e* and converge to the maxima v*, v′* become, with time reversed, the ascending separatrices of the saddle √Ns_e* of U_f, which converge backward in time to the local maxima √Nv*, √Nv′*. So √NΓ_{u_F} has all the properties claimed in Theorem 3. By Lemma 1 and the remark after it, Theorem 3 follows for every Γ. ∎

## 9. Proof of Theorem 1 and Corollary 2
**Theorem 1.** Let g, R, η be as in Theorem 3. The event {sup_{|z|≤R}|f−g| < η} has positive probability (write g = Σg_kz^k/√k!; the tails Σ_{k>n}(|ζ_k|+|g_k|)R^k/√k! are < η/2 with probability ≥ ½ for n large, and independently |ζ_k−g_k| is small for k ≤ n with positive probability). On this event, intersected with the almost sure event on which K_f is defined, the graph found in Theorem 3 consists of local maxima of U_f and of edges e_s of K_f with both ends among these maxima: it is a finite subgraph of K_f, equivalent to Γ, with at least M zeros in every bounded face. ∎

**Corollary 2.** There are countably many equivalence classes of finite plane multigraphs (each contains a polygonal one with rational vertices), so it suffices to fix Γ and M. Let 𝓔 = ⋃_{|λ|=1}λ{f entire : sup_{|z|≤R}|f−g| < η}, an open set of entire functions, invariant under unimodular factors, with P(f ∈ 𝓔) > 0. U_{λf} = U_f, so for f ∈ 𝓔 (outside a null set) K_f has a subgraph as in Theorem 1 inside D(0,R). Let T_wf(z) = f(z+w)e^{−zw̄−|w|²/2}, |w| > 2R; T_w preserves the law of f, U_{T_wf} = U_f(·+w), and T_w^kf is a unimodular multiple of T_{kw}f ([NSV], Section 2). T_w is mixing: f and T_w^kf are jointly circular Gaussian with covariances E f(z)\overline{T_{kw}f(ζ)} → 0 locally uniformly as k → ∞, so P(f ∈ B_1, T_w^kf ∈ B_2) → P(B_1)P(B_2) for cylinder sets and then for all Borel sets B_1, B_2. By Birkhoff's theorem almost surely T_{kw}f ∈ 𝓔 for infinitely many k ∈ ℕ, i.e. K_f has a subgraph as in Theorem 1 inside D(kw,R) for infinitely many k; these discs are disjoint. ∎

## 10. Match with the sheet; what remains
**Verbatim question.** "By the *skeleton* of the gradient flow we mean the connected planar graph with vertices at local maxima of U and edges corresponding to the boundary curves of the basins. The graph may have multiple edges and loops. Our question is: Are there any non-trivial topological restrictions on finite parts of the skeleton that hold almost surely?"
**Sheet, precise restatement.** "A *finite part* of 𝒮 is a finite subgraph together with its embedding in the plane, considered up to orientation-preserving homeomorphisms of ℂ. Describe the finite embedded plane multigraphs (loops and multiple edges allowed) that occur as finite parts of 𝒮 with positive probability."
- *In this reading the problem is completely solved: all of them occur (Theorem 1), so there is no restriction at all, trivial or not.*
- *Finer reading 1: vertices with all their edges.* If one also records that some vertices have no further edges in K, there is a restriction: no vertex has degree one (target `skeleton-topology-2`, Theorem 2; under review). Theorem 1 says nothing about this reading, because the subgraph it produces has further edges of K at its vertices, and nothing is known about them.
- *Finer reading 2: patches with marked faces* (`paper/skeleton-topology`: some bounded faces are marked and must be basins, i.e. contain exactly one zero and no further edge). Here Theorem 1 gives nothing either: it makes the number of zeros in the bounded faces large. The proposed statement "a patch occurs if and only if it has no vertex of degree one" is **neither proved nor refuted here**. What I tried and learned:
 1. *Where the flexibility stops.* The construction needs many zeros in every bounded face. In a marked face there is exactly one zero, the potential in it is the solution of a Neumann problem determined by the shape of the face and the position of the zero, and closed curves in the graph impose a genuine matching condition. Splitting a multiple zero by a polynomial (Newtonian graphs) realises all patches in which every marked face receives flux from the outer boundary, but not, for example, vertices of degree two or deeply nested faces.
 2. *The smallest test case* is the balloon: an isthmus inside a marked face whose other end carries a loop around a second marked face, i.e. a loop saddle whose bulb contains exactly one zero. For the conformal map Φ of the disc onto the bulb this is a finite-dimensional-looking extremal problem (maximise the normal second derivative of the potential at the saddle under the condition that it is monotone on the two boundary arcs). [numerical] For polynomials Φ of degree ≤ 10 (injectivity not imposed) no solution was found for one zero, while there are solutions for two, three and four zeros; a relaxed (semidefinite) version of the problem for one zero is infeasible for degree ≤ 14 but becomes feasible near degree 24 when the angle of the bulb at its zero is close to 2π. So no conclusion about the balloon can be drawn from these computations.
- *Smallest missing statement for reading 2:* decide whether a loop saddle whose bulb contains exactly one zero exists for some entire function.

**Consistency with Theorem 2 of `skeleton-topology-2`.** A pendant edge may occur in the subgraph Γ′ of Theorem 1; its end vertex then has further edges in K_f. In our construction this is visible: we first add a loop at every vertex of degree ≤ 1 (Lemma 1).

## 11. Edge cases and sanity checks
1. Γ = one isolated vertex: Lemma 1 adds a loop; the result is a maximum with a loop, d = 2.
2. Degree 2: the model is −εt²−(1−ε)n² (plus a constant), exact, no cuts.
3. The condition ΔU ≥ −2 is the only constraint used outside A, and ΔU = −2 the only one inside; the trace of the Hessian at v* is −2 (e.g. −I for d ≥ 3) and at s_e* is 2ε−(2+2ε) = −2.
4. Flux check: along a cycle of Γ_ũ the normal derivative of the potential vanishes, so a bounded face of √NΓ_ũ has area π·(number of zeros in it): consistent with N·(area of the face)/π zeros in the macroscopic picture (Section 7), in particular with large numbers of zeros, never with 0.
5. Large degrees d: μ_d ~ 2π²/d² → 0, so the constant c_2 depends on the largest degree; harmless, since Γ is fixed.
6. Heights: all vertices have ũ ≈ 0 and all saddles ũ ≈ −ε; no compatibility condition on heights arises (loops and cycles are allowed), because φ_e has the same end values on all edges.

## 12. Literature and novelty
*Read:* F. Nazarov, M. Sodin, A. Volberg, Geom. Funct. Anal. 17 (2007) 887–935 (arXiv:math/0510654v3, Introduction, Sections 2, 7, 12); the project's papers `paper/skeleton-topology`, `paper/gef-basins` and the target `skeleton-topology-2` (constructor file). *Method:* approximation of subharmonic functions by logarithms of moduli of entire functions with prescribed zero-free regions, gluing of subharmonic functions by a maximum, and realisation of local patterns by functions in the support of a Gaussian law are standard tools (for nodal sets of random functions: Enciso–Peralta-Salas, Gayet–Welschinger, Sarnak–Wigman, Canzani–Sarnak); the combination and the vertex model are, as far as I can tell, new. *Searches:* the literature sweeps of 6 and 21 December 2026 recorded on the sheet and in `catalog/recheck/sweep2_C1.md` found no paper on the realisability of finite configurations; no further search changed this. *Verdict:* Theorems 1, 3 and Corollary 2: NEW AS FAR AS WE CAN TELL.

## 13. Steps an auditor should attack hardest
1. Lemma 3(e) and Lemma 4(a): that A stays away from the cuts C_v, so that (τ−θ)^+1_G is continuous on ℂ.
2. (5.1)–Lemma 5(b): the signs in Kato's inequality, and the subtraction of p.
3. The size of ∇p (δ^{3/2}) against the width of A (δ): this is what keeps the perturbed separatrices in the zero-free region.
4. (6.5) and (6.6) in the gluing zone 5r/4 ≤ ρ ≤ 7r/4 and near the vertex.
5. Step 4 of Proposition 6 (the homeomorphism; loops; several edges at one vertex).
6. Lemma 7: N_j = j/m is not an integer in general; the zeros must lie outside A.

## 14. Proposed sheet text
```latex
\textbf{Answer to the precise restatement: all of them.} For every finite plane multigraph $\Gamma$ (loops, multiple edges, isolated
vertices and several components allowed) the skeleton $\mathcal S$ has, with positive probability, a finite subgraph that is the image of $\Gamma$
under an orientation-preserving homeomorphism of $\mathbb C$, and almost surely this happens for all $\Gamma$ simultaneously, infinitely often;
moreover the bounded faces of the subgraph can be required to contain arbitrarily many zeros. So finite subgraphs of the skeleton obey no
almost sure topological restriction. Restrictions appear only if one also records which edges are missing: almost surely no vertex of $\mathcal S$
has degree one.

\emph{Proof in brief.} Rescale so that the zeros have density $N/\pi$, $N\to\infty$. A function $u$ on the plane is, up to a small error off the zeros,
of the form $N^{-1}\log|G_N|-\frac12|z|^2$ with an entire function $G_N$ as soon as $\Delta u\ge-2$, and near a given compact set the approximation holds in $C^2$ if
$\Delta u=-2$ there. Let $\Gamma$ have smooth edges that leave each vertex in equally spaced directions. Near an edge with arc length $t$ and normal coordinate $n$ let
$u_{\rm in}=\varepsilon\varphi(t)-(1+\frac12\varepsilon\varphi'')n^2$, where $\varphi$ increases from the middle of the edge to its ends, and near a vertex of degree $d$ let
$u_{\rm in}=\delta^2\bigl(-\frac12|\xi|^2+(\frac12-\varepsilon)\,\mathrm{Re}\,(1+\xi^d)^{2/d}\bigr)$, $\xi=(z-v)/\delta$. The function
$u=\max(u_{\rm in},\varepsilon u_0-c\delta^2)$, with $u_0$ smooth and equal to $\varphi$ on $\Gamma$, satisfies $\Delta u\ge-2$ up to a correction whose gradient is
$O(\delta^{3/2})$; it equals $u_{\rm in}$ in a neighbourhood of $\Gamma$ of width $\asymp\delta$, the branch cuts of the vertex model lie outside this
neighbourhood, and there its maxima, saddles and ascending separatrices form a graph equivalent to $\Gamma$. This is stable under small
perturbations, and the Gaussian entire function approximates every entire function with positive probability.

\emph{Still open:} which configurations of basins (patches with marked faces) occur; for example, whether there is a loop saddle whose bulb contains exactly one zero.
```

## 15. Errata after the audit (22 December 2026, 01:10 PT)

From `audit_hostile_A.md`, Section 3 (F1–F7), and `constructor_A2.md`. Only item 1 concerns the proof; Sections 1–14 above are unchanged.

1. *(F1; Section 4, "Inner potential": definition of the cuts.)* Replace "Let C_v be the set of z with ξ ∈ C_d" by
 **C_v = {z ∈ D(v,2r) : ξ ∈ C_d}, ξ = e^{−iα_v}(z−v)/δ, d = d_v.**
 As printed, C_v consists of half-lines that run to infinity and may cross other edges and other discs. Then G would not contain |Γ|, and "T_e has positive distance from C_v" (proof of Lemma 4(a)) would be false. With the correction C_v∩N_0 ⊂ D(v,r), because T_e∩D(v,2r) lies at angle < π/(2d_v) from the rays and C_v lies on their bisectors. So C_v∩N_0 is closed in N_0, G = N_0∖⋃C_v is open and contains |Γ|, and (4.2)–(4.7), Lemma 4, Lemma 5 and everything after them hold as written.
2. *(F7; Section 8: order of the choices.)* Choose the discs O′ with Ō′ ⊂ O first; they depend only on Γ. Then choose R_1, then δ so small that the discs O′ do not meet {dist(z,|Γ|) ≤ Cδ}. After that only their radii are decreased slightly, first (for the fixed δ) so that μ(∂O′) = 0, then (for the fixed j) so that G_j has no zero on ∂O′.
3. *(F2; status paragraph, Sections 10 and 14: which question is answered.)* The "Precise restatement" quoted in Section 10 was the project's own text. On 22 December, 00:13 PT, it was replaced on the sheet: a finite part is now a finite set of basins, marked, with the graph formed by their boundaries. The former text is kept there as a weaker version of the question. So: Theorem 1 and Corollary 2 answer completely the version for *finite subgraphs without marked faces*, and only this version.
4. *(F2; Section 10, reading 1.)* `skeleton-topology-2` is verified, not "under review": almost surely every vertex of K has degree at least two. If one records for some vertices that all their edges are shown, there is a restriction.
5. *(F3; status paragraph.)* "Any number of zeros in every bounded face" means: at least M zeros, for any given M. Exact numbers are not prescribed.
6. *(F4.)* The subgraph is not claimed to be induced: K_f may have further edges, also loops, between its vertices.
7. *(F5; Section 12: literature to be cited.)* (i) H. Th. Jongen, P. Jonker, F. Twilt, J. Combin. Theory Ser. B 51 (1991), 256–270, Theorems A and B: the graphs that occur for the flow of log|h|, h rational, without the term −½|z|²; for polynomials M. Shub, D. Tischler, R. F. Williams, SIAM J. Math. Anal. 19 (1988), 246–256; for elliptic functions G. F. Helminck, F. Twilt, Eur. J. Math. 3 (2017), 691–727. (ii) D. Auroux, D. Gayet, J.-P. Mohsen, Math. Ann. 321 (2001), 739–754, Section 3.5, Proposition 2: the skeleton of a holomorphic section can be forced into a small neighbourhood of a given isotropic submanifold; no graphs, no random sections. (iii) The same statement as Theorem 1 was proved separately, by another method, in `skeleton-topology-2/audit_hostile_A.md`, §7.
8. *(F6; Section 10, reading 2.)* The sentence on Newtonian graphs is a heuristic remark (see `constructor_A2.md`); the references for that flow are those of item 7(i). The "smallest missing statement", a loop saddle whose bulb contains exactly one zero, is claimed to be settled by an explicit example in `skeleton-topology-2/audit_hostile_A.md`, §6.3; a second reading of that example is pending.
9. *(Section 14.)* The proposed text was not used. The sheet has Theorem D, "finite subgraphs without marked faces".
