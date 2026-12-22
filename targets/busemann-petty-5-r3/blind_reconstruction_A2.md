Curated by Paata Ivanisvili

# Blind reconstruction A2: Theorems E, F, Proposition F′ (`blind_statements_A2.md`) and Theorem G with its Corollary (`blind_statements_A3.md`)

22 December 2026, times in PT. Start 14:18. First version with all proofs 14:30, without the hints; tests and literature search after that; final version 14:42. The proofs did not change after the first version, except for wording.

## 0. Verdicts

| Statement | Verdict | Level | Section |
|---|---|---|---|
| **Theorem E (a)**, with the bound for L = 0 | **VALID**, complete proof; it follows from an exact identity | 1 | 2 |
| **Theorem E (b)** | **VALID**, complete proof, exact identity; equality for a ball with a cap cut off and for its polar body | 1 | 2 |
| **Proposition F′** | **VALID**, complete proof; the proof works up to e^{0.00515} | 1 | 3 |
| **Theorem F** | **VALID**, complete proof; the proof works up to the factor 1.0019 | 1 | 4 |
| **Theorem G** | **VALID**, complete proof, all n ≥ 3 | 1 | 5 |
| **Corollary** | **VALID** | 1 | 5.8 |

No correction of the statements is needed. ε_n in Theorem G is not computed.

**Files read.** For this task: the rules, `blind_statements_A2.md` (md5 b20e34b0abf5afb711e172d15f7d71e6), `blind_statements_A3.md` (md5 083bec2845563cd476887649402fffb8), `constructor_A.md` of this folder (allowed; used: its Lemma 1, proved again below), and parts of the sheet N112. The two hints files were not opened, and no other file of this folder; I saw the names of the files in a directory listing.
**Disclosure.** Earlier today I wrote the paper `paper/busemann-petty-high-dimensions`. For it I had read `volume-product-global` (parts A, A2, A3 with audits and blind reports) and `busemann-petty-5-linear`. From there I know the position given by the maximum of ∫_K|Tx|^{−1}dx, and the pair of boundary points in Lemma 1 of `constructor_A.md`. I have no knowledge of the parts A4, A5 or of any text on Theorems E, F, G.

**Route.** *E:* for smooth K the mean of g(h,R)·det(∇²h+h) can be integrated by parts twice. What remains is one term ⟨(∇²h+h)∇h,∇h⟩ with a sign. This gives two identities, and L enters by completing the square. *F′:* for a solution 1/h is a constant times the mean X of Y = ρ² over great circles. In E(a) take for L a multiple of the parts of X of the degrees 4 and 6. Then the energy of Y is bounded by less than the energy of Y. *G:* expand to second order in the H¹ norm. The normal u(θ) can have a singular distribution. The term with the section function is semi-concave by Busemann's theorem, and the points between θ and u(θ), on the outer parallel surfaces, have a distribution with bounded density. This makes all errors o(E|∇log ρ|²).

---

## 1. Conventions

S = S^{n−1}, σ the normalized measure, E = E_σ. K is a convex body with 0 in its interior, φ = log ρ, ψ = log h, d = ψ − φ ≥ 0. For almost every u let x(u) = h(u)u + ∇h(u), R = |x(u)| = (h²+|∇h|²)^{1/2}; for almost every θ let u(θ) be the outer normal at ρ(θ)θ. The gradient at θ of the gauge function y ↦ |y|/ρ(y/|y|) is ρ(θ)^{−1}(θ−∇φ(θ)), so u(θ) = (θ−∇φ(θ))/(1+|∇φ(θ)|²)^{1/2}. In the same way x(u) = h(u)(u+∇ψ(u)). Hence

(1.1) |∇φ(θ)| = tan∠(θ,u(θ)), |∇ψ(u)| = tan∠(x(u),u), R/h = (1+|∇ψ|²)^{1/2}, ψ(u(θ)) = φ(θ) − ½log(1+|∇φ(θ)|²).

The last formula is h(u(θ)) = ⟨ρ(θ)θ,u(θ)⟩ = ρ(θ)cos∠(θ,u(θ)). If aB ⊂ K ⊂ a′B, then by (1.1) |∇φ|, |∇ψ| ≤ ((a′/a)²−1)^{1/2}, because R ≤ a′ and h ≥ a.

*Approximation.* There are bodies K_j with C^∞ boundary and positive curvature, K_j → K. Then h_j → h and ρ_j → ρ uniformly, and ∇h_j → ∇h, ∇ρ_j → ∇ρ almost everywhere and boundedly (convex functions h and 1/ρ, homogeneous of degree 1).

