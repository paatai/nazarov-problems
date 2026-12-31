Curated by Paata Ivanisvili

# Blind reconstruction of Theorem X (reflectionless measures of codimension one, no lower density bound)

Started 30 December 2026, 03:16 Pacific time; finished 06:27. Level: 1 (no level 2 request was needed).
Sources used: blind_inputs/n051_X_blind_statements.md; n051_X_uses_Z2.md (Section 1, Lemmas 1, 2, 5(i) for the implication X′ ⇒ X; the idea of Proposition 6, for which Lemma 6.2 below is a direct proof); paper/flat-reflectionless-measures/main.tex (the elementary identities of its last section, the pattern of the exit scale argument). The proof of Theorem X′ in §2–§10 is self-contained.
Remark on independence: when I opened Proposition 6 the viewer also displayed the paragraphs (6.1)–(6.4) and the statement of Lemma 7 of n051_X_uses_Z2.md, which concern exponents s < d−1. Nothing of them is used.

## 0. Verdicts and main idea

| Step | Verdict | Where |
|---|---|---|
| (1) Equivalence of X and X′ | PROVED | §1 |
| (2) Compactness | PROVED | §2 |
| (3) Homogeneous solutions | not needed for the proof (by Theorem X′ they are linear or m|x·e|) | – |
| (4) A flat limit at one sequence of points and scales | PROVED | §10, Step 1 |
| (4′) If |∇u| attains its supremum off supp Δu, then flat | PROVED (direct proof) | Lemma 6.2 |
| (5) Rigidity without a lower density bound | PROVED | §4–§10 |
| Theorem X′, Theorem X | PROVED | §10 |

**Main idea.** The missing point without a lower density bound is a regularity theorem near a hyperplane ("if u is close to m|x·e−b|+c in one ball, then u = c+|v| with a harmonic v in a smaller ball"). I prove an improvement of flatness for the L¹-distance of the *squares* (u−c)² and m²(x·e−b)². Everything is controlled by three facts:
(a) *contact points*: at a point x₀ of supp Δu where u restricted to supp Δu is touched from below by a paraboloid, the function H(r) = r^{−d−1}∫_{∂B_r(x₀)}(u−u(x₀))² is almost nondecreasing; this gives the one-sided bound u ≥ c−C·(height) on supp Δu;
(b) three exact identities with quadratic right-hand sides for Θ = u²−h² and for g = ½(1−u_h²+|∇_yu|²);
(c) an *averaged monotonicity formula*: if one averages Weiss' functional over all centres x₀ with respect to the measure Δu itself, the term ∫(u(x)−u(x₀))dν(x) without sign cancels by antisymmetry. This excludes the concentration of the tilt energy ∫|∇_yu|² on the hyperplane.
No lower density bound is used anywhere.

**Notation.** d ≥ 3, n = d−1, ω_d = |S^{d−1}|, κ_n = volume of the unit ball of ℝ^n, B_r(x) or B(x,r) balls, B_r = B_r(0), T[u] = ∇u⊗∇u−½|∇u|²I. A *stationary function* is a Lipschitz function u on ℝ^d such that ν := Δu is a nonnegative measure and div T[u] = 0 in 𝒟′; always F = ∇u, G = supp ν. C, c > 0 depend only on d. If Lip(u) ≤ L, then ν(B_r(x)) ≤ Lω_dr^{d−1} (test Δu = ν with cut-offs). If u is stationary, so are λu+c (λ > 0), u(x₀+·), u(r·)/r, u∘(rotation).

## 1. Equivalence of X and X′

**1.1. X′ implies X.** Let μ ≠ 0 have (d−1)-growth and be reflectionless. By §1 of n051_X_uses_Z2.md (ε = 0) its field F exists, F = ∇u with u ∈ W^{1,1}_loc, div F = ω_dμ, and |F| ≤ CΛ a.e. (Lemma 1); M = ess sup|F| > 0 (Lemma 2). Divide μ by M. Then |F| ≤ 1, μ is Λ_d-nice, and Lemma 5(i) with ε = 0 gives ∫T[u]:DX dx = 0 for all Lipschitz fields X with compact support. So u is (after a change on a null set) a stationary function, Δu = ω_dμ ≠ 0. By X′, u = m|x·e−b|+c, and μ = (2m/ω_d)𝓗^{d−1}|_{x·e=b}.

**1.2. A formula.** Let u be stationary, ϖ ∈ C_c^∞(B_1) radial, ≥ 0, ∫ϖ = 1, ϖ_δ = δ^{−d}ϖ(·/δ), ϱ = ϖ∗ϖ, ϱ_δ = ϖ_δ∗ϖ_δ. For every Lipschitz field X with compact support

(1.1) lim_{δ→0}∫X·(F∗ϱ_δ)dν = 0.

*Proof.* Let u_δ = u∗ϖ_δ, F_δ = ∇u_δ, ν_δ = Δu_δ = ν∗ϖ_δ. These are smooth, so div T[u_δ] = ν_δF_δ and ∫ν_δF_δ·X dx = −∫T[u_δ]:DX dx → −∫T[u]:DX dx = 0, because F_δ → F in L²_loc. On the other hand ∫ν_δF_δ·X dx = ∫ϖ_δ∗(F_δ·X)dν = ∫X·(F_δ∗ϖ_δ)dν+O(δ), since X is Lipschitz, |F_δ| ≤ Lip(u) and ν is finite on bounded sets. ∎

**1.3. X implies X′.** Let u be stationary, ν ≠ 0. Then μ := ν/ω_d has (d−1)-growth.

*Claim: μ is reflectionless and F = ∇u is its field in the sense of n051_X_uses_Z2.md, §1.* Let F⁰, φ_0, I_N, c_N, ⟨φF⁰⟩ be as there (they are defined for every μ ≠ 0 with growth).
(i) F−F⁰ is curl free and divergence free, so it is harmonic. Splitting c_N = I_N(φ_0) as in (1.3) there, for |x| ≤ R and large R
F⁰(x) = ∫_{B_{3R}}K(x−y)dμ(y)+∫φ_0(z)∫_{|y|≥3R}[K(x−y)−K(z−y)]dμ(y)dμ(z)−½∬_{B_{3R}²}K(z−y)(φ_0(z)−φ_0(y))dμdμ.
The second term is O(1), the third one O(1+log R), and the integral of the modulus of the first one over B_R is at most CR·μ(B_{3R}) = O(R^d). So ∫_{B_R}|F−F⁰|dx = O(R^d(1+log R)), and by Liouville's theorem F = F⁰+V with a constant vector V.
(ii) Let X be a Lipschitz field with compact support and K_δ = K∗ϱ_δ. Since ϱ_δ is radial and K is the gradient of a multiple of the fundamental solution, K_δ(v) = K(v)∫_{B(0,|v|)}ϱ_δ; so K_δ is odd, |K_δ| ≤ |K| and K_δ = K off B_{2δ}. By oddness
∫X·(F⁰∗ϱ_δ)dμ−⟨X·F⁰⟩ = lim_N½∬(K_δ−K)(x−y)·[X(x)Χ_N(y)−X(y)Χ_N(x)]dμ(x)dμ(y).
The integrand vanishes for |x−y| > 2δ and is at most C_X|x−y|^{2−d}; so the right side is O(δ).
(iii) By (1.1), (i), (ii): ⟨X·F⁰⟩+∫X·V dμ = 0 for all X. For X = φ_0e_i we have ⟨φ_0F⁰⟩ = 0 by definition, so V_i = 0. Hence V = 0, ⟨φF⁰⟩ = 0 for all φ, and by (1.2) of that text μ is reflectionless with the field F⁰ = F. This is the claim.

By X, μ = c₀𝓗^{d−1}|_L, L = {x·e = b}, c₀ > 0. So u = v+ℓ, v = m|x·e−b|, m = ω_dc₀/2, and ℓ is harmonic and Lipschitz, hence affine. By (4.1) below, div T[v+ℓ] = div T[v]+(∇ℓ)Δv. Both divergences vanish, so ∇ℓ = 0. ∎

By the claim, Proposition 6 of n051_X_uses_Z2.md can be used for stationary functions in the following form.

**(P6)** *Let u be stationary, |∇u| ≤ 1, ν ≠ 0, and |∇u(p)| = 1 for some p ∉ G. Then u = |x·e−b|+c with |e| = 1.* (There: ν = 2𝓗^{d−1}|_Π, Π ⟂ e; so u−|x·e−b| is affine, and it is constant as before. A direct proof without that text is Lemma 6.2.)

## 2. Compactness

