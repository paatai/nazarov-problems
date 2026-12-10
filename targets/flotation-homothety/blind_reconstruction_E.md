# N123 — Blind reconstruction E (fifth pass, level 1)

Curated by Paata Ivanisvili

Role: blind reconstructor, level 1. Sources read: `targets/ROLES.md`, `blind_statements_E.md`, `NOTE.md`,
`constructor_D.md`, and the paper `paper/flotation-homothety/main.tex` (§§ss:setup–ss:linear, lem:normalise,
prop:limit, prop:reform, lem:multipliers, lem:firstvar, lem:B1, lem:Rprime, prop:Cprime, sec:below,
prob:tame, rem:conditional). Not read: `constructor_E.md`, `code_E/`, `audit_hostile_E.md`, `code_hostile_E/`,
the "Fifth pass" part of `AUDIT.md`, and every script of the earlier passes (all code here is new, in
`code_blind_E/`). Written incrementally on 2026-12-10.

Notation: as in `blind_statements_E.md` (that is, the paper and `constructor_D.md` §1). In addition:
a_i = ‖f^{(i)}‖_∞, so d_j = Σ_{i≤j} a_i; ε ∈ {+1,−1}; τ_ε(θ) = β₊(θ, εu₁(θ)) with u₁ = λh(θ), so that
τ_{+1} = τ⁻ and τ_{−1} = τ⁺; τ_{ε,0}(θ) = θ + π/2 − εβ₀ (the disc values); P, P₁, S, C, U, V at the point
(θ, εu₁) are written P_ε, …, or without index when ε is fixed. Numerical constants below are upper bounds
rounded up (lower bounds rounded down); `code_blind_E/constants_E.py` recomputes them in interval arithmetic.

---

## R1. The key identity for Φ_λ′ — PROVED (no extra hypothesis; λ < 1 suffices for (c))

Let K be origin-symmetric with h ∈ C²(T), ϱ = h + h″ > 0 (so K ∈ 𝒦(r,R,ϱ₋,ϱ₊) for suitable constants),
x(β) = h(β)e(β) + h′(β)e′(β) and R = h² + h′².

**(a)** Since e(β), e′(β) are orthonormal, R(β) = |x(β)|². By lem:chord, x(β₊(θ,u)) = u e(θ) + b(θ,u) e′(θ),
and e(θ), e′(θ) are orthonormal, so R(β₊(θ,u)) = u² + b(θ,u)² for |u| < h(θ). □

**(b)** Subtract (a) at −u from (a) at u: b(u)² − b(−u)² = R(β₊(θ,u)) − R(β₊(θ,−u)). □

**(c)** Fix θ. Φ_λ(θ) = (1/(2λ)) ∫₀^{λh(θ)} ℓ(θ,u) du (eq:Phi with u = λv). I re-derived the transport identity
independently: differentiating x(β₊(θ,u)) = u e(θ) + b e′(θ) in θ and in u, with x′ = ϱe′, and taking inner
products with e(θ) and e′(θ), gives ∂_θβ₊ = b/(ϱS), ∂_uβ₊ = −1/(ϱS), ∂_ub = −C/S and ∂_θb = bC/S − u
= −b∂_ub − u (S = sin(β₊−θ), C = cos(β₊−θ), ϱ = ϱ(β₊)). Adding the same identity at −u (where it reads
∂_θ[b(−u)] = −b(−u)(∂_ub)(−u) + u) gives ∂_θℓ = −∂_u𝒢 with 𝒢 = ½(b(u)² − b(−u)²) (this is lem:chordid(ii)).
ℓ is C¹ on the open set {|u| < h(θ)} (lem:chord), which contains the segments 0 ≤ u ≤ λh(θ) as soon as λ < 1
(so the hypothesis λ max h < min h of R1(c) is more than enough). Differentiating under the integral and
using 𝒢(θ,0) = 0:

    Φ_λ′ = (h′/2) ℓ(θ,u₁) − (1/(2λ)) 𝒢(θ,u₁).

(Independent check of this step: Φ_λ = (|K|/2 − A(θ,λh))/(2λ), and the rate of change of the cap area when
the line {⟨x,e(θ)⟩ = t} turns about its foot point is ∫ w dw over the chord = 𝒢(θ,t), while ∂_tA = −ℓ.)
By (b) at u = u₁, 𝒢(θ,u₁) = ½[R(τ⁻) − R(τ⁺)], which gives

    Φ_λ′(θ) = ½ ℓ(θ,u₁) h′(θ) + (1/(4λ)) [R(τ⁺(θ)) − R(τ⁻(θ))]. □

Numerical check: `code_blind_E/check_R1.py` (see §N below).

*Remark (used in R2).* R′ = 2h′ϱ, R″ = 2h″ϱ + 2h′ϱ′. So R ∈ C² when h ∈ C³, and the third derivative of h
enters R″ only multiplied by h′.

---

## R2. The tame cubic remainder — PROVED, with smaller constants than claimed