## 2. Theorem E (n = 3)

**2.1. Smooth bodies.** Let ∂K be C^∞ with positive curvature. A = ∇²h + hI > 0 on T_uS². The derivative of u ↦ x(u) is A, so R∇R = A∇h. The matrix adj A = (tr A)I − A has divergence 0 (Codazzi). The surface element of ∂K at x(u) is det A du, and with θ = x/R it is dσ(θ) = hR^{−3}det A dσ(u). Let Q = ⟨A∇h,∇h⟩ ≥ 0.

**Lemma 1.** (I1) E|∇log ρ|² = 2E[R³/h³−1] − 2E[Q/(h²R)]. (I2) E log(h/ρ) = E|∇log h|² − E[Q/(hR(R+h))].

*Proof.* Let a(h,R), F(h,R) be smooth functions. As ⟨adj A,∇²h⟩ = 2det A − h tr A, ⟨adj A∇h,∇h⟩ = |∇h|²tr A − Q and ⟨adj A∇h,∇R⟩ = R^{−1}⟨adj A∇h,A∇h⟩ = R^{−1}|∇h|²det A,

(2.1) div(adj A(a∇h)) = (2a + a_R|∇h|²/R)det A − (ah − a_h|∇h|²)tr A − a_hQ,
(2.2) div(F∇h) = F(tr A − 2h) + F_h|∇h|² + F_RQ/R, |∇h|² = R²−h².

We choose a such that the coefficient of det A in (2.1) is a given function, and F = ah − a_h(R²−h²), so that tr A cancels in the sum.
(I1): a = 1/(h(R+h)), F = (R²+hR−h²)/(h²(R+h)). Here F_h = −2R/h³+1/(R+h)², F_R = (R²+2hR+2h²)/(h²(R+h)²), and the sum of (2.1) and (2.2) is

 det A/(hR) − (2R³/h³−1) + 2Q/(h²R).

Its mean is 0. By (1.1) and the formula for dσ(θ), E|∇log ρ|² = E[(R²/h²−1)hR^{−3}det A] = E[det A/(hR)] − 1. This is (I1).
(I2): with ℓ(r) = (1+log r)/r let a = h(ℓ(h)−ℓ(R))/(R²−h²) (smooth also at R = h), F = −1/h+(1+log h)/(R+h)+R log(R/h)/(R²−h²). The sum is

 hR^{−3}log R·det A − (log h − |∇h|²/h²) − Q/(hR(R+h)),

and E[hR^{−3}log R·det A] = E log ρ. This is (I2). ∎ (Both sums were computed by hand and checked symbolically and by quadrature, `code_blind_A2/check_identities.py`.)

**2.2. Proof of (a).** Let first K be smooth. As A ≥ 0, for every smooth L

 Q/(h²R) ≥ 2⟨A∇h,∇L⟩ − h²R⟨A∇L,∇L⟩

(expand ⟨Av,v⟩ ≥ 0 for v = (h²R)^{−1/2}∇h − (h²R)^{1/2}∇L). Here 2⟨A∇h,∇L⟩ = ⟨∇R²,∇L⟩, with the mean −E[R²ΔL]. Next h²R ≤ (max h)³ ≤ Ω, since R ≤ max ρ = max h, and ⟨A∇L,∇L⟩ = h|∇L|²+⟨∇²h,∇L⊗∇L⟩ ≥ 0 has the mean E[h(|∇L|²+div div(∇L⊗∇L))]. Insert this in (I1):

 E|∇log ρ|² ≤ 2E[R³/h³−1] + 2E[R²ΔL] + 2ΩE[h(|∇L|²+div div(∇L⊗∇L))].

And 2(R³/h³−1) = 2(R−h)/h+2R|∇h|²/h³, because R² = h²+|∇h|². For a general K apply this to K_j with Ω_j = max(Ω,(max h_j)³) and let j → ∞; only first derivatives of h_j occur.
For L = 0 let t = |∇log h|; R/h ≤ 1+t²/2, so the right-hand side is at most E[t²+2t²(1+t²/2)] = 3E t²+E t⁴. ∎