**Lemma 2.1.** Let u_j be stationary, Lip(u_j) ≤ L, u_j(0) bounded. A subsequence converges locally uniformly to a stationary function u; moreover ∇u_j → ∇u in L²_loc and ν_j → ν weakly. If V is open and ν_j(V) = 0 for all j, then ν(V) = 0 and u_j → u in C^∞_loc(V).

*Proof.* Arzelà–Ascoli gives u_j → u locally uniformly, and then ν_j → ν weakly, ν = Δu ≥ 0. For χ ∈ C_c^∞, χ ≥ 0, w_j = u_j−u: ∫χ|∇w_j|² = −∫χw_jd(ν_j−ν)−∫w_j∇χ·∇w_j → 0, because the masses are locally bounded. So T[u_j] → T[u] in L¹_loc and div T[u] = 0. The last statement is clear for harmonic functions. ∎

## 3. The functions W and H

Let u be stationary, Lip(u) ≤ 2, x₀ ∈ ℝ^d, U = u−u(x₀), B_r = B_r(x₀), ∂_r the radial derivative with respect to x₀, and

D(r) = ∫_{B_r}|∇u|²dx, h(r) = ∫_{∂B_r}U²dσ, a(r) = ∫_{B_r}U dν, W(x₀,r) = r^{−d}D−r^{−d−1}h, H(x₀,r) = r^{−d−1}h, 𝖽(x₀,r) = r^{1−d}∫_{∂B_r}(∂_ru−U/r)²dσ ≥ 0.

For a.e. r: rD′ = (d−2)D+2r∫_{∂B_r}(∂_ru)²dσ, ∫_{∂B_r}U∂_ru dσ = D+a, rh′ = (d−1)h+2r(D+a). (Test div T[u] = 0 with X = η(|x−x₀|)(x−x₀), test Δu = ν with η(|x−x₀|)U, and let η tend to the indicator function of [0,r]; the third formula follows from the second one.) D and h are locally absolutely continuous. A computation gives

(3.1) rW′ = 2𝖽+2r^{−d}a, rH′ = 2W+2r^{−d}a.

[rW′ = r^{−d}(−dD+rD′)+r^{−d−1}((d+1)h−rh′) = r^{−d}(−2D+2r∫(∂_ru)²)+r^{−d−1}(2h−2r(D+a)) = 2r^{1−d}∫_{∂B_r}[(∂_ru)²−2U∂_ru/r+U²/r²]dσ+2r^{−d}a, because D = ∫_{∂B_r}U∂_ru dσ−a; rH′ = r^{−d−1}(−2h+2r(D+a)).]

Since |U| ≤ 2|x−x₀|: |W| ≤ C, 0 ≤ H ≤ C, |a(r)| ≤ Cr^d.

**First moments.** Let P(x₀,s) = ∫_{B_s(x₀)}(x−x₀)dν(x) and let F̃_s(x₀) be the mean of ∇u over B_s(x₀). Then for 0 < r₁ < r₂

(3.2) ∫_{r₁}^{r₂}2s^{−d−1}P(x₀,s)ds = (2ω_d/d)(F̃_{r₂}(x₀)−F̃_{r₁}(x₀)).

*Proof.* Let M(s) = ∫_{S^{d−1}}u(x₀+sθ)θ dσ(θ). By the divergence theorem M(s)/s = s^{−d}∫_{B_s}∇u dx = (ω_d/d)F̃_s, and M′(s) = s^{1−d}∫_{∂B_s}(∂_ru)θ dσ. Green's formula for the functions u and (x−x₀)_i gives P(s) = ∫_{∂B_s}(sθ∂_ru−uθ)dσ = s^dM′−s^{d−1}M = s^{d+1}(M/s)′. ∎

## 4. No dust

**Lemma 4.1.** There is ε₁ = ε₁(d) > 0: if u is stationary, Lip(u) ≤ 2, a ∈ ℝ^d, |a| ≥ ¼ and ⨍_{B_r(x)}|∇u−a|² ≤ ε₁, then ν(B_{r/2}(x)) = 0.

*Proof.* (i) For every constant vector a, with f = ∇u−a: T[∇u] = T[a]+(a⊗f+f⊗a−(a·f)I)+T[f] (we write T[f] = f⊗f−½|f|²I). As f is curl free, the divergence of the middle term is a div f+(a·∇)f−∇(a·f) = aν. So

(4.1) aν = −div T[∇u−a] in 𝒟′ for every a ∈ ℝ^d.

Testing with aψ, ψ a cut-off with ψ = 1 on B_s(y), ψ = 0 off B_{2s}(y), |∇ψ| ≤ 1/s: |a|²ν(B_s(y)) ≤ (3/2)|a|s^{−1}∫_{B_{2s}(y)}|∇u−a|²dx.

(ii) Let e(y,s) = min_a⨍_{B_s(y)}|∇u−a|², attained for the mean a_{y,s}. *Claim:* for θ ≤ ¼ and |a_{y,s}| ≥ ⅛, e(y,θs) ≤ C₁θ²e(y,s)+C_θe(y,s)^{1+1/(d+2)}.
Let B = B_{s/2}(y), a = a_{y,s}, let ℓ be affine with ∇ℓ = a and ∫_{B_s(y)}(u−ℓ) = 0, and let v be harmonic in B, v = u on ∂B. By Poincaré's inequality and the Lipschitz bound |u−ℓ| ≤ Cs e(y,s)^{1/(d+2)} on B, so |u−v| ≤ 2 sup_B|u−ℓ| by the maximum principle. By (i), ν(B) ≤ C s^{d−1}e(y,s). So ∫_B|∇(u−v)|² = −∫_B(u−v)dν ≤ Cs^de(y,s)^{1+1/(d+2)}. The harmonic field ∇v satisfies ⨍_{B_{θs}(y)}|∇v−∇v(y)|² ≤ Cθ²⨍_B|∇v−a|² ≤ Cθ²(e(y,s)+e(y,s)^{1+1/(d+2)}). This gives the claim.

(iii) Fix θ ≤ ¼ with C₁θ² ≤ ½θ^{3/2}. If e(y,s) ≤ ε₂ is small and |a_{y,s}| ≥ ⅛, then e(y,θs) ≤ θ^{3/2}e(y,s), and |a_{y,θs}−a_{y,s}| ≤ θ^{−d/2}e(y,s)^{1/2}. Let y ∈ B_{r/2}(x), s_k = θ^kr/2. Then e(y,s_0) ≤ 2^dε₁ and |a_{y,s_0}−a| ≤ (2^dε₁)^{1/2}. If ε₁ is small, induction gives e(y,s_k) ≤ θ^{3k/2}2^dε₁ and |a_{y,s_k}| ≥ ⅛ for all k. By (i), ν(B_{s_k/2}(y)) ≤ Cs_k^{d−1}θ^{3k/2}. The ball B_{r/2}(x) is covered by Cθ^{−kd} such balls, so ν(B_{r/2}(x)) ≤ Cr^{d−1}θ^{−kd+k(d−1)+3k/2} = Cr^{d−1}θ^{k/2} → 0. ∎

**Corollary 4.2.** There is ε₃ = ε₃(d) > 0: if u is stationary, Lip(u) ≤ 2, ℓ is affine, |∇ℓ| ≥ ¼ and |u−ℓ| ≤ ε₃r on B_r(x), then ν(B_{r/4}(x)) = 0.

*Proof.* With a cut-off ζ, ζ = 1 on B_{r/2}(x): ∫ζ²|∇(u−ℓ)|² = −∫ζ²(u−ℓ)dν−2∫ζ(u−ℓ)∇ζ·∇(u−ℓ), so ⨍_{B_{r/2}(x)}|∇(u−ℓ)|² ≤ C(ε₃+ε₃²). Use Lemma 4.1 with r/2. ∎

## 5. The L¹-distance of the squares

Let 𝒫 be the set of all P = (m,e,b,c) with ½ ≤ m ≤ 2, |e| = 1, b, c ∈ ℝ; we also write P(x) = m|x·e−b|+c; (m,e,b,c) and (m,−e,−b,c) are identified. For a stationary u with Lip(u) ≤ 1, z ∈ ℝ^d, r > 0 let

Θ_P = (u−c)²−m²(x·e−b)², A(z,r) = inf_{P∈𝒫} r^{−d−2}∫_{B_r(z)}|Θ_P|dx, 𝒜(z,r) = sup_{R≥r}(r/R)^{1/2}A(z,R).

