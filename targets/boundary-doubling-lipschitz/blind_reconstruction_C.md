# Blind reconstruction C — boundary-doubling-lipschitz (N099), third pass

Role: blind reconstructor, **level 1** (statements R1–R6 of `blind_statements_C.md` only). Read: `blind_statements_C.md`, `NOTE.md`,
`AUDIT.md`, `targets/ROLES.md`, `paper/boundary-doubling-cones/main.tex` (definitions, `lem:cont`, `prop:vertex`, `lem:spiral`, `prop:D`).
Not read: `constructor_C.md`, `code_C/`, any `audit_hostile*.md`, git history. Scratch code and outputs: `code_blind_C/`.

## Verdict summary

| | Status | Extra hypotheses / discrepancies |
|---|---|---|
| R1 | **PROVED** (constant exactly as stated) | none; Lipschitz regularity of ∂Σ not used |
| R2 | **PROVED** | none (∂Σ regularity, connectedness not used). Wording: N_h(0,e^s) is asymptotic to (2+2a)log 2 + log(A(s+log 2)/A(s)), A a positive trigonometric polynomial — a function of a trigonometric sum, not itself a finite trigonometric sum (minor) |
| R3 | **PROVED** | none. Mechanism: order ≤ 2 of the resolvent (det_3 + splitting, from Weyl's law in the 2-dimensional section) + Phragmén–Lindelöf in the sector \|arg μ\| ≤ θ_0, θ_* < θ_0 < π/4 |
| R4(a) | **PROVED** | g ∈ W^{1,∞}(Σ) (bounded Lipschitz) |
| R4(b) | **PROVED** | none |
| R4(c) | **PROVED** (η(ψ) qualitative) | none |
| R5 | **PROVED** (validated computation) | One explicit gauge, tan θ_g ≈ 0.968, for all β ∈ [0.99,1.15]. Validated box check: 1.15M boxes, 0 failures. IEEE double with a-priori rounding allowances (also passes ×1000), not arb; the arb redo is purely mechanical. Gauge must be designed on a collar of S |
| R6 | **PROVED** | for ν = 0 the eigenfunction must have Re φ ≢ 0 (otherwise h_μ ≡ 0); take φ real |

## 0. Setting and standing facts

Notation: ⟨u,v⟩ = ∫_Σ u v̄ dσ, ‖·‖ the L²(Σ) norm, ‖φ‖₁² := ⟨Bφ,φ⟩ = ‖∇φ‖² + ¼‖φ‖² on H¹₀(Σ), H⁻¹(Σ) the antidual.
γ_k² = λ_k(Σ) + ¼ (Dirichlet eigenvalues λ_1 < λ_2 ≤ …), tan θ_* = |β|m_X.

**(0.1) Equation.** In spherical coordinates r²Δ = (r∂_r)² + r∂_r + Δ_{S²}. Put t = log|y|, ω = R_{−βt}(y/|y|), Φ(t,ω) = e^tR_{βt}ω.
Along a ray, r∂_r at fixed y/|y| equals ∂_t − βJ in (t,ω) (because the azimuth of ω is that of y minus βt), and Δ_{S²} commutes with R_α.
So r²Δh = 0 ⟺ D²u + Du + Δ_{S²}u = 0, D = ∂_t − βJ, u = h∘Φ, and w = e^{t/2}u gives D²w = Bw (direct check: D(e^{−t/2}w) = e^{−t/2}(D−½)w).
Φ: ℝ×Σ → T is a diffeomorphism (T spiral invariant), dy = e^{3t}dt dσ, |∇h|²∘Φ = e^{−2t}(|Du|² + |∇_{S²}u|²). The Dirichlet form becomes
∫∫[Dw·\overline{Dζ} + ∇w·\overline{∇ζ} + ¼wζ̄] dt dσ (the cross terms integrate to ∫∫D(wζ̄) = 0, since ∂_t and J = X·∇, div X = 0, are skew). So
h harmonic ⟺ w is a weak solution of D²w = Bw (D* = −D). Also T∩B(0,ρ) ↔ (−∞, log ρ)×Σ and
**H_h(0,e^s) = ∫_{−∞}^s e^{2t}‖w(t)‖² dt.**

**(0.2) Pencil.** J: H¹₀ → L² is bounded, |Jφ| ≤ |X||∇φ| ≤ m_X|∇φ| pointwise, and ⟨Jφ,χ⟩ = −⟨φ,Jχ⟩ (φ,χ ∈ H¹₀). L(μ): H¹₀ → H⁻¹ is
ℓ_μ(φ,χ) := ⟨L(μ)φ,χ⟩ = ⟨(μ−βJ)φ,(μ̄+βJ)χ⟩ − ⟨Bφ,χ⟩ = μ²⟨φ,χ⟩ − 2μβ⟨Jφ,χ⟩ − β²⟨Jφ,Jχ⟩ − ⟨φ,χ⟩₁.
With A₀ := B + β²J*J (⟨A₀φ,φ⟩ ≥ ‖φ‖₁², an isomorphism H¹₀ → H⁻¹ by Lax–Milgram), L(μ) = −A₀ + μ²ι − 2μβιJ, where ι: L² → H⁻¹ is compact
(H¹₀(Σ) ⊂ H¹(S²) by zero extension + Rellich on S², then duality; no regularity of ∂Σ is needed).

**(0.3) A priori bounds for w.** Let h be as in R2, R' < R, M = sup_{T̄∩B(0,R')}|h|. The Caccioppoli argument of `prop:vertex` Step 1
(test with χ²·sgn(h)(|h|−ε)₊, χ ∈ C_c^∞(B(0,R')∖{0})) gives ∫_{T∩{ρ<|y|<2ρ}}|∇h|² ≤ CM²ρ, and χh ∈ H¹₀(T∩B(0,R)). In (t,ω):
w(t,·) ∈ H¹₀(Σ) for a.e. t, and ∫_s^{s+1}(‖w‖₁² + ‖∂_tw‖²)dt ≤ CM²e^{s} for s ≤ log R' − 3. Moreover (t-translation invariance)
‖w‖_{H¹((s,s+1)×Σ)} ≤ C‖w‖_{L²((s−1,s+2)×Σ)}.

## R1 — PROVED

*Discreteness.* L(μ) = −A₀ + (compact, polynomial in μ), L(0) = −A₀ invertible. By the analytic Fredholm theorem (Gohberg; Gohberg–Sigal,
Math. USSR Sb. 13 (1971); Markus, *Introduction to the spectral theory of polynomial operator pencils*, AMS 1988, §§11–12) 𝔖 is discrete,
L(μ)⁻¹ is meromorphic with finite-rank principal parts, and (index 0) every μ ∈ 𝔖 is an eigenvalue.

*Symmetries.* J, B are real, so L(μ̄)φ̄ = \overline{L(μ)φ}. From (0.2), \overline{ℓ_μ(χ,φ)} = ℓ_{−μ̄}(φ,χ), i.e. L(μ)* = L(−μ̄); with index 0,
L(μ) is invertible iff L(−μ̄) is. Hence 𝔖 = \bar𝔖 = −\bar𝔖.

*Location.* Let φ ∈ H¹₀, ‖φ‖ = 1, iκ := ⟨Jφ,φ⟩ (κ ∈ ℝ by skewness), j := ‖Jφ‖ ≥ |κ|, b := ‖φ‖₁² ≥ γ₁². Then
ℓ_μ(φ,φ) = μ² − 2iβκμ − (β²j² + b) = (μ − z₊)(μ − z₋), z_± = iβκ ± √Δ, Δ = b + β²(j² − κ²) ≥ b.
Hence |Re z_±| = √Δ ≥ γ₁ and |Im z_±| = |β||κ| ≤ |β| j ≤ |β|m_X‖∇φ‖ ≤ |β|m_X√b ≤ tan θ_*·|Re z_±|. If L(μ)φ = 0 then μ ∈ {z₊,z₋}: so
|Re μ| ≥ γ₁ and |Im μ| ≤ |β|m_X|Re μ|.

*Resolvent.* Let θ₀ ∈ (θ_*, π/2], θ₀ ≤ |arg μ| ≤ π−θ₀. The angle between μ and any z ≠ 0 of the closed double sector S_* = {|Im z| ≤ tanθ_*|Re z|}
is α ≥ θ₀ − θ_* ∈ (0, π/2]. If α ≤ π/2, |μ − z| ≥ max(dist(μ,ℝz), dist(z,ℝμ)) = sin α·max(|μ|,|z|); if α > π/2, |μ−z| ≥ max(|μ|,|z|). So
|μ − z_±| ≥ s·max(|μ|, γ₁), s := sin(θ₀−θ_*), and |ℓ_μ(φ,φ)| ≥ s²max(|μ|,γ₁)²‖φ‖² for all φ ∈ H¹₀. If L(μ)φ = f ∈ L², then
s²max(|μ|,γ₁)²‖φ‖² ≤ |⟨f,φ⟩| ≤ ‖f‖‖φ‖. Injectivity + index 0 give invertibility, and
**‖L(μ)⁻¹‖_{L²→L²} ≤ 1/(sin²(θ₀−θ_*)·max(|μ|,γ₁)²).** ∎

*Supplement (used in R2/R3).* Re ℓ_μ(φ,φ) with μ = σ+iτ and 2|β||τ||⟨Jφ,φ⟩| ≤ τ²‖φ‖² + β²‖Jφ‖² give ‖φ‖₁² ≤ |ℓ_μ(φ,φ)| + σ²‖φ‖². Hence in the
same sectors ‖L(μ)⁻¹‖_{L²→H¹₀} ≤ C(1+|Re μ|)/max(|μ|,γ₁). And 𝔖 ∩ {σ₁ ≤ Re μ ≤ σ₂} is finite for θ₀ < π/2 (it lies in the bounded set
|Im μ| ≤ tanθ₀·max|σ_i|), so 𝔖_ℝ := {Re μ : μ ∈ 𝔖} is closed and discrete; the strip |Re μ| < γ₁ (∋ ½, as λ₁ > 0) is spectrum free.

Sanity check (not part of the proof): for a rotation-invariant cap the pencil diagonalizes on e^{imφ}, μ = iβm ± γ_{m,k}, and
|β||m|/γ_{m,k} ↑ |β|m_X as m → ∞, so the sector of R1 is sharp in general (consistent with R4(b)).

## R3 — PROVED (angle condition = order 2 < π/(2θ₀))

Assume |β|m_X < 1 and that h (as in R2) satisfies (ii): H_h(0,r) = O(r^K) for every K. By (0.3), ∫_{−∞}^{t₁}e^{−2σt}‖w‖₁²dt < ∞ for **every** σ.

**Step 1 (cut-off, transform).** Fix t₀ ≤ log R' − 3 and χ ∈ C^∞(ℝ), χ = 1 on (−∞, t₀−1], χ = 0 on [t₀, ∞). Then v = χw satisfies D²v − Bv = f
weakly, f = χ''w + 2χ'Dw ∈ L²(ℝ; L²(Σ)), supp f ⊂ [t₀−1, t₀]. The Laplace transforms v̂(μ) = ∫e^{−μt}v(t)dt and f̂(μ) are **entire**
(superexponential decay at −∞, compact support on the right), and testing the weak equation with e^{−μ̄t}ξ(ω) (cut-offs in t removed by the decay)
gives L(μ)v̂(μ) = f̂(μ). For Re μ ≥ 0: ‖e^{(t₀−1)μ}f̂(μ)‖ ≤ ‖f‖_{L¹L²}; for Re μ ≤ 0: ‖e^{t₀μ}v̂(μ)‖ ≤ ‖v‖_{L¹L²}.

**Step 2 (linearization and order ≤ 2).** On ℋ₀ = L²×H⁻¹ let 𝒜(w,w₁) = (βJw + w₁, Bw + βJw₁), domain ℋ₁ = H¹₀×L² (Jw₁ ∈ H⁻¹ by duality).
Solving (𝒜−μ)(w,w₁) = (F₁,F₂): w₁ = F₁ + (μ−βJ)w and L(μ)w = (βJ−μ)F₁ − F₂. So 𝒜−μ: ℋ₁ → ℋ₀ is invertible iff μ ∉ 𝔖, 𝒜⁻¹ exists
(L(0) = −A₀), and with K := ι𝒜⁻¹ (ι: ℋ₁ ↪ ℋ₀): ι(𝒜−μ)⁻¹ = (I−μK)⁻¹K, and L(μ)⁻¹g = π₁(I−μK)⁻¹K(0,−g).
*Singular values.* With the norms ‖·‖₁ on H¹₀ and its dual on H⁻¹, the embeddings H¹₀ ↪ L² ↪ H⁻¹ have singular values 1/γ_k each, and
γ_k² = λ_k(Σ)+¼ ≥ λ_k(S²)+¼ ≥ k/4 (Dirichlet min–max on H¹₀(Σ) ⊂ H¹(S²); λ_k(S²) = l(l+1) for l² < k ≤ (l+1)²). Hence
**s_j(K) ≤ C_K j^{−1/2}**, C_K = 2√2‖𝒜⁻¹‖_{ℋ₀→ℋ₁}; K ∈ S₃, K ∉ S₂.
*Determinant.* D(μ) := det₃(I−μK) is entire, D(0) = 1, zeros = 𝔖. Fix μ, N := ⌈4C_K²|μ|²⌉, split the Schmidt series μK = A₁ + A₂
(rank A₁ ≤ N, s_j(A₂) = |μ|s_{N+j}(K), ‖A₂‖ ≤ ½, ‖A₂‖₃³ ≤ |μ|³C_K³Σ_{j>N}j^{−3/2} ≤ C_K²|μ|²). With F := (I−A₂)⁻¹A₁ (rank ≤ N),
I − μK = (I−A₂)(I−F) and (identity for trace-class A₂, extended by continuity in S₃)
det₃(I−μK) = det₃(I−A₂)·det(I−F)·e^{Q}, Q = tr A₁ + ½tr A₁² + tr(A₁A₂).
Bounds: |det₃(I−A₂)| ≤ e^{Γ₃‖A₂‖₃³}; ‖F‖₁ ≤ 2‖A₁‖₁ ≤ 2C_K|μ|Σ_{j≤N}j^{−1/2} ≤ 8C_K²|μ|²+C; |det(I−F)| ≤ e^{‖F‖₁};
‖det(I−F)(I−F)⁻¹‖ ≤ e^{‖F‖₁+1} (Simon, *Trace ideals*, Thm 3.4 and Thm 9.2); |Q| ≤ (3/2)‖A₁‖₁ + ½‖A₁‖₂² ≤ C|μ|²log(2+|μ|).
Therefore, for μ ∉ 𝔖,
**log|D(μ)| ≤ C(1+|μ|²log(2+|μ|)),  ‖D(μ)(I−μK)⁻¹‖ ≤ ‖(I−A₂)⁻¹‖|det₃(I−A₂)|e^{|Q|}‖det(I−F)(I−F)⁻¹‖ ≤ e^{C(1+|μ|²log(2+|μ|))}**;
the operator function G(μ) = D(μ)(I−μK)⁻¹ is locally bounded near the isolated points of 𝔖, hence entire.
(The crude Carleman bound e^{Γ₃(‖μK‖₃+1)³} would give order 3 only, which would require θ_* < π/6, i.e. |β|m_X < 1/√3; the splitting
is what gives the sharp order 2.)
*Scalar functions.* For e ∈ L²(Σ), φ_e(μ) := ⟨v̂(μ),e⟩ is entire, and D(μ)φ_e(μ) = ⟨π₁G(μ)K(0,−f̂(μ)),e⟩ is entire with
log|Dφ_e| ≤ C(1+|μ|²log(2+|μ|)) (f̂ has exponential type). By the minimum-modulus theorem for entire functions of finite order (Levin,
*Distribution of zeros of entire functions*, Ch. I §8, Thm 11: log|D(z)| > −(2+log(3e/2η))·log M_D(2eρ) in |z| ≤ ρ outside discs with radii
summing to ≤ 4ηρ; take η = 1/32, pick a circle |z| = ρ' ∈ (ρ/2, ρ) avoiding the discs, maximum principle), **φ_e = (Dφ_e)/D has order ≤ 2.**

**Step 3 (Phragmén–Lindelöf; where the angle condition enters).** Choose θ₀ with θ_* < θ₀ < π/4 — possible **iff** θ_* < π/4 ⟺ |β|m_X < 1.
Put Ψ(μ) = e^{(t₀−1)μ}φ_e(μ), entire of order ≤ 2. On the rays arg μ = ±θ₀ (and on θ₀ ≤ |arg μ| ≤ π/2), by R1 and Step 1,
|Ψ(μ)| ≤ ‖e‖‖f‖_{L¹L²}/(sin²(θ₀−θ_*)max(|μ|,γ₁)²). The sector |arg μ| < θ₀ has opening 2θ₀ = π/α with α = π/(2θ₀) > 2, so
the Phragmén–Lindelöf theorem (Titchmarsh, *Theory of functions*, §5.61: bounded on the boundary and O(exp|μ|^{α'}) with α' < α inside ⇒ bounded
inside), applied with α' ∈ (2, α), gives |Ψ| ≤ M on the sector. Thus Ψ is bounded on Re μ ≥ 0. [If θ₀ ≥ π/4 were forced, the a priori order 2
would no longer be below π/(2θ₀) and the argument stops; that is the only place where |β|m_X < 1 is used. The exponent 2 is the order of the
resolvent, i.e. Weyl's law n(r) ≍ r² for the pencil on a 2-dimensional section.]

**Step 4 (support).** For ζ ∈ C_c^∞((−∞, t₀−1)), t_ζ := max supp ζ, and every σ ∈ ℝ (all weights are admissible under (ii)),
∫⟨v(t),e⟩ζ(t)dt = (2π)⁻¹∫φ_e(σ+iτ)ζ̌(σ+iτ)dτ, ζ̌(μ) = ∫e^{μt}ζ(t)dt, |ζ̌(μ)| ≤ C_N(1+|μ|)^{−N}e^{t_ζ Re μ} (Re μ ≥ 0).
So the right side is ≤ C M e^{−(t₀−1−t_ζ)σ} → 0 (σ → +∞). Hence v = 0, i.e. w = 0 and h = 0 on T∩B(0,e^{t₀−1}); by real analyticity h ≡ 0 on
every component of T∩B(0,R) (each meets every neighbourhood of 0), contradicting h ≢ 0. **So (ii) is impossible.** ∎

**Log-spiral cones.** Σ = {ω : ω₃ > |ω'|ψ(φ − β log|ω'|)}, |X(ω)| = |ω'|. If m := min ψ > 0: on Σ, ω₃ > m|ω'| ⇒ |ω'|²(1+m²) < 1, and the bound is
approached at θ = θ_min + β log|ω'| with ω₃ ↓ m|ω'|; if min ψ ≤ 0, equatorial points with ψ(φ) < 0 lie in Σ or are limits of points of Σ. So
m_X = (1+((min ψ)₊)²)^{−1/2}. (Σ is connected: it is the image of the connected T∩B(0,1) (`lem:spiral`(b)) under y ↦ Λ_{1/|y|}y; ∂Σ is C²,
since the graph of g is C² off 0 and transversal to S² — the spiral field Y, tangent to ∂T, has Y·y = |y|² ≠ 0.) An h satisfying (H) in Ω with
Ω∩B = T∩B satisfies the hypotheses of R2 (∂Ω∩B = ∂T∩B; h ≢ 0 on T∩B since Ω is connected), so for |β| < (1+((min ψ)₊)²)^{1/2} R3 + R2 give
limsup_{r→0}N_h(0,r) < ∞, and `prop:D` gives S(h) < ∞, for every ψ ∈ C² and every Lipschitz constant. ∎

## R2 — PROVED

(Steps 1 of R3 without assumption (ii).) With σ₀ ∈ (−γ₁, ½), v ∈ L²(e^{−2σ₀t}dt; H¹₀) by (0.3), so v̂(μ) is defined for Re μ < ½ and equals L(μ)⁻¹f̂(μ)
(the strip is spectrum free); it extends meromorphically to ℂ with poles in 𝔖 ∩ {Re μ ≥ γ₁}.
Let σ > ½, σ ∉ 𝔖_ℝ. By the supplement to R1, in the strip σ₀ ≤ Re μ ≤ σ and for |Im μ| large, ‖L(μ)⁻¹f̂(μ)‖_{H¹₀} ≤ C/|μ| (f̂ bounded in strips),
and on the line Re μ = σ the function τ ↦ L(σ+iτ)⁻¹f̂(σ+iτ) lies in L²(ℝ; H¹₀) (Plancherel for f̂; the operator norm is bounded on the line).
Define R_σ(t) = (2πi)⁻¹∫_{Re μ=σ}e^{μt}L(μ)⁻¹f̂(μ)dμ (Plancherel sense). Pairing with test functions and moving the contour from σ₀ to σ
(horizontal segments → 0), for t < t₀−1:
w(t) = Σ_{γ₁ ≤ Re μ_j < σ} e^{μ_jt}P_j(t) + R_σ(t),  e^{μ_jt}P_j(t) = −Res_{μ=μ_j}[e^{μt}L(μ)⁻¹f̂(μ)],  ∫_{−∞}^{t₀−1}e^{−2σt}‖R_σ‖₁²dt < ∞.
Expanding e^{μt} = e^{μ_jt}Σ_k t^k(μ−μ_j)^k/k! against the (finite) Laurent principal part, P_j is a polynomial of degree < pole order with
coefficients in H¹₀(Σ); (D²−B)[e^{μt}φ] = e^{μt}L(μ)φ shows each term solves the equation. The P_j do not depend on χ, t₀, σ (a finite
exponential-polynomial sum with all Re μ_j < σ lying in L²_σ near −∞ vanishes). This is the expansion, valid for σ ∉ 𝔖_ℝ (closed, discrete).

**Dichotomy.** (i) Some P_j ≢ 0. Let a = min{Re μ_j : P_j ≢ 0} ≥ γ₁, n = max{deg P_j : Re μ_j = a}, and Q(t) = Σ e^{iν_jt}c_j (sum over Re μ_j = a,
deg P_j = n; c_j ≠ 0 the top coefficients, ν_j distinct). Then w = e^{at}t^nQ(t) + O(e^{at}|t|^{n−1}) + O(e^{a't}|t|^{n'}) + R_σ (a < σ < a').
*Uniform lower bound:* c_Q := inf_t∫_t^{t+1}‖Q‖² > 0, since ∫_t^{t+1}‖Q‖² = 𝒢((e^{iν_jt})_j) with 𝒢(ζ) = ∫₀¹‖Σζ_je^{iν_js}c_j‖²ds continuous and
positive on the torus 𝕋^m (distinct exponentials are independent on [0,1]). Hence, with H_h(0,e^s) = ∫_{−∞}^s e^{2t}‖w‖²,
c e^{(2+2a)s}|s|^{2n} ≤ H_h(0,e^s) ≤ C e^{(2+2a)s}|s|^{2n} (s ≤ s₀), i.e. **H_h(0,r) ≍ r^{2+2a}|log r|^{2n}**, and N_h(0,r) ≤ (2+2a)log 2 + log(C/c) + o(1).
More precisely H_h(0,e^s) = e^{(2+2a)s}s^{2n}(A(s)+o(1)), A(s) = Σ_{j,k}⟨c_j,c_k⟩e^{i(ν_j−ν_k)s}/(2+2a+i(ν_j−ν_k)) ≥ c_Q e^{−(2+2a)}, so
N_h(0,e^s) = (2+2a)log 2 + log(A(s+log 2)/A(s)) + o(1) as s → −∞ (error O(1/|s|) if n ≥ 1, exponentially small if n = 0).
(ii) All P_j ≡ 0: w = R_σ for all σ, so H_h(0,r) ≤ C_σr^{2+2σ}: O(r^K) for every K. Then limsup N_h(0,r) = ∞: if N_h(0,r) ≤ M on (0,r₀],
H_h(0,2^{−k}r₀) ≥ e^{−kM}H_h(0,r₀), i.e. H_h(0,r) ≥ c r^{M/log 2}. (i) and (ii) are exclusive (in (i) H is not O(r^{3+2a})). ∎
*Discrepancy (wording only):* the limit profile of N_h(0,e^s) is (2+2a)log 2 + log(A(s+log 2)/A(s)), an almost periodic function built from a
positive trigonometric polynomial; it is a finite trigonometric sum only when A is constant.

## R4(a) — PROVED

Let g ∈ W^{1,∞}(Σ) real, τ := t + g(ω), ρ_g = e^{τ}. *Geometry.* At t = 0 the coordinate frame is {∂_t = Y(ω)} ∪ T_ωS², so the Euclidean
gradient 𝐆 = ∇τ is determined by 𝐆·Y = 1 and 𝐆·η = ∇g·η (η ⊥ ω): **𝐆 = kω + ∇g, k := 1 − βX·∇g** (∇g tangent). With Y = ω + βX:
cos∠(Y,∇ρ_g) = 1/(|Y||𝐆|), so **tan²∠ = (1+β²|X|²)(k²+|∇g|²) − 1**. (Spiral invariance: Λ_s maps Y to Y and multiplies ρ_g by s, so the angle is
a function on Σ.) Numerical check of this formula against a 3D finite-difference computation: `code_blind_C/check_angle_formula.txt` (error 1e−8).
*Conjugated pencil.* L_g(μ) := e^{−μg}L(μ)e^{μg} (multiplication by e^{±μg} is an isomorphism of H¹₀ and of H⁻¹), so 𝔖(L_g) = 𝔖. For φ = e^{μg}ψ,
χ = e^{−μ̄g}ψ: (μ−βJ)φ = e^{μg}(μk − βJ)ψ, (μ̄+βJ)χ = e^{−μ̄g}(μ̄k + βJ)ψ, ∇φ = e^{μg}(∇ψ + μψ∇g), ∇χ = e^{−μ̄g}(∇ψ − μ̄ψ∇g), the exponentials
cancel in ⟨·,·⟩, and
⟨L_g(μ)ψ,ψ⟩ = 𝔞μ² − 2i𝔟μ − 𝔠, 𝔞 = ∫|𝐆|²|ψ|², 𝔟 = Im∫(V·∇ψ)ψ̄, V := βkX − ∇g, 𝔠 = ‖ψ‖₁² + β²‖Jψ‖².
Cauchy–Schwarz with weight |𝐆|² and the quadratic form 𝒬(ξ) = |ξ|² + β²(X·ξ)²: 𝔟² ≤ 𝔞·∫ (V·𝒬⁻¹V/|𝐆|²)𝒬(∇ψ) and
V·𝒬⁻¹V = |V|² − β²(X·V)²/(1+β²|X|²). Algebra (with p = X·∇g, k + βp = 1): (1+β²|X|²)|𝐆|² − 1 = |V|² + β²|X∧V|², i.e.
**V·𝒬⁻¹V/|𝐆|² = sin²∠(Y,∇ρ_g)**. Hence 𝔟² ≤ sin²θ_g·𝔞𝔠 < 𝔞𝔠, the roots (i𝔟 ± √(𝔞𝔠−𝔟²))/𝔞 satisfy |Im|/|Re| ≤ tan θ_g and |z| ≥ cosθ_g√(𝔠/𝔞).
Eigenvalues are such roots (take ψ = e^{−μg}φ), so **𝔖 ⊂ {|Im μ| ≤ tanθ_g|Re μ|}**. As in R1 (𝔞 ≥ ‖ψ‖²/(1+β²m_X²), since |𝐆| ≥ 1/|Y|):
‖L_g(μ)⁻¹‖_{L²→L²} ≤ (1+β²m_X²)/(sin²(θ₀−θ_g)|μ|²) for θ₀ ≤ |arg μ| ≤ π−θ₀, θ₀ > θ_g.
*Exclusion of (ii) if θ_g < π/4.* Run R3 with u(μ) := e^{−μg}v̂(μ) = L_g(μ)⁻¹[e^{−μg}f̂(μ)] (entire of order ≤ 2, since v̂ is and ‖e^{−μg}‖_∞ ≤ e^{|μ|‖g‖_∞});
‖e^{−μg}f̂(μ)‖ ≤ e^{−(t₀−1+inf g)Re μ}‖f‖_{L¹L²} for Re μ ≥ 0; PL in |arg μ| ≤ θ₀ ∈ (θ_g, π/4) bounds e^{(t₀−1+inf g)μ}⟨u(μ),e⟩ on Re μ ≥ 0.
Now u(μ)(ω) is the τ-Laplace transform of ṽ(τ,ω) := v(τ−g(ω),ω), so Step 4 of R3 gives ṽ = 0 for τ < t₀−1+inf g, i.e. v = 0 for
t < t₀ − 1 − osc g, and h ≡ 0. ∎ (With g = 0, 𝐆 = ω and tanθ₀ = |β|m_X: R4(a) contains R1's sector and R3.)

## R6 — PROVED (with the ν = 0 caveat)

Let μ = a+iν ∈ 𝔖, a > 0 (so a ≥ γ₁ > ½ by R1), L(μ)φ = 0, φ ≢ 0. W(t,ω) = e^{μt}φ solves D²W = BW, and so do Re W, Im W (real operator).
*Admissibility.* H(y) := e^{(μ−½)t}φ(ω) (spiral coordinates) has harmonic real and imaginary parts in T (weak solutions by (0.1), Weyl's lemma),
lying in H¹_loc near ∂T∖{0} with zero trace there. ∂T∖{0} is locally a Lipschitz (indeed C²) graph, so every boundary point satisfies an
exterior cone condition and Re H, Im H are continuous up to ∂T∖{0} and vanish there (Gilbarg–Trudinger Thm 8.29/8.30); in particular φ ∈ C(Σ̄),
φ = 0 on ∂Σ. Near the vertex |h_μ| ≤ ‖φ‖_∞e^{(a−½)t} → 0. So h_μ = Re H ∈ C(T̄) is harmonic in T, = 0 on ∂T, and h_μ ≢ 0 when ν ≠ 0; for ν = 0
one needs Re φ ≢ 0 (if φ = iφ₁ with φ₁ real, h_μ ≡ 0; since ker L(μ) is conjugation invariant for real μ, one may take φ real). Thus h_μ satisfies
(H) with Ω = T∩B(0,R) (connected by `lem:spiral`(b)) for every R, and `prop:D` applies.
*Doubling index.* w = Re(e^{μt}φ), ‖w(t)‖² = ½e^{2at}(‖φ‖² + Re(e^{2iνt}I)), I := ∫_Σφ²dσ (complex). Hence
H_{h_μ}(0,e^s) = ½e^{(2+2a)s}P(s), P(s) = ‖φ‖²/(2+2a) + Re(I e^{2iνs}/(2+2a+2iν)),
**N_{h_μ}(0,e^s) = (2+2a)log 2 + log(P(s+log 2)/P(s))**, valid for all s (Ω = T) or s < log R − log 2 (Ω = T∩B(0,R)).
P > 0 (if ν ≠ 0: |I| ≤ ‖φ‖² and |2+2a+2iν| > 2+2a; if ν = 0: P = 2‖Re φ‖²/(2+2a)), and P has period π/|ν|.
*Non-constancy.* If ν = 0 or I = 0, P is constant. Otherwise P(s) = A + B cos(2νs+α) with A > |B| > 0, and P(s+log 2) = cP(s) for all s forces
c = 1 (constant terms) and cos(x + 2ν log 2) ≡ cos x, i.e. ν log 2 ∈ πℤ. So N is non-constant **iff** ν ≠ 0, I ≠ 0 and ν log 2 ∉ πℤ. ∎

## R4(b) — PROVED

Let the orbit C = {|ω'| = x, ω₃ = z₀} ⊂ Σ. Σ is open, so it contains the band of full orbits C_{x'} with |x'−x| < δ. On a.e. such orbit g is
Lipschitz in the azimuth and X·∇g = ∂_φg a.e. (Rademacher + Fubini in (ω₃,φ)); ∮∂_φg dφ = 0, so β∂_φg ≤ 0 on a subset of C_{x'} of positive
length, where k = 1 − β∂_φg ≥ 1 and tan²∠ = (1+β²x'²)(k²+|∇g|²) − 1 ≥ β²x'². By Fubini this set has positive measure in Σ, so
tan θ_g ≥ |β|(x−δ) for every δ: **tan θ_g ≥ |β|x.** ∎ (For log-spiral cones the largest full orbit has x = (1+((max ψ)₊)²)^{−1/2}, so no gauge
can prove the R3 conclusion beyond |β| < (1+((max ψ)₊)²)^{1/2}; for ψ = 0.3+0.5cos2x this is 1.2806.)

## R4(c) — PROVED (qualitative η)

WLOG β > 0 (the reflection y₂ ↦ −y₂ maps the cone (β,ψ) to (−β, ψ(−·))). Let K_β := {ω ∈ Σ̄_β : |ω'| = m_X}. If m := min ψ > 0, K_β is the set of
points of the orbit {|ω'| = m_X, ω₃ = m·m_X} with ψ(φ − β log m_X) = m; if min ψ ≤ 0, K_β is the set of equatorial points with ψ(φ) ≤ 0. Since
(min ψ)₊ < (max ψ)₊, ψ is not ≡ min on that orbit (resp. ψ > 0 somewhere on the equator), so K_β is a proper closed subset of the orbit O.
Pick an open arc I' ⊂ O at positive distance from K_β, a smooth 2π-periodic q with q' > 0 off I' (and q' < 0 on I'), a cut-off χ(ω₃) = 1 near the
latitude of O, vanishing near the poles, and g₁ := χ(ω₃)q(φ) ∈ C^∞(S²). Then ∂_φg₁ ≥ c₀ > 0 on a neighbourhood U of K_β. With g = εg₁ and the
formula of R4(a): on Σ̄∩U, tan²∠ ≤ (1+β²|X|²)(1 − 2εβc₀ + Cε²) − 1 ≤ β²m_X² − 2εβc₀ + Cε²; on Σ̄∖U, |X| ≤ m_X − δ' (the maximum of |X| on Σ̄ is
attained only on K_β), so tan²∠ ≤ β²(m_X−δ')² + Cε. For small ε, sup_Σ tan²∠ < β²m_X²: **g = 0 is not optimal for any β ≠ 0.**
At β_c = 1/m_X this gives tan θ_g < 1. The set {(β,ω): ω ∈ Σ̄_β} = {ω₃ ≥ |ω'|ψ(φ − β log|ω'|)} ∪ {north pole} is closed and the angle function
of the fixed smooth g is jointly continuous in (β,ω), so β ↦ max_{Σ̄_β}tan²∠ is upper semicontinuous: tan θ_g < 1 for β ∈ [β_c, β_c+η).
With R3 for |β| < β_c and R4(a) above, the conclusion of R3 holds for |β| < (1+((min ψ)₊)²)^{1/2} + η(ψ). ∎

## R5 — PROVED (validated floating-point certificate; one gauge for all β ∈ [0.99, 1.15])

*Reductions.* ψ = 0.3 + 0.5cos2x has (min ψ)₊ = 0, so R3 gives the conclusion for |β| < 1. ψ is even, so the reflection y₂ ↦ −y₂ maps the
cone (β,ψ) to (−β,ψ) and preserves (H): it suffices to treat β ∈ [0.99, 1.15], and by R4(a) it suffices to exhibit, for each such β, a gauge
g_β ∈ W^{1,∞}(Σ_β) with tan θ_{g_β} < 1.

*β-independent coordinates.* z = ω₃, r = |ω'| = √(1−z²), x = φ − β log r (φ the azimuth of ω). For fixed β, (z,φ) ↦ (z,x) is a bijection of
S² minus the poles, and **Σ_β = S := {z > rψ(x)}, independent of β**. Since ψ ≥ −0.2, S ⊂ {z > −0.2/√1.04} ⊂ {z > −0.196117}; everything is
π-periodic in x.

*Gauge.* g_β(ω) := G(z, φ − β log r) with
G(z,x) = w(z) Σ_{l=0}^{8} Σ_{k=1}^{5} T_l(2z − 0.6)(a_{lk}cos2kx + b_{lk}sin2kx), w(z) = (0.8−z)³ for z ≤ 0.8, w = 0 for z ≥ 0.8
(T_l Chebyshev; w has a triple zero, so G ∈ C² and g_β ∈ C¹(Σ̄_β) ⊂ W^{1,∞}; g_β = 0 near the north pole, the south pole is outside Σ̄_β).
The 90 coefficients are in `code_blind_C/gauge_coeffs_ZT0.8_L8_K5_d0.015.txt`. The same G serves every β; only the coordinate change depends on β.

*Angle in these coordinates.* With u = G_x, v = G_z: X·∇g = ∂_φg = u, ∂_zg|_φ = v + βzu/r², |∇g|² = r²(v + βzu/r²)² + u²/r², k = 1 − βu, so the
R4(a) formula tan²∠ = (1+β²|X|²)(k²+|∇g|²) − 1, |X| = r, becomes (using β² + (1+β²z²)/r² = (1+β²)/r²)
**1 + tan²∠ = F(z,x,β) := (1+β²r²)[1 + (1+β²)u²/r² + r²v² − 2βu + 2βzuv].**
We need sup F < 2 on S̄ × [0.99, 1.15]. For z ≥ 0.8: G = 0 and F = 1 + β²r² ≤ 1 + 1.15²·0.36 = 1.4761. Remains S̄ ∩ {z ≤ 0.8}.

*Design (heuristic, not part of the proof).* For fixed (z,x,β), F is a convex quadratic in (u,v) (matrix [[(1+β²)/r², βz],[βz, r²]], determinant
1 + β²r² > 0), hence convex in the coefficients: minimax over samples is an SOCP (`design_gauge.py`, cvxpy/CLARABEL, |c|_∞ ≤ 5, β ∈ {0.99,
1.07, 1.15}). It is solved on the collar S_δ = {z + δ > rψ(x)}, δ = 0.015. The collar is needed: a box straddling ∂S contains points outside S, and the
δ = 0 design has F > 2 just outside S (e.g. F = 2.09 at (z,x) = (−0.1825, 1.447)), so boundary boxes never certify (first attempt,
`verify_L8K5_099_115.txt`). Result (`design_L8K5_d0.015.txt`): value 1.934 on the samples; on a fine grid of S_δ the maximum is 1.937 at β = 1.15,
(z,x) ≈ (−0.140, 1.351), i.e. **tan θ_g ≈ 0.968**. R4(b) says no gauge can go below tan θ_g ≥ β(1+0.8²)^{−1/2} = 0.781β (= 0.898 at β = 1.15).

*Validated check* (`verify_gauge2.py`; output `verify2_L8K5_d0.015_099_115.txt`). The boxes cover [−0.19615, 0.8] × [0, 3.1416] × [0.99, 1.15], starting
from a 48 × 96 × 16 grid, with adaptive bisection along the coordinate that contributes most to the bound. For each box:
1. *exclusion:* if sup_box(z − rψ(x)) < 0 (interval bounds for r and cos2x), the box misses S̄;
2. *u, v:* second-order Taylor models at the box centre. The value, gradient and Hessian at the centre are computed as exact sums of the series,
   which respects the cancellations: Σ|c| = 114 while |u|, |v| ≤ 0.6, so term-by-term interval arithmetic fails (box explosion with
   `verify_gauge.py`). Lagrange remainder from global third-derivative bounds: |∂_x^m Q_l| ≤ Σ_k(2k)^m(a_{lk}²+b_{lk}²)^{1/2} and
   |W_l^{(j)}| ≤ Σ_i C(j,i) sup|w^{(i)}| T_l^{(j−i)}(1)·2^{j−i}, where W_l = w·T_l(2z−0.6) and Markov's equality gives
   max_{[−1,1]}|T_l^{(m)}| = T_l^{(m)}(1) = Π_{j<m}(l²−j²)/(2j+1);
3. *F:* mean-value form in (u,v,z,β) around the centre, with the partial derivatives of F enclosed by naive interval arithmetic over the box;
4. *rounding:* every centre quantity carries an a-priori allowance of 1e−13·Σ|terms| (about 900 unit roundoffs), radii are multiplied by
   (1 + 1e−12), and 1e−9 is added to the final bound.

**Result: 1,152,225 boxes certified with F < 2 (largest certified upper bound 1.9999997), 41,203 boxes excluded, 0 failures**. The smallest
half-widths were h_z = 6.5e−4, h_x = 2.0e−3, h_β = 5e−3; the run took 5 s. With the rounding allowances multiplied by 1000 (1e−10 and 1e−6) the check
still certifies (1,153,037 boxes, `..._eps1000x.txt`). The finitely many box bounds give max F < 2 on the compact set
S̄∩{z ≤ 0.8} × [0.99, 1.15]. So **tan θ_{g_β} < 1 for every β ∈ [0.99, 1.15]**. With R4(a), R3 and the reflection this proves R5 for every
|β| ≤ 1.15. ∎

*Tests of the checker* (`test_verifier.py` → `test_verifier.txt`):
- u and v from the checker agree with the independent basis code of the design to 3e−13.
- On 12,000 random boxes (three size scales) × 30 random interior points, F ≤ F_up always (minimum gap 2.3e−4), and no excluded box contains a
  point of S.
- The maximum of F over 1.1·10⁶ random points of S̄ at five values of β in [0.99, 1.15] is 1.9372.
- Negative control: the same gauge is *not* certified on β ∈ [1.25, 1.35], where points with F ≈ 2.28 exist
  (`verify2_negative_control_125_135.txt`).

*What would make it fully rigorous.* The arithmetic is IEEE double with a-priori rounding allowances, not directed rounding or arb. In
particular, numpy's cos/sin are accurate to < 1 ulp but not certified. The allowances exceed any plausible rounding error by about three
orders of magnitude, and the ×1000 rerun still passes, so I regard the certificate as validated. An airtight version would redo step 1–3 per box
in arb (python-flint) or with directed rounding on the ≈ 2.3·10⁶ evaluated boxes. That needs only the coefficient file and the formulas above
(F, the Taylor models and the Markov bounds); it is a vectorization task, not a mathematical one. The true margin is comfortable:
sup F ≈ 1.937 against 2.

## Discrepancies, extra hypotheses, references

- **R2(i), wording:** N_h(0,e^s) is asymptotic to (2+2a)log 2 + log(A(s+log 2)/A(s)) with A a positive trigonometric polynomial (built from the
  leading residues). That is a function of a trigonometric sum, not a finite trigonometric sum. The substance of R2 is unaffected.
- **R6, ν = 0:** h_μ = Re(e^{(μ−½)t}φ) vanishes identically if φ is purely imaginary; one must take φ real, or with Re φ ≢ 0. The
  non-constancy criterion (ν ≠ 0, ∫φ² ≠ 0, ν log 2 ∉ πℤ) is exactly as stated.
- **Regularity of ∂Σ:**
  - R1–R4 use only that Σ ⊂ S² is open and that H¹₀ is defined as the closure of C_c^∞. Rellich holds via zero extension to S², and Weyl's lower
    bound γ_k² ≥ k/4 follows from domain monotonicity against S².
  - R3's application to `prop:D` needs only the paper's hypotheses (ψ ∈ C²).
  - R6 uses that ∂T∖{0} is locally Lipschitz (true for ψ ∈ C²), for continuity up to the boundary.
- **R3, angle condition:** it enters only through Phragmén–Lindelöf. The resolvent is an entire function of order ≤ 2 (det₃ with Schmidt
  splitting). Order 2 < π/(2θ₀) is needed in a sector of half-opening θ₀ ∈ (θ_*, π/4), and such θ₀ exists iff tan θ_* = |β|m_X < 1. A
  cruder Carleman bound (order 3) would give only |β|m_X < 1/√3.
- **R5:** one gauge suffices for the whole interval [0.99, 1.15], because Σ_β is β-independent in spiral-adapted coordinates. The design must be
  done on a collar of S. The certificate is validated floating point; see the caveat above for what an arb version needs.
- References:
  - B. Ya. Levin, *Distribution of Zeros of Entire Functions*, Ch. I §8 (minimum modulus, quotients of entire functions of finite order).
  - E. C. Titchmarsh, *The Theory of Functions*, §5.61 (Phragmén–Lindelöf in sectors).
  - B. Simon, *Trace Ideals and Their Applications*, Ch. 9 (regularized determinants det_p, bound |det₃(I−A)| ≤ exp(C‖A‖₃³)).
  - I. Gohberg, M. Krein, *Introduction to the Theory of Linear Nonselfadjoint Operators* (analytic Fredholm theory, s-numbers).
  - D. Gilbarg, N. Trudinger, *Elliptic PDE of Second Order*, Thms 8.29–8.30.
  - A. A. Markov's inequality for derivatives of Chebyshev polynomials.
