Curated by Paata Ivanisvili

# N213, Line P: blind reconstruction of S1-S5

Started: 2026-12-30 08:56 PST. Input: blind_inputs/n213_P_blind_statements.md (md5 d0fef2d991c13abdf0b5dd43e00624b3, checked).
Read before the work: briefs/OWN_VM_RULES.md, briefs/CHECK_BRIEF.md and the statements file. Nothing else on this subject was opened.
Order of work: S5, S4, S3, S1, S2, then the extra question.

## Verdict table (final)

| statement | verdict | level | where |
|---|---|---|---|
| S5 | PROVED (as stated) | 1 | section 1 |
| S4 | PROVED (as stated) | 1 | section 2 |
| S3 | PROVED (as stated) | 1 | section 3 |
| S1 | PROVED (as stated) | 1 | section 4 |
| S2 | PROVED (as stated) | 1 | section 5 |
| extra question: M_f convex for all real f? | NO for every 0 < α < 1, i.e. every p in (2,∞) (counterexample of others, checked and proved here) | - | section 6.4 |


---
## 1. S5 (PROVED, level 1)

Conventions. E and ⟨g,h⟩ = E gh refer to π; t^0 = 1 for all t ≥ 0 (only relevant for α = 0). On a finite X, P_σ = e^{−σN} is defined for all real σ; for σ ≥ 0 it is positivity preserving. The sup in M_f is over a compact set of a continuous function, so it is attained. It is > 0: for u = 1 the sup over v is ‖P_σf‖_2 > 0.

**1.1 Reduction.** 0 < α < 1, 2/p = 1−α, r = |f|^{p/2} > 0, so f = s r^{1−α}. Let μ = r²π (a probability measure), and
 L_1h = N(rh)/r, L_2h = N(srh)/(sr); both are symmetric in L²(μ), because ⟨L_1h,g⟩_μ = E N(rh)·rg.
Put A = L_1 1 = Nr/r, B = L_2 1 = sN(sr)/r, so 𝓔 = αA + B. Write P_σu = r e^ξ, P_σv = s r e^η with real functions ξ, η (this covers all pairs (P_σu,P_σv) close to (r,sr)). Then E f(P_σu)^αP_σv = ∫e^{αξ+η}dμ, E u² = ⟨e^ξ,e^{2σL_1}e^ξ⟩_μ, E v² = ⟨e^η,e^{2σL_2}e^η⟩_μ. By homogeneity the logarithm of the quotient is
 Ψ(σ,ξ,η) = log∫e^{αξ+η}dμ − (α/2) log⟨e^ξ,e^{2σL_1}e^ξ⟩_μ − (1/2) log⟨e^η,e^{2σL_2}e^η⟩_μ,
real analytic near (0,0,0) and invariant under ξ → ξ+c, η → η+c'. So restrict it to H_0 = {∫ξdμ = ∫ηdμ = 0}.

**1.2 The point σ = 0.** For u ≥ 0, ‖u‖_2 = ‖v‖_2 = 1, Cauchy-Schwarz and Hölder (exponents 1/(1−α), 1/α) give
 E f u^αv ≤ (E f²u^{2α})^{1/2} ≤ (E|f|^{2/(1−α)})^{(1−α)/2}(E u²)^{α/2} = (E|f|^p)^{1/p} = 1.
Equality forces u² = |f|^p, i.e. u = r, and v = f u^α/‖·‖ = sr. So M_f(0) = 0 and (r,sr) is the ONLY maximizer. The second order part of Ψ(0,·) at 0 is
 q(ξ,η) = ½Var(αξ+η) − αVar ξ − Var η (variances w.r.t. μ),
with matrix −[[α−α²/2, −α/2],[−α/2, 1/2]] applied to (ξ,η); its determinant is α(1−α)/2 > 0 and the trace is negative, so q is negative definite on H_0.

**1.3 Smoothness.** By 1.2 there are σ_1 > 0 and a convex neighbourhood U of 0 in H_0 such that for |σ| ≤ σ_1 the function Ψ(σ,·) is strictly concave on U and (implicit function theorem) has a critical point w_σ = (ξ_σ,η_σ) ∈ U, real analytic in σ, w_0 = 0. Let m(σ) = Ψ(σ,w_σ) = max_UΨ(σ,·), real analytic.
Claim: M_f = m on some [0,σ_f). (≥) u = P_{−σ}(re^{ξ_σ}) → r > 0, so u > 0 for small σ and the pair (u, P_{−σ}(sre^{η_σ})), normalized, is admissible. (≤) If σ_k ↓ 0 and (u_k,v_k) are maximizers for σ_k, every limit point is a maximizer for σ = 0, hence (u_k,v_k) → (r,sr) by uniqueness. So P_{σ_k}u_k → r, P_{σ_k}v_k → sr, and log(P_{σ_k}u_k/r), log(sP_{σ_k}v_k/r), after subtraction of their μ-means, are in U for large k. So M_f(σ_k) ≤ m(σ_k). Hence M_f = m near 0+, and M_f is smooth on [0,σ_f) with one-sided derivatives at 0 equal to those of m.

**1.4 First and second derivative.** At w = 0: ∂_σΨ = −α⟨1,L_11⟩_μ − ⟨1,L_21⟩_μ = −∫𝓔dμ. Since ∂_wΨ(σ,w_σ) = 0, m'(0) = −∫𝓔dμ = −E r²𝓔.
Next, ∂²_σΨ(0,0) = −2αVar A − 2Var B (for L symmetric, (log⟨1,e^{2σL}1⟩)''(0) = 4(⟨L1,L1⟩−⟨1,L1⟩²)), and the mixed derivative in the direction (ξ,η) is −2αCov(ξ,A) − 2Cov(η,B). Put w_σ = σ(ξ̇,η̇)+O(σ²), K = αξ̇+η̇. The equation ∂_wΨ(σ,w_σ) = 0 in first order reads (modulo constants)
 ξ̇ = K/2 − A, η̇ = K/2 − B, so K = (1+α)K/2 − 𝓔, K = −2𝓔/(1−α).
