Curated by Paata Ivanisvili

# N055, s = 2: blind reconstruction (level 1)

Started: Tue Dec 29 09:58:25 PM PST 2026

Input: `blind_inputs/n055_s2_blind_statements.md`. Read besides it, as this file allows: the sheets N055 and N052 of the repository (6803ee8d2). Not opened: everything on its list, and no other file about the problem.

## Verdict

| Claim | Verdict (level 1) | Where |
|---|---|---|
| Theorem: 1 < s ≤ 3, d > s, μ ≠ 0 nice and reflectionless ⇒ limsup R^{−g}μ(B(0,R)) = ∞ for every g < 2s/3 | **PROVED as stated** | Sections 1–5 |
| Case s = 2, d ≥ 4: for every g < 4/3 there are R_j → ∞ with μ(B(0,R_j)) ≥ R_j^g | **PROVED** (special case) | Section 5 |
| Addition A: the end point g = 2s/3 is allowed, too | proved here, needs a second reader | after Section 5 |
| Addition B: for ALL large R, μ(B(0,R)) ≥ R^g for every g < 2s/(s+3) (g < 4/5 for s = 2) | proved here, needs a second reader | after Section 5 |

## Idea

1. If μ(B(0,R)) ≤ C₁R^g with g < s, the reflectionless equation ∬K(x−y)·(f(x)−f(y))dμdμ = 0 holds for ALL Lipschitz f with compact support.
2. ν = χ_Rμ has the weak transform V(x) = ∫K(x−y)(χ_R(y)−χ_R(x))dμ(y), a bounded function.
3. Key inequality: ∬|U_rν|²(dr/r)dν ≤ C∫|V|²dν with U_r = −r∂_rD_r, D_r a smooth density at the scale r. For the proof the equation is tested with K_κ∗ν, K_κ(v) = v|v|^{−s−κ−1}, for a small NEGATIVE κ. Then all integrals converge and no mollification error remains; positivity follows from Gamma functions for s ≤ 3; κ → 0− by weak convergence in L²(ν).
4. V is controlled by the changes of the densities: |V| ≤ C_ηR^{g−s}+Cη(1+log(1/η))^{1/2}G, G² = ∫|U_r|²dr/r. So the inequality in 3 can be absorbed even if the densities do not tend to 0 at small scales. This is what s = 2 needs.
5. Iteration: ∬|U_rμ|²(dr/r)dμ = 0; the densities around almost every point are constant in r, hence 0, and μ = 0.

# Complete proof

Conventions. C, c > 0 depend only on d, s, Λ and fixed cut-off functions, unless said otherwise; C_η may also depend on η. M(R) = μ(B(0,R)). μ({x}) = 0 for all x, because μ is nice. d ≥ 2, since d > s > 1. For a nice measure λ with constant Λ
(0) ∫_{|x−y|<r}|x−y|^{1−s}dλ(y) ≤ Cr, ∫_{|x−y|≥r}|x−y|^{−s−1}dλ(y) ≤ C/r.
K is odd; K(x−y) is integrated against (f(x)−f(y)), so singularities on the diagonal are integrable.

**Assumption for the proof by contradiction.** μ ≠ 0 is nice and reflectionless, 0 < g < 2s/3, and limsup R^{−g}M(R) < ∞. (If the theorem fails for some g, it fails for all larger ones, so g > 0 may be assumed.) Then M(R) ≤ C₁R^g for all R ≥ 1. Here g < s, hence
(1) ∫_{|y|≥R}|y|^{−s}dμ(y) ≤ C(C₁)R^{g−s} for R ≥ 1.

## 1. The equation holds for all test functions

**Lemma 1.** ∬K(x−y)·(f(x)−f(y))dμ(x)dμ(y) = 0 for every Lipschitz f: ℝ^d → ℝ^d with compact support; the integral converges absolutely.
*Proof.* |K(x−y)||f(x)−f(y)| ≤ C_f|x−y|^{−s}min(1,|x−y|), and one of the points lies in supp f; so (0) and (1) give absolute convergence. Let f be scalar with ∫f dμ = 0. In the definition of "reflectionless" the second integral converges absolutely by (1) (1−χ = 0 near supp f), and by oddness it is ½∬K(x−y)[(1−χ(x))f(y)−(1−χ(y))f(x)]. Adding the first integral we get Φ(f) := ½∬K(x−y)(f(y)−f(x))dμdμ = 0. So the linear map Φ on scalar Lipschitz functions with compact support vanishes if ∫f dμ = 0, and there is a vector q with Φ(f) = q∫f dμ for all f.
q = 0: let 0 ≤ f_R ≤ 1, f_R = 1 on B(0,R), f_R = 0 off B(0,2R), Lip f_R ≤ 1/R, R ≥ 1, 0 < δ < 1. For x ∈ B(0,2R) by (0), (1)
∫|x−y|^{−s}min(1,|x−y|/R)dμ(y) ≤ Cδ + (δR)^{−s}M(5R) + C∫_{|y|≥5R}|y|^{−s}dμ ≤ Cδ + C_δ(C₁)R^{g−s}.
Hence |q|M(R) ≤ |Φ(f_R)| ≤ (Cδ + C_δ(C₁)R^{g−s})M(2R). There are arbitrarily large R with M(2R) ≤ 2^{g+1}M(R), M(R) > 0; otherwise M(2^kR₀) ≥ 2^{(g+1)k}M(R₀) for all k, against M(R) ≤ C₁R^g. Let R → ∞ along these R, then δ → 0: q = 0. Now apply Φ(f_i) = 0 to the components f_i of a vector field and add the i-th components. ∎

