Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) of `blind_statements_A.md`, target `spherical-harmonics-count-upper` (N089)

Statements file: md5 ecba85f2b32b64f30466d7c84fecd2fd. Started 05:59 PT, 22 December 2026; first version 06:03 PT; complete proofs 06:10 PT.
Opened in the target folder: only `blind_statements_A.md`. The hints (level 2) were **not** used. No paper or target on the number of nodal domains of spherical harmonics was opened. No literature search before the proofs were written down.

## 1. Verdicts

| Claim | Verdict | Level | Remarks |
|---|---|---|---|
| Theorem 1: N(f) ≤ H¹(Z(f))/(2π sin θ_n) ≤ n/sin θ_n | **VALID** | 1 | every component of Z(f) has length ≥ 2π sin θ_n; total length ≤ 2πn |
| Theorem 1: n odd ⇒ N odd, N ≤ 1+(n−1)/sin θ_n | **VALID** | 1 | exactly one antipodally symmetric component, of length ≥ 2π; the second bound also holds for even n when N is odd |
| Theorem 1: κ_N ≤ 1/j_1 | **VALID** | 1 | |
| Corollary 2 (a), (b), (c) | **VALID** | 1 | |
| Theorem 3 (a) | **VALID** | 1 | compactness, with a doubling lemma (Lemma 7) that is proved here |
| Theorem 3 (b) | **VALID** | 1 | |
| Theorem 4 (a) | **VALID** | 1 | |
| Theorem 4 (b) | **VALID** | 1 | the last term can be halved: N(f) ≤ λ²\|T\|/(4πj_1) + λ\|T\|/(2s) |

No correction of the statements is needed.

## 2. Conventions and imported theorems

S^d ⊂ ℝ^{d+1} is the unit sphere, d ≥ 2, |·| the d-dimensional measure, B(p,r) the open geodesic ball, |B(r)| its measure. f is a real spherical harmonic of degree n ≥ 1, f ≠ 0; so f is the restriction of a harmonic homogeneous polynomial of degree n, −Δf = μf with μ = n(n+d−1), and f is real-analytic. Z = Z(f). *Nodal domain*: component of S^d∖Z. For d = 2 the number θ_n is the radius of the ball with first Dirichlet eigenvalue n(n+1), because P_n(cos θ) > 0 on [0,θ_n) and P_n(cos θ_n) = 0. In general let θ_n = θ_{n,d} be the radius of the ball with first Dirichlet eigenvalue n(n+d−1). A hemisphere has the first eigenvalue d (eigenfunction x_{d+1}), so θ_n ≤ π/2. Put V_n = |B(θ_n)|; for d = 2, A_n = V_n = 2π(1−cos θ_n) and (2π sin θ_n)² = A_n(4π−A_n).

(I1) *Isoperimetric inequality on S^d* (Lévy, Schmidt). If E ⊂ S^d has finite perimeter and |E| = |B(r)|, then P(E) ≥ P(B(r)) = |S^{d−1}| sin^{d−1} r. Since sin is increasing on [0,π/2] and symmetric about π/2: if t ≤ π/2 and |B(t)| ≤ |E| ≤ |S^d|−|B(t)|, then P(E) ≥ |S^{d−1}| sin^{d−1} t. For d = 2: P(E)² ≥ |E|(4π−|E|).
(I2) *Isoperimetric inequality in ℝ²* (De Giorgi). For E ⊂ ℝ² of finite measure and perimeter P(E)² ≥ 4π|E|, with equality only if E is a disc up to a null set.
(I3) *Federer.* If U is open and H^{d−1}(∂U) < ∞, then U has finite perimeter and P(U) ≤ H^{d−1}(∂U).
(I4) *Pólya–Szegő inequality* on S^d and in ℝ²: if u ≥ 0 is Lipschitz (with compact support in ℝ²) and |{u>0}| < |S^d|, then its spherically symmetric decreasing rearrangement u* satisfies ∫|∇u*|² ≤ ∫|∇u|² and ∫u*² = ∫u². (It follows from (I1), (I2) and the coarea formula.)
(I5) *Crofton formula on S^d.* If Σ ⊂ S^d is rectifiable of dimension d−1 with H^{d−1}(Σ) < ∞ and C is a great circle, then ∫_{O(d+1)} #(Σ∩gC) dg = 2H^{d−1}(Σ)/|S^{d−1}|, dg the Haar probability measure (the constant is checked with Σ = equator). For d = 2: H¹(Σ) = π·(mean number of points of Σ on a random great circle).
(I6) A real algebraic set has finitely many components (Whitney). It is a finite union of real-analytic manifolds. A compact one of dimension ≤ d−1 is rectifiable and has finite H^{d−1}-measure. Z(f) is such a set because f ≢ 0 is analytic.
(I7) *Compactness of sets of finite perimeter*: sets E_k in a fixed ball of ℝ² with bounded perimeters have a subsequence that converges in L¹, and P(E) ≤ liminf P(E_k) for the limit.