**Statement proved.** Assume (SA) with λ₀ = 2/5, f ∈ C³ and d₃ ≤ η₀. Then N_λ(f) ∈ C³ and

    ‖N_λ(f)‴‖ ≤ (K₁ d₁d₃ + K₂ d₂²)/λ + K₃ d₁d₃ + K₄ d₂²,
    K₁ = 1/S₋ ≤ 1.0986,  K₂ ≤ 3.2540,  K₃ ≤ 1.2753,  K₄ ≤ 2.0620.

Folding K₄d₂² ≤ λ₀K₄d₂²/λ into the first bracket: (K₁d₁d₃ + K₂′d₂²)/λ + K₃d₁d₃ with K₂′ = K₂ + λ₀K₄ ≤ 4.0788.
Since (d₃ + d₂/λ)(d₂ + d₁/λ) ≥ d₁d₃/λ + d₂²/λ + d₂d₃ and d₁d₃ ≤ d₂d₃, this gives R2 with

    C_N = max(K₁, K₂′, K₃) ≤ 4.0788   (claimed: C_N ≤ 5.9276; K₁ ≈ 3.7252, K₂ ≈ 4.1626, K₃ ≈ 5.5059).

All four of my constants are below the claimed ones. The claimed value C_N = 5.9276 equals K₁ + λ₀K₃ of the
claimed constants, so it was evidently obtained by folding K₃d₁d₃ ≤ λ₀K₃d₁d₃/λ into the d₁d₃/λ term; with that
convention mine would be 1.0986 + 0.4·1.2753 = 1.6087 for the d₁d₃/λ coefficient.

### R2.1 An exact formula for N_λ(f)′

Here ε ∈ {+1, −1} and τ_ε(θ) = β₊(θ, εu₁(θ)), so τ_{+1} = τ⁻ and τ_{−1} = τ⁺; also τ_{ε,0} = θ + π/2 − εβ₀
(the disc values, since arccos(ελ) = π/2 − εβ₀). L(θ) := ℓ(θ, u₁(θ)) = Σ_ε b_ε with b_ε = b(θ, εu₁(θ)).

By lem:multipliers(c), (L_λf)′ = cos β₀ f′ + (1/(2λ)) Σ_ε (−ε) f(τ_{ε,0}). Write R = h² + h′² = 1 + 2f + q with
q = f² + f′². Since Φ_λ(1) is constant, R1(c) gives (using Σ_ε(−ε) = 0)

    N′ = ½ (L − 2cos β₀) f′ + (1/(4λ)) Σ_ε (−ε) Q_ε,   Q_ε := R(τ_ε) − 1 − 2f(τ_{ε,0}).        (2.1)

*Regularity.* For f ∈ C³ the derivative rules (m = 3) give β₊ ∈ C², hence τ_ε ∈ C² (u₁ ∈ C³), b ∈ C², L ∈ C²,
and R ∈ C². So N′ ∈ C² and N_λ(f) ∈ C³.

### R2.2 Derivatives along the endpoint curves

Fix ε and write the chord quantities at (θ, εu₁(θ)) without index: β = τ_ε(θ), S, C, P = ϱ(β), P₁ = ϱ′(β),
U = f′(β)C − f″(β)S, V = f″(β)C + f′(β)S (here h′ = f′, h″ = f″). Let 𝔇 = d/dθ along θ ↦ (θ, εu₁(θ)), i.e.
𝔇 = D_θ + ελf′(θ) D_u in the notation of the paper's derivative rules. Put

    X := U − ελ f′(θ).

From eq:rules, β_θ = 1 + U/(PS) and β_u = −1/(PS), so

    τ_ε′ = 1 + X/(PS).                                                                    (2.2)

The paper's rules give D_θP = P₁β_θ, D_uP = P₁β_u, D_θS = C(β_θ − 1), D_uS = Cβ_u, D_θU = V − P₁β_θS, and I
computed D_uU = ∂_βU·β_u = (−P₁S)(−1/(PS)) = P₁/P and D_θV = P₁Cβ_θ − U, D_uV = P₁Cβ_u (∂_βV = P₁C,
∂_θV|_β = −U). Hence 𝔇P = P₁τ′, 𝔇S = C(τ′ − 1) = CX/(PS), 𝔇(C/S) = −X/(PS³), 𝔇U = V − P₁Sτ′,
𝔇V = P₁Cτ′ − U, and 𝔇X = V − P₁Sτ′ − ελf″(θ).

**(i) The function R∘τ_ε.** R′ = 2f′ϱ and Pτ′ = P + X/S = (b − ελf′(θ))/S, so

    (R∘τ_ε)′ = 2 f′(β) (P + X/S).

Differentiating, 𝔇(P + X/S) = P₁τ′ + 𝔇X/S − X·CX/(PS³) = P₁τ′ + (V − ελf″)/S − P₁τ′ − CX²/(PS³), i.e. **the
terms containing P₁ = ϱ′(β) cancel**:

    (R∘τ_ε)″ = 2 f″(β) P τ′² + 2 f′(β) [ (V − ελf″(θ))/S − CX²/(PS³) ].                    (2.3)