P = (1,e,z·e,u(z)) shows A ≤ C_A = C_A(d), so 𝒜 ≤ C_A. If A(z,r) < ε₄ and z ∈ G, the infimum is attained, because by Lemma 5.1 below a minimizing sequence is bounded; we then speak of *optimal* P for (z,r). If B_r(z) ⊂ B_R(z′), then A(z,r) ≤ (R/r)^{d+2}A(z′,R). By definition 𝒜(z,r) ≤ (r/r′)^{1/2}𝒜(z,r′) for r′ ≤ r.

**Lemma 5.1.** There is ε₄ = ε₄(d) > 0: let Lip(u) ≤ 1, z ∈ G, P ∈ 𝒫 and t = r^{−d−2}∫_{B_r(z)}|Θ_P|dx ≤ ε₄. With t̄ = t^{1/(d+2)}: |b−z·e| ≤ Ct̄r, |u−P| ≤ Ct̄r on B_{3r/4}(z), and |x·e−b| ≤ Ct̄r for x ∈ G∩B_{r/2}(z).

*Proof.* Let z = 0, r = 1, c = 0. (a) ||u|−m|x·e−b|| ≤ Ct̄ on B_{3/4}: the left side λ(x) has Lipschitz constant ≤ 3 and |Θ_P| = λ·(|u|+m|x·e−b|) ≥ λ²; if λ(x) = s, then λ ≥ s/2 on B(x,min(s,1)/6), so t ≥ c min(s,1)^{d+2}.
(b) Let K₁ be large. On each of the convex sets Σ^± = {x ∈ B_{3/4}: ±(x·e−b) > K₁t̄} the function u has no zeros by (a), so it has a constant sign (if Σ^± ≠ ∅). If |b| ≥ K₂t̄ with K₂ ≫ K₁, or if u has different signs on Σ^+ and Σ^−, then u differs on the ball B(0,ρ), ρ = ½min(|b|,½) in the first case and ρ = ½ in the second one, by at most Ct̄ from an affine function with gradient ±me. For large K₂ and small t, Ct̄ ≤ ε₃ρ, and Corollary 4.2 gives ν(B_{ρ/4}) = 0, a contradiction to 0 ∈ G. So |b| ≤ K₂t̄, and the signs are equal. If both are negative, then u ≤ −m|x·e−b|+Ct̄ on B_{3/4} and |u(be)| ≤ Ct̄; since u is subharmonic, u(be) ≤ ⨍_{B(be,1/2)}u ≤ −c+Ct̄, which is false for small t. So u ≥ 0 on Σ^±, and |u−P| ≤ Ct̄ on B_{3/4}.
(c) If x ∈ B_{1/2} and |x·e−b| = ρ ≥ K₂t̄, then on B(x,min(ρ,¼)) u differs by at most Ct̄ ≤ ε₃min(ρ,¼) from an affine function with gradient ±me, and x ∉ G by Corollary 4.2. ∎

**Lemma 5.2.** There is ε₅ = ε₅(d) > 0: if Lip(u) ≤ 1, z ∈ G, P, P′ ∈ 𝒫 and r^{−d−2}∫_{B_r(z)}(|Θ_P|+|Θ_{P′}|)dx = t ≤ ε₅, then for the right choice of the sign of (e′,b′)
|m−m′|+|e−e′|+r^{−1}|(b−z·e)−(b′−z·e′)|+r^{−1}|c−c′| ≤ Ct.

*Proof.* Let z = 0, r = 1. We have Θ_P−Θ_{P′} = −2(c−c′)(u−c)−(c−c′)²−m²(x·e−b)²+m′²(x·e′−b′)², and by Lemma 5.1 u−c = m|x·e|+O(t̄) on B_{3/4}, |b|, |b′| ≤ Ct̄. So with α = −2m(c−c′) and the quadratic polynomial 𝔮 = m′²(x·e′−b′)²−m²(x·e−b)²−(c−c′)², ∫_{B_{3/4}}|α|x·e|+𝔮|dx ≤ t+C|α|t̄. As |x·e| is not a polynomial and the space of the functions α|x·e|+𝔮 has finite dimension, |α|+‖𝔮‖ ≤ C(t+|α|t̄); for small t, |α|+‖𝔮‖ ≤ Ct. So |c−c′| ≤ Ct; the quadratic part of 𝔮 gives m′²e′⊗e′−m²e⊗e = O(t), hence |m−m′| ≤ Ct (trace) and |e−e′| ≤ Ct for the right sign; the linear part gives m′²b′e′−m²be = O(t), hence |b−b′| ≤ Ct. ∎

## 6. Exact identities

Let u be stationary, Lip(u) ≤ 2, |e| = 1, x = y+he, y ⟂ e, I′ the identity on e^⊥, and

f = ∂_hu, p = ∇_yu, g = ½(1−f²+|p|²), Θ = u²−h², q = u−hf, B = p⊗p−|p|²I′.

Here uν is a (signed) measure, as u is continuous. In 𝒟′(ℝ^d):

(6.1) ΔΘ = −4g+4|p|²+2uν,
(6.2) ∂_hg = div_y(fp), ∂_h(fp) = −∇_yg−div_yB,
(6.3) Δg = −D_y²:B,
(6.4) h∂_hΘ−Θ+2h²g = h²|p|²−q²,
(6.5) ∇_yΘ−2hfp = 2qp.

*Proof.* Δ(u²) = 2|∇u|²+2uν and |∇u|² = f²+|p|² = 1−2g+2|p|²: (6.1). T[u] has the components T_{hh} = ½(f²−|p|²) = ½−g, T_{hy} = fp, T_{yy} = p⊗p−½(f²+|p|²)I′ = B+(g−½)I′; div T[u] = 0 is (6.2), and (6.3) follows. (6.4): 2huf−2h²−u²+h²+h²−h²f²+h²|p|² = h²|p|²−(u−hf)². (6.5): 2up−2hfp = 2qp. ∎

**Lemma 6.1.** For ψ, ξ ∈ C_c^∞(ℝ^d)

(6.6) ∫(½Δψ+h²ξ)u dν+∫[(∂_h²ψ+h²ξ)|p|²+D_y²ψ(p,p)]dx+∫ξq²dx = ∫Θ[¼Δ²ψ+½Δ(h²ξ)+2ξ+h∂_hξ]dx.

*Proof.* Let χ = ½Δψ+h²ξ. By (6.1) ∫χu dν = ½∫ΘΔχ+2∫χg−2∫χ|p|². By (6.3) and (6.4) 2∫χg = ∫gΔψ+∫2h²gξ = −∫D_y²ψ(p,p)+∫Δ_yψ|p|²+∫ξ(h²|p|²−q²)+∫Θ(2ξ+h∂_hξ). Add. ∎

**Lemma 6.2 (attained maximum).** Let u be stationary, |∇u| ≤ 1 a.e., ν ≠ 0, and |∇u(p)| = 1 for some p ∉ G. Then u = |x·e−b|+c with |e| = 1. (This is (P6). It also follows from Proposition 6 of n051_X_uses_Z2.md and the claim in §1.3; here is a direct proof.)

*Proof.* Let O be the component of ℝ^d∖G with p ∈ O, and e = ∇u(p). On O, ∇u is harmonic and ∇u·e ≤ 1 with equality at p; so ∇u ≡ e on O.

(i) *If x ∈ O and z is a nearest point of G to x, ϱ = |x−z|, then ω := (z−x)/ϱ = −e.* For y ∈ G, |y−x| ≥ ϱ means (y−z)·ω ≥ −|y−z|²/(2ϱ). Let N(s) = ∫_{B_s(z)}|(y−z)·ω|dν(y); so N(s) ≤ P(z,s)·ω+Cs^{d+1}/ϱ, and by (3.2) ∫_0^ϱs^{−d−1}N(s)ds < ∞. As N is nondecreasing, s^{−d}N(s) → 0 for s → 0. Let u_i = (u(z+r_i·)−u(z))/r_i → ũ, r_i → 0 (Lemma 2.1). Then ∫_{B_R}|ξ·ω|dν_i = r_i^{−d}N(r_iR) → 0, so ν̃ is carried by ω^⊥. The balls B(x,ϱ), rescaled at z, fill {ξ·ω < 0}; so ũ = e·ξ for ξ·ω ≤ 0. By Corollary 4.2 ν̃ ≠ 0 (otherwise ũ = e·ξ on ℝ^d and u_i → ũ uniformly on B_1, but 0 ∈ G_i). In {ξ·ω > 0} the function ũ−e·ξ is harmonic, vanishes on the boundary and grows at most linearly; so it is ϰ ξ·ω with a constant ϰ, and ϰ > 0, since ν̃ = ϰ𝓗^{d−1}|_{ω^⊥} ≥ 0, ≠ 0. As div T[ũ] = 0, T[e+ϰω]ω = T[e]ω, that is, ϰe+(ϰ²/2)ω = 0. Hence ω = −e (and ϰ = 2).