## 3. Basic lemmas

**Lemma 1 (local structure, d = 2; also for −Δf = λ²f on a flat torus).** Let f(x) = 0. Then f vanishes at x to a finite order k ≥ 1, and near x the set Z(f) consists of 2k analytic arcs that start at x with equal angles π/k; f changes sign across each arc. So singular zeros (k ≥ 2) are isolated, Sing(f) is finite, each component K of Z(f) is a finite connected graph (possibly a circle) in which every vertex has even degree ≥ 2, and K contains a simple closed curve. A graph with these degrees contains a cycle.
*Proof.* Take isothermal coordinates (stereographic, or flat) z = re^{iφ} at x, where Δ = ϱ^{−1}(∂_1²+∂_2²). By analyticity and connectedness f has a finite order k; f(x) = 0 gives k ≥ 1. The terms of lowest degree in Δ_0 f = −μϱf show that the leading homogeneous part P of f is harmonic, so P = ar^k cos(kφ−α), a ≠ 0. The function r^{−k}f is analytic in (r,φ) near r = 0 and equals a cos(kφ−α) for r = 0, which has 2k simple zeros. The implicit function theorem gives the claim. Compactness gives finiteness. ∎

**Lemma 2 (separation).** Let d ≥ 2 and K a component of Z. Let V be a connected open neighbourhood of K with V∩Z = K. Then the inclusion V∖K → S^d∖K induces a bijection between the components of V∖K and of S^d∖K, and there are at least two of them.
*Proof.* V exists: by (I6) K has positive distance δ from Z∖K, and the δ/2-neighbourhood of the connected set K is connected. Near x ∈ K the function f takes both signs: if f ≥ 0 near x, then −Δf = μf ≥ 0 there and f has an interior minimum 0, so f ≡ 0 by the strong maximum principle and analyticity. V∖K does not meet Z, so it has at least two components (f > 0 and f < 0). The Mayer–Vietoris sequence for S^d = V ∪ (S^d∖K), with H_1(S^d) = 0 because d ≥ 2, gives H̃_0(V∖K) ≅ H̃_0(V)⊕H̃_0(S^d∖K) = H̃_0(S^d∖K). ∎

**Lemma 3 (volume).** Let W ⊂ S^d be open, nonempty, with ∂W ⊂ Z. Then |W| ≥ V_n.
*Proof.* f ≢ 0 on W. Let x ∈ W with f(x) ≠ 0 and Ω the nodal domain containing x. Ω is connected and does not meet ∂W, so Ω ⊂ W. The function u = |f|1_Ω is Lipschitz, because f = 0 on ∂Ω. Testing −Δf = μf with u gives ∫|∇u|² = μ∫u². By (I4), λ_1(B(r)) ≤ μ = λ_1(B(θ_n)) for the ball with |B(r)| = |Ω|. As λ_1(B(r)) is strictly decreasing in r, r ≥ θ_n and |W| ≥ |Ω| ≥ V_n. ∎

**Lemma 4.** Every component K of Z satisfies H^{d−1}(K) ≥ |S^{d−1}| sin^{d−1} θ_n.
*Proof.* By Lemma 2, S^d∖K has two components U, U′. Their boundaries lie in K, so |U|, |U′| ≥ V_n by Lemma 3, hence V_n ≤ |U| ≤ |S^d|−V_n. By (I3) and (I1), H^{d−1}(K) ≥ H^{d−1}(∂U) ≥ P(U) ≥ |S^{d−1}| sin^{d−1} θ_n. ∎

**Lemma 5.** H^{d−1}(Z) ≤ n|S^{d−1}|.
*Proof.* On a great circle f is a trigonometric polynomial of degree ≤ n. So it has at most 2n zeros or vanishes identically. The set of great circles contained in Z has measure zero, because otherwise Z would have positive d-dimensional measure (Fubini). By (I5), H^{d−1}(Z) ≤ ½|S^{d−1}|·2n. ∎

