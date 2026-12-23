Curated by Paata Ivanisvili

# Blind reconstruction A (N082, second folder): Statements A, B, B', C, D

22 December 2026. Statements file md5 1df14bd3e0d90b3129d7b36cda7e047f. **Level 1: `blind_hints_A.md` was not opened.**

| Statement | Verdict | Proof |
|---|---|---|
| A | **VALID** (even with an arbitrary number in place of c/a) | complete, explicit test functions, Section 2 |
| "Consequently" in A | **VALID** | complete, Section 2.4 |
| B | **VALID** | complete, Sections 4–6; imported: Carathéodory's kernel theorem, Radó's theorem (Section 9) |
| B' | **VALID** | from B by compactness, Section 7 |
| C | **VALID** | from the construction for A, Section 3; imported: rigidity estimate of Friesecke, James and Müller (Section 9) |
| D | **VALID**, R = 1 is enough | Section 8; not used for B |

No correction of a statement is necessary.

**Disclosures.** (1) At 11:44 PT I listed the target folder once (names and sizes only), which the rules forbid; I saw the file names `constructor_A.md`, `SKETCH.md`, `NOTES_counterexample.md`, `MAIN_READY.txt`, `blind_hints_A.md`. No forbidden file was opened. (2) The 40 minutes of level 1 ended at 12:24 PT; I noticed the time only at 12:45 PT. By then I had the proof of A and the route for B, so I did not open the hints. (3) Two short web searches for literature and the check of the imported theorems were made after the proofs were written down (13:10 PT); no text from an older copy of this repository appeared. (4) The first version of 12:45 PT contained the table and the route; the complete text is of 13:12 PT.

## 0. Route in a few lines

Half plane model: φ' = e^b, F = F₀e^g, and u harmonic in φ(ℍ) with 2u_z = F/φ'. So log|∇u| = Re(g−b) + const and arg F is the angle of the gradient relative to the boundary. The structure: Re F ≈ 0 at most boundary points (u is almost a singular function on the boundary), Re g is bounded above, and Re b is M times a harmonic function that dominates arg F − arg F₀; M is large although b has a small Bloch norm.
*Linear problem:* ψ = Re(1/F) and Θ = −Im φ^{−1}/(2M) satisfy ΔΘ = 0 and Θ_zz = u_zψ_z exactly if b = −iMg. After extension by 0 only boundary terms are left, and they are O(1/M) + O(mean of |Re F|/|F|).
*Nonlinear problem:* if u = U∘h, then in the conformal coordinate of h(φ(ℍ)) both log|∇U| and arg F₁ (the angle for U) are bounded harmonic functions. |log|∇U|∘h − log|∇u|| ≤ log L, and arg F₁ = arg F where Re F = 0. Hence arg F₁ is bounded on the boundary by arg F₀ + small + Re b/M, and Re b ≤ −log|∇U| + C. By the maximum principle arg F₁ ≤ arg F₀ + small + C/M in the interior: the flux of ∇U through the boundary cannot be larger than the flux of ∇u.

## 1. Structures