So f‴ does not occur in (R∘τ_ε)″. Since τ_{ε,0}′ = 1,

    Q_ε″ = 2[f″(τ_ε) − f″(τ_{ε,0})] + 2 f″(τ_ε)(Pτ′² − 1) + 2 f′(τ_ε)[(V − ελf″(θ))/S − CX²/(PS³)].   (2.4)

The third derivative of f enters only through the difference f″(τ_ε) − f″(τ_{ε,0}).

**(ii) The chord length L.** I showed b_ε′ = ∂_θb + ελf′ ∂_ub = (b − ελf′)C/S − εu₁ = V + XC/S (using b = PS + U
and εu₁ = PC − V). (Also checked against 2b_εb_ε′ = (R∘τ_ε)′ − 2u₁u₁′, from R1(a).) Then

    b_ε′ = V + XC/S,     b_ε″ = 𝔇V + 𝔇X·C/S + X𝔇(C/S) = −U + (V − ελf″(θ)) C/S − X²/(PS³),        (2.5)

again because the P₁ terms cancel (P₁Cτ′ − P₁Sτ′·C/S = 0). Differentiating (2.1) twice:

    N‴ = T₁″ + (1/(4λ)) Σ_ε (−ε) Q_ε″,   T₁″ = ½ [ f′ Σ_ε b_ε″ + 2f″ Σ_ε b_ε′ + (L − 2cos β₀) f‴ ].     (2.6)

`code_blind_E/check_R1.py` compares (2.6) with spectral third derivatives of N (Φ_λ by 48-point Gauss–Legendre)
and with spectral second derivatives of N′ from R1(c): agreement to 5·10⁻¹⁰ and 10⁻¹¹ respectively, at
λ = 0.4, 0.1, 0.02 (relative to ‖N‴‖ ≈ 10⁻⁴) [numerical].

### R2.3 Bounds

All levels satisfy |εu₁| ≤ λh₊ ≤ u₀, so lem:B1 applies (for every t ∈ [0,1]): S ≥ S₋, |C| ≤ C₊, P ≥ ϱ₋,
|P − 1| ≤ a₀ + a₂. With c₁ := C₊ + λ₀ = 0.814:

- |U| ≤ C₊a₁ + a₂, |V| ≤ a₁ + C₊a₂, |X| ≤ X̄ := c₁a₁ + a₂ ≤ d₂ ≤ η₀ (because c₁ < 1);
  |V − ελf″(θ)| ≤ a₁ + c₁a₂.
- |τ′ − 1| ≤ δ := X̄/(ϱ₋S₋) ≤ δ_max := η₀/(ϱ₋S₋) ≤ 0.011097, so |Pτ′² − 1| ≤ (a₀ + a₂)(1 + δ)² + δ(2 + δ).
- |τ_ε − τ_{ε,0}| ≤ Δ̄ := (c₁a₀ + a₁)/S₋. Indeed τ_ε − θ = arccos C, τ_{ε,0} − θ = arccos(ελ), and
  C − εu₁ = −f(β)C + f′(β)S (from u = hC − h′S) gives |C − ελ| ≤ C₊a₀ + a₁ + λa₀; both C and ελ lie in
  [−C₊, C₊], where arccos is 1/S₋-Lipschitz. Hence |f″(τ_ε) − f″(τ_{ε,0})| ≤ a₃Δ̄.
- |L − 2cos β₀| ≤ ℓ̄ a₀ with ℓ̄ = 2[1 + λ₀²(2 + η₀)/2]/S₋: by lem:firstvar, ∂_tb_t = f(β)/S_t, so
  |b(θ,u) − (1 − u²)^{1/2}| ≤ a₀/S₋, and |(1 − u₁²)^{1/2} − cos β₀| ≤ λ²|(1+f)² − 1|/(2S₋).

Insert these into (2.4)–(2.6); cubic factors are bounded with X̄ ≤ η₀:

    (1/(4λ)) Σ_ε |Q_ε″| ≤ (1/λ) { a₃Δ̄ + a₂[(a₀ + a₂)(1+δ_max)² + X̄(2+δ_max)/(ϱ₋S₋)]
                                  + a₁[(a₁ + c₁a₂)/S₋ + C₊η₀X̄/(ϱ₋S₋³)] },
    |T₁″| ≤ a₁ B̄₂ + 2a₂ B̄₁ + ½ℓ̄ a₀a₃,
    B̄₂ = C₊a₁ + a₂ + (a₁ + c₁a₂)C₊/S₋ + η₀X̄/(ϱ₋S₋³),   B̄₁ = a₁ + C₊a₂ + X̄C₊/S₋.

Each bracket is a quadratic form with nonnegative coefficients in (a₀, …, a₃). A form Σc_ia_i² + Σ_{i<j}c_{ij}a_ia_j
in (a₀,a₁,a₂) is at most max(c_i, c_{ij}/2)·d₂², and a₀a₃, a₁a₃ ≤ d₁d₃ (since d₁d₃ ≥ (a₀ + a₁)a₃). This gives