**2.3. Proof of (b).** The first inequality is (I2) with Q ≥ 0, and approximation. For the second one apply the first one to the polar body: h_{K°} = 1/ρ, ρ_{K°} = 1/h, so h_{K°}/ρ_{K°} = h/ρ and |∇log h_{K°}| = |∇log ρ|.
*The constant 1 is attained.* Let K = B ∩ {x₃ ≤ cos b}, 0 < b < π/2. At the angle s ≤ b from e₃, h = cos(b−s) and ρ = cos b/cos s; elsewhere h = ρ = 1. With λ = ∫₀^b dr/cos r integration by parts gives

 ∫₀^b log(cos(b−s)cos s/cos b) sin s ds = λ sin b − 2(1−cos b) = ∫₀^b tan²(b−s) sin s ds.

So E log(h/ρ) = E|∇log h|² for these bodies, and E log(h/ρ) = E|∇log ρ|² for their polar bodies, the convex hulls of B and a point. ∎

## 3. Proposition F′

Let K be as in the proposition, κ = 0.00295, q = e^{2κ}. Let Y = ρ² and X = 𝓡Y, the mean over great circles. |K∩u^⊥| = πX(u), so X = c/h with a constant c. 𝓡 acts on H_k as λ_k = P_k(0): λ₄ = 3/8, λ₆ = −5/16, λ₈ = 35/128, λ₁₀ = −63/256, |λ_k| decreases for even k. Let ν_k = k(k+1). Y is even and Y₂ = 0. We dilate K so that EY = 1. Let y₋ ≤ 1 ≤ y₊ be the extreme values of Y; y₊ ≤ qy₋. So y₊ ≤ q, y₋ ≥ 1/q, y₋ ≤ X ≤ y₊, min h² = y₋, max h² = y₊. Let u_k = ν_k‖Y_k‖², k = 4, 6, 8, …, and

 Z = X₄+X₆, x = ‖∇X‖, a = ‖∇Z‖; x² = Σλ_k²u_k, a² = λ₄²u₄+λ₆²u₆.

**3.1.** *E⟨∇X,∇Y⟩ = Σλ_ku_k ≤ 0.* At almost every w both h and ρ are differentiable. x(w) = h w+∇h ∈ K, and ξ = ρ^{−1}w−ρ^{−2}∇ρ ∈ K° is the gradient of the gauge. So 1 ≥ ⟨x(w),ξ⟩ = h/ρ−ρ^{−2}⟨∇h,∇ρ⟩, that is ⟨∇h,∇ρ⟩ ≥ ρ(h−ρ) ≥ 0, and ⟨∇X,∇Y⟩ = −2cρh^{−2}⟨∇h,∇ρ⟩ ≤ 0.

**3.2. Sup norms.** Let f ∈ H_k. By the addition theorem Σ_mY_m(v)Y_m(v′) = (2k+1)P_k(⟨v,v′⟩) for an orthonormal basis, sup|f| ≤ (2k+1)^{1/2}‖f‖. Let c(s) = P_k(cos s) = 1+c₂s²/2+c₄s⁴/24+…. The equation c″+cot s·c′+ν_kc = 0 gives c₂ = −ν_k/2, c₄ = (3ν_k²−2ν_k)/8. For a unit tangent vector e let ∂_e² be the second derivative along the great circle in the direction e. Then Σ_m(∂_e²Y_m)² = (2k+1)c₄, Σ_mY_m∂_e²Y_m = (2k+1)c₂, so Σ_m((Δ+∂_e²)Y_m)² = (2k+1)(ν_k²+ν_k²+c₄) = (2k+1)(19ν_k²−2ν_k)/8, which is 8505 for k = 4 and 54327 for k = 6. As ‖Y−1‖² ≤ (y₊−1)(1−y₋) ≤ sinh²κ and X_k = λ_kY_k, the Cauchy–Schwarz inequality gives

 sup(20X₄+42X₆) ≤ ((20·3·3/8)²+(42·√13·5/16)²)^{1/2}sinh κ =: σ₁ < 0.15459,
 sup‖M‖ ≤ (8505·(3/8)²+54327·(5/16)²)^{1/2}sinh κ =: σ₂ < 0.23787, M := (ΔZ)I+∇²Z (operator norm).

**3.3. Theorem E(a) with L = −βZ, β = 3/4, Ω = y₊^{3/2}.** Let t = |∇log h| = |∇X|/X. Then t² ≤ y₊/y₋−1 ≤ q−1 and Et² ≤ y₋^{−2}x².

