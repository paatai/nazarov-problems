# N123 — Constructor E (fifth pass): the tame cubic remainder (T2a′), (T1), (T2b) and uniform C³ rigidity

Curated by Paata Ivanisvili

Status: written incrementally on 2026-12-10 (started 11:03 UTC). Every claim is tagged
[proved] / [conditional on X] / [numerical] / [failed]. Notation is that of
`constructor_D.md` (§1 there) and of the paper `paper/flotation-homothety/main.tex`
("the paper"; labels lem:B1, lem:Rprime, prop:Cprime, … refer to it). Code: `code_E/`.

Correspondence with the fourth-pass labels, which already appear in main.tex: Lemma D.2 =
lem:chordid, D.3 = lem:chordid2, D.4 = lem:YW, D.5–D.6 = lem:E3, D.7 = prop:A3
(C′_A ≤ 100.75), D.8(a) = prop:rig3 (Γ₃ = 2.58·10⁻⁴), D.8(b) = thm:local3(a), D.10 =
lem:bilinear. (T2a′) is Problem prob:tame, and (T1), (T2b) and Theorem D.12 are the hypotheses
and the conclusion of Remark rem:conditional.

## 0. Summary

All three missing pieces are proved, and with them uniform C³ local rigidity (Theorem D.12 =
the conclusion of rem:conditional). Constants are for λ₀ = 2/5, certified in interval
arithmetic (`code_E/constants_E.py`).

1. **Key identity [proved, §1].** With R = |x|² = h² + h′² (x(β) = h(β)e(β) + h′(β)e′(β)),

       Φ_λ′(θ) = ½ ℓ(θ, λh(θ)) h′(θ) + (1/(4λ)) [R(τ⁺(θ)) − R(τ⁻(θ))].

   Equivalently 𝒢(θ,u) = ½[R(β₊(θ,u)) − R(β₊(θ,−u))]. Two more θ-derivatives only need
   R∘τ^± ∈ C² and ℓ(θ, λh(θ)) ∈ C²; f‴ enters linearly, with one factor 1/λ at most.
2. **(T2a′) = Problem prob:tame [proved, Theorem E.3, §3], in a stronger form.** Under (SA)
   and d₃ ≤ η₀,

       ‖N_λ(f)‴‖ ≤ (3.7252 d₁d₃ + 4.1626 d₂²)/λ + 5.5059 d₁d₃ ≤ 5.9276 (d₃ + d₂/λ)(d₂ + d₁/λ).

   So C_N ≤ 5.9276. The term d₁d₂/λ² that the right side of (T2a′) allows is not needed.
3. **(T2b) [proved, Proposition E.4, §4].** For 0 < κ ≤ ½, 0 < λ ≤ sin(κ/16),
   N₀ = ⌈κ/λ⌉ and π-periodic G ∈ C(T) with Ĝ_k = 0 for |k| ≤ N₀: ‖G‖ ≤ C_L(κ)‖L_λG‖, with
   C_L(κ) ≈ 37κ⁻² explicit (C_L(0.091) ≤ 4478.3). Proof: Neumann series plus Bohr–Favard
   above |k|β₀ = 3; on the band, the classes k ≡ 0, 2 (mod 4), Poisson summation and the
   Carlson inequality ‖φ̌‖_{L¹} ≤ (‖φ‖₂‖φ′‖₂)^{1/2}.
4. **(T1) [proved, Proposition E.5, §5], for every split f = f_< + f_> (f_< ∈ C⁴).** For
   normalised solutions with d₃ ≤ η₀,
   d₂ ≤ 2.2200λ²‖ϱ_<″‖ + 7.5917λ‖ϱ_>′‖ + 179.50λ²d₃ + 14.761λd₁d₂, where
   ϱ_≶ = f_≶ + f_≶″. Proof: the C⁴ derivative enters (E3), (E4) only through P₁(s) − P₁(−s)
   at points 2|s| ≤ 2λh₊ apart.
5. **Theorem E.6 = Theorem D.12 [proved, §6].** (a) Every normalised solution with
   ‖f‖_{C³} ≤ γ_u = 2.29·10⁻⁷ and λ ∈ (0, 2/5] is the disc. (b) If K^D = λK with
   D ∈ (7/18, ½) and ‖h_{AK} − 1‖_{C³} < γ′_u = 1.87·10⁻⁹ for some A ∈ GL(2), then K is an
   ellipse. The neighbourhood does not depend on D, so this is the paper's Theorem C4
   (thm:local) with C³ in place of C⁴ (and 1.87·10⁻⁹ in place of 3.8·10⁻⁷).

What is used from earlier passes: the paper's lemmas in §ss:setup–§ss:linear,
lem:normalise, prop:limit and prop:reform; constructor D's Lemmas D.2–D.4 and Proposition D.7
(= lem:chordid, lem:chordid2, lem:YW, prop:A3, all verified in the fourth pass). Nothing is
conditional. The checks recorded as [numerical] are evidence only.

---

## 1. The key identity (Lemma E.1) [proved]

Standing assumptions in §§1–3: (SA), and f ∈ C³ where stated. As in the paper, for
|u| < h(θ), β₊(θ,u) is the normal angle of the upper endpoint x(β₊) = u e(θ) + b(θ,u) e′(θ)
of the chord at level u, ℓ = b(θ,u) + b(θ,−u), u₁ = λh(θ) ≤ u₀ < h₋, and
τ⁻(θ) = β₊(θ, u₁), τ⁺(θ) = β₊(θ, −u₁) (so τ^∓ = τ₁^∓ of lem:firstvar).

**Lemma E.1.** Let K be origin-symmetric with h ∈ C²(T), h + h″ > 0, and let R = h² + h′².

- (a) R(β₊(θ,u)) = u² + b(θ,u)² for |u| < h(θ).
- (b) 𝒢(θ,u) := ½(b(θ,u)² − b(θ,−u)²) = ½[R(β₊(θ,u)) − R(β₊(θ,−u))].
- (c) For 0 < λ with λ max h < min h,

      Φ_λ′(θ) = ½ ℓ(θ,u₁) h′(θ) + (1/(4λ)) [R(τ⁺(θ)) − R(τ⁻(θ))].

*Proof.* (a) By (S1) of the paper, x(β) = h(β)e(β) + h′(β)e′(β), so |x(β)|² = R(β); and
x(β₊(θ,u)) = u e(θ) + b(θ,u) e′(θ) by lem:chord. (b) follows from (a) (the u² cancel).
(c) Lemma D.2(iv) of `constructor_D.md` ([proved], verified in the fourth pass) gives
Φ_λ′ = (h′/2)ℓ(u₁) − 𝒢(θ,u₁)/(2λ), and by (b), −𝒢(θ,u₁) = ½[R(τ⁺) − R(τ⁻)]. □

*Independent derivation of (c) (not needed).* The strip K ∩ {0 ≤ ⟨x,e(θ)⟩ ≤ u₁} has area
2λΦ_λ(θ). Computing ½∮det(x,dx) along its boundary (the chord at level u₁, the two boundary
arcs with normal angles in [τ⁻,ψ] and [ψ,τ⁺]+π, and the segment through 0) gives

    4λ Φ_λ(θ) = ∫_{τ⁻(θ)}^{τ⁺(θ)} h ϱ dβ + det(x(τ⁻(θ)), x(τ⁺(θ))),

and differentiating, with x(τ⁻) + x(τ⁺) = ℓ(θ,u₁)e′(θ) and ϱ(τ^∓)(τ^∓)′ sin(τ^∓ − θ) = b(±u₁) ∓ λh′,
gives (c) again. At the disc this is 4λΦ_λ(B) = 2β₀ + sin 2β₀.

*Remark (rotation).* (c) is the first variation formula
DΦ_λ(K)[g] = ½ℓ(θ,u₁)g(θ) + (1/(2λ))∫_{τ⁻}^{τ⁺} gϱ dβ applied to the rotation field g = h′,
because ∫_{τ⁻}^{τ⁺} h′ϱ = ½[R(τ⁺) − R(τ⁻)] (R′ = 2h′ϱ). It is this form that avoids the
transport identities of constructor D for the third derivative.

`code_E/identity_check_E.py` [numerical]: (c) agrees with spectral derivatives of the
quadrature Φ_λ to ≤ 1.4·10⁻¹³ on twelve bodies.

## 2. The endpoint maps (Lemma E.2) [proved]