- K₁ = max(1, c₁)/S₋ = 1/S₋ (the a₃Δ̄ term);
- K₂ = max{ p/2, p + r, (rc₁ + c₁/S₋ + w)/2, 1/S₋ + wc₁ } = p + r, with p = (1+δ_max)², r = (2+δ_max)/(ϱ₋S₋),
  w = C₊η₀/(ϱ₋S₋³);
- K₃ = ½ℓ̄ (the a₀a₃ term of T₁″);
- K₄ = max{ C₊ + C₊/S₋ + w₂c₁, [1 + c₁C₊/S₋ + w₂ + 2(1 + c₁C₊/S₋)]/2, 2(C₊ + C₊/S₋) }, w₂ = η₀/(ϱ₋S₋³).

Numerically (λ₀ = 2/5, S₋ ≥ 0.91027): K₁ ≤ 1.0986, p ≤ 1.0224, r ≤ 2.2317, K₂ ≤ 3.2540, K₃ ≤ 1.2753,
K₄ ≤ 2.0620 (the middle entry). Interval enclosures: `code_blind_E/constants_E.py`. □

*Where the improvement comes from.* The term (1/(2λ))f′(τ)τ″ contains −f′f‴(τ)/(2λ) (τ″ has the term −P₁/P),
and the quadratic part q = f² + f′² of R contributes +f′f‴(τ)/(2λ); working with R∘τ_ε as a whole, (2.3) shows
that they cancel exactly. A term-by-term treatment of f(τ) and q(τ) would give K₁ ≈ 1.1 + 2.6 + 1 ≈ 4.7.

*Extra hypotheses:* none beyond those of R2 ((SA) with λ₀ = 2/5, f ∈ C³). The normalisation (N) is not
needed, and neither is d₃ ≤ η₀: the cubic terms are bounded with X̄ ≤ d₂ ≤ η₀ only, and f‴ occurs in (2.4)–(2.6)
only linearly, in a₃Δ̄ and ½ℓ̄a₀a₃.

*Numerical evidence* (§N): on 77 + 36 bodies with λ from 0.4 down to 0.00625 the ratio ‖N‴‖/(my refined bound)
never exceeds 0.483; the largest value comes from the adversarial family f = A cos 4θ + B cos Kθ with Kβ₀ ≈ π/2,
for which the two terms f″(τ_ε) − f″(τ_{ε,0}) add up and K₁ = 1/S₋ is nearly attained (asymptotically the ratio
is ≈ (a₁/d₁)·S₋/cos β₀ ≈ 0.7 when d₁d₃ dominates).

---

## R5 — PROVED, assuming R3 (claimed C_L(0.091)) and R4 (my constants below; the claimed ones also work)

**Statement proved.** (a) Let κ = 0.091, λ₁ = sin(κ/16) ≥ 5.687·10⁻³. With
    γ_u := min{ Γ₃λ₁ , (1 − θ_<)/(4A_>C_L(κ)(1 + (πλ₁/(2κ))²)K_tot + A_qλ₁ + A₀/c₀′) },
    θ_< := 3A_<(λ₁² + (2κ + λ₁)²),  K_tot := K₁ + K₂ + λ₁(K₃ + K₄),
the statement R5(a) holds. Numerically (`constants_E.py`, Part C), with my R2 constants, my R4 constants
(A_< ≤ 2.5169, A_> ≤ 8.3863, A₀ ≤ 152.95, A_q ≤ 20.487) and the claimed C_L(0.091) ≤ 4478.3:
θ_< ≤ 0.2663 and **γ_u = 1.097·10⁻⁶** (the first entry Γ₃λ₁ ≥ 1.467·10⁻⁶ is not active). With the claimed
R2/R4 constants instead, the same argument gives γ_u = 6.99·10⁻⁷. Both exceed the claimed 2.29·10⁻⁷, so
the claimed value is consistent, with room to spare.
(b) **γ′_u = γ_u/C₃(0.01) = 1.097·10⁻⁶/122.24 = 8.97·10⁻⁹** (claimed 1.87·10⁻⁹ = 2.29·10⁻⁷/122.24, which is the
same formula). γ′_u does not depend on D.

*What is assumed.* R3 with C_L(0.091) ≤ 4478.3 (the claimed value; not reconstructed rigorously here, see R3)
and R4 (reconstructed below). From the fourth pass / the paper: prop:A3 (C_A′ ≤ 100.75, Γ₃ = 2.58·10⁻⁴),
prop:Cprime (c₀′ = 0.026), lem:normalise (M = 3, C₃(0.01) ≤ 122.24), prop:limit(b), prop:reform. The C³ norm is
the paper's sum norm, so ‖f‖_{C³} = d₃.