1. The first mean is at most (3+q−1)Et².
2. 2E[R²ΔL] = 2E[h²ΔL]+2E[|∇h|²ΔL]. Since h² = c²X^{−2}, 2E[h²ΔL] = 2βE⟨∇h²,∇Z⟩ = −4βE[c²X^{−3}⟨∇X,∇Z⟩]. From c = y₋^{1/2}max X = y₊^{1/2}min X we get c²X^{−3} ∈ [y₋/max X, y₊/min X] ⊂ [e^{−2κ},e^{2κ}]. As E⟨∇X,∇Z⟩ = a², this term is at most −4β(cosh2κ·a²−sinh2κ·xa). And 2E[|∇h|²ΔL] = 2βE[h²t²(20X₄+42X₆)] ≤ 2βy₊σ₁Et².
3. 2ΩE[h|∇L|²] ≤ 2β²y₊²a².
4. div(∇Z⊗∇Z) = M∇Z and |∇h| = ht = (h/X)|∇X| ≤ (y₊^{1/2}/y₋)|∇X|. So 2ΩE[h div div(∇L⊗∇L)] = −2Ωβ²E⟨∇h,M∇Z⟩ ≤ 2β²(y₊²/y₋)σ₂xa.

The left side of E(a) is E[|∇Y|²/(4Y²)] ≥ (4y₊²)^{−1}Σu_k. Multiply by y₊² ∈ [1,q²] and use y₊/y₋ ≤ q:

(3.1) ¼Σu_k ≤ Px² − C₁a² + E₁xa, P = q²(3+(q−1)+2βqσ₁) < 3.2777, C₁ = 4β−2β²q² > 1.8616, E₁ = q²(4β sinh2κ+2β²q²σ₂) < 0.2919.

**3.4. Conclusion.** Use xa ≤ ½(γx²+a²/γ), γ = 0.6, and add μΣλ_ku_k ≤ 0, μ = 0.1, to the left side of (3.1). This gives Σm_ku_k ≤ 0 with

 m_k = ¼+μλ_k−λ_k²(P+½γE₁) for k ≥ 8, m_k = ¼+μλ_k−λ_k²(P+½γE₁−C₁+E₁/(2γ)) for k = 4, 6.

Numerically m₄ > 0.041, m₆ > 0.048, m₈ > 0.025, m₁₀ > 0.021 (interval arithmetic, `check_constants.py`), and m_k ≥ m₁₀ for even k ≥ 12, because |λ_k| ≤ |λ₁₀|. So all u_k are 0, Y is constant, and K is a ball. ∎

*Remark.* With β = 0.5, γ = 0.8, μ = 0.14 all m_k are positive for κ = 0.00515, so F′ holds with e^{0.00515}. Bernstein's inequality is not needed.

## 4. Theorem F

The hypothesis and the conclusion are invariant under linear maps: h_{TK}(ξ) = h_K(Tᵗξ) for the homogeneous extension of h, and |TK∩ξ^⊥|/|ξ| = |det T|·|K∩(Tᵗξ)^⊥|/|Tᵗξ|. So let Q = B: B ⊂ K ⊂ (1+ε)B, ε = 0.001. Put ε′ = ((1+ε)²−1)/2 = 0.0010005 and δ₀ = 0.0018.

**Lemma 2.** There is a symmetric S with tr S = 0 and (largest eigenvalue) − (smallest eigenvalue) < δ₀ such that for T = e^S the function ρ_{TK}² has no part of degree 2.

*Proof.* Let 𝒮 be the compact set of all symmetric S with trace 0 and spread (largest minus smallest eigenvalue) ≤ δ₀, and f(S) = ∫_K|e^Sx|^{−1}dx. Let S be a point of maximum of f on 𝒮, T = e^S.
*(i) The spread of S is < δ₀.* Suppose it is δ₀. Let a₁ ≥ a₂ ≥ a₃ be the eigenvalues, a₁−a₃ = δ₀, and use coordinates in an eigenbasis. Let N = diag(−1,0,1). For small s ≥ 0 S+sN ∈ 𝒮. So 0 ≥ (d/ds)f(S+sN)|₀ = ∫_K|Tx|^{−3}((Tx)₁²−(Tx)₃²)dx = 2π·E[ρ_{TK}²(θ₁²−θ₃²)] (polar coordinates in TK; det T = 1). We show that this mean is positive. As TB ⊂ TK ⊂ (1+ε)TB, ρ_{TK}² = (1+ε′+e(θ))ρ_{TB}² with |e| ≤ ε′. So the mean is at least N₁−ε′D₁, N₁ = E[ρ_{TB}²(θ₁²−θ₃²)], D₁ = E[ρ_{TB}²|θ₁²−θ₃²|], if N₁ ≥ 0. Let p = ρ_{TB}² = (Σe^{−2a_i}θ_i²)^{−1} and let p′ be its value after the exchange of θ₁ and θ₃. On {θ₁² > θ₃²}
 (p−p′)/(p+p′) = sinh δ₀(θ₁²−θ₃²)/(cosh δ₀(θ₁²+θ₃²)+e^{a₁+a₃−2a₂}θ₂²) ≥ sinh δ₀ e^{−δ₀}(θ₁²−θ₃²) = ½(1−e^{−2δ₀})(θ₁²−θ₃²).
