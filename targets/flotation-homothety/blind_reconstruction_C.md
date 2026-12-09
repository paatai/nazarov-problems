# Blind reconstruction C (third pass), N123 flotation homothety

Role: blind reconstructor C. Read: `blind_statements_C.md`, the final paper `paper/flotation-homothety/main.tex`
(version 2), `NOTE.md`, `AUDIT.md`, `constructor_B.md`, `audit_hostile_B.md`, `blind_reconstruction_B.md` and their code.
Not read: `constructor_C.md`, `code_C/`, `audit_hostile_C.md`, `code_hostile_C/` and git history.
Code: `code_blind_C/` (outputs in the `*.txt` files next to each script).

## 0. Outcome

**Level 2 is reached, with better constants**, for every constant that Theorem C4 uses. One gap remains: on the
*full* range η ≤ 0.06 of Lemma `lem:normalise` my bound for C₄ is 483.4, not 357.6. On the range η ≤ 10⁻⁴, which
is the only range the theorem uses, I get C₄ ≤ 95.19. I believe no statement in `blind_statements_C.md` is false.

| constant | stated | this reconstruction | label | certificate |
|---|---|---|---|---|
| C_A (Prop A, λ ≤ 0.4) | 189.3 | **15.36** | [proved] | `propA.txt` |
| c₀′ (Prop C′, λ ≤ 0.4) | 0.0260 | **0.63** | [proved] | `propC.txt` |
| Γ₄ (Thm C4(a)) | 1.37·10⁻⁴ | **1.0·10⁻²** | [proved] | `theoremC4.txt` |
| C₄ (normalisation, M = 4), on η ≤ 10⁻⁴ | ≤ 357.6 | **≤ 95.19** | [proved] | `normalise4.txt` |
| C₄ on the full range η ≤ 0.06 | ≤ 357.6 | ≤ 483.4 (357.6 **not reached**) | [proved] / [failed] | `normalise4.txt` |
| γ₄ (Thm C4(b)) | 3.8·10⁻⁷ | **1.0·10⁻⁴** | [proved] | `theoremC4.txt` |
| ε in D ∈ (½ − ε, ½) | 1/9 | **1/9** (any ε ≤ 0.1223 works) | [proved] | `theoremC4.txt` |
| variant λ ≤ ½: C_A, c₀′ | (not stated) | 22.21, 0.42 | [proved] | `propA.txt`, `propC.txt` |
| variant: D-range, γ₄ | (0.348, ½), 1.95·10⁻⁷ | (0.348, ½) (any D > 0.3471 works), **1.0·10⁻⁴** | [proved] | `theoremC4.txt` |

Auxiliary constants: m_k ≥ μλ² with μ = 3.5269 (λ ≤ 0.4) and μ = 2.1307 (λ ≤ ½). Also 2λ|sin kβ₀| ≤ (9/4)m_k
(this bound is sharp). Kernel norms: N₀ + N₁ + N₂ ≤ 3.2458. Defect constant: C_* ≤ 0.6067 on 𝒦(0.99, 1.01, 0.99, 1.01).

Γ₄ is limited only by the smallness hypothesis d₄ ≤ 0.01 in Proposition A, which I kept as stated: C_A·Γ₄ = 0.154 is
far below c₀′ = 0.63.

All computer-assisted numbers come from `mpmath.iv` (100-bit interval arithmetic with outward rounding). Floats are
used only for printing. `numerics.py` is double-precision evidence and no proof uses it.

## 1. Conventions and cited results

π-periodic functions are expanded as f = Σ_{k even} f̂_k e^{ikθ} with f̂_k = (1/π)∫₀^π f e^{−ikθ}. The L² norm is
normalised: ‖f‖² = (1/π)∫₀^π|f|² = Σ|f̂_k|². ‖·‖ without index is the sup norm. d_j = Σ_{i≤j}‖v^{(i)}‖, and
ϱ = h + h″. For a body with h = 1 + v I write

w₁ = sup√(v² + v′²), w₂ = sup√(v′² + v″²), w₃ = sup√(v″² + v‴²),

and e_ϱ = ‖v + v″‖. Throughout, δ₀ = 0.01 is the smallness parameter of the statements; it is unrelated to the
cut-off area δ of the paper.

Cited from the paper, within their hypotheses:
- Prop `prop:reform`: K^D = λK ⟺ λ < 1 and Φ_λ ≡ (½ − D)|K|/(2λ).
- Prop `prop:limit`(b): (r²/(πR²))λ ≤ ½ − D.
- (S1)–(S3), the class 𝒦 and (K1)–(K3).
- Lemma `lem:chord`: β₊, b, ℓ = b(θ,u) + b(θ,−u), ∂_uβ₊ = −1/(ϱ(β₊)S), ∂²_ub = −1/(ϱ(β₊)S³), with
  S = sin(β₊ − θ).
- Lemma `lem:psi2`: Ψ₂ = h³∂²_uℓ(θ,0)/12 = −F³/(6(ϱh³)∘ψ).
- Lemma `lem:FFpsi`: F∘ψ ≤ F and F(θ) = max_{p∈K}det(y(θ), p).
- Lemma `lem:functionals`(a), for K ∈ 𝒦 and λ ∈ (0,1): Φ_λ − Φ₀ = λ²𝓔_λ, where
  𝓔_λ = ¼∫₀^h(h − s)²∂²_uℓ(θ, λs)ds. This is part (a) only, which does not need the standing assumptions.