(ii) *O is a half-space.* Let ϱ(x) = dist(x,G). If ϱ is differentiable at x ∈ O, then ∇ϱ(x) = −ω = e by (i). So ϱ(x) = x·e−b on O with a constant b. On ∂O ⊂ G we have ϱ = 0. So O ⊂ {x·e > b}, and ∂O does not meet this half-space; hence O = {x·e > b}.

(iii) With h = x·e and the notation of §6, r := ½(1−|∇u|²) ≥ 0, g = r+|p|² ≥ 0 and g = 0 for h > b. By (6.3), ∂_h²g+D_y²:N = 0 with N = gI′+B = p⊗p+rI′, 0 ≤ N ≤ gI′. Let φ(y) = exp(−(1+|y|²)^{1/2}), |D²φ| ≤ φ, and G_φ(h) = ∫g(y,h)φ(y)dy ∈ L^∞(ℝ). Then G_φ″ = −∫N:D²φ dy in 𝒟′(ℝ), so |G_φ″| ≤ nG_φ, G_φ ∈ W^{2,∞}, and G_φ = 0 for h > b. By uniqueness for ordinary differential inequalities G_φ ≡ 0. So g = 0 a.e., that is, ∇_yu = 0 and |∂_hu| = 1 a.e.: u is a function of h with slopes ±1, convex and not affine. ∎

## 7. Contact points and the one-sided bound

**Lemma 7.1.** Let u be stationary, Lip(u) ≤ 2, x₀ ∈ G, R > 0, ℓ ∈ ℝ^d, k ≥ 0 and

(7.1) u(x)−u(x₀) ≥ ℓ·(x−x₀)−k|x−x₀|² for all x ∈ G∩B_R(x₀).

Then W(x₀,s) ≥ −C(|ℓ|+ks) for 0 < s ≤ R, and H(x₀,2s)−H(x₀,s) ≥ −C(|ℓ|+ks) for 0 < s ≤ R/2.

*Proof.* By (7.1), a(s) ≥ ℓ·P(x₀,s)−2ω_dks^{d+1} for s ≤ R; with (3.2) and |F̃_s| ≤ 2, for r₁ < r₂ ≤ R

(7.2) ∫_{r₁}^{r₂}2s^{−d−1}a(s)ds ≥ −C₂(|ℓ|+kr₂).

Suppose W(s₀) = −C₂(|ℓ|+ks₀)−κ with κ > 0, s₀ ≤ R. By (3.1) and (7.2) W(r₁) ≤ W(s₀)+C₂(|ℓ|+ks₀) = −κ for all r₁ < s₀. Again by (3.1)
H(s₀)−H(r₁) = ∫_{r₁}^{s₀}2W ds/s+∫_{r₁}^{s₀}2s^{−d−1}a ds ≤ −2κ log(s₀/r₁)+W(s₀)−W(r₁).
As W and H are bounded, this is false for small r₁. So the first claim holds. The second one follows from rH′ = 2W+2r^{−d}a, the first one and (7.2). ∎

**Lemma 7.2.** Let u be stationary, Lip(u) ≤ 2, h = x·e, Θ = u²−h², t = ∫_{B_4}|Θ|dx ≤ 1, t̄ = t^{1/(d+2)}, and |u−|h|| ≤ C_*t̄ on B_3. Then u ≥ −Ct on G∩B_1, where C depends on d and C_* only.

*Proof.* Let N = d+1 and let Q₀ = max_{x∈G∩B̄_2}(2−|x|)^Nu^−(x) > 0 be attained at x₁; q = −u(x₁) > 0, ρ₀ = (2−|x₁|)/2 ≤ 1. On G∩B̄(x₁,ρ₀) we have 2−|x| ≥ ρ₀, so u^− ≤ 2^Nq. Let k = 2^{N+3}q/ρ₀² and let x̂ be a minimum point of u+k|x−x₁|² on G∩B̄(x₁,ρ₀). For |x−x₁| ≥ ρ₀/2 this function is ≥ −2^Nq+2^{N+1}q > 0, and at x₁ it is −q. So |x̂−x₁| < ρ₀/2 and q̂ := −u(x̂) ≥ q. For x ∈ G∩B(x̂,ρ₀/2)
u(x)−u(x̂) ≥ k|x̂−x₁|²−k|x−x₁|² = −2k(x̂−x₁)·(x−x̂)−k|x−x̂|²,
which is (7.1) with |ℓ| ≤ kρ₀. By Lemma 7.1, H(x̂,2s)−H(x̂,s) ≥ −Ckρ₀ ≥ −Cq/ρ₀ for s ≤ ρ₀/4.
Since (u−u(x̂))² = h²+Θ+2q̂u+q̂²,

(7.3) H(x̂,s) = ω_d/d+ω_ds^{−2}(h(x̂)²+q̂²)+Φ(s)+2q̂s^{−d−1}∫_{∂B_s(x̂)}u dσ, Φ(s) = s^{−d−1}∫_{∂B_s(x̂)}Θ dσ.

From |h|−C_*t̄ ≤ u we get q̂ ≤ C_*t̄ and |h(x̂)| ≤ C_*t̄. So ∫_{∂B_s(x̂)}u dσ = c_*s^d+O(t̄s^{d−1}), c_* = ∫_{S^{d−1}}|θ·e|dσ > 0. The second term of (7.3) decreases in s. Hence
q̂c_*/s ≤ Cq̂t̄/s²+|Φ(2s)|+|Φ(s)|+Cq/ρ₀.
Take the mean over s ∈ [s₀,2s₀], s₀ ≤ ρ₀/8: q̂c_*/(2s₀) ≤ Cq̂t̄/s₀²+Cs₀^{−d−2}t+Cq/ρ₀. Choose s₀ = c₂ρ₀ with a small c₂ = c₂(d): the last term is at most q̂c_*/(8s₀). If Ct̄/s₀² ≤ c_*/(8s₀), we get q ≤ q̂ ≤ Cs₀^{−d−1}t, so Q₀ = (2ρ₀)^{d+1}q ≤ Ct. Otherwise ρ₀ ≤ Ct̄ and Q₀ ≤ (2ρ₀)^{d+1}C_*t̄ ≤ Ct̄^{d+2} = Ct. On G∩B_1, u^− ≤ Q₀. ∎

**Corollary 7.3.** Let Lip(u) ≤ 1, z ∈ G, P = (m,e,b,c) ∈ 𝒫, t = r^{−d−2}∫_{B_r(z)}|Θ_P|dx ≤ ε₆(d). Then u ≥ c−Ctr on G∩B_{r/16}(z).

*Proof.* Let r = 1, let x_* be the projection of z to {x·e = b}, and apply Lemma 7.2 to 8m^{−1}(u(x_*+x/8)−c); its hypotheses follow from Lemma 5.1, and B(x_*,1/8) ⊃ B(z,1/16) for small t. ∎

## 8. Improvement of flatness

**Lemma 8.1.** There is ε₇ = ε₇(d) > 0: let u be stationary, Lip(u) ≤ 1, z ∈ G, r > 0, 𝒜(z,r) ≤ ε₇, and let an optimal P for (z,r) have m ≥ 5/8. Then A(z,s) ≤ ½𝒜(z,r) for r/4 ≤ s ≤ r.

*Proof.* Suppose that this is false. After dilations, translations and rotations there are stationary functions with constants ≤ 1, points z_j = ζ_je of their supports, δ_j = 𝒜(z_j,1) → 0, δ_j > 0, s_j ∈ [¼,1] with A(z_j,s_j) > ½δ_j, and optimal P_j = (m_j,e,0,c_j) for (z_j,1), m_j ≥ 5/8. By Lemma 5.1 ζ_j → 0. Subtract c_j and divide by m_j. From now on u_j denotes the new function (stationary, Lip(u_j) ≤ 2), ν_j, G_j belong to it, h = x·e, Π = {h = 0} = ℝ^n, Θ_j = u_j²−h², and f_j, p_j, g_j, q_j, B_j are as in §6. So ∫_{B_1(z_j)}|Θ_j| ≤ 4δ_j.

**Step 1 (growth).** Put R_j = (ε₈/δ_j)² with a small ε₈(d). For 1 ≤ R = 2^i ≤ R_j we have A(z_j,R) ≤ R^{1/2}δ_j ≤ ε₈ for the original functions. By Lemma 5.2 the optimal P for the radii 2^i and 2^{i+1} differ by C2^{i/2}δ_j in (m,e) and by C2^{i}2^{i/2}δ_j in (b−z_j·e,c). Summation over i shows that the optimal P for R differs from P_j by CR^{1/2}δ_j in (m,e) and CR^{3/2}δ_j in (b−z_j·e,c); inserting this in Θ_P we get for 1 ≤ R ≤ R_j/4