Since p+p′ varies by a factor of at most e^{2δ₀}, and E(θ₁²−θ₃²)² = 4/15, E|θ₁²−θ₃²| = (2/3)(2/π) = 4/(3π), we get N₁/D₁ ≥ ½(1−e^{−2δ₀})e^{−2δ₀}·(π/5) > 0.00112 > ε′. So the mean is positive, a contradiction.
*(ii)* So S is a local maximum of f on the space of all symmetric matrices with trace 0. Let N be such a matrix. For small s let e^{sN}T = U_se^{S_s} be the polar decomposition; S_s → S, tr S_s = 0, and ∫_K|e^{sN}Tx|^{−1}dx = f(S_s) ≤ f(S). The derivative at s = 0 is 0: ∫_{TK}|y|^{−3}⟨Ny,y⟩dy = 0, that is E[ρ_{TK}²⟨Nθ,θ⟩] = 0. ∎

As e^{a₃}B ⊂ TB ⊂ TK ⊂ (1+ε)TB ⊂ (1+ε)e^{a₁}B, max ρ_{TK}/min ρ_{TK} ≤ (1+ε)e^{δ₀} < e^{0.0010+0.0018} < e^{0.00295}. By Proposition F′ TK is a ball, and K is an ellipsoid. ∎

*Remark.* With ε = 0.0019, δ₀ = 0.0031 the same argument works together with κ = 0.00515, so F holds with 1.0019 in place of 1.001. Brouwer's theorem is not needed.

## 5. Theorem G and the Corollary

n ≥ 3 is fixed, K = −K. C, c > 0 depend only on n, C_N, C_s, … also on the indices. μ_k is the multiplier of 𝓡 (mean over great subspheres) on H_k, for even k μ_k = (−1)^{k/2}·1·3⋯(k−1)/((n−1)(n+1)⋯(n+k−3)); ν_k = k(k+n−2). |μ_k| is nonincreasing in even k and tends to 0. vol(K∩u^⊥) = κ_{n−1}𝓡(ρ^{n−1})(u), so

 w = ψ+g+const, g := log 𝓡(ρ^{n−1}).

**5.1. Invariance.** E_ν0w−E_νw does not change if K is replaced by TK, T ∈ GL(n). ν is the image of the normalized volume on K under the map (point x) ↦ (normal at the end point of the ray through x), and ν₀ the image of the normalized volume on K° under y ↦ y/|y|. Under T normals go to T^{−t}u/|T^{−t}u|, (TK)° = T^{−t}K°, and A_{TK}(T^{−t}u/|T^{−t}u|) = |det T|A_K(u).

**5.2. Position.** *For every δ > 0 there is ε > 0 such that for B ⊂ K ⊂ (1+ε)B there is a T with e^{−δ}B ⊂ TK ⊂ e^{2δ}B and (ρ_{TK}^{n−1})₂ = 0.* Let f_K(S) = ∫_K|e^Sx|^{−1}dx for symmetric S with tr S = 0. f_B(S) = ∫_{e^SB}|y|^{−1}dy < f_B(0) for S ≠ 0, because e^SB and B have the same volume and |y|^{−1} is larger than 1 in the interior of B and smaller than 1 outside of B. So f_B ≤ f_B(0)−m on the sphere |S| = δ, m > 0. As f_B ≤ f_K ≤ (1+ε)^{n−1}f_B, for small ε f_K(S) < f_K(0) for |S| = δ. Hence f_K has a local maximum at some S with |S| < δ. As in Lemma 2 (ii), T = e^S satisfies ∫_{TK}|y|^{−3}⟨Ny,y⟩dy = 0 for all symmetric N with trace 0, which is (ρ_{TK}^{n−1})₂ = 0.

By 5.1, 5.2 and a dilation it is enough to prove: *there are η_n, c_n > 0 such that*

(5.1) E_ν0w−E_νw ≥ c_nV, V := E|∇φ|²,

*if |φ|, |ψ| ≤ η ≤ η_n, Eφ = 0 and (ρ^{n−1})₂ = 0.* If then E_ν0w = E_νw, φ is constant and K is a ball.