- Lemma `lem:multipliers`(a): the formula for m_k.
- Lemma `lem:normalise`, Steps 1–3: Y = Y_z with |z| < 3‖f₁‖ ≤ 3η, and t = π/∫₀^π h_{e^Y L}.
- The affine invariance (AK)^D = A(K^D) (§1 of the paper).

Remark `rem:defect` is a remark, so I re-prove it (Lemma D). The Remark-m5 identity is not claimed in the paper, so I
prove it (Lemma I). I never use `lem:segment`, `lem:chordseg` or parts (b)–(e) of `lem:functionals`: their standing
assumption λ ≤ 1/5 does not cover λ ≤ 0.4.

Two elementary facts are used repeatedly:

- (Comp) Let φ: ℝ → ℝ be C¹ with φ(θ + π) = φ(θ) + π and φ′ ≥ 1 − ε > 0. Then ‖f∘φ‖_{L²} ≤ (1 − ε)^{−1/2}‖f‖_{L²}
  for every π-periodic f. This follows by substituting y = φ(θ).
- (Mink) Minkowski: ‖∫₀¹ G(·, τ)dτ‖_{L²} ≤ ∫₀¹‖G(·, τ)‖_{L²}dτ.

## 2. Lemma M (multipliers) [proved]

Let λ = sin β₀ ∈ (0, λ_m] with λ_m ∈ {0.4, ½}. Put β_m = arcsin λ_m and m_*(β) = cos β − β/(π sin β). By
Lemma `lem:multipliers`(a), for even k with |k| ≥ 4, m_k = cos β₀ + (−1)^{k/2} sin(kβ₀)/(k sin β₀) = m_{−k}.

**(M1)** m_k ≥ μλ², where μ = min{32/6 − (32/3)β_m², m_*(β_m)/λ_m²}.
**(M2)** 2λ|sin kβ₀| ≤ κ_D m_k, where κ_D = max{9/4, 2λ_m/m_*(β_m), 2 tan β_m}.

*Proof.* Take k > 0. In every case below, m_* is decreasing (cos decreases and β/sin β increases), and β₀ ≥ λ.

(i) If kβ₀ > π, then m_k ≥ cos β₀ − 1/(k sin β₀) > m_*(β₀) ≥ m_*(β_m) ≥ μλ_m² ≥ μλ². Also
2λ|sin kβ₀|/m_k ≤ 2λ_m/m_*(β_m).

(ii) If k ≡ 0 mod 4 and kβ₀ ≤ π, then sin kβ₀ ≥ 0, so m_k ≥ cos β₀ ≥ cos β_m. The interval check gives
cos β_m ≥ μλ_m². Also 2λ|sin kβ₀|/m_k ≤ 2 tan β₀ ≤ 2 tan β_m.

(iii) If k ≡ 2 mod 4 and kβ₀ ≤ π, then k ≥ 6, and m_k = (β₀/sin β₀)[sinc 2β₀ − sinc kβ₀]. This is the identity in the
proof of `lem:multipliers`(b), which only uses (a). sinc decreases on [0, π] and 6β₀ ≤ kβ₀ ≤ π (for λ_m = ½,
6β_m = π exactly). Hence

m_k ≥ sinc 2β₀ − sinc 6β₀ = β₀²S(β₀), with S(β) = Σ_{n≥1}(−1)^{n+1}(6^{2n} − 2^{2n})β^{2n−2}/(2n+1)!.

The ratio of consecutive terms is at most 40β²/((2n+2)(2n+3)) ≤ 2β² < 1, because 6^{2n+2} − 2^{2n+2} ≤ 40(6^{2n} − 2^{2n})
and β² ≤ π²/36. So S(β₀) ≥ 32/6 − (1280/120)β₀², and m_k ≥ μλ².

For (M2), put x = kβ₀ ∈ (0, π]. Since k ≥ 6 we have 2β₀ ≤ x/3, so m_k ≥ sinc(x/3) − sinc x > 0. Also
2λ|sin kβ₀| ≤ 2β₀ sin x = (2x/k)sin x ≤ (x sin x)/3. So the ratio is at most g(x)/3, where
g(x) = x sin x/(sinc(x/3) − sinc x). We have g < 27/4 because

D(x) := (27/4)(sinc(x/3) − sinc x) − x sin x = Σ_{n≥2}(−1)^n|c_n|x^{2n},
|c_n| = 1/(2n−1)! − (27/4)(1 − 9^{−n})/(2n+1)! > 0 (and c₁ = 0).

The terms decrease, since |c_{n+1}|x²/|c_n| ≤ π²/(20(1 − 27/80)) = 0.7449. Hence
D(x) ≥ x⁴(|c₂| − |c₃|π²) = x⁴(1/9 − 0.0069959π²) ≥ 0.042x⁴ > 0. ∎

Values (`multipliers.txt`):
- λ_m = 0.4: μ = 3.526975, attained by the first term; m_*(β_m)/λ_m² ≥ 3.6815; cos β_m/λ_m² ≥ 5.73. κ_D = 9/4,
  since 2λ_m/m_* ≤ 1.3582 and 2 tan β_m ≤ 0.8729.
- λ_m = ½: μ = 2.130768, attained by m_*; κ_D = 9/4, since 1.8773 and 1.1548 are smaller.

Numerically, inf_k m_k/λ² ≈ 4.106 (λ ≤ 0.4) and 2.598 (λ ≤ ½), and sup 2λ|sin kβ₀|/m_k = 2.2500. So 9/4 is sharp: it
is approached at k = 6 as λ → 0.

## 3. Proposition C′ (linear step at C²) [proved]