Therefore m''(0) = ∂²_σΨ − 2αCov(ξ̇,A) − 2Cov(η̇,B) = −2αVar A − 2Var B − Cov(K,𝓔) + 2αVar A + 2Var B = (2/(1−α))Var_μ(𝓔),
which is (2/(1−α))(E r²𝓔² − (E r²𝓔)²).

**1.5 Third derivative if 𝓔 is constant.** Then K is constant, so ξ̇ = −A, η̇ = −B modulo constants. Compare w_σ with the test point w⁰_σ belonging to u = r, v = sr, i.e. ξ⁰_σ = log(P_σr/r) = −σA+O(σ²), η⁰_σ = log(P_σ(sr)/(sr)) = −σB+O(σ²). So w_σ − w⁰_σ = O(σ²) modulo constants, and since ∂_wΨ(σ,w_σ) = 0,
 m(σ) = Ψ(σ,w⁰_σ) + O(|w_σ−w⁰_σ|²) = log G(σ) + O(σ⁴), G(σ) = E f(P_σr)^αP_σ(sr) = ∫ exp(α log(P_σr/r) + log(P_σ(sr)/(sr))) dμ.
Put A_k = L_1^k1, B_k = L_2^k1, κ_2(A) = A_2−A², κ_3(A) = A_3−3AA_2+2A³, similarly for B. Then log(P_σr/r) = −σA + (σ²/2)κ_2(A) − (σ³/6)κ_3(A) + O(σ⁴). As 𝓔 = αA+B is constant,
 log G(σ) = −σ𝓔 + (σ²/2)∫(ακ_2(A)+κ_2(B))dμ − (σ³/6)∫(ακ_3(A)+κ_3(B))dμ + O(σ⁴).
By symmetry of L_1: ∫A_2dμ = ∫A²dμ (the σ² term is 0, as it must be by 1.4), ∫A_3dμ = ∫AA_2dμ = ⟨L_1A,A⟩_μ, ∫A³dμ = ⟨L_11,A²⟩_μ. Hence
 −∫κ_3(A)dμ = 2(⟨L_1A,A⟩_μ − ⟨L_11,A²⟩_μ) = 2E rA(N(rA) − A·Nr) = 2Σπ(x)J(x,y)r(x)A(x)[r(x)A(x)−r(y)A(y)−A(x)(r(x)−r(y))]
 = 2Σπ(x)J(x,y)r(x)r(y)A(x)(A(x)−A(y)) = Σ_{x,y}π(x)J(x,y)r(x)r(y)(A(x)−A(y))².
The same computation with sr instead of r gives −∫κ_3(B)dμ = Σπ(x)J(x,y)s(x)s(y)r(x)r(y)(B(x)−B(y))², and B(x)−B(y) = −α(A(x)−A(y)). So
 M_f'''(0) = −∫(ακ_3(A)+κ_3(B))dμ = αΣ_{x,y}π(x)J(x,y)r(x)r(y)(1+αs(x)s(y))(A(x)−A(y))².

**1.6 α = 0.** Then p = 2, sr = f, M_f(σ) = log‖P_σf‖_2 = ½log E f e^{−2σN}f is real analytic on [0,∞), M_f'(0) = −E fNf, M_f''(0) = 2(E(Nf)²−(E fNf)²); this is the claim because r²𝓔 = fNf, r²𝓔² = (Nf)². If 𝓔 is constant, Nf = 𝓔f, M_f = −𝓔σ and M_f''' = 0. ∎
Numerical check of 1.4, 1.5: n213_P_blind_code/check_s5.py (random 4-point chains, signed f; agreement to 10 digits).

---
## 2. S4 (PROVED, level 1)

f ≥ 0, f ≠ 0, 0 ≤ α ≤ 1. Since |P_σv| ≤ P_σ|v|, we may take v ≥ 0 in the sup. Idea: M_f is a minimum over auxiliary weights of a function that is JOINTLY convex in σ and in the logarithms of the weights.

**2.1 Key lemma.** D(σ,ω) := 2 log‖P_σe^ω‖_2 = log E e^ωP_{2σ}e^ω is jointly convex on [0,∞)×ℝ^X.
Proof. Let σ = (σ_0+σ_1)/2, w_i = e^{ω_i}, w = (w_0w_1)^{1/2}. The kernel of P_{σ_i} is ≥ 0, so Cauchy-Schwarz gives P_{σ_i}w ≤ (P_{σ_i}w_0)^{1/2}(P_{σ_i}w_1)^{1/2}. Therefore
 E wP_{2σ}w = E(P_{σ_0}w)(P_{σ_1}w) ≤ E (P_{σ_0}w_0·P_{σ_1}w_1)^{1/2}(P_{σ_0}w_1·P_{σ_1}w_0)^{1/2}
 ≤ (E P_{σ_0}w_0·P_{σ_1}w_1)^{1/2}(E P_{σ_0}w_1·P_{σ_1}w_0)^{1/2} = E P_{σ_0}w_0·P_{σ_1}w_1 ≤ ‖P_{σ_0}w_0‖_2‖P_{σ_1}w_1‖_2,
because both expectations are equal to E w_0P_{σ_0+σ_1}w_1. So D is midpoint convex, and it is continuous. ∎

**2.2 Weighted norms.** For W > 0 on X let λ_σ(W) = max{E W(P_σg)² : E g² = 1} = ‖W^{1/2}P_σ‖²_{2→2} = ‖P_σW^{1/2}‖²_{2→2} = max{‖P_σ(W^{1/2}h)‖_2² : E h² = 1}. In the last maximum h may be replaced by |h|, and strictly positive h are dense. So
 log λ_σ(e^ω) = sup{D(σ, ω/2 + log h) : h > 0, E h² = 1},