**5.3. First estimates.** Let b = Ed. 0 ≤ d ≤ 2η. By (1.1) |∇φ|, |∇ψ| ≤ Cη^{1/2}. K = −K, so Eφ² ≤ V/(2n). |g| ≤ Cη. With g₁ := (n−1)𝓡φ we have

(5.2) ‖∇(g−g₁)‖ ≤ CηV^{1/2}:

ρ^{n−1} = 1+(n−1)φ+F, ‖∇F‖ = (n−1)‖(e^{(n−1)φ}−1)∇φ‖ ≤ CηV^{1/2}, ‖∇𝓡F‖ ≤ ‖∇F‖ as |μ_k| ≤ 1, and ∇log(1+H) = ∇H/(1+H) for H = 𝓡(ρ^{n−1})−1, |H| ≤ Cη. By Busemann's theorem e^{−g} is the restriction to S of a norm, that is, the support function h_M of a convex body M, which lies between two balls with quotient ≤ 1+Cη. So |∇g| ≤ Cη^{1/2} by (1.1) for M.
Let p = ρⁿ/Eρⁿ, p₀ = h^{−n}/Eh^{−n}, the densities in E_ν (as a mean over θ) and E_ν0. Then |p−1−nφ| ≤ C(φ²+Eφ²) and |p₀−1+n(ψ−Eψ)| ≤ C((ψ−Eψ)²+Var ψ). For bounded F |E[(d−b)F]| ≤ 2b·sup|F|. So Var ψ = Eφ²+O(ηb).

**5.4. The part ψ of w.** By (1.1) E_νψ = E[pφ]−½E[p log(1+|∇φ|²)]. So

 E_ν0ψ−E_νψ = b+E[(p₀−1)(ψ−Eψ)]−E[(p−1)φ]+½E[p log(1+|∇φ|²)]
(5.3)   ≥ (1−Cη)b+½V−2nEφ²−CηV.

**5.5. A lower bound for b.** *For every N: b ≥ ½Σ_{k≤N}ν_k‖φ_k‖²−C_NηV.*
Let f = Σ_{k≤N}φ_k; its derivatives up to the third order are ≤ C_Nη. For v, θ ∈ S h(v) ≥ ρ(θ)⟨θ,v⟩. Take θ = γ₁(v), γ_s(v) := exp_v(s∇f(v)): d(v) ≥ φ(γ₁(v))−φ(v)+log cos|∇f(v)|. The last term has a mean ≥ −(½+C_Nη)‖∇f‖². For small C_Nη and 0 ≤ s ≤ 1 γ_s is a diffeomorphism of S whose Jacobian is 1+O(C_Nη), and |∂_sγ_s(v)−∇f(γ_s(v))| ≤ C_Nη|∇f(γ_s(v))|. As φ is Lipschitz, E[φ(γ₁)−φ] = ∫₀¹E⟨∇φ(γ_s),∂_sγ_s⟩ds ≥ E⟨∇φ,∇f⟩−C_NηV = ‖∇f‖²−C_NηV. ∎

**5.6. The part g of w.** With the estimates of 5.3 and E[φg₁] = (n−1)Σμ_k‖φ_k‖²

 E_ν0g−Eg = E[(p₀−1)(g−Eg)] = −n(n−1)Σμ_k‖φ_k‖²+O(η(b+V)),
 E_νg−Eg = J+E[(p−1)(g−Eg)] = J+n(n−1)Σμ_k‖φ_k‖²+O(ηV), J := E[p(θ)(g(u(θ))−g(θ))].

**Lemma 3.** *For every ω > 0 there is η(ω) > 0 such that J ≤ −(n−1)Σμ_kν_k‖φ_k‖²+ωV if η ≤ η(ω).*

*Proof.* Let N be an integer, P = (n−1)Σ_{k≤N}μ_kφ_k, q = g−P, κ_N = (n−1)max_{k>N}|μ_k| → 0. By (5.2) ‖∇q‖ ≤ (κ_N+Cη)V^{1/2}. P and its derivatives up to order 2 are ≤ C_Nη. Let t = t(θ) = |∇φ(θ)|.

(A) *The part P.* The geodesic from θ to u(θ) has the direction −∇φ(θ) and the length arctan t. So P(u(θ))−P(θ) = −⟨∇P,∇φ⟩+O(C_Nηt²), and E[p(P(u(θ))−P(θ))] ≤ −E⟨∇P,∇φ⟩+C_NηV = −(n−1)Σ_{k≤N}μ_kν_k‖φ_k‖²+C_NηV.

