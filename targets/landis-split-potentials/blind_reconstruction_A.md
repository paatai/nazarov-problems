Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `landis-split-potentials` (problems N097, N098)

Read: `/tmp/work/RULES_BLIND.md`, `/tmp/work/PROMPT_NOTE.md`, `blind_statements_A.md`, `targets/ROLES.md`, the two problem sheets, and third-party literature (kept in /tmp).
Nothing else in the target folder was opened or listed, and no git history was read. All proofs below were found from the statements only.

## Verdict table

| Claim | Verdict | Comment |
|---|---|---|
| P1 uniqueness | **VALID** | complete proof (Sections 1–2); complex V_1, V_2; no decay in x′ used. For p > 0 the endpoint κ = √(2p) is also a uniqueness case (Section 3.2), so the threshold is exactly κ ≥ √(2p). |
| P1 optimality | **VALID** | explicit: square well in x_1 times exp(−√(1+\|x′\|²)) (Section 3.1). |
| P2 (a), (b) | **VALID** | short deductions from P1 (Section 4); endpoints included. Not claimed sharp, and not sharp in special cases (V_2 = 0: every κ > 0 suffices). |
| P3 (i), (ii) | **VALID** | complete proof (Section 5). In (ii) the decay exp(−A t√log t), A² > (2/π)‖Im V_2‖_∞, is enough. Section 9: exp(−A x_1 log x_1), any A > 0, is enough without any decay in x′. |
| P4 | **VALID** | tensor square of Meshkov's planar solution; the planar solution is constructed in full in Section 6. |
| P5 (literature) | **CORRECT ONLY AFTER AN AMENDMENT** | P3 with n = 2 and V_2 periodic is contained in Elton (2020), Theorem 1.1(i). The one-dimensional ingredient of P1 is in Froese–Herbst–M. and T. Hoffmann-Ostenhof (1982), Theorem II.1–II.2. Apart from these I found nothing in print that contains P1, P2 or P3 (Section 7). |

**Idea of the proof of P1.** Do not diagonalize in x′, where nothing is known; expand in the generalized eigenfunctions of −d²/dx_1² − V_1, i.e. in the variable in which u decays. For large real energy E the coefficient
functions are bounded solutions of Δ′U = (E−V_2)U, hence zero. The bound κ > √(2p) is exactly what allows analytic continuation of this vanishing from large E across the whole spectrum of −d²/dx_1² − V_1; Liouville's theorem then gives u = 0.

**Imported facts** (textbook facts only; no book was opened for them). (I1) If w, Δw ∈ L²_loc, then w ∈ H²_loc and ‖w‖_{H²(Q)} ≤ C(‖w‖_{L²(2Q)} + ‖Δw‖_{L²(2Q)}) on cubes Q, C depending on the side (apply the Fourier transform to Δ(ηw) = ηΔw + 2∇·(w∇η) − wΔη, η a cut-off: first ηw ∈ H¹, then ηw ∈ H²).
(I2) Δ on H² is self-adjoint in L² with spectrum (−∞,0]; ‖(T−E)^{-1}‖ = 1/dist(E, spec T) for self-adjoint T; the Neumann series. (I3) Liouville's theorem and the maximum modulus principle for holomorphic functions with values in a Hilbert space. Unique continuation (5.4), Phragmén–Lindelöf (5.3) and Meshkov's example (6.2) are
proved here.

## 0. Notation

s = x_1. For E ∈ ℂ let √E be any square root and put

 τ(E) := |Im √E| (independent of the choice of the root, continuous in E), d(E) := dist(E, [0,∞)).

**(0.1)** τ(E)² ≤ d(E) for all E. If Re E > 0, even 2τ(E)² ≤ d(E). If Re E ≤ 0, d(E) = |E| = (Re √E)² + τ(E)².
*Proof.* Let √E = σ + iτ. Then Re E = σ² − τ², |Im E| = 2|σ||τ|. If Re E ≤ 0, d(E) = |E| = σ² + τ². If Re E > 0, then |σ| > |τ| and d(E) = |Im E| = 2|σ||τ| ≥ 2τ². ∎

"Solution of −ψ″ − Vψ = Eψ on an interval I", V ∈ L^∞(I), means ψ ∈ W^{2,∞}_loc(I) and the equation holds a.e. The solution with given Cauchy data at a point exists and is unique, and for fixed s it is an entire function of E, locally bounded in (s,E) (Picard iteration).

## 1. Three lemmas in one variable

**Lemma 1 (growth).** Let |V| ≤ p a.e. on an interval I, E ∈ ℂ, ν = ν(E) := √(p + τ(E)²), and let ψ solve −ψ″ − Vψ = Eψ on I. Then for r, s ∈ I
 |ψ(s)| ≤ |ψ(r)| cosh(ν(s−r)) + |ψ′(r)| sinh(ν|s−r|)/ν (sinh(νx)/ν := x if ν = 0).
*Proof.* Put C(x) = cos(√E x), S(x) = sin(√E x)/√E. Then |C(x)| ≤ cosh(τx) and |S(x)| = |∫_0^x C| ≤ sinh(τ|x|)/τ. Variation of constants gives
ψ(s) = ψ(r)C(s−r) + ψ′(r)S(s−r) − ∫_r^s S(s−ρ)V(ρ)ψ(ρ)dρ. Let M(x), x ≥ 0, be the right side of the claim with |s−r| = x, i.e. M″ = (τ²+p)M, M(0) = |ψ(r)|, M′(0) = |ψ′(r)|. Then
M(x) = |ψ(r)|cosh(τx) + |ψ′(r)| sinh(τx)/τ + p∫_0^x [sinh(τ(x−y))/τ] M(y)dy. By induction all Picard iterates ψ_j of the first Volterra equation (ψ_0 = 0) satisfy |ψ_j(s)| ≤ M(|s−r|), and they converge locally uniformly to ψ. ∎

