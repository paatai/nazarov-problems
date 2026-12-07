# Blind reconstruction D — statements only (target lattice-lebesgue, problem N223; constructor B, multiscale part)

Setting: `NOTE.md` §§1–5 only (do not read `NOTE.md` §6, `constructor_A.md` §7, `constructor_B.md`, any audit file, `code_B/`, or
`blind_statements_C.md`). Notation: 𝕋 = ℝ/ℤ, e(x) = e^{2πix}, ‖s‖ = distance from s to ℤ; for f ∈ ℓ¹(ℤ²), F_f(t) = Σ_k f(k)e(k·t), ‖f‖_W = ∫_{𝕋²}|F_f|;
for finite A ⊂ ℤ², ‖A‖ = ‖1_A‖_W; Q_N = {0,…,N−1}².

Tools you may use without proof: invariance of ‖·‖_W under integer translations, f ↦ f∘U^{−1} (U ∈ GL₂(ℤ)), modulation; Poisson summation;
Parseval; the conjugate Poisson kernel; Minkowski's second theorem; the McGehee–Pigno–Smith inequality and Hanson's fibre inequality (as in
`blind_statements_C.md`, which you may read for these tool statements only — not its claims); the coset restriction ‖A ∩ (a + Γ)‖ ≤ ‖A‖ for a
finite-index subgroup Γ ≤ ℤ², and the identity ‖A ∩ (a + Uℤ²)‖ = ‖{m : a + Um ∈ A}‖; Yudin's lower bound for convex bodies (with a precise reference
and the uniformity you use); Schmidt's subspace theorem (with a precise reference) if needed.

**Definitions.** β(x) = 8(1 − 8|x|)₊ on ℝ, β̂(ξ) = (sin(πξ/8)/(πξ/8))²; ρ_L(s) = Lβ(Ls) (periodized on 𝕋). For a, b ≥ 1: L₁ = 2^a, L₂ = 2^b,
S_a = {2^{−a−1} ≤ ‖s‖ < 2^{−a}}, D_{a,b} = S_a × S_b ⊂ 𝕋², μ_{a,b} = ρ_{L₁} ⊗ ρ_{L₂}, w_{a,b}(k) = β̂(k₁/L₁)β̂(k₂/L₂). Lattice quadrants: for v ∈ ℤ²,
σ ∈ {±1}², S(v,σ) = {k ∈ ℤ² : σ_i(k_i − v_i) ≥ 0, i = 1,2}. Weighted density: δ_{a,b}(E, v) = (L₁L₂)^{−1} Σ_{k∈E} w_{a,b}(k − v)².

## Claims to reconstruct (prove or refute each, with your own proof; explicit constants only up to absolute factors unless stated)

**D1 (multiscale localization).** (General form) If D_i ⊂ 𝕋² are measurable, μ_i probability measures, ν_i complex measures with |ν_i| ≤ μ_i, and
Σ_i 1_{D_i − supp μ_i} ≤ K pointwise, then Σ_i ∫_{D_i}|F * ν_i| ≤ K‖F‖₁ for F ∈ L¹(𝕋²). (Dyadic form) For every f ∈ ℓ¹(ℤ²) and every choice of centres
v_{a,b} ∈ ℤ²: ‖f‖_W ≥ ¼ Σ_{a,b≥1} ∫_{D_{a,b}} |Σ_k f(k) w_{a,b}(k − v_{a,b}) e(k·t)| dt.

**D2 (quadrant model).** For real L ≥ 8, g_L(s) = Σ_{j≥0} β̂(j/L) e(js) satisfies Re g_L = ½ and |Im g_L| ≥ 0.1321 L on {1/(2L) ≤ ‖s‖ < 1/L}; hence for
a, b ≥ 3 the windowed quadrant has ∫_{D_{a,b}} |Σ_{k∈S(v,σ)} w_{a,b}(k − v) e(k·t)| dt ≥ 0.0174, while the windowed full plane and half-planes give 0 on D_{a,b}.

**D3 (perturbation theorem).** For finite R ⊂ ℤ², P ⊂ {3,4,…}², and any choice of v_{a,b}, σ_{a,b} ((a,b) ∈ P), with S_{a,b} = S(v_{a,b}, σ_{a,b}):
‖R‖ ≥ ¼ Σ_{(a,b)∈P} [0.0174 − δ_{a,b}(R △ S_{a,b}, v_{a,b})^{1/2}]₊.

**D4 (consequences).** (a) If R ∩ B(v,r) = S(v,σ) ∩ B(v,r), v ∈ ℤ², then ‖R‖ ≥ c ln² r for r ≥ r₀, with an absolute c > 0 not involving C₀.
(b) If (R △ S(v,σ)) ∩ B(v,r) lies on m lines (any directions) and m ≤ r^{1−ε}, then ‖R‖ ≥ c ε² ln² r. (c) Sparse protrusions: if
E = (R △ S(v,σ)) ∩ B(v,r) satisfies #(E ∩ (v + [−ℓ₁,ℓ₁] × [−ℓ₂,ℓ₂])) ≤ ε₁(2ℓ₁ + 1)(2ℓ₂ + 1) for all integers ℓ₁, ℓ₂ ≥ 0 with ε₁ ≤ 7·10^{−7}, then ‖R‖ ≥ c ln² r.

**D5 (necessary structure of a counterexample).** If Q_N ⊂ R_N ⊂ [−CN, CN]² and ‖R_N‖ = o(ln² N) along an infinite set of N, then at each corner v of Q_N, for all
but o(ln² N) of the pairs (a,b) with 8 ≤ 2^a, 2^b ≤ 3·10^{−3}N, the weighted density δ_{a,b}(R_N \ Q_N, v) is ≥ 3.6·10^{−5}.

**D6 (fractional relaxation is false).** For θ ∈ C_c^∞(ℝ²) with 0 ≤ θ ≤ 1, θ = 1 on [0,1]², supp θ ⊂ (−C, C)², the functions f_N(k) = θ(k/N) satisfy
f_N = 1 on Q_N, 0 ≤ f_N ≤ 1, supp f_N ⊂ [−CN, CN]², and ‖f_N‖_W = O(1).

**D7 (quasi-periodic dithering).** Let α ∈ ℝ² satisfy ‖q·α‖ ≥ c_α|q|^{−2} for all q ∈ ℤ² \ {0} (this holds for α = (θ, θ²), θ a real cubic irrational —
prove this too). Let φ : ℝ² → ℝ be concave with φ ≥ 1 on [0, N−1]², ϑ = min(1, max(0, φ)), and R_N = {k ∈ ℤ² ∩ [−N/2, 3N/2)² : {k·α} < ϑ(k)}. Then
‖R_N‖ ≥ c ln² N for N ≥ N₀(α), with c > 0 depending only on α (claimed: (C₀²/12) ln²(N^{2/3}/(1344Λ²)), Λ = max(1, (2/c_α)^{2/3})).