**Statement proved.** Let λ_m ∈ {0.4, ½}, let v ∈ C² be π-periodic with (N), let 0 < λ ≤ λ_m, and let
d₂ ≤ min{δ₀, c₀′λ²} with δ₀ = 0.01. Take c₀′ = 0.63 if λ_m = 0.4 and c₀′ = 0.42 if λ_m = ½. If Φ_λ(1 + v) ≡ const,
then v = 0. Since 0.63 > 0.0260, this contains the stated Proposition C′.

### 3.1 The segment K_t and its chords

For t ∈ [0,1] let h_t = 1 + tv and ϱ_t = 1 + t(v + v″) ∈ [1 − d₂, 1 + d₂]. By (S3), h_t is the support function of
an origin-symmetric body K_t ∈ 𝒦(0.99, 1.01, 0.99, 1.01).

Fix θ and a level u with |u| < h_t(θ). The endpoint β = β₊^t(θ, u) ∈ (θ, θ + π) solves

G := h_t(β)cos(β − θ) − h_t′(β)sin(β − θ) − u = 0, with ∂_βG = −ϱ_t(β)S < 0, where S = sin(β − θ) and C = cos(β − θ).

G is C¹ in (β, θ, u, t) because h_t′ = tv′ ∈ C¹. By the implicit function theorem, β₊^t is C¹ in (θ, u, t). From
∂_tG = ζ := v(β)C − v′(β)S we get ∂_tβ = ζ/(ϱ_tS). The half-chord b_t = h_t(β)S + h_t′(β)C satisfies ∂_βb_t = ϱ_tC,
so

∂_t b_t(θ,u) = vS + v′C + C(vC − v′S)/S = v(β)/S.  (3.1)

From G = 0 we get C = u − tζ, so cos(β₊^t − θ) = u − tζ with |ζ| ≤ w₁.

### 3.2 Lemma L (first variation) [proved]

Let a_t(θ) = β₊^t(θ, λh_t(θ)) and b_t(θ) = β₊^t(θ, −λh_t(θ)). Then

∂_tΦ_λ(K_t)(θ) = ½ℓ_t(θ, λh_t(θ))v(θ) + (1/(2λ))∫_{a_t}^{b_t} v(β)ϱ_t(β)dβ.  (3.2)

*Proof.* Φ_λ(K_t)(θ) = ½∫₀^{h_t(θ)}ℓ_t(θ, λs)ds, and the integrand is C¹ in t. By Leibniz,
∂_tΦ = ½ℓ_t(θ, λh_t)v(θ) + ½∫₀^{h_t}[∂_tb_t(θ, λs) + ∂_tb_t(θ, −λs)]ds. Use (3.1) and substitute β = β₊^t(θ, ±λs),
for which du = −ϱ_tS dβ by Lemma `lem:chord`. Then
∫₀^{h_t}v(β₊(θ, λs))/S ds = λ⁻¹∫_{a_t}^{β₊(θ,0)} vϱ_t dβ, and the second term gives λ⁻¹∫_{β₊(θ,0)}^{b_t} vϱ_t dβ. ∎

At t = 0 we have a₀ = θ + π/2 − β₀, b₀ = θ + π/2 + β₀ and ℓ₀ = 2cos β₀. So the linear map
(L_λv)(θ) := cos β₀ v(θ) + (1/(2λ))∫_{θ+π/2−β₀}^{θ+π/2+β₀} v has symbol cos β₀ + i^k sin(kβ₀)/(kλ) = m_k.

Numerically, (3.2) matches a central difference in t to 10⁻¹¹ (`numerics.txt` (1)).

### 3.3 The closing argument

Let N := Φ_λ(K₁) − Φ_λ(B) − L_λv = ∫₀¹(∂_tΦ_λ(K_t) − L_λv)dt. If Φ_λ(K₁) ≡ const, then N̂_k = −m_kv̂_k for all
|k| ≥ 4, so

W := (Σ_{|k|≥4} m_k²|v̂_k|²)^{1/2} ≤ ‖N‖_{L²}.

By Lemma M, ‖v‖_{L²} ≤ W/(μλ²). The difference operator (𝒟v)(φ) = v(φ + β₀) − v(φ − β₀) has symbol 2i sin kβ₀, so
‖𝒟v‖_{L²} ≤ κ_DW/λ. I show below that

‖N‖_{L²} ≤ K·(d₂/λ²)·W, with K = Term1 + Term2 + Term3 + Term4.  (3.3)

With K·c₀′ < 1 this gives W = 0. Since m_k > 0, v = 0.

### 3.4 Decomposition

∂_tΦ_λ(K_t) − L_λv = T₁ + T₂ + T₃, where:
- T₁ = ½(ℓ_t(θ, u₊) − 2cos β₀)v(θ), with u₊ = λh_t(θ) ∈ (0, u_m] and u_m = λ(1 + d₂);
- T₂ = (t/(2λ))∫_{a_t}^{b_t} v(v + v″);
- T₃ = (1/(2λ))[∫_{a_t}^{b_t} v − ∫_{a₀}^{b₀} v].

Write σ_a = a_t − a₀, σ_b = b_t − b₀, σ̄ = (σ_a + σ_b)/2 and Δσ = σ_b − σ_a. Then T₃ = (I₁ + I₂)/(2λ), with

I₁ = ∫₀^{σ̄}(𝒟v)(θ + π/2 + s)ds and I₂ = ∫₀^{Δσ/2}[v(b₀ + σ̄ + s) + v(a₀ + σ̄ − s)]ds.

### 3.5 Geometric bounds