**Lemma 6 (tree; d = 2).** Let Γ be the bipartite graph whose vertices are the components K of Z and the nodal domains Ω, with an edge between K and Ω if the closure of Ω meets K. Γ is a finite tree.
*Proof.* Let K, V be as in Lemma 2. Each component of V∖K lies in one nodal domain, and its closure meets K (V is connected). A nodal domain whose closure meets K contains a component of V∖K. By Lemma 2 the neighbours of K in Γ correspond one to one to the components U of S²∖K, and the neighbour belonging to U lies in U.
*No cycles.* If Ω and K′ ≠ K are adjacent, then Ω∪K′ is connected and disjoint from K, so it lies in one component of S²∖K. So a path in Γ that avoids K stays in one component of S²∖K and cannot join two different neighbours of K. Hence no cycle passes through K. Every cycle of a bipartite graph contains a vertex of the type K.
*Connected.* Let Γ_1 be a component of Γ, X_1 the union of the closures of its nodal domains, X_2 the union of the closures of the other nodal domains. Both are closed and X_1∪X_2 = S² (Z has no interior). If x ∈ X_1∩X_2, then x ∈ Z, say x ∈ K, and K is adjacent to domains of both groups, a contradiction. So X_2 = ∅. ∎

## 4. Theorem 1

*First bound.* By Lemmas 4 and 5 (d = 2, |S¹| = 2π), 2π sin θ_n·N(f) ≤ Σ_K H¹(K) = H¹(Z) ≤ 2πn. This holds for all f ≠ 0, singular or not.

*n odd.* Let σ(x) = −x. Then f∘σ = −f, so σ maps Z to itself and acts on Γ by an automorphism that preserves the type of the vertices. The centre of the finite tree Γ is a vertex or an edge. An edge has endpoints of different types, so σ fixes a vertex in both cases. σ maps a nodal domain on which f > 0 to one on which f < 0, so σ fixes no nodal domain. So σ fixes some component K_0 of Z. If σ fixed two different components, it would fix every vertex of the path between them, in particular a nodal domain, a contradiction. So K_0 is the only component with K_0 = −K_0, and the others come in pairs {K,−K}. Hence N(f) is odd.

*Length of K_0.* Let K_0 = −K_0 be connected. Every great circle C meets K_0: let x ∈ K_0∖C; then −x lies in the other open hemisphere bounded by C, and K_0 is connected. K_0∩C is symmetric, so it has at least two points. By (I5), H¹(K_0) ≥ 2π.

With Lemma 4 for the other components, 2π + (N−1)·2π sin θ_n ≤ H¹(Z) ≤ 2πn, that is, N ≤ 1+(n−1)/sin θ_n.

*The limit.* Let v = (sin θ)^{1/2}P_n(cos θ) and w = θ^{1/2}J_0(νθ). They satisfy v″+(ν_n²+1/(4 sin²θ))v = 0 with ν_n = n+½, and w″+(ν²+1/(4θ²))w = 0. The function 1/sin²θ−1/θ² has positive Taylor coefficients at 0, so it increases on (0,π/2], from 1/3 to 1−4/π² < 0.596. Sturm's comparison (the Wronskian v′w−vw′ tends to 0 at 0) with ν = ν_n and with ν² = ν_n²+0.149 gives
  j_1/((n+½)²+0.149)^{1/2} ≤ θ_n ≤ j_1/(n+½). (4.1)
So nθ_n → j_1 and n^{−2}N(f) ≤ 1/(n sin θ_n) → 1/j_1 = 0.4158…, that is, κ_N ≤ 1/j_1. ∎

*Remark.* If n is even and N(f) is odd, the involution K ↦ −K on the components has a fixed point, so N(f) ≤ 1+(n−1)/sin θ_n holds in this case as well.

## 5. Corollary 2

**(a)** κ_N ≤ 1/j_1 < ½. For 1 ≤ m ≤ n the function P_n^m(cos θ)cos(mφ) has 2m(n−m+1) nodal domains, because the m-th derivative of P_n has n−m simple zeros in (−1,1). With m = n/2 for even n and m = (n+1)/2 for odd n this number is M_n. So max D ≥ M_n and κ_D ≥ ½.