(8.1) ∫_{B_R}|Θ_j|dx ≤ CR^{d+5/2}δ_j.

With Lemma 5.1 and Corollary 7.3, applied to P_j on B_{2R}(z_j) and B_{32R}(z_j) (t ≤ CR^{1/2}δ_j is small if ε₈ is small), for 1 ≤ R ≤ R_j/200:

(8.2) |u_j−|h|| ≤ C(R^{1/2}δ_j)^{1/(d+2)}R on B_R, and |h| ≤ C(R^{1/2}δ_j)^{1/(d+2)}R on G_j∩B_R;
(8.3) u_j ≥ −CR^{3/2}δ_j on G_j∩B_R.

Let R_j′ = c₃δ_j^{−1/(d+3)}; for small c₃ the right sides of (8.2) are ≤ 1/100 for R ≤ R_j′. If |x| ≤ R_j′/2 and |h(x)| ≥ ¼, then u_j−|h| is harmonic on B(x,⅛), u_j > 0 there and |u_j−|h|| ≤ 8|Θ_j|. So by (8.1)

(8.4) |u_j(x)−|h(x)||+|∇(u_j−|h|)(x)| ≤ C(1+|x|)^{d+5/2}δ_j.

In the same way, for every R and τ > 0 the left side of (8.4) is ≤ C_{R,τ}δ_j on B_R∩{|h| ≥ τ}, and G_j∩B_R∩{|h| ≥ τ} = ∅, if j ≥ j(R,τ).

**Step 2 (a priori bounds).** For every R there is C_R with

(8.5) ∫_{B_R}(|p_j|²+q_j²)dx+∫_{B_R}|u_j|dν_j ≤ C_Rδ_j for j ≥ j(R).

*Proof.* Let φ(y) = exp(−λ(1+|y|²)^{1/2}) with λ = λ(d) so small that |D²φ| ≤ φ/8 (operator norm) and |Δφ| ≤ φ/8; all derivatives of φ are ≤ Cφ. Let k, k₁ ∈ C_c^∞(−1,1) be even, k = 1+2h² and k₁ = 1 for |h| ≤ ¼, k₁ ≥ 0. Use (6.6) with ψ = φ(y)k(h), ξ = φ(y)k₁(h) (first with an additional cut-off in y, which then tends to 1; all integrals converge absolutely). For |h| ≤ ¼: φ ≤ ½Δψ+h²ξ ≤ 3φ and (∂_h²ψ+h²ξ)|p_j|²+D_y²ψ(p_j,p_j) ≥ 3φ|p_j|². So

∫_{|h|≤1/4}φu_j^+dν_j+3∫_{|h|≤1/4}φ|p_j|²dx+∫_{|h|≤1/4}φq_j²dx ≤ C∫_{|h|<1}φ|Θ_j|dx+3∫_{|h|≤1/4}φu_j^−dν_j+C∫_{1/4<|h|<1}φ(|p_j|²dx+|u_j|dν_j).

By (8.1) the first integral on the right is at most CΣ_{R=2^i≤R_j/4}e^{−λR/2}R^{d+5/2}δ_j+Ce^{−cR_j} ≤ Cδ_j. By (8.3) the second one is at most Cδ_j+Ce^{−cR_j} ≤ Cδ_j. In the third one, the part |x| ≤ R_j′/2 is at most Cδ_j² by (8.4), because there are no points of G_j; the part |x| > R_j′/2 is at most Ce^{−cR_j′} ≤ Cδ_j². So the left side is ≤ Cδ_j. The same holds with φ(·−y₀), with a constant depending on |y₀|. With (8.4) for |h| ≥ ¼ (there q_j = (u_j−|h|)−h∂_h(u_j−|h|)) we get (8.5). ∎

**Step 3 (limits).** We pass to a subsequence such that, weakly as measures on ℝ^d,

|p_j|²dx/δ_j → σ, p_j⊗p_j dx/δ_j → ϑ, q_j²dx/δ_j → ρ, u_jν_j/δ_j → ω.

By (8.4) and its local version all limits are carried by Π; we regard them also as measures on Π = ℝ^n. ϑ is a positive semidefinite matrix measure, σ = tr ϑ ≥ 0, ρ ≥ 0, ω is real. Moreover u_j → |h| locally uniformly, ∇u_j → ∇|h| in L²_loc, ν_j → 2𝓗^n|_Π weakly (Lemma 2.1).

By (6.1) and (6.3), Δ²(Θ_j/δ_j) = 4D_y²:(B_j/δ_j)+Δ((4|p_j|²+2u_jν_j)/δ_j). The right side consists of second derivatives of measures that are bounded on every ball, and Θ_j/δ_j is bounded in L¹(B_R) for every R. The second derivatives of the fundamental solution of Δ² are O(|x|^{2−d}), hence locally in L¹; convolution with them maps bounded sets of measures to precompact sets of L¹_loc; and biharmonic functions that are bounded in L¹(B_R) are precompact in L¹(B_{R/2}). So for a further subsequence Θ_j/δ_j → Θ_∞ in L¹_loc(ℝ^d), and by (8.1)

(8.6) ∫_{B_R}|Θ_∞|dx ≤ CR^{d+5/2}, R ≥ 1.

By (6.1) g_j/δ_j → g_∞ in 𝒟′. We get in 𝒟′(ℝ^d)

(8.7) ΔΘ_∞ = −4g_∞+4σ+2ω, Δg_∞ = −D_y²:(ϑ−σI′), h∂_hΘ_∞−Θ_∞+2h²g_∞ = −ρ.

(In the last equation h²σ = 0, since σ is carried by Π.)

*Slices.* For ζ ∈ C_c^∞(ℝ^n), supp ζ ⊂ B_R, let g^ζ(h) = ∫g_∞(y,h)ζ(y)dy, Θ^ζ(h) = ∫Θ_∞(y,h)ζ(y)dy (distributions in h). On B_{2R+2} write g_∞ = g⁽¹⁾−D_y²:(Γ∗μ_R), where Γ is the fundamental solution of Δ, μ_R is ϑ−σI′ multiplied by a cut-off function that is 1 on B_{2R+2}, and g⁽¹⁾ is harmonic there. As ∫_{|y|≤R}|Γ(y−y′,h)|dy ≤ C_R for all y′, h,

(8.8) g^ζ is a bounded function on |h| ≤ 1, |g^ζ| ≤ C_R‖ζ‖_{C²}.

By (8.7), (Θ^ζ)″ = −Θ^{Δζ}−4g^ζ+(4σ+2ω)(ζ)δ_{h=0} on (−1,1). So (Θ^ζ)′ is of bounded variation, and Θ^ζ is Lipschitz near 0. The third equation of (8.7) reads h(Θ^ζ)′−Θ^ζ+2h²g^ζ = −ρ(ζ)δ_{h=0}. The left side is a bounded function; hence

(8.9) ρ = 0 and Θ^ζ(0) = 0 for all ζ.

**Step 4: σ = 0.** This is the step where the averaged monotonicity formula is used. Fix χ ∈ C_c^∞(ℝ^d), χ ≥ 0, χ(y,h) = χ₀(y) for |h| ≤ 1. For r ∈ (0,1] and u = u_j put

𝒲_j(r) = ∫χ(x₀)W(x₀,r)dν_j(x₀), ℋ_j(r) = ∫χ(x₀)H(x₀,r)dν_j(x₀), E_j(r) = ∬_{|x−x₀|<r}χ(x₀)(u_j(x)−u_j(x₀))dν_j(x)dν_j(x₀).

E_j(r) is the integral of χ(x₀)a(r). Exchanging x and x₀ in the part with u_j(x) we get the exact formula

(8.10) E_j(r) = ∬_{|x−x₀|<r}(χ(x)−χ(x₀))u_j(x₀)dν_j(x)dν_j(x₀),

and also E_j(r) = ½∬_{|x−x₀|<r}(χ(x₀)−χ(x))(u_j(x)−u_j(x₀))dν_jdν_j, which shows |E_j(r)| ≤ C_χr²·r^{d−1} = C_χr^{d+1}. By (3.1), for 0 < r₁ < r₂ ≤ 1