**Lemma 2 (resolvent).** Let V ∈ L^∞(ℝ), |V| ≤ p, H = −d²/ds² − V on L²(ℝ) with domain H²(ℝ). If d(E) > p, then E is in the resolvent set of H and ‖(H−E)^{-1}‖ ≤ 1/(d(E) − p).
*Proof.* H_0 = −d²/ds² is self-adjoint with spectrum [0,∞), so ‖(H_0−E)^{-1}‖ = 1/d(E); H − E = (1 − V(H_0−E)^{-1})(H_0−E), and ‖V(H_0−E)^{-1}‖ ≤ p/d(E) < 1. ∎

**Lemma 3 (completeness).** Let V ∈ L^∞(ℝ), |V| ≤ p, κ > √(2p) (so κ > 0), and let f be measurable with |f(s)| ≤ C_0e^{−κ|s|} for a.e. s. Put P_κ := {E ∈ ℂ : p + τ(E)² < κ²}. For E ∈ P_κ and every solution ψ of −ψ″ − Vψ = Eψ on ℝ the integral
∫_ℝ fψ ds converges absolutely, by Lemma 1. Suppose that it vanishes for all such ψ and all E in a set 𝓔 ⊂ P_κ that has an accumulation point in P_κ. Then f = 0 a.e.

*Proof.* *Step 1.* Let ψ_1(·,E), ψ_2(·,E) be the solutions with (ψ_1,ψ_1′)(0) = (1,0), (ψ_2,ψ_2′)(0) = (0,1). P_κ is open, and connected as the image of the strip {|Im ζ| < √(κ²−p)} under ζ ↦ ζ². By Lemma 1, |ψ_i(s,E)| ≤ (1+|s|)e^{ν(E)|s|}, and
ν(E) < κ locally uniformly on P_κ. Hence F_i(E) := ∫ fψ_i(·,E)ds is holomorphic on P_κ. It vanishes on 𝓔, so F_1 = F_2 = 0 on P_κ.

*Step 2.* For E ∈ P_κ let K(s,r) = K(s,r;E) := ψ_1(r)ψ_2(s) − ψ_1(s)ψ_2(r). As a function of s it solves −K″ − VK = EK, with K = 0 and ∂_sK = ψ_1ψ_2′ − ψ_1′ψ_2 = 1 at s = r. By Lemma 1, |K(s,r)| ≤ sinh(ν|s−r|)/ν. Define
 g_E(s) := ∫_s^∞ K(s,r)f(r)dr = −∫_{−∞}^s K(s,r)f(r)dr;
the two expressions agree because ∫_ℝK(s,r)f(r)dr = ψ_2(s)F_1(E) − ψ_1(s)F_2(E) = 0. Using the first expression for s ≥ 0, the second one for s ≤ 0, and ∫_0^∞ e^{−κx} sinh(νx)/ν dx = 1/(κ²−ν²),
 |g_E(s)| ≤ C_0 e^{−κ|s|}/(κ² − p − τ(E)²). (1.1)
Differentiating, g_E′ = ∫_s^∞ ∂_sK f dr and g_E″ = −f − (V+E)g_E a.e., i.e. (−d²/ds² − V − E)g_E = f. By (1.1) and this equation g_E, g_E″ ∈ L²(ℝ), so g_E ∈ H²(ℝ) and (H−E)g_E = f. For φ ∈ L²(ℝ), E ↦ ∫g_Eφ ds is holomorphic on P_κ (g_E(s) is holomorphic in E
for fixed s, and (1.1) is locally uniform in E).

*Step 3.* If E ∉ P_κ, then d(E) ≥ τ(E)² ≥ κ² − p > p by (0.1). (This is where κ² > 2p enters.) So every E ∈ ℂ lies in P_κ or in the open set {d(E) > p}, on which R(E)f := (H−E)^{-1}f is defined and holomorphic by Lemma 2. On the intersection g_E = R(E)f, because
(H−E)g_E = f and H−E is injective. Hence G(E) := g_E (E ∈ P_κ), G(E) := R(E)f (d(E) > p) is a well defined entire function with values in L²(ℝ).

*Step 4.* Fix p′ with p < p′ < κ²−p. If τ(E)² ≤ p′, (1.1) gives ‖G(E)‖ ≤ C_0κ^{−1/2}/(κ²−p−p′). If τ(E)² > p′, then d(E) > p′ and ‖G(E)‖ ≤ ‖f‖/(p′−p). So G is bounded, hence constant, and G(E) → 0 as E → −∞ by Lemma 2. So G ≡ 0 and f = (H−E)G(E) = 0. ∎

## 2. P1, uniqueness: VALID

**Theorem.** Let V_1 ∈ L^∞(ℝ), V_2 ∈ L^∞(ℝ^{n−1}) be complex-valued, |V_1 − c| ≤ p a.e., Δu + (V_1(x_1)+V_2(x′))u = 0 in ℝ^n and |u(x)| ≤ C_0e^{−κ|x_1|} with κ > √(2p). Then u ≡ 0.

*Proof.* Replacing (V_1,V_2) by (V_1−c, V_2+c) we may assume c = 0. Let m := ess sup Re V_2 and let E be real, E > max(m,0). Then τ(E) = 0 and p < κ², so E ∈ P_κ. Let ψ be any solution of −ψ″ − V_1ψ = Eψ on ℝ. By Lemma 1, |ψ(s)| ≤ C(1+|s|)e^{√p|s|}, and then
|ψ′(s)| ≤ |ψ′(0)| + (p+E)|∫_0^s|ψ|| ≤ C(1+|s|)²e^{√p|s|}. Define
 U(x′) := ∫_ℝ u(s,x′)ψ(s)ds.
Since κ > √p, U is a bounded function on ℝ^{n−1}.

*(a) Δ′U + V_2U = EU in 𝒟′(ℝ^{n−1}).* Let η ∈ C_c^∞(ℝ^{n−1}), χ ∈ C_c^∞(ℝ), χ = 1 on [−1,1], χ_R(s) = χ(s/R), and Φ := χ_Rψη, a W^{2,∞} function with compact support. The weak formulation gives ∫u(ΔΦ + VΦ)dx = 0. Since ψ″ = −(V_1+E)ψ,
 ΔΦ + VΦ = χ_Rψ(Δ′η + V_2η − Eη) + (2χ_R′ψ′ + χ_R″ψ)η.