Let g = arccos. By §3.1, σ_a = g(u₊ − tζ_a) − g(λ) and σ_b = g(λ) − g(u₊ + tζ_b), where ζ_a, ζ_b are ζ at the two
endpoints. Put A₀ = (1 − u_m²)^{−1/2} and A₁ = (1 − (u_m + δ₀)²)^{−1/2}; the cosines at both endpoints are at most
u_m + tw₁ in modulus, and S ≥ 1/A₁ there.

- (a) |σ̄| = ½|g(u₊ − tζ_a) − g(u₊ + tζ_b)| ≤ tw₁A₁.
- (b) Δσ = −[g(u₊ − tζ_a) + g(u₊ + tζ_b) − 2g(u₊)] − 2[g(u₊) − g(λ)]. A second-order Taylor expansion of the first
  bracket, with |g″| ≤ (u_m + w₁)A₁³ and |g(u₊) − g(λ)| ≤ A₀λt‖v‖, gives
  |Δσ| ≤ 2λtA₀‖v‖ + A₀t|ζ_b − ζ_a| + (u_m + w₁)A₁³t²w₁².
  For the middle term, ζ_b − ζ_a = [v(b_t)C_b − v(a_t)C_a] − [v′(b_t) − v′(a_t)]S_b − v′(a_t)(S_b − S_a). Moreover
  S_b − S_a = −2sin(β₀ + Δσ/2)sin σ̄, so
  |ζ_b − ζ_a| ≤ 2‖v‖(u_m + tw₁) + ‖v″‖(2β₀ + |Δσ|) + 2t‖v′‖w₁A₁.
  Solving for Δ*(t) := sup|Δσ| gives Δ*(t) ≤ tΔ₁, with
  Δ₁ = [2λA₀‖v‖ + A₀(2‖v‖(u_m + w₁) + 2β₀‖v″‖ + 2‖v′‖w₁A₁) + (u_m + w₁)A₁³w₁²]/(1 − A₀‖v″‖).
- (c) ℓ_t(θ, ±u₊) uses b_t = √(1 − C²) + t(vS + v′C) with |C ∓ λ| ≤ λt‖v‖ + tw₁. This gives
  |ℓ_t(θ, u₊) − 2cos β₀| ≤ 2t(λ‖v‖ + w₁)(u_m + w₁)A₁ + 2tw₁.
- (d) d/dθ β₊^t(θ, ±u₊(θ)) − 1 = t(v′(β)C − v″(β)S)/(ϱ_tS) ∓ λtv′(θ)/(ϱ_tS). Hence |σ_a′|, |σ_b′| ≤ tη̄, with
  η̄ = (w₂ + λ‖v′‖)A₁/(1 − δ₀), so |σ̄′| ≤ tη̄ and |Δσ′| ≤ 2tη̄.

### 3.6 L² bounds

By (Mink) and (Comp), each argument map θ ↦ θ + π/2 + τσ̄, θ ↦ b₀ + σ̄ + τΔσ/2, θ ↦ a₀ + σ̄ − τΔσ/2 and
θ ↦ a_t + τ(b_t − a_t) has derivative at least 1 − tη̄ or 1 − 2tη̄. Therefore:
- ‖T₁‖ ≤ t[(λ‖v‖ + w₁)(u_m + w₁)A₁ + w₁]‖v‖_{L²};
- ‖T₂‖ ≤ (t‖v + v″‖/(2λ))(2β₀ + tΔ₁)(1 − 2tη̄)^{−1/2}‖v‖_{L²};
- ‖T₃‖ ≤ (1/(2λ))[tw₁A₁(1 − tη̄)^{−1/2}‖𝒟v‖_{L²} + tΔ₁(1 − 2tη̄)^{−1/2}‖v‖_{L²}].

Integrate over t, insert ‖v‖_{L²} ≤ W/(μλ²) and ‖𝒟v‖_{L²} ≤ κ_DW/λ, and bound every atom ‖v^{(j)}‖, w₁, w₂ by d₂.
The only exception is w₁/λ ≤ d₂/λ ≤ c₀′λ_m, used inside the nonlinear factors. This gives (3.3) with:
- Term1 = [(λ_m + 1)(u_m + δ₀)A₁ + 1]/(2μ);
- Term2 = (2β_m/λ_m + δ₀D_L)/(4μ√(1 − 2η̄));
- Term3 = A₁κ_D/(4√(1 − η̄));
- Term4 = D_L/(4μ√(1 − 2η̄)).

Here D_L ≥ Δ₁/(λd₂) is the bracket of 3.5(b) after dividing by λd₂; the code writes it out explicitly. Every factor
is nondecreasing in λ ≤ λ_m and d₂ ≤ δ₀.

### 3.7 Constants (`propC.txt`)

| λ_m | c₀′ | Term1 | Term2 | Term3 | Term4 | K | K·c₀′ |
|---|---|---|---|---|---|---|---|
| 0.4 | 0.63 | 0.2321 | 0.1540 | 0.6228 | 0.5780 | 1.5868 | 0.99965 < 1 |
| 0.4 | 0.0260 | 0.2321 | 0.1531 | 0.6228 | 0.4877 | 1.4955 | 0.0389 |
| ½ | 0.42 | 0.4462 | 0.2603 | 0.6621 | 1.0044 | 2.3729 | 0.99658 < 1 |

The largest admissible c₀′ on a 10⁻⁴ grid is 0.6302 for λ_m = 0.4 and 0.4213 for λ_m = ½.

Evidence: for random normalised v within the hypotheses, the true ratio ‖N‖_{L²}/((d₂/λ²)W) is at most 0.039
(`numerics.txt` (2)).

## 4. Proposition A (expansion step) [proved]