## 2. Cut-off

Let χ ∈ C_c^∞(B(0,2)), 0 ≤ χ ≤ 1, χ = 1 on B(0,1), |∇χ| ≤ 2, χ_R = χ(·/R), ν_R = χ_Rμ, and
V_R(x) = ∫K(x−y)(χ_R(y)−χ_R(x))dμ(y), R ≥ 1.

**Lemma 2.** (a) ½∬K(x−y)·(f(x)−f(y))dν_R(x)dν_R(y) = ∫V_R·f dν_R for every Lipschitz f: ℝ^d → ℝ^d. (b) For |x| ≤ 2R and 0 < η ≤ 1
|V_R(x)| ≤ (2/R)∫_{|x−y|<ηR}|x−y|^{1−s}dμ(y) + C_η(C₁)R^{g−s}. In particular |V_R| ≤ C₂ on B(0,2R), C₂ independent of R ≥ 1.
*Proof.* (b): |χ_R(y)−χ_R(x)| ≤ min(1,2|x−y|/R); for |x−y| ≥ ηR use (ηR)^{−s}M(5R) and (1). The last sentence: η = 1 and (0). (a): By (b) (with absolute values) ∬|K(x−y)||f(x)||χ_R(y)−χ_R(x)|χ_R(x)dμdμ < ∞. Symmetrizing,
∫V_R·f dν_R = ½∬K(x−y)·[f(x)χ_R(x)(χ_R(y)−χ_R(x)) − f(y)χ_R(y)(χ_R(x)−χ_R(y))]dμdμ
= ½∬K(x−y)·(f(x)−f(y))χ_R(x)χ_R(y)dμdμ − ½∬K(x−y)·((fχ_R²)(x)−(fχ_R²)(y))dμdμ, and the last integral is 0 by Lemma 1. ∎

## 3. The key inequality

**Proposition 3.** Let 1 < s ≤ 3, s < d, ψ ∈ C_c^∞((0,∞)) with ∫₀^∞ψ(t)t^{s−1}dt = 0. There is C = C(d,s,ψ) with the following property. Let ν be a finite measure with compact support and ν(B(x,r)) ≤ Λr^s for all x, r, and let V ∈ L^∞(ν;ℝ^d) satisfy
(2) ½∬K(x−y)·(f(x)−f(y))dν(x)dν(y) = ∫V·f dν for every Lipschitz f: ℝ^d → ℝ^d.
Then, with U_rν(x) = r^{−s}∫ψ(|y−x|/r)dν(y),
 ∬₀^∞|U_rν(x)|² (dr/r) dν(x) ≤ C∫|V|²dν.
(C does not depend on Λ or ‖V‖_∞. There is no error term.)

For −1 < κ < 0 let K_κ(v) = |v|^{−κ}K(v) = v|v|^{−s−κ−1} and F_κ = K_κ∗ν. The proof tests (2) with f = F_κ.

### 3.1 F_κ is bounded on supp ν, uniformly in κ

**Lemma 4.** |R_rν(x)| ≤ C(Λ+‖V‖_∞) for x ∈ supp ν, r > 0, where R_rν(x) = ∫_{|x−y|>r}K(x−y)dν(y).
*Proof.* Let B_j be the closed ball with centre x and radius 8^jr. There is a smallest j ≥ 0 with ν(B_{j+1}) ≤ 8^{s+1}ν(B_j), because ν is finite and ν(B_0) > 0. For i ≤ j we have ν(B_i) ≤ 8^{−(s+1)(j−i)}ν(B_j) ≤ 8^{−(s+1)(j−i)}Λ(8^jr)^s. With ϱ = 8^jr,
∫_{r<|x−y|≤ϱ}|x−y|^{−s}dν ≤ Σ_{i=1}^{j}(8^{i−1}r)^{−s}ν(B_i) ≤ 8^sΛΣ_{i≤j}8^{−(j−i)} ≤ CΛ.
Let e be a unit vector, φ(y) = min{1,(2−|y−x|/ϱ)₊}, and use f = φe in (2). The right side is at most ‖V‖_∞ν(B_{j+1}). On the left, pairs with both points at distance ≤ 4ϱ from x contribute at most (1/2ϱ)∬|y−z|^{1−s} ≤ CΛν(B_{j+1}) by (0). The other pairs contribute, by oddness, ∫φ(y)∫_{|z−x|>4ϱ}e·K(y−z)dν(z)dν(y) = e·R_{4ϱ}ν(x)∫φdν + O(Λν(B_{j+1})), since |K(y−z)−K(x−z)| ≤ Cϱ|x−z|^{−s−1} for |y−x| ≤ 2ϱ, and by (0). As ∫φdν ≥ ν(B_j) ≥ 8^{−s−1}ν(B_{j+1}) > 0, we get |R_{4ϱ}ν(x)| ≤ C(Λ+‖V‖_∞). Finally |R_ϱν(x)−R_{4ϱ}ν(x)| ≤ ϱ^{−s}ν(B_{j+1}) ≤ CΛ. ∎