a supremum of jointly convex functions of (σ,ω). So (σ,ω) ↦ log λ_σ(e^ω) is jointly convex.

**2.3 Upper bound.** Let 0 < α < 1, f > 0. For W_1, W_2 > 0 and admissible u, v put a = P_σu, b = P_σv. By Cauchy-Schwarz and by Hölder with exponents 1/α, 1/(1−α),
 E f a^αb ≤ (E W_2b²)^{1/2}(E (W_1a²)^α·f²W_2^{−1}W_1^{−α})^{1/2}
 ≤ λ_σ(W_2)^{1/2} λ_σ(W_1)^{α/2} (E (f²W_2^{−1}W_1^{−α})^{1/(1−α)})^{(1−α)/2}.
With W_i = e^{ω_i} this says M_f(σ) ≤ H(σ,ω_1,ω_2), where
 H = ½ log λ_σ(e^{ω_2}) + (α/2) log λ_σ(e^{ω_1}) + ((1−α)/2) log E exp((2 log f − ω_2 − αω_1)/(1−α)).
The last term is a log-sum-exp of affine functions. So H is jointly convex on [0,∞)×ℝ^X×ℝ^X.

**2.4 The bound is attained.** Assume in addition σ > 0 and J(x,y) > 0 for all x ≠ y; then P_σ has a strictly positive kernel. Let (u,v), v ≥ 0, be a maximizer, Λ = e^{M_f(σ)} > 0, a = P_σu > 0, b = P_σv > 0.
(i) For fixed u, v maximizes a linear functional on the unit sphere: P_σ(f a^α) = Λv; so v > 0.
(ii) For h ≥ 0 and t ↓ 0: E f(P_σ(u+th))^αb ≤ Λ‖u+th‖_2^α. Derivative at t = 0: E h·P_σ(f a^{α−1}b) ≤ Λ E uh for all h ≥ 0. So Λu ≥ P_σ(f a^{α−1}b) > 0 and u > 0. Now all real h and both signs of t are allowed and P_σ(f a^{α−1}b) = Λu.
Put W_1 = f a^{α−2}b, W_2 = f a^αb^{−1}. Then P_σW_1P_σu = Λu and P_σW_2P_σv = Λv. The operators P_σW_iP_σ are self-adjoint in L²(π) with positive kernels, and a positive eigenvector belongs to the largest eigenvalue (if g is an eigenvector for the largest eigenvalue, so is |g|, and ⟨|g|,u⟩ > 0 excludes different eigenvalues). The largest eigenvalue is λ_σ(W_i). So λ_σ(W_1) = λ_σ(W_2) = Λ. Moreover
 f²W_2^{−1}W_1^{−α} = f²·f^{−1}a^{−α}b·f^{−α}a^{2α−α²}b^{−α} = (f a^αb)^{1−α},
so the last factor in 2.3 is (E f a^αb)^{(1−α)/2} = Λ^{(1−α)/2}. The right side of 2.3 is Λ^{1/2+α/2+(1−α)/2} = Λ. Hence for σ > 0
 M_f(σ) = min{H(σ,ω_1,ω_2) : ω_1,ω_2 ∈ ℝ^X}.

**2.5 Conclusion.** A finite partial infimum of a jointly convex function is convex: given σ_0,σ_1 > 0 take minimizers for σ_0 and σ_1 and use their convex combination at (1−t)σ_0+tσ_1. So M_f is convex on (0,∞), and on [0,∞) since M_f is continuous there (sup of a jointly continuous function over a compact set).
Remaining cases. α = 1, f > 0: E f(P_σu)(P_σv) ≤ λ_σ(f) with equality for u = v = positive top eigenvector of P_σfP_σ; so M_f(σ) = log λ_σ(f), convex by 2.2 with ω = log f fixed. α = 0: M_f = log‖P_σf‖_2 = ½ log E f e^{−2σN}f is convex (for every real f).
General f ≥ 0, f ≠ 0, and general J: replace f by f+ε and N by N+ε(1−E), i.e. J(x,y) by J(x,y)+επ(y), which is again a symmetric Markov generator, with J > 0. As ε → 0, E(f+ε)(P^ε_σu)^αP^ε_σv → E f(P_σu)^αP_σv uniformly in the admissible (u,v), so M^ε(σ) → M_f(σ) (finite) for each σ ≥ 0. Pointwise limits of convex functions are convex. ∎
Remark. Positivity of f is used in 2.3 only through the logarithm of f and in 2.4 through W_i > 0 (Perron-Frobenius); for signed f the weights W_i change sign and the argument breaks.

---
## 3. S3 (PROVED, level 1)

X = {−1,1}^n, f ≠ 0 real, f ⊥ W_S for |S| < d (d ≥ 1; for d = 0 both inequalities are trivial), p > 2, α = 1−2/p ∈ (0,1), R = |f|^{p/2}sgn f, ρ = |R|. Both conclusions are homogeneous of degree p in f and M_{cf} = M_f + log c, so let E|f|^p = E R² = 1. Zeros of f are allowed. We use 1+αp/2 = p/2, hence |f|ρ^α = ρ, fρ^α = R.

**3.1 M_f(0) = 0.** By 1.2 (first line, valid for every real f) M_f(0) ≤ log‖f‖_p = 0, and u = ρ, v = R give E fρ^αR = E R² = 1.