Assume (SA) and f ∈ C³. Write a_i = ‖f^{(i)}‖, so d_j = a₀ + … + a_j. For ε ∈ {+1, −1} put

    u_ε = ελh,  τ_ε(θ) = β₊(θ, u_ε(θ))   (τ₊₁ = τ⁻, τ₋₁ = τ⁺),
    α = τ_ε − θ,  C = cos α,  S = sin α,  B_ε = b(θ, u_ε(θ)),  T_ε = τ_ε′ − 1,

and let the derivatives of f, ϱ, R be evaluated at τ_ε unless an argument is shown. Let

    δ̄ = (1+λ₀)η₀/(ϱ₋S₋),   κ_t = ϱ₊C₊δ̄(1+λ₀)/(ϱ₋S₋),
    c_τ = max{(1+δ̄)², C₊ + λ₀ + κ_t, δ̄(2+δ̄) + κ_t}/(ϱ₋S₋).

**Lemma E.2.** For each ε:

- (a) τ_ε ∈ C²(ℝ) and B_ε ∈ C²(ℝ), and

      τ_ε′ = (B_ε − u_ε′)/(ϱ(τ_ε)S),   T_ε = (f′(τ_ε)C − f″(τ_ε)S − u_ε′)/(ϱ(τ_ε)S),
      τ_ε″ = [f″C − f‴τ_ε′S − f′ST_ε − u_ε″ − T_ε(ϱ′τ_ε′S + ϱCT_ε)]/(ϱS),
      B_ε′ = (f′(τ_ε) − u_ε′C)/S,
      B_ε″ = [f″τ_ε′ − u_ε″C + u_ε′ST_ε]/S − (f′(τ_ε) − u_ε′C)CT_ε/S².

- (b) |T_ε| ≤ (a₂ + (C₊ + λ₀)a₁)/(ϱ₋S₋) ≤ (1+λ₀)d₂/(ϱ₋S₋) ≤ δ̄, |τ_ε − τ₀^∓| ≤ C_αd₁
  (lem:Rprime(b); τ₀^∓ = θ + π/2 ∓ β₀), and |τ_ε″| ≤ c_τ(a₁ + a₂ + a₃) ≤ c_τd₃.
- (c) |B_ε′| ≤ (1 + λ₀C₊)a₁/S₋ and
  |B_ε″| ≤ [(1 + δ̄ + λ₀C₊)a₂ + λ₀δ̄a₁]/S₋ + (1 + λ₀C₊)C₊δ̄a₁/S₋².