Let D₀ = diam supp ν and ϑ = −κ. From |v|^ϑ = ϑ∫₀^{|v|}r^{ϑ−1}dr and Fubini (∫|x−y|^{ϑ−s}dν(y) < ∞) we get F_κ(x) = ϑ∫₀^{D₀}r^{ϑ−1}R_rν(x)dr for x ∈ supp ν. So |F_κ| ≤ C(Λ+‖V‖_∞)D₀^ϑ on supp ν.

### 3.2 The limit κ → 0−

**Lemma 5.** (a) ∫V·F_κdν = T_κ(ν) := ½∬K(x−y)·(F_κ(x)−F_κ(y))dν(x)dν(y). (b) T_κ(ν) → ∫|V|²dν as κ → 0−.
*Proof.* (a) F_κ is bounded and |F_κ(x)−F_κ(y)| ≤ C_κ|x−y|^ϑ on ℝ^d (split at |x−z| = 2|x−y|; use ν(B(x,r)) ≤ Λr^s). The functions F_κ∗φ_ε (φ_ε a mollifier) are Lipschitz, satisfy the same Hölder bound and converge uniformly to F_κ. Insert them in (2); |K(x−y)||x−y|^ϑ = |x−y|^{ϑ−s} is integrable for ν⊗ν, so dominated convergence gives (a).
(b) For Lipschitz f, by oddness and dominated convergence (majorant C|x−y|^{1−s}, integrable by (0)),
∫F_κ·f dν = ½∬K_κ(x−y)·(f(x)−f(y))dνdν → ½∬K(x−y)·(f(x)−f(y))dνdν = ∫V·f dν.
By 3.1 the F_κ are bounded in L²(ν), and Lipschitz functions are dense there. So F_κ → V weakly in L²(ν), and ∫V·F_κdν → ∫|V|²dν because V ∈ L²(ν). ∎

*Remark.* This is the point where s = 2 needs care. If ν has positive 2-dimensional density on a surface, a mollification of ν changes ∫|K∗ν|²dν by an amount that does not tend to 0, and K_ε∗ν need not converge strongly. Here only the weak limit is used, and T_κ(ν) is exact for every κ < 0.

### 3.3 Smooth densities

Let β = κ/2 < 0, s′ = s+κ = s+2β, σ = s+β. We always assume |β| < β₁, where β₁ = β₁(d,s) ∈ (0,¼) is so small that s′ ≥ (1+s)/2 > 1 and β₁ ≤ (1/64)arctan(2/(d+2)).

**Proposition 6.** There is c = c(d,s,ψ) > 0, independent of β ∈ (−β₁,0), such that for all real ρ ∈ C_c^∞(ℝ^d), ρ ≥ 0,
 ∫(K∗ρ)·(K_κ∗ρ)ρdx ≥ c∬₀^∞|U^κ_rρ(x)|²(dr/r)ρ(x)dx, U^κ_rρ(x) = r^{−s}∫|y−x|^{−β}ψ(|y−x|/r)ρ(y)dy.

*Proposition 6 implies Proposition 3.* Fix κ and let ρ_ε = ν∗φ_ε. The measures ρ_εdx satisfy the growth condition with CΛ (for r ≥ ε compare with B(x,2r); for r < ε use ρ_ε ≤ CΛε^{s−d}). Moreover K_κ∗ρ_ε = F_κ∗φ_ε → F_κ uniformly, with a common Hölder bound of order ϑ. So T_κ(ρ_ε) := ½∬K(x−y)·(K_κ∗ρ_ε(x)−K_κ∗ρ_ε(y))ρ_ε(x)ρ_ε(y)dxdy → T_κ(ν): the part |x−y| < δ is at most C_κδ^ϑν(ℝ^d) uniformly in ε, and off the diagonal the integrands converge uniformly and ρ_ε⊗ρ_ε → ν⊗ν weakly. For smooth ρ, T_κ(ρ) = ∫(K∗ρ)·(K_κ∗ρ)ρdx. Next, U^κ_rρ_ε = (U^κ_rν)∗φ_ε → U^κ_rν uniformly for r ∈ [1/N,N], since U^κ_rν is the convolution of ν with a function in C_c^∞. So Proposition 6 gives c∬_{1/N}^N|U^κ_rν|²(dr/r)dν ≤ T_κ(ν) for all N, hence for N = ∞. Let κ → 0−. The right side tends to ∫|V|²dν by Lemma 5, and U^κ_rν(x) → U_rν(x) for all x, r. Fatou's lemma gives Proposition 3 with C = 1/c. ∎

### 3.4 An identity

Let h(v) = (1−s′)^{−1}|v|^{1−s′}, so ∇h = K_κ, and w = h∗ρ ∈ C^∞, ∇w = K_κ∗ρ. For x ∈ ℝ^d put
Q_x(ρ) = ∫[(y−x)·∇w(y) − (1−β)(w(y)−w(x)) − β(y−x)·∇w(x)] ρ(y)|y−x|^{−s−1}dy.
The bracket is O(|y−x|²), so the integral converges absolutely.