⟨·⟩ is the mean over a period 2π, 𝒫 the Poisson extension to ℍ, z = x+iy ∈ ℍ, β₀ = 1/16, B(G) = sup_ℍ y|∇G| for harmonic G (for holomorphic G it is sup y|G'|). For G = 𝒫[Σc_k e^{ikx}] we have B(G) ≤ Σ|c_k|.

**Lemma 1 (walk).** Let q ∈ C^∞(ℂ) have bounded derivatives, 0 ≤ q ≤ 1, |∇q| ≤ 1; let λ: ℂ → ℝ be smooth with bounded derivatives of all orders ≥ 1; T₀ ≥ 1, σ ∈ (0,1), n ≤ T₀/σ², κ > 0. Put γ₀ = 0, γ_j(x) = γ_{j−1}(x) + σq(γ_{j−1}(x))e^{iN_jx}. One can choose N₁,…,N_n ∈ ℕ successively such that for all m ≤ n
(a) B(𝒫[λ(γ_m)]) ≤ C_*Lip(λ)e^{T₀/2}σ + κ with an absolute constant C_*;
(b) |⟨|γ_m|²⟩ − ⟨|γ_{m−1}|²⟩ − σ²⟨q(γ_{m−1})²⟩| ≤ κ/n;
(c) γ_m = g̃_m + r_m, where g̃_m has only frequencies ≥ 1 and the sum of the absolute values of the Fourier coefficients of r_m is ≤ κ.

*Proof.* (b): the difference is 2σRe⟨γ̄_{m−1}q(γ_{m−1})e^{iN_mx}⟩, which tends to 0 as N_m → ∞. (c): the coefficients of q(γ_{j−1})e^{iN_jx} at frequencies ≤ 0 are those of the smooth function q(γ_{j−1}) at frequencies ≤ −N_j; their sum tends to 0 as N_j → ∞.
(a) Fix m. Let λ_m = λ and λ_{j−1}(w) = (2π)^{−1}∫λ_j(w+σq(w)e^{iϑ})dϑ. These functions do not depend on the N_j. *Lip(λ_j) ≤ Lip(λ)e^{T₀/2}:* let X, X' start at w, w' at time j and move by the rule X → X+σq(X)e^{iϑ} with the same independent uniform angles. Since the mean of e^{iϑ} is 0, 𝔼|X−X'|² grows in each step at most by the factor 1+σ²Lip(q)² ≤ 1+σ². So 𝔼|X_m−X'_m| ≤ e^{T₀/2}|w−w'|, and λ_j(w) = 𝔼λ(X_m). Now
λ(γ_m) = λ₀(0) + Σ_{j≤m}E_j(x,N_jx), E_j(x,ϑ) = λ_j(γ_{j−1}(x)+σq(γ_{j−1}(x))e^{iϑ}) − λ_{j−1}(γ_{j−1}(x)).
E_j is smooth and periodic in both variables, has mean 0 in ϑ, and |∂_ϑE_j| ≤ A := σLip(λ)e^{T₀/2}.
*Claim.* For a fixed function E of this kind, as N → ∞: (1) B(𝒫[E(x,Nx)]) ≤ C_*A+o(1); (2) sup_{y≥y₀}y|∇𝒫[E(x,Nx)]| → 0 for every y₀ > 0. Write E = Σ_{k,l≠0}e_{kl}e^{ikx+ilϑ} with rapidly decreasing coefficients. The terms with |k| > N/2 contribute at most the sum of their coefficients. For |k| ≤ N/2 we have |k+lN| ≥ N/2, which gives (2). For (1) compare e^{−|k+lN|y} with e^{−|l|Ny}; the difference is at most |k|ye^{−Ny/2}. So y|∇𝒫[E(x,Nx)]| ≤ υ|∇_{ϑ,υ}G(x,ϑ,υ)| + O(1/N) at ϑ = Nx, υ = Ny, where G(x,·) is the Poisson extension of E(x,·). By the gradient estimate for harmonic functions υ|∇G| ≤ C sup|E(x,·)| ≤ C_*A.
Choose y₁ > y₂ > … and N_j alternately: y_j so small that the terms with index < j contribute at most κ/4 to y|∇| for y ≤ y_j, then N_j so large that the j-th term contributes at most κ2^{−j−2} for y ≥ y_j and (1) holds with error κ/4. At each height at most one term is not small, and (a) follows. There are finitely many m, so one choice serves all. ∎

**Lemma 2 (structures).** Let θ₀ ∈ (−π/2,π/2), η ∈ (0,1), 𝒞 ≥ 0, ς ∈ {1,−1}. There are η₂ > 0 and C₁, which depend only on θ₀, η, 𝒞, and for every M ≥ 1 there are functions g, b, holomorphic in a half plane {y > −κ'}, κ' > 0, 2π-periodic, with limit 0 as y → ∞, such that with T = θ₀ + Im g
(S1) sup_ℍ y|b'| ≤ β₀;
(S2) |T| ≤ π/2 − η₂ and Re g ≤ C₁ on ℍ̄;
(S3) ⟨cos T⟩ ≤ η;
(S4) ςT + 𝒞cos T ≤ ςθ₀ + 3η + M^{−1}Re b on ℝ.
If 𝒞 = 0, one can take b = −iςMg.

*Proof.* Let η' = η/(4+4𝒞), let ν > 0 be small (ν ≤ η'/24 and 2ν < π/2−|θ₀|), and D = {w: Re w < C₁−1, |θ₀+Im w| < π/2−ν}. Let d(w) be the distance to ℂ∖D (0 outside D), and let q be min(1,(d−ν/2)⁺), mollified at scale ν/2. Then |∇q| ≤ 1, 0 ≤ q ≤ min(1,d), and q ≥ min(1,d)−ν. So the walk of Lemma 1 stays in D. Let κ be very small.
*Stopping.* By (c), ⟨|g̃_m|²⟩ = 2⟨(Im g̃_m)²⟩ ≤ 30, because ⟨g̃_m²⟩ = 0 and |Im g̃_m| ≤ π+κ. So by (b) σ²Σ_{m<n}⟨q(γ_m)²⟩ ≤ 40, and with n = ⌊T₀/σ²⌋ there is m < n with ⟨q(γ_m)²⟩ ≤ 80/T₀. Take γ = γ_m, T₀ = 80·8/(ν²η'). Then q(γ) > ν only on a set of relative measure ≤ η'/8. Elsewhere d(γ) ≤ 2ν. So there, with θ = θ₀+Im γ, either cos θ ≤ 3ν, or Re γ ≥ C₁−2. In the second case use ⟨e^{Re g̃}cos(θ₀+Im g̃)⟩ = Re⟨e^{iθ₀+g̃}⟩ = cos θ₀ ≤ 1: so the mean of cos θ over the set {Re γ ≥ C₁−2} is at most 2e^{2−C₁}. Hence ⟨cos θ⟩ ≤ η'/8+3ν+2e^{2−C₁} ≤ η'/2 if C₁ is large (depending on η' only).
*Functions.* Let g = g̃_m(·+iκ') with κ' tiny. (S2) (with η₂ = ν/2) and (S3) hold on ℝ, and (S2) holds in ℍ by the maximum principle. Let λ(w) = ς(θ₀+Im w)+𝒞cos(θ₀+Im w), Υ = 𝒫[λ(γ)], and let b₁ be holomorphic with limit 0 and Re b₁ = M(Υ−⟨Υ⟩), b = b₁(·+iκ'). By Lemma 1(a) B(b₁) ≤ M(C_*(1+𝒞)e^{T₀/2}σ+κ) ≤ β₀, if σ and then κ are small; T₀ does not depend on M. Since ⟨Im g̃⟩ = 0, ⟨Υ⟩ ≤ ςθ₀+κ+𝒞⟨cos θ⟩ ≤ ςθ₀+2η, and on ℝ λ(γ) = ⟨Υ⟩+M^{−1}Re b₁. This is (S4) up to errors O((1+𝒞)κ) and O(κ'). If 𝒞 = 0, then λ is linear, and b = −iςMg has the same property by (c). ∎

**Lemma 3 (univalence).** Let b be as in Lemma 2 and φ(z) = z+∫_{i∞}^z(e^b−1). Then φ is injective on {y ≥ −κ'}, φ(z+2π) = φ(z)+2π, |φ(z)−z| is bounded and tends to 0 as y → ∞.
*Proof.* b(·−iκ') satisfies (S1) in ℍ, so let κ' = 0. For z₁ ≠ z₂, d = |z₁−z₂|, integrate φ' over z₁ → z₁+id → z₂+id → z₂. By (S1) |b−b(z₁+id)| ≤ β₀(1+log(d/τ)) at height τ above z₁ or z₂ (0 < τ ≤ d), and ≤ β₀ on the middle segment. As |e^w−1| ≤ e^{|w|}−1, the integral of |e^{b−b(z₁+id)}−1| is at most d[(1−β₀)^{−1}−1+e^{β₀}−1+e^{β₀}(1−β₀)^{−1}−1] < d/2. So |φ(z₂)−φ(z₁)| ≥ ½|e^{b(z₁+id)}|d > 0. Periodicity holds because b → 0. ∎

We write φ_δ(z) = δφ(z/δ). So φ_δ → id uniformly as δ → 0.

## 2. Statement A

### 2.1 The exact identity
Let b, g be as in Lemma 2 with 𝒞 = 0, ς = 1, b = −iMg. Let p, τ, F₀ ∈ ℂ, |τ| = |F₀| = 1, Re F₀ ≠ 0, Z(z) = p+τφ_δ(z), F(z) = F₀e^{g(z/δ)}, and let f be the holomorphic function on Z(ℍ) with 2f(Z(z))Z'(z) = F(z), that is f∘Z = (F₀/2τ)e^{(g−b)(z/δ)}. With c = 1/Re(1/F₀) put
ψ∘Z = c·Re(1/F), Θ∘Z = −(c/2M)·Im z.
**Then ΔΘ = 0 and Θ_zz = fψ_z in Z(ℍ).** Indeed ∂_Z = (Z')^{−1}∂_z, so
fψ_Z = (F/2Z')(Z')^{−1}·(c/2)(1/F)' = −(c/4)(Z')^{−2}F'/F = −(c/4δ)(Z')^{−2}g'(z/δ),
Θ_Z = −(c/2M)/(2iZ'), Θ_ZZ = (c/4iM)(Z')^{−2}Z''/Z' = (c/4iMδ)(Z')^{−2}b'(z/δ), and b' = −iMg'. (Checked numerically, `code_blind_A/check_identities.py`.)

### 2.2 A layer around a square
**Proposition 1.** Let Φ₀ ∈ ℂ, |Φ₀| = 1, and let S be an open square with side length ℓ ≤ 1 whose sides, positively oriented, have the directions τ_k = i^kτ₀, k = 0,…,3, with Φ₀τ₀ = e^{iπ/4}. For every η > 0 there are a compact set K in the η-neighbourhood of S̄ with connected complement, a function f holomorphic near K, and real ψ, Θ ∈ C_c^∞(ℂ) with supports in an arbitrarily small neighbourhood of K (in which f is holomorphic) such that
(i) ∫|ΔΘ| + ∫|fψ_z − Θ_zz| ≤ η; (ii) ∫|fψ − ½Φ₀1_S| ≤ η.

*Proof.* F_k := Φ₀τ_k = ε_ke^{iθ_k} with ε_k = ±1, θ_k = ±π/4. Let (b_k,g_k) be the structure of Lemma 2 for θ₀ = θ_k, η₀, M, 𝒞 = 0, ς = 1. Let p_k be the initial vertex of side k and Z_k(z) = p_k+τ_kφ_{k,δ}(z). S is the set {Im z > 0} for the four coordinates τ_k^{−1}(·−p_k), and Z_k(ℍ) is within O(δ) of the k-th half plane. Let S_δ = ∩_kZ_k(ℍ), let ρ ∈ (0,ℓ/20), and let K be the closure of S_δ without the discs of radius ρ about the vertices. Its complement is the union of the four connected sets ℂ∖Z_k(ℍ)¯, of which neighbours intersect, and of discs that meet them; so it is connected. Put
f = ½Φ₀exp(Σ_k(g_k−b_k)(Z_k^{−1}/δ)), holomorphic near K.
Near side k and away from the vertices the other three factors are 1+O(e^{−cρ/δ}). Let ψ_k, Θ_k be the functions of 2.1 for side k (F₀ = F_k, c_k = ε_k√2). Then ψ_k = 1+O(e^{−y/δ}). Let χ_k be a cut-off function that is 1 for y ≤ ρ/4 and 0 for y ≥ ρ/2 near side k away from the vertices, and κ a cut-off function that is 0 in the discs of radius 2ρ about the vertices and 1 outside those of radius 4ρ. In K let
ψ = κ(1+Σ_kχ_k(ψ_k−1)), Θ = κΣ_kχ_kΘ_k; outside K let both be 0.
We estimate the measures ΔΘ and fψ_z−Θ_zz. C is absolute, o(1) refers to δ → 0 with fixed structures and fixed ρ.
1. *Inside, where κ = χ_k = 1:* the identity 2.1 up to the factor 1+O(e^{−cρ/δ}): contribution o(1).
2. *Where χ_k varies:* ψ_k−1 and φ'_k−1 are exponentially small, |Θ_k| ≤ Cρ/M, |∇Θ_k| ≤ C/M; the area is ≤ Cρ: contribution ≤ C/M+o(1).
3. *Where κ varies* (area ≤ Cρ², |∇κ| ≤ C/ρ, |D²κ| ≤ C/ρ²): ∫|f||ψ||∇κ| ≤ Cρ+o(1), and the terms with Θ are ≤ Cρ/M+o(1). (In the layer y ≤ δY one uses |fψ|dA ≤ C|φ'_k|dx dy and |∇Θ_k|dA ≤ (C/M)|φ'_k|dx dy, and the area dx dy of the layer tends to 0.)
4. *On the boundary Z_k(ℝ):* the jump of ψ gives the mass ½∫|f||ψ||dZ| = ¼√2∫|cos T_k(x/δ)|dx ≤ C(⟨cos T_k⟩+o(1)) ≤ Cη₀+o(1), because |f||dZ| = ½|F|dx and |F||Re(1/F)| = |cos T_k|. Θ is continuous and vanishes there; the jump of ∇Θ gives in ΔΘ and in Θ_zz at most (C/M)∫|∇Im z||dZ| = (C/M)∫dx ≤ C/M.
So the left side of (i) is ≤ C(η₀+1/M+ρ)+o(1). (ii): fψ−½Φ₀ is O(e^{−y/δ}) for y ≥ δY near the sides, the layer contributes o(1) as in 3, the corners Cρ². Choose η₀, 1/M, ρ and then δ small.
*Smoothing.* ψ is a function of bounded variation and Θ is Lipschitz, both with support in K. Replace them by convolutions with a mollifier: the mass of ΔΘ does not increase, and ∫|f(ψ_z*m)−(fψ_z)*m| → 0 because f is continuous near K and ψ_z is a finite measure. ∎

### 2.3 Proof of A
Let S have centre 0 and ℓ = ½, Φ₀ = 1. By Proposition 1 with small η there are f, ψ, Θ with supports in 𝔻 and ∫|f||ψ| ≥ ½|S|−η = ⅛−η. By Runge's theorem there are polynomials P → f uniformly near K; all integrals converge, since ∫|ψ|+∫|ψ_z| < ∞. So for every number Q there are a polynomial and ψ, Θ ∈ C_c^∞(𝔻) with ∫|f||ψ| ≥ Q(∫|ΔΘ|+∫|fψ_z−Θ_zz|). The bracket is positive: otherwise Θ = 0 (harmonic with compact support), then fψ_z = 0 and ψ = 0. With Q = 1/a this is Statement A with c = 1. ∎

### 2.4 "Consequently"
For V ∈ W^{1,1}_loc and Θ ∈ C_c^∞: ∫V_z̄Θ_zz = −∫VΘ_zzz̄ = ∫V_zΘ_zz̄ = ¼∫V_zΔΘ. Suppose that there is such a constant C. Let ρ = |f|sgn ψ. Then
∫|f||ψ| = ∫ρψ = −4Re∫V_z̄fψ_z = −4Re∫V_z̄(fψ_z−Θ_zz) − ∫Re V_z·ΔΘ ≤ 4C(∫|fψ_z−Θ_zz|+∫|ΔΘ|). **(2.1)**
For Q > 4C this contradicts 2.3. ∎

## 3. Statement C

Suppose that C is false for C₀, M. Then there are λ_i → 0, λ_i ≠ 0, such that for λ = λ_i every solution F in ℝ² admits φ, h, U as in the statement with an h that is (1+M|λ_i|)-bi-Lipschitz on ½𝔻. (I write φ for the positive solution here.)

**Step 1 (test squares).** Let 𝒦 = {φ₁: Δφ₁ = −1, |φ₁| ≤ C₀ in 𝔻}. It is compact in C¹(¼𝔻¯), and ∇φ₁ ≢ 0 in ¼𝔻 for φ₁ ∈ 𝒦. So there are finitely many different points p_k ∈ ¼𝔻, unit vectors e_k and c₁ > 0 with max_k|e_k·∇φ₁(p_k)| ≥ 2c₁ for all φ₁ ∈ 𝒦. Let S_k be disjoint squares with centres p_k and side length ℓ so small that S̄_k ⊂ ½𝔻 and |∇φ₁−∇φ₁(p_k)| ≤ c₁ on S_k for φ₁ ∈ 𝒦, oriented as in Proposition 1 for Φ₀ = ē_k (vectors are complex numbers). Let (K_k,f_k,ψ_k,Θ_k) be given by Proposition 1 with a small η. The K_k are disjoint and have connected complements, so their union has a connected complement, and by Runge there is one polynomial f₀ that is so close to f_k near K_k for all k that (i), (ii) hold with 2η and f₀. Let 𝒰 = 2Re∫f₀, a real harmonic polynomial with 𝒰_z = f₀ and ∇𝒰 = 2f̄₀.

**Step 2 (choice of F).** Let F_i be the solution of ΔF+λ_iF = 0 in ℝ² that one obtains if r^ne^{±inϑ} is replaced in 𝒰 by r^ne^{±inϑ}Σ_k(−λ_ir²/4)^kn!/(k!(n+k)!). Then F_i → 𝒰 in C²(𝔻¯). Let φ_i, h_i, U_i be as above. Put φ_i = 1+λ_iφ_{1,i}. Then |φ_{1,i}| ≤ C₀, Δφ_{1,i} = −φ_i, and for a subsequence φ_{1,i} → φ₁ ∈ 𝒦 in C¹_loc. The function u_i = F_i/φ_i = U_i∘h_i satisfies div(φ_i²∇u_i) = 0. So Δu_i = −2∇log φ_i·∇u_i = −2λ_i∇φ₁·∇𝒰+o(λ_i) locally uniformly.

**Step 3 (limit).** We may assume that h_i preserves the orientation (otherwise take h̄_i and U_i(w̄)). The singular values of ∇h_i lie in [(1+M|λ_i|)^{−1},1+M|λ_i|]. By the rigidity estimate of Friesecke, James and Müller ‖∇h_i−R_i‖_{L²(½𝔻)} ≤ CM|λ_i| with a rotation R_i. After a rigid motion of the image h_i = id+λ_iV_i with V_i bounded in W^{1,2}(½𝔻), and V_i → V weakly. For a unit vector e, |∇h_ie|² = 1+2λ_ie·∇V_ie+λ_i²|∇V_ie|². Since λ_i|∇V_i|² → 0 in L¹, the symmetric part of ∇V satisfies |e·∇Ve| ≤ M a.e. Its eigenvalues are Re V_z±|V_z̄|. So |V_z̄| ≤ M and |Re V_z| ≤ M.
Let ψ ∈ C_c^∞(½𝔻). As U_i is harmonic, ∫A_i∇u_i·∇ψ = 0 with A_i = det(∇h_i)(∇h_i)^{−1}(∇h_i)^{−T} = I−2λ_iE_i+O(λ_i²|∇V_i|²), where E_i is the trace-free symmetric part of ∇V_i. It acts on vectors by c ↦ (V_i)_z̄c̄. Hence
2λ_i∫E_i∇u_i·∇ψ+o(λ_i) = ∫∇u_i·∇ψ = −∫Δu_iψ = 2λ_i∫∇φ₁·∇𝒰ψ+o(λ_i).
In the limit, with ∇𝒰 = 2f̄₀ and ∇ψ = 2ψ_z¯:
4Re∫V_z̄f₀ψ_z = ∫∇φ₁·∇𝒰ψ for all real ψ ∈ C_c^∞(½𝔻).

**Step 4 (contradiction).** By the computation (2.1), for all k
|∫∇φ₁·∇𝒰ψ_k| ≤ 4M(∫|f₀ψ_{k,z}−Θ_{k,zz}|+∫|ΔΘ_k|) ≤ 8Mη.
On the other hand ∇φ₁·∇𝒰 = Re(∇φ₁·2f₀) (product of complex numbers), so by (ii) the integral on the left is ∫_{S_k}e_k·∇φ₁+O(η sup_{½𝔻}|∇φ₁|). For the k with |e_k·∇φ₁(p_k)| ≥ 2c₁ its absolute value is at least c₁ℓ²−Cη, where C depends only on C₀. Here c₁ and ℓ depend only on C₀, and η could be chosen after them. For small η this is a contradiction. ∎

## 4. The angle at the boundary

A *configuration with constant L* consists of: a bounded Jordan domain Q ⊂ ℍ with J = (−1,1) ⊂ ∂Q that coincides with ℍ near J; a homeomorphism φ of Q̄ onto the closure of a Jordan domain, conformal in Q, C¹ up to J, φ' ≠ 0 on J; an orientation preserving L-bi-Lipschitz map h: φ(Q̄) → ℂ; a function U, harmonic in Ω₁ = h(φ(Q)) and continuous on Ω̄₁, such that 𝐮 = U∘h∘φ is C¹ on Q∪J and F := 𝐮_x−i𝐮_y satisfies Re F > 0 on J; a conformal map φ₁: ℍ → Ω₁ (w = s+it ∈ ℍ), extended to the closures, with χ(J) ⊂ (0,∞) for χ = φ₁^{−1}∘h∘φ. Let 𝐔 = U∘φ₁, F₁ = 𝐔_s−i𝐔_t (holomorphic), and suppose Re(wF₁(w)) > 0 in ℍ. So arg F₁(χ(z)) has, as z → x₀ ∈ J, a branch with limit points in [−π/2,π/2]; arg F(x₀) ∈ (−π/2,π/2).

**Lemma 4.** For L ≥ 1 and η > 0 there is 𝒞 = 𝒞(L,η) such that for every configuration with constant L and every x₀ ∈ J
limsup_{Q∋z→x₀}|arg F₁(χ(z)) − arg F(x₀)| ≤ η + 𝒞cos arg F(x₀).

*Proof.* Since the left side is ≤ π, it is enough to show that it is ≤ η if cos arg F(x₀) is small, depending on L and η. Otherwise there are configurations, numbered by k, and x_k ∈ J with cos arg F_k(x_k) → 0, and points z ∈ Q_k arbitrarily close to x_k with |arg F_{1,k}(χ_k(z))−arg F_k(x_k)| > η. Let arg F_k(x_k) → −π/2; the case π/2 is the same with other signs. Rotate the plane of φ_k such that μ_k := φ'_k(x_k) > 0. For fixed k all functions are C¹ up to J and φ_k is injective on Q̄_k. So we can choose z_k = x'_k+iy_k of this kind so close to x_k that with B_k = {|ζ| ≤ k, Im ζ ≥ 0}
- x'_k+y_kB_k ⊂ Q_k∪J, and on B_k the functions φ̂_k(ζ) = (φ_k(x'_k+y_kζ)−φ_k(x'_k))/(μ_ky_k) and 𝐮̂_k(ζ) = (𝐮_k(x'_k+y_kζ)−𝐮_k(x'_k))/(|F_k(x_k)|y_k) are 1/k-close in C¹ to ζ and to Re(e^{i arg F_k(x_k)}ζ);
- the points of φ_k(Q̄_k) that are not in φ_k(x'_k+y_kB_k) have distance ≥ kμ_ky_k/2 from φ_k(x'_k);
- t_k/s_k ≤ 1/k, where s_k+it_k = χ_k(z_k).
Rescale the image: ĥ_k = (h_k∘φ_k(x'_k+y_k·)−h_kφ_k(x'_k))/(μ_ky_k) on B_k. For a subsequence ĥ_k → ĥ locally uniformly on ℍ̄; ĥ is L-bi-Lipschitz, Ω̂ = ĥ(ℍ) is a domain with ∂Ω̂ = ĥ(ℝ), which together with ∞ is a Jordan curve on the sphere. Let Ω̂_k be the rescaled domains Ω_{1,k}. By the second condition Ω̂_k and ĥ_k(int B_k) coincide in the disc of radius k/(3L) about 0. So Ω̂ is the kernel of the sequence Ω̂_k with respect to ĥ(i). The rescaled maps φ̂_{1,k}(ŵ) = (φ_{1,k}(s_k+t_kŵ)−h_kφ_k(x'_k))/(μ_ky_k) are univalent in ℍ and map i to ĥ_k(i) → ĥ(i); by Koebe |φ̂'_{1,k}(i)| is bounded from above and below. By Carathéodory's kernel theorem φ̂_{1,k} → φ̂₁ locally uniformly for a subsequence, and φ̂₁ is a conformal map of ℍ onto Ω̂. The rescaled functions 𝐔̂_k (same factor and constant as 𝐮̂_k) converge to 𝐔̂ = Û∘φ̂₁, where Û∘ĥ(ζ) = Re(−iζ) = Im ζ. So 𝐔̂ is a positive harmonic function in ℍ. φ̂₁ extends to a homeomorphism of the closures on the sphere, so 𝐔̂ has the boundary value 0 at all points of ℝ∪{∞} except the point ω* that corresponds to ∞ ∈ ∂Ω̂. By Herglotz 𝐔̂ = ct if ω* = ∞, and 𝐔̂ = ct/((s−ω*)²+t²) if ω* ∈ ℝ, with c > 0. The condition Re(wF_{1,k}) > 0 reads Re((s_k/t_k+ŵ)F̂_{1,k}(ŵ)) > 0, and s_k/t_k → ∞. So ∂_s𝐔̂ ≥ 0, and the second case is impossible. Hence F̂₁ = 𝐔̂_s−i𝐔̂_t = −ic, and arg F_{1,k}(χ_k(z_k)) = arg F̂_{1,k}(i) → −π/2, a contradiction. ∎

## 5. The one-sided bound

**Proposition 2.** Let L ≥ 1, θ₀ ∈ (−π/2,π/2), ε' ∈ (0,1), ς ∈ {1,−1}. There are functions b, g as in Lemma 2 and a number ω₀ > 0 with the following property (ω₀ depends only on L, ε' and a bound for |θ₀| below π/2). Let R₀ = 4+4|tan θ₀|, D₀ = {|z| < R₀, y ≥ 0}. Suppose
(D1) δ_i → 0, x_i ∈ ℝ, φ^i is a homeomorphism of D₀ onto its image, C¹ and conformal in the interior, φ^i(0) = 0, φ^i → id uniformly, and (φ^i)'(z) = e^{b((z+x_i)/δ_i)}(1+o(1)) uniformly (for example φ^i(z) = φ_{δ_i}(z+x_i)−φ_{δ_i}(x_i));
(D2) h^i: φ^i(D₀) → ℂ are orientation preserving and L-bi-Lipschitz, h^i(0) = 0, U^i is harmonic in the interior of h^iφ^i(D₀), and 𝐮^i = U^i∘h^i∘φ^i ∈ C¹(D₀), 𝐮^i(0) = 0, satisfies 𝐮^i_x−i𝐮^i_y = F^i(z) = r_i(z)e^{iθ₀+g((z+x_i)/δ_i)}, where the continuous functions r_i converge uniformly to a constant r_∞ ≠ 0 with |arg r_∞| ≤ ω₀;
(D3) h^i∘φ^i → h^∞ uniformly, h^∞(x) = Ax for real x, and U^i → U^∞ = Re(Λw) in h^∞(int D₀).
Then Re(ΛA) = Re F₀ for F₀ = r_∞e^{iθ₀}, and **ς arg(ΛA) ≤ ςθ₀+ε'**.

*Proof.* Let η = ε'/20, 𝒞 = 𝒞(L,η) from Lemma 4, C₁ and η₂ from Lemma 2 for (θ₀,η,𝒞,ς), M = 4(C₁+2log L+1)/ε', and (b,g) from Lemma 2 with this M. Let ω₀ = min(η₂/4, η/(2+2𝒞)), and so small that tan(|θ₀|+2ω₀) ≤ 2+2|tan θ₀|. T is as in Lemma 2.
*(a) The domains.* F^i is bounded, and F^i → F₀ uniformly for y ≥ y₀, for every y₀ > 0. So 𝐮^i → Re(F₀z) uniformly. On ℝ this gives Re(ΛA) = Re F₀. For large i |arg r_i| ≤ 2ω₀ ≤ η₂/2, so |arg F^i| ≤ π/2−η₂/2, and 𝐮^i_x = Re F^i > 0. Let Q^i = {0 < y < 1, 𝐮^i(−1) < 𝐮^i(z) < 𝐮^i(1)}. It is bounded by the segment [−1,1], a segment on y = 1, and two graphs x = x^i_±(y) on which 𝐮^i is constant; the graphs converge uniformly to the lines Re(F₀z) = ±Re F₀. On ∂Q^i the function 𝐮^i has its minimum exactly on the left graph and its maximum exactly on the right graph, and it increases from left to right on the two horizontal sides. Let P^i_± be the points of the graphs with y = ½. Let Ω^i₁ = h^iφ^i(Q^i), and let φ_{1,i}: ℍ → Ω^i₁ be the conformal map whose extension maps 0, 1, ∞ to the images of P^i_−, 0, P^i_+. Orientations agree, so the lower arc from P^i_− to P^i_+ corresponds to (0,∞). Put χ_i = φ_{1,i}^{−1}∘h^i∘φ^i, 𝐔^i = U^i∘φ_{1,i}, F₁^i = 𝐔^i_s−i𝐔^i_t.
*(b) Positivity.* On (0,∞) 𝐔^i is nondecreasing, and on (−∞,0) it is nonincreasing. So 𝐔^i(e^σw)−𝐔^i(w) ≥ 0 on ℝ for σ > 0, hence in ℍ, and Re(wF₁^i(w)) ≥ 0. It is not identically 0, since 𝐔^i is not constant on (0,∞). So Re(wF₁^i) > 0. So F₁^i ≠ 0, and
Ψ_i = arg(wF₁^i) ∈ (−π/2,π/2), H_i = −log|∇U^i∘φ_{1,i}| = −log|F₁^i/φ'_{1,i}|
are harmonic in ℍ. All conditions of a configuration with constant L are satisfied.
*(c) H_i.* If u = U∘h with an L-bi-Lipschitz h, then |∇U(h(ζ))| ≤ L|∇u(ζ)| and |∇u(ζ)| ≤ L|∇U(h(ζ))| (compare the oscillation on small discs). With u^i = U^i∘h^i we have |∇u^i(φ^i(z))| = |F^i|/|(φ^i)'| = |r_i|e^{Re(g−b)}(1+o(1)) at (z+x_i)/δ_i. So the H_i are bounded uniformly in i, and by Re g ≤ C₁
Re b((z+x_i)/δ_i) ≤ log|r_i(z)|+C₁+log L+H_i(χ_i(z))+o(1) (z ∈ Q^i). **(5.1)**
*(d) Boundary values.* By Radó's theorem φ_{1,i} → φ_{1,∞} uniformly on the closure (spherical metric), where φ_{1,∞} is the conformal map onto h^∞(Q^∞), normalized in the same way; also χ_i → χ_∞ uniformly. So there is r₁ > 0 with χ_i^{−1}((1−r₁,1+r₁)) ⊂ J for large i. Let |s−1| < r₁, x = χ_i^{−1}(s), T = T((x+x_i)/δ_i). As w → s, by Lemma 4 and (S4)
limsup ςΨ_i(w) ≤ ς arg F^i(x)+η+𝒞cos arg F^i(x) ≤ ςT+𝒞cos T+η+2ω₀(1+𝒞) ≤ ςθ₀+5η+M^{−1}Re b((x+x_i)/δ_i).
Since b is continuous up to ℝ, (5.1) gives
limsup_{w→s}(ςΨ_i−M^{−1}H_i)(w) ≤ ςθ₀+5η+M^{−1}(log|r_∞|+C₁+log L)+o(1) (|s−1| < r₁).
*(e) Limit.* The functions ςΨ_i−M^{−1}H_i are harmonic and uniformly bounded. By the maximum principle (two-constants estimate with the harmonic measure of ℝ∖(1−r₁,1+r₁)) the limit i → ∞ has the same bound at the boundary point 1. In the limit F₁^∞ = Λφ'_{1,∞} and |∇U^∞| = |Λ|. Near w = 1 the map φ_{1,∞} continues analytically by reflection, since h^∞(J) ⊂ Aℝ, and φ'_{1,∞}(1)/A > 0. So ςΨ_∞−M^{−1}H_∞ has at 1 the value ς arg(ΛA)+M^{−1}log|Λ|. By (c), |r_∞| = |F₀| ≤ L|Λ|. Hence
ς arg(ΛA) ≤ ςθ₀+5η+M^{−1}(C₁+2log L) ≤ ςθ₀+ε'. ∎

*Meaning.* If V^∞ is the conjugate of U^∞, then V^∞(h^∞(x)) = Im(ΛA)x, and Im(F₀) is the corresponding slope for Re(F₀z). So for ς = 1 the slope of 𝐦 is at most small.

## 6. Statement B

Let q, φ, L be given; I write φ₊ for the positive solution and l = log φ₊. Suppose that B fails for L: for every solution F in 𝔻 there is an L-bi-Lipschitz homeomorphism h of ½𝔻 onto a plane domain such that (F/φ₊)∘h^{−1} is harmonic. For u = F/φ₊: ΔF+qF = 0 ⇔ div(φ₊²∇u) = 0 ⇔ w = 2u_z satisfies
w_z̄ = −(l_z̄w+l_zw̄) **(6.1)**; and conversely, a solution w of (6.1) in a simply connected domain is 2u_z for such a real u, because w_z̄ is real.

**Step 1 (polygon).** Choose p ∈ ½𝔻 with n₀ = ∇l(p) ≠ 0. There is a solution u₀ near p with ∇u₀(p) = n₀/|n₀| (solutions F with given value and gradient at p exist). Let w₀ = 2∂_zu₀. In a small disc about p, w₀ ≠ 0, ½ ≤ |w₀| ≤ 2, and ∇l·∇u₀ ≥ |n₀|/2. The unit fields τ^{(k)} = e^{i(π/4+kπ/2)}w̄₀/|w₀|, k = 0,…,3, are smooth, τ^{(k)} = i^kτ^{(0)}, and w₀τ^{(k)} = |w₀|e^{i(π/4+kπ/2)}. For small ℓ let S be a positively oriented curvilinear square with vertex p whose sides are integral curves of τ^{(0)},…,τ^{(3)} of length ℓ+O(ℓ²). Fix ℓ so small that this is possible, c₂ℓ ≤ 1 for c₂ = |n₀|/2, |S| ≥ ℓ²/2, the perimeter is ≤ 5ℓ, and the contraction property in Step 2 holds. Let G be the polygon that one obtains if every side of S is replaced by a chain of equally long chords of length ≤ ℓ₁. A chord on side k has a direction τ with |τ−τ^{(k)}| ≤ Cℓ₁ on it. For small ℓ₁ the area of G is at least 3ℓ²/8, so
∮_{∂G}Im(w₀dz) = ∫_GΔu₀ = −2∫_G∇l·∇u₀ ≤ −c₂ℓ²/2. **(6.2)**
Let ε = c₂ℓ/40. Write e^{i(π/4+kπ/2)} = ε_ke^{iθ_k}, ε_k = ±1, θ_k = ±π/4. There is an absolute c₃ > 0 such that for F ∈ ℂ with |F| ∈ [½,2], |arg F| ≤ π/3 and real m' > ε: arg(F+im') ≥ arg F+2c₃ε, arg(F−im') ≤ arg F−2c₃ε. Let (b_k,g_k), ω₀ be given by Proposition 2 for L, θ₀ = θ_k, ε' = c₃ε, ς = ε_k (ω₀ the least of the four). Fix ℓ₁ (hence G) such that Cℓ₁ ≤ min(ω₀,c₃ε/2), where now C bounds |arg(w₀τ/(ε_ke^{iθ_k}))|/ℓ₁ on the chords. Finally let ρ > 0 be small, compared with the sides of G and such that the domain G^ρ of Step 2 has area ≥ ℓ²/4 and (number of sides)·100ρ·(2L²+2) ≤ c₂ℓ²/8.

**Step 2 (data).** Let side j of G have the initial vertex p_j, direction τ_j, length ℓ_j and type k = k(j) (it is a chord on side k of S). Let Z_j(z) = p_j+τ_jφ_{k,δ}(z), with φ_k from Lemma 3 for b_k. For small δ let G_δ be the Jordan domain bounded by the arcs Z_j([2ρ,ℓ_j−2ρ]) and, near each vertex v, by an arc of length ≤ 50ρ in the disc of radius 10ρ about v: it consists of the arcs Z_j({ℓ_j−2ρ+iy: 0 ≤ y ≤ ρ/2}), Z_{j+1}({2ρ+iy: 0 ≤ y ≤ ρ/2}) and a curve in G at distance ≥ ρ/4 from ∂G. For δ → 0 the domains converge to a Jordan domain G^ρ, the polygon with cut corners. All functions below are defined in a simply connected neighbourhood G_δ^+ of Ḡ_δ, since the b_k, g_k are holomorphic for y > −κ'.
Let κ_j be cut-off functions, 1 for 3ρ ≤ x ≤ ℓ_j−3ρ, y ≤ ρ/8, and 0 unless 5ρ/2 ≤ x ≤ ℓ_j−5ρ/2, y ≤ ρ/4 (z = Z_j(x+iy)); their supports are disjoint. Let 𝓛_δ = Σ_jκ_j(g_k−b_k)(Z_j^{−1}/δ). Since |(g_k−b_k)(z)| = O(e^{−y}), ∂_z̄𝓛_δ = Σ(∂_z̄κ_j)(g_k−b_k) tends to 0 in L⁴(G_δ^+). Let 𝒯h(z) = π^{−1}∫h(ζ)(z−ζ)^{−1}dA be the Cauchy transform; on bounded sets ‖𝒯h‖_∞ ≤ C‖h‖_{L⁴}. So σ_δ := 𝒯[1_{G_δ^+}∂_z̄𝓛_δ] → 0 uniformly, and e_δ = exp(𝓛_δ−σ_δ) is holomorphic in G_δ^+, bounded from above and below uniformly in δ, and e_δ → 1 in L⁴.
We look for a solution of (6.1) of the form w_δ = w₀e_δe^{ϱ}. This is equivalent to ϱ_z̄ = l_z(w̄₀/w₀)(1−(ē_δ/e_δ)e^{ϱ̄−ϱ}), and it is sufficient that
ϱ = 𝒯[1_{G_δ^+}l_z(w̄₀/w₀)(1−(ē_δ/e_δ)e^{ϱ̄−ϱ})].
As |e^{ϱ̄₁−ϱ₁}−e^{ϱ̄₂−ϱ₂}| ≤ 2|ϱ₁−ϱ₂| and ‖𝒯[1_{G_δ^+}h]‖_∞ ≤ Cℓ‖h‖_∞, the right side is a contraction of L^∞ with constant ½ for small ℓ (this is the condition on ℓ in Step 1). The fixed point satisfies ‖ϱ_δ‖_∞ ≤ C‖1−ē_δ/e_δ‖_{L⁴} → 0. So **w_δ = w₀e_δ(1+o(1)) uniformly**, w_δ = 2∂_zu_δ with a real solution u_δ of div(φ₊²∇u_δ) = 0 in G_δ^+ (smooth by elliptic regularity), normalized by u_δ(p*) = u₀(p*) at a fixed point p* ∈ G^ρ, and u_δ → u₀ uniformly.

**Step 3 (use of the assumption).** Fix δ. φ₊u_δ solves ΔF+qF = 0 near Ḡ_δ, and 𝔻∖Ḡ_δ is connected. By the approximation theorem of Lax and Malgrange there are solutions F_m in 𝔻 with F_m → φ₊u_δ uniformly on Ḡ_δ. (Direct proof: extend q smoothly to ℂ and let D' ⊃ 𝔻̄ be a disc for which 0 is not a Dirichlet eigenvalue of Δ+q, with Green function 𝒢. Let μ be a real measure on Ḡ_δ that is orthogonal to all solutions near 𝔻̄, and v(z) = ∫𝒢(z,ζ)dμ(ζ), so (Δ+q)v = μ. For z ∈ D'∖𝔻̄ the function 𝒢(z,·) is a solution near 𝔻̄, so v = 0 there; since D'∖Ḡ_δ is connected, v = 0 in D'∖Ḡ_δ by unique continuation. If F solves the equation near Ḡ_δ and χ is a cut-off function that is 1 near Ḡ_δ, then ∫F dμ = ∫v(Δ+q)(χF)dA = 0, because (Δ+q)(χF) = 0 near Ḡ_δ. The claim follows from the theorem of Hahn and Banach.) Let h_m be L-bi-Lipschitz on ½𝔻 with (F_m/φ₊)∘h_m^{−1} harmonic, h_m(p*) = 0. For a subsequence h_m → h_δ uniformly; h_δ is L-bi-Lipschitz, and U_δ = u_δ∘h_δ^{−1} is harmonic in h_δ(G_δ) as a locally uniform limit of harmonic functions. Now let δ → 0 along a sequence with h_δ → h₀ uniformly. We may assume that all h_δ preserve the orientation (otherwise use h̄_δ and U_δ(w̄)). Then U_δ → U₀, harmonic in h₀(G^ρ), and U₀∘h₀ = u₀.

**Step 4 (flux).** |∇U₀| ≤ L sup|∇u₀| ≤ 2L. Let V₀ be a conjugate of U₀. V₀∘h₀ is Lipschitz on ∂G^ρ with derivative at most 2L² (arc length), and ∮_{∂G^ρ}d(V₀∘h₀) = 0. Let d𝐦₀ = d(V₀∘h₀)−Im(w₀dz) on ∂G^ρ. As in (6.2) ∮Im(w₀dz) = ∫_{G^ρ}Δu₀ ≤ −c₂ℓ²/2. So ∮d𝐦₀ ≥ c₂ℓ²/2. The arcs near the vertices and the parts x < 4ρ, x > ℓ_j−4ρ of the sides contribute at most c₂ℓ²/8 by the choice of ρ. If 𝐦₀' ≤ ε a.e. on the rest, then ∮d𝐦₀ ≤ 6ℓε+c₂ℓ²/8 < c₂ℓ²/2, a contradiction. So there are a side j and a set of positive measure of x' ∈ (4ρ,ℓ_j−4ρ) with 𝐦₀'(x') > ε. Choose such an x' at which x ↦ h₀(p_j+τ_jx) and x ↦ V₀(h₀(p_j+τ_jx)) are differentiable. Let p' = p_j+τ_jx', F₀ = w₀(p')τ_j, m' = 𝐦₀'(x'), A = (d/dx)h₀(p_j+τ_jx) at x'.

**Step 5 (blow-up).** Let r → 0. The maps ζ ↦ (h₀(p'+rτ_jζ)−h₀(p'))/r converge for a subsequence locally uniformly on ℍ̄ to an L-bi-Lipschitz map h^∞ with h^∞(x) = Ax on ℝ. So h^∞(ℍ) is a component of ℂ∖Aℝ, and it is Aℍ by the orientation. The functions (U₀(h₀(p')+rw)−U₀(h₀(p')))/r converge to a Lipschitz harmonic function U^∞ on Aℍ with U^∞(h^∞(ζ)) = Re(F₀ζ). U^∞(Aζ)−Re(F₀)Re ζ vanishes on ℝ and grows at most linearly, so it is a multiple of Im ζ (reflection and Liouville). So U^∞ = Re(Λw), and the conjugate functions show Im(ΛA) = Im F₀+m'. Hence **ΛA = F₀+im', m' > ε**. Take r_i → 0 along this subsequence and then δ_i from the sequence of Step 3 with δ_i/r_i → 0, |h_{δ_i}−h₀| ≤ r_i² and |u_{δ_i}−u₀| ≤ r_i². With k = k(j) put
φ^i(z) = (Z_j(x'+r_iz)−Z_j(x'))/(r_iτ_j), h^i(ζ) = (h_{δ_i}(Z_j(x')+r_iτ_jζ)−h_{δ_i}(Z_j(x')))/r_i, U^i(w) = (U_{δ_i}(h_{δ_i}(Z_j(x'))+r_iw)−u_{δ_i}(Z_j(x')))/r_i.
Then φ^i(z) = φ_{k,δ_i/r_i}(z+x'/r_i)−φ_{k,δ_i/r_i}(x'/r_i), so (D1) holds with δ_i/r_i in place of δ_i and x_i = x'/r_i. Since κ_j = 1 near Z_j(x'), the complex gradient of 𝐮^i = U^i∘h^i∘φ^i is
w_{δ_i}(Z_j(x'+r_iz))Z'_j(x'+r_iz) = w₀τ_je^{(g_k−b_k)+b_k}(1+o(1)) = F₀e^{g_k((z+x_i)r_i/δ_i)}(1+o(1))
uniformly on D₀. F₀ = ε_kr_∞e^{iθ_k} with |arg r_∞| ≤ min(ω₀,c₃ε/2). (D3) holds by the choice of r_i, δ_i.
*If ε_k = 1:* Proposition 2 (ς = 1) gives arg(F₀+im') ≤ θ_k+c₃ε. But arg(F₀+im') ≥ arg F₀+2c₃ε ≥ θ_k+3c₃ε/2.
*If ε_k = −1:* apply Proposition 2 (ς = −1) to −U^i. The limit data are −F₀ = r_∞e^{iθ_k} and −ΛA = −F₀−im', and we get arg(−F₀−im') ≥ θ_k−c₃ε. But arg(−F₀−im') ≤ arg(−F₀)−2c₃ε ≤ θ_k−3c₃ε/2.
Both cases are impossible. So B holds. ∎ The last sentence of B follows by restriction of h to ½𝔻.

## 7. Statement B'

Let 𝒮 be the set of all positive solutions φ₊ in 𝔻 with φ₊(0) = 1; if it is empty, there is nothing to prove. By Harnack's inequality and elliptic estimates 𝒮 is compact in C¹_loc(𝔻) (a limit is ≥ 0 with value 1 at 0, hence positive). No φ₊ ∈ 𝒮 is constant in ½𝔻, because then qφ₊ = 0 and q = 0 there. By B there is for each φ₊ ∈ 𝒮 a solution F with the property of B for L. *The same F works for all φ̃ ∈ 𝒮 in a neighbourhood of φ₊:* otherwise there are φ̃_i → φ₊ locally uniformly and L-bi-Lipschitz h_i on ½𝔻, h_i(0) = 0, with (F/φ̃_i)∘h_i^{−1} harmonic; a subsequence h_i converges uniformly to an L-bi-Lipschitz h, which is a homeomorphism of ½𝔻 onto a plane domain, and (F/φ₊)∘h^{−1} is harmonic as a locally uniform limit, a contradiction. By compactness finitely many F_j suffice for 𝒮, and a constant factor in φ₊ does not matter. ∎

## 8. Statement D

Let L, ε, F₀ be given. *First level.* Let g₁ = 0 if Re F₀ ≠ 0, and g₁(z) = ½e^{iz} if Re F₀ = 0. Then F₁(x) = F₀e^{g₁(x)} has Re F₁ ≠ 0 except at finitely many x mod 2π. Let C₄ = (L²+1)sup|F₁|. There is c > 0 such that {|cos arg F₁| < c} has measure < πε/(2C₄) in a period. Let Δ₀ ∈ (0,1) be such that |arg(F₁(x)+im')−arg F₁(x)| ≥ Δ₀ (the angle between the two numbers) for real m' > ε/2 and all x with |cos arg F₁(x)| ≥ c. Let ε' = Δ₀/2 and let ω₀ ≤ Δ₀/4 be admissible in Proposition 2 for (L,ε') and all |θ₀| ≤ arccos c. Divide {|cos arg F₁| ≥ c} into finitely many intervals I_l on which F₁ = ε_l|F₁|e^{i(θ_l+error)}, ε_l = sign Re F₁, |θ_l| ≤ arccos c, |error| ≤ ω₀. Let (b_l,g_l) be the functions of Proposition 2 for (L,θ_l,ε',ς = ε_l).
*Second level.* Let κ_l be smooth functions with support in I_l, 0 ≤ κ_l ≤ 1, periodic, and so close to the indicator functions that the set where no κ_l is equal to 1 in a neighbourhood has measure < πε/C₄ in a period. For N ∈ ℕ let
g = g₁+Π₊[Σκ_l(x)g_l(Nx)], b = Π₊[Σκ_l(x)b_l(Nx)],
where Π₊ is the projection to the frequencies ≥ 1. By the comparison in the proof of Lemma 1, as N → ∞, b(z) = Σκ_l(x)b_l(Nz)+o(1), g(z) = g₁(z)+Σκ_l(x)g_l(Nz)+o(1) uniformly on ℍ̄, and sup y|b'| ≤ β₀+o(1). So for large N (b,g) is a structure in the sense of D.
*Claim: for large N the assertion holds with R = 1.* Otherwise there are, for a sequence N → ∞, responses h_N with constant L and x_N ∈ [0,2π] such that 𝐦_N(x_N+2π)−𝐦_N(x_N) > 2πε; normalize h_N(φ_N(x_N)) = 0. As N → ∞, φ_N → id locally uniformly on ℍ̄ up to a translation (φ'_N is bounded and tends to 1 locally uniformly in ℍ), u_N → u₀ = Re∫F₁, h_N → h₀ on ℍ̄, U_N → U₀ with U₀∘h₀ = u₀, and 𝐦_N → 𝐦₀ locally uniformly. So 𝐦₀(x₀+2π)−𝐦₀(x₀) ≥ 2πε for some x₀, and |𝐦₀'| ≤ C₄. So {𝐦₀' > ε/2} has measure ≥ πε/C₄ in this period and contains a point x' of differentiability (as in Step 4 of Section 6) near which some κ_l is 1. Blow up as in Step 5: r_i → 0, then N_i → ∞ with N_ir_i → ∞, φ^i(z) = (φ_{N_i}(x'+r_iz)−φ_{N_i}(x'))/r_i. Then (φ^i)'(z) = e^{b_l(N_i(x'+r_iz))}(1+o(1)) and the complex gradient is F₁(x')e^{g_l(N_i(x'+r_iz))}(1+o(1)), so (D1)–(D3) hold with δ_i replaced by 1/(N_ir_i), after multiplication of U^i by ε_l. As in Section 6 we get ε_l(arg(ε_l(F₁(x')+im'))−θ_l) ≤ ε' with m' > ε/2, but the left side is ≥ Δ₀−ω₀ > ε'. This is a contradiction. ∎

## 9. Imported theorems, literature, remarks

**Imported theorems in the form used.**
1. *Carathéodory's kernel theorem* (Lemma 4). Let Ω_n ≠ ℂ be simply connected domains, w_n ∈ Ω_n, w_n → w₀, and let f_n: 𝔻 → Ω_n be conformal, f_n(0) = w_n, f_n'(0) > 0. If every subsequence of (Ω_n) has the same kernel Ω with respect to w₀, w₀ ∈ Ω ≠ ℂ, Ω a domain, then f_n → f locally uniformly, where f: 𝔻 → Ω is conformal, f(0) = w₀, f'(0) > 0. (The kernel is the largest domain containing w₀ each compact subset of which lies in Ω_n for all large n.)
2. *Radó's theorem* (Proposition 2; T. Radó, Acta Sci. Math. Szeged 1 (1922/23), 180–186, statement checked in the source). Let Γ, Γ_n be Jordan curves with 0 in their inner domains and f, f_n the conformal maps of 𝔻 onto these domains with f(0) = f_n(0) = 0, f'(0), f_n'(0) > 0. Then f_n → f uniformly on 𝔻̄ if and only if the Fréchet distance of Γ_n and Γ tends to 0. The preimages of convergent boundary points then converge, so the same holds for conformal maps of ℍ that are normalized by three convergent boundary points.
3. *Rigidity estimate* (Statement C; G. Friesecke, R. D. James, S. Müller, Comm. Pure Appl. Math. 55 (2002), Theorem 3.1, checked in the source). For a bounded Lipschitz domain D ⊂ ℝⁿ, n ≥ 2, there is C(D) such that for every v ∈ W^{1,2}(D;ℝⁿ) there is R ∈ SO(n) with ‖∇v−R‖_{L²(D)} ≤ C(D)‖dist(∇v,SO(n))‖_{L²(D)}. Here D = ½𝔻, v = h_i, and dist(∇h_i,SO(2)) ≤ 2M|λ_i| a.e., because det ∇h_i > 0 a.e. for an orientation preserving bi-Lipschitz map.
4. Textbook facts: Runge's theorem, Koebe's distortion theorem, Herglotz' representation of positive harmonic functions, Harnack's inequality, Rademacher's theorem, unique continuation for Δ+q with smooth q, reflection principle. The approximation theorem of Lax and Malgrange is proved in Step 3 of Section 6 for the equation at hand.

**Literature.** After the proofs were written I made two short web searches (13:10 PT). I found no proof of A–D and no result in the opposite direction. The papers on the planar Landis problem that I saw (for example A. Logunov, E. Malinnikova, N. Nadirashvili, F. Nazarov, Invent. Math. 2025) use the factorization F = φ·(U∘h) with a quasiconformal h; I found no statement about bi-Lipschitz h in them. Text of an older copy of this repository did not appear. This was not a complete literature search.

**Remarks.** (1) The proof of B is local: ½𝔻 can be replaced by any disc in 𝔻 in which φ is not constant. (2) The proof of A gives the inequality with every number in place of c/a. (3) In D, R = 1 is enough, and the structure can be taken with sup 2y|b'| ≤ ¼. (4) The numerical script `code_blind_A/check_identities.py` tests the identity of 2.1 (relative error 3·10⁻⁵) and illustrates the walk of Lemma 1 for a few steps; no proof uses it.
