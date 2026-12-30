Curated by Paata Ivanisvili

# N017-CS2, blind reconstruction (level 1)

Input: `blind_inputs/n017_CS2_blind_statements.md` (md5 4de908ab38255db1ec5536e18fd6b533). S1 and S2 were answered without opening the key lemma. No other file on the subject was opened.

## 0. Verdict table

| statement | verdict | level | what is proved |
|---|---|---|---|
| S1 (quadratic certificates for u = v = \|x\|^{−a}, n−2 < a < n) | **REFUTED** | 1 | for no C < ∞ is there such an N, for every n ≥ 2, M ≥ 1, T₂,…,T_M, V as in the statement |
| S2 (general certificates for one Riesz transform) | **REFUTED** | 1 | if such u, Φ exist, then v = 0 a.e. |
| L1 (key lemma, opened after S1, S2 were answered) | **PROVED** | – | Section 4; not used for S1, S2 |

## 1. Wave packets

T₀ := Id, m₀ := 1, m := (m₀,…,m_M)ᵀ, homogeneous of degree 0 and C^∞ in the open cone Γ over V. 𝓑 := {φ ∈ 𝒮(ℝⁿ;ℂ): φ̂ ∈ C_c^∞(ℝⁿ)}. For φ ∈ 𝓑, ω ∈ V and large λ the function f = φe^{iλω·x} has f̂ ∈ C_c^∞(Γ), and T_jf = e^{iλω·x}φ_j^λ, where φ_j^λ has the Fourier transform m_j(ω+ζ/λ)φ̂(ζ). Taylor's formula gives, with an error O(λ^{−3}) in the topology of 𝒮,

(1.1) φ_j^λ = m_j(ω)φ−(i/λ)Σ_l∂_lm_j(ω)∂_lφ−(1/2λ²)Σ_{l,k}∂_l∂_km_j(ω)∂_l∂_kφ+O(λ^{−3}).

(∂_lm_j are the derivatives of the homogeneous function in ℝⁿ.) Products φψ̄, φ, ψ ∈ 𝓑, span a dense subspace of 𝒮: take ψ_ε(x) = ψ(εx), ψ(0) = 1, then φψ̄_ε → φ in 𝒮, and 𝓑 is dense in 𝒮. The same is true with real-valued φ, ψ for the real Schwartz functions.

Let N be real symmetric, ∫|N|(1+|x|)^{−L}dx < ∞, ∫⟨NF,F⟩dx = 0 for all f ∈ 𝒮_V. By polarization and complex linearity ∫Σ_{jk}N_{jk}T_jf T_kg dx = 0 for all complex f, g with Fourier transforms in C_c^∞(Γ∪(−Γ)). Take f = φe^{iλω·x} and g = the complex conjugate of ψe^{iλω·x}; T_kg is the conjugate of T_k(ψe^{iλω·x}), because m_k(−ξ) is the conjugate of m_k(ξ). So ∫Σ_{jk}N_{jk}φ_j^λ·conj(ψ_k^λ)dx = 0 for all large λ. By (1.1) the coefficients of λ⁰ and λ^{−2} vanish:

(1.2) ∫(mᵀNm̄)φψ̄dx = 0,
(1.3) ∫[Σ_{l,k}(∂_lmᵀN∂_km̄)∂_lφ∂_kψ̄−½Σ_{l,k}((∂_l∂_kmᵀNm̄)∂_l∂_kφ·ψ̄+(mᵀN∂_l∂_km̄)φ∂_l∂_kψ̄)]dx = 0 (all m at the point ω).

## 2. S1 is false

Suppose that C and N exist. Put D := diag(Cu,−v,0,…,0), P := D+N ≥ 0.

**Step 1.** By (1.2), m(ω)ᵀN(x)m̄(ω) = 0 for a.e. x; first for ω in a countable dense set, then by continuity for a.e. x and all ω ∈ V, hence for all ω ∈ Γ.