*Proof.* (a) By the derivative rules of the paper with m = 3, β₊ ∈ C² on {|u| < h(θ)}; since
|u_ε| ≤ u₀ < h₋ and u_ε ∈ C³, τ_ε ∈ C². B_ε = h(τ_ε)S + h′(τ_ε)C is C² because h′ ∈ C².
By eq:rules, τ_ε′ = β_θ + u_ε′β_u = (B_ε − u_ε′)/(ϱ(τ_ε)S), and T_ε follows from
B − ϱS = h′(τ)C − h″(τ)S = f′(τ)C − f″(τ)S (the paper's U). Since dC/dθ = −ST and dS/dθ = CT,
differentiating the numerator n = f′(τ)C − f″(τ)S − u′ gives
n′ = f″(τ)(τ′ − T)C − f‴(τ)τ′S − f′(τ)ST − u″ with τ′ − T = 1, and the denominator
d = ϱ(τ)S has d′ = ϱ′(τ)τ′S + ϱ(τ)CT; τ″ = T′ = (n′ − Td′)/d. Next,

    B′ = ϱ(τ)τ′C − h(τ)C + h′(τ)S = [(B − u′)C − h(τ)SC + h′(τ)S²]/S = (h′(τ) − u′C)/S,

using ϱ(τ)τ′S = B − u′ and B = h(τ)S + h′(τ)C; and h′ = f′. B″ is the derivative of this
quotient (f′ ∈ C², C, S ∈ C²).

(b) lem:B1 gives |C| ≤ C₊, S ≥ S₋, ϱ(τ) ∈ [ϱ₋, ϱ₊]; |u′| ≤ λ₀a₁. So
|T| ≤ (a₁C₊ + a₂ + λ₀a₁)/(ϱ₋S₋), which is ≤ (1+λ₀)d₂/(ϱ₋S₋) ≤ δ̄ because C₊ < 1. With
t = sup|T|, |n′| ≤ (C₊ + λ₀)a₂ + (1+t)a₃ + ta₁, |d′| ≤ (1+t)(a₁ + a₃) + ϱ₊C₊t and d ≥ ϱ₋S₋, so

    ϱ₋S₋|τ″| ≤ (1+t)²a₃ + (C₊ + λ₀)a₂ + t(2+t)a₁ + ϱ₊C₊t²,

and ϱ₊C₊t² ≤ ϱ₊C₊δ̄(1+λ₀)(a₁ + a₂)/(ϱ₋S₋) = κ_t(a₁ + a₂). This gives the bound.

(c) Directly from (a), (b), |u′| ≤ λ₀a₁, |u″| ≤ λ₀a₂, |τ′| ≤ 1 + δ̄. □

[numerical] `code_E/identity_check_E.py`: the resulting closed formula for Φ_λ‴ (§3)
agrees with spectral third derivatives of the quadrature Φ_λ to ≤ 2.5·10⁻⁸ (spectral
round-off level; ‖Φ_λ‴‖ ≈ 0.1–0.6). `code_E/endpoint_bounds_check_E.py`: on five families
with d₃ = 0.01 (including high modes up to 3/λ and a mode 2), λ = 0.4, 0.2, 0.05, 0.0125, both
endpoints, the ratios of |T|, |τ″|, |B′|, |B″| to their bounds in (b)–(c) are at most 0.893,
0.863, 0.966 and 0.956. The bounds hold and are nearly sharp at λ = λ₀.

## 3. The tame cubic remainder (Theorem E.3 = (T2a′)) [proved]

Recall N_λ(f) = Φ_λ(1+f) − Φ_λ(1) − L_λ f, with
L_λ f(θ) = cos β₀ f(θ) + (1/(2λ))∫_{τ₀⁻(θ)}^{τ₀⁺(θ)} f (lem:multipliers(c)), and let

    q = f² + f′²,   K₃ = (3 + δ̄ + 3λ₀C₊ + λ₀δ̄)/S₋ + (1 + λ₀C₊)C₊δ̄/S₋² + ½C_ℓ,
    K₁ = C_α + c_τ(1 + η₀) + (1+δ̄)²,   K₂ = (1+λ₀)(2+δ̄)/(ϱ₋S₋) + (1+δ̄)².

**Theorem E.3.** Assume (SA), f ∈ C³ and d₃ ≤ η₀. Then N_λ(f) ∈ C³ and

    ‖N_λ(f)‴‖ ≤ (K₁d₁d₃ + K₂d₂²)/λ + K₃d₁d₃ ≤ C_N (d₃ + d₂/λ)(d₂ + d₁/λ),

with C_N = max(K₁ + λ₀K₃, K₂). Numerical values (interval arithmetic, `code_E/constants_E.py`):
see the table at the end of this section.

*Proof.* **Step 1 (exact formula).** Φ_λ(1) is constant, and (L_λf)′ = cos β₀ f′ +
(1/(2λ))[f(τ₀⁺) − f(τ₀⁻)]. By Lemma E.1(c) with h′ = f′, ℓ = ℓ(θ,u₁) = B₊₁ + B₋₁ and
R = (1+f)² + f′² = 1 + 2f + q,

    N′ = ½(ℓ − 2cos β₀) f′ + (1/(2λ)) Σ_{±} ±[f(τ^±) − f(τ₀^±)] + (1/(4λ)) [q(τ⁺) − q(τ⁻)].   (3.1)

By Lemma E.2(a) every term is C² (f′, q ∈ C², τ^± ∈ C², ℓ ∈ C²), so N ∈ C³ and

    N‴ = (I) + (II) + (III),
    (I)   = ½ℓ″f′ + ℓ′f″ + ½(ℓ − 2cos β₀)f‴,
    (II)  = (1/(2λ)) Σ_± ±[f″(τ^±)(τ^±′)² − f″(τ₀^±) + f′(τ^±)τ^±″],
    (III) = (1/(4λ)) Σ_± ±[q″(τ^±)(τ^±′)² + q′(τ^±)τ^±″].

**Step 2 ((II)).** For each endpoint, by the mean value theorem and Lemma E.2(b),
|f″(τ) − f″(τ₀)| ≤ a₃C_αd₁, |f″(τ)||τ′² − 1| ≤ a₂ t(2+t) ≤ (1+λ₀)(2+δ̄)d₂²/(ϱ₋S₋), and
|f′(τ)τ″| ≤ c_τa₁d₃. Hence

    |(II)| ≤ (1/λ)[(C_α + c_τ)d₁d₃ + (1+λ₀)(2+δ̄)d₂²/(ϱ₋S₋)].

**Step 3 ((III)).** q′ = 2f′(f + f″) and q″ = 2ff″ + 2f″² + 2f′² + 2f′f‴, so |q′| ≤ 2a₁(a₀ + a₂)
≤ 2d₁d₂ and |q″| ≤ 2(a₀a₂ + a₁² + a₁a₃) + 2a₂² ≤ 2(d₁d₃ + d₂²), because
d₁d₃ = (a₀ + a₁)(a₀ + a₁ + a₂ + a₃) ≥ a₀a₂ + a₁² + a₁a₃. With |τ′| ≤ 1 + δ̄, |τ″| ≤ c_τd₃ and
d₂ ≤ η₀:

    |(III)| ≤ (1/(2λ))·max_±|q″(τ)τ′² + q′(τ)τ″| ≤ (1/λ)[(1+δ̄)²(d₁d₃ + d₂²) + c_τη₀d₁d₃].

**Step 4 ((I)).** |ℓ − 2cos β₀| ≤ C_ℓd₁ (lem:Rprime(a)); |ℓ′| ≤ 2 max|B_ε′|, |ℓ″| ≤ 2 max|B_ε″|.
By Lemma E.2(c), and a₁a₂, a₁², d₁a₃ ≤ d₁d₃,

    |(I)| ≤ a₁ max|B″| + 2a₂ max|B′| + ½C_ℓd₁a₃ ≤ K₃ d₁d₃.

**Step 5.** Adding Steps 2–4 gives the first inequality. For the second, λ ≤ λ₀ gives
K₃d₁d₃ ≤ λ₀K₃d₁d₃/λ, and (d₃ + d₂/λ)(d₂ + d₁/λ) ≥ d₃d₁/λ + d₂²/λ. □

*Remarks.*
1. Only the differences f″(τ^±) − f″(τ₀^±) and the deformation (τ^±)′ − 1 = O(d₂) carry the
   factor 1/λ; no third derivative of f is ever multiplied by 1/λ without a factor d₁ (from
   |τ − τ₀| ≤ C_αd₁ or from f′(τ)τ″). This is the structural content of (T2a′).
2. No Wiener-algebra (ℓ¹) estimate is used; the proof is a pointwise computation, so the
   Beurling–Helson obstruction recorded in `constructor_D.md` §8.2 is irrelevant here.
3. [heuristic] The bound is consistent with the symbol of Lemma D.10: low × high gives
   k³|j|/λ·|f̂_j||f̂_l| (type d₁d₃/λ), high × high with output |k| ≈ 1/λ gives
   k²|jl|/λ·|f̂_j||f̂_l| ≲ (d₂²)/λ when |j| ≈ |l| ≳ 1/λ.

[numerical] `code_E/t2a_test_E.py` (closed formula, no round-off amplification): on the eight
families of constructor D's slaving test plus two more, with d₃ = 0.01 and
λ = 0.2, …, 0.00625, the ratio ‖N‴‖/[(d₁d₃ + d₂²)/λ] is ≤ 0.449 and does not grow as λ → 0
(constructor D's ratio ‖N‴‖/[(d₃ + d₂/λ)(d₂ + d₁/λ)] is ≤ 0.2245, consistent with D's 0.213 for
the quadratic part). `code_E/bilinear_vs_formula_E.py`: N‴(sg)/s² from the closed formula
agrees with Q‴(g) from the bilinear symbol b(j,l) of Lemma D.10 with relative error
∝ s (1.2–2.0·10⁻³ at s = 10⁻², 10⁻⁵ at s = 10⁻⁴), an independent check of Step 1.

**Constants of §§2–3** (λ₀ = 2/5, η₀ = 1/100; mpmath interval arithmetic with outward
rounding and directed decimal rounding, `code_E/constants_E.py`, output in
`code_E/constants_E_output.txt`). The paper's constants are recomputed in the same script and
agree with its Table tab:constants (C_ℓ ≤ 3.26292, C_α ≤ 1.53800, S₋ ≥ 0.910276).

| constant | upper bound |
|---|---|
| δ̄ | 0.01554 |
| κ_t | 0.01010 |
| c_τ | 1.14441 |
| K₁ | 3.72516 |
| K₂ | 4.16251 |
| K₃ | 5.50587 |
| C_N = max(K₁ + λ₀K₃, K₂) | 5.92751 |

So **‖N_λ(f)‴‖ ≤ (3.7252 d₁d₃ + 4.1626 d₂²)/λ + 5.5059 d₁d₃ ≤ 5.9276 (d₃ + d₂/λ)(d₂ + d₁/λ)**
[proved]. The numerical ratio 0.449 above shows the constants are not far from optimal for
the first form.

---

## 4. Inversion on high frequencies (Proposition E.4 = (T2b)) [proved]

Notation: sinc x = (sin x)/x; for 0 < λ ≤ λ₀ put β₀ = arcsin λ and b = β₀/λ ≥ 1. For
G ∈ C(T) π-periodic, Ĝ_k is its k-th Fourier coefficient (only even k occur).

**Proposition E.4.** Let 0 < κ ≤ ½, β₁ = κ/16, λ₁ = sin β₁, c₁ = cos β₁, b₁ = β₁/λ₁ and
x_c = 3. Let 0 < λ ≤ λ₁ and N₀ = ⌈κ/λ⌉. If G ∈ C(T) is π-periodic and Ĝ_k = 0 for
|k| ≤ N₀, then

    ‖G‖ ≤ C_L(κ) ‖L_λG‖,   C_L(κ) = 4/(c₁ − πb₁/(2x_c)) + (n₀ₐn₀_b)^{1/4} + (n₂ₐn₂_b)^{1/4},

where, with m_lo = 71/480, m_mid = 1 − 1/1536 − sin 1 and m_hi = c₁ − b₁/π,

    n₂ₐ = 2[8/(3m_lo²κ³) + (π−1)/m_mid² + (6−π)/m_hi²],
    n₂_b = 4[28/(3m_lo²κ⁵) + 32b₁²/(45m_lo⁴κ⁵) + 1/(x_c m_mid²) + (3b₁/4)²((π−1)/m_mid⁴ + (6−π)/m_hi⁴)],
    n₀ₐ = 2[π/c₁² + (6−π)/m_hi²],
    n₀_b = 4[2/(κc₁²) + 1/(x_c m_hi²) + b₁²/(27c₁⁴) + (3b₁/4)²((π−1)/c₁⁴ + (6−π)/m_hi⁴)].

For κ = 0.091 (the value used in §6): λ₁ ≥ 5.6874·10⁻³ and **C_L ≤ 4478.3**; in general
C_L(κ) = 36.95κ⁻²(1 + O(κ³)) + O(κ^{−1/4}) as κ → 0. The order κ⁻² is optimal: a single
frequency k ≡ 2 (mod 4) with kβ₀ ≈ κ has 1/m_k ≈ 6/κ².

*Relation to rem:conditional.* Applied to G = g‴ for g ∈ C³ with ĝ_k = 0 for |k| ≤ N₀
(L_λ commutes with d/dθ on C³), Prop E.4 is (T2b) of rem:conditional:
‖g‴‖ ≤ C_L(κ)‖(L_λg)‴‖, for 0 < λ ≤ sin(κ/16) instead of λ ≤ κ/2. The restriction to
λ ≤ sin(κ/16) only makes the case λ > λ₁ of §6 larger; that case is handled by prop:A3.

*Proof.* **Step 0 (the symbol in two classes).** By lem:multipliers(a), for even k,
m_k = cos β₀ + i^k b sinc(kβ₀). So m_k = μ_c(kβ₀) for k ≡ c (mod 4), c ∈ {0, 2}, where

    μ₀(x) = cos β₀ + b sinc x,   μ₂(x) = cos β₀ − b sinc x = b[sinc(2β₀) − sinc x],

using b sinc(2β₀) = sin 2β₀/(2λ) = cos β₀. Both are even. Since arcsin(t)/t is increasing,
1 ≤ b ≤ b₁, and cos β₀ ≥ c₁ because β₀ ≤ β₁.

**Step 1 (bounds for μ_c on κ/2 ≤ x ≤ 6).**
- On [κ/2, 1]: sinc(2β₀) ≥ 1 − 2β₀²/3 (from sin y ≥ y − y³/6) and sinc x ≤ 1 − x²/6 + x⁴/120.
  Also 2β₀²/3 ≤ κ²/384 ≤ x²/96 because κ ≤ 2x. Hence, with b ≥ 1,
  μ₂(x) ≥ x²(1/6 − 1/120 − 1/96) = m_lo x².
- On [1, π]: sinc decreases on [0, π], so sinc x ≤ sin 1, and sinc(2β₀) ≥ 1 − κ²/384 ≥ 1 − 1/1536.
  Hence μ₂ ≥ m_mid ≥ 0.15787.
- On [π, 6]: |sinc x| ≤ 1/π, so μ₂, μ₀ ≥ m_hi ≥ 0.68167 (for κ = 0.091; m_hi > 0 is needed and
  holds for every κ ≤ ½).
- On [0, π]: sinc ≥ 0, so μ₀ ≥ cos β₀ ≥ c₁.
- Derivatives: μ_c′ = ∓b sinc′, and −sinc′(x) = x∫₀¹σ² sinc(xσ)dσ gives |sinc′(x)| ≤ x/3; also
  |sinc′(x)| ≤ 1/x + 1/x² ≤ 3/4 for x ≥ 2. So |μ_c′| ≤ b₁x/3 on [0, 1] and ≤ 3b₁/4 on [1, 6].

**Step 2 (cut-offs).** Let w(x) = min{1, max{0, 2|x|/κ − 1}} (0 for |x| ≤ κ/2, 1 for |x| ≥ κ)
and v(x) = min{1, max{0, 2 − |x|/x_c}} (1 for |x| ≤ x_c, 0 for |x| ≥ 2x_c). Let V be the
Fourier multiplier with symbol v(kβ₀). Since v = 2F_{2x_c} − F_{x_c} with
F_a(x) = max{0, 1 − |x|/a}, and k ↦ F_a(kβ₀) is even, convex and decreasing to 0 on k ≥ 0,
its kernel is a non-negative function of mass F_a(0) = 1 (the classical criterion for
convex sequences: the kernel is Σ_{n≥0}(n+1)Δ²c_n·Fejér_n ≥ 0). Hence ‖V‖_{C→C} ≤ 3 and
‖I − V‖ ≤ 4. V and L_λ are Fourier multipliers bounded on C(T), so they commute.

**Step 3 (high part).** H := (I − V)G has Ĥ_k = 0 unless |k|β₀ > x_c. Let n_h be the least
such |k|, so n_h > x_c/β₀. Write L_λ = cos β₀·I + A_λ with
A_λH(θ) = (1/(2λ))[Ψ(θ + π/2 + β₀) − Ψ(θ + π/2 − β₀)], where Ψ is the mean-zero primitive
of H. Ψ has spectrum in |k| ≥ n_h, so the Bohr–Favard inequality gives
‖Ψ‖ ≤ (π/(2n_h))‖H‖, hence ‖A_λH‖ ≤ ‖Ψ‖/λ < (πβ₀/(2x_cλ))‖H‖ ≤ (πb₁/(2x_c))‖H‖. So

    ‖H‖ ≤ ‖L_λH‖/(c₁ − πb₁/(2x_c)) = ‖(I − V)L_λG‖/(c₁ − πb₁/(2x_c)) ≤ 4‖L_λG‖/(c₁ − πb₁/(2x_c)).

**Step 4 (low and middle part: Poisson summation and Carlson's inequality).** Let
φ_c(x) = w(x)v(x)/μ_c(x) for κ/2 ≤ |x| ≤ 6 and φ_c = 0 otherwise. By Step 1, φ_c is even,
continuous, piecewise C¹ and supported in [−6, 6], so φ_c ∈ H¹(ℝ). For k ≡ c (mod 4) and
|k| > N₀ we have |k|β₀ ≥ (N₀ + 1)λ > κ, so w(kβ₀) = 1 and

    (VG)^_k = v(kβ₀)Ĝ_k = φ_c(kβ₀) m_k Ĝ_k = φ_c(kβ₀) (L_λG)^_k,

and both sides vanish for |k| ≤ N₀. Let P₀, P₂ be the class projections
P₀F = ½(F + F(· + π/2)), P₂F = ½(F − F(· + π/2)) (norm ≤ 1 on C(T); (P_cF)^_k = F̂_k for
k ≡ c (mod 4), 0 otherwise). Then VG = T₀P₀L_λG + T₂P₂L_λG, where T_c is the multiplier
with symbol φ_c(kβ₀) on class-c functions.

*Norm of T_c.* A class-c function is F(θ) = e^{icθ}g(4θ) with g ∈ C(ℝ/2πℤ), ĝ_n = F̂_{4n+c}
(g is 2π-periodic because F(θ + π/2) = i^cF(θ)). Then T_cF(θ) = e^{icθ}(S_cg)(4θ), where S_c
has symbol s_n = φ̃(εn), with φ̃ = φ_c(· + cβ₀) and ε = 4β₀. Let ψ(t) = (2π)⁻¹∫φ̃(ξ)e^{itξ}dξ.
By Plancherel, I₀ := ∫|ψ|² = (2π)⁻¹‖φ̃‖₂² and I₁ := ∫t²|ψ|² = (2π)⁻¹‖φ̃′‖₂² (tψ is the
inverse transform of iφ̃′). By Cauchy–Schwarz with weight a + bt² (a, b > 0),
∫|ψ| ≤ (aI₀ + bI₁)^{1/2}(∫dt/(a + bt²))^{1/2} = (aI₀ + bI₁)^{1/2}(π/√(ab))^{1/2}; with
aI₀ = bI₁ this is (2π√(I₀I₁))^{1/2}, i.e. Carlson's inequality
‖ψ‖_{L¹(ℝ)} ≤ (‖φ̃‖₂‖φ̃′‖₂)^{1/2} = (‖φ_c‖₂‖φ_c′‖₂)^{1/2}. By Poisson
summation the periodisation P(t) = Σ_m ε⁻¹ψ((t + 2πm)/ε) lies in L¹(T), has
∫_T|P| ≤ ‖ψ‖_{L¹(ℝ)} and ∫_T P(t)e^{−int}dt = φ̃(εn) (Fourier inversion, ψ ∈ L¹, φ̃
continuous). So S_cg = ∫_T P(t)g(· − t)dt, and

    ‖T_c‖ = ‖S_c‖ ≤ (‖φ_c‖₂‖φ_c′‖₂)^{1/2},   uniformly in λ ∈ (0, λ₁].

*The L² norms.* By Step 1 (φ_c is even, so ‖·‖₂² = 2∫₀^∞):
‖φ₂‖₂² ≤ 2[∫_{κ/2}^1 (m_lo x²)⁻² + (π − 1)m_mid⁻² + (6 − π)m_hi⁻²] ≤ n₂ₐ. Next
|φ_c′|² ≤ 2|(wv)′|²/μ_c² + 2|μ_c′|²/μ_c⁴, with |(wv)′| = 2/κ on (κ/2, κ), = 1/x_c on (x_c, 2x_c),
and 0 elsewhere; on (x_c, 2x_c) we use μ₂ ≥ m_mid. With ∫_{κ/2}^κ x⁻⁴ = 7/(3κ³) and
∫_{κ/2}^1 x²·x⁻⁸ ≤ 32/(5κ⁵), this gives ‖φ₂′‖₂² ≤ n₂_b. The bounds ‖φ₀‖₂² ≤ n₀ₐ and
‖φ₀′‖₂² ≤ n₀_b follow in the same way from μ₀ ≥ c₁ on [0, π] and μ₀ ≥ m_hi on [π, 6].

**Step 5.** ‖G‖ ≤ ‖VG‖ + ‖(I − V)G‖ ≤ [Σ_c (‖φ_c‖₂‖φ_c′‖₂)^{1/2} + 4/(c₁ − πb₁/(2x_c))]‖L_λG‖. □

*Remarks.*
1. The two classes are needed because m_k contains the factor i^k: 1/m_k is not of the form
   φ(kβ₀) for one function φ, but it is φ_c(kβ₀) on each class. μ₂ vanishes to second order
   at x = 2β₀ (the modes ±2, removed by the frequency cut); this is the source of the κ⁻².
2. The proof uses only the C(T) norm and Fourier multipliers whose norm is controlled by
   ‖φ‖₂, ‖φ′‖₂ on ℝ. This is why it is uniform in λ: on each class the symbol is a function
   of kβ₀ that depends on λ only through cos β₀ ∈ [c₁, 1] and b ∈ [1, b₁], and the bounds of
   Step 1 hold uniformly in these parameters.

[numerical] `code_E/t2b_check_E.py`, κ = 0.091, λ = 0.005, 0.0025, 0.00125: the true
C(T)-norms of T₂ (L¹ norm of the periodic kernel, by FFT) are 1026, 1181, 1150. The Carlson
values (‖φ₂‖‖φ₂′‖)^{1/2}, computed by quadrature, are 1409, 1387, 1382, below the certified
(n₂ₐn₂_b)^{1/4} ≤ 4462.9. For T₀ the true norm is 1.9, the Carlson value 2.8, and the
certified (n₀ₐn₀_b)^{1/4} ≤ 7.0. The single-frequency lower bounds max_{|k|>N₀} 1/|m_k| are
500, 667 and 702.

---

## 5. The two-scale expansion step (Proposition E.5 = (T1)) [proved]

Notation of the paper (§ss:setup, lem:B1, lem:xi): along the chord at level u,
β = β₊(θ,u), α = β − θ, S = sin α, C = cos α, P = ϱ(β), P₁ = ϱ′(β), U = f′(β)C − f″(β)S,
V = f″(β)C + f′(β)S; eq:rules: β_u = −1/(PS), D_uS = Cβ_u, D_uC = −Sβ_u, D_uP = P₁β_u.
From these, D_uU = P₁/P and D_uV = −CP₁/(PS) (direct computation: the f″ terms cancel).
Ξ = ∂²_ub = −1/(PS³), Λ = ∂²_uℓ = Ξ(u) + Ξ(−u), 𝓜 = λ²𝓔′ = Φ_λ′ − F′, and W is as in
Lemma D.3(b) of `constructor_D.md`. Put

    X₃ = ‖λ²𝓔″‖ = ‖𝓜′‖ = ‖F″‖ (when Φ_λ is constant),   X₄ = osc(𝓔 − Ψ₂).

Constants (λ₀ = 2/5; all suprema over P ∈ [ϱ₋,ϱ₊], |C| ≤ C₊, S ≥ S₋):

    A_max = 1/(ϱ₋S₋²) + 2η₀/(ϱ₋²S₋³) + η₀²/(ϱ₋³S₋⁴),
    a_A = 3η₀/(ϱ₋³S₋³) + 2C₊/(ϱ₋²S₋⁴) + 2η₀(2η₀/(ϱ₋⁴S₋⁴) + 3C₊/(ϱ₋³S₋⁵)) + 2η₀²/(ϱ₋⁴S₋⁴)
          + η₀²(3η₀/(ϱ₋⁵S₋⁵) + 4C₊/(ϱ₋⁴S₋⁶)),
    a_V = C₊/(ϱ₋²S₋⁴) + η₀/(ϱ₋³S₋⁴) + 3C₊/(ϱ₋²S₋⁵),
    a_U = η₀[(1 + 2C₊)/(ϱ₋³S₋⁵) + 2C₊η₀/(ϱ₋⁴S₋⁶) + 5C₊²/(ϱ₋³S₋⁷)],   a_W = a_A + a_V + 3a_U,
    a_P = 3η₀/(ϱ₋⁵S₋⁵) + 4C₊/(ϱ₋⁴S₋⁶),
    a_Δ = 3(1 + 4C₊²)/(ϱ₋⁴S₋⁷) + C₊(15 + 20C₊²)/(ϱ₋³S₋⁹) + 2C₊/(ϱ₋⁴S₋⁶),   a_Λ = a_P + 3a_Δ,
    e₃₀ = ξ₀h₊²/2 + ξ₀h₊η₀ + h₊³a_W/6,  e₃< = h₊³A_max/(6ϱ₋S₋),  e₃> = h₊²A_max/2,  e₃q = 2ξ₀h₊,
    e₄₀ = h₊⁵a_Λ/60 + M₄^Bh₊⁴/24,  e₄< = h₊⁵/(60ϱ₋⁴S₋⁵),  e₄> = h₊⁴/(12ϱ₋³S₋⁴),
    Ω = C_SF₊²/(Q₋(Q₋ + F₋)),  α₃ = ΩF₊³h₊(1 + κ₃δ_max)/(F₋²ϱ₋),  α₄ = 6ΩQ₊,
    α₀ = (3π/2)C_SF₊²C_{E2}/Q₋ + Ω[(π/2)F₊²κ₃C_{E2}/F₋
          + F₊²(1 + κ₃δ_max)(2h₊λ₀²C_{E2}² + 2F₊C_{E2})η₀/(F₋²ϱ₋) + 6Q₊C_*C_{E2}²η₀],
    A_< = α₃e₃< + α₄e₄<,  A_> = α₃e₃> + α₄e₄>,  A₀ = α₀ + α₃e₃₀ + α₄e₄₀,  A_q = α₃e₃q.

| constant | upper bound | constant | upper bound |
|---|---|---|---|
| A_max | 1.24625 | α₃ | 5.45645 |
| a_W | 4.11353 | α₄ | 31.67664 |
| a_Λ | 93.09236 | α₀ | 94.77009 |
| e₃₀, e₃<, e₃>, e₃q | 1.40295, 0.23747, 0.63565, 2.70518 | **A_<** | **2.21998** |
| e₄₀, e₄<, e₄> | 2.43295, 0.02918, 0.13017 | **A_>** | **7.59166** |
| | | **A₀** | **179.49268** |
| | | **A_q** | **14.76064** |

**Proposition E.5.** Assume (SA) with λ₀ = 2/5, f ∈ C³(T), d₃ ≤ η₀,
f̂₀ = f̂₂ = f̂₋₂ = 0, and that Φ_λ(K) is constant. Let f = f_< + f_> be any decomposition into
π-periodic functions with f_< ∈ C⁴(T), and put ϱ_< = f_< + f_<″, ϱ_> = f_> + f_>″. Then

    d₂ ≤ A_< λ²‖ϱ_<″‖ + A_> λ‖ϱ_>′‖ + A₀ λ²d₃ + A_q λ d₁d₂.

Nothing is assumed about the size of ϱ_<″ or ϱ_>′ beyond finiteness.

*Proof.* Throughout, |s| ≤ u₀, so lem:B1 gives P ∈ [ϱ₋,ϱ₊], S ≥ S₋, |C| ≤ C₊,
|U|, |V| ≤ d₂, |P₁| ≤ d₃, and d₂ ≤ d₃ ≤ η₀.

**Step 1 (two-scale modulus of P₁).** Since ϱ = 1 + ϱ_< + ϱ_>,
|ϱ′(a) − ϱ′(b)| ≤ |a − b|‖ϱ_<″‖ + 2‖ϱ_>′‖. Since |∂_uβ₊| = 1/(PS) ≤ 1/(ϱ₋S₋) on the segment,
|β₊(θ,s) − β₊(θ,−s)| ≤ 2|s|/(ϱ₋S₋), and so

    |P₁(θ,s) − P₁(θ,−s)| ≤ 2|s|‖ϱ_<″‖/(ϱ₋S₋) + 2‖ϱ_>′‖.   (5.1)

**Step 2 (the odd part of W).** By Lemma D.3(b), regrouping the last term,

    W = −P₁𝒜 + V/(PS³) − 3U²C/(P²S⁵),   𝒜 := 1/(PS²) + 2U/(P²S³) + U²/(P³S⁴).

The functions 𝒜, V/(PS³), U²C/(P²S⁵) are C¹ in u (they contain f′, f″, ϱ at β, not ϱ′),
and by the rules above

    D_u𝒜 = [P₁/(P³S³) + 2C/(P²S⁴)] + 2[P₁/(P³S³) + U(2P₁/(P⁴S⁴) + 3C/(P³S⁵))]
           + [2UP₁/(P⁴S⁴) + U²(3P₁/(P⁵S⁵) + 4C/(P⁴S⁶))],
    D_u[V/(PS³)] = −CP₁/(P²S⁴) + VP₁/(P³S⁴) + 3VC/(P²S⁵),
    D_u[U²C/(P²S⁵)] = 2UP₁C/(P³S⁵) + U²[1/(P³S⁵) + 2CP₁/(P⁴S⁶) + 5C²/(P³S⁷)].

With |P₁| ≤ η₀ in the products and |P₁| ≤ d₃, |V| ≤ d₃, U² ≤ η₀d₃, |UP₁| ≤ η₀d₃ where a
factor d₃ is needed: |𝒜| ≤ A_max, |D_u𝒜| ≤ a_A, |D_u[V/(PS³)]| ≤ a_Vd₃,
|D_u[U²C/(P²S⁵)]| ≤ a_Ud₃. Writing
W(s) − W(−s) = −[P₁(s) − P₁(−s)]𝒜(s) − P₁(−s)[𝒜(s) − 𝒜(−s)] + [V/(PS³)]^{s}_{−s} − 3[U²C/(P²S⁵)]^{s}_{−s},

    |W(θ,s) − W(θ,−s)| ≤ A_max|P₁(θ,s) − P₁(θ,−s)| + 2|s| a_W d₃.   (5.2)

**Step 3 ((E3) in two-scale form).** By Lemma D.3(d), with 0 ≤ u₁ = λh ≤ λh₊ ≤ u₀,
|ℓ(u₁) − ℓ(0)| ≤ ξ₀u₁², |∂_uℓ(u₁)| ≤ 2ξ₀u₁, |∂_u𝒢(u₁) − ∂_u𝒢(0)| ≤ 2ξ₀d₂u₁ (all as in the
proof of Lemma D.5), |h″| ≤ d₂, |h′| ≤ d₁ and d₁² ≤ η₀d₃:

    |𝓜′| ≤ ½ξ₀h₊²λ²d₃ + 2ξ₀h₊λd₁d₂ + ξ₀h₊η₀λ²d₃ + |J|.

By (5.1), (5.2), ∫₀^{u₁}(u₁ − s)2s ds = u₁³/3 and ∫₀^{u₁}(u₁ − s)2 ds = u₁²,

    |J| ≤ (1/(2λ))∫₀^{u₁}(u₁ − s)|W(s) − W(−s)|ds
        ≤ λ²h₊³A_max‖ϱ_<″‖/(6ϱ₋S₋) + λh₊²A_max‖ϱ_>′‖/2 + λ²h₊³a_Wd₃/6.

Hence

    X₃ ≤ e₃₀λ²d₃ + e₃<λ²‖ϱ_<″‖ + e₃>λ‖ϱ_>′‖ + e₃qλd₁d₂.   (E3-2s)

**Step 4 ((E4) in two-scale form).** Follow the proof of the paper's (E4) (lem:E) with
∂²_uΛ replaced by ∂_uΛ, which exists for f ∈ C³. Since ℓ = b(u) + b(−u),
∂_uΛ(θ,s) = ∂_uΞ(θ,s) − ∂_uΞ(θ,−s), and by Lemma D.3(b) ∂_uΞ = ∂³_ub = −P₁/(P³S⁴) − 3C/(P²S⁵).
The disc has (Ξ^B)′(s) = −3s(1 − s²)^{−5/2} = −3C_B/S_B⁵ with C_B = s, S_B = (1 − s²)^{1/2}. So

    ∂_uΛ(θ,s) − (Λ^B)′(s) = Γ(θ,s) − Γ(θ,−s),   Γ := −P₁/(P³S⁴) − 3Δ,   Δ := C/(P²S⁵) − C_B/S_B⁵.

(i) P₁/(P³S⁴) at ±s: the difference is at most |P₁(s) − P₁(−s)|/(ϱ₋³S₋⁴) + |P₁(−s)|·2|s|a_P,
since |D_u(P⁻³S⁻⁴)| = |3P₁/(P⁵S⁵) + 4C/(P⁴S⁶)| ≤ a_P.
(ii) Δ is C¹ in u (it contains P = ϱ(β) but not ϱ′). Let Υ(P, α) = (1 + 4cos²α)/(P³sin⁷α)
and α_B = arccos s. Then D_u[C/(P²S⁵)] = 1/(P³S⁵) + 2CP₁/(P⁴S⁶) + 5C²/(P³S⁷)
= Υ(P, α) + 2CP₁/(P⁴S⁶), and d/ds[s(1 − s²)^{−5/2}] = (1 + 4s²)(1 − s²)^{−7/2} = Υ(1, α_B), so

    D_uΔ = [Υ(P, α) − Υ(1, α_B)] + 2CP₁/(P⁴S⁶).

Both (P, α) and (1, α_B) lie in the convex box [ϱ₋,ϱ₊] × I_α (lem:B1; |s| ≤ u₀ < C₊), with
|P − 1| ≤ d₂ and |α − α_B| ≤ d₁/S₋ (lem:B1). On the box |∂_PΥ| = 3(1 + 4C²)/(P⁴S⁷)
≤ 3(1 + 4C₊²)/(ϱ₋⁴S₋⁷) and |∂_αΥ| = |C|(15 + 20C²)/(P³S⁸) ≤ C₊(15 + 20C₊²)/(ϱ₋³S₋⁸). By the
mean value theorem, |D_uΔ| ≤ a_Δd₃, hence |Δ(s) − Δ(−s)| ≤ 2|s|a_Δd₃.

With (5.1) and |P₁(−s)| ≤ d₃,

    |∂_uΛ(θ,s) − (Λ^B)′(s)| ≤ 2|s|‖ϱ_<″‖/(ϱ₋⁴S₋⁵) + 2‖ϱ_>′‖/(ϱ₋³S₋⁴) + 2|s|a_Λd₃.

With 𝒟(θ,w) = Λ(θ,w) − Λ(θ,0) = ∫₀^w∂_uΛ(θ,s)ds and 𝒟^B likewise (lem:E),

    |𝒟(θ,w) − 𝒟^B(w)| ≤ w²(‖ϱ_<″‖/(ϱ₋⁴S₋⁵) + a_Λd₃) + 2w‖ϱ_>′‖/(ϱ₋³S₋⁴).

The paper's representation (𝓔 − Ψ₂)(θ) = ¼∫₀^h(h − v)²𝒟(θ,λv)dv (lem:psi2, lem:E) holds for
f ∈ C² (it uses only the definition of 𝓔 and Λ(θ,·) ∈ C⁰). With ∫₀^h(h−v)²v²dv = h⁵/30 and
∫₀^h(h−v)²v dv = h⁴/12,

    |(𝓔 − Ψ₂)(θ) − G_B(h(θ))| ≤ λ²h₊⁵(‖ϱ_<″‖/(ϱ₋⁴S₋⁵) + a_Λd₃)/120 + λh₊⁴‖ϱ_>′‖/(24ϱ₋³S₋⁴),

and |G_B(h(θ)) − G_B(1)| ≤ M₄^Bλ²h₊⁴d₀/48 as in lem:E. Taking twice the sum,

    X₄ ≤ e₄₀λ²d₃ + e₄<λ²‖ϱ_<″‖ + e₄>λ‖ϱ_>′‖.   (E4-2s)

**Step 5 (the chain of prop:A with X₃, X₄ in place of (E3), (E4)).** Let c, F = Φ₀(K) = c − λ²𝓔,
Q = −6Ψ₂ = F³/(q∘ψ), q = ϱh³, ψ = ψ_K and c′ = F(θ₀) be as in the proof of prop:A. F ∈ C²
by lem:identity, F′ = −λ²𝓔′, F″ = −𝓜′, so ‖F″‖ = X₃; and (E2) holds for f ∈ C³ (Lemma D.1).
The four steps of prop:A then give, word for word, with λ⁴d₃² ≤ λ₀²η₀λ²d₃, d₁λ²d₃ ≤ η₀λ²d₃ and
λ²d₃² ≤ η₀λ²d₃:

- Step 1: ‖Q − Q∘ψ‖ ≤ 6[C_*C_{E2}²η₀λ²d₃ + X₄] (lem:defect, (E2));
- Step 2: ‖e₁‖ ≤ [2h₊λ₀²C_{E2}²η₀λ²d₃ + h₊F₊X₃ + 2F₊C_{E2}η₀λ²d₃]/(F₋²ϱ₋), δ_F ≤ δ_max and
  ‖Q·(Q∘ψ) − c′²‖ ≤ F₊²[κ₃(π/2)C_{E2}λ²d₃/F₋ + (1 + κ₃δ_max)‖e₁‖] (lem:identity);
- Step 3: ‖Q − c′‖ ≤ [‖Q·(Q∘ψ) − c′²‖ + Q₊‖Q − Q∘ψ‖]/(Q₋ + F₋) and
  ‖q − c′²‖ ≤ [3F₊²(π/2)C_{E2}λ²d₃ + F₊²‖Q − c′‖]/Q₋;
- Step 4: d₂ ≤ C_S‖q − c′²‖ (lem:stability; f ∈ C², (N), d₀ ≤ η₀).

Collecting terms: d₂ ≤ α₃X₃ + α₄X₄ + α₀λ²d₃. Inserting (E3-2s) and (E4-2s) gives the claim. □

*Remarks.*
0. *Relation to rem:conditional.* For λ ≤ κ/2 and f_< = V_{N₀}f we have ‖ϱ_<″‖ ≤ ‖f_<‖_{C⁴},
   ‖ϱ_>′‖ ≤ (1 + (πλ/(2κ))²)‖f_>‴‖ ≤ (1 + π²/16)‖f_>‴‖ (Bohr–Favard twice, spectrum of f_> in
   |k| > κ/λ), and A_qλd₁d₂ ≤ A_qλ₀η₀d₂ can be absorbed. So (T1) of rem:conditional holds with
   η₁ = η₀, A_< ≤ 2.3593, A_> ≤ 13.045 without the factor κ⁻³, and A₀ ≤ 190.76
   (`constants_E_output.txt`). §6 uses Prop E.5 directly, which is sharper.
1. Special cases. With f_< = f, f_> = 0, ‖ϱ″‖ ≤ d₄ and A_qλd₁d₂ ≤ A_qλ₀η₀d₂ absorbed, it gives
   prop:A in the form d₂ ≤ (A_< + A₀)/(1 − A_qλ₀η₀)·λ²d₄ ≤ 193.2λ²d₄ (the paper: 189.3).
   With f_< = 0, f_> = f, ‖ϱ′‖ ≤ d₃ and A_qλd₁d₂ ≤ A_qη₀λd₃, it gives
   d₂ ≤ (A_> + A₀λ₀ + A_qη₀)λd₃ ≤ 79.6λd₃, a slightly better constant than D's
   C″_A = 100.75 in Prop D.7.
2. The point of the decomposition: in the proofs of (E3), (E4), the fourth derivative enters
   only through differences P₁(s) − P₁(−s) at two points 2|s| ≤ 2λh₊ apart. So only the
   modulus of continuity of ϱ′ at scale λ matters, and (5.1) splits it into a smooth part
   (Lipschitz, factor λ) and a rough part (bounded, no gain).

[numerical] `code_E/e3e4_2s_check_E.py` checks (E3-2s) and (E4-2s), which hold for every
body with (SA) and d₃ ≤ η₀ (Φ_λ constant is not needed for Steps 1–4). It uses five families
with d₃ = 0.01: random low modes, low + mode ≈ 1/λ, a pair near 1/λ, a pair near 3/λ, and
broadband up to 3/λ. It takes λ = 0.2, …, 0.0125 and the de la Vallée Poussin split with
κ = 0.091, 0.5, 2 and ∞. X₃ comes from spectral derivatives of quadrature values of
Φ_λ − Φ₀; X₄ from 𝓔 by quadrature and Ψ₂ = h³Ξ(θ,0)/6. All 100 ratios are ≤ 0.621 for
(E3-2s) and ≤ 0.344 for (E4-2s). The linearisation at the disc predicts limits
1/(6e₃<) ≈ 0.70 in the smooth regime and 0.318/e₃> ≈ 0.50 in the rough regime (the 0.317
of rem:m3); the computed ratios approach these values.

---

## 6. Uniform C³ local rigidity (Theorem E.6 = Theorem D.12) [proved]

Constants: λ₀ = 2/5, κ = 0.091, λ₁ = sin(κ/16) ∈ [5.68746·10⁻³, 5.68747·10⁻³],
C_L = C_L(κ) ≤ 4478.3 (Prop E.4), K₁, K₂, K₃ (Thm E.3), A_<, A_>, A₀, A_q (Prop E.5),
c′₀ = 0.026 (prop:Cprime), Γ₃ = 2.58·10⁻⁴ (Theorem D.8(a)), C₃ ≤ 122.24 (lem:normalise, M = 3,
η ≤ 0.01, as in the proof of Theorem D.8(b)), and

    B_< = 3[λ₁² + 4(κ + λ₁)²] ≤ 0.112279,   B_> = 1 + (πλ₁/(2κ))² ≤ 1.009639,
    K_Σ = K₁ + λ₁K₃ + K₂ ≤ 7.91898,
    γ_u = min{η₀, Γ₃λ₁, c′₀/(2A₀), 1/(4[4A_>B_>C_LK_Σ + A_qλ₁])}.

The four entries are ≥ 10⁻², 1.4673·10⁻⁶, 7.2426·10⁻⁵ and 2.29935·10⁻⁷, so
**γ_u = 2.29·10⁻⁷** is admissible. Also A_<B_< ≤ 0.24926 ≤ ¼.

**Theorem E.6.**
- (a) (normalised form) Let 0 < λ ≤ λ₀ and f ∈ C³(T) real, π-periodic, with (N)
  (f̂₀ = f̂_{±2} = 0) and ‖f‖_{C³} = d₃ ≤ γ_u = 2.29·10⁻⁷. If Φ_λ(1 + f) is constant, then f = 0.
- (b) (GL(2) form) Let K be origin-symmetric with K^D = λK for some D ∈ (7/18, ½) and λ > 0.
  If ‖h_{AK} − 1‖_{C³} < γ′_u = 1.87·10⁻⁹ for some A ∈ GL(2), then K is an ellipse centred
  at 0. The constant γ′_u does not depend on D.

*Proof of (a).* Since d₂ ≤ d₃ ≤ γ_u ≤ η₀, (SA) holds, d₃ ≤ η₀, and K = K₁ has h = 1 + f.
This covers fix m6 of `audit_hostile_D.md`: in this version (T1) and (T2) need only d₃ ≤ η₀.

*Case λ₁ < λ ≤ λ₀.* Prop D.7 ([proved], verified in the fourth pass) gives
d₂ ≤ C″_Aλd₃ ≤ C″_AΓ₃λ₁λ < C″_AΓ₃λ² ≤ c′₀λ², because Γ₃ ≤ c′₀/C″_A (the proof of
Theorem D.8(a): C″_A = 100.75, c′₀/C″_A ≥ 2.5806·10⁻⁴). prop:Cprime gives f = 0.

*Case 0 < λ ≤ λ₁.* Let N₀ = ⌈κ/λ⌉, f_< = V_{N₀}f (de la Vallée Poussin mean: symbol 1 for
|k| ≤ N₀, 0 for |k| ≥ 2N₀, linear in between; ‖V_{N₀}‖ ≤ 3) and f_> = f − f_<.

1. *Smooth part.* f_<″ = V_{N₀}f″ is a trigonometric polynomial of degree ≤ 2N₀ − 1 with
   ‖f_<″‖ ≤ 3a₂, so by Bernstein's inequality ‖f_<⁗‖ ≤ (2N₀)²‖f_<″‖. As λN₀ ≤ κ + λ₁,
   λ²‖ϱ_<″‖ ≤ 3(λ² + 4λ²N₀²)a₂ ≤ B_<d₂.
2. *Rough part.* f_> has spectrum in |k| ≥ N₀ + 1 > κ/λ, so the Bohr–Favard inequality,
   applied twice, gives ‖f_>′‖ ≤ (πλ/(2κ))²‖f_>‴‖ and ‖ϱ_>′‖ ≤ B_>‖f_>‴‖. Next, G = f_>‴ satisfies
   the hypotheses of Prop E.4, and L_λ(f_>‴) = (I − V_{N₀})(L_λf)‴ = −(I − V_{N₀})N_λ(f)‴,
   because L_λf = Φ_λ(1 + f) − Φ_λ(1) − N_λ(f) and the first two terms are constant (all
   operators here are Fourier multipliers; N_λ(f) ∈ C³ by Thm E.3). So
   ‖f_>‴‖ ≤ 4C_L‖N_λ(f)‴‖. By Theorem E.3 and d₁ ≤ d₂ ≤ d₃,
   λ‖N_λ(f)‴‖ ≤ (K₁ + λK₃)d₁d₃ + K₂d₂² ≤ K_Σd₂d₃. Hence λ‖ϱ_>′‖ ≤ 4B_>C_LK_Σd₃d₂.
3. *Closing.* Prop E.5 with this decomposition, d₁, d₃ ≤ γ_u and λ ≤ λ₁:

       d₂ ≤ [A_<B_< + (4A_>B_>C_LK_Σ + A_qλ₁)γ_u]d₂ + A₀λ²d₃ ≤ ¼d₂ + ¼d₂ + A₀λ²d₃.

   So d₂ ≤ 2A₀λ²d₃ ≤ 2A₀γ_uλ² ≤ c′₀λ², and prop:Cprime gives f = 0. □

*Proof of (b).* As in the proof of Theorem D.8(b), with γ₃(½ − D) replaced by γ′_u. Put
L = AK and η = ‖h_L − 1‖_{C³} < γ′_u < 0.01. lem:normalise (M = 3) gives K′ = te^YAK with
h_{K′} = 1 + f, (N) and ‖f‖_{C³} ≤ C₃η < Γ′ := C₃γ′_u ≤ 2.2859·10⁻⁷ ≤ γ_u. K′ is
origin-symmetric with K′^D = λK′ (affine invariance), and (1 − Γ′)B ⊂ K′ ⊂ (1 + Γ′)B, so
prop:limit(b) gives λ ≤ π((1 + Γ′)/(1 − Γ′))²(½ − D) < π((1 + Γ′)/(1 − Γ′))²/9 ≤ 0.349066 < λ₀.
By prop:reform, Φ_λ(K′) is constant, and (a) gives f = 0, i.e. K′ = B. So K is an ellipse. □

*Remarks.*
1. Theorem E.6(b) lowers the regularity in the paper's Theorem C4 (uniform C⁴ local rigidity
   for D ∈ (7/18, ½), neighbourhood 3.8·10⁻⁷) from C⁴ to C³, with neighbourhood 1.87·10⁻⁹. It
   strengthens Theorem D.8(b) (C³, neighbourhood γ₃(½ − D), not uniform). [proved]
2. The binding constraint is the absorption 4A_>B_>C_LK_Σγ_u ≤ ¼, and C_L ≈ 37κ⁻² comes from
   the degenerate class k ≡ 2 (mod 4) near kβ₀ ≈ κ. The sensitivity in κ is in
   `code_E/constants_E_output.txt`: γ_u ≈ 1.1·10⁻⁸, 4.5·10⁻⁸, 1.0·10⁻⁷, 1.8·10⁻⁷, 2.3·10⁻⁷ for
   κ = 0.02, 0.04, 0.06, 0.08, 0.091.
3. Not claimed: a version with λ₀ = ½ (D ∈ (0.348, ½)). Every step has a λ₀ = ½ analogue,
   but the constants were not recomputed.

---

## 7. Claims ledger

| item | statement | status | where |
|---|---|---|---|
| E.1 | R(β₊(θ,u)) = u² + b², 𝒢 = ½[R∘β₊(u) − R∘β₊(−u)], Φ_λ′ = ½ℓ(u₁)h′ + [R(τ⁺) − R(τ⁻)]/(4λ) | [proved] + [numerical] | §1 |
| E.2 | formulas for τ′, τ″, B′, B″ at the endpoints; bounds by δ̄, c_τ | [proved] | §2 |
| E.3 | ‖N_λ(f)‴‖ ≤ (K₁d₁d₃ + K₂d₂²)/λ + K₃d₁d₃; (T2a′) = prob:tame with C_N ≤ 5.9276 | [proved] + [numerical] | §3 |
| E.4 | (T2b): ‖G‖ ≤ C_L(κ)‖L_λG‖ if Ĝ_k = 0 for all k with absolute value ≤ ⌈κ/λ⌉, λ ≤ sin(κ/16); C_L(0.091) ≤ 4478.3 | [proved] + [numerical] | §4 |
| (E3-2s), (E4-2s) | two-scale forms of (E3), (E4), any split, f ∈ C³ | [proved] + [numerical] | §5 |
| E.5 | (T1): d₂ ≤ A_<λ²‖ϱ_<″‖ + A_>λ‖ϱ_>′‖ + A₀λ²d₃ + A_qλd₁d₂ | [proved] | §5 |
| E.5, Remark 0 | (T1) in the form of rem:conditional, η₁ = η₀, no κ⁻³ | [proved] | §5 |
| E.6(a) | normalised solutions with d₃ ≤ 2.29·10⁻⁷, λ ≤ 2/5, are the disc | [proved] | §6 |
| E.6(b) | uniform C³ rigidity for D ∈ (7/18, ½), γ′_u = 1.87·10⁻⁹ | [proved] | §6 |
| rem:conditional | its hypotheses (T1), (T2a), (T2b) and its conclusion | [proved] | §§3–6 |
| λ₀ = ½ version | — | not claimed | §6 |

There is no remaining gap in the argument. The smallest "missing lemma" of the fourth pass
(prob:tame) is Theorem E.3.

## 8. Points an auditor should check first

1. Lemma E.1(c): it is Lemma D.2(iv) (= lem:chordid(iv)) plus Lemma E.1(b). The strip-area
   derivation is a second, independent proof.
2. Lemma E.2(b): the bound for τ″, especially the term t·|d′|, and that ϱ′ = f′ + f‴ is
   bounded by a₁ + a₃.
3. Theorem E.3, Step 2: every term with 1/λ has a factor d₁ or d₂. Check
   |f″(τ) − f″(τ₀)| ≤ a₃|τ − τ₀| with |τ − τ₀| ≤ C_αd₁ (lem:Rprime(b)).
4. Proposition E.4: non-negativity of the kernel of k ↦ max{0, 1 − |k|β₀/a} for non-integer
   a/β₀ (convexity criterion); the Poisson step (ψ ∈ L¹ by Carlson); that P_c and T_c preserve
   C(T) and that T_c acts on class c only; and the lower bounds for μ_c in Step 1.
5. Proposition E.5, Step 4: (E4) with ∂_uΛ in place of ∂²_uΛ, and D_uΔ = [Υ(P,α) − Υ(1,α_B)]
   + 2CP₁/(P⁴S⁶).
6. Theorem E.6: L_λ(f_>‴) = −(I − V_{N₀})N_λ(f)‴. This needs N_λ(f) ∈ C³ (Theorem E.3) and
   that V_{N₀}, L_λ and d/dθ commute on C³.
7. Constants: the paper's constants are recomputed in `constants_E.py` (they agree with
   Table tab:constants). Γ₃, C₃, c′₀ and C″_A are taken from the verified fourth pass and the
   paper.