(B) *Points between θ and u(θ).* For s ≥ 0 let y_s = ρ(θ)θ+su(θ), ζ_s = y_s/|y_s|, α_s = ∠(y_s,u(θ)), t_s = tan α_s. Then ⟨y_s,u⟩ = h(u)+s, and the part of y_s orthogonal to u does not depend on s. So t_s = h(u)t/(h(u)+s) ≤ 2t/(1+s), and |dζ_s/ds| = sin α_s/|y_s| ≤ 4t/(1+s)².
*The distribution of ζ_s has a density ≤ C(1+s)^{n−1} with respect to σ.* For y_s ∈ ∂(K+sB), and ρ(θ)θ is the point of K nearest to y_s. The nearest point map is a contraction. So the set of the points ρ(θ)θ with ζ_s(θ) ∈ D has an (n−1)-dimensional measure of at most that of {y ∈ ∂(K+sB): y/|y| ∈ D}. The radial projections of ∂K and of ∂(K+sB) change the measure by factors that are bounded by C and by C(1+s)^{n−1}, because these bodies are close to balls with the radii 1 and 1+s.

(C) *From ζ_s to u.* Let s > 0. For almost every θ g is differentiable at ζ = ζ_s, by (B). Let u = cos α ζ+sin α e with a unit vector e ⊥ ζ, α = α_s. As h_M = e^{−g} is convex and homogeneous of degree 1, h_M(u) ≥ h_M(ζ)(cos α−sin α⟨∇g(ζ),e⟩). So, by −log cos α = ½log(1+t_s²), −log(1−z) ≤ z+z² for |z| ≤ ½ and |∇g|² ≤ Cη, g(u)−g(ζ) ≤ −log cos α−log(1−t_s⟨∇g(ζ),e⟩) ≤ ½t_s²+t_s⟨∇g(ζ),e⟩+Cηt_s². By Taylor's formula P(u)−P(ζ) ≥ t_s⟨∇P(ζ),e⟩−C_Nηt_s². The difference is

 q(u)−q(ζ_s) ≤ ½t_s²+|∇q(ζ_s)|t_s+C_Nηt_s².

(D) *From θ to ζ_s.* q is Lipschitz, and by (B) and Fubini's theorem for almost every θ q is differentiable at ζ_r for almost every r. So |q(ζ_s)−q(θ)| ≤ ∫₀^s|∇q(ζ_r)|·4t(1+r)^{−2}dr.

By (B) and the Cauchy–Schwarz inequality E[|∇q(ζ_r)|t] ≤ C(1+r)^{(n−1)/2}‖∇q‖V^{1/2}. As p ≤ 2, (C) and (D) give

 E[p(q(u(θ))−q(θ))] ≤ 4V/(1+s)²+C_s(κ_N+η)V+C_NηV.

Together with (A), J ≤ −(n−1)Σ_{k≤N}μ_kν_k‖φ_k‖²+(4(1+s)^{−2}+C_sκ_N+C_{s,N}η)V. The terms with k > N are at most κ_NV. Choose first s, then N, then η. ∎

**5.7. End of the proof of Theorem G.** Fix ω = 1/64. By (5.3), 5.6 and Lemma 3

 E_ν0w−E_νw ≥ (1−Cη)b+½V−2nEφ²+(n−1)Σμ_k(ν_k−2n)‖φ_k‖²−(ω+Cη)V.

Insert 5.5 with an N for which κ_N ≤ 1/8 and ν_N ≥ 16n. Since V = Σν_k‖φ_k‖², the right-hand side is at least Σc_k‖φ_k‖²−(ω+C_Nη)V with

 c_k = (ν_k−2n)(1+(n−1)μ_k) for 2 ≤ k ≤ N, c_k = ½ν_k−2n−(n−1)|μ_k|ν_k ≥ ¼ν_k for k > N.

(φ is even and Eφ = 0.) *c₂ = 0*, as ν₂ = 2n. Let 4 ≤ k ≤ N. Then ν_k ≥ ν₄ = 4(n+2) gives ν_k−2n ≥ ½ν_k. If k ≡ 0 mod 4, μ_k > 0. If k ≡ 2 mod 4, (n−1)|μ_k| ≤ (n−1)|μ₆| = 15/((n+1)(n+3)) ≤ 5/8. So c_k ≥ (3/16)ν_k. (For n = 2 this fails: (n−1)μ₆ = −1.)
Finally (ρ^{n−1})₂ = 0 means (n−1)φ₂ = −F₂ with F from 5.3, so ‖φ₂‖ ≤ Cη‖φ‖ and ν₂‖φ₂‖² ≤ Cη²V. Hence E_ν0w−E_νw ≥ (3/16−1/64−C_Nη)V ≥ V/8 for small η. This is (5.1). ∎