The last term is supported in |s| ≥ R and its contribution is at most C∫_{|s|≥R}e^{−κ|s|}(1+|s|)²e^{√p|s|}ds → 0 as R → ∞. By dominated convergence ∫U(Δ′η+V_2η−Eη)dx′ = 0.

*(b) U = 0.* U ∈ L^∞ and Δ′U = (E−V_2)U ∈ L^∞, so U ∈ H²_loc by (I1), and h := |U|² ∈ W^{2,1}_loc satisfies Δ′h = 2|∇′U|² + 2 Re(Ū Δ′U) ≥ 2(E − Re V_2)|U|² ≥ 2(E−m)h a.e. Let ω(x′) = exp(−ε√(1+|x′|²)), 0 < ε ≤ 1. Since |∇′√(1+|x′|²)| ≤ 1 and 0 ≤ Δ′√(1+|x′|²) ≤ n−1,
|Δ′ω| ≤ nεω. Multiply the inequality for h by ωη(x′/R), integrate by parts and let R → ∞ (h is bounded; ω, ∇′ω are integrable): 2(E−m)∫hω ≤ ∫hΔ′ω ≤ nε∫hω. For ε < 2(E−m)/n this forces h = 0.

*(c) Conclusion.* So for every E > max(m,0) and every ψ, ∫u(s,x′)ψ(s)ds = 0 for a.e. x′. Let 𝓔 be a countable set with an accumulation point in (max(m,0),∞) and take ψ ∈ {ψ_1(·,E),ψ_2(·,E)}, E ∈ 𝓔: outside one null set of x′ all these integrals vanish and
|u(s,x′)| ≤ C_0e^{−κ|s|} for a.e. s. For such x′, Lemma 3 with f = u(·,x′), V = V_1 gives u(·,x′) = 0 a.e. So u = 0. ∎

Remarks. (1) No regularity of u beyond the weak formulation is used, and of V_2 only ess sup Re V_2 < ∞ matters. (2) Case p = 0: every κ > 0 suffices; κ = 0 does not (u = 1, V = 0). (3) Both ends x_1 → ±∞ are used. With decay only as x_1 → +∞ no bound depending
on p alone is possible (V_1 = c = −λ², p = 0, V_2 = 0, u = e^{−λx_1}).

### 2.1 Second proof when u(s,·) ∈ L² and everything is real (cross-check of the constant)
Let V_1, V_2, u be real and ‖u(s,·)‖_{L²(ℝ^{n−1})} ≤ Ce^{−κ|s|}. Put w(s,t) := ∫u(s,x′)u(t,x′)dx′. Since Δ′+V_2 is symmetric, w_ss − w_tt + (V_1(s)−V_1(t))w = 0, |V_1(s)−V_1(t)| ≤ 2p, |w| ≤ C²e^{−κ(|s|+|t|)}. In the variables ξ = s+t, η = s−t this reads
4w_{ξη} = −(V_1(s)−V_1(t))w, and |s|+|t| = max(|ξ|,|η|) ≥ (ξ+η)/2. Hence |w(ξ,η)| ≤ (p/2)∫_ξ^∞∫_η^∞|w|, and this operator multiplies e^{−κ(ξ+η)/2} by (p/2)(2/κ)² = 2p/κ² < 1. Iterating, w ≡ 0, and w(s,s) = ‖u(s)‖² = 0. ∎
So 2p is the oscillation of V_1. This argument needs L² in x′ and reality (for complex V_2 it only gives ∫u(s,·)u(t,·)dx′ = 0); the proof above needs neither.

## 3. P1: optimality and endpoint

### 3.1 Optimality: VALID
Let p > 0, 0 < κ < √(2p). Put μ := κ² − p ∈ (−p,p), θ := √(2p−κ²) > 0, a := θ^{−1}arctan(κ/θ),
 V_1 := p on [−a,a], V_1 := −p outside; g(s) := cos(θs) for |s| ≤ a, g(s) := cos(θa)e^{−κ(|s|−a)} for |s| > a.
θa ∈ (0,π/2), so g > 0; g is C¹ because θtan(θa) = κ; and g″ + (V_1−μ)g = 0 a.e., since p − μ = θ² and −p − μ = −κ². Let h(x′) := exp(−√(1+|x′|²)), which is smooth and positive with Δ′h/h bounded and h ≤ e^{−|x′|}, and V_2 := −μ − Δ′h/h ∈ L^∞, real.
Then u := g(x_1)h(x′) ∈ W^{2,∞} is real and positive, |V_1| ≤ p, and
 Δu = −(V_1−μ)gh + gΔ′h = −(V_1+V_2)u, 0 < u ≤ Ce^{−κ|x_1|−|x′|}. ∎
(With V_2 = 0 and p ≤ κ² < 2p, u = g(x_1)cos(√μ x_2) shows that √(2p) is sharp also for V = V_1(x_1) and bounded u.)

### 3.2 The endpoint κ = √(2p), p > 0, is also a uniqueness case (more than claimed)
**Proposition.** If p > 0, Lemma 3, and hence P1, holds for κ = √(2p).
*Proof.* The proof of P1 outside Lemma 3 only needs κ > √p. In the proof of Lemma 3, Steps 1 and 2 hold unchanged with P_κ = {τ(E)² < p}. If d(E) ≤ p and τ(E)² ≥ p, then by (0.1) Re E ≤ 0 and p ≥ d(E) = σ²+τ² ≥ p + σ², so σ = 0 and E = −p. Hence G is holomorphic on ℂ∖{−p}
and ‖G(E)‖ ≤ C/max(p−τ(E)², d(E)−p). *Away from −p* this is bounded: if τ² ≤ 3p/4, then p − τ² ≥ p/4; if τ² > 3p/4 and Re E > 0, then d − p ≥ 2τ² − p ≥ p/2; if Re E ≤ 0 and |E| ≥ 2p, then d − p ≥ p; the remaining set has compact closure not containing −p once a disc around −p is
removed, and the maximum is continuous and positive on it. *Near −p* (Re E ≤ 0, √E = σ+iτ) the maximum of p−τ² and d−p = σ²−(p−τ²) is at least max(σ²/2, |p−τ²|), while |E+p| ≤ σ² + |p−τ²| + 2|σ|τ ≤ C(|σ| + |p−τ²|); so ‖G(E)‖ ≤ C|E+p|^{−2}. Thus −p is at most a double pole, and since
‖G(−p−x)‖ ≤ ‖f‖/x for x ↓ 0 it is at most a simple pole: G(E) = A/(E+p) + G_0(E), G_0 entire, bounded, tending to 0 as E → −∞, so G_0 = 0. For real E < −p, A = (E+p)R(E)f ∈ H²(ℝ) and (H−E)A = (E+p)f, i.e. (H+p)A = (E+p)(f+A) for all E < −p; hence (H+p)A = 0 and f = −A.
Finally 0 = Re⟨(H+p)A,A⟩ = ∫|A′|² + ∫(p−Re V)|A|² ≥ ∫|A′|², so A is constant and in L²: A = 0, f = 0. ∎
Together with 3.1: for p > 0 uniqueness holds if and only if κ ≥ √(2p).