**(b)** *Non-singular f.* By Lemma 1, Z is a disjoint union of N(f) simple closed curves, so D(f) = N(f)+1 ≤ 1+n/sin θ_n. Let n ≥ 2. By (4.1), θ_n ≥ j_1/(n+0.53), and θ_n ≤ θ_2 (the first eigenvalue of a ball decreases with the radius). As sin θ/θ decreases, sin θ_n ≥ (sin θ_2/θ_2)θ_n ≥ 0.8546·j_1/(n+0.53), since sin θ_2 = √(2/3), θ_2 = 0.95531…. So n/sin θ_n ≤ n(n+0.53)/2.055 ≤ 0.4867n²+0.258n. On the other hand M_n−1 ≥ ½n²+n−1, and 0.0133n²+0.742n−1 > 0 for n ≥ 2. So D(f) < M_n ≤ max D.

*The formula for the singular zeros.* Sing(f) is finite by Lemma 1. Regard Z as a graph with the vertices Sing(f), of degree 2ord_x f, and one auxiliary vertex of degree 2 on every component without singular zeros. Its Euler characteristic is χ(Z) = Σ_v(1−½deg v) = −Σ_{x∈Sing(f)}(ord_x f−1). By Euler's formula for a graph in S² with N components, D(f) = 1+N(f)−χ(Z) = 1+N(f)+Σ_{x∈Sing(f)}(ord_x f−1). The inequality is Theorem 1.

**(c)** *Upper bounds.* n = 1: N ≤ 1/sin θ_1 = 1. n = 2: sin²θ_2 = 2/3, N ≤ √6 < 3. n = 3: sin²θ_3 = 2/5, N ≤ 1+2√(5/2) < 5 and N is odd, so N ≤ 3. n = 4: cos²θ_4 = (15+2√30)/35, sin θ_4 = 0.50837…, N ≤ 4/sin θ_4 = 7.868…, so N ≤ 7. If N = 7, by the remark in Section 4 one component is symmetric and H¹(Z) ≥ 2π(1+6 sin θ_4) = 2π·4.0502… > 2π·4, against Lemma 5. So N ≤ 6.
*Examples.* n = 1: one great circle. n = 2 and n = 3: P_n(cos θ) has n zeros in (0,π), so Z consists of n parallel circles. n = 4: f = x⁴+y⁴+z⁴−(3/5)(x²+y²+z²)² is harmonic, since Δ(x⁴+y⁴+z⁴) = 12|x|² and Δ|x|⁴ = 20|x|². With X = x², Y = y², Z = z² the set {f > 0} on S² is given by X²+Y²+Z² > 3/5 on the simplex X+Y+Z = 1. The circle X²+Y²+Z² = 3/5 of this plane meets every side of the triangle in two points and cuts off three corner regions, one at each vertex. Each corner region lifts to a disc around e_i and one around −e_i. So Z(f) consists of 6 closed curves, N = 6. ∎

## 6. A doubling lemma

**Lemma 7.** For all ρ ≥ 1 and L > 0 there are C and n_0 with the following property. Let n ≥ n_0, p ∈ S², 0 ≠ f ∈ H_n and H¹(Z(f)∩B(p,2ρ/n)) ≤ L/n. Then sup_{B(p,ρ/n)}|f| ≤ C sup_{B(p,1/n)}|f|.

*Proof.* Let (θ,φ) be polar coordinates at p, and for 0 ≤ k ≤ n
 u_k(θ) = (i^{−k}/π)∫_0^π(cos θ+i sin θ cos ψ)^n cos kψ dψ.