**Proof of (a).** Let f be as in R5(a); then d₂ ≤ d₃ ≤ γ_u ≤ η₀, so (SA) holds and 1 + f is a support function.
*Case λ ≥ λ₁.* Then d₃ ≤ γ_u ≤ Γ₃λ₁ ≤ Γ₃λ, and the proof of prop:rig3 applies verbatim (Φ_λ(1+f) is constant by
hypothesis): prop:A3 gives d₂ ≤ C_A′λd₃ ≤ C_A′Γ₃λ² ≤ 0.025993λ² ≤ c₀′λ², and prop:Cprime gives f = 0.
*Case λ < λ₁.* Let N₀ = ⌈κ/λ⌉, f_< = V_{N₀}f (de la Vallée Poussin: symbol 1 on |k| ≤ N₀, 0 on |k| ≥ 2N₀,
‖V_{N₀}‖_{C→C} ≤ 3, so ‖I − V_{N₀}‖ ≤ 4), f_> = f − f_<. Then f_< is a trigonometric polynomial of degree ≤ 2N₀ − 1,
so f_< ∈ C⁴, and R4 applies.
1. *Low part.* ϱ_<″ = V(f″) + (Vf″)″, so by Bernstein ‖ϱ_<″‖ ≤ 3a₂(1 + (2N₀ − 1)²); since λN₀ < κ + λ,
   A_<λ²‖ϱ_<″‖ ≤ 3A_<(λ² + (2κ + λ)²)a₂ ≤ θ_< d₂.
2. *High part.* G := f_>‴ = (I − V)f‴ is continuous, π-periodic, and Ĝ_k = 0 for |k| ≤ N₀. Since L_λ commutes with
   d/dθ and with V, and L_λf = Φ_λ(1+f) − Φ_λ(1) − N_λ(f) with the first term constant, we get
   L_λG = −(I − V)N_λ(f)‴, so R3 gives ‖G‖ ≤ 4C_L(κ)‖N_λ(f)‴‖. Bohr–Favard (twice, spectrum in |k| ≥ N₀ + 1 > κ/λ)
   gives ‖f_>′‖ ≤ (πλ/(2κ))²‖G‖, so ‖ϱ_>′‖ ≤ (1 + (πλ₁/(2κ))²)‖G‖. By my R2 (refined form) and d₁ ≤ d₂ ≤ d₃,
   λ‖N‴‖ ≤ (K₁ + λK₃)d₁d₃ + (K₂ + λK₄)d₂² ≤ K_tot d₂d₃. Hence
   A_>λ‖ϱ_>′‖ ≤ 4A_>C_L(κ)(1 + (πλ₁/(2κ))²)K_tot γ_u · d₂.
3. *Remaining terms.* A_qλd₁d₂ ≤ A_qλ₁γ_u d₂ and A₀λ²d₃ ≤ A₀γ_uλ².
R4 then gives (1 − θ_< − θ_γ)d₂ ≤ A₀γ_uλ² with θ_γ = [4A_>C_L(…)K_tot + A_qλ₁]γ_u, and the choice of γ_u is
exactly A₀γ_u/(1 − θ_< − θ_γ) ≤ c₀′. So d₂ ≤ c₀′λ², and prop:Cprime gives f = 0. □

Remark: the refined form of R2 matters here. With only the symmetric form C_N(d₃ + d₂/λ)(d₂ + d₁/λ) one cannot
bound λ‖N‴‖ by O(d₂d₃) without using d₁ ≤ d₂ and d₃ ≤ γ_u, and with prop:A3 one would lose a factor C_A′ ≈ 100.
The low-part bound needs 3A_<(2κ)² < 1 (κ < 0.18 with A_< ≈ 2.5); κ = 0.091 is the value at which C_L is claimed.

**Proof of (b).** Let L = AK, η = ‖h_L − 1‖_{C³} < γ′_u ≤ 0.01. lem:normalise (M = 3, η* = 0.01) gives K′ = te^YAK
with K′^D = λK′ (affine invariance), h_{K′} = 1 + f, (N), and d₃ = ‖f‖_{C³} ≤ C₃η < C₃γ′_u = γ_u =: Γ′. Then
(1 − Γ′)B ⊂ K′ ⊂ (1 + Γ′)B, and prop:limit(b) gives λ ≤ π((1+Γ′)/(1−Γ′))²(½ − D) < (π/9)(1 + 10⁻⁵) < 0.35 ≤ 2/5,
using only D > 7/18. By prop:reform, Φ_λ(1+f) is constant, so (a) gives f = 0: K′ = B and K = A⁻¹t⁻¹e^{−Y}B is an
ellipse centred at 0. Nothing depends on D beyond D ∈ (7/18, ½). □

---

## R4 — PROVED, with A_< ≤ 2.5169, A_> ≤ 8.3863, A₀ ≤ 152.95, A_q ≤ 20.487

(claimed: 2.2200, 7.5917, 179.50, 14.761; mine are worse for A_<, A_>, A_q by factors 1.13, 1.10, 1.39 and better
for A₀; the claimed values look plausible, since the differences come from my generic Lipschitz bounds.)
*Extra hypotheses:* none (those of R4: (SA), f ∈ C³, d₃ ≤ η₀, (N), Φ_λ(1+f) constant, f_< ∈ C⁴).

**Structure.** The chain of prop:A (Steps 1–4, as used in prop:A3) gives, with F = Φ₀(1+f) = c − λ²𝓔 and
F″ = −λ²𝓔″, for every solution satisfying the hypotheses,
    d₂ ≤ α₀λ²d₃ + α₃‖λ²𝓔″‖ + α₄ osc(𝓔 − Ψ₂),                                             (4.1)