## 4. P2: VALID

(a) By Fubini there is x′_0 with |V_1(s)+V_2(x′_0)| ≤ k² for a.e. s. So P1 applies with c = −V_2(x′_0), p = k², because |u(x)| ≤ Ce^{−κ|x|} ≤ Ce^{−κ|x_1|} and κ > √2 k = √(2p). ∎

(b) Let M_j, m_j be the essential supremum and infimum of the real function V_j, p_j := (M_j−m_j)/2, c_j := (M_j+m_j)/2, so |V_j − c_j| ≤ p_j. For ε > 0 the set {x : V_j(x_j) > M_j−ε for all j} is a product of sets of positive measure, so ess sup V = ΣM_j; likewise
ess inf V = Σm_j. Hence 2Σp_j = ess sup V − ess inf V ≤ 2k², and some j has p_j ≤ k²/n. For this j write V = V_j(x_j) + Σ_{i≠j}V_i(x_i) and apply P1 in the direction x_j: |u| ≤ Ce^{−κ|x_j|} and κ > k√(2/n) ≥ √(2p_j). ∎

By 3.2 the endpoints κ = √2 k and κ = k√(2/n) are included (if p_j = 0, every κ > 0 suffices). Since √(2/n) ≤ 1, (b) shows that for sums of real one-variable potentials on ℝ^n, n ≥ 2, the rate κ ≥ k is always enough; Landis' question asked for κ > k. The constants are not claimed
to be sharp for decay in |x|, and they are not sharp in special cases: if V does not depend on some variable x_i (for example V = V_1(x_1), n ≥ 2), then P1 in the direction x_i with p = 0 gives u ≡ 0 for every κ > 0.

## 5. P3: VALID

### 5.1 Preliminaries
Let b := ‖Im V_2‖_∞, m := ess sup Re V_2, L := Δ′ + V_2 on L²(ℝ^{n−1}), D(L) = H²(ℝ^{n−1}). L = L_0 + iB with L_0 = Δ′ + Re V_2 self-adjoint, L_0 ≤ m, ‖B‖ ≤ b. As in Lemma 2,
 ‖(L−E)^{-1}‖ ≤ 1/(dist(E,(−∞,m]) − b) if dist(E,(−∞,m]) > b. (5.1)

*Regularity.* On cubes, interior estimates give ‖u‖_{H²(Q)} ≤ C‖u‖_{L²(2Q)}, with C depending on ‖V‖_∞ and the side of Q. Summing over a grid of small cubes, for δ > 0 and T ≥ R_0 + 2δ: ‖u‖_{H²((T,T+1)×ℝ^{n−1})} ≤ C_δ‖u‖_{L²((T−δ,T+1+δ)×ℝ^{n−1})}. So
u ∈ H²_loc((R_0,∞);L²(ℝ^{n−1})) ∩ L²_loc((R_0,∞);H²(ℝ^{n−1})), hence u ∈ C¹((R_0,∞);L²), ‖u(t)‖ + ‖u_t(t)‖ ≤ C_δ sup_{t−δ≤r≤t+1+δ}‖u(r)‖ for t ≥ R_0+2δ, and
 u_tt + V_1(t)u + Lu = 0 in L²(ℝ^{n−1}) for a.e. t > R_0. (5.2)

### 5.2 The transform
Fix t_0 > R_0, y_0 := u(t_0), y_1 := u_t(t_0) ∈ L²(ℝ^{n−1}). For E, α, β ∈ ℂ let ψ = ψ(·,E) solve −ψ″−V_1ψ = Eψ on [t_0,∞), ψ(t_0) = α, ψ′(t_0) = β. With p := ‖V_1‖_{L^∞(t_0,∞)} and ν = √(p+τ(E)²) ≤ √(p+|E|), Lemma 1 gives |ψ(t)| ≤ (|α|+|β|(t−t_0))e^{ν(t−t_0)}, and ψ′ is bounded
similarly. Because u(t), u_t(t) and ‖u‖_{L²((t,t+1);H²)} decay faster than every exponential, U(E) := ∫_{t_0}^∞ψ(t,E)u(t)dt is an entire function with values in L²(ℝ^{n−1}), U(E) ∈ H²(ℝ^{n−1}), and by (5.2) and two integrations by parts
 LU(E) = −∫ψ(u_tt+V_1u)dt = αy_1 − βy_0 − ∫(ψ″+V_1ψ)u dt = y + E U(E), y := αy_1 − βy_0.
So (L−E)U(E) = y for all E ∈ ℂ. (5.3)

**Claim:** U ≡ 0. Then y = 0 for all α, β, so u(t_0) = 0; t_0 > R_0 is arbitrary, so u = 0 in {x_1 > R_0}, and u ≡ 0 in Ω by unique continuation (5.4).