**Statement proved.** Assume (N), v ∈ C⁴, d₄ ≤ δ₀ = 0.01, 0 < λ ≤ λ_m and Φ_λ(K) ≡ c. Then d₂ ≤ C_Aλ²d₄, with
C_A = 15.36 for λ_m = 0.4 and C_A = 22.21 for λ_m = ½.

### 4.1 Set-up

K ∈ 𝒦(0.99, 1.01, 0.99, 1.01), and the C⁴ regularity makes β₊ a C³ function. By `lem:functionals`(a),
F := Φ₀ = c − λ²𝓔. Here 𝓔 = ¼∫₀^h(h − s)²G(θ, s)ds, with G = Ξ(θ, λs) + Ξ(θ, −λs) and Ξ = ∂²_ub = −1/(PS³),
where P = ϱ(β₊). So 𝓔 and F are C².

Let q = ϱh³ and Q := F³/(q∘ψ) = −6Ψ₂ > 0, by `lem:psi2`. Put E₄ := 𝓔 − Ψ₂. At a chord endpoint with level |u| ≤ u_m
(u_m = λ(1 + d)) we have |C − u| ≤ w₁, |C| ≤ C* := u_m + w₁ and S ≥ S₋ := √(1 − C*²).

Below, d := d₄ bounds every atom: ‖v^{(j)}‖ for j ≤ 4, e_ϱ, ‖ϱ′‖, ‖ϱ″‖, w₁, w₂, w₃.

### 4.2 Lemma D (quantitative defect; re-proof of Remark `rem:defect`) [proved]

For K ∈ 𝒦(r, R, ϱ₋, ϱ₊): 0 ≤ F − F∘ψ ≤ C_*(F′)², with C_* = Rϱ₊L²/(2c₁²r⁴), L = R²/(ϱ₋r),
c₁ = sin 2γ₀/(2γ₀) and γ₀ = arccos(r/R).

*Proof.* The lower bound is `lem:FFpsi`. Fix θ and let γ = θ + π, β = ψ(ψ(θ)) and Δ = ψ(θ) − φ(θ) − π/2.
- By `lem:FFpsi`, F(θ) = det(y(θ), x(γ)). By (K3), F(ψθ) = det(x(ψθ), y(ψθ)) = det(y(θ), x(β)).
- Since det(y(θ), p) = ρ(θ + π/2)⟨e(γ), p⟩, (S2) gives F(θ) − F(ψθ) = ρ(θ + π/2)∫_β^γ sin(γ − s)ϱ(s)ds ≤ Rϱ₊(γ − β)²/2.
- φ(γ) = φ(θ) + π and φ(β) = ψθ + π/2, so φ(γ) − φ(β) = −Δ. By (K2), φ′ ≥ ϱ₋r/R², so |γ − β| ≤ L|Δ|.
- Since x′ ∥ y, F′ = det(x, y′) = ϱ(ψ)ψ′⟨x, e(ψ)⟩ = −|x||y′|sin Δ. Here |y′| = |y|²/h(ψ) ≥ r by (K2), and
  |Δ| ≤ 2γ₀ by (K2)–(K3). Hence |F′| ≥ c₁r²|Δ|. ∎

For 𝒦(0.99, 1.01, 0.99, 1.01): γ₀ = 0.199337, c₁ ≥ 0.973719, L ≤ 1.040812 and **C_* ≤ 0.606665** (`propA.txt`).
Numerically, max (F − F∘ψ)/(C_*F′²) is about 0.86, so C_* is nearly sharp.

Since F′ = −λ²𝓔′, this gives 0 ≤ 𝓔∘ψ − 𝓔 ≤ C_*λ²(𝓔′)².

### 4.3 Lemma I (identity) [proved]

For K ∈ 𝒦 with h ∈ C³:

q·(q∘ψ)·(1 + e₁) = F⁴, where e₁ = (2hF′² − hFF″ − 2h′FF′)/(F²ϱ) and 1 + e₁ > 0.

*Proof.* The centro-affine curvature ϰ[z] = det(z′, z″)/det(z, z′)³ is invariant under increasing C² reparametrisation.
- For x = he + h′e′ we have det(x, x′) = hϱ and det(x′, x″) = ϱ², so ϰ[x] = 1/q.
- y = x∘ψ, with ψ ∈ C² increasing, so ϰ[y] = 1/(q∘ψ).
- With y = g e′ and g = F/h: det(y, y′) = g² and det(y′, y″) = g² + 2g′² − gg″ = (F²ϱ/h³)(1 + e₁) (direct expansion).
- Hence q∘ψ = g⁶h³/(F²ϱ(1 + e₁)) = F⁴/(q(1 + e₁)). Positivity follows from det(y′, y″) = ψ′³ϱ(ψ)² > 0. ∎

The residual is 10⁻¹¹ on random bodies (`numerics.txt`). For Radon bodies (F ≡ c) this is `lem:radon`(iv).

### 4.4 Bounds for 𝓔′ and 𝓔″

The integrand of 𝓔 vanishes to second order at s = h, so

𝓔′ = ¼∫₀^h[2(h − s)h′G + (h − s)²G_θ],
𝓔″ = ¼∫₀^h[2h′²G + 2(h − s)h″G + 4(h − s)h′G_θ + (h − s)²G_θθ].

The θ-derivatives are taken at fixed level u. From G = 0 we get ∂_θβ = 1 + τ with τ = n/(PS) and n = v′(β)C − v″(β)S.
Then:
- P_θ = ϱ′(1 + τ), S_θ = Cτ, C_θ = −Sτ;
- n_θ = (1 + τ)(v″C − v‴S) − τ(v′S + v″C);
- τ_θ = n_θ/(PS) − n(PS)_θ/(PS)²;
- P_θθ = ϱ″(1 + τ)² + ϱ′τ_θ, S_θθ = −Sτ² + Cτ_θ.