**3.2 Decay: M_f(σ) ≤ C − dσ for σ ≥ σ_0, with C, σ_0 depending on f and n.** Let u ≥ 0, ‖u‖_2 = ‖v‖_2 = 1, m = E u. Then m ≥ 2^{−n}max u ≥ 2^{−n}, m ≤ 1, and |û(S)|, |v̂(S)| ≤ 1. With t = e^{−σ}, P_σu = m + h_t, h_t = Σ_{S≠∅}t^{|S|}û(S)W_S. Let t_0 = 2^{−2n−1}. For 0 < t ≤ t_0, Σ_{S≠∅}t^{|S|}|û(S)| ≤ 2^nt_0 = 2^{−n−1} ≤ m/2, so the binomial series
 (P_σu)^αP_σv = Σ_{k≥0} C(α,k) m^{α−k} Σ_{S_1,…,S_k≠∅} Σ_S t^{|S_1|+…+|S_k|+|S|} û(S_1)…û(S_k)v̂(S) W_{S_1Δ…ΔS_kΔS}
converges absolutely. Multiply by f and take E: a term with |S_1|+…+|S_k|+|S| < d has |S_1Δ…ΔS_kΔS| < d and gives 0. In the other terms t^{|S_1|+…+|S|} ≤ (t/t_0)^d t_0^{|S_1|+…+|S|}. As |C(α,k)| ≤ 1 and |E fW| ≤ ‖f‖_1,
 E f(P_σu)^αP_σv ≤ (t/t_0)^d‖f‖_1 m^α Σ_k 2^{−k} Σ_S|v̂(S)| ≤ 2^{n+1}‖f‖_1(e^{−σ}/t_0)^d,
uniformly in (u,v). This is 3.2.

**3.3 Convexity.** For 0 < σ < σ', M_f(σ) ≤ (1−σ/σ')M_f(0) + (σ/σ')M_f(σ') ≤ (σ/σ')(C − dσ'). Let σ' → ∞: M_f(σ) ≤ −dσ for all σ ≥ 0.

**3.4 Test functions.** G(σ) := E f(P_σρ)^αP_σR ≤ e^{M_f(σ)} ≤ e^{−dσ}, G(0) = 1. Only points with f ≠ 0 contribute, there ρ > 0, so G is differentiable at 0 and
 −d ≥ G'(0) = −αE 1_{f≠0}fρ^{α−1}R·Nρ − E fρ^αNR = −αE ρNρ − E RNR
(on {f ≠ 0}: fρ^{α−1}R = |f|ρ^α = ρ). So E RNR + αE|R|N|R| ≥ d = dE R². First claim.

**3.5 Pointwise inequality.** For real a, b put R(a) = |a|^{p/2}sgn a. Then
 (R(a)−R(b))² + α(|R(a)|−|R(b)|)² ≤ (p/2)(|a|^{p−2}a−|b|^{p−2}b)(a−b). (3.1)
Same sign, a > b ≥ 0: (a^{p/2}−b^{p/2})² = ((p/2)∫_b^a s^{p/2−1}ds)² ≤ (p²/4)(a−b)∫_b^a s^{p−2}ds = (p²/(4(p−1)))(a−b)(a^{p−1}−b^{p−1}), and (1+α)p²/(4(p−1)) = p/2.
Opposite signs, values a > 0 and −b < 0: the left side is (1+α)(a^p+b^p) + 2(1−α)(ab)^{p/2} = (2−2/p)(a^p+b^p) + (4/p)(ab)^{p/2}. The right side is (p/2)(a^p+b^p+a^{p−1}b+ab^{p−1}) ≥ (p/2)(a^p+b^p) + p(ab)^{p/2}. Now p/2 ≥ 2−2/p because (p−2)² ≥ 0, and p ≥ 4/p. So (3.1) holds.
Since E gNh = ½Σπ(x)J(x,y)(g(x)−g(y))(h(x)−h(y)), summation of (3.1) with a = f(x), b = f(y) gives
 E RNR + αE|R|N|R| ≤ (p/2)E|f|^{p−2}fNf.
With 3.4: E|f|^{p−2}fNf ≥ (2d/p)E|f|^p. ∎
Remark. Convexity was used only for the bound M_f(σ) ≤ M_f(0) − dσ. By S4 it holds for f ≥ 0, but f ≥ 0 is never orthogonal to 1, so S3 needs real f with sign changes.

---
## 4. S1 (PROVED, level 1)

Notation. K = ‖∇R‖_2² > 0, dP_σ(τ) = σdτ/(π(σ²+τ²)), 𝒜(σ) = ∫S_τdP_σ(τ), γ = standard Gaussian measure on ℝ^n, E_γ its mean. h_α = normalized Hermite polynomials, Σ_αλ^αh_α(y)/√α! = exp(λ·y − λ·λ/2), λ·λ = Σλ_j². The proof has three parts: (4.1) S1 is an inequality in Gauss space; (4.2) an auxiliary function D(c) on the unit disc, D subharmonic, |dD/dc| ≤ ν on the diameter; (4.3) end.

**4.1 Reduction.** Fix v > 0. Write R(x) = G_v(x)F(x/√v), G_v = (2πv)^{−n/4}e^{−|x|²/4v}, F = Σc_αh_α, E_γ|F|² = 1. First let F be a polynomial (finite sum).
(a) From e^{zΔ}exp(−|x|²/4v + b·x) = (v/(v+z))^{n/2} exp(−|x|²/4(v+z) + (v/(v+z))b·x + (vz/(v+z))b·b) with b = λ/√v, z = iτ, v+iτ = |v+iτ|e^{iθ}, v_τ = (v²+τ²)/v and √v/(v+iτ) = e^{−iθ}/√v_τ, iτ/(v+iτ) − 1/2 = −e^{−2iθ}/2, comparison of the coefficients of λ^α gives
 |e^{iτΔ}R(x)|² = (2πv_τ)^{−n/2}e^{−|x|²/2v_τ}|F_θ(x/√v_τ)|², F_θ = Σc_αe^{−i|α|θ}h_α, θ = arctan(τ/v).