Since (x_3+i(x_1cos ψ+x_2sin ψ))^n is harmonic and homogeneous of degree n, the functions u_{|k|}(θ)e^{ikφ}, |k| ≤ n, belong to H_n⊗ℂ. They are linearly independent, so f = Σ_{|k|≤n}c_ku_{|k|}(θ)e^{ikφ}. We use:
 (i) |u_k| ≤ 1, because |cos θ+i sin θ cos ψ| ≤ 1.
 (ii) For fixed k, u_k(s/n) → (i^{−k}/π)∫_0^πe^{is cos ψ}cos kψ dψ = J_k(s) as n → ∞, locally uniformly in s ≥ 0. Moreover J_k(1) > 0, since 1 < j_1 ≤ j_{k,1}.
 (iii) u_k(θ) = \binom nk2^{−k}sin^kθ(1+O(θ²)) as θ → 0; in particular u_k > 0 near 0.
 (iv) *Ratios.* Let k ≥ 4ρ and 0 < θ_1 < θ_2 ≤ 2ρ/n. Then 0 < u_k(θ_1)/u_k(θ_2) ≤ (θ_1/θ_2)^{k/2}. Indeed let t = log tan(θ/2). The Legendre equation becomes u_tt = (k²−q)u with 0 ≤ q = n(n+1)sin²θ ≤ 8ρ² for θ ≤ 2ρ/n. Let κ = (k²−8ρ²)^{1/2} ≥ k/2 and v = u_t/u. Then v → k > κ as t → −∞ and v_t = k²−q−v² ≥ κ²−v². If v became smaller than κ, there would be a last time t_1 with v(t_1) = κ and v < κ just after it, but then v_t > 0 there, a contradiction. So v ≥ κ > 0 and u increases as long as it does not vanish; so it does not vanish for θ ≤ 2ρ/n. Integration gives u_k(θ_1)/u_k(θ_2) ≤ (tan(θ_1/2)/tan(θ_2/2))^κ ≤ (θ_1/θ_2)^{k/2}, since tan x/x increases.

*A circle with few zeros.* The function θ is 1-Lipschitz, so ∫_{3ρ/2n}^{2ρ/n}#(Z∩{θ = t})dt ≤ H¹(Z∩B(p,2ρ/n)) ≤ L/n. So there is θ_2 ∈ (3ρ/2n,2ρ/n) such that F(φ) = f(θ_2,φ) has at most 2L/ρ zeros. Then F has exactly 2m sign changes, at φ_1,…,φ_{2m}, with 2m ≤ 2L/ρ. Put K = ⌈max(4ρ,L/ρ)⌉ ≥ m, M_1 = sup_{B(p,1/n)}|f|.

*Low frequencies.* By (ii) let n_0 be so large that u_k(1/n) ≥ ½J_k(1) for 0 ≤ k ≤ K and n ≥ n_0. The Fourier coefficients of f on {θ = 1/n} give |c_k| ≤ 2M_1/J_{|k|}(1) ≤ C M_1 for |k| ≤ K. By (i) the coefficients F̂(k) = c_ku_{|k|}(θ_2) satisfy |F̂(k)| ≤ C M_1 for |k| ≤ K. Here and below C depends only on ρ and L.

*The sign polynomial.* If m ≥ 1 let T(φ) = ±∏_{j=1}^{2m}sin((φ−φ_j)/2), otherwise T = ±1, with the sign such that FT ≥ 0. T is a real trigonometric polynomial of degree m ≤ K with |T| ≤ 1. Hence
 ∫_0^{2π}|F||T|dφ = ∫_0^{2π}FT dφ = 2πΣ_{|k|≤m}F̂(k)T̂(−k) ≤ C M_1. (6.1)

*High frequencies.* Let x = (θ_1,φ_1) with θ_1 ≤ ρ/n. Then
 f(x) = Σ_{|k|≤K}c_ku_{|k|}(θ_1)e^{ikφ_1} + (1/2π)∫_0^{2π}F(φ)G(φ)dφ, G(φ) = Σ_{K<|k|≤n}r_ke^{ik(φ_1−φ)}, r_k = u_{|k|}(θ_1)/u_{|k|}(θ_2).
The first sum is at most C M_1. By (iv) and θ_1/θ_2 ≤ 2/3, 0 < r_k ≤ (2/3)^{|k|/2}. So as a function of w = e^{iφ}, G is analytic in an annulus e^{−2h} < |w| < e^{2h} with an absolute h > 0 and bounded there by an absolute constant.
Let w_j = e^{iφ_j}, Π(w) = ∏_{j=1}^{2m}(w−w_j), H(w) = w^mG(w), and
 E(w) = (1/2πi)∮_{∂{e^{−h}<|ζ|<e^h}}H(ζ)/(Π(ζ)(ζ−w))dζ (|w| = 1).
By Cauchy's formula, R(w) = H(w)−Π(w)E(w) = (1/2πi)∮H(ζ)(Π(ζ)−Π(w))/(Π(ζ)(ζ−w))dζ is a polynomial in w of degree ≤ 2m−1 (R = 0 if m = 0). All these functions are bounded by C on |w| = 1, uniformly in the positions of the w_j, because |Π(ζ)| ≥ (1−e^{−h})^{2m} on the contour. Thus G = w^{−m}R+w^{−m}ΠE, where w^{−m}R is a trigonometric polynomial with frequencies in [−m,m−1], bounded by C, and |w^{−m}Π| = 2^{2m}|T|. Therefore
 |∫FG dφ| ≤ 2πΣ_{|k|≤m}|F̂(k)|·C + C∫|F||T|dφ ≤ C M_1