where: Step 4 gives d₂ ≤ C_S‖q − c′²‖; ‖q − c′²‖ ≤ [3F₊²oscF + F₊²‖Q − c′‖]/Q₋; ‖Q − c′‖ ≤ [‖Q(Q∘ψ) − c′²‖ +
Q₊‖Q − Q∘ψ‖]/(Q₋ + F₋); ‖Q(Q∘ψ) − c′²‖ ≤ F₊²[κ₃δ_F + (1 + κ₃δ_max)‖e₁‖]; ‖e₁‖ ≤ (2h₊F′² + h₊F₊|F″| +
2d₁F₊|F′|)/(F₋²ϱ₋); ‖Q − Q∘ψ‖ ≤ 6[C_*λ²‖𝓔′‖² + osc(𝓔 − Ψ₂)]; oscF ≤ (π/2)λ²‖𝓔′‖, ‖𝓔′‖ ≤ C_{E2}d₃. All terms
not containing 𝓔″ or osc(𝓔 − Ψ₂) are ≤ const·λ²d₃ (using λ ≤ λ₀, d₁ ≤ d₃ ≤ η₀). With the table constants:
α₀ ≤ 94.781, α₃ = (C_S/Q₋)(F₊²/(Q₋+F₋))F₊²(1 + κ₃δ_max)h₊F₊/(F₋²ϱ₋) ≤ 5.4577,
α₄ = (C_S/Q₋)(F₊²/(Q₋+F₋))·6Q₊ ≤ 31.678.
So R4 follows from the two-scale estimates (E3″), (E4″) below, with A_• = α₃e₃• + α₄e₄• (and α₀ added to A₀).

**Odd-difference toolkit.** Fix θ and 0 ≤ s ≤ u₀, write X^± for a chord quantity at (θ, ±s). From
D_uβ = −1/(PS), D_uC = 1/P, D_uS = −C/(PS), D_uP = −P₁/(PS), D_uU = P₁/P, D_uV = −P₁C/(PS)
(all checked symbolically from the rules) and the mean value theorem:
|β⁺ − β⁻| ≤ b₁s, b₁ = 2/(ϱ₋S₋); |C⁺ − C⁻| ≤ 2s/ϱ₋; |P⁺ − P⁻| ≤ (a₁ + a₃)b₁s; |U⁺ − U⁻| ≤ 2s(a₁ + a₃)/ϱ₋;
and the **two-scale split** P₁ = ϱ_<′(β) + ϱ_>′(β):
    |P₁⁺ − P₁⁻| ≤ b₁s‖ϱ_<″‖ + 2‖ϱ_>′‖.                                                        (4.2)

**(E3″)** ‖λ²𝓔″‖ ≤ e₃<λ²‖ϱ_<″‖ + e₃>λ‖ϱ_>′‖ + e₃₀λ²d₃ + e₃qλd₁d₂ with
e₃< = h₊³ω̄b₁/12 ≤ 0.29181, e₃> = h₊²ω̄/2 ≤ 0.78109, e₃₀ = ½ξ₀h₊² + ξ₀h₊η₀ + h₊³(c_ω + c_ν)/6 ≤ 1.9539,
e₃q = 2ξ₀h₊ ≤ 2.7052.
*Proof.* Start from lem:chordid2(d): 𝓜′ = λ²𝓔″ = (h″/2)[ℓ(u₁) − ℓ(0)] − h′[∂_u𝒢(u₁) − ∂_u𝒢(0)] + (λh′²/2)∂_uℓ(u₁) + 𝓡.
The first three terms are bounded as in lem:E3: ≤ ½ξ₀h₊²λ²a₂ + 2ξ₀h₊λa₁d₂ + ξ₀h₊λ²a₁² (and a₁² ≤ η₀d₃).
For 𝓡 = (1/(2λ))∫₀^{u₁}(u₁ − s)[W⁺ − W⁻]ds, the key observation is that the P₁ terms of W combine into a square:
    W = −P₁ω + ν,  ω = b²/(P³S⁴) = β_θ²/(PS²),  ν = V/(PS³) − 3U²C/(P²S⁵).
Hence |W⁺ − W⁻| ≤ ω̄|P₁⁺ − P₁⁻| + |P₁⁻||ω⁺ − ω⁻| + |ν⁺ − ν⁻| ≤ ω̄(b₁s‖ϱ_<″‖ + 2‖ϱ_>′‖) + 2s(c_ω + c_ν)d₃, with
ω̄ = R_x²/(ϱ₋³S₋⁴) ≤ 1.5314 (b ≤ |x| ≤ R_x), and c_ω ≥ sup|D_uω| (≤ 4.5221), c_ν·d₃ ≥ sup|D_uν| (c_ν ≤ 2.7999), from
D_uω = −2bC/(P³S⁵) + b²[3P₁/(P⁵S⁵) + 4C/(P⁴S⁶)] and the analogous expansion of D_uν (each P₁, U, V bounded by
d₃, d₂, d₂, products of two of them by η₀ times one). Integrating with ∫₀^{u₁}(u₁−s)s ds = u₁³/6, ∫₀^{u₁}(u₁−s)ds =
u₁²/2 and u₁ ≤ h₊λ gives the constants. □