So with Ent(θ) = E_γ|F_θ|²log|F_θ|²: S_τ = (n/2)log(2πv_τ) + ½E_γ|y|²|F_θ|² − Ent(θ).
(b) With y_j = a_j+a_j*, a_j = ∂_j, [a_j,a_j*] = 1, N = Σa_j*a_j, ν = ⟨F,NF⟩ = E_γ|∇F|² = Σ|α||c_α|², ω = Σ_j⟨F,a_j²F⟩ and e^{iθN}a_je^{−iθN} = e^{−iθ}a_j:
 ½E_γ|y|²|F_θ|² = ν + n/2 + Re(e^{−2iθ}ω); 4vK = Σ_j‖(a_j−a_j*)F‖² = 2ν + n − 2Re ω (because √v∇R = G_v·(∇F−½yF)).
(c) The map z ↦ ζ = (v−z)/(v+z) sends Re z > 0 to the unit disc, iτ to e^{−2iθ}, and σ to ϱ = (v−σ)/(v+σ). So P_σ goes to the Poisson measure P^ϱ of the point ϱ; ∫e^{−2iθ}dP_σ = ϱ and ∫log v_τdP_σ = log((v+σ)²/v). Therefore, with 1−ϱ = 2σ/(v+σ),
 𝒜(σ) − S_0 = n log((v+σ)/v) − (1−ϱ)Re ω + Ent(0) − ∫Ent dP^ϱ. (4.1)

**Proposition 4.A.** For every polynomial F and −1 < ϱ < 1: Ent(0) − ∫Ent dP^ϱ ≤ (1−ϱ)ν.

Then (4.1) and 2(ν−Re ω) = 4vK−n give 𝒜(σ) − S_0 ≤ n log((v+σ)/v) + σ(4vK−n)/(v+σ) for every v > 0. (4.2)

**4.2 Proof of Proposition 4.A.** For c ∈ ℂ, |c| ≤ 1, let W be the centred Gaussian vector in ℂ^n with E W_jW̄_k = δ_jk, E W_jW_k = cδ_jk (law μ_c, mean E_c); so E_c e^{λ·W+μ·W̄} = exp(½cλ·λ+½c̄μ·μ+λ·μ). Define polynomials h_α^{(c)} on ℂ^n by Σλ^αh_α^{(c)}(z)/√α! = exp(λ·z−½cλ·λ) and 𝔉_c = Σc_αh_α^{(c)}. Facts, read off from the generating functions:
 (i) E_c h_α^{(c)}\overline{h_β^{(c)}} = δ_αβ, ∂_{z_k}h_α^{(c)} = √α_k h^{(c)}_{α−e_k}; so E_cΣ_k|∂_k𝔉_c|² = ν for every c;
 (ii) 𝔉_c(z) is a polynomial in (z,c), holomorphic in both, and ∂_c𝔉_c = −½Σ_k∂_k²𝔉_c;
 (iii) if c = w², |w| = 1, then μ_c is the law of wY, Y ~ γ, and 𝔉_c(wY) = Σc_αw^{|α|}h_α(Y). So for c = e^{−2iθ}, 𝔉_c(W) has the law of F_θ(Y);
 (iv) for |c| < 1 and smooth g with derivatives of polynomial growth, ∂_cE_cg = ½E_cΣ_k∂²_{z_k}g, ∂_{c̄}E_cg = ½E_cΣ_k∂²_{z̄_k}g (derivative of a Gaussian mean with respect to the covariance: per coordinate Var x = (1+Re c)/2, Var y = (1−Re c)/2, Cov(x,y) = Im c/2).
Let Ψ_ε(s) = (|s|²+ε)log(|s|²+ε), ε > 0, and D_ε(c) = E_cΨ_ε(𝔉_c(W)). Put q_c = Σ_k(∂_k𝔉_c)², holomorphic in z and c. By (iv), (ii) and ∂²_{z_k}[Ψ(𝔉)] = Ψ_ss(∂_k𝔉)²+Ψ_s∂_k²𝔉 the terms with Ψ_s cancel:
 ∂_cD_ε = ½E_c[Ψ_{ε,ss}(𝔉_c)q_c]. (4.3)
In the same way (now the terms with Ψ_sss̄ cancel, and Σ_k\overline{(∂_k𝔉_c)²} = q̄_c)
 ∂_{c̄}∂_cD_ε = ¼E_c[Ψ_{ε,sss̄s̄}(𝔉_c)|q_c|²]. (4.4)
For Ψ = g(t), t = |s|², one has Ψ_ss = g''(t)s̄² and ∂_s∂_s̄Ψ = g'+tg''. Hence |Ψ_{ε,ss}| = |s|²/(|s|²+ε) ≤ 1, and ∂_s∂_s̄Ψ_ε = log(t+ε)+2−ε/(t+ε), ∂²_s∂²_s̄Ψ_ε = 2ε²/(t+ε)³ > 0. Consequences:
 (A) D_ε is subharmonic in |c| < 1 by (4.4). It is continuous on |c| ≤ 1 (μ_c is weakly continuous with bounded moments). So D_ε(ϱ) ≤ ∫D_ε dP^ϱ.
 (B) For real c, d/dc D_ε = 2Re ∂_cD_ε = Re E_c[Ψ_{ε,ss}q_c] ≤ E_cΣ_k|∂_k𝔉_c|² = ν. So D_ε(1) − D_ε(ϱ) ≤ (1−ϱ)ν.
Add (A) and (B): D_ε(1) − ∫D_ε dP^ϱ ≤ (1−ϱ)ν. Let ε → 0; by (iii) D_ε(e^{−2iθ}) → Ent(θ), uniformly in θ. ∎