**5.8. The Corollary.** If A_K is constant, then w is constant and there is equality in Theorem G. If dν = F(A_K)dν₀ with F ≥ 0 nondecreasing, then E_ν0F(e^w) = 1, and by Chebyshev's inequality for the two nondecreasing functions F(e^w) and w of w, E_νw = E_ν0[F(e^w)w] ≥ E_ν0[F(e^w)]·E_ν0w = E_ν0w. With Theorem G there is equality, and K is an ellipsoid. ∎
(The case dS_K = c·vol(K∩u^⊥)^{n+1}du of Problem 8 is F(a) = c′a^{n+1}, since dν = h dS_K/(n|K|) and dν₀ = h^{−n}du/(n|K°|).)

## 6. Tests (evidence only, `code_blind_A2/`)

- `check_identities.py`: the two pointwise identities behind Lemma 1, symbolically; (I1), (I2) for three smooth bodies by quadrature (agreement to 14 digits); the equality in 2.3 for b = 0.5, 0.2, 0.05.
- `check_constants.py`: 3.2–3.4, the numbers of Lemma 2, and the two remarks on 0.00515 and 1.0019, in interval arithmetic.
- `check_bodies.py`: ten origin-symmetric polytopes in ℝ³ (random ones with 24 to 600 vertices, octahedron, cube, icosahedron, a fine polytope with two vertices moved out). Theorem E (a) held for all 60 random L in each case and five multiples of each. E log(h/ρ)/E|∇log h|² was between 0.32 and 0.55, E log(h/ρ)/E|∇log ρ|² between 0.40 and 0.99. (E_ν0w−E_νw)/E|∇log ρ|² was between 0.77 and 1.25, also for the bodies that are far from ellipsoids. So nothing contradicts Theorem G, and the tests do not show whether closeness is needed.

## 7. Literature (searched 14:38–14:40, after the first version was on file; seven arXiv queries, three web searches; no result came from a copy of this repository)

- *Theorem F.* The local theorem without a constant: Alfonseca, Nazarov, Ryabogin, Yaskin, arXiv:2101.08384 (for the paper named in Section 0 I had read its Sections 1 and 2; nothing from it is used here). A note of 4 December 2026 (doi:10.5281/zenodo.24842078, unrefereed, abstract) has an L² stability bound near the ball in the C² class "with a non-effective radius". I found no explicit neighbourhood.
- *Theorem E.* No source found. The cost log(1/⟨x,y⟩) and the relation between log h and log ρ are those of the transport problem on the sphere (Kolesnikov, arXiv:1807.07002, and the literature there); (b) does not occur there as far as I can see.
- *Theorem G.* No source found. With M = (IK)° one has w = log(h_K/h_M)+const, and ν is the normalized cone-volume measure of K. So the upper bound E_νw ≤ n^{−1}log(|K|/|M|)+const is the log-Minkowski inequality, which is known near ellipsoids (Kolesnikov–Milman; Chen–Huang–Li; see arXiv:2002.12239). By Jensen's inequality E_ν0w ≤ n^{−1}log(|IK|/|K°|)+const. These two bounds do not give Theorem G, because the second one has the wrong direction.
- *Verdict:* E (both identities), F with a constant, and G are new as far as this short search can tell.

## 8. Remarks

1. *Where the hypotheses enter.* E: only convexity (Q ≥ 0), and n = 3 in the two divergence identities. F′: the equation enters through h = c/X and 3.1. G: convexity of K in (1.1), 5.5 and the nearest point map; convexity of (IK)° (Busemann) in 5.6 (C); n ≥ 3 in c₆ > 0 and in μ_k → 0.
2. *The weak point of a direct expansion in G* is the term E[g(u(θ))p(θ)]: for a polytope u(θ) takes finitely many values, and g has only (n−2)/2 derivatives more than φ in L². The one-sided bound in (C), used from the point ζ_s and not from θ, costs only ½t_s² ≤ 2|∇φ|²/(1+s)². With s = 0 it would cost ½|∇φ|², and then the quadratic form is not positive for n = 3 and n = 4 in degree 6.
3. *Constants.* All steps of the proof of Theorem G are effective, but I did not compute ε_n.