**(E4″)** osc(𝓔 − Ψ₂) ≤ e₄<λ²‖ϱ_<″‖ + e₄>λ‖ϱ_>′‖ + e₄₀λ²d₃ + e₄qλd₁d₂ with
e₄< = h₊⁵κ̄b₁/120 ≤ 0.029177, e₄> = h₊⁴κ̄/12 ≤ 0.13017, e₄₀ = h₊⁵c₄₀/120 + M₄^Bh₊⁴/24 ≤ 1.4995,
e₄q = h₊⁴k‴_max η₀/8 ≤ 0.18064.
*Proof.* As in lem:E3, (𝓔 − Ψ₂)(θ) = ¼∫₀^h(h − v)²𝒟(θ, λv)dv, 𝒟(θ,w) = ∫₀^w ∂_uΛ(θ,s)ds, ∂_uΛ = ∂_uΞ(s) − ∂_uΞ(−s),
∂_uΞ = −P₁κ − 3k(C)/P², κ = 1/(P³S⁴), k(C) = C(1 − C²)^{−5/2} (odd). Then
|∂_uΛ − (Λ^B)′| ≤ κ̄|P₁⁺ − P₁⁻| + d₃|κ⁺ − κ⁻| + 3|k(C⁺)/P⁺² − k(C⁻)/P⁻² − k(s) + k(−s)|.
For the last term write 1/P² = 1 + m(P): it equals [k(C⁺) − k(C⁻)]m(P⁺) + k(C⁻)[m(P⁺) − m(P⁻)] + {[k(C⁺) − k(s)]
+ [k(−C⁻) − k(s)]}. The braces equal k′(s)[δC(s) − δC(−s)] + remainder, δC(u) = C(u) − u, D_uδC = 1/P − 1, so
|δC(s) − δC(−s)| ≤ 2s d₂/ϱ₋; the Taylor remainder is ≤ k‴_max(s + d₁)d₁², because k″ is odd (|k″(ξ)| ≤ k‴_max|ξ|)
and |C(±s) ∓ s| ≤ C₊a₀ + a₁ ≤ d₁. Altogether
|∂_uΛ − (Λ^B)′| ≤ s[κ̄b₁‖ϱ_<″‖ + c₄₀d₃] + 2κ̄‖ϱ_>′‖ + 3k‴_max d₁³,
c₄₀ = 2c_κ + 6k′_max(2 + η₀)/ϱ₋³ + 6C₊b₁/(S₋⁵ϱ₋³) + 6k′_max/ϱ₋ + 3k‴_maxη₀ ≤ 79.601,
with κ̄ = 1/(ϱ₋³S₋⁴) ≤ 1.5011, c_κ = 3η₀/(ϱ₋⁵S₋⁵) + 4C₊/(ϱ₋⁴S₋⁶) ≤ 3.0808, k′_max = S₋⁻⁵ + 5C₊²S₋⁻⁷ ≤ 3.2549,
k‴_max = 15S₋⁻⁷ + 210C₊²S₋⁻⁹ + 315C₊⁴S₋⁻¹¹ ≤ 138.88. Integrate (∫₀^h(h−v)²v²dv = h⁵/30, ∫₀^h(h−v)²v dv = h⁴/12),
add |G_B(h(θ)) − G_B(1)| ≤ M₄^Bλ²h₊⁴d₀/48 (lem:E), double for the oscillation, and use d₁³ ≤ η₀d₁d₂. □

The A_q term comes almost entirely from e₃q (α₃e₃q = 14.765, essentially the claimed 14.761); my extra 5.72 is
α₄e₄q, from the cubic Taylor remainder, which presumably the claimed proof avoids or absorbs into A₀.
R4 is a consequence of identities for solutions, so it cannot be tested on generic bodies; I did not test (E3″),
(E4″) numerically (time).

---

## R3 — NOT RECONSTRUCTED (no rigorous explicit C_L); order κ⁻² confirmed, claimed value numerically plausible

*Lower bound (rigorous, elementary).* For G = cos kθ with k ≡ 2 (mod 4), |k| > N₀: ‖G‖/‖L_λG‖ = 1/|m_k| with
m_k = cos β₀ − (β₀/λ) sinc(kβ₀) = ((kβ₀)² − (2β₀)²)/6·(1 + O(κ²)) for kβ₀ ≈ κ. Hence C_L(κ) ≥ (6 + o(1))/κ²; the
order κ⁻² cannot be improved. Numerically max_{|k|>N₀} 1/|m_k| ≈ 558–601 at κ = 0.091 (`check_R3.py`).