**4.3 End of the proof.** Let R ∈ 𝒮, ‖R‖_2 = 1, v = n/(4K), and let R_m = partial sums of the Hermite expansion of R in the functions G_v(x)h_α(x/√v). Then R_m → R in 𝒮(ℝ^n) (Reed-Simon I, Theorem V.13). Apply (4.2) with this fixed v to R_m/‖R_m‖_2. We have K(R_m) → K. For fixed τ, e^{iτΔ}R_m → e^{iτΔ}R in 𝒮, so S_τ(R_m/‖R_m‖) → S_τ(R). Uniformly in m, −C ≤ S_τ ≤ C + n log(2+|τ|): below by S_τ ≥ −log‖e^{iτΔ}R‖_∞² and ‖e^{iτΔ}R‖_∞ ≤ (2π)^{−n}‖R̂‖_1; above by the Gaussian maximum of entropy and ∫|x|²|e^{iτΔ}R|² ≤ 2∫|x|²|R|²+8τ²K. By dominated convergence (4.2) holds for R. With v = n/(4K) the last term of (4.2) is 0:
 𝒜(σ) ≤ S_0 + n log(1+σ/v) = S_0 + n log(1+4σ‖∇R‖_2²/n) ≤ S_0 + 4σ‖∇R‖_2².
For R = ce^{−|x|²/4v}: F is constant, Ent = 0, ω = ν = 0, 4vK = n, and (4.1) gives equality. ∎
Remarks. (1) As ε → 0, (4.4) becomes a positive measure on the zeros of 𝔉_c: ∂_s²∂_s̄²(|s|²log|s|²) = πδ_0. D is harmonic exactly if 𝔉_c has no zeros. (2) For ϱ → −1, 4.A is weaker than Gross' inequality Ent(|F|²) ≤ 2ν; for ϱ > −1 it is a refinement of it (constant 1−ϱ < 2, the price is the averaged entropy).
Checks: n213_P_blind_code/check_s1.py confirms symbolically ∂²_s∂²_s̄Ψ_ε = 2ε²/(t+ε)³, numerically (A), (B) for random F with zeros, and S1 itself on the line for five functions R (some with zeros).

---
## 5. S2 (PROVED, level 1)

Idea. Let q = p' = p/(p−1) ∈ (1,2). A function H ∈ L^q(ℝ^n) with frequencies |ξ| ≤ 1 carries only an exponentially small part of its L^q mass in the ball of radius (1−δ)n/q (Lemma 5.A, sharp threshold). By duality a bump g ≥ 0 near the boundary of that ball can be corrected by a tiny error so that all frequencies |ξ| < 1 disappear. The Dirichlet energy of such a bump is already 1/(p−1)+o(1).

**Lemma 5.A.** Let n ≥ 2, 1 ≤ q < ∞, 0 < δ < 1/2, H ∈ L^q(ℝ^n), supp Ĥ ⊂ {|ξ| ≤ 1}, ρ = (1−δ)³(n−1)/q. Then
 ∫_{|x|<ρ}|H|^q dx ≤ ε_n∫_{ℝ^n}|H|^q dx, ε_n = √2 δ^{−3/2}e^{−δ^{3/2}(n−1)}.
Proof. By Paley-Wiener-Schwartz H extends to an entire function on ℂ^n, |H(z)| ≤ C(1+|z|)^Me^{|Im z|}. Fix ω ∈ S^{n−1} and put G(λ) = H(λω), entire on ℂ, |G(λ)| ≤ C(1+|λ|)^Me^{|Im λ|}; let G ≢ 0. Let a > 0 and λ(ζ) = 2aζ/(1+ζ²), |ζ| < 1: a conformal map of the disc onto ℂ∖{s ∈ ℝ: |s| ≥ a}, λ(e^{iφ}) = a/cos φ. Let
 V(ζ) = q log|G(λ(ζ))| + (n−1) log|λ(ζ)/ζ| − qa Re((1−ζ²)/(1+ζ²)).
V is subharmonic in the disc (λ/ζ = 2a/(1+ζ²) has no zeros). Since Re((1−ζ²)/(1+ζ²)) ± Im(2ζ/(1+ζ²)) = Re((1∓iζ)/(1±iζ)) > 0, we have |Im λ(ζ)| ≤ aRe((1−ζ²)/(1+ζ²)), so V ≤ C+C log(1/|1+ζ²|). V is continuous with values in [−∞,∞) up to |ζ| = 1 except at ±i, and this upper bound is uniformly integrable on circles; so V(ζ_0) is at most the Poisson integral of its boundary values. On |ζ| = 1 the third term is 0. For ζ_0 ∈ (−1,1), t = λ(ζ_0), x = (1−ζ_0²)/(1+ζ_0²) = √(1−t²/a²), the exponential of this inequality and Jensen give
 |G(t)|^q|t|^{n−1} ≤ e^{−E}∫_{|s|≥a}|G(s)|^q|s|^{n−1}dω_t^a(s), E = (n−1)log(1/|ζ_0|) − qax ≥ (n−1−qa)x,
because log(1/|ζ_0|) = artanh x ≥ x. Here ω_t^a is the harmonic measure, dω_t^a = π^{−1}√(a²−t²)(s²−a²)^{−1/2}|s−t|^{−1}ds.
Let ρ_1 = (1−δ)(n−1)/q, ρ_2 = (1−δ)ρ_1, a ∈ [ρ_2,ρ_1], |t| < ρ = (1−δ)ρ_2. Then n−1−qa ≥ δ(n−1), x ≥ √(1−(1−δ)²) ≥ √δ, so E ≥ δ^{3/2}(n−1). Also √(a²−t²)/|s−t| ≤ √((a+|t|)/(a−|t|)) ≤ √(2/δ). Average over a ∈ [ρ_2,ρ_1] and use ∫_0^{|s|}(s²−a²)^{−1/2}da = π/2:
 |G(t)|^q|t|^{n−1} ≤ e^{−δ^{3/2}(n−1)}√(2/δ)(2(ρ_1−ρ_2))^{−1}∫_ℝ|G(s)|^q|s|^{n−1}ds.
Integrate over |t| < ρ (ρ/(ρ_1−ρ_2) ≤ 1/δ) and over ω ∈ S^{n−1} (polar coordinates). ∎