## 9. Files

- `constructor_E.md` (this file).
- `code_E/constants_E.py` → `constants_E_output.txt`: interval certification (40 digits,
  outward rounding) of every constant in §§3–6, the choice of κ, γ_u, γ′_u and the
  sensitivity table. Runs in about 0.3 s and ends with "all checks passed".
- `code_E/identity_check_E.py` → `identity_check_E_output.txt`: Lemma E.1(c) and the closed
  formula for Φ_λ‴ against spectral derivatives of quadrature values [numerical].
- `code_E/endpoint_bounds_check_E.py` → `endpoint_bounds_check_E_output.txt`: the bounds of
  Lemma E.2(b)–(c) on test bodies [numerical].
- `code_E/t2a_test_E.py` → `t2a_test_E_output.txt`: ‖N‴‖ from the closed formula on ten
  families, λ down to 0.00625 [numerical].
- `code_E/bilinear_vs_formula_E.py` → `bilinear_vs_formula_E_output.txt`: closed formula
  against the bilinear symbol of Lemma D.10 [numerical].
- `code_E/t2b_check_E.py` → `t2b_check_E_output.txt`: true kernel norms of T_c vs the
  Carlson bound [numerical].
- `code_E/e3e4_2s_check_E.py` → `e3e4_2s_check_E_output.txt`: (E3-2s), (E4-2s) on five
  families, four splits [numerical].

All scripts use `code_B/nb.py` (numerical scripts only) and numpy/mpmath. Each was run at
`nice -n 10` with at most 2 threads. The three scripts of §§1–3 were rerun after adding
`__main__` guards and reproduced their outputs byte for byte. Total run time is under
2 minutes, and all data files are under 10 kB.