**Step 2 (pointwise bound).** Let W ⊂ ℝ^{M+1} be the real span of all Re m(ω), Im m(ω), ω ∈ V. By Step 1, for a.e. x and all ω ∈ V
P(Re m,Re m)+P(Im m,Im m) = mᵀPm̄ = Cu−v|m₁(ω)|² ≤ Cu.
Choose a basis b_r of W among these vectors. Then P(b_r,b_r) ≤ Cu, and |P(b_r,b_s)| ≤ Cu because P ≥ 0. So |zᵀN(x)z̄′| ≤ C₁(u+v)|z||z′| for z, z′ ∈ W+iW. The derivatives ∂_lm(ω), ∂_l∂_km(ω) belong to W+iW (limits of difference quotients). So all coefficients in (1.3) are bounded by C(ω)(u+v).

**Step 3.** Let σ_{lk}(x) := Re(∂_lm(ω)ᵀN(x)∂_km̄(ω)), a symmetric matrix. Then

(2.1) Σ_{l,k}∂_l∂_kσ_{lk} = 0 in 𝒮′(ℝⁿ).

*Proof.* Differentiate mᵀNm̄ = 0 (Step 1) twice with respect to ω: with q_{lk} := mᵀN∂_l∂_km̄ we get 2Re q_{lk}+2σ_{lk} = 0 (N is real and symmetric). Let φ = ψ ∈ 𝓑 be real-valued. The real part of (1.3) is 0 = ∫Σ[σ_{lk}∂_lφ∂_kφ−Re q_{lk}·φ∂_l∂_kφ]dx = ∫Σσ_{lk}(∂_lφ∂_kφ+φ∂_l∂_kφ)dx = ½∫Σσ_{lk}∂_l∂_k(φ²)dx. Polarize and use the density of the products. ∎

**Step 4 (lower bound).** For c ∈ ℝⁿ put z := Σc_l∂_lm(ω); its first component is 0 since m₀ = 1. So Σc_lc_kσ_{lk} = zᵀNz̄ = zᵀPz̄−zᵀDz̄ ≥ v|Σc_l∂_lm₁(ω)|².

**Step 5 (contradiction).** Choose ω ∈ V where the tangential gradient of m₁ is ≠ 0: ∇m₁(ω) = −ig, g := ∇(ξ₁/|ξ|)(ω) real, g ⊥ ω, g ≠ 0. Put τ := g/|g| and write x = pω+qτ+x″, x″ ∈ {ω,τ}^⊥ ≅ ℝ^{n−2} (no x″ if n = 2). By Euler's identity Σω_l∂_lm(ω) = 0, so σω = 0. Let s := Στ_lτ_kσ_{lk}. By Steps 2, 4 and u = v = |x|^{−a}

(2.2) |g|²|x|^{−a} ≤ s(x) ≤ C|x|^{−a}, |σ_{lk}(x)| ≤ C|x|^{−a}.

Since n−2 < a < n, the function s̃(p,q) := ∫s dx″ is finite for (p,q) ≠ 0, locally integrable in ℝ², and

(2.3) c(p²+q²)^{−(a−n+2)/2} ≤ s̃(p,q) ≤ C(p²+q²)^{−(a−n+2)/2}, c > 0, a−n+2 > 0.

Test (2.1) with η₁(p)η₂(q)η₃(x″/R), η_i ∈ C_c^∞, η₃ = 1 near 0. As σω = 0, no derivative of η₁ occurs:
∫sη₁η₂″η₃(x″/R)dx = −(2/R)∫Σ_kσ_{τk}η₁η₂′(∂_kη₃)(x″/R)dx−R^{−2}∫Σ_{k,k′}σ_{kk′}η₁η₂(∂_k∂_{k′}η₃)(x″/R)dx
(k, k′ = directions of x″, σ_{τk} := Σ_lτ_lσ_{lk}). |x|^{−a} is integrable over supp(η₁η₂)×ℝ^{n−2}, so for R → ∞ the right side tends to 0 and we get ∫∫s̃η₁η₂″dp dq = 0, i.e. ∂_q²s̃ = 0 in 𝒟′(ℝ²) (for n = 2 this is (2.1) itself). Hence for a.e. p the function q ↦ s̃(p,q) is affine. By (2.3) it tends to 0 for |q| → ∞, so it is 0; this contradicts the lower bound in (2.3). **S1 is refuted.** ∎

(The operator R₁ itself is bounded in L²(|x|^{−a}), |a| < n; so the inequality holds but it has no certificate of this form.)

## 3. S2 is false