With Q₀ = PS³ we have Ξ_θ = Q₀_θ/Q₀² and Ξ_θθ = Q₀_θθ/Q₀² − 2Q₀_θ²/Q₀³. Bounding term by term:
- τ* = w₂/(P₋S₋);
- |Q₀_θ| ≤ q₁ := |P_θ|* + 3P₊|S_θ|*;
- |Q₀_θθ| ≤ q₂ := |P_θθ|* + 6|P_θ|*|S_θ|* + 6P₊|S_θ|*² + 3P₊|S_θθ|*.

Hence |G| ≤ 2Ξ*, |G_θ| ≤ 2Ξ₁* and |G_θθ| ≤ 2Ξ₂*, with Ξ* = 1/Q₀₋, Ξ₁* = q₁/Q₀₋² and Ξ₂* = q₂/Q₀₋² + 2q₁²/Q₀₋³. This
gives

‖𝓔′‖ ≤ B₁ := ½h₊²‖v′‖Ξ* + h₊³Ξ₁*/6,
‖𝓔″‖ ≤ B₂ := h₊‖v′‖²Ξ* + ½h₊²‖v″‖Ξ* + h₊²‖v′‖Ξ₁* + h₊³Ξ₂*/6.

At λ = 0.4 and d = δ₀: B₁ ≤ 1.4231d and B₂ ≤ 1.5758d (`propA.txt`).

### 4.5 The fourth-order term E₄

By `lem:psi2`, Ψ₂ = ¼∫₀^h(h − s)²G(θ, 0)ds. So E₄ = ¼∫₀^h(h − s)²∫₀^{λs}(λs − w)[Ξ_uu(θ, w) + Ξ_uu(θ, −w)]dw ds,
with

Ξ_uu = ϱ″/(P⁴S⁵) − 3ϱ′²/(P⁵S⁵) − 10ϱ′C/(P⁴S⁶) − f(P, C), f(P, C) = P⁻³[3(1 − C²)^{−5/2} + 15C²(1 − C²)^{−7/2}].

This is derived from ∂_uβ = −1/(PS), ∂_uS = −C/(PS) and ∂_uC = 1/P. For the disc, Ξ^B_uu(w) = −f(1, w), and
E₄^B = H(1) is constant, where H(η) = ¼∫₀^η(η − s)²∫₀^{λs}(λs − w)2Ξ^B_uu.

The mean value theorem in (P, C), with |C ∓ w| ≤ w₁, gives |Ξ_uu(θ, ±w) − Ξ^B_uu(w)| ≤ M_Δ(w), where

M_Δ(w) = ‖ϱ″‖/(P₋⁴S⁵) + 3‖ϱ′‖²/(P₋⁵S⁵) + 10‖ϱ′‖C/(P₋⁴S⁶) + (3f(P₋, C)/P₋)e_ϱ + P₋⁻³[45C(1 − C²)^{−7/2} + 105C³(1 − C²)^{−9/2}]w₁,

evaluated at C = w + w₁ and S = √(1 − C²); M_Δ is nondecreasing in w. Exchanging the order of integration gives:
- |E₄ − H(h)| ≤ (λ²/24)∫₀^{h₊}M_Δ(λσ)(h₊ − σ)⁴dσ. The code bounds this by a 400-cell upper Riemann sum.
- |H(h) − H(1)| ≤ ‖v‖ sup|H′|. Here H′(η) = ½∫₀^η(η − s)Φ^B(λs)ds and |Φ^B(u)| = 2[(1 − u²)^{−3/2} − 1] ≤
  3u²(1 − u_m²)^{−5/2}, so |H(h) − H(1)| ≤ λ²‖v‖h₊⁴(1 − u_m²)^{−5/2}/8.

Hence osc E₄ ≤ 2 sup|E₄ − E₄^B| ≤ 0.6881λ²d at λ_m = 0.4. The main part contributes 0.1410 and the H-term 0.2031,
both doubled.

### 4.6 Exact algebra

From 𝓔 = E₄ − Q/6 we get:
- A := Q∘ψ − Q = 6(E₄∘ψ − E₄) − 6(𝓔∘ψ − 𝓔), so |A| ≤ 6 osc E₄ + 6C_*λ²B₁².
- B := F∘ψ/F − 1 ∈ [−C_*λ⁴B₁²/F₋, 0].
- Λ := Q/F. Lemma I at ψθ, together with Q∘ψ = (F∘ψ)³/(q∘ψ∘ψ), gives Λ² = (1 + e₁∘ψ)/((1 + A/Q)(1 + B)).

The self-reference is resolved exactly. F = c − λ²(E₄ − ΛF/6) gives F(1 − λ²Λ/6) = c − λ²E₄. Hence

q∘ψ = F²/Λ = (c̃ − λ²Ẽ)²Γ(Λ), with Γ(x) = 1/((1 − λ²x/6)²x),

where ē is the midrange of E₄, Ẽ = E₄ − ē, |Ẽ| ≤ ẽ := ½osc E₄ and c̃ = c − λ²ē ≤ F₊ + λ²ẽ. With the constant
κ := c̃²Γ(1) and ψ a bijection,

‖q − κ‖ = ‖q∘ψ − κ‖ ≤ c̃₊²|Γ′|_max X* + (2c̃₊λ²ẽ + λ⁴ẽ²)Γ_max.  (4.1)