(8.11) 𝒲_j(r₂)−𝒲_j(r₁) ≥ ∫_{r₁}^{r₂}2s^{−d−1}E_j(s)ds, rℋ_j′(r) = 2𝒲_j(r)+2r^{−d}E_j(r) for a.e. r.

*𝒲_j(r) → 0 as r → 0.* The function 𝒲_j(r)−∫_0^r2s^{−d−1}E_j(s)ds is nondecreasing and bounded, and the integral tends to 0; so the limit L of 𝒲_j(r) for r → 0 exists. By the second formula ∫_{r₁}^1𝒲_j(s)ds/s = ½(ℋ_j(1)−ℋ_j(r₁))−∫_{r₁}^1s^{−d−1}E_j(s)ds is bounded for r₁ → 0. So L = 0. With r₁ → 0 in (8.11):

(8.12) ½rℋ_j′(r) = 𝒲_j(r)+r^{−d}E_j(r) ≥ ∫_0^r2s^{−d−1}E_j(s)ds+r^{−d}E_j(r) for a.e. r ∈ (0,1).

*The terms with E_j.* We show that for every r ∈ (0,1), with C_χ independent of r and j,

(8.13) δ_j^{−1}[∫_0^r2s^{−d−1}E_j(s)ds+r^{−d}E_j(r)] = O(C_χr)+o(1) (j → ∞), and the left side is bounded by C_χ for all large j and all r ∈ (0,1).

By Taylor's formula in (8.10) and (8.5), E_j(s) = ∫u_j∇χ·P_j(x₀,s)dν_j(x₀)+O(C_χs^{d+1}δ_j), where P_j(x₀,s) = ∫_{B_s(x₀)}(x−x₀)dν_j(x). Let F̃_{j,s}(x₀) be the mean of ∇u_j over B_s(x₀). By (3.2), for 0 < r₁ < r,

∫_{r₁}^r2s^{−d−1}E_j(s)ds = (2ω_d/d)∫u_j∇χ·(F̃_{j,r}−F̃_{j,r₁})dν_j+O(C_χrδ_j).

Let ϱ = ϖ∗ϖ be the radial function of §1.2, ϱ(x) = ϱ*(|x|). Since ϱ(x) = −∫_{|x|}^2(ϱ*)′(t)dt, we have ∇u_j∗ϱ_ε = ∫_0^2λ(t)F̃_{j,tε}dt with the bounded function λ(t) = −(ϱ*)′(t)|B_t|, ∫_0^2λdt = 1. Put r₁ = tε, multiply by λ(t), integrate over t and let ε → 0. By (1.1) with the Lipschitz field X = u_j∇χ, ∫u_j∇χ·(∇u_j∗ϱ_ε)dν_j → 0. As s^{−d−1}E_j(s) is bounded, we get

∫_0^r2s^{−d−1}E_j(s)ds = (2ω_d/d)∫u_j∇χ·F̃_{j,r}dν_j+O(C_χrδ_j).

For fixed r, F̃_{j,r}(x₀) → 0 uniformly for x₀ ∈ G_j∩supp χ, because ∇u_j → ∇|h| in L¹_loc and |h(x₀)| → 0 uniformly by (8.2). In the same way P_j(x₀,r) → 0 uniformly, because ν_j → 2𝓗^n|_Π. With (8.5) this proves (8.13).

*The function ℋ_j.* For x₀ ∈ G_j, (u_j−u_j(x₀))² = h²+Θ_j−2u_j(x₀)u_j+u_j(x₀)². So

H(x₀,r) = ω_d/d+ω_dr^{−2}(h(x₀)²+u_j(x₀)²)+r^{−d−1}∫_{∂B_r(x₀)}Θ_jdσ−2u_j(x₀)r^{−d−1}∫_{∂B_r(x₀)}u_jdσ.

By (8.12) and (8.13), for r₀ ∈ (0,½): ℋ_j(2r₀)−ℋ_j(r₀) = ∫_{r₀}^{2r₀}ℋ_j′dr ≥ −(C_χr₀+o(1))δ_j. Insert the formula for H. The constant ω_d/d cancels, and the term with h(x₀)²+u_j(x₀)² contributes a number ≤ 0. Divide by δ_j, take the mean over r₀ ∈ [τ,2τ], τ ≤ ¼, and let j → ∞. Here ∫_{∂B_r(x₀)}u_jdσ → ∫_{∂B_r}|h|dσ = c_*r^d uniformly; and the functions x₀ ↦ ⨍_τ^{2τ}r₀^{−d−1}∫_{∂B_{r₀}(x₀)}Θ_jdσdr₀/δ_j (and the same with 2r₀) are convolutions of Θ_j/δ_j with bounded kernels of compact support, so they converge locally uniformly to the same expressions for Θ_∞. We get

(8.14) ⨍_τ^{2τ}[Φ(2r₀)−Φ(r₀)+c_*ω(χ₀)/r₀]dr₀ ≥ −C_χτ, Φ(s) = 2s^{−d−1}∫_{ℝ^n}χ₀(y₀)∫_{∂B_s(y₀)}Θ_∞dσdy₀.

*Computation of Φ.* With θ = (θ′,θ_h) ∈ S^{d−1}, s²Φ(s) = 2∫_{S^{d−1}}Θ^{ζ}(sθ_h)|_{ζ=χ₀(·−sθ′)}dσ(θ). By (8.7)–(8.9), for ζ supported in a fixed ball, (Θ^ζ)″ = −Θ^{Δζ}−4g^ζ+(4σ+2ω)(ζ)δ_{h=0}, Θ^ζ(0) = 0; first Θ^ζ and (Θ^ζ)′ are bounded by C‖ζ‖_{C²} on (−1,1), then Θ^{Δζ} by C‖ζ‖_{C⁴}. So

Θ^ζ(h) = A(ζ)h+½(4σ+2ω)(ζ)|h|+O(‖ζ‖_{C⁴}h²), |A(ζ)| ≤ C‖ζ‖_{C²}, A linear.

For ζ = χ₀(·−sθ′) we may replace A(ζ) and (4σ+2ω)(ζ) by their values at χ₀ with an error O(s). Since ∫θ_hdσ = 0 and ∫|θ_h|dσ = c_*: Φ(s) = c_*(4σ+2ω)(χ₀)/s+O(1) for s → 0. So Φ(2r₀)−Φ(r₀) = −c_*(2σ+ω)(χ₀)/r₀+O(1), and (8.14) becomes

−2c_*σ(χ₀)⨍_τ^{2τ}dr₀/r₀+O(1) ≥ −C_χτ.

Hence σ(χ₀) ≤ Cτ for all small τ, that is, σ(χ₀) = 0. As χ₀ ≥ 0 was arbitrary, **σ = 0**, and ϑ = 0. In particular ∫_{B_R}|p_j|²dx = o(δ_j).

**Step 5 (the limit function).** By σ = ρ = 0, |q_jp_j| ≤ ½(q_j²+|p_j|²) and B_j are o(δ_j) in L¹_loc. So (8.7), (6.5) and (6.2) give

(8.15) ΔΘ_∞ = −4g_∞+2ω, Δg_∞ = 0, h∂_hΘ_∞−Θ_∞+2h²g_∞ = 0,

and f_jp_j/δ_j =: M_j satisfies 2hM_j → ∇_yΘ_∞, ∂_hM_j → −∇_yg_∞ in 𝒟′. Every η ∈ C_c^∞(ℝ^d) is of the form η = hη₁+∂_hη₂ with η₁, η₂ ∈ C_c^∞(ℝ^d) (take k₀ ∈ C_c^∞((½,1)), ∫k₀ = 1, hη₁ = k₀(h)∫η dh′). So M_j converges in 𝒟′ to a distribution M_∞ with 2hM_∞ = ∇_yΘ_∞ and ∂_hM_∞ = −∇_yg_∞. The function g_∞ is harmonic in ℝ^d, in particular smooth; so M_∞ = m₀(y)−∫_0^h∇_yg_∞(y,h′)dh′ with a distribution m₀ on ℝ^n. Let J = Θ_∞+2h∫_0^hg_∞(y,h′)dh′ ∈ L¹_loc. Then ∇_yJ = 2hm₀(y), and the third equation of (8.15) becomes h∂_hJ = J. Hence J = hC_+(y) for h > 0 and J = hC_−(y) for h < 0, with ∇_yC_+ = ∇_yC_− = 2m₀. So C_+−C_− = 4ĉ with a constant ĉ. With C = ½(C_++C_−)

(8.16) Θ_∞ = 2ĉ|h|+2h w, w(y,h) = ½C(y)−∫_0^hg_∞(y,h′)dh′.