Let n ≥ 2, T = R₁, m₁ = −iξ₁/|ξ|, and let u < ∞, v ≥ 0, Φ be as in S2. 𝒮₀ := real Schwartz functions with f̂ ∈ C_c^∞(ℝⁿ∖{0}). We show v = 0 a.e.

**Step 1.** *Let f₀ ∈ 𝒮₀, φ ∈ 𝓑, ω ∈ S^{n−1}, κ := ω₁. Then*

(3.1) ∫(1/2π)∫₀^{2π}Φ(x, f₀(x)+|φ(x)|cos θ, Tf₀(x)+κ|φ(x)|sin θ)dθ dx = 0.

*Proof.* f_λ := f₀+Re(φe^{iλω·x}) ∈ 𝒮₀ for large λ, and Tf_λ = Tf₀+Re(e^{iλω·x}φ^λ), φ^λ → m₁(ω)φ = −iκφ in 𝒮 (as in (1.1)). Put z(x,θ) := (f₀+Re(φe^{iθ}), Tf₀+κRe(−iφe^{iθ})). Then (f_λ,Tf_λ)(x) = z(x,λω·x)+e_λ(x), and for every K: |z|+|e_λ| ≤ C_K(1+|x|)^{−K}, sup_x|e_λ(x)| → 0. By the growth condition Φ(x,z+e_λ) and Φ(x,z) are dominated by C c(x)(1+|x|)^{−K/2} (K large), which is integrable, and Φ(x,·) is uniformly continuous on compact sets for a.e. x. So 0 = ∫Φ(x,f_λ,Tf_λ)dx = ∫G(x,λω·x)dx+o(1), G(x,θ) := Φ(x,z(x,θ)). For measurable G, continuous and 2π-periodic in θ, with ∫sup_θ|G(x,θ)|dx < ∞ one has ∫G(x,λω·x)dx → ∫(1/2π)∫₀^{2π}G(x,θ)dθ dx: for G = g(x)e^{ijθ} this is the Riemann–Lebesgue lemma, and finite sums of such functions are dense (Fejér means in θ, dominated convergence). If φ = |φ|e^{iα}, then Re(φe^{iθ}) = |φ|cos(θ+α), Re(−iφe^{iθ}) = |φ|sin(θ+α); shift θ. ∎

**Step 2.** (3.1) *holds with any bounded measurable r ≥ 0 with bounded support in place of |φ|.* For φ ∈ C_c^∞ approximate by elements of 𝓑 in 𝒮; then for φ ∈ C_c uniformly with a common compact support; then approximate r a.e. by r_ν ∈ C_c, 0 ≤ r_ν ≤ sup r, with a common compact support. Each time dominated convergence applies. Now take r = r₀1_E (E bounded, r₀ ≥ 0) and subtract the identity with r = 0:
∫_E[(1/2π)∫₀^{2π}Φ(x,f₀(x)+r₀cos θ,Tf₀(x)+κr₀sin θ)dθ−Φ(x,f₀(x),Tf₀(x))]dx = 0 for all E.
So the bracket is 0 for a.e. x. Use this for κ = 1 (ω = e₁) and κ = 0 (ω ⊥ e₁; here n ≥ 2 is used), for all rational r₀, and for f₀ in a countable set 𝒞 ⊂ 𝒮₀:

(3.2) for a.e. x, κ ∈ {0,1}, r₀ ∈ ℚ₊ and z₀ = (f₀(x),Tf₀(x)), f₀ ∈ 𝒞: Φ(x,z₀) = (1/2π)∫₀^{2π}Φ(x,z₀+(r₀cos θ,κr₀sin θ))dθ.

**Step 3.** *𝒞 can be chosen such that {(f₀(x),Tf₀(x)): f₀ ∈ 𝒞} is dense in ℝ² for every x.* The functionals f ↦ f(0) = (2π)^{−n}∫f̂dξ and f ↦ Tf(0) = (2π)^{−n}∫m₁f̂dξ on 𝒮₀ are real and linearly independent (m₁ is not constant: use f̂ real and even, resp. imaginary and odd, near a point with ξ₁ ≠ 0 and its negative). So there are f¹, f² ∈ 𝒮₀ for which (f^i(0),Tf^i(0)), i = 1, 2, is a basis of ℝ², and by continuity (f^i(x),Tf^i(x)), i = 1, 2, is a basis for |x| < δ. Let 𝒞 consist of all q₁f¹(·−y)+q₂f²(·−y), q_i ∈ ℚ, y ∈ a countable dense subset of ℝⁿ (T commutes with translations). ∎