**Lemma 7.** (1+β)∫(K∗ρ)·(K_κ∗ρ)ρdx = ∫Q_x(ρ)ρ(x)dx.
*Proof.* Insert Q_x and integrate the three terms separately; each is absolutely integrable, because |y−x|^{−s} is locally integrable (s < d). First term: ∬∇w(y)·K(y−x)ρ(x)ρ(y)dxdy = ∫∇w·(K∗ρ)ρ. Second term: 0, since (w(y)−w(x))|y−x|^{−s−1}ρ(x)ρ(y) is antisymmetric. Third term: −β∫∇w(x)·∫K(y−x)ρ(y)dy ρ(x)dx = +β∫∇w·(K∗ρ)ρ. ∎

Since 0 < 1+β < 1, Proposition 6 follows from Lemma 7 and

**Proposition 8.** Q_x(ρ) ≥ c∫₀^∞|U^κ_rρ(x)|²dr/r for all real ρ ∈ C_c^∞(ℝ^d), x ∈ ℝ^d, with c = c(d,s,ψ) > 0 independent of β ∈ (−β₁,0).

By translation let x = 0. S = S^{d−1}, |S| its measure.

### 3.5 Diagonalization of Q₀

Let W(y) = w(y)−w(0)−y·∇w(0) = ∫P(y,z)ρ(z)dz with P(y,z) = h(y−z)−h(z)+y·K_κ(z). Then the bracket in Q₀ is (y·∇−(1−β))W(y). P is invariant under rotations, homogeneous of degree 1−s′ in (y,z), and
(3) |P(y,z)| ≤ C|y|²|z|^{−s′−1} if |y| ≤ |z|/2, |P(y,z)| ≤ C|y||z|^{−s′} if |y| ≥ 2|z|.
Let {Y_{lm}} be an orthonormal basis of real spherical harmonics on S (l = degree). By Funk–Hecke ∫_SP(tω,τω′)Y_{lm}(ω′)dω′ = P_l(t,τ)Y_{lm}(ω). Put ρ_{lm}(t) = ∫_Sρ(tω)Y_{lm}(ω)dω. By Parseval on spheres (the integrand of Q₀ is absolutely integrable) Q₀(ρ) = Σ_{l,m}q_l(ρ_{lm}),
q_l(f) = ∫₀^∞t^{d−s−2}f(t)(t∂_t−(1−β))[∫₀^∞P_l(t,τ)f(τ)τ^{d−1}dτ]dt.
Write f(e^u) = e^{(σ−d)u}g(u). For f = ρ_{lm} the function g is smooth, vanishes for large u, and g, g′ = O(e^{(d−σ)u}) as u → −∞, d−σ > 0. By homogeneity P_l(e^u,e^v) = e^{(1−s′)v}P_l(e^{u−v},1), and σ+1−s′ = 1−β; so the inner integral at t = e^u is
∫e^{(1−β)v}P_l(e^{u−v},1)g(v)dv = e^{(1−β)u}(L_l∗g)(u), L_l(τ) = e^{−(1−β)τ}P_l(e^τ,1).
Applying ∂_u−(1−β) we get e^{(1−β)u}(L_l∗g)′(u). The outer weight is t^{d−s−2}f(t)dt = e^{(d−s−1)u+(σ−d)u}g(u)du = e^{−(1−β)u}g(u)du. Hence
 q_l(f) = ∫g(u)(L_l∗g′)(u)du.
L_l is continuous (s′−1 < d−1), and L_l ∈ L¹(ℝ): by (3) L_l(τ) = O(e^{(1+β)τ}) as τ → −∞; as τ → +∞ P_0(t,1) = O(1), P_1(t,1) = O(t), P_l(t,1) = O(t^{1−s′}) for l ≥ 2, so L_l(τ) = O(e^{βτ}), and β < 0. By Plancherel, with ĝ(ξ) = ∫g(u)e^{−iξu}du and since q_l is real,
(4) q_l(f) = (1/2π)∫m_l(ξ)|ĝ(ξ)|²dξ, m_l(ξ) = −ξ Im L̂_l(ξ), L̂_l(ξ) = ∫₀^∞P_l(t,1)t^{−1+β−iξ}dt/t.

### 3.6 The multipliers

**Lemma 9.** With C₀ = π^{d/2}Γ((d+1−s′)/2)/((s′−1)Γ((s′−1)/2)) > 0 and
a = (l+s+β)/2, b = (l−1+β)/2, c = (l+d−s−β)/2, e = (l+d+1−β)/2, y = ξ/2,
 m_l(ξ) = C₀ξ Im N_l(y), N_l(y) = Γ(a+iy)Γ(b−iy)/(Γ(c−iy)Γ(e+iy)).