by the bound for low frequencies (m ≤ K) and (6.1). So |f(x)| ≤ C M_1. ∎

## 7. Theorem 3

**(b) follows from (a).** Let η = 1/(2j_1) and take ε, n_0 from (a). For n ≥ n_0 all but at most ηn² components are longer than (1+ε)2π sin θ_n, and all have length ≥ 2π sin θ_n. By Lemma 5, n/sin θ_n ≥ (1+ε)(N−ηn²)+(number of the exceptional ones) ≥ (1+ε)N−εηn². Hence n^{−2}N ≤ (1/(n sin θ_n)+εη)/(1+ε), and κ_N ≤ j_1^{−1}(1+ε/2)/(1+ε) < 1/j_1.

**(a).** Suppose that (a) fails for some η ∈ (0,1). Then for every k ≥ 1 there are n = n_k ≥ k and 0 ≠ f_k ∈ H_n such that the set 𝒦_k of the components K of Z(f_k) with H¹(K) ≤ (1+1/k)2π sin θ_n has more than ηn² elements. All statements below hold for large k.

*Step 1: enclosed domains.* Since nθ_n → j_1 = 2.4048…, each K ∈ 𝒦_k has H¹(K) ≤ 17/n, so diam K ≤ 17/n. Fix x ∈ K. The connected set S²∖B̄(x,17/n) lies in one component of S²∖K. By Lemma 2 there is another component U_K, and U_K ⊂ B̄(x,17/n). ∂U_K ⊂ K, so |U_K| ≥ A_n by Lemma 3. By (I3) and (I1), |U_K|(4π−|U_K|) ≤ H¹(K)² ≤ (1+1/k)²A_n(4π−A_n), and |U_K| → 0; so |U_K| ≤ (1+o(1))A_n < 2A_n.

*Step 2: the sets U_K, K ∈ 𝒦_k, are disjoint.* Let K ≠ K′ in 𝒦_k. Suppose K′ ⊂ U_K. Let W be the component of S²∖K′ that contains K, and W′ another one. W′ is connected, disjoint from K, and ∂W′ ⊂ K′ ⊂ U_K; so W′ ⊂ U_K and |W′| ≥ A_n. The points of U_K near ∂U_K ⊂ K lie in the open set W. So U_K∩W ≠ ∅; let V_0 be a component of it. ∂V_0 ⊂ ∂U_K∪∂W ⊂ K∪K′ ⊂ Z, so |V_0| ≥ A_n. V_0 and W′ are disjoint, so |U_K| ≥ 2A_n, against Step 1. So K′∩U_K = ∅, and K∩U_{K′} = ∅ in the same way. If U_K∩U_{K′} ≠ ∅, then U_K is connected and does not meet ∂U_{K′} ⊂ K′, so U_K ⊂ U_{K′}; likewise U_{K′} ⊂ U_K. Then ∂U_K = ∂U_{K′} ⊂ K∩K′ = ∅, impossible.

*Step 3: a good cap with two components of 𝒦_k.* Put R = max(17,(160/η)^{1/2}), ρ = R+40, and let {p_i} be a maximal set in S² with mutual distances ≥ R/n. The caps B(p_i,R/n) cover S². The caps B(p_i,R/2n) are disjoint and |B(r)| ≥ 4r²/π for r ≤ π, so there are at most 40n²/R² ≤ (η/4)n² indices. Since |B(r)| ≤ πr² and ρ ≤ 4R, every point lies in at most 800 of the caps B(p_i,2ρ/n). By Lemma 5, Σ_iH¹(Z(f_k)∩B(p_i,2ρ/n)) ≤ 1600πn. For K ∈ 𝒦_k choose i(K) with K∩B(p_{i(K)},R/n) ≠ ∅. Then K∪U_K ⊂ B̄(p_{i(K)},(R+17)/n). By Steps 1 and 2 each index is chosen at most |B(p,(R+17)/n)|/A_n ≤ R² times. Call i *bad* if H¹(Z(f_k)∩B(p_i,2ρ/n)) > L/n. There are fewer than 1600πn²/L bad indices, and they are chosen at most 1600πR²n²/L ≤ (η/4)n² times if L = 6400πR²/η. Since |𝒦_k| > ηn², some index that is not bad is chosen by two different K¹_k,K²_k ∈ 𝒦_k. Let p_k be this point. R, ρ and L do not depend on k.