By continuity of Φ(x,·), (3.2) holds for a.e. x for *all* z₀ ∈ ℝ², all r₀ ≥ 0, κ ∈ {0,1}.

**Step 4.** Fix such an x. κ = 1: the continuous function Φ(x,·) has the mean value property for all circles, so it is harmonic in ℝ², in particular C^∞. κ = 0: Φ(x,s,t) = (1/2π)∫₀^{2π}Φ(x,s+r cos θ,t)dθ for all s, t, r; the right side is Φ+(r²/4)∂_s²Φ+O(r⁴), so ∂_s²Φ(x,·) = 0. By harmonicity ∂_t²Φ(x,·) = 0. Hence Φ(x,s,t) = α₀+α₁s+α₂t+α₃st with coefficients depending on x, and α₀ = Φ(x,0,0) = 0 by the growth condition.
The inequality of S2 at s = 0 (u(x) < ∞) is −v(x)|t|^p+α₂(x)t ≥ 0 for all t ∈ ℝ. Adding it for t and −t we get −2v(x)|t|^p ≥ 0, so v(x) = 0.

So v = 0 a.e. whenever such u and Φ exist; for v ≢ 0 they do not exist. **S2 is refuted**, for every p ∈ (1,∞) and every v ≢ 0. ∎

**Remark.** For n = 1 only κ = ±1 occurs in Step 1, and Step 4 gives only that Φ(x,·) is harmonic; this agrees with the classical proofs for the conjugate function by means of harmonic (superharmonic) functions. The extra direction κ = 0 in dimension n ≥ 2 destroys these certificates.

## 4. The key lemma L1 (opened after Sections 0–3 were saved, 11:55 Pacific time)

**L1.** Let n = 2, ω(φ) = (cos φ, sin φ) ∈ V for φ ∈ I (an open interval), and let N satisfy only ∫⟨NF,F⟩dx = 0 for f ∈ 𝒮_V. Then s_φ(x) := Σ_{j,k}N_{jk}(x)m_j′(φ)conj(m_k′(φ)) is a polynomial in x for every φ ∈ I. **PROVED.**

*Proof.* Put τ(φ) := ω′(φ). For the homogeneous extension, ∂_lm(ω(φ)) = τ_l(φ)m′(φ), so σ_{lk} = τ_lτ_ks_φ (s_φ is real, since N is real and symmetric). The proof of (2.1) used only (1.2), (1.3), not the positivity. So

(4.1) ∂_{τ(φ)}²s_φ = 0 in 𝒮′(ℝ²), φ ∈ I.

The s_φ span a space of dimension ≤ (M+1)² (they are linear combinations of the N_{jk}). Let s_{φ₁}, …, s_{φ_K} be a basis of it, φ_r ∈ I, and let φ ∈ I be different from all φ_r. Since V∩(−V) = ∅, τ(φ_r) is not parallel to τ(φ), i.e. a_r := τ(φ_r)·ω(φ) ≠ 0. In the coordinates x = pω(φ)+qτ(φ), (4.1) says s_φ = α(p)+β(p)q with distributions α, β. s_φ is a linear combination of the s_{φ_r}, so by (4.1) for the φ_r the operator ∏_{r=1}^K(a_r∂_p+b_r∂_q)², b_r := τ(φ_r)·τ(φ), kills s_φ. The coefficient of q in the result is (∏a_r²)β^{(2K)}(p) = 0; so β is a polynomial. The rest is (∏a_r²)α^{(2K)}(p)+c·β^{(2K−1)}(p) = 0 with a constant c; so α is a polynomial. Hence s_φ is a polynomial of degree ≤ 2K+1 for all φ ∈ I∖{φ₁,…,φ_K}. For φ → φ_r the functions s_φ converge to s_{φ_r} in the finite-dimensional span (the coefficients m_j′conj(m_k′) are continuous), and in it the polynomials of degree ≤ 2K+1 form a closed subspace. So s_{φ_r} is a polynomial too. ∎

(L1 was not needed in Section 2: there the decay of the weights and Step 2 give the contradiction directly, and in all dimensions n ≥ 2.)