For h ≠ 0, ΔΘ_∞ = −4g_∞ and Δ(2hw) = 2hΔw+4∂_hw = 2hΔw−4g_∞, so Δw = 0 off Π. On the other hand Δw = ½ΔC(y)−∂_hg_∞(y,h)+∫_0^h∂_h²g_∞dh′ = ½ΔC(y)−∂_hg_∞(y,0) does not depend on h. So Δw = 0 in ℝ^d, w is smooth and harmonic. The function hw is biharmonic, and ∫_{B_R}|hw|dx ≤ CR^{d+5/2} for R ≥ 1 by (8.6). So its third derivatives vanish (interior estimates on B_R, R → ∞), hw is a polynomial of degree ≤ 2, and w = α+β·y+γh.

*Contradiction.* Let c_j′ = δ_jĉ and L_j(x) = h+δ_j(α+β·y+γh). Then L_j(x) = m_j′(x·e_j′−b_j′) with |e_j′| = 1, m_j′ = 1+O(δ_j), and
(u_j−c_j′)²−L_j² = Θ_j−2δ_jĉu_j−2δ_jh(α+β·y+γh)+O(δ_j²) on B_2.
Divided by δ_j this tends to Θ_∞−2ĉ|h|−2hw = 0 in L¹(B_2). For the original functions this means: there are P_j′ with slopes m_jm_j′ and ∫_{B_1(z_j)}|Θ_{P_j′}|dx = o(δ_j). Here m_j ≥ 5/8, and m_j ≤ 1+o(1) by Lemma 5.1, since the original functions have Lipschitz constant ≤ 1; so P_j′ ∈ 𝒫 for large j. Hence A(z_j,s_j) ≤ 4^{d+2}o(δ_j) = o(δ_j), a contradiction to A(z_j,s_j) > ½δ_j. ∎

## 9. Decay and regularity

**Corollary 9.1.** There are ε₉ ∈ (0,ε₇) and C depending only on d: let Lip(u) ≤ 1, z ∈ G, r > 0, 𝒜(z,r) ≤ ε₉, and let an optimal P for (z,r) have m ≥ ¾. Then 𝒜(z,s) ≤ 2(s/r)^{1/2}𝒜(z,r) for 0 < s ≤ r, and all optimal P for (z,s), s ≤ r, have slopes in [m−Cε₉,m+Cε₉] ⊂ [5/8,2].

*Proof.* Let r_i = 4^{−i}r. We show by induction 𝒜(z,r_i) ≤ 2^{−i}𝒜(z,r) and that optimal slopes for r_i are ≥ 5/8. If this holds for i, Lemma 8.1 gives A(z,s) ≤ ½𝒜(z,r_i) for r_{i+1} ≤ s ≤ r_i, and for s ≥ r_i, (r_{i+1}/s)^{1/2}A(z,s) ≤ ½𝒜(z,r_i); so 𝒜(z,r_{i+1}) ≤ ½𝒜(z,r_i). By Lemma 5.2, optimal P for (z,r_i) and (z,r_{i+1}) have slopes that differ by at most C(A(z,r_i)+4^{d+2}A(z,r_i)) ≤ C2^{−i}ε₉; the sum of these numbers is ≤ Cε₉ ≤ 1/8. For r_{i+1} ≤ s ≤ r_i, 𝒜(z,s) ≤ (s/r_{i+1})^{1/2}𝒜(z,r_{i+1}) ≤ 2(s/r)^{1/2}𝒜(z,r); the slopes are compared in the same way. ∎

**Consequence.** In Corollary 9.1 let P_s be optimal for (z,s). By Lemma 5.2 the numbers (m,e) of P_s form a Cauchy family for s → 0 with differences ≤ C(s/r)^{1/2}ε₉, and s^{−1}|b−z·e|, s^{−1}|c−u(z)| → 0 by Lemma 5.1; summing the differences from s downwards we get m_z ∈ [5/8,2], |e_z| = 1 with

(9.1) ∫_{B_s(z)}|(u−u(z))²−m_z²((x−z)·e_z)²|dx ≤ Cs^{d+2}(s/r)^{1/2}𝒜(z,r), 0 < s ≤ r.

With α = 1/(2d+4), κ = C𝒜(z,r)^{2α}, Lemma 5.1 gives for 0 < s ≤ r/2

(9.2) |u(x)−u(z)−m_z|(x−z)·e_z|| ≤ κs(s/r)^α on B_s(z), |(x−z)·e_z| ≤ κs(s/r)^α for x ∈ G∩B_s(z).

**Lemma 9.2 (regularity).** There are ε₁₀ > 0 and κ₀ ∈ (0,1) depending only on d: let Lip(u) ≤ 1, z₀ ∈ G, 𝒜(z₀,r) ≤ ε₁₀, and let an optimal P for (z₀,r) have m ≥ 7/8. Then there is a harmonic function v on B_{κ₀r}(z₀) with u−u(z₀) = |v| there.

*Proof.* Let r = 1, z₀ = 0, u(0) = 0, and let e belong to an optimal P for (0,1). For z ∈ G∩B_{1/2} and R ≥ ½, A(z,R) ≤ CA(0,R+½); so 𝒜(z,½) ≤ C𝒜(0,1) ≤ Cε₁₀, and by Lemma 5.2 the optimal P for (z,½) has slope ≥ ¾ and a direction with |e_{z,1/2}−e| ≤ Cε₁₀. So (9.2) holds for all z ∈ G∩B_{1/2} (with r = ½, s ≤ ¼) with one small constant κ, and |e_z−e| ≤ κ for the right sign of e_z. We write "≤ κ′" for quantities that are small with ε₁₀.

(a) If z ∈ G∩B_{1/4}, s ≤ ¼, (w−z)·e_z = 0 and |w−z| ≤ s/2, then dist(w,G) ≤ Kκs^{1+α} with K = K(d). Otherwise u is harmonic on B(w,ρ), ρ = Kκs^{1+α} (≤ s/4), and by (9.2) |u−u(z)−m_z|(x−z)·e_z|| ≤ 2ρ/K there; this contradicts the mean value property for large K.

(b) For z, z′ ∈ G∩B_{1/4}: |(z′−z)·e| ≤ κ′|z′−z| and |u(z′)−u(z)| ≤ C|z′−z|^{1+α} (use (9.2) with s slightly larger than |z′−z|, if this number is < ¼). So near 0 the set G lies on the graph {y+γ(y)e} of a function γ with a small Lipschitz constant. The projection π to e^⊥ maps G∩B̄_{1/8} to a compact set D′ ∋ 0. *D′ contains the disc |y| ≤ 1/64.* Otherwise let |p| ≤ 1/64, p ∉ D′, let q = π(z) be a nearest point of D′, z ∈ G∩B̄_{1/8}, and τ = |p−q| ≤ 1/64. Then |q| ≤ 1/32, |z| ≤ 1/25. Take w with (w−z)·e_z = 0, π(w) = p; |w−z| ≤ 1.1τ. By (a) with s = 4τ there is z″ ∈ G with |z″−w| < τ/2. So |z″| < 1/8 and |π(z″)−p| < τ, a contradiction.

(c) *u = 0 on the part of G over |y| ≤ 1/64.* Join two of its points by N points of G over equidistant points of a segment. By (b) the total change of u is ≤ N·C(1.1/N)^{1+α} → 0.

(d) *u > 0 off G in B_{1/128}.* Let x ∈ B_{1/128}∖G, z ∈ G a nearest point, s = |x−z| ≤ |x|. Then z lies over |y| ≤ 1/64 and u(z) = 0. If |(x−z)·e_z| < ¾s, then the projection w of x to {(·−z)·e_z = 0} satisfies |x−w| < ¾s, |w−z| ≤ s, and by (a) (with 2s) dist(w,G) < s/4, so dist(x,G) < s, a contradiction. So by (9.2) u(x) ≥ m_z·¾s−Cκs > 0.

(e) Let Q = B_{1/256}, v = u above the graph, v = −u below it, v = 0 on G. Then v is Lipschitz on B_{1/128}, harmonic off G, and |v| = u. For z ∈ G∩Q (choose e_z·e > 0) and small s

(9.3) |v(x)−m_z(x−z)·e_z| ≤ Cκs^{1+α} on B_s(z).