*Step 4: a limit.* By Lemma 7, sup_{B(p_k,ρ/n)}|f_k| ≤ C sup_{B(p_k,1/n)}|f_k|, with C independent of k. Normalize the right supremum to 1, and let g_k(y) = f_k(exp_{p_k}(y/n)), y ∈ ℝ², |y| < ρ. In these coordinates n² times the metric of S² tends to the Euclidean metric in C^∞(|y| ≤ ρ), and g_k solves Δ_kg_k+(1+1/n)g_k = 0 with |g_k| ≤ C. By interior elliptic estimates a subsequence converges in C^∞_loc(|y| < ρ) to g with Δg+g = 0 and sup_{|y|≤1}|g| = 1. Let K^i_k, U^i_k (i = 1,2) also denote the images of these sets; they lie in |y| ≤ R+17.

*Step 5: two circles.* The Euclidean length of K^i_k is at most (1+o(1))2πj_1 and |U^i_k| ≥ (1−o(1))n²A_n → πj_1². By (I3), P(U^i_k) ≤ (1+o(1))2πj_1. By (I7) a subsequence of U^i_k converges in L¹ to a set U^i with |U^i| ≥ πj_1² and P(U^i) ≤ 2πj_1. By (I2), U^i is a disc B(a_i,j_1). Let x ∈ ∂B(a_i,j_1) and δ > 0. For large k, K^i_k meets B(x,δ); otherwise B(x,δ)∩∂U^i_k = ∅, 1_{U^i_k} is constant on B(x,δ) for infinitely many k, and so is its limit 1_{B(a_i,j_1)} (a.e.), which is false. So there are y_k ∈ K^i_k with y_k → x, and g(x) = lim g_k(y_k) = 0. Hence g = 0 on ∂B(a_i,j_1), and the closed disc lies in |y| ≤ R+17 < ρ. The first Dirichlet eigenvalue of a disc of radius j_1 is 1, with the simple eigenfunction J_0(|y−a_i|). So g = c_iJ_0(|y−a_i|) on the disc, and on |y| < ρ by analyticity; c_i ≠ 0 because g ≢ 0. If a_1 ≠ a_2, the circle ∂B(a_2,j_1) contains points at a whole interval of distances from a_1, while g = c_1J_0(|y−a_1|) vanishes on it; J_0 has isolated zeros, a contradiction. So a_1 = a_2 = a.

*Step 6: contradiction.* On the circle |y−a| = j_1 we have ∂_rg = c_1J_0′(j_1) ≠ 0. Fix δ > 0 small and let A_δ = {||y−a|−j_1| ≤ δ}. For large k, by C¹ convergence, g_k is strictly monotone in r on every ray in A_δ, with opposite signs at the ends. So Z(g_k)∩A_δ is a graph over the circle, a simple closed curve γ_k. Both K¹_k and K²_k contain points of A_δ for large k, by Step 5, hence points of γ_k. Since γ_k is a connected subset of the nodal set, γ_k ⊂ K¹_k and γ_k ⊂ K²_k. So K¹_k = K²_k, a contradiction. ∎

## 8. Theorem 4

**(a)** Lemmas 4 and 5 give N(f)|S^{d−1}|sin^{d−1}θ_{n,d} ≤ H^{d−1}(Z) ≤ n|S^{d−1}|. After rescaling by θ^{−1} the metric of B(θ) tends to the Euclidean one, so θ²λ_1(B(θ)) → j²_{d/2−1,1} as θ → 0. Since θ_{n,d} → 0, nθ_{n,d} → j_{d/2−1,1}, and n^{−d}N ≤ (n sin θ_{n,d})^{−(d−1)} → j_{d/2−1,1}^{−(d−1)}. ∎

**(b)** *Length.* Write f(x) = Σ_{ξ∈Ξ}a_ξe^{iξ·x} with a finite Ξ ⊂ 2πΛ*, |ξ| = λ for ξ ∈ Ξ, and put A = Σ|a_ξ|. Let ω be a unit vector. The function F_x(z) = f(x+zω) is entire and |F_x(z)| ≤ Ae^{λ|im z|}. If f(x) ≠ 0, Jensen's formula bounds the number n(x;σ) of zeros t ∈ (−σ,σ) of t ↦ f(x+tω):
 ∫_0^τn(x;σ)dσ/σ ≤ (1/2π)∫_0^{2π}log|F_x(τe^{iα})|dα−log|f(x)| ≤ log A+(2/π)λτ−log|f(x)|.