*Upper bound: planned proof (not completed).* Write G = G⁰ + G² (residue classes k ≡ 0, 2 mod 4, via
½(G ± G(· + π/2)), each of norm ≤ ‖G‖, and L_λ preserves them). On 4Z, m_k ≥ cos β₀ − (β₀/λ)max_{x≥κ}|sinc x| > 0
for λ ≤ sin(κ/16). On 4Z + 2, m_k = (β₀/sin β₀)[sinc 2β₀ − sinc kβ₀] > 0 for kβ₀ ≥ κ (since sinc x < sinc 2β₀ for
x ≥ κ ≥ 16β₀). (i) For |k|λ ≥ M₁ with M₁ > π/(2cos β₀): Bohr–Favard for the average over [−β₀, β₀] gives a
convergent Neumann series, bound ≤ 1/(cos β₀ − π/(2M₁)) after a de la Vallée Poussin split (factor 4).
(ii) For κ ≤ |k|λ ≤ 2M₁: write the inverse as a multiplier F(kλ) with F ∈ H¹(R) smooth, extended into
|k| ≤ N₀ by a ramp; Poisson summation gives ‖T_F‖_{C→C} ≤ (1/2π)‖F̂‖_{L¹(R)} ≤ (2/√π)(‖F‖₂‖F′‖₂)^{1/2}, uniform in
λ. With min m ≈ κ²/6 on the band, this gives C_L = O(κ⁻²). Making ‖F‖₂, ‖F′‖₂ explicit and uniform in
λ ≤ sin(κ/16) is the step I did not finish.

*Numerical estimate of the upper bound* (`check_R3.py`, not rigorous: only the truncation of a smoothly tapered
kernel at |k| ≈ 800/λ is uncontrolled). For κ = 0.091 the kernel of F = ψ/m (cosine ramp ψ inside |k| ≤ N₀) has
normalised L¹ norm ≈ 796 (λ = sin(κ/16)), 1040 (λ = 0.004), 1099 (λ = 0.002), i.e. ≈ 7–9 κ⁻², stabilising as λ → 0
(the multiplier depends on kλ only). So numerically 600 ≲ C_L(0.091) ≲ 1.1·10³, consistent with the claimed
4478.3 ≈ 37κ⁻²; with C_L(0.091) ≈ 1.1·10³ the small-λ entry of γ_u would be ≈ 4.3·10⁻⁶ and the large-λ entry
Γ₃ sin(κ/16) ≈ 1.47·10⁻⁶ would become the binding one.

---

## §N — Numerical evidence (all in `code_blind_E/`, run at nice 10 on one core)

| script | what | result |
|---|---|---|
| `check_R1.py` | R1(a),(c) and formula (2.6) on a random 11-mode body | residuals ≤ 6·10⁻¹⁶ (a), ≤ 3.1·10⁻¹⁴ (c); N‴ from (2.6) vs spectral derivative of N′ from R1: rel. ≤ 5·10⁻⁷ |
| `test_R2.py` | R2 on 77 bodies (11 families × λ = 0.4 … 0.00625, d₃ = 0.01) | max ‖N‴‖/[(d₃+d₂/λ)(d₂+d₁/λ)] = 0.2245; max ‖N‴‖/(my refined bound) = 0.3237; vs claimed refined bound 0.1220 |
| `test_R2_adv.py` | adversarial low+high (Kβ₀ ≈ π/2) and random 3-mode search | max ratio to my refined bound 0.4828 (< 1) |
| `constants_E.py` | interval enclosures (mpmath iv) of all constants in R2, R4, R5 | see `constants_E_output.txt` |
| `check_R3.py` | kernel-L¹ estimate of C_L(0.091) | ≈ 800–1100 (claimed 4478.3); lower bound ≈ 600 |

---

## Verdict

- **R1: proved**, no extra hypotheses (λ max h < min h is more than needed; λ < 1, i.e. u₁ < h(θ), suffices).
- **R2: proved**, no extra hypotheses ((N) and d₃ ≤ η₀ not needed). Refined form with K₁ ≤ 1.0986, K₂ ≤ 3.2540,
  K₃ ≤ 1.2753, K₄ ≤ 2.0620 (my statement has an extra K₄d₂² term, absorbed as K₂′ = K₂ + λ₀K₄ ≤ 4.0788);
  C_N ≤ 4.0788. Claimed: K₁ 3.7252, K₂ 4.1626, K₃ 5.5059, C_N 5.9276, so mine are better. The improvement
  comes from an exact cancellation of the f′f‴ terms in (R∘τ_ε)″.
- **R5: proved assuming R3** (claimed C_L(0.091) ≤ 4478.3) and R4 (reconstructed). γ_u = 1.097·10⁻⁶,
  γ′_u = 8.97·10⁻⁹ (claimed 2.29·10⁻⁷, 1.87·10⁻⁹; claimed R2/R4 constants give 6.99·10⁻⁷). Independent of D.
- **R4: proved**, no extra hypotheses, A_< ≤ 2.5169, A_> ≤ 8.3863, A₀ ≤ 152.95, A_q ≤ 20.487 (claimed 2.2200, 7.5917,
  179.50, 14.761; plausible).
- **R3: not reconstructed** (explicit constant). C_L ≥ ≈ 6κ⁻² rigorously, so order κ⁻² is sharp; numerical upper
  estimate ≈ 1.1·10³ at κ = 0.091 ≤ claimed 4478.3.
- No discrepancy found that invalidates a claimed statement.