Indeed, by (9.2) the convex set {x ∈ B_s(z): (x−z)·e_z > κs^{1+α}·2} contains no point of G and contains z+(s/2)e, so it lies above the graph; similarly below; and in the remaining part of B_s(z) both terms are O(κs^{1+α}).
Let ψ ∈ C_c^∞(Q). For small s take points z_i ∈ G∩Q, at most Cs^{1−d} many (they lie on a Lipschitz graph), and functions ξ_i ∈ C_c^∞(B_{4s}(z_i)), |D^kξ_i| ≤ Cs^{−k} (k ≤ 2), such that Σξ_i = 1 in a neighbourhood of G∩supp ψ. Then ∫vΔ(ψ(1−Σξ_i)) = 0, since v is harmonic off G. With the affine functions ℓ_i(x) = m_{z_i}(x−z_i)·e_{z_i}, ∫vΔ(ψξ_i) = ∫(v−ℓ_i)Δ(ψξ_i) = O(s^{1+α}·s^{−2}·s^d). The sum over i is O(s^α) → 0. So ∫vΔψ = 0, v is harmonic in Q. Take κ₀ = 1/256. ∎

## 10. Proof of Theorem X′ and of Theorem X

Let u be stationary and not affine. Then ν ≠ 0 (otherwise u is harmonic and Lipschitz, hence affine) and M = ess sup|∇u| > 0. We may assume M = 1, so Lip(u) = 1.

*|∇u| < ¼ a.e. on G.* Let x ∈ G be a Lebesgue point of ∇u with |∇u(x)| ≥ ¼. Then ⨍_{B_r(x)}|∇u−∇u(x)|² → 0 for r → 0, and Lemma 4.1 gives ν(B_{r/2}(x)) = 0 for small r, a contradiction. Hence sup_{ℝ^d∖G}|∇u| = 1.

**Step 1.** Choose y_j ∉ G with |∇u(y_j)| → 1; let z_j ∈ G be a nearest point of G and ϱ_j = |y_j−z_j| > 0. *Claim: 𝒜(z_j,ϱ_j) → 0, and for every R₀ the slopes of the optimal P for (z_j,Rϱ_j) tend to 1, uniformly for R ∈ [1,R₀].*
It is enough to consider subsequences. Let u_j(x) = (u(z_j+ϱ_jx)−u(z_j))/ϱ_j and y_j′ = (y_j−z_j)/ϱ_j; so 0 ∈ G_j, |y_j′| = 1, G_j∩B(y_j′,1) = ∅. By Lemma 2.1 u_j → u_∞, y_j′ → y_∞, ν_∞(B(y_∞,1)) = 0, |∇u_∞| ≤ 1, |∇u_∞(y_∞)| = lim|∇u_j(y_j′)| = 1. If ν_∞ = 0, then u_∞ is affine with a gradient of length 1, u_j → u_∞ uniformly on B_1, and Corollary 4.2 contradicts 0 ∈ G_j. So ν_∞ ≠ 0, and by (P6) u_∞ = |x·e−b|+c. If b ≠ 0, then u_∞ is affine near 0, and we get the same contradiction. So b = 0, c = 0, and with P = (1,e,0,0): sup_{1≤R≤R₀}R^{−d−2}∫_{B_R}|u_j²−(x·e)²|dx → 0. Lemma 5.2 gives the statement on the slopes, and 𝒜(z_j,ϱ_j) ≤ sup_{1≤R≤R₀}A(z_j,Rϱ_j)+C_AR₀^{−1/2} for all R₀ gives the first one.

**Step 2.** Let ε_* = min(ε₉,ε₁₀) and choose δ₀ ∈ (0,1) with δ₀^{1/2}C_A ≤ ε_*. *Claim: for all large j and all R ≥ ϱ_j: A(z_j,R) ≤ ε_*, and all optimal P for (z_j,R) have slopes ≥ 7/8.*
Suppose that this is false for infinitely many j; consider only these j and let s_j be the infimum of the R ≥ ϱ_j for which it fails. By Step 1 s_j/ϱ_j → ∞. Let u_j(x) = (u(z_j+s_jx)−u(z_j))/s_j, y_j′ = (y_j−z_j)/s_j → 0. For ϱ_j/s_j ≤ R < 1 we have A(0,R) ≤ ε_* and slopes ≥ 7/8 (for u_j). So for large j
𝒜(0,δ₀) ≤ max(sup_{δ₀≤R<1}A(0,R), sup_{R≥1}(δ₀/R)^{1/2}C_A) ≤ ε_*,
and Lemma 9.2 gives harmonic functions v_j on B_{κ₀δ₀} with u_j = |v_j|. As |∇v_j| = |∇u_j| a.e., |∇v_j| ≤ 1; and |∇v_j(y_j′)| = |∇u(y_j)| → 1. For a subsequence u_j → u_∞ as in Lemma 2.1 and v_j → v_∞ in C¹_loc(B_{κ₀δ₀}); so u_∞ = |v_∞| there, v_∞ is harmonic, |∇v_∞| ≤ 1 and |∇v_∞(0)| = 1. Since Δ|∇v_∞|² = 2|D²v_∞|² ≥ 0, the strong maximum principle gives |∇v_∞| ≡ 1 and D²v_∞ = 0. As v_∞(0) = 0, u_∞ = |x·e′| on B_{κ₀δ₀}, |e′| = 1. So ν_∞ ≠ 0, and there are points p ∉ G_∞ with |∇u_∞(p)| = 1, while |∇u_∞| ≤ 1. By (P6) u_∞ = |x·e″−b|+c on ℝ^d, hence u_∞ = |x·e′| on ℝ^d. Therefore, for u_j, A(0,R) → 0 uniformly for R ∈ [1,2], and the slopes of the optimal P for (0,R) tend to 1 uniformly by Lemma 5.2. This contradicts the choice of s_j, which gives numbers R_j ∈ [1,2] with A(0,R_j) > ε_* or an optimal slope < 7/8.

**Step 3.** Fix one j as in the claim. For R ≥ ϱ_j, 𝒜(z_j,R) ≤ ε_* ≤ ε₉ and the optimal slopes are ≥ ¾. By Corollary 9.1, for every s > 0 and R > s, A(z_j,s) ≤ 𝒜(z_j,s) ≤ 2(s/R)^{1/2}ε_*. Let R → ∞: A(z_j,s) = 0 for all s > 0. The infimum is attained by some P_s ∈ 𝒫, by Lemma 5.1 (with t = 0) u = P_s on B_{3s/4}(z_j), and by Lemma 5.2 P_s does not depend on s. So u(x) = m|x·e−b|+c on ℝ^d. This proves **Theorem X′**. By §1.1 it implies **Theorem X** (for μ = 0 take c = 0). ∎

## 11. Order of the constants, checks, points for a reader

**Order of the constants** (all depend on d only): ε₁ (Lemma 4.1), ε₃ (Cor. 4.2), ε₄, ε₅ (Lemmas 5.1, 5.2), ε₆ (Cor. 7.3), ε₈ ≤ min(ε₄,ε₅,ε₆) up to a factor (Step 1 of §8), ε₇ ≤ ε₄ (by contradiction, Lemma 8.1), ε₉ ≤ ε₇ (Cor. 9.1), ε₁₀ (Lemma 9.2), ε_* = min(ε₉,ε₁₀), δ₀ (from ε_* and C_A). In §8 the order of the limits is: first j → ∞ for fixed r₀ and χ₀, then τ → 0; in (8.13) the auxiliary limit ε → 0 is taken for fixed j.

**Checks.** Identity (6.6) was checked exactly (symbolic Gaussian integrals) for u = |v| with a cubic harmonic polynomial v in ℝ³ and two polynomial-times-Gaussian test functions, and by hand for u = |h|+c. For u = |h|+c formula (8.14) is an equality with σ = 0, ω = 2c·𝓗^n.

**The points that decide the validity.**
1. (3.1) and the antisymmetry (8.10): the term without a sign in Weiss' formula, averaged over the centres with respect to ν, is ∬(χ(x)−χ(x₀))u(x₀); its first order part is the first moment P(x₀,s), whose integral over all scales telescopes by (3.2); the contribution of the scale 0 vanishes by the stationarity (1.1). So the error is O(rδ_j), without a logarithm.
2. The sign in ΔΘ = −4g+4|∇_yu|²+2uν: a concentration σ of the tilt energy on Π produces the term +4σ, the values of u on the support produce 2ω, and in ℋ_j the terms with ω cancel (8.14). What is left is −2c_*σ/r₀ ≥ −C.
3. The one-sided bound u ≥ c−C·height on G (Lemma 7.2) is needed only for the a priori bounds (8.5).
4. The squares: the L¹-norm of Θ_P gives strong compactness in L¹, so no Hölder estimate up to Π and no analysis of bubbles is needed.

**What was not used:** quadratic estimates of singular integral operators, rectifiability theorems, the improvement of flatness of the paper for AD-regular measures (its analogue here is §8), and exponents s ≠ d−1.