Integrate over x ∈ T; log|f| is integrable by Lemma 1. The map (y,t) ↦ y−tω on Z×(−σ,σ) has the Jacobian |ν(y)·ω|, where ν is the unit normal of Z. So ∫_Tn(x;σ)dx = 2σℓ_ω with ℓ_ω = ∫_Z|ν·ω|dH¹. Therefore 2τℓ_ω ≤ |T|(log A+(2/π)λτ)−∫_Tlog|f|. Divide by 2τ and let τ → ∞: ℓ_ω ≤ λ|T|/π for every ω. Average over ω; the mean of |ν·ω| is 2/π. So (2/π)H¹(Z) ≤ λ|T|/π, that is, H¹(Z(f)) ≤ ½λ|T|.

*Components.* Let K be a component of Z; by Lemma 1 it is a finite graph with all degrees ≥ 2. Let π: ℝ² → T be the covering, f̃ = f∘π, and G ⊂ Λ the image of π_1(K) in π_1(T) = Λ.
(1) *G ≠ 0.* The map π_1(K) → Λ factors through H_1(K;ℤ), which is generated by simple closed curves of the graph K. So K contains a simple closed curve that is not null-homotopic in T. It lifts to a curve from some x to x+v with 0 ≠ v ∈ Λ, so its length is at least |v| ≥ s. Hence H¹(K) ≥ s.
(2) *G = 0.* A component K̃ of π^{−1}(K) is mapped homeomorphically and locally isometrically onto K. K̃ is compact, a component of Z(f̃), and contains a simple closed curve. So ℝ²∖K̃ has a bounded component U with ∂U ⊂ K̃ ⊂ Z(f̃). As in Lemma 3, U contains a bounded nodal domain Ω of f̃, and (I4) in ℝ² gives |Ω| ≥ πj_1²/λ². By (I3) and (I2), H¹(K) = H¹(K̃) ≥ P(U) ≥ (4π|U|)^{1/2} ≥ 2πj_1/λ.
If N_0 and N_1 are the numbers of components of the types (2) and (1), then 2πj_1N_0/λ+sN_1 ≤ H¹(Z) ≤ ½λ|T|. So N_0 ≤ λ²|T|/(4πj_1) and N_1 ≤ λ|T|/(2s). Hence N(f) ≤ λ²|T|/(4πj_1)+λ|T|/(2s), which is stronger than the claim. ∎

## 9. Tests of the statements

- n = 1: Z is a great circle, N = 1 = n/sin θ_1; equality in Theorem 1. f = xy (n = 2): Z is two great circles through ±e_3, connected; H¹(Z) = 4π = 2πn, D = 4 = M_2, one pair of singular zeros of order 2: D−N−1 = 2. The hypothesis "non-singular" in Corollary 2(b) is needed.
- Torus, f = sin 2πx_1 on ℝ²/ℤ²: H¹(Z) = 2 ≤ π = ½λ|T|, N = 2, both components of type (1).
- Numerical, evidence only: `code_blind_A/checks.py`, output `checks_output.txt`. (1) θ_n for n ≤ 40, the bounds (4.1) and 1+n/sin θ_n < M_n. (2) N(f) on a grid for random and hill-climbed f ∈ H_n, n = 2,3,4,5,6,8,10: the largest values found are 2, 3, 6, 7, 12, 18, 28; no violation of the bounds and no even N for odd n. (3) Nodal length of random eigenfunctions on the square torus for |ξ|²/(2π)² = 1, 5, 25, 65: about 0.7 of the bound ½λ|T|.

## 10. Steps an auditor should attack first

1. Lemma 7: the interpolation with uniform bounds when the points w_j come together, and the independence of C from p, n and f.
2. Step 3 of Theorem 3: the count of the bad indices uses the disjointness of the U_K (Step 2) and Lemma 5.
3. Step 5: the limit of U^i_k is a disc of area exactly πj_1²; the zeros of g on its boundary come from K^i_k, not from convergence of nodal domains.
4. Lemma 2 for d ≥ 3 (Mayer–Vietoris) and the use of (I6).