### 5.3 Proof of the claim
**(i) V_2 real.** Then b = 0 and ‖U(E)‖ ≤ ‖y‖/|Im E| for Im E ≠ 0. On |E| = R we have |E²−R²| = 2R|Im E|, so ‖(E²−R²)U(E)‖ ≤ 2R‖y‖ there (at ±R by continuity). By the maximum principle, for |E| ≤ R/2: ‖U(E)‖ ≤ 2R‖y‖/(3R²/4) → 0 as R → ∞. So U ≡ 0. ∎
(Only the entireness of U was used, so no rate is needed in (i). Alternatively, (i) follows from the spectral theorem for L and Gronwall's inequality on each bounded spectral subspace.)

**(ii) V_2 complex, ‖u(t)‖ ≤ C exp(−ct^{1+ε}).** Enlarging R_0 we may assume R_0 ≥ 0 (unique continuation recovers the rest). Since νt − ct^{1+ε} ≤ C′ν^{(1+ε)/ε} − (c/2)t^{1+ε}, ‖U(E)‖ ≤ A exp(B|E|^ρ) for |E| ≥ 1 with ρ = (1+ε)/(2ε): finite order. Let D := {Re E < m, |Im E| < b+1}. On ℂ∖D
one has dist(E,(−∞,m]) ≥ b+1 except on a bounded set, so by (5.1) U is bounded on ℂ∖D, in particular on ∂D. D is a half-strip of width 2(b+1) and U has finite order there, so U is bounded in D (Phragmén–Lindelöf). [Details: for φ ∈ L² and 0 < λ < π/(2(b+1)), the function
⟨U(E),φ⟩exp(−δe^{−λ(E−m)}) has modulus at most |⟨U(E),φ⟩| exp(−δcos(λ(b+1))e^{λ(m−Re E)}) in D, which tends to 0 as Re E → −∞; apply the maximum principle and let δ ↓ 0.] So U is entire and bounded, hence constant, and it tends to 0 as E → +∞ by (5.1). So U ≡ 0. ∎

**Remark (weaker decay suffices in (ii)).** Phragmén–Lindelöf in a half-strip of width w allows the growth exp(C(1+|E|)e^{λ|E|}) for any λ < π/w, and every half-strip of width w > 2b can be used in place of D. If ‖u(t)‖ ≤ C exp(−At√log(2+t)), then νt − At√log(2+t) ≤ νe^{ν²/A²} (the left side is negative
unless 2+t < e^{ν²/A²}); using this with ν+1 in place of ν (to keep a convergent integral) and ν² ≤ p+|E|, one gets ‖U(E)‖ ≤ exp(C_δ(1+|E|)e^{(1+δ)|E|/A²}) for every δ > 0. So (ii) holds under this decay as soon as A² > 2b/π. For b = 0 every A > 0 is allowed, consistent with (i).
I did not decide whether for complex V_2 decay faster than every exponential, without a rate, is enough.

### 5.4 Unique continuation (self-contained)
Let u ∈ H²_loc(Ω) be complex-valued, |Δu| ≤ M|u|, Ω connected. If u = 0 near x_0, B_R(x_0) ⊂ Ω and R ≤ 1, then u = 0 in B_{R/2}(x_0). Hence the interior of {u = 0} is closed in Ω, and u ≡ 0 if it is non-empty. *Proof.* Let x_0 = 0, v ∈ C_c^∞(ℝ^n∖{0}), v = r^βw, r = e^σ. On spherical harmonics of degree k,
r²Δ(r^βw) = r^β(∂_σ+β−k)(∂_σ+β+k+n−2)w. By Plancherel in σ, for β ∈ ℕ+1/2 the operator is bounded below by |β−k|(β+k+n−2) ≥ β/2, so
 ∫r^{−2β−n}|v|²dx ≤ (4/β²)∫r^{−2β+4−n}|Δv|²dx, (5.4)
and by density this holds for v ∈ H² with compact support in ℝ^n∖{0}. Apply it to v = χu, χ = 1 on B_{R/2}, supp χ ⊂ B_{3R/4}. For large β the part of the right side over B_{R/2}, at most (4M²/β²)∫_{B_{R/2}}r^{−2β−n}|u|², is absorbed, and ∫_{B_{R/2}}(R/2r)^{2β}r^{−n}|u|²dx ≤ C_uβ^{−2} → 0. ∎

### 5.5 Tests
"For every κ" in (i) cannot be replaced by one κ: with V = 0, n = 2, u = e^{iz}/(z+i), z = x_2+ix_1, x_1 > 0, is harmonic with ‖u(x_1,·)‖_{L²} ≤ Ce^{−x_1} (example from Elton's paper). Section 6 shows that (ii), and P1, fail for complex potentials if V_1(x_1) is replaced by a function of two variables.

## 6. P4: VALID

### 6.1 Reduction
**Theorem (Meshkov).** *There are W ∈ L^∞(ℝ²;ℂ) and v ≢ 0 with Δv + Wv = 0 in ℝ² and |v(y)| ≤ C exp(−c|y|^{4/3}).* Source read: V. Z. Meshkov, Mat. Sb. 182 (1991), no. 3, 364–383 (Russian original of Math. USSR Sb. 72 (1992) 343–360), Introduction, p. 364, and §2, Lemma 3. A complete proof is given in 6.2.
Put u(y,z) := v(y)v(z). Then Δu + (W(y)+W(z))u = 0, u ≢ 0, and |u| ≤ C²exp(−c(|y|^{4/3}+|z|^{4/3})) ≤ C²exp(−c|x|^{4/3}), because (A+B)^{2/3} ≤ A^{2/3}+B^{2/3} for A = |y|², B = |z|². ∎

### 6.2 Construction of v (Meshkov's method, written out)
Polar coordinates (r,θ). Let ρ be large, L := ρ^{1/3}, and N, k ∈ ℕ with N = ρ^{4/3}+O(1), k = 8ρ^{2/3}+O(1); constants do not depend on ρ, N, k. Note N/ρ = O(L), kN/ρ² = O(1), k/N = O(ρ^{−2/3}). For u = e^{h(r)+iφ(r,θ)},
 Δu/u = h″ + h′/r + h′² − φ_r² − φ_θ²/r² + i(φ_rr + 2h′φ_r + φ_r/r + φ_θθ/r²). (6.1)

**Block.** On ρ ≤ r ≤ ρ+6L there is a smooth u with |Δu| ≤ C|u|, u = r^{−N}e^{−iNθ} near r = ρ, u = γr^{−(N+k)}e^{−i(N+k)θ} near r = ρ+6L (γ > 0), |u| ≤ C ρ^{−N}, and log(|u(ρ+6L)|/|u(ρ)|) ≤ −5ρ^{2/3}.

*Step 1, [ρ,ρ+2L].* r_1 := ρ+L, T := π/(N+k). Let f be smooth, 1-periodic, f = −4 on [−1/5,1/5], f ≥ −4, ∫_0^1f = 0, and Φ(θ) := k∫_0^θf(t/T)dt. Φ is T-periodic, hence 2π-periodic (2π/T = 2(N+k)), Φ(jT) = 0 for j ∈ ℤ, |Φ| = O(k/N), |Φ′| = O(k), |Φ″| = O(kN). Put F := (N+2k)θ+Φ,
u_1 := r^{−N}e^{−iNθ}, u_2 := −r_1^{−2k}r^{−N+2k}e^{iF(θ)}. u_1 is harmonic. By (6.1) Δu_2/u_2 = r^{−2}[(N−2k)² − F′² + iF″], and F′² − (N−2k)² = (4k+Φ′)(2N+Φ′) = O(kN); so |Δu_2| ≤ C|u_2|, and Δu_2 = 0 where |θ−jT| ≤ T/5 for some j (there Φ′ = −4k).
|u_2/u_1| = (r/r_1)^{2k} =: q equals e^{16σ(1+o(1))} at r = r_1+σL, |σ| ≤ 1. Let χ_1 = 1 for r ≤ r_1+L/3, χ_1 = 0 for r ≥ r_1+2L/3, χ_2 = 0 for r ≤ r_1−2L/3, χ_2 = 1 for r ≥ r_1−L/3, |χ_i^{(j)}| ≤ CL^{−j}, and u := χ_1u_1+χ_2u_2.
– If |r−r_1| ≤ L/3, then u = u_1+u_2, Δu = Δu_2. This is 0 if |θ−jT| ≤ T/5 for some j. For the other θ, u_2/u_1 = −qe^{iγ}, γ = 2(N+k)θ+Φ(θ), γ(jT) = 2πj, γ′ ≥ 2(N+k)−4k > 0, so for θ ∈ [jT+T/5,(j+1)T−T/5], γ has distance at least 2π/5 − O(k/N) ≥ π/5 from 2πℤ; hence
|1−qe^{iγ}| ≥ sin(π/5)max(1,q), |u| ≥ c(|u_1|+|u_2|) and |Δu| ≤ C|u|.
– If L/3 ≤ |r−r_1| ≤ 2L/3, one of |u_1|, |u_2| is at most e^{−5} times the other, so |u| ≥ ½max|u_i|; since |∂_ru_i| ≤ CL|u_i|, |Δu| ≤ C(L^{−2}+L^{−1}L+1)max|u_i| ≤ C|u|. – Elsewhere u = u_1 or u = u_2.

*Step 2, [ρ+2L,ρ+3L].* u := −r_1^{−2k}r^{−N+2k}exp(i[(N+2k)θ+χ(r)Φ(θ)]), χ = 1 near ρ+2L, χ = 0 near ρ+3L, |χ^{(j)}| ≤ CL^{−j}. In (6.1): h″+h′/r = 0, h′²−φ_θ²/r² = O(kN/ρ²), φ_r = O(L^{−1}k/N), h′φ_r = O(k/N), φ_rr = O(L^{−2}k/N), φ_θθ/r² = O(kN/ρ²). So |Δu| ≤ C|u|.

*Step 3, [ρ+3L,ρ+4L].* u := −e^{h(r)+i(N+2k)θ}, h′ = −(N+a(r))/r, a increasing from −2k (near ρ+3L) to 2k (near ρ+4L), |a′| ≤ Ck/L, h continuous. Then Δu/u = −a′/r + [(N+a)²−(N+2k)²]/r² = O(1). Near ρ+4L, u = −βr^{−(N+2k)}e^{i(N+2k)θ} =: u_4 with β > 0, harmonic.

*Step 4, [ρ+4L,ρ+6L].* r_2 := ρ+5L, u_5 := βr_2^{−k}r^{−(N+k)}e^{−i(N+k)θ}, harmonic; |u_5/u_4| = (r/r_2)^k = e^{8σ(1+o(1))} at r = r_2+σL. u := χ_1u_4+χ_2u_5 with the cut-offs of Step 1 centred at r_2. For |r−r_2| ≤ L/3, u is harmonic; for L/3 ≤ |r−r_2| ≤ 2L/3 the ratio is ≥ e² or ≤ e^{−2} and
|Δu| ≤ C|u| as in Step 1.

*Size.* Let M(r) be |u_1| up to r_1, |u_2| up to ρ+3L, e^h in Step 3, |u_4| up to r_2, |u_5| after r_2. M is continuous, |u| ≤ CM, and −rM′/M ∈ [N−2k,N+2k]. So M decreases and log(M(ρ+6L)/M(ρ)) ≤ −(N−2k)log(1+6L/ρ) = −6ρ^{2/3}(1+o(1)). ∎

**Gluing.** Take ρ_1 large, ρ_{j+1} := ρ_j+6ρ_j^{1/3}, N_j := ⌈ρ_j^{4/3}⌉, k_j := N_{j+1}−N_j = 8ρ_j^{2/3}+O(1). Multiply the block functions by positive constants so that they agree near |y| = ρ_j; this gives v ∈ C^∞(|y| ≥ ρ_1). For |y| ≤ ρ_1 put v := g(r)e^{−iN_1θ}, g > 0 smooth on (0,ρ_1], g = r^{N_1}
near 0 (there v is a harmonic polynomial), g = const·r^{−N_1} near ρ_1. Then v ∈ C^∞(ℝ²), v ≢ 0 and |Δv| ≤ C|v|; so W := −Δv/v where v ≠ 0, W := 0 where v = 0, is bounded and measurable, and Δv+Wv = 0. If M_j is the modulus on |y| = ρ_j, then
log M_{j+1} − log M_j ≤ −5ρ_j^{2/3} ≤ −(5/9)(ρ_{j+1}^{4/3}−ρ_j^{4/3}), so M_j ≤ C exp(−(5/9)ρ_j^{4/3}), and |v(y)| ≤ CM_j ≤ C′exp(−½|y|^{4/3}) for ρ_j ≤ |y| ≤ ρ_{j+1}. ∎

## 7. P5: literature

**Verdict: correct only after an amendment.** Two references must be added to the list of exceptions (items 1 and 2); item 3 should be mentioned.

1. **D. M. Elton**, *Decay rates at infinity for solutions to periodic Schrödinger equations*, Proc. Roy. Soc. Edinburgh A 150 (2020) 1113–1126 (read: arXiv:1703.06194v2). Theorem 1.1: V ∈ L^∞(ℝ^d_+), complex allowed, periodic with respect to a lattice Γ in the d−1 transversal variables,
Δu = (V−E)u, ∫⟨x̃⟩^{2κ}e^{2λt}|u|² < ∞ for all λ > 0; then u ≡ 0 if (i) d = 2, κ ≥ 0, or (ii) d = 3, Γ rational, κ > 1, or (iii) Γ rational, κ > (d−1)/2 and ‖V(·,t)‖_∞ → 0. **Part (i) with κ = 0 contains P3 (i) and (ii) for n = 2 and V_2 periodic or constant**, even without splitting and without a rate
for complex V_2; part (ii) contains the case n = 3, V_2 periodic for a rational lattice, u with a little decay in x′. His abstract Theorem 1.4 (‖φ″−Aφ‖ ≤ b(t)‖φ‖, A self-adjoint, φ decaying faster than every exponential) needs arbitrarily large gaps in spec(A), or infinitely many gaps of fixed length and b(t) → 0. For
A = −Δ′−V_2 on ℝ^{n−1} with V_2 real and bounded, gaps have length at most 2‖V_2‖_∞, so P3 for general V_2 and bounded V_1 is not contained there; and by Filonov–Krymskii (item 6, Remark 0.2) large gaps are necessary for general bounded operator perturbations. What makes P3 true is that V_1(x_1) is scalar in x′.
2. **R. Froese, I. Herbst, M. Hoffmann-Ostenhof, T. Hoffmann-Ostenhof**, *L²-exponential lower bounds to solutions of the Schrödinger equation*, Comm. Math. Phys. 87 (1982) 265–286. Theorem II.1(i): in one dimension, if ‖(D²+β²)^{−1/2}V(D²+β²)^{−1/2}‖ < 1 with D = −i d/dx (V may be complex; ‖V‖_∞ < β² suffices), an L²(ℝ)
eigenfunction ψ ≠ 0 of −d²/dx²+V with eigenvalue E satisfies Re E+β² > 0 and exp((β²+|E|)^{1/2}x)ψ ∉ L²(ℝ). Theorem II.2: for bounded real V on a half-line, V_0 = limsup|V|, the rate is at most (V_0−E)^{1/2} if E ≤ V_0/2 and V_0/(2√E) if E ≥ V_0/2 (constants recomputed from the proof; the text version I read is garbled at this formula).
For real V_1 with |V_1| ≤ p and eigenvalues E ≥ −p this gives the rate √(2p), i.e. the one-dimensional case of P1. For real V_1, V_2 and
u(x_1,·) ∈ L²(ℝ^{n−1}), P1 follows from this and the spectral theorem for Δ′+V_2. The statement of P1 (u only bounded in x′; complex V_2) is not there. Corollary III.3 there and Theorem 1.3 of Froese–Herbst, Comm. Math. Phys. 87 (1982) 429–447, exclude superexponential decay for sums
Σv_i(π_ix), but only for relatively compact v_i with conditions on y·∇v_i, not for bounded v_i.
3. **S. Agmon, L. Nirenberg**, Comm. Pure Appl. Math. 16 (1963) 121–239. I could not read the paper itself; I used Nirenberg's summary (EQUADIFF I, Prague 1963, 121–122) and a review. For u′ = Au with A independent of t, resolvent conditions imply that solutions decaying faster than every exponential
vanish; tools: Laplace transform, Phragmén–Lindelöf. So P3 with V_1 constant should be regarded as essentially known, and Section 5 is the version of that method with ψ(t,E) in place of e^{−λt}. For |u′−Au| ≤ φ(t)|u| the hypotheses are integrability of φ or bounded resolvents on a sequence of lines (gaps), so
bounded V_1(t) with general V_2 is not covered. Agmon–Nirenberg, CPAM 20 (1967) 207–229, and Hile–Protter, Pacific J. Math. 99 (1982) 57–88: convexity methods; I know the first only through the second and through later papers; I found no statement for merely bounded V_1(t).
4. **S. M. Sitnik.** Itogi Nauki i Tekhniki 225 (2023) 115–122: only title and abstract were accessible ("for some potentials of a special form"; title: potential depending on one variable); the full text could not be downloaded, so **I could not verify the announcement about sums**. Texts read: V. V. Katrakhov, S. M. Sitnik,
arXiv:1809.10887 (2018), §7.2, Theorem 7.2.1: q = q(x_1) continuous, |q| ≤ λ², Δu = qu in |x| ≥ R_0, |u| ≤ Ce^{−(λ+ε)|x|} imply u = 0 (Theorem 7.2.2: growing majorants; a remark on radial q); and the survey arXiv:1012.3741, pp. 113–114, which lists radial potentials, potentials of one variable and some ultrahyperbolic equations, but
no sums. Theorem 7.2.1 concerns exterior domains and decay in |x|; it neither contains nor follows from P1–P3. If the announcement is |q| ≤ λ², q = Σq_i(x_i), rate λ+ε in the whole space, then it follows from P2(b), since √(2/n) ≤ 1.
5. **L. Rossi**, Indiana Univ. Math. J. 70 (2021) (read: arXiv:1807.00341v2): Theorem 1.1 (N = 1), Theorem 1.3 (radial coefficients, arbitrary solutions), Theorems 1.4, 1.5 (positivity assumptions). The analogue of P3 for polar coordinates with V_2 = 0; no split potentials.
6. **Cylinders**: Krymskii–Filonov (St. Petersburg Math. J., 2022) and Filonov–Krymskii, Russ. J. Math. Phys. 31 (2024) 645–665 (arXiv:2311.14491): [0,∞)×𝕋^d, any bounded V; no superexponential decay for d ≤ 2. Compact cross-section only.
7. **General Landis results.** I read all theorem statements in the survey of Fernández-Bertolin, Roncal and Stan (arXiv:2412.00788v2), which covers Meshkov, Cruz-Sampedro, Bourgain–Kenig, Kenig–Silvestre–Wang, Davey–Kenig–Wang, Davey–Wang, Logunov–Malinnikova–Nadirashvili–Nazarov, Arapostathis–Biswas–Ganguly, Rossi,
Sirakov–Souplet, Das–Pinchover and the discrete results of Fernández-Bertolin, Roncal, Rüland and Stan; and the abstracts (for some also the main theorems) of Le Balc'h–Souza (arXiv:2401.00441), Das–Pinchover (arXiv:2405.11695), Davey (arXiv:2512.09839, 2609.21048), Ueberschär (arXiv:2511.21275, 2608.07276), Sirakov–Souplet
(arXiv:2609.15821) and "Optimal rates of decay at infinity" (arXiv:2607.07639, cylinders). They assume n = 2 and real V, or a sign of V or positivity of the operator, or radial V, or decay of V, or a compact cross-section, and mostly decay in |x|. None treats V_1(x_1)+V_2(x′). The survey has a section on periodic operators (7.3); it mentions
neither split potentials nor items 1 and 4.

*Searches*: arXiv API, abstracts containing "Landis" (the 120 most recent, all titles read), "unique continuation at infinity", "superexponential(ly) decay(ing)", "Landis"+"separable", "separable potential(s)" in math.AP and math.SP; web searches for split/separable/partially periodic potentials, for solutions decaying in one direction, and
in Russian for Sitnik's work. Nothing further was found. Not searched: MathSciNet and zbMATH full text.

**Context.** If the unrefereed counterexamples quoted in the problem sheets are right (n ≥ 3: Frank–Ivanisvili; n = 2, exponential form: Kukavica–Xu), then the splitting assumption cannot be dropped in P2(b) (n ≥ 2) and P3(i) (n ≥ 3), even for real V. For the status of N097: the survey arXiv:2412.00788v2, Remark 5.1, reports a
private communication of A. Logunov and F. Nazarov (2024) with a real u ≢ 0 on ℝ², |Δu| ≤ |u|, |u| ≤ C exp(−c|x|√log|x|), i.e. a second, independent source for the failure of the exponential form in the plane. The problem sheet does not mention it.

## 8. Numerics (evidence only; 1 core, a few seconds; `code_blind_A/`)
- `check_p1.py`: (a) Lemma 1 for 4000 random complex step potentials and complex E: sup |ψ|/bound = 0.99999… ≤ 1. (b) Example of 3.1, p = 1, κ = 0.4, 1, 1.3, 1.41: relative residual of the equation < 10^{−6} away from |x_1| = a, g′ continuous, u e^{κ|x_1|+|x′|} bounded. (c) Search over complex wells |V_1| ≤ 1 and complex
eigenvalues: best two-sided decay rate 1.396, below √2 = 1.41421.
- `check_p3_identity.py`: identity (5.3) in a 4-dimensional non-normal model with a complex step potential V_1: relative error 3·10^{−15}.
- `check_meshkov_block.py`: block of 6.2 for ρ = 10³,…,10⁷: sup|Δu|/|u| stays at about 253 (Steps 1, 2), 64 (Step 3), 0.3 (Step 4); the drop of log|u| divided by ρ^{2/3} tends to 6.

## 9. An extension of P3 (not part of the claims)
**Proposition.** Let Ω, V be as in P3 with V_2 ∈ L^∞(ℝ^{n−1};ℂ), Δu+Vu = 0 in Ω, and |u(x)| ≤ C exp(−A x_1 log x_1) for x_1 > max(R_0,1), with some A > 0. Then u ≡ 0. (No decay in x′.)

*Proof.* Let j(x′) = √(1+|x′|²), 0 < ε ≤ 1, v := e^{−εj}u, m := ‖V_2‖_∞. By interior estimates on unit scale, v is as in 5.1 with ‖v(t)‖ + ‖v_t(t)‖ ≤ C exp(−(A/2)t log t) for large t, and v_tt+V_1v+L_εv = 0, where L_ε := e^{−εj}Le^{εj} = Δ′+2ε∇′j·∇′+ε²|∇′j|²+εΔ′j+V_2 on H²(ℝ^{n−1}).
For ‖v‖ = 1 and a := ‖∇′v‖: Re⟨L_εv,v⟩ = −a²+∫(ε²|∇′j|²+Re V_2)|v|² ≤ −a²+1+m and |Im⟨L_εv,v⟩| ≤ 2εa+m. So the numerical range lies in the closed set Π := {z : Re z ≤ 1+m, |Im z| ≤ m+2ε√(1+m−Re z)}. The complement of Π is connected and contains large positive E, which are in the resolvent set (Neumann
series), so ‖(L_ε−E)^{-1}‖ ≤ 1/dist(E,Π) for E ∉ Π. As in 5.2, for t_0 > max(R_0,1), U(E) := ∫_{t_0}^∞ψ(t,E)v(t)dt is entire and (L_ε−E)U(E) = y := αv_t(t_0)−βv(t_0). So U is bounded off Π′ := {dist(E,Π) ≤ 1}. Write E = c_1−ζ², c_1 := m+2, ζ = σ+iη, σ ≥ 0. For E ∈ Π′: Re E ≤ c_1 and
2σ|η| = |Im E| ≤ 1+m+2ε√(c_1−Re E) ≤ 1+m+2εσ, so |η| ≤ 2ε once σ ≥ σ_ε := (1+m)/(2ε), while the part with σ ≤ σ_ε is bounded (|η| ≤ σ there). In the half-strip S := {σ > σ_ε, |η| < 3ε}: U is bounded on ∂S, and since ν ≤ C+|ζ| and νt−(A/4)t log t ≤ νe^{4ν/A}, ‖U‖ ≤ C exp(Ce^{5σ/A}) in S. S has width 6ε, so for
ε < πA/30 Phragmén–Lindelöf applies and U is bounded in S. Hence U is bounded and entire, and it tends to 0 as E → +∞; so U ≡ 0, y = 0 and u(t_0) = 0 for all t_0 > max(R_0,1). Conclude by 5.4. ∎