The remaining bounds:
- |e₁| ≤ e* := λ²[2h₊λ²B₁² + h₊F₊B₂ + 2dF₊B₁]/(F₋²P₋);
- a* := (6 osc E₄ + 6C_*λ²B₁²)/Q₋ and b* := C_*λ⁴B₁²/F₋;
- X₂ := (e* + a* + b* + a*b*)/((1 − a*)(1 − b*)) ≥ |Λ² − 1|, and X* := X₂/(1 + √(1 − X₂)) ≥ |Λ − 1|;
- Γ_max ≤ 1/((1 − λ²(1 + X*)/6)²(1 − X*)) and |Γ′|_max ≤ 1/((1 − λ²(1 + X*)/6)³(1 − X*)²);
- F ∈ [(1 − d)², (1 + d)²] and Q₋ = (1 − d)⁶/(1 + d)⁴.

### 4.7 Lemma S (stability of q = ϱh³) [proved]

Under (N) with d₂ ≤ δ₀ and any constant κ:

d₂ ≤ C_S′‖q − κ‖, with C_S′ = N_tot/(1 − N_tot ν_nl), N_tot = N₀ + N₁ + N₂ ≤ 3.2458 and
ν_nl = δ₀(6 + 4δ₀ + δ₀²). This gives C_S′ ≤ 4.0373.

*Proof.* Write q = 1 + 4v + v″ + Q_nl, with Q_nl = 6v² + 4v³ + v⁴ + v″(3v + 3v² + v³). Then
‖Q_nl‖ ≤ ‖v‖[6(‖v‖ + ‖v″‖) + 4δ₀(‖v‖ + ‖v″‖) + δ₀²(‖v‖ + ‖v″‖)] ≤ ν_nl d₂.

v has only the modes |k| ≥ 4, so v = T(q − κ − Q_nl), where T has multiplier 1/(4 − k²) on |k| ≥ 4 and 0 on k ∈ {0, ±2}.
T is convolution with K_T(θ) = g(2θ), where g(φ) = −¼ − (cos φ)/8 + (π − φ)(sin φ)/4 on [0, 2π]. This follows from
Σ_{j≥2}cos jφ/(j² − 1) = ½ + (cos φ)/4 − (π − φ)(sin φ)/2, checked against the Fourier series to the truncation
error 1.25·10⁻⁴.

K_T′ = 2g′(2θ). K_T″ = 4g″(2θ) + πδ_{πℤ}, because K_T′ jumps by π at θ ∈ πℤ. Consistently, ∂²T = P_{|k|≥4} − 4T.
Hence:
- N₀ = (1/2π)∫|g| ≤ 0.109717;
- N₁ = (1/2π)∫|2g′| ≤ 0.522782;
- N₂ = 1 + (1/2π)∫|4g″| ≤ 2.613288.

These are rigorous 6000-cell interval sums (`kernels.txt`); numerically N₀ ≈ 0.1095, N₁ ≈ 0.5223, N₂ ≈ 2.6119.
Then d₂ ≤ N_tot(‖q − κ‖ + ν_nl d₂). ∎

### 4.8 Conclusion and the monotonicity argument

Every bound in 4.4–4.7 is built from the atoms (each ≤ d), λ and d by sums, products and quotients of the form
x/(1 − y) or x/√(1 − y) with nonnegative nondecreasing x, y. Each of e*, a*, b*, X₂, X* and osc E₄ has the explicit
form λ²d·Ψ(λ, d), where Ψ is nondecreasing in λ ≤ λ_m and d ≤ δ₀. The λ² in the E₄ integral comes from the
substitution w = λσ, and M_Δ(λσ) is nondecreasing in λ. The same holds for the right-hand side of (4.1). Hence

d₂ ≤ C_S′·(4.1) ≤ C_A λ²d₄, with C_A := C_S′·[(4.1) evaluated at (λ_m, δ₀)]/(λ_m²δ₀).

Values (`propA.txt`):

| λ_m | B₁/d | B₂/d | osc E₄/(λ²d) | e*/(λ²d) | a*/(λ²d) | X*/(λ²d) | ‖q − κ‖/(λ²d) | C_A |
|---|---|---|---|---|---|---|---|---|
| 0.4 | 1.4231 | 1.5758 | 0.6881 | 1.7446 | 4.6449 | 3.2280 | 3.8022 | **15.3505** |
| ½ | 2.0770 | 2.3731 | 0.8585 | 2.6385 | 5.8670 | 4.3432 | 5.4999 | **22.2048** |

Evidence (`numerics.txt` (3)–(5)), on random bodies with d₄ = 0.0095, against the bounds computed with that d₄:
- Φ − F − λ²𝓔 = O(10⁻¹⁶);
- sup|𝓔′|, sup|𝓔″| and osc E₄ are 30 to 100 times below B₁, B₂ and the osc bound;
- d₂/(C_S′‖q − κ‖) ≤ 0.39.

## 5. Normalisation constant C₄ (M = 4) [proved for η ≤ 10⁻⁴; full-range value 357.6 failed]

Let h_L = 1 + f₁, η = ‖f₁‖_{C⁴} ≤ η₀ and a_i = ‖f₁^{(i)}‖. Steps 1–3 of `lem:normalise` give |z| = ν ≤ 3η and t. After a
rotation, χ = 0, and

h_{e^Y L} = N(1 + g), with N = p^{1/2}, g = f₁∘ϑ, ϑ′ = 1/p, p = cosh 2ν + sinh 2ν cos 2θ.

To see this: tan ϑ = e^{−2ν}tan θ, and e^{2ν}cos²θ + e^{−2ν}sin²θ = p.

