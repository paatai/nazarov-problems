Curated by Paata Ivanisvili

# N162: Leja sequences on compact sets with smooth outer boundary have polynomial Lebesgue constants

Problem N162 (Lebesgue constants of Leja points in the complex plane). Source: V. Andrievskii, F. Nazarov, *A simple upper bound for Lebesgue constants associated with Leja points on the real line*, J. Approx. Theory 275 (2022), Art. 105699, arXiv:2111.04607 (quoted as [AN]).
Constructor A. Started 22:05 PT, Monday 21 December 2026.

**STATUS: PROVED (constructor's proof; not yet audited).** Theorem 1 below: if the outer boundary of a compact set K ⊂ ℂ is a finite union of disjoint C^∞ Jordan curves and C^∞ Jordan arcs, then every Leja sequence of K, with any starting point in K, satisfies ‖w_n‖_K ≤ C n^C cap(K)^n and Λ_n ≤ C n^C for all n. The same holds for τ-Leja sequences whose points x_j, j ≥ 1, lie on the outer boundary. Not claimed: general uniformly perfect sets, corners and cusps, finite smoothness, τ-Leja points inside the hull, explicit exponents.

**Relation to the question.** The sheet asks for polynomial growth of Λ_n for uniformly perfect K ⊂ ℂ and for a substitute for the Key Lemma of [AN] valid for complex points. Theorem 1 answers this for the class of sets with smooth outer boundary. As far as we can tell, genuine Leja sequences were known to have polynomially bounded Lebesgue constants only on the real line [AN] and on the disc and the circle (and compact subsets of circles, this project). The substitute for the Key Lemma is Lemma 6 (references balanced on both sides of the base point), combined with an energy argument (Lemmas 10–12).

---

## 0. Claims and ledger

**Definitions.** K ⊂ ℂ compact; K̂ its polynomial hull; Ω the unbounded component of ℂ∖K; Γ = ∂Ω the outer boundary; c = cap(K). A C^∞ Jordan curve is the image of ℝ/2πℤ under an injective C^∞ map with nowhere vanishing derivative; a C^∞ Jordan arc is the image of [0,1] under an injective map, C^∞ up to the endpoints, with nowhere vanishing (one-sided) derivative.

**(S)** Γ is the union of finitely many pairwise disjoint sets Γ_1, …, Γ_N, each a C^∞ Jordan curve or a C^∞ Jordan arc.

w_m(z) = ∏_{j<m}(z − x_j), w_0 = 1. (x_j)_{j≥0} ⊂ K is τ-Leja (0 < τ ≤ 1) if |w_j(x_j)| ≥ τ‖w_j‖_K for all j ≥ 1; x_0 ∈ K is arbitrary. Λ_n is the Lebesgue constant of interpolation at x_0, …, x_{n−1} on C(K).

> **Theorem 1.** Let K satisfy (S) and 0 < τ ≤ 1. There is C = C(K, τ) such that for every τ-Leja sequence (x_j) of K with x_j ∈ Γ for all j ≥ 1, and all n ≥ 1: the x_j are distinct and
> 1. ‖w_n‖_K ≤ C n^C c^n;
> 2. |w_n′(x_k)| ≥ C^{−1} n^{−C} c^n for 0 ≤ k ≤ n−1;
> 3. Λ_n ≤ C n^C.
>
> For τ = 1 the condition x_j ∈ Γ (j ≥ 1) holds automatically. C does not depend on x_0 or on the sequence.

> **Theorem 1′ (excess).** In the situation of Theorem 1, max_{1≤m≤n} log(‖w_m‖_K / c^m) ≤ C(K) log(e/τ) log(en) for all n ≥ 1, with C(K) depending only on K.

| Claim | Tag |
|---|---|
| Lemma 1 (parametrization with uniform equilibrium measure) | [proved] (elliptic regularity, Hopf lemma) |
| Lemma 2 (kernel = explicit logarithmic part + smooth part, both with zero mean) | [proved] |
| Lemma 3 (energy form is coercive), Lemma 4 (smooth statistics bounded by the excess) | [proved] |
| Lemma 5 (elementary inequalities), Lemma 6 (balanced references) | [proved]; Lemma 5(E1) is Elementary Inequality 1 of [AN] with constant 1/5; checked numerically (`code_A/check_comparison.py`) |
| Lemma 7 (comparison), Lemmas 8–9 (averages) | [proved]; Lemma 7 checked numerically |
| Lemmas 10–12 (energy recursion, energy at low excess, maximum by energy) | [proved] |
| Proposition 13 (excess ≤ C log n), Theorems 1, 1′ | [proved] |
| Growth max_{m≤n} M_m ≈ 0.7–0.9·log n on ellipses, an arc, arc ∪ ellipse | [numerical] (`code_A/leja_excess.py`, `code_A/leja_components.py`) |

**Constants.** C, C_0, C_1, … denote constants ≥ 1 that depend only on K (through Γ); they never depend on n, τ, x_0, the sequence, or on the auxiliary parameters r, ρ. ℓ := log(e/τ) = 1 + log(1/τ) ≥ 1.

---

## 1. Setting

### 1.1 Topology and potential theory
∂K̂ = Γ. The arcs do not separate the plane, so the components of ℂ∖Γ are Ω and the inner domains D_i of the curves Γ_i; no Γ_j lies in D_i, because Γ_j ⊂ Ω̄ and Ω̄ ∩ D_i = ∅. Hence int K̂ = ∪{D_i : Γ_i a curve}. Γ ⊂ K and max_K|p| = max_Γ|p| for every polynomial p (maximum principle on K̂). If p is not constant, |p| < ‖p‖_K on int K̂. So for τ = 1 and j ≥ 1, x_j ∈ K ∩ ∂K̂ = Γ. This proves the last statement of Theorem 1.

Every Γ_i is a continuum with more than one point, so every point of K is regular. Let g be the Green function of Ω with pole at ∞, extended by 0 to K̂; g is continuous on ℂ. Let μ be the equilibrium measure of K; it is the harmonic measure of Ω at ∞, is supported on Γ, and ∫log|z−w|dμ(w) = log c for every z ∈ K. (1.1)

Since K ⊃ Γ_i, g ≤ g_i, the Green function of the unbounded component of ℂ∖Γ_i, and for a continuum E one has g_E(z) ≤ C(dist(z,E)/diam E)^{1/2} when dist(z,E) ≤ diam E (Beurling's estimate). A point z ∈ Ω near K has its nearest point of K on Γ. Hence, for some δ_0 > 0,

  g(z) ≤ C dist(z,K)^{1/2} if dist(z,K) ≤ 2δ_0. (1.2)

### 1.2 Lemma 1 (good parametrization)
Let 𝕋 = ℝ/2πℤ and e(θ) = e^{iθ}. For every i there is a C^∞ map z_i: 𝕋 → Γ_i with:
(a) if Γ_i is a curve: z_i is bijective and z_i′ ≠ 0 everywhere;
(b) if Γ_i is an arc: z_i(−θ) = z_i(θ), z_i is injective on [0,π], and z_i = F_i∘cos with F_i ∈ C^∞([−1,1]) injective and F_i′ ≠ 0 on [−1,1];
(c) μ|_{Γ_i} = (z_i)_*(p_i dθ/2π) with p_i := μ(Γ_i) > 0.

*Proof.* Curve. Let y: 𝕋 → Γ_i be a regular C^∞ parametrization. On the Ω-side of Γ_i, g is harmonic, positive, and vanishes on Γ_i. By elliptic regularity up to the boundary g is C^∞ up to Γ_i on this side, and by the Hopf lemma ∂_νg > 0 there (ν the normal pointing into Ω). Since dμ = (2π)^{−1}∂_νg ds on Γ_i, the pull-back of μ is q(θ)dθ with q ∈ C^∞(𝕋), q > 0. Put h(θ) = (2π/p_i)∫_0^θ q, a C^∞ diffeomorphism of 𝕋, and z_i := y∘h^{−1}.

Arc. Let Y: [−1,1] → Γ_i be a regular C^∞ parametrization, and y(θ) := Y(cos θ), an even C^∞ function on 𝕋, injective on [0,π]. We let θ ∈ (0,π) stand for the left side of Γ_i at y(θ) (left with respect to the direction of increasing cos θ), and θ ∈ (−π,0) for the right side at y(θ); so 𝕋 parametrizes the two-sided boundary (the prime ends) of Ω at Γ_i. Let q̃(θ)dθ be the pull-back of the two-sided harmonic measure of Ω at ∞. At interior points of either side, q̃ is C^∞ and positive as in the curve case. Near the endpoint E = Y(1): for small ρ, Γ_i ∩ D(E,ρ) is an arc from E to the circle, so ζ = (z−E)^{1/2} has a conformal branch on Ω ∩ D(E,ρ). We have y(θ) − E = −½Y′(1)θ²(1 + θ²κ(θ)) with κ smooth and even near 0, so (y(θ)−E)^{1/2} = c_Eθ(1+θ²κ(θ))^{1/2} for one choice of c_E ≠ 0: this is a C^∞ odd function of θ with nonzero derivative at 0. The branch ζ takes values c_Eθ(1+θ²κ(θ))^{1/2} with opposite signs on the two sides of the slit, so, with our assignment of sides, the two sides of Γ_i near E, traced by θ > 0 and θ < 0, form in the ζ-plane one C^∞ curve through 0, for which θ is a C^∞ coordinate. In the ζ-coordinate g is harmonic, positive, and vanishes on this curve, so it is C^∞ up to it with nonvanishing normal derivative; harmonic measure is conformally invariant. So q̃ is C^∞ and positive near θ = 0; the same argument works at θ = π (there t = θ − π is the coordinate; t < 0 is the left side and t > 0 the right side, again two halves of one smooth curve). Thus q̃ ∈ C^∞(𝕋), q̃ > 0. Since y(−θ) = y(θ), μ|_{Γ_i} is also the image of q(θ)dθ with q(θ) = (q̃(θ)+q̃(−θ))/2, which is C^∞, positive and even. Then h(θ) = (2π/p_i)∫_0^θq is an odd C^∞ diffeomorphism of 𝕋 with h(π) = π, and z_i := y∘h^{−1} is even, injective on [0,π], and satisfies (c). An even C^∞ function on 𝕋 is F∘cos with F ∈ C^∞([−1,1]) (Whitney). F_i is injective. For 0 < θ < π, −F_i′(cos θ) sin θ = z_i′(θ) ≠ 0, because y′(u) = −Y′(cos u) sin u ≠ 0 for 0 < u < π. At θ = 0: h^{−1} is odd, so −F_i′(1) = z_i″(0) = y″(0)/h′(0)² = −Y′(1)/h′(0)² ≠ 0. Similarly at θ = π. ∎

Let 𝕋_* be the disjoint union of N copies 𝕋_1, …, 𝕋_N of 𝕋, z: 𝕋_* → Γ the map equal to z_i on 𝕋_i, and μ̃ the measure on 𝕋_* equal to p_i dθ/2π on 𝕋_i; so z_*μ̃ = μ and μ̃(𝕋_*) = 1. A function on 𝕋_* is called **even** if it is even on every 𝕋_i for which Γ_i is an arc. dx denotes Lebesgue measure on 𝕋_*; the distance |x−y| of two points of the same 𝕋_i is measured on the circle (≤ π).

### 1.3 Lemma 2 (the kernel)
For x, y ∈ 𝕋_* with z(x) ≠ z(y), let 𝖪(x,y) = log|z(x) − z(y)| − log c. Let s(x,y) = 0 if x, y lie on different components, s(x,y) = log|e(x) − e(y)| on a curve component, and s(x,y) = log|e(x) − e(y)| + log|e(x) − e(−y)| on an arc component. Then:
(a) 𝖪 = s + 𝗄 with a real function 𝗄 ∈ C^∞(𝕋_* × 𝕋_*); 𝖪, s, 𝗄 are symmetric and even in each variable.
(b) ∫𝖪(x,y)dμ̃(y) = ∫s(x,y)dμ̃(y) = ∫𝗄(x,y)dμ̃(y) = 0 for every x ∈ 𝕋_*.
(c) 𝖪 ≤ C on 𝕋_* × 𝕋_*, and ∫_{𝕋_*}|𝖪(x,y)|dy ≤ C for every x.

*Proof.* (a) Different components: z(x) ≠ z(y) and 𝖪 is smooth. Curve component: (z_i(x)−z_i(y))/(e(x)−e(y)) extends to a C^∞ function on 𝕋×𝕋 (near the diagonal both numerator and denominator are x − y times C^∞ functions that do not vanish on the diagonal), and it does not vanish: off the diagonal by injectivity, on it because z_i′ ≠ 0. So its modulus is bounded below and its logarithm is C^∞. Arc component: |cos x − cos y| = 2|sin((x−y)/2)||sin((x+y)/2)| = ½|e(x)−e(y)||e(x)−e(−y)|, and (F_i(cos x)−F_i(cos y))/(cos x − cos y) is C^∞ on 𝕋×𝕋 and vanishes nowhere, for the same reasons. So 𝖪 − s = log|(F_i(cos x)−F_i(cos y))/(cos x−cos y)| − log 2 − log c is C^∞. Symmetry and evenness are clear from z_i(−θ) = z_i(θ).
(b) ∫𝖪(x,y)dμ̃(y) = ∫log|z(x)−w|dμ(w) − log c = 0 by (1.1). For x ∈ 𝕋_i, ∫s(x,y)dμ̃(y) = p_i(2π)^{−1}∫_𝕋 s(x,y)dy = 0, because ∫_𝕋 log|e(x)−e(y)|dy = 0 (Jensen).
(c) |z(x)−z(y)| ≤ diam Γ; the second statement follows from (a) and ∫_𝕋|log|e(x)−e(y)||dy ≤ C. ∎

### 1.4 Nodes, potentials and the excess
Let (x_j) be as in Theorem 1. For j ≥ 1 choose θ_j ∈ 𝕋_* with z(θ_j) = x_j. The **positions** of x_j are P_j := {θ_j} on a curve and P_j := {θ_j, −θ_j} on an arc (one point if θ_j ∈ {0,π}). Let ν_j := δ_{θ_j} on a curve and ν_j := ½(δ_{θ_j}+δ_{−θ_j}) on an arc. For j = 0: if x_0 ∈ Γ, define θ_0, ν_0 in the same way. If x_0 ∉ Γ, then x_0 ∈ D_i for some curve Γ_i; let ω_0 be the harmonic measure of D_i at x_0 and ν_0 := (z_i^{−1})_*ω_0. In all cases ν_j is an even probability measure on 𝕋_*, and for all x ∈ 𝕋_*

  log|z(x) − x_j| − log c = ∫𝖪(x,y)dν_j(y) (both sides may be −∞). (1.3)

For j ≥ 1, or x_0 ∈ Γ, this is clear since 𝖪(x,−y) = 𝖪(x,y) on arcs. For x_0 ∈ D_i: if z(x) ∉ D̄_i, log|z(x) − ·| is harmonic in D_i and continuous on D̄_i, which gives (1.3). If z(x) ∈ Γ_i, take z_ε = z(x) + εν(z(x)) with ν the outer normal of D_i, ε ↓ 0: then |z_ε − w| ≥ c|z(x) − w| for w ∈ Γ_i, ω_0 has a bounded density with respect to arc length (D_i is a smooth domain and x_0 ∈ D_i), so dominated convergence gives (1.3).

For m ≥ 0 put σ_m := Σ_{j<m}ν_j − mμ̃ (a neutral, even signed measure), and for a finite signed measure σ on 𝕋_* put 𝒦σ(x) := ∫𝖪(x,y)dσ(y). By (1.3) and Lemma 2(b)

  U_m(x) := log|w_m(z(x))| − m log c = 𝒦σ_m(x), ∫U_m dμ̃ = ∫(∫𝖪dμ̃)dσ_m = 0. (1.4)

U_m is even, upper semicontinuous, with values in [−∞,∞). The **excess** is M_m := max U_m = log‖w_m‖_K − m log c. By (1.4) M_m ≥ 0, M_0 = 0, and for m ≥ 1 the τ-Leja property gives

  U_m(θ_m) ≥ M_m − log(1/τ), hence also U_m(p) ≥ M_m − log(1/τ) for p ∈ P_m. (1.5)

Fix n ≥ 1 and put **λ := max_{0≤m≤n} M_m** (x_n is defined since the sequence is infinite; for a finite sequence choose x_n maximal). For 0 ≤ m ≤ n: U_m ≤ λ and ∫U_m^−dμ̃ = ∫U_m^+dμ̃ ≤ λ, so with C_0 := 2π/min_i p_i

  ∫_{𝕋_i}U_m^−dx ≤ C_0λ, ∫_{𝕋_*}|U_m|dx ≤ C_0λ·2. (1.6)

### 1.5 Separation
Let n ≥ 2. By (1.2), for δ = min(n^{−2}, δ_0) we get nG(δ) ≤ C, where G(δ) = max{g(z): dist(z,K) ≤ 2δ}. The Separation Lemma ([AN, Lemma 1]; it is stated for regular compact sets and its proof, which uses only the Bernstein–Walsh inequality and Cauchy's estimate, is valid for every regular compact K ⊂ ℂ) gives |x_i − x_j| ≥ c_1τn^{−2} for 0 ≤ i ≠ j < n. (1.7)
So the x_j are distinct. Since z is Lipschitz, positions of different nodes i ≠ j in [1,n) (and in [0,n) if x_0 ∈ Γ) that lie on the same 𝕋_l are at distance ≥ c_2τn^{−2}, and |z(p) − x_0| ≥ c_2τn^{−2} for p ∈ P_j, 1 ≤ j < n. (1.8)

---

## 2. The energy form and smooth statistics

For s ∈ ℝ let H^s_+ be the space of even f ∈ H^s(𝕋_*). ‖f‖²_{H^s} = Σ_iΣ_l(1+|l|)^{2s}|f^{(i)}_l|², where f^{(i)}_l = (2π)^{−1}∫_{𝕋_i}f(x)e^{−ilx}dx. For f ∈ H^{−1/2}_+ let 𝓔(f) := −⟨𝒦f,f⟩ (bilinear pairing, extended by continuity).

For a distribution f on 𝕋_i: ∫log|e(x)−e(y)|e^{ily}dy = −(π/|l|)e^{ilx} for l ≠ 0, and = 0 for l = 0. If f is even on an arc component, then ∫log|e(x)−e(−y)|f(y)dy = ∫log|e(x)−e(y)|f(y)dy. Hence, with κ_i = 1 for curves and κ_i = 2 for arcs, on even f

  sf := ∫s(·,y)f(y)dy = −κ_iπΣ_{l≠0}|l|^{−1}f^{(i)}_le^{il·} on 𝕋_i, −⟨sf,f⟩ = 2π²Σ_iκ_iΣ_{l≠0}|l|^{−1}|f^{(i)}_l|². (2.1)

**Lemma 3.** 𝓔 is a continuous quadratic form on H^{−1/2}_+, and there is c_0 > 0 with 𝓔(f) ≥ c_0‖f‖²_{H^{−1/2}} for all neutral f ∈ H^{−1/2}_+ (∫f = 0). For every neutral f ∈ H^{−1/2}(𝕋_*) (not nec. even), 𝓔(f) ≥ 0.

(Real distributions; ⟨f,g⟩ = ∫fg dx.)

*Proof.* Since |l|^{−1} ≥ (1+|l|)^{−1} and κ_i ≥ 1, (2.1) gives −⟨sf,f⟩ ≥ 2π²(‖f‖²_{H^{−1/2}} − Σ_i|f^{(i)}_0|²), and −⟨sf,f⟩ ≤ C‖f‖²_{H^{−1/2}}. So 𝓔(f) ≥ 2π²‖f‖²_{H^{−1/2}} − q(f) with q(f) := 2π²Σ_i|f^{(i)}_0|² + ⟨𝗄f,f⟩, a compact quadratic form on H^{−1/2} (finite rank, and 𝗄 is smooth); 𝓔 is continuous. Moreover 𝓔 + q = −⟨sf,f⟩ + 2π²Σ_i|f^{(i)}_0|² is a continuous nonnegative form, hence weakly lower semicontinuous, so 𝓔 is weakly lower semicontinuous. We prove below that 𝓔(f) > 0 for all neutral f ∈ H^{−1/2}_+∖{0}. If there were no c_0 > 0 as claimed, there would be neutral f_j ∈ H^{−1/2}_+ with ‖f_j‖ = 1 and limsup 𝓔(f_j) ≤ 0; pass to a weak limit f, which is neutral and even. Then q(f) = lim q(f_j) ≥ 2π² − limsup 𝓔(f_j) ≥ 2π², so f ≠ 0; but 𝓔(f) ≤ liminf 𝓔(f_j) ≤ 0, so f = 0, a contradiction.

*Strict positivity.* Let f ∈ H^{−1/2}_+ be neutral, f ≠ 0. Let f̄ be the compactly supported distribution on ℂ defined by ⟨f̄,φ⟩ = ⟨f,φ∘z⟩, φ ∈ C_c^∞(ℂ). f̄ ≠ 0: every even C^∞ function ψ on 𝕋_* is φ∘z for some φ ∈ C_c^∞(ℂ) (on a curve z_i is a diffeomorphism onto a smooth submanifold; on an arc ψ = G∘cos with G ∈ C^∞([−1,1]) and G∘F_i^{−1} extends to a C^∞ function near the smooth arc Γ_i; the components are disjoint compact sets), so f̄ = 0 would give ⟨f,ψ⟩ = 0 for all even smooth ψ, and f = 0 because f is even. First let f be smooth. For neutral ρ ∈ C_c^∞(ℝ²) and u = −log|·| * ρ we have −Δu = 2πρ, |u| = O(|z|^{−1}), |∇u| = O(|z|^{−2}) at infinity, so −∬log|z−w|ρ(z)ρ(w) = ∫uρ = (2π)^{−1}∫|∇u|² = c_*∫|ρ̂(ξ)|²|ξ|^{−2}dξ, c_* > 0 an absolute constant. Mollifying f̄ in the plane (f̄ is a measure on Γ with a bounded density with respect to arc length; on arcs, two densities on the two sides are added) and using Fatou's lemma on the right side, −∬log|z−w|df̄df̄ ≥ c_*∫|f̄^(ξ)|²|ξ|^{−2}dξ; and the left side equals 𝓔(f), because f is neutral. For general f take smooth, even, neutral f_ε → f in H^{−1/2} (convolution of f with a smooth even kernel on every circle; this preserves evenness and total mass). Then 𝓔(f_ε) → 𝓔(f), f̄_ε^(ξ) → f̄^(ξ) for every ξ, and Fatou's lemma gives 𝓔(f) ≥ c_*∫|f̄^|²|ξ|^{−2}dξ > 0, since f̄^ is a nonzero entire function.

*Not nec. even f.* 𝖪(x,−y) = 𝖪(x,y) on arcs, so 𝓔(f) = 𝓔(f_e), where f_e is the even part, which is neutral. ∎

**Lemma 4 (smooth statistics).** For every ψ ∈ C²(𝕋_*) and 0 ≤ m ≤ n: |∫ψdσ_m| ≤ C_1‖ψ‖_{C²}λ.

*Proof.* σ_m is even, so we may replace ψ by its even part. Consider A: H¹_+ ⊕ ℝ → H²_+ ⊕ ℝ, A(f,t) = (𝒦f + t, ∫f). By (2.1) and Lemma 2, A = A_0 + A_1 with A_0(f,t) = (sf + t, ∫f) and A_1(f,t) = (𝗄f, 0), where A_1 is compact. A_0 is Fredholm of index 0: its kernel is {(f,0): f constant on each 𝕋_i, ∫f = 0} (sf has mean 0 on each component, so t = 0), of dimension N − 1; its range consists of the pairs (g,t′) such that the means of g over the 𝕋_i are all equal, which has codimension N − 1. So A has index 0. A is injective: A(f,t) = 0 gives ∫f = 0 and 𝓔(f) = −⟨𝒦f,f⟩ = t∫f = 0, so f = 0 by Lemma 3, and t = 0. So A is invertible. Let (ψ_1,t) = A^{−1}(ψ,0). Then ‖ψ_1‖_∞ ≤ C‖ψ_1‖_{H¹} ≤ C‖ψ‖_{H²} ≤ C‖ψ‖_{C²}. Since σ_m(𝕋_*) = 0, and by Fubini's theorem (∫|𝖪(x,y)|dy ≤ C uniformly in x) and symmetry of 𝖪,

  ∫ψdσ_m = ∫(𝒦ψ_1 + t)dσ_m = ∫∫𝖪(x,y)ψ_1(y)dy dσ_m(x) = ∫ψ_1(y)U_m(y)dy.

By (1.6), |∫ψdσ_m| ≤ ‖ψ_1‖_∞·2C_0λ. ∎

---

## 3. Balanced references: a substitute for the Key Lemma

For A, B > 0 put α = B/(A+B), β = A/(A+B), so α + β = 1 and αA = βB. For ξ ∈ (ℝ∪{∞})∖{0} let
Φ(ξ; A, B) := α log(|ξ+A|/|ξ|) + β log(|ξ−B|/|ξ|), Φ(∞) = 0. Put κ := 1/5.

**Lemma 5.** (E1) Φ(ξ;A,B) ≤ 0 if ξ ∉ (−e^{−κ}A, e^{−κ}B).
(E2) There is an absolute constant C_κ such that for 0 < ξ < e^{−κ}B
 Φ(ξ;A,B) ≤ C_κ[log(B/ξ) + log(min(A,B)/min(A,ξ))], and for −e^{−κ}A < ξ < 0
 Φ(ξ;A,B) ≤ C_κ[log(A/|ξ|) + log(min(A,B)/min(|ξ|,B))]. All logarithms on the right are ≥ 0.

*Proof.* (E1) is Elementary Inequality 1 of [AN]; here is the proof with κ = 1/5. If ξ > B or ξ < −A (or ξ = ∞), concavity of log gives Φ ≤ log(α(ξ+A)/ξ + β(ξ−B)/ξ) = log(1 + (αA−βB)/ξ) = 0 (for ξ < −A replace ξ by −ξ and exchange A and B). If e^{−κ}B ≤ ξ ≤ B: |ξ−B|/ξ ≤ e^κ − 1 and |ξ+A|/ξ ≤ 1 + e^κA/B, so Φ ≤ αe^κA/B + β log(e^κ−1) = β(e^κ + log(e^κ−1)), and e^{1/5} + log(e^{1/5}−1) = 1.2214… − 1.5078… < 0. The case −A ≤ ξ ≤ −e^{−κ}A is symmetric.
(E2) By symmetry let 0 < ξ < e^{−κ}B; so log(B/ξ) ≥ κ. We have Φ ≤ α log(1+A/ξ) + β log(B/ξ).
If A ≤ ξ: Φ ≤ log 2 + log(B/ξ) ≤ (1 + (log 2)/κ) log(B/ξ).
If A > ξ: Φ ≤ log 2 + log(A^αB^β/ξ), and A^αB^β ≤ αA + βB = 2AB/(A+B) ≤ 2min(A,B); so Φ ≤ log 4 + log(min(A,B)/ξ), where ξ = min(A,ξ). If min(A,B) ≥ e^κξ, log 4 ≤ (log 4/κ)log(min(A,B)/ξ). If min(A,B) < e^κξ, then, because B > e^κξ, min(A,B) = A < e^κξ, so Φ ≤ log 4 + κ ≤ ((log 4+κ)/κ)log(B/ξ). ∎

**Base point, excluded index.** For x ∈ 𝕋_i, 1 ≤ m ≤ n, and k ∈ {∅} ∪ {0,…,m−1} (k = ∅ means that nothing is excluded) let U_m^{(k)} := Σ_{j<m, j≠k}∫𝖪(·,y)dν_j(y), so U_m^{(∅)} = U_m, and

  d := min(1, dist(x, P_j ∩ 𝕋_i : 1 ≤ j < m, j ≠ k)), D := log^+(1/|z(x) − x_0|) if k ≠ 0, D := 0 if k = 0. (3.1)

**Lemma 6 (balanced references).** Let x ∈ 𝕋_i, 1 ≤ m ≤ n, k as above, d > 0, 0 < a, b ≤ 1. Put A = 2tan(a/2), B = 2tan(b/2), α = B/(A+B), β = A/(A+B). Then

  αU_m(x−a) + βU_m(x+b) ≤ U_m^{(k)}(x) + C_2[(λ+1)ab + ℓ(1 + log(1/d)) + D]. (3.2)

*Proof.* If D = ∞ (z(x) = x_0 ∈ Γ, k ≠ 0) there is nothing to prove. For p ∈ 𝕋_i let ξ(p) = 2tan((p−x)/2) ∈ ℝ∪{∞}, with ξ(x+π) = ∞. For Y ∈ 𝕋_i, |Y−x| < π, and p ≠ x, the identity e(Y)−e(p) = 2i e((Y+p)/2)sin((Y−p)/2) gives
  |e(Y)−e(p)|/|e(x)−e(p)| = cos((Y−x)/2)|ξ(Y)−ξ(p)|/|ξ(p)| ≤ |ξ(Y)−ξ(p)|/|ξ(p)| (= cos((Y−x)/2) ≤ 1 if ξ(p) = ∞). (3.3)

*States.* A state is a pair (A′,B′) of positive numbers; it stands for the references Y^− = x − a′ and Y^+ = x + b′ with 2tan(a′/2) = A′, 2tan(b′/2) = B′, and for the probability measure π = α′δ_{Y^−} + β′δ_{Y^+}, α′ = B′/(A′+B′), β′ = A′/(A′+B′). Start with S_m = (A,B); go down in j from m−1 to 0 and define S_j from S_{j+1} = (A_{j+1},B_{j+1}):
- if j = 0, or j = k, or x_j ∉ Γ_i: S_j = S_{j+1};
- otherwise let Q_j = {ξ(p): p ∈ P_j} (0 ∉ Q_j because d > 0) and I = (−e^{−κ}A_{j+1}, e^{−κ}B_{j+1}). If Q_j ∩ I = ∅: S_j = S_{j+1}. If Q_j ∩ I ≠ ∅ (a **switch**): B_j := min(Q_j ∩ I ∩ (0,∞)) if this set is not empty, B_j := B_{j+1} otherwise; A_j := min{|ξ|: ξ ∈ Q_j ∩ I ∩ (−∞,0)} if not empty, A_j := A_{j+1} otherwise.

At a switch the new references are positions of x_j. Going from S_{j+1} to S_j, mass is moved only onto positions of x_j: if only B changes, then α_j = B_j/(A+B_j) < α_{j+1}, so π_j is obtained from π_{j+1} by moving the mass β_{j+1} from the old Y^+ and the mass α_{j+1} − α_j from Y^− to the new Y^+; similarly if only A changes; if both change, all mass is moved to positions of x_j. By (1.5) and U_j ≤ M_j, for j ≥ 1:

  ∫U_jdπ_{j+1} ≤ ∫U_jdπ_j + log(1/τ)·1{switch at j}. (3.4)

Since U_{j+1} = U_j + ∫𝖪(·,y)dν_j(y) and U_0 = 0, summing over j = m−1, …, 0 gives, with J_j := ∫∫𝖪(Y,y)dν_j(y)dπ_{j+1}(Y) and S the number of switches,

  αU_m(x−a) + βU_m(x+b) = ∫U_mdπ_m ≤ Σ_{j=0}^{m−1}J_j + S log(1/τ). (3.5)

Let Δ_j := J_j − ∫𝖪(x,y)dν_j(y) for j ≠ k. Then the right side of (3.5) is U_m^{(k)}(x) + Σ_{j≠k}Δ_j + J_k + S log(1/τ) (the terms ∫𝖪(x,y)dν_j are finite because d > 0 and D < ∞). By Lemma 2(c), J_k ≤ C. If k ≠ 0, Δ_0 ≤ C − log|z(x)−x_0| + log c ≤ C + D by (1.3).

*Logarithmic part.* Let 1 ≤ j < m, j ≠ k. Write 𝖪 = s + 𝗄 and Δ_j = Δ_j^{log} + Δ_j^{sm}. If x_j ∉ Γ_i, Δ_j^{log} = 0. If x_j ∈ Γ_i, then for Y ∈ 𝕋_i, ∫s(Y,y)dν_j(y) = Σ_p log|e(Y)−e(p)|, where p runs over the positions of x_j (a position counted twice if θ_j = −θ_j on an arc). By (3.3), Δ_j^{log} ≤ Σ_pΦ(ξ(p); A_{j+1},B_{j+1}). By (E1) the terms with ξ(p) ∉ I are ≤ 0. If ξ(p) ∈ I, there is a switch at j, and by (E2) and by the choice of the new state (if ξ(p) > 0 then B_j ≤ ξ(p) and min(A_j,B_j) ≤ min(A_{j+1},ξ(p)); similarly if ξ(p) < 0),
  Φ(ξ(p);A_{j+1},B_{j+1}) ≤ C_κ[log(A_{j+1}B_{j+1}/(A_jB_j)) + log(min(A_{j+1},B_{j+1})/min(A_j,B_j))].
There are at most two positions. Summing over the switches and telescoping, Σ_jΔ_j^{log} ≤ 2C_κ[log(AB/(A_0B_0)) + log(min(A,B)/min(A_0,B_0))]. Each of A_0, B_0 is the initial value or |ξ(p)| ≥ |p − x| ≥ d for a position p of a node j ≠ k, 1 ≤ j < m; and A, B ≤ 2tan(1/2) < 1.1. So Σ_jΔ_j^{log} ≤ C(1 + log(1/d)). At each switch A_jB_j ≤ e^{−κ}A_{j+1}B_{j+1}, hence S ≤ κ^{−1}log(AB/(A_0B_0)) ≤ C(1+log(1/d)), and S log(1/τ) ≤ Cℓ(1+log(1/d)).

*Smooth part.* Split {1,…,m−1} into maximal intervals R on which S_{j+1} is constant (a switch index j belongs to the interval of the old state). Let R be such an interval, with state (A′,B′), references x − a′, x + b′ and weights α′, β′, and let H(y) := Σ_{j∈R, j≠k}∫𝗄(y,w)dν_j(w) for y ∈ 𝕋_i. If R = {l,…,l′}, then Σ_{j∈R}ν_j = σ_{l′+1} − σ_l + (l′−l+1)μ̃ and ∫∂_y^p𝗄(y,w)dμ̃(w) = 0 by Lemma 2(b), so Lemma 4, applied to w ↦ ∂_y^p𝗄(y,w), p ≤ 2, gives ‖H‖_{C²(𝕋_i)} ≤ C(λ+1) (the term of j = k, if k ∈ R, contributes at most C). Moreover
  Σ_{j∈R,j≠k}Δ_j^{sm} = α′H(x−a′) + β′H(x+b′) − H(x).
For h ∈ C²(𝕋_i) and 0 < a′, b′ ≤ 1 this expression is at most a′b′‖h‖_{C²}: indeed 2tan(a′/2) = a′(1+u), 2tan(b′/2) = b′(1+v) with 0 ≤ u, v ≤ 0.1max(a′,b′)², so
|β′b′ − α′a′| = |A′b′ − B′a′|/(A′+B′) = a′b′|u−v|/(A′+B′) ≤ 0.1a′b′ and α′a′² + β′b′² = (B′a′²+A′b′²)/(A′+B′) ≤ 1.1a′b′; now use Taylor's formula at x. (This is where the balance αA = βB is used: the terms of first order cancel.)
Since a′ ≤ A′, b′ ≤ B′, and the products A′B′ decrease by a factor ≤ e^{−κ} from one interval to the next, Σ_R a′b′ ≤ AB/(1−e^{−κ}) ≤ Cab. So Σ_jΔ_j^{sm} ≤ C(λ+1)ab. Collecting all bounds gives (3.2). ∎

*Remark.* For a circle (𝗄 = 0) the smooth part is absent; the lemma then contains the comparison that underlies the Key Lemma of [AN] and its Möbius transfer to circles. For general K the smooth part is controlled by the excess λ itself. The balance makes its contribution quadratic in the distances, and the switching makes the distances decrease geometrically.

---

## 4. Comparison of values

**Lemma 7.** Let 1 ≤ m ≤ n, x, x_* ∈ 𝕋_i, |x − x_*| ≤ 1/2, k ∈ {∅}∪{0,…,m−1}, and let d > 0 and D be given by (3.1) for x and k. Then

  U_m(x_*) ≤ U_m^{(k)}(x) + C_3[(λ+1)|x−x_*| + ℓ(1+log(1/d)) + D]. (4.1)

*Proof.* If x = x_*: U_m(x) − U_m^{(k)}(x) ≤ C by Lemma 2(c) (or = 0 if k = ∅). Let s = |x−x_*| > 0; by reflection we may assume x_* = x − s. By (1.6), ∫_{x+1/2}^{x+1}U_m^−dy ≤ C_0λ, so there is b ∈ [1/2,1] with U_m(x+b) ≥ −2C_0λ. Apply Lemma 6 with a = s. Here A ≤ 1.1s and B ≥ 1/2, so β ≤ 3s. Since U_m(x_*) ≤ λ,
  U_m(x_*) = αU_m(x_*) + βU_m(x_*) ≤ [αU_m(x_*) + βU_m(x+b)] + β(2C_0λ + λ) ≤ U_m^{(k)}(x) + C_2[(λ+1)s + ℓ(1+log(1/d)) + D] + 3s(2C_0+1)λ. ∎

---

## 5. Averages

Fix an even φ ∈ C_c^∞((−1,1)), φ ≥ 0, ∫φ = 1, and φ_r(t) = r^{−1}φ(t/r), 0 < r ≤ 1/8. For functions and measures on 𝕋_*, φ_r* denotes convolution on every 𝕋_i; it preserves evenness, and φ_r*μ̃ = μ̃. For 1 ≤ m ≤ n put V_m := φ_r*U_m, V_m^{(2)} := φ_r*V_m, and L := ℓ(1 + log n + log(1/r)).

**Lemma 8.** (a) U_m ≤ V_m + C_4(r(λ+1) + L) and U_m ≤ V_m^{(2)} + C_4(r(λ+1) + L) on 𝕋_*.
(b) ‖V_m′‖_∞ ≤ C_4(λ + 1 + L/r).

*Proof.* Let x_* ∈ 𝕋_i, J ⊂ 𝕋_i an interval of length ≤ 4r, and η a measure on J with density ≤ C/r. For x ∈ J outside a finite set, let d(x), D(x) be given by (3.1) with k = ∅. The set F of positions on 𝕋_i of the nodes 1 ≤ j < m has at most 2n points, so |{x ∈ J: d(x) < t}| ≤ min(4r, 4nt) and
 ∫_J log(1/d(x))dx = ∫_0^∞|{x∈J: d(x) < e^{−u}}|du ≤ ∫_0^∞min(4r, 4ne^{−u})du ≤ 4r(1 + log^+(n/r)).
Also |{x ∈ 𝕋_i: |z(x)−x_0| < t}| ≤ Ct^{1/2} for every x_0 ∈ ℂ (on a curve |z_i(x)−z_i(y)| ≥ c|x−y|, so the set lies in an interval of length ≤ Ct ≤ Ct^{1/2} for t ≤ 1; on an arc |F_i(cos x)−F_i(cos y)| ≥ c|cos x−cos y|, so cos x lies in an interval of length ≤ Ct and x in at most two intervals of length ≤ Ct^{1/2}), so ∫_J D(x)dx ≤ ∫_0^∞min(4r, Ce^{−u/2})du ≤ Cr(1+log(1/r)). Hence

  ∫[ℓ(1+log(1/d)) + D]dη ≤ C(1+ℓ(1+log n+log(1/r))) ≤ CL. (5.1)

(a) Let |x_*−x| ≤ 2r ≤ 1/4. Lemma 7 (k = ∅) gives U_m(x_*) ≤ U_m(x) + C_3[2r(λ+1) + ℓ(1+log(1/d(x))) + D(x)] for a.e. x. Average over x with the weight φ_r(x_*−x), or φ_r*φ_r(x_*−x) (supported in |x_*−x| ≤ 2r, density ≤ C/r), and use (5.1).
(b) Fix x and S := max_{|y−x|≤r}U_m(y), attained at y_* (U_m is upper semicontinuous). Since ∫φ_r′ = 0, V_m′(x) = ∫(U_m(y)−S)φ_r′(x−y)dy, so |V_m′(x)| ≤ Cr^{−2}∫_{|y−x|≤r}(S−U_m(y))dy. For a.e. such y, Lemma 7 with x_* := y_* and base point y gives S − U_m(y) ≤ C_3[2r(λ+1) + ℓ(1+log(1/d(y))) + D(y)]; now integrate and use (5.1). ∎

**Lemma 9.** Let σ_m^r := φ_r*σ_m, 0 ≤ m ≤ n (a smooth, neutral, even density). Then 𝒦σ_m^r = V_m + e_m with ‖e_m‖_{C¹(𝕋_*)} ≤ C_5r²λ (V_0 = 0).

*Proof.* By Fubini's theorem 𝒦σ_m^r(x) = ∫D¹(x,y)dσ_m(y), V_m(x) = ∫D²(x,y)dσ_m(y), D¹(x,y) = ∫𝖪(x,y+t)φ_r(t)dt, D²(x,y) = ∫𝖪(x+t,y)φ_r(t)dt. The s-parts of D¹ and D² are equal: log|e(x)−e(y+t)| = log|e(x−y−t)−1| and log|e(x+t)−e(y)| = log|e(x−y+t)−1|, and φ_r is even; on arcs log|e(x)−e(−(y+t))| = log|e(x+y+t)−1| = log|e(x+t)−e(−y)|. So D¹−D² = ∫[𝗄(x,y+t)−𝗄(x+t,y)]φ_r(t)dt, and by Taylor's formula and ∫tφ_r = 0 its norm in C³(𝕋_*×𝕋_*) is ≤ Cr². Apply Lemma 4 to y ↦ ∂_x^p(D¹−D²)(x,y), p = 0, 1. ∎

---

## 6. Energy

Let 𝓔_m := 𝓔(σ_m^r) ≥ 0, 0 ≤ m ≤ n (Lemma 3), and E := C_6(r(λ+1) + L), where C_6 ≥ C_4 + 1 is chosen in Lemma 10.

**Lemma 10 (energy recursion).** For 0 ≤ m < n: 𝓔_{m+1} ≤ 𝓔_m − 2M_m + 2E.

*Proof.* σ_{m+1}^r = σ_m^r + τ_m, τ_m := φ_r*ν_m − μ̃ (neutral). So 𝓔_{m+1} = 𝓔_m − 2∫𝒦σ_m^rdτ_m + 𝓔(τ_m).
*Cross term.* By Lemma 9 and since V_m has μ̃-mean 0 (∫φ_r*U_mdμ̃ = ∫U_mdμ̃ = 0),
  ∫𝒦σ_m^rdτ_m = ∫V_m^{(2)}dν_m + ∫(φ_r*e_m)dν_m − ∫e_mdμ̃ ≥ ∫V_m^{(2)}dν_m − 2C_5r²λ.
If m = 0 this is ≥ 0 = M_0. If m ≥ 1, V_m^{(2)} is even, so ∫V_m^{(2)}dν_m = V_m^{(2)}(θ_m), and by Lemma 8(a) and (1.5) V_m^{(2)}(θ_m) ≥ U_m(θ_m) − C_4(r(λ+1)+L) ≥ M_m − log(1/τ) − C_4(r(λ+1)+L).
*Self-energy.* By Lemma 2(b), 𝓔(τ_m) = −∬𝖪 d(φ_r*ν_m)d(φ_r*ν_m), and −𝖪 ≤ C on different components, −𝖪(x,y) ≤ C + log(1/|x−y|) + 1_{arc}log(1/|x+y|) on one component (distances on 𝕋_i, logarithms truncated at 0). φ_r*ν_m is a probability measure with density ≤ C/r, so the integral of log^+(1/|x−y|) is at most sup_x∫log^+(1/|x−y|)d(φ_r*ν_m)(y) ≤ log(1/r) + C; the same for log^+(1/|x+y|). So 𝓔(τ_m) ≤ 2log(1/r) + C.
Since log(1/τ) ≤ L, log(1/r) ≤ L, 1 ≤ L, r² ≤ r, the lemma holds for a suitable C_6. ∎

**Lemma 11 (energy at low excess).** Let 0 ≤ m ≤ n and M_m ≤ E. Put Λ := C_4(λ+1+L/r). Then 𝓔_m ≤ 𝓑 := C_7(E^{3/4}Λ^{5/4} + r⁴λ²).

*Proof.* m = 0 is trivial. Let m ≥ 1. V_m is an average of U_m, so V_m ≤ M_m ≤ E, and ∫V_mdμ̃ = 0; hence ∫|V_m|dμ̃ ≤ 2E and ‖V_m‖_{L¹(dx)} ≤ CE. By Lemma 8(b), ‖V_m′‖_∞ ≤ Λ. Let S = ‖V_m‖_∞ = |V_m(y_0)|. Then |V_m| ≥ S/2 on an interval of length min(S/Λ, 2π), so ‖V_m‖_{L¹} ≥ ½S min(S/Λ,2π), i.e. S ≤ C((EΛ)^{1/2} + E). Since E ≤ CΛ (r ≤ 1), S ≤ C(EΛ)^{1/2}, ‖V_m‖²_{L²} ≤ S‖V_m‖_{L¹} ≤ CE^{3/2}Λ^{1/2}. By Cauchy–Schwarz in Fourier coefficients,
  ‖V_m‖²_{H^{1/2}} ≤ ‖V_m‖²_{L²} + ‖V_m‖_{L²}‖V_m′‖_{L²} ≤ C(E^{3/2}Λ^{1/2} + E^{3/4}Λ^{1/4}Λ) ≤ CE^{3/4}Λ^{5/4}.
By Lemma 9 and Lemma 3 (σ_m^r is neutral and even), 𝓔_m = −⟨𝒦σ_m^r,σ_m^r⟩ ≤ ‖V_m+e_m‖_{H^{1/2}}‖σ_m^r‖_{H^{−1/2}} ≤ ‖V_m+e_m‖_{H^{1/2}}(𝓔_m/c_0)^{1/2}, so 𝓔_m ≤ c_0^{−1}‖V_m+e_m‖²_{H^{1/2}} ≤ C(‖V_m‖²_{H^{1/2}} + ‖e_m‖²_{C¹}), and ‖e_m‖_{C¹} ≤ C_5r²λ. ∎

**Lemma 12 (maximum by energy).** For 0 ≤ m ≤ n and 0 < ρ ≤ 1/8: max V_m ≤ C_8[(𝓔_m log(e/ρ))^{1/2} + ρΛ + r²λ].

*Proof.* Let V_m attain its maximum at y_0 ∈ 𝕋_i and η := φ_ρ(·−y_0)dx − μ̃, a neutral measure. By Lemma 8(b), V_m(y_0) ≤ ∫V_mdη + ρΛ (V_m has μ̃-mean 0). By Lemma 9, ∫V_mdη = ⟨𝒦σ_m^r,η⟩ − ∫e_mdη, and |⟨𝒦σ_m^r,η⟩| ≤ 𝓔_m^{1/2}𝓔(η)^{1/2} by the Cauchy–Schwarz inequality for the form 𝓔, which is positive semidefinite on neutral distributions (Lemma 3; η need not be even). As in Lemma 10, 𝓔(η) = −∬𝖪φ_ρφ_ρ ≤ 2log(1/ρ) + C. ∎

---

## 7. Proposition 13 (the excess is logarithmic)

**Proposition 13.** There is C_9 = C_9(K) such that λ ≤ C_9ℓ(1+log n) for all n ≥ 1.

*Proof.* If λ = 0 there is nothing to prove. Otherwise λ = M_m for some 1 ≤ m ≤ n. By (1.5) and Lemma 8(a), for every r ∈ (0,1/8],

  λ = M_m ≤ U_m(θ_m) + log(1/τ) ≤ V_m(θ_m) + C_4(r(λ+1)+L) + log(1/τ) ≤ max V_m + E. (7.1)

*Energies.* For 0 ≤ j ≤ n: 𝓔_j ≤ 𝓑 + 2E. (7.2) Induction on j: 𝓔_0 = 0. Let (7.2) hold for j < n. If M_j ≥ E, Lemma 10 gives 𝓔_{j+1} ≤ 𝓔_j ≤ 𝓑 + 2E. If M_j < E, Lemma 11 gives 𝓔_j ≤ 𝓑, and Lemma 10 with M_j ≥ 0 gives 𝓔_{j+1} ≤ 𝓑 + 2E.

By (7.1), (7.2) and Lemma 12, for all r, ρ ∈ (0,1/8],

  λ ≤ C_8[((𝓑+2E)log(e/ρ))^{1/2} + ρΛ + r²λ] + E. (7.3)

Suppose λ ≥ r^{−2}ℓ(1+log n) for some r ∈ (0,1/8]; then λ ≥ 1. Since L = ℓ(1+log n+log(1/r)) ≤ ℓ(1+log n)(1+log(1/r)) ≤ r²(1+log(1/r))λ ≤ rλ (r(1+log(1/r)) ≤ 1 for 0 < r ≤ 1), we get E ≤ C_6(2rλ + rλ) = 3C_6rλ and Λ ≤ C_4(2λ + r(1+log(1/r))λ) ≤ 3C_4λ. Hence 𝓑 ≤ C[(rλ)^{3/4}λ^{5/4} + r⁴λ²] ≤ Cr^{3/4}λ² and 2E ≤ Cr^{3/4}λ² (λ ≥ 1, r ≤ 1). Now (7.3) reads

  λ ≤ C_{10}[r^{3/8}(log(e/ρ))^{1/2} + ρ + r]λ, (7.4)

where C_{10} depends only on K: the constants in Lemmas 6–12 do not depend on r, ρ, n, τ or the sequence. Choose first ρ := min(1/8, 1/(8C_{10})), then r ∈ (0,1/8] so small that C_{10}r^{3/8}(log(e/ρ))^{1/2} ≤ 1/8 and C_{10}r ≤ 1/8. Both depend only on K. Then (7.4) gives λ ≤ (3/8)λ, which is impossible since λ ≥ 1. So λ < r^{−2}ℓ(1+log n) for this fixed r = r(K), and C_9 := r^{−2}. ∎

*Remark (why the loop closes).* The first-order term r(λ+1) in Lemma 8 cannot be avoided in general (a corner of the limiting potential). It is harmless because V_m is Lipschitz with a constant ≈ λ, not λ/r (Lemma 8(b)): so the energy at low excess is ≲ r^{3/4}λ², and the maximum of V_m is then ≲ r^{3/8}λ. Without Lemma 7 one would only get the Lipschitz constant λ/r and the argument would fail by a power of r.

---

## 8. Proof of Theorem 1

Theorem 1′ is Proposition 13. Part 1: ‖w_n‖_K = c^ne^{M_n} ≤ c^n(en)^{C_9ℓ}.

**Part 2.** n = 1: w_1′ = 1. Let n ≥ 2, λ as in §1.4 for this n; by Proposition 13, λ + 1 ≤ C(K,τ)(1+log n). In this part C(K,τ) may change from line to line.

*Chains.* Let x ∈ 𝕋_i, k ∈ {∅}∪{0,…,n−1}, and let d > 0, D < ∞ be given by (3.1) for x, k and m = n. By (1.6) there is y_0 ∈ 𝕋_i with U_n(y_0) ≥ −C_0λ. Choose y_1, …, y_{R−1} ∈ 𝕋_i, R ≤ 30, such that |y_{q}−y_{q−1}| ≤ 1/2 for 1 ≤ q ≤ R, y_R := x, and for 1 ≤ q ≤ R−1: dist(y_q, P_j) ≥ 1/(100n) for all 1 ≤ j < n with x_j ∈ Γ_i, and |z(y_q)−x_0| ≥ t_0. This is possible: points of 𝕋_i within 1/(100n) of one of the ≤ 2n positions have measure ≤ 1/25; {|z(y)−x_0| < t_0} has measure ≤ Ct_0^{1/2} ≤ 1/50 for a suitable constant t_0 (see the proof of Lemma 8); so every interval of length 1/8 contains admissible points. Apply Lemma 7 with x_* := y_{q−1}, base point y_q and k = ∅ for q < R, and with base point x and the given k for q = R:

  U_n^{(k)}(x) ≥ −C(λ+1) − Cℓ(1+log n) − C[ℓ(1+log(1/d)) + D]. (8.1)

*k ≥ 1.* Let θ_k ∈ 𝕋_i. For x near θ_k, log|w_n(z(x))| − log|z(x)−x_k| = (n−1)log c + U_n^{(k)}(x), and U_n^{(k)} is continuous at θ_k, because no node j ≠ k has a position at θ_k and z(θ_k) ≠ x_0. So log|w_n′(x_k)| = (n−1)log c + U_n^{(k)}(θ_k). By (1.8), d ≥ min(1,c_2τn^{−2}) (the positions of x_k itself are excluded) and D ≤ log(n²/(c_2τ)) + C. (8.1) gives log|w_n′(x_k)| ≥ (n−1)log c − C(K,τ)(1+log n).
*k = 0, x_0 ∈ Γ.* The same argument with base point θ_0 and k = 0 (then D = 0).
*k = 0, x_0 ∈ D_i.* Γ_i is a curve and, as in (1.3), log|x_0−x_j| = ∫log|z(y)−x_j|dν_0(y) for j ≥ 1. So log|w_n′(x_0)| = Σ_{1≤j<n}log|x_0−x_j| = (n−1)log c + ∫U_n^{(0)}dν_0. By (8.1) with k = 0 (D = 0), for ν_0-a.e. y (ν_0 ≪ dx) U_n^{(0)}(y) ≥ −C(K,τ)(1+log n) − Cℓlog(1/d(y)), where d(y) = min(1, min_j|y−θ_j|) over the nodes 1 ≤ j < n on Γ_i. It remains to show ∫log(1/d)dν_0 ≤ C(K,τ)(1+log n). For large n the intervals I_j = {|y−θ_j| < n^{−10}} are disjoint by (1.8). Outside their union log(1/d) ≤ 10log n. For y ∈ I_j, |z(y)−x_0| ≥ |x_j−x_0| − Cn^{−10} ≥ ½c_1τn^{−2}, and the Poisson kernel of the smooth domain D_i satisfies P(x_0,ζ) ≤ C dist(x_0,Γ_i)/|x_0−ζ|² ≤ C/|x_0−ζ|, so ν_0 has density ≤ Cn²/τ on I_j, and ∫_{I_j}log(1/|y−θ_j|)dν_0 ≤ Cτ^{−1}n²·n^{−10}(1+log n). Summing over ≤ n nodes, the total is ≤ C(K,τ). (For the finitely many small n enlarge the constant.)
This proves part 2.

**Part 3.** Λ_1 = 1. Let n ≥ 2, η := min(n^{−2},δ_0). For z ∈ K with |z−x_k| ≥ η: |w_n(z)/(z−x_k)| ≤ η^{−1}‖w_n‖_K. If |z−x_k| < η, then w_n(z)/(z−x_k) = ∫_0^1w_n′(x_k+t(z−x_k))dt, and for every ζ with |ζ−x_k| ≤ η Cauchy's estimate on |u−ζ| = η and the Bernstein–Walsh inequality |w_n(u)| ≤ ‖w_n‖_Ke^{ng(u)} give |w_n′(ζ)| ≤ η^{−1}‖w_n‖_Ke^{nG(η)} ≤ Cn²‖w_n‖_K (nG(η) ≤ C, see §1.5). So |w_n(z)/(z−x_k)| ≤ Cn²‖w_n‖_K on K. With parts 1 and 2,
  |L_{k,n}(z)| = |w_n(z)/(z−x_k)|/|w_n′(x_k)| ≤ Cn²·c^n(en)^{C_9ℓ}·c^{−n}C(K,τ)n^{C(K,τ)} on K,
and Λ_n ≤ n max_k‖L_{k,n}‖_K ≤ C(K,τ)n^{C(K,τ)}. ∎

---

## 9. Edge cases, checks, numerics

- **Small r.** r and ρ are fixed once and for all, depending only on K; all lemmas hold for every r ∈ (0,1/8]. In (7.4) the powers of r come only from E (first order, r^{3/4}) and Λ (no power of r): this is the crucial point, checked line by line.
- **m = 0 and x_0.** The recursion starts with 𝓔_0 = 0. The node x_0 enters only through ν_0 (a probability measure on 𝕋_*), the term D, and the first self-energy.
- **Circle.** For K the circle and x_0 ∈ 𝕋, 𝗄 = 0 and M_m = s(m)log 2 (s = binary digit sum, Calvi–Phung), so max_{m≤n}M_m = log n for n = 2^k: Proposition 13 is sharp up to the constant. `code_A/leja_excess.py` reproduces this exactly.
- **Numerics** ([numerical], not used in proofs; single process). `code_A/leja_excess.py 512 32768`: max_{m≤n}M_m/log n = 0.70–0.75 for n = 512 on the ellipses w + a/w (a = 0.5, 0.9) and on w + 0.3/w + 0.2/w². `code_A/leja_components.py 1024 65536` (capacity from the equilibrium equation): 0.70–0.91 for 16 ≤ n ≤ 1024 on [−2,2], on the arc {t + 0.4it²}, and on this arc together with an ellipse. `code_A/check_comparison.py 2048 65536 4000`: the constants needed in Lemma 6 and Lemma 7 (with ℓ = 1) stay between 0.48 and 0.74 for m = 128, 512, 2048 on three curves, with no growth in m.
- **Consistency with known lower bounds.** Pouchol (arXiv:2607.01836) proves limsup Λ_n(W_n(K)/n)^{1/2} ≥ 2^{−1/2}; for smooth outer boundaries the Widom factors W_n are bounded, so Λ_n ≥ cn^{1/2} infinitely often; no conflict.
- **What is not used.** Lemma 2 of [AN] (the Key Lemma) is not used; only the elementary inequality (E1), reproved here, and the Separation Lemma.

---

## 10. Match with the sheet, and what stays open

The sheet (precise restatement of N162) asks to extend the bounds of [AN] to K ⊂ ℂ: "prove subexponential growth of Λ_n [known: Totik 2023], and for uniformly perfect K ⊂ ℂ prove polynomial growth, e.g. …; in particular, find a substitute for the Key Lemma valid for complex points." Theorem 1 proves polynomial growth for Leja sequences on every compact set whose outer boundary consists of finitely many disjoint C^∞ Jordan curves and arcs: smooth Jordan domains (ellipses, lemniscate domains without critical points on the boundary), the same with holes, finite unions of disjoint discs, smooth arcs, finite unions of intervals and curves, and so on. The substitute for the Key Lemma is Lemma 6.
Open: general uniformly perfect K ⊂ ℂ (no ordering of the points at small scales), outer boundaries with corners or cusps, or of finite smoothness, τ-Leja sequences with points inside K̂ for τ < 1, sharp exponents.

---

## 11. Novelty

Searches. The second literature sweep of this project (21 December 2026, `catalog/recheck/sweep2_E2.md`, N162 block; about 60 arXiv queries, zbMATH, Crossref, HAL, citing papers of [AN], Taylor–Totik, Totik, Calvi–Phung, Pritsker) found no polynomial bound for genuine Leja sequences beyond the line and the disc, and derived exp(C log² n) for smooth outer boundaries. Additional searches on 21 December 2026: web search on Leja sequences and smooth Jordan curves; arXiv API queries all:Leja AND all:Lebesgue (11 results), abs:"Leja points" (21), all:"Leja sequence" AND all:polynomial (12). Closest results: Irigoyen (Ann. Polon. Math. 119 (2017)) bounds Λ_n polynomially for the images of disc Leja points under the exterior conformal map of a curve; these points are in general not Leja points of the curve. Totik (J. Approx. Theory 287 (2023)): Λ_n^{1/n} → 1 for every nonpolar K. Pouchol (arXiv:2607.01836): real line, exponent 1.63 for finite unions of intervals.
Verdict: Theorem 1 NEW AS FAR AS WE CAN TELL (for K ⊂ ℝ it is contained in [AN], with better exponents there).
Credits. The switching of reference points and the elementary inequality (E1) are from [AN] (Lemma 2 there); the idea that smooth linear statistics of a Leja sequence are bounded by the excess was noted in the sweep block; energy estimates for greedy sequences go back to Pritsker and Steinerberger. New here: references balanced on both sides of the base point (Lemma 6), the resulting comparison inequality (Lemma 7), and the closing of the loop through the monotonicity of a smoothed energy (Lemmas 8–12).

---

## 12. Where an auditor should attack

1. Lemma 6, smooth part: the claim ‖H‖_{C²} ≤ C(λ+1) for every block, which rests on Lemma 4 and on the zero mean of 𝗄(y,·); and the geometric decay of the products A′B′.
2. Lemma 4: the index-0 and injectivity argument, in particular on arc components (even functions) and for several components.
3. Lemma 3: the strict positivity on H^{−1/2}_+ (distributions, not only measures).
4. Lemma 8(b) and Lemma 11: that the Lipschitz constant of V_m is C(λ+1) + CL/r, with no r^{−1}λ.
5. Proposition 13: the dependence of every constant on r (none except through L, E, Λ, r²λ), and the order of choice of ρ and r.
6. Lemma 1 on arcs: smoothness and positivity of the symmetrized density at the endpoints.

---

## 13. Proposed sheet text (LaTeX)

\textbf{Smooth outer boundaries.} Let $K\subset\C$ be compact and let its outer boundary be a finite union of disjoint $C^\infty$ Jordan curves and arcs.
Then every Leja sequence of $K$ (any starting point in $K$) satisfies $\|w_n\|_K\le Cn^C\operatorname{cap}(K)^n$, $|w_n'(x_k)|\ge C^{-1}n^{-C}\operatorname{cap}(K)^n$ and
$\Lambda_n\le Cn^C$ for all $n$, with $C$ depending only on $K$; the same holds for $\tau$-Leja sequences whose points $x_j$, $j\ge1$, lie on the outer boundary, with $C=C(K,\tau)$.
\emph{Proof in brief.} In the parameter $\theta$ in which the equilibrium measure is uniform, $\log|z-w|$ is $\log|e^{i\theta}-e^{i\varphi}|$ (twice this, with the reflected point, on arcs) plus a smooth kernel with zero mean. Smooth linear statistics of the first $m$ points are bounded by the excess $M_m=\log(\|w_m\|_K/\operatorname{cap}(K)^m)$. For a base point $x$ one compares $\log|w_m|$ at $x$ with its values at two reference points balanced on both sides of $x$, and runs the switching strategy of \cite{AN} downwards in the index; the balance makes the smooth part contribute only $O(\lambda\,ab)$, $\lambda=\max_{m\le n}M_m$, for references at distances $a,b$. This gives $\log|w_m(x_*)|\le\log|w_m(x)|+C(\lambda|x-x_*|+\log(n/\operatorname{dist}(x,\{x_j\})))$, so the averages of $\log|w_m|$ over arcs of length $r$ are Lipschitz with constant $O(\lambda)$, uniformly in $r$. The energy of the discrepancy, smoothed at scale $r$, decreases whenever $M_m$ exceeds $C(r\lambda+\log n)$; together these facts give $\lambda\le C(K)\log n$.
\emph{Credit.} New as far as we can tell; the switching of references and the elementary inequality are from \cite{AN}.
\emph{Still open:} general uniformly perfect $K$; corners, cusps and finite smoothness; $\tau$-Leja points inside the hull.

## 14. Errata after the audit (22 December 2026; one sentence of a proof, references, wording; no statement is changed)

The hostile audit (`audit_hostile_A.md`) and the two independent reconstructions (`blind_reconstruction_A.md`, from the statement alone; `blind_reconstruction_B.md`, from the statements of the lemmas) found Theorem 1 correct as stated; the audit and the second reconstruction also found Theorem 1′ correct. The following texts replace or complete the places named in them.

**F1 (Section 2, proof of Lemma 3, "Strict positivity").** The parenthesis "(f̄ is a measure on Γ with a bounded density with respect to arc length; on arcs, two densities on the two sides are added)" is false at the end points of arcs, where the density is of order dist^{−1/2}, because |z_i′(θ)| = |F_i′(cos θ) sin θ|. Read instead: "(f̄ is a finite signed measure on Γ, and ∬|log|z−w|| d|f̄| d|f̄| < ∞ by Lemma 2(c). For a radial mollifier χ_ε supported in |z| < ε, −log(|z|+2ε) ≤ −(log|·| * χ_ε * χ_ε)(z) ≤ −log|z|; so the left side converges by dominated convergence)". The rest of the proof is unchanged.

**F2 (Section 11, literature).** Add: R. Taylor, V. Totik, IMA J. Numer. Anal. 30 (2010), 462–486 (Λ_n^{1/n} → 1 for piecewise C² outer boundaries); M. Götz, J. Comput. Anal. Appl. 3 (2001), 223–241 (discrepancy of Leja points on quasiconformal curves and arcs); A. López García, E. B. Saff, Math. Comp. 79 (2010), 2287–2316 (greedy energy points on curves); P.-A. Hofmann, M. Hecht, arXiv:2610.40177 (images of Leja points of the disc under exterior conformal maps; not Leja points of K).

**F3 (paragraph "Relation to the question").** Since 22 December 2026 the closed disc is settled for every τ ∈ (0,1] and every starting point, also for points inside the disc (`targets/leja-complex-2`, Theorem A).

**F4 (Section 13, proposed sheet text).** "the averages of log|w_m| over arcs of length r are Lipschitz with constant O(λ), uniformly in r" is not exact: by Lemma 8(b) the constant is O(λ + 1 + L/r); it is O(λ) in the regime λ ≥ r^{−2}ℓ(1 + log n) of Proposition 13. The proposed text is replaced by the text on the sheet N162.

**Simplification (from `blind_reconstruction_B.md`).** In Section 8 no chain of points is needed for the lower bound at the nodes: by (1.6) every interval of length 1/2 on a component contains a point with U_n ≥ −Cλ, and one application of Lemma 7 suffices. In Lemmas 6 and 7 the factor λ + 1 can be replaced by λ.