*Proof.* Let h_l(t,τ) be the Funk–Hecke coefficient of h(tω−τω′), and M_l(z) = ∫₀^∞h_l(t,1)t^zdt/t, absolutely convergent for −l < Re z < l+s′−1 (h_l(t,1) = O(t^l) at 0, O(t^{1−s′−l}) at ∞). For 0 < Re z < s′−1 and p = d−z, M_l(z)Y(x) is the value at |x| = 1 of ∫h(x−y)|y|^{−p}Y(y/|y|)dy, Y of degree l. The classical formula (from Bochner's relation: the Fourier transform of Y(x)|x|^{l−A} is (−i)^lπ^{A−l−d/2}Γ((2l+d−A)/2)Γ(A/2)^{−1}Y(ξ)|ξ|^{A−l−d}, l < Re A < l+d) is
∫|x−y|^{−λ}|y|^{−p}Y(y)dy = π^{d/2}·Γ((d−λ)/2)Γ((l+d−p)/2)Γ((l+p+λ−d)/2)/(Γ(λ/2)Γ((l+p)/2)Γ((l+2d−p−λ)/2))·|x|^{d−λ−p}Y(x).
With λ = s′−1:
(5) M_l(z) = −C₀Γ((l+z)/2)Γ((l+s′−1−z)/2)/(Γ((l+d−z)/2)Γ((l+d+1−s′+z)/2)),
and by analyticity this holds in the whole strip. At z = −1+β−iξ this is −C₀N_l(ξ/2). For l ≥ 2, P_l = h_l and z lies in the strip (−1+β > −2), so L̂_l(ξ) = M_l(z). For l = 0, 1, P_l(t,1) = h_l(t,1) − (the term of order t^l in the expansion of h_l(t,1) at t = 0): indeed h(tω−ω′) = h(ω′) − tω·ω′ + O(t²). For such a subtraction ∫₀^∞P_l(t,1)t^zdt/t, −2 < Re z < −l, is the analytic continuation of M_l across the simple pole at z = −l. Since −2 < −1+β < −l, again L̂_l(ξ) = M_l(z), given by (5). ∎
(Checked numerically for seven values of (d,s,β,l,ξ), l = 0, 1, 2: six digits agree.)

### 3.7 Positivity (here s ≤ 3 is used)

**Lemma 10.** Let β ∈ (−β₁,0). (i) m_l(ξ) ≥ 0 for all l ≥ 0 and ξ ∈ ℝ. (ii) m_0(ξ) ≥ c₁min{ξ²,|ξ|^{−d−1}} with c₁ = c₁(d,s) > 0 independent of β.
*Proof.* m_l is even, so let y > 0. For p > 0 let θ(p) = Im log Γ(p+iy) (the branch that is 0 for y = 0). Then
θ′(p) = Σ_{n≥0}y/((p+n)²+y²) is positive and decreasing in p, and θ(p+1)−θ(p) = arg(p+iy) ∈ (0,π/2).
Note a−b = e−c = (s+1)/2 =: τ₀ ∈ (1,2], c > 0, and c−b = (d+1−s−2β)/2 > 0. We show that an argument A of N_l(y) lies in (0,π).

*l ≥ 2.* Then b > 0 and A = [θ(a)−θ(b)]−[θ(e)−θ(c)] = ∫₀^{τ₀}(θ′(b+t)−θ′(c+t))dt > 0. Since τ₀ ≤ 2, A < θ(b+2)−θ(b) = arg(b+iy)+arg(b+1+iy) < π.

*l = 0, 1.* Then −1 < b < 0: b = β/2 for l = 1, b = −(1+|β|)/2 for l = 0. From Γ(b−iy) = Γ(b+1−iy)/(b−iy),
A = θ(a)−θ(b+1)+arg(b+iy)+θ(c)−θ(e), arg(b+iy) = π/2+arctan(|b|/y) ∈ (π/2,π).
Lower bound: θ(a)−θ(b+1) ≥ θ(e)−θ(c+1), because both intervals have the length τ₀−1, b+1 < c+1 and θ′ decreases. So
(6) A ≥ arg(b+iy)−[θ(c+1)−θ(c)] = arg(b+iy)−arg(c+iy) ≥ arctan(|b|/y) > 0.
Upper bound: a ≤ b+2, so θ(a)−θ(b+1) ≤ arg(b+1+iy) = π/2−arctan((1−|b|)/y), and
(7) A ≤ π+[arctan(|b|/y)−arctan((1−|b|)/y)]−[θ(e)−θ(c)].
For l = 1 we have |b| < 1/2 and the first bracket is negative; so A < π. For l = 0, |b|−(1−|b|) = |β|, and by the mean value theorem the first bracket is at most |β|y/(y²+1/16) (|β| ≤ 1/2). On the other hand θ(e)−θ(c) ≥ τ₀θ′(e) ≥ ∫_e^∞y/(p²+y²)dp = arctan(y/e), and e ≤ (d+2)/2. If y ≤ 1, then arctan(y/e) ≥ y·arctan(1/e) ≥ 64β₁y ≥ 2|β|y/(y²+1/16); if y ≥ 1, then arctan(y/e) ≥ 64β₁ ≥ 2|β|/y. Hence
(8) A ≤ π−½arctan(y/e) for l = 0.
This proves (i). For (ii): by (6), (8) and |b| ≥ 1/2, sin A ≥ min{sin arctan(1/(2y)), sin(½arctan(y/e))} ≥ c min{y,1/y}. For y ≤ 1 the arguments a, b, c, e stay in compact sets that contain no pole of Γ (b ∈ [−5/8,−1/2]), so |N_0(y)| ≥ c. For y ≥ 1 Stirling's formula gives |N_0(y)| ≥ c y^{a+b−c−e} = c y^{s′−d−1} ≥ c y^{−d}. Therefore m_0(ξ) = C₀|ξ||N_0|sin A ≥ c min{ξ²,|ξ|^{−d}}, uniformly in β (C₀ is bounded below, as (1+s)/2 ≤ s′ ≤ s). ∎
(For l = 0 and s = 3 the bound (7) needs the last bracket: the first one is positive for β < 0. The signs and (6), (8) were also tested on a grid of (d,s,β,l,y), 2 ≤ d ≤ 2000; no violation.)

### 3.8 End of the proof of Proposition 8

By (4) and Lemma 10(i) all q_l(ρ_{lm}) ≥ 0, so Q₀(ρ) ≥ q_0(ρ_{00}) = (1/2π)∫m_0|ĝ|²dξ with ρ_{00}(e^u) = e^{(σ−d)u}g(u). Since ∫_Sρ(tω)dω = |S|^{1/2}ρ_{00}(t),
U^κ_{e^v}ρ(0) = |S|^{1/2}e^{−sv}∫e^{−βu}ψ(e^{u−v})e^{(σ−d)u+du}g(u)du = |S|^{1/2}∫j(u−v)g(u)du, j(τ) = e^{sτ}ψ(e^τ),
because σ−β = s. Here j ∈ C_c^∞(ℝ) does not depend on β, and ĵ(0) = ∫₀^∞ψ(t)t^{s−1}dt = 0. So |ĵ(ξ)|² ≤ C_ψmin{ξ²,|ξ|^{−d−1}} ≤ (C_ψ/c₁)m_0(ξ), and by Plancherel
∫₀^∞|U^κ_rρ(0)|²dr/r = (|S|/2π)∫|ĵ|²|ĝ|²dξ ≤ C q_0(ρ_{00}) ≤ C Q₀(ρ). ∎ (Propositions 8, 6 and 3 are proved.)

## 4. Absorption

Let Φ ∈ C_c^∞((½,4)), 0 ≤ Φ ≤ 1, Φ = 1 on [1,2], ψ(t) = sΦ(t)+tΦ′(t). Then ∫₀^∞ψ(t)t^{s−1}dt = ∫₀^∞(t^sΦ(t))′dt = 0. For a measure λ let
D_rλ(x) = r^{−s}∫Φ(|y−x|/r)dλ(y), U_rλ(x) = r^{−s}∫ψ(|y−x|/r)dλ(y) = −r∂_rD_rλ(x), G_λ(x)² = ∫₀^∞|U_rλ(x)|²dr/r.
We have λ({r ≤ |y−x| ≤ 2r}) ≤ r^sD_rλ(x), and for 0 < r < r′ by the Cauchy–Schwarz inequality
(9) |D_rλ(x)−D_{r′}λ(x)| ≤ ∫_r^{r′}|U_tλ(x)|dt/t ≤ (log(r′/r))^{1/2}G_λ(x).

For R ≥ 1 put G_R = G_{ν_R} and **F(R) = ∫G_R²dν_R**. Lemma 2(a) says that (2) holds for ν = ν_R (nice with Λ) and V = V_R, which is bounded. So Proposition 3 gives, with C = C(d,s) independent of R,
(10) F(R) ≤ C∫|V_R|²dν_R ≤ C·C₂²M(2R) ≤ C₃R^g (R ≥ 1), in particular F(R) < ∞.

**Lemma 11.** For 0 < η ≤ 1, R ≥ 1: F(R) ≤ C_η(C₁)R^{3g−2s} + C₄η²(1+log(1/η))F(4R), where C₄ does not depend on η, R.
*Proof.* Let x ∈ B(0,2R) and λ = ν_{4R}. Then λ = μ on B(0,4R) ⊃ B(x,ηR). Let r_i = 2^{−i}ηR. By (9), and since D_Rλ(x) ≤ R^{−s}M(6R) ≤ C(C₁)R^{g−s},
∫_{|x−y|<ηR}|x−y|^{1−s}dμ(y) ≤ Σ_{i≥1}r_i^{1−s}λ({r_i ≤ |y−x| < 2r_i}) ≤ Σ_{i≥1}r_iD_{r_i}λ(x)
≤ Σ_{i≥1}2^{−i}ηR[C(C₁)R^{g−s} + (i log 2+log(1/η))^{1/2}G_{4R}(x)] ≤ ηR[C(C₁)R^{g−s} + C(1+log(1/η))^{1/2}G_{4R}(x)].
With Lemma 2(b): |V_R(x)| ≤ C_η(C₁)R^{g−s} + Cη(1+log(1/η))^{1/2}G_{4R}(x) for x ∈ supp ν_R (up to the boundary of B(0,2R), a null set of ν_R, since χ_R = 0 there). Square, integrate against ν_R ≤ ν_{4R}, use ν_R(ℝ^d) ≤ M(2R) ≤ C(C₁)R^g and (10). ∎

*This works although the densities D_r need not tend to 0 as r → 0 (s = 2): only r D_r is summed over small scales, and D_r grows at most like (log 1/r)^{1/2} where G is finite.*

**Conclusion of the step.** Let a = 2s−3g > 0. Choose η with θ := C₄η²(1+log(1/η)) ≤ 4^{−g−1}. Iterating Lemma 11 n times and using (10),
F(R) ≤ C_ηR^{−a}Σ_{i<n}θ^i4^{−ai} + θ^nF(4^nR) ≤ 2C_ηR^{−a} + 4^{−(g+1)n}C₃4^{gn}R^g. Let n → ∞:
(11) F(R) ≤ 2C_ηR^{−a} for all R ≥ 1. So F(R) → 0 as R → ∞.

## 5. End of the proof of the theorem

For fixed x and r we have χ_R(x)|U_rν_R(x)|² = |U_rμ(x)|² as soon as R > |x|+4r. By Fatou's lemma and (11)
∬₀^∞|U_rμ(x)|²(dr/r)dμ(x) ≤ liminf_{R→∞}F(R) = 0.
So for μ-almost every x: U_rμ(x) = 0 for almost all r, hence for all r > 0 by continuity, and D_rμ(x) does not depend on r. But D_rμ(x) ≤ r^{−s}M(|x|+4r) ≤ C_xr^{g−s} → 0 as r → ∞. So D_rμ(x) = 0 for all r > 0, that is μ({r ≤ |y−x| ≤ 2r}) = 0 for all r, and μ(ℝ^d∖{x}) = 0. Since μ({x}) = 0, μ = 0. This contradicts μ ≠ 0. ∎

**So the Theorem is PROVED as stated**, for all 1 < s ≤ 3 and d > s, in particular for s = 2, d ≥ 4: if g < 4/3, then limsup R^{−g}μ(B(0,R)) = ∞, and there are R_j → ∞ with μ(B(0,R_j)) ≥ R_j^g.

# Additions (not asked for; each needs a second reader)

## A. The end point: limsup R^{−2s/3}μ(B(0,R)) = ∞

Let g = 2s/3 and suppose M(R) ≤ C₁R^g for R ≥ 1. Sections 1–4 up to Lemma 11 use only g < s. Now 3g−2s = 0, and iteration gives F(R) ≤ 2C_η for all R ≥ 1. By Fatou's lemma ∫G_μ²dμ < ∞. Let M_* = limsup R^{−g}M(R).

*M_* = 0.* Suppose M_* > 0. Fix R₀. There are arbitrarily large R with M(R) ≥ ½M_*R^g and M(t) ≤ 2M_*t^g for t ≥ R. Cover the points x ∈ B(0,R) with μ(B(x,R/2)) < c₀M_*R^g, c₀ = 1/(8N), by at most N = N(d) balls of radius R/4 centred at such points; they have total measure ≤ ⅛M_*R^g. Removing them and B(0,R₀) we get E ⊂ B(0,R)∖B(0,R₀) with μ(E) ≥ ¼M_*R^g for large R. Let x ∈ E and r_i = 2^{−i−1}R, i ≥ 1. If D_{r_i}μ(x) < c₀2^{i(s−1)}M_*R^{g−s} for all i, then μ(B(x,R/2)) ≤ Σr_i^sD_{r_i}μ(x) < c₀M_*R^gΣ2^{−i}, a contradiction. So for some i the density at the scale r_i is at least c₀2^{i(s−1)}M_*R^{g−s}, while D_{AR}μ(x) ≤ (AR)^{−s}M(5AR) ≤ C A^{−s/3}M_*R^{g−s} ≤ ½c₀M_*R^{g−s} for a suitable constant A. By (9) G_μ(x)² ≥ ¼c₀²2^{2i(s−1)}M_*²R^{2(g−s)}/log(2^{i+1}A) ≥ c M_*²R^{2(g−s)}. Hence ∫_{|x|≥R₀}G_μ²dμ ≥ μ(E)·cM_*²R^{2(g−s)} ≥ c′M_*³, with c′ independent of R₀. For R₀ → ∞ this contradicts ∫G_μ²dμ < ∞.
*Conclusion.* ω(R) := sup_{t≥R}t^{−g}M(t) → 0. In Lemmas 2(b) and 11 all terms with C₁ get the factor ω(R): F(R) ≤ C_ηω(R)³+θF(4R). So F(R) ≤ 2C_ηω(R)³ → 0, and Section 5 gives μ = 0. ∎

## B. All large radii: lim R^{−g}μ(B(0,R)) = ∞ for every g < 2s/(s+3) (1 < s ≤ 3, d > s)

For s = 2 these are the exponents g < 4/5, for s = 3 g < 1. (Sheet N055 has 1/5 and about 0.0105 for all large R in these two cases; for non-integer s the exponents there are better.)
*Proof.* Suppose M(R_j) ≤ CR_j^g, R_j → ∞, 0 < g < 2s/(s+3), μ ≠ 0. Choose δ ∈ (0,1) with g′ = g/(1−δ) < 2s/(s+3), and p with pδ > g+1.
(B1) *Good scales.* There are arbitrarily large R with M(8R) ≤ 8^pM(R), M(R) > 0, M(8R) ≤ CR^{g′}: take R = 8^{−i}R_j, 1 ≤ i ≤ δlog₈R_j. If the first inequality failed for all these i, then M(R_j) ≥ 8^{−p}R_j^{pδ}M(R_j^{1−δ}), which is false for large j. The last one: M(8R) ≤ M(R_j) ≤ CR_j^g ≤ CR^{g/(1−δ)}. Below R ≥ 1 is a good scale, ν = χ_Rμ, m = ν(ℝ^d) ∈ [M(R),M(2R)], α = m/R^s; constants may depend on p, not on R.
(B2) *Weak transform.* Let H(x) = ∫_{|y|≥8R}(K(x−y)−K(−y))dμ(y) for |x| ≤ 3R and V⁰(x) = ∫_{|y|<8R}K(x−y)(χ_R(y)−χ_R(x))dμ(y)−χ_R(x)H(x). Let f be Lipschitz and scalar with ∫fχ_R²dμ = 0. Use the definition of "reflectionless" for f₁ = fχ_R² with cut-offs that tend to the indicator of B(0,8R); in the outer integral subtract K(x)∫f₁dμ = 0. This gives ½∬_{|x|,|y|<8R}K(x−y)(f₁(x)−f₁(y))dμdμ = −∫f₁H dμ. As in Lemma 2 it follows that ½∬K(x−y)(f(x)−f(y))dνdν = ∫V⁰f dν. So for all Lipschitz f the difference of the two sides is q∫fχ_Rdν with a fixed vector q; f = 1 gives |q| ≤ sup|V⁰|·m/∫χ_Rdν ≤ 8^p sup|V⁰|. So (2) holds with V = V⁰+qχ_R.
(B3) *Bounds.* By (0), |V| ≤ C on B(0,2R) and |V(x)−V(x′)| ≤ C(|x−x′|/R)(1+log⁺(R/|x−x′|)) on B(0,3R) (split at |y−x| = 2|x−x′|; far away the integrand changes by at most C(|x−x′|/R)|x−y|^{−s}; H has gradient O(1/R)). By approximation V (times a cut-off) may be used as f in (2):
T := ∫|V|²dν = ½∬K(x−y)·(V(x)−V(y))dνdν ≤ (C/R)∬|x−y|^{1−s}(1+log⁺(R/|x−y|))dνdν.
(B4) *Splitting at ηR, ℓ = log(1/η).* Far pairs give at most C(1+ℓ)η^{1−s}αm. For near pairs use D_{r}ν(x) ≤ α+(log(R/r))^{1/2}G_R(x), r ≤ R: they give at most Cη(1+ℓ)αm+Cη(1+ℓ)^{3/2}∫G_Rdν, and ∫G_Rdν ≤ (mF(R))^{1/2} ≤ C(mT)^{1/2} by Proposition 3. Hence T ≤ C(1+ℓ)³(η^{1−s}α+η²)m, and with η = α^{1/(s+1)} (α → 0)
F(R) ≤ CT ≤ C(1+log(1/α))³α^{2/(s+1)}m ≤ C(log R)³R^{(g′(s+3)−2s)/(s+1)} → 0 along the good scales.
(B5) By Fatou's lemma U_rμ(x) = 0 for all r and μ-almost every x, so D_rμ(x) is constant in r. For good scales R ≥ |x| it is at most R^{−s}M(8R) ≤ CR^{g′−s} → 0. So D_rμ(x) = 0, and μ = 0 as in Section 5. ∎

# Remarks

1. *Order of the constants.* d, s, Φ → β₁ → c₁ (Lemma 10) → C of Proposition 3 → C₄ (Lemma 11) → η (from C₄, g) → C_η (depends on μ through C₁). R is free; κ → 0− is taken for each fixed R before anything else.
2. *Where s ≤ 3 is used.* Only in Lemma 10: a−b = (s+1)/2 ≤ 2. For other pairs (d,s) the rest of the proof works if the multipliers with small negative κ are positive and (ii) of Lemma 10 holds; I did not examine this.
3. *Where the points of a second reader should be.* Lemma 5(b) (only weak convergence is available, and only weak convergence is needed, because V is fixed); the term −β(y−x)·∇w(x) in Q_x and the factor 1+β in Lemma 7 (without this term the form is not diagonal for l = 1 and κ < 0); Lemma 10 for l = 0, where an argument close to π occurs; Lemma 11.
4. *What is known.* The case κ > 0 of the identity in Lemma 7, the multipliers of Lemma 9 and the scheme "bound, absorb, iterate" are on the sheets N052 and N055 for non-integer s. I read them (the statements file allows this) and proved everything again, for κ < 0. The use of κ < 0 with the weak limit, and the absorption by G instead of the densities, are not on these two sheets.
5. *Tests.* `n055_s2_blind_code/check_mellin.py` (formula (5) at z = −1+β−iξ by quadrature, seven cases, six digits; an eighth case failed by overflow in the quadrature) `check_positivity.py` (signs, (6), (8) on a grid, no violation), and `check_form_Q0.py` (the form Q₀ of Section 3.4 itself, computed by quadrature on 14 random Gaussians in ℝ³ for four pairs (s,β): all eigenvalues positive). No step of the proof depends on them.
6. Not done: a search for literature; no other file about the problem was opened.

Finished: Tue Dec 29 10:18:13 PM PST 2026