**5.1 The bump.** Order of constants: p, then δ ∈ (0,1/2), then χ, A, then n → ∞. Let q = p', ρ = (1−δ)³(n−1)/q, χ ∈ C_c^∞((1−δ,1)), χ ≥ 0, χ ≢ 0, and g(x) = |x|^{−(n−1)/p}χ(|x|/ρ) ∈ C_c^∞(B_ρ). In polar coordinates the weight |x|^{n−1} cancels: ∫g^p = |S^{n−1}|∫χ(t/ρ)^pdt, and
 ∫g^{p−1}(−Δg) = (p−1)∫g^{p−2}|∇g|² = (p−1)|S^{n−1}|∫χ^{p−2}(χ'/ρ − (n−1)χ/(pt))²dt.
For t ≥ (1−δ)ρ: (n−1)/(pt) ≤ q/(p(1−δ)⁴) = 1/((p−1)(1−δ)⁴). With (A+B)² ≤ (1+δ)B²+(1+1/δ)A²,
 Q(g) := ∫g^{p−1}(−Δg)/∫g^p ≤ (1+δ)/((p−1)(1−δ)⁸) + (p−1)(1+1/δ)C_χ/ρ², C_χ = ∫χ^{p−2}χ'²/∫χ^p.
Since (n−1)/ρ is bounded, the same computation gives ‖Δg‖_p ≤ C‖g‖_p with C = C(p,δ,χ) independent of n.

**5.2 Correction.** V = {f ∈ L^p(ℝ^n): f̂ = 0 on |ξ| < 1} is closed. If H ∈ L^q annihilates V, then supp Ĥ ⊂ {|ξ| ≤ 1}, because V contains all f ∈ 𝒮 with f̂ ∈ C_c^∞({|ξ| > 1}). By Hahn-Banach and Lemma 5.A
 dist_p(g,V) = sup{|∫gH| : H ∈ V^⊥, ‖H‖_q ≤ 1} ≤ ‖g‖_p sup‖H1_{B_ρ}‖_q ≤ ε_n^{1/q}‖g‖_p.
So there is f_0 ∈ V with h := g−f_0, ‖h‖_p ≤ 2ε_n^{1/q}‖g‖_p; f_0 may be taken real (V is invariant under conjugation).
Let A = qδ^{−3/2} and m = |B_A|^{−1}1_{B_{1+A}}∗1_{B_A}: m = 1 on B_1, supp m ⊂ B_{1+2A}, and its kernel k has ‖k‖_1 ≤ |B_A|^{−1}‖1_{B_{1+A}}‖_2‖1_{B_A}‖_2 = (1+1/A)^{n/2} ≤ e^{n/(2A)} (Cauchy-Schwarz and Plancherel). Let e = k∗h (real), f = g−e. On |ξ| < 1: ê = ĥ = ĝ, so f̂ = 0 there. Moreover
 ‖e‖_p ≤ 2e^{n/(2A)}ε_n^{1/q}‖g‖_p = O(e^{−δ^{3/2}n/(2q)})‖g‖_p, ‖Δe‖_p ≤ n(1+2A)²‖e‖_p (Bernstein's inequality in each variable).
So η_n := (‖e‖_p+‖Δe‖_p)/‖g‖_p → 0 as n → ∞. With Φ(s) = |s|^{p−2}s, |Φ(a)−Φ(b)| ≤ (p−1)|a−b|(|a|+|b|)^{p−2} and Hölder,
 |∫Φ(f)(−Δf) − ∫Φ(g)(−Δg)| ≤ ‖Φ(f)−Φ(g)‖_q‖Δg‖_p + ‖Φ(f)‖_q‖Δe‖_p ≤ C'η_n‖g‖_p^p, | ‖f‖_p−‖g‖_p | ≤ η_n‖g‖_p.
Hence limsup_n Q(f) ≤ (1+δ)/((p−1)(1−δ)⁸), which is < 1/(p−1)+(any given number) for δ small. Fix such δ and n.

**5.3 Schwartz functions.** f is smooth, f, ∇f, Δf ∈ L^p, all derivatives are bounded (g ∈ C_c^∞, e ∈ L^p has compact spectrum). Take ψ ∈ 𝒮 real, ψ(0) = 1, supp ψ̂ ⊂ B_1, and f_κ(x) = ψ(κx)f(x) ∈ 𝒮. Then f̂_κ = 0 on |ξ| < 1−κ, and f_κ → f, Δf_κ → Δf in L^p as κ → 0, so Q(f_κ) → Q(f). Finally F(x) = f_κ(x/(1−κ)) is a real Schwartz function, F ≠ 0, F̂ = 0 on |ξ| < 1, Q(F) = (1−κ)^{−2}Q(f_κ). For κ small, ∫|F|^{p−2}F(−ΔF) ≤ (1/(p−1)+δ_0)∫|F|^p with δ_0 the number prescribed in S2. ∎
Remark. Lemma 5.A is sharp in the threshold: for q = 2 the critical radius n/2 is the first zero (n/2)(1+o(1)) of the Bessel function J_{n/2−1}.

---
## 6. Extra question: is M_f convex for every real f? Answer: NO for every 0 < α < 1 (6.4)
The counterexample in 6.4 was found by others and communicated to me by the coordinator; the check and the proof in 6.4 are mine. Before that I had only searched numerically, on spaces that are too small:
No counterexample was found on spaces with at most 6 points. (i) α = 1, exact sup by enumeration of supports, about 9,000 random chains with 2-6 points, signed f; the constraint u ≥ 0 was active in more than 1,300 of them. (ii) 0 < α < 1, 2-4 points, about 1,600 random instances with multi-start optimization. (iii) Direct minimization of the exact second derivative M_f'' at the global maximizer over all parameters (2-5 points): the infimum found is 0 (reached for u constant, v an eigenfunction), never negative.

**6.1 The exact second derivative (proved).** Let 0 < α ≤ 1, f real, σ > 0, and let (u,v) be a maximizer for M_f(σ) with u > 0, normalized, isolated and non-degenerate; Λ = e^{M_f(σ)}, a = P_σu, b = P_σv. The Euler-Lagrange equations are P_σ(fa^α) = Λv, P_σ(fa^{α−1}b) = Λu. Define the self-adjoint operators
 T = Λ^{−1}P_σ(fa^{α−1})P_σ, S = Λ^{−1}P_σ(fa^{α−2}b)P_σ (Tu = v, Tv = u, Su = u).
By the shift N → N+const we may assume M_f'(σ) = 0. Second order perturbation theory gives, modulo the scaling directions,
 M_f''(σ) = 4α⟨X,𝖪^{−1}X⟩ − 2α‖Nu‖² + 2‖Nv‖², X = Nu + TNv, 𝖪 = 1+(1−α)S−αT² ≥ 0,
where 𝖪 ≥ 0 on u^⊥ is the second order condition of the maximum.
**6.2 A sufficient condition (proved).** If (1−α)S+αT² ≤ 1, in particular if S ≤ 1 and ‖T‖ ≤ 1, then M_f''(σ) ≥ 0. Proof: 4α⟨X,𝖪^{−1}X⟩ ≥ 8α⟨y,X⟩−4α⟨y,𝖪y⟩ for every y. Minimize over Nv: 8α⟨Ty,Nv⟩+2‖Nv‖² ≥ −8α²‖Ty‖². So M_f'' ≥ sup_y{8α⟨y,Nu⟩−4α⟨y,(𝖪+2αT²)y⟩}−2α‖Nu‖² = 4α⟨Nu,(1+(1−α)S+αT²)^{−1}Nu⟩−2α‖Nu‖² ≥ 0. For f > 0 the condition holds (S ≤ 1 by Perron-Frobenius, T² ≤ S by Cauchy-Schwarz), which is a second, local proof of S4; for α = 1 and u > 0 it holds because (u,v) maximizes ‖Tu‖/‖u‖.
**6.3 What is false.** For signed f the condition in 6.2 is not always satisfied at the global maximizer (19 of about 56,000 random 3-point examples with u > 0; in those I inspected, one coordinate of u is close to 0). And convexity is not a local property: there are non-global local maximizers (with u = 0 at a point) whose branch has negative second derivative. So no local argument could decide the question; 6.4 decides it.
**6.4 Counterexample (independent check).** X = {−1,1}^m, f = x_1x_2⋯x_m, 0 < α < 1, p = 2/(1−α). Here |f| = 1, M_f(0) = 0 and f ⊥ W_S for |S| < m, so 3.2 gives M_f(σ) ≤ C−mσ for large σ. If M_f were convex, 3.3 would give M_f(σ) ≤ −mσ for ALL σ ≥ 0.
Take u = 2^{(m−1)/2}·1_{{(1,…,1),(−1,…,−1)}}, ‖u‖_2 = 1, E u = 2^{−(m−1)/2}. With t = e^{−σ}, P_σu = E u·½[∏(1+tx_i)+∏(1−tx_i)]. Let (cosh y)^α = Σκ_jy^j/j!. A product in which a variable is repeated loses Walsh degree at the same power of t, so the Walsh coefficient of (P_σu)^α at |S| = j is (E u)^α(κ_jt^j+O(t^{j+1})). Multiplication by f maps S to its complement, and P_σ multiplies by t^{m−j}. For the best v the value is ‖P_σ(f(P_σu)^α)‖_2, hence
 e^{mσ}·sup_vE f(P_σu)^αP_σv → L_m := 2^{−α(m−1)/2}(Σ_j binom(m,j)κ_j²)^{1/2} as σ → ∞.
If L_m > 1, then M_f(σ)+mσ > 0 for large σ, and M_f is not convex.
p = 4, m = 8: κ_0,κ_2,…,κ_8 = 1, 1/2, −1/4, 19/8, −559/16, so L_8 = 11.088 > 1. Direct computation on all 256 vertices: M_f(σ)+8σ ≥ −0.41, 0.54, 1.37, 2.10 for e^{−σ} = 0.5, 0.3, 0.2, 0.1; with 60 digits the values tend to log L_8 = 2.40586. For p = 4 already m = 6 suffices (L_6 = 1.415).
Every p ∈ (2,∞): (cosh y)^α = (1+4y²/π²)^αh(y) with h even, analytic and zero-free in |y| < 3π/2. By Darboux' method κ_{2k}/(2k)! ~ h(iπ/2)(−4/π²)^k k^{−1−α}/Γ(−α), and 1/Γ(−α) ≠ 0 for 0 < α < 1. So |κ_{2k}| grows like (2k)! up to a geometric factor, and L_m → ∞. So M_f is not convex for all large m. (Smallest m with L_m > 1 for this u: p = 2.5: 5, p = 3: 5, p = 6: 6, p = 10: 7, p = 50: 8.) Code: check_counterexample.py.
**6.5 Consequences and limits.** (a) S3 is correct as an implication, but its hypothesis fails for these f; its conclusions hold for them trivially (E RNR+αE|R|N|R| = E|f|^{p−2}fNf = m). (b) Not only convexity fails: the weaker bound M_f(σ) ≤ M_f(0)−dσ for all σ fails too. What S3 needs is only M_f'(0) ≤ −d; this is not decided here. (c) α = 0: M_f is convex for every real f (2.5). α = 1: here κ_j = 1 for even j and L_m = 1, no contradiction; my exact search on small spaces found none; this case is not decided here. (d) The numerical search above was misleading, because it used at most 6 points: for this u, L_m < 1 for m = 2, 3, 4 and every α (checked on a fine grid), so the effect starts at m = 5, i.e. 32 points.

Finished: 2026-12-30 11:01 PST. Nothing on this subject was opened besides the statements file; the only outside information is the counterexample named in 6.4, received after S1-S5 were finished.