Write σ = sinh 2ν ≤ 2νs₂, with s₂ = sinh(2ν₀)/(2ν₀), and E = e^{ν₀}. Then |p^{(j)}| ≤ 2^jσ and p^{−1} ≤ E².
- The explicit formulas for N′, …, N⁗ in terms of p and its derivatives give ‖(N − 1)^{(j)}‖ ≤ n_jν.
- The formulas for ϑ″, ϑ‴, ϑ⁗ give bounds T_j ≥ ‖ϑ^{(j)}‖.
- Faà di Bruno (g⁗ = f₁⁗ϑ′⁴ + 6f₁‴ϑ′²ϑ″ + f₁″(4ϑ′ϑ‴ + 3ϑ″²) + f₁′ϑ⁗) and Leibniz give
  ‖h_{e^Y L} − 1‖_{C⁴} ≤ 3η Σ_j n_j + Σ_i c_i a_i.
- mean N ≥ 1, because e^Y B has area π, so its mean width is at least 1 by the isoperimetric inequality.
  mean N ≤ √(cosh 2ν) by Jensen.
- So |t − 1| = t|mean h_{e^Y L} − 1| ≤ t m₁η, with m₁ = (√(cosh 6η₀) − 1)/η₀ + E, and t ≤ 1/(1 − Eη₀).
- f = t(h_{e^Y L} − 1) + (t − 1), so C₄ = t(3Σn_j + max_i c_i + m₁).

Values (`normalise4.txt`):
- η₀ = 10⁻⁴: n = (1.0002, 2.0006, 4.0024, 8.0096, 16.0385), max c_i = 1.0238 and **C₄ ≤ 95.19**;
- η₀ = 10⁻³: C₄ ≤ 96.91;
- η₀ = 10⁻²: C₄ ≤ 117.2;
- η₀ = 0.06 (the full range of the lemma): C₄ ≤ 483.4.

So "C₄ ≤ 357.6" is reached, and improved, on every range η₀ ≤ 10⁻² that Theorem C4 can use. On the full range
η ≤ 0.06 my crude triangle-inequality bounds on N⁗ and ϑ⁗ do not reach it [failed]. I do not claim the stated
full-range value is false. The leading constant is 3·31 ≈ 93, which comes from N − 1 ≈ ν cos 2θ with ν ≤ 3η.

## 6. Theorem C4 [proved]

**(a)** Let v ∈ C⁴ satisfy (N) and ‖v‖_{C⁴} ≤ Γ₄ = 0.01, and let K^D = λK with D ∈ (0, ½) and λ ∈ (0, 0.4]. Then K = B.

*Proof.* By `prop:reform`, λ < 1 and Φ_λ(K) ≡ c. Proposition A (d₄ ≤ 0.01) gives
d₂ ≤ C_Aλ²d₄ ≤ 15.36·0.01·λ² = 0.1536λ² ≤ 0.63λ². Also d₂ ≤ d₄ ≤ 0.01. Proposition C′ then gives v = 0. ∎

The same proof works for λ ∈ (0, ½], with C_A = 22.21 and c₀′ = 0.42, since 0.2221 ≤ 0.42.

**(b)** Let K be origin-symmetric with K^D = λK, D ∈ (½ − 1/9, ½), λ > 0 and ‖h_{AK} − 1‖_{C⁴} < γ₄ = 10⁻⁴ for some
A ∈ GL(2). Then K is an origin-centred ellipse.

*Proof.* Let L = AK. Then L^D = A(K^D) = λL. Lemma `lem:normalise` (η < 10⁻⁴ ≤ 0.06), together with §5, gives
L′ = te^Y L with h_{L′} = 1 + f, (N) and ‖f‖_{C⁴} ≤ 95.19·10⁻⁴ ≤ 0.0096 ≤ Γ₄. L′ is a linear image of K, so
L′^D = λL′.

By `prop:limit`(b) with r ≥ 0.99 and R ≤ 1.01, λ ≤ π(1.01/0.99)²(½ − D) < 3.2699/9 = 0.3633 ≤ 0.4. So (a) gives
L′ = B, and K = (te^Y A)^{−1}B. ∎

Any ε ≤ 0.12233 is admissible in place of 1/9 (`theoremC4.txt`).

**Variant (λ ≤ ½).** The same argument works for D ∈ (0.348, ½) with γ₄ = 10⁻⁴: π(1.01/0.99)²·0.152 = 0.4970 ≤ ½,
and (a) holds for λ ≤ ½. Any D > 0.34709 is admissible.

## 7. Statements believed false

None. Every stated constant is implied by the ones proved here; the only exception is the full-range C₄, for which
I have no proof (§5). The numerical evidence shows large slack in Propositions A and C′, about 25 to 100 times.

## 8. Files (`code_blind_C/`)

| file | content |
|---|---|
| `ia.py` | interval helpers (arcsin/arccos brackets by bisection, cell sums) |
| `multipliers.py` | μ and κ_D (Lemma M) and the D-series certificate, plus a numerical scan |
| `kernels.py` | N₀, N₁, N₂ (Lemma S), plus a Fourier check of the kernel |
| `propC.py` | Prop C′ chain: K and c₀′ for λ ≤ 0.4 and λ ≤ ½ |
| `propA.py` | Lemma D constant C_* and the Prop A chain C_A |
| `normalise4.py` | C₄ for η₀ ∈ {10⁻⁴, 10⁻³, 10⁻², 0.06} |
| `theoremC4.py` | assembly of Γ₄, γ₄, ε and the variant |
| `numerics.py` | double-precision evidence (first variation, Prop C′ ratio, Lemma I, Lemma D, B₁, B₂, osc E₄, Lemma S) |
