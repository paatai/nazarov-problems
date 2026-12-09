# N123 — Constructor D (fourth pass): local rigidity below C⁴

Curated by Paata Ivanisvili

Status: written incrementally on 2026-12-09. Every claim is tagged [proved] /
[conditional on X] / [numerical] / [failed]; a claims ledger is in §11. The
notation is that of the v3 paper `paper/flotation-homothety/main.tex` ("the
paper"); labels such as lem:E, prop:A, prop:Cprime refer to its statements.
Code is in `code_D/`; each script `X.py` writes `X_output.txt` (§12). Every
numerical constant below is an upper (or lower) bound certified by mpmath
interval arithmetic with outward rounding (`code_D/constants_D.py`, 40 digits).

---

## 0. Summary

Target: local rigidity of origin-symmetric solutions of K^D = λK near
ellipses in C^m, m < 4 (the paper's Theorem C4 = thm:local needs C⁴).

1. **Where C⁴ enters [proved].** Only in (E3) and (E4) of lem:E, through
   P₂ = ϱ″(β) in ∂²_θΞ and ∂²_uΞ (§2). All other steps hold for f ∈ C³
   (lem:identity, (E2)) or f ∈ C² (lem:defect, lem:stability, prop:Cprime,
   lem:normalise, prop:limit).
2. **Exact chord identities [proved].** Transport identity
   ∂_θb = −b ∂_ub − u; hence ∂_θℓ = −∂_u𝒢 and ∂_θ𝒢 = −∂_uℋ − uℓ for the
   chord moments 𝒢 = ½(b(u)² − b(−u)²) and ℋ = ⅓(b(u)³ + b(−u)³). Midpoint
   form Φ_λ′ = (h′/2)ℓ(u₁) − 𝒢(u₁)/(2λ), and an exact formula for
   (Φ_λ − Φ₀)″ that contains no fourth derivative (Lemmas D.2 and D.3).
   Corollary: Φ_λ(K) ∈ C³ whenever h_K ∈ C³, while Φ₀(K) is in general
   only C².
3. **C³ expansion estimates [proved], with sharp order in λ:**
   - (E3′) ‖λ²𝓔″‖ ≤ 1.6348·λ‖f‖_{C³};
   - (E4′) osc(𝓔 − Ψ₂) ≤ 1.7023·λ‖f‖_{C³} (λ₀ = 2/5).

   The factor λ (instead of λ²) cannot be removed (rem:m3; §7.1).
4. **C³ expansion step [proved]** (Prop D.7). Normalised solutions with
   ‖f‖_{C³} ≤ 0.01 satisfy ‖f‖_{C²} ≤ 100.75·λ‖f‖_{C³}.
5. **Local rigidity in C³ and C² with explicit, D-dependent neighbourhoods
   [proved]** (Theorems D.8 and D.9). Let K be origin-symmetric with
   K^D = λK and D ∈ (7/18, ½), and let A ∈ GL(2).
   - If ‖h_{AK} − 1‖_{C³} < 3.3·10⁻⁶·(½ − D), then K is an ellipse.
   - If ‖h_{AK} − 1‖_{C²} < 1.37·10⁻³·(½ − D)², then K is an ellipse.

   In normalised form, ‖f‖_{C³} ≤ 2.58·10⁻⁴·λ forces K = B (λ ≤ 2/5).
   The variants with λ₀ = ½ hold for D ∈ (0.348, ½) with 1.59·10⁻⁶ and
   1.14·10⁻³. To our knowledge these are the first rigidity statements
   below C⁴ with explicit dependence on D as D → ½. They are not uniform:
   the C³
   neighbourhood shrinks linearly, the C² one quadratically, in ½ − D.
6. **Bilinear symbol of D²Φ_λ at the disc [proved; numerically checked]**
   (Lemma D.10), with the exact identity b(2,2) = m₄ (ellipse family).
7. **Obstruction [proved; numerical]** (Prop D.11). On the class allowed
   by Prop D.7, i.e. ‖f‖_{C³} ≤ γ and ‖f‖_{C²} ≲ λ‖f‖_{C³}, the pairs
   a(cos Kθ + cos(K−6)θ) with K ≈ 1/λ have a quadratic low-mode response
   (3/128 + o(1))·γ/λ relative to their size. In C^{3,α} the response is
   ~γλ^{α−1}; in C⁴ it is bounded. So a uniform C³ result must use the
   equation at frequencies ≳ 1/λ (high-frequency slaving).
8. **Uniform C³ rigidity [conditional]** (Theorem D.12). It follows from
   a two-scale expansion step (T1) and a high-frequency slaving estimate
   (T2). **The smallest missing lemma is the tame C³ estimate (T2a′)**:

       ‖(Φ_λ(1+f) − Φ_λ(1) − L_λ f)‴‖ ≤ C_N (d₃ + d₂/λ)(d₂ + d₁/λ)

   for f ∈ C³ with (SA) and d₃ ≤ η₀, uniformly in λ ∈ (0, λ₀] (§8.3). It
   is supported at the quadratic level by the symbol of Lemma D.10, and
   numerically: the ratio is ≤ 0.213 over eight families for λ down to
   0.0125, with no growth [numerical]. The inversion (T2b) is a standard
   multiplier argument, and (T1) is a two-scale rerun of prop:A
   (sketched).
9. **C^{3,α} [conditional; sketch]:** neighbourhoods ∝ λ^{1−α}
   (∝ (½ − D)^{1−α}) (§9).
10. **Novelty and openness (§10).** We found no published or preprint
    result that gives local rigidity below C⁴, uniformly or explicitly, as
    D → ½. N123 is still open.

---

## 1. Setting and notation

As in the paper, §ss:setup.

- **Body and norms.** h = h_K = 1 + f, with f ∈ C^m(T) real (hence
  π-periodic); d_j = ‖f‖_{C^j} = Σ_{i≤j} ‖f^{(i)}‖ in sup norms.
- **Standing assumptions.**
  - (SA): d₂ ≤ η₀ = 1/100 and 0 < λ ≤ λ₀ ∈ {2/5, ½}.
  - (N): f̂₀ = f̂₂ = f̂₋₂ = 0.
- **Constants.**
  - h_± = ϱ_± = 1 ± η₀, u₀ = λ₀h₊, C₊ = u₀ + η₀, S₋ = (1 − C₊²)^{1/2},
    ξ₀ = 1/(ϱ₋S₋³).
  - F_±, Q_±, C_*, C_S, C_{E2}, M₄^B and κ₃, δ_max are as in tab:constants.
  - For λ₀ = 2/5: S₋ ≥ 0.91027, C₊ ≤ 0.4141, ξ₀ ≤ 1.3392, C_{E2} ≤ 1.2661,
    C_* ≤ 0.6069, C_S ≤ 7.8273, M₄^B ≤ 18.503.
- **Chord quantities.** For |u| < h(θ): β = β₊(θ,u) and
  - S = sin(β − θ), C = cos(β − θ), P = ϱ(β), P₁ = ϱ′(β);
  - U = b − PS and V = PC − u (the paper's V);
  - Ξ = ∂²_ub = −1/(PS³) and Λ(θ,u) = Ξ(θ,u) + Ξ(θ,−u) = ∂²_uℓ.

  Here b = b(θ,u) is the half chord to the left and ℓ(θ,u) = b(θ,u) + b(θ,−u)
  is the chord length.
- **Elementary bounds** (lem:B1, |u| ≤ u₀): |C| ≤ C₊, S ≥ S₋, |U|, |V| ≤ d₂,
  |P − 1| ≤ d₂, |P₁| ≤ d₃ (if f ∈ C³) and |β − θ − arccos u| ≤ d₁/S₋.
- **Derivative rules** (eq:rules): for f ∈ C^m, β₊ ∈ C^{m−1}, with
  β_θ = b/(PS) = 1 + U/(PS) and β_u = −1/(PS). Also D_uS = Cβ_u,
  D_uC = −Sβ_u and D_uP = P₁β_u.
- **Functionals.**
  - Φ_λ(K)(θ) = (1/(2λ))∫₀^{u₁} ℓ(θ,u) du, with u₁ = λh(θ) (eq:Phi).
  - F = Φ₀(K) = h b(θ,0), and Φ_λ − Φ₀ = λ²𝓔 with 𝓔 = 𝓔_λ(K) (lem:functionals).
  - Ψ₂ = Ψ₂(K) = h³Λ(θ,0)/12 = h³Ξ(θ,0)/6 (lem:psi2).
  - ψ = ψ_K, q = ϱh³ and Q = −6Ψ₂.
- **Linearisation at the disc** (lem:multipliers): L_λ has the symbol
  m_k = cos β₀ + i^k sin(kβ₀)/(kλ), with β₀ = arcsin λ.
  - The degenerate modes are S_low = {k ≡ 2 (mod 4), 6 ≤ |k| ≤ π/β₀},
    where m_k ≥ 16λ²/π². Elsewhere m_k ≥ μ_* = √3/2 − 1/3.
- **New notation** (not in the paper):
  - 𝒢(θ,u) = ½(b(θ,u)² − b(θ,−u)²) and ℋ(θ,u) = ⅓(b(θ,u)³ + b(θ,−u)³);
  - Y = ∂_u(b ∂_ub), W = ∂²_u(b² ∂_ub) + 2∂_ub + u ∂²_ub, 𝓜 = λ²𝓔′.

  In the code, W is called `V` and the paper's V is called `E`.

---

## 2. Where C⁴ enters (Lemma D.1) [proved]

**Lemma D.1.** In the proof of thm:local(a), the hypothesis f ∈ C⁴ is used
only in (E3) and (E4) of lem:E. The other ingredients hold under weaker
hypotheses:

| ingredient | regularity used |
|---|---|
| lem:identity (q·(q∘ψ) = F⁴/(1+e₁)) | h ∈ C³ |
| lem:E (E2), ‖𝓔′‖ ≤ C_{E2} d₃ | f ∈ C³ (Ξ ∈ C¹) |
| lem:E (E3), (E4) | f ∈ C⁴ (∂²_θΞ, ∂²_uΞ contain P₂ = ϱ″) |
| lem:defect, lem:stability | C² (K ∈ 𝒦) |
| prop:Cprime (linear step) | (SA) only, f ∈ C² |
| lem:normalise | any M ≥ 1 |
| prop:limit, prop:reform | C⁰ |

*Proof.* Inspection of the proofs. The paper says the same after prop:A:
the C⁴ norm enters only through ∂²_θΞ and ∂²_uΞ, which contain
P₂ = ϱ″ = f″ + f⁗. □

At the linear level, neither (E3) nor (E4) holds with d₃ and a
λ-independent constant: rem:m3 gives the ratios ≈ 0.317/λ and ≈ 0.047/λ.
`code_D/e3e4_check_D.py`(e) confirms this, with sup over k of
‖λ²𝓔″‖/(λd₃) between 0.306 and 0.314 and sup over k of
osc(𝓔 − Ψ₂)/(λd₃) between 0.044 and 0.047 for λ = 0.4, …, 0.05 [numerical].
So the best one can hope for in C³ is the order λ·d₃, and that is what
§§3–4 prove.

---

## 3. Exact identities (integration by parts along chords)

**Lemma D.2 [proved].** Let K be origin-symmetric with h ∈ C²(T) and
h + h″ > 0. Write b(±u) = b(θ,±u), and similarly for other functions. For
|u| < h(θ):

- (i) *Transport identity.* ∂_ub = −C/S and ∂_θb = −b ∂_ub − u.
- (ii) ∂_θℓ = −∂_u𝒢.
- (iii) ∂_θ𝒢 = −∂_uℋ − uℓ.
- (iv) *Midpoint form.* Φ_λ is C¹, and

      Φ_λ′ = (h′/2) ℓ(u₁) − 𝒢(u₁)/(2λ) = (ℓ(u₁)/(2λ)) [λh′ − ½(b(u₁) − b(−u₁))].

  Also F ∈ C¹, with F′ = (h′/2) ℓ(0) − (h/2) ∂_u𝒢(0) and
  ∂_u𝒢(θ,0) = 2b(0) ∂_ub(0).
- (v) 𝓜 := λ²𝓔′ = Φ_λ′ − F′ satisfies

      𝓜 = (h′/2) [ℓ(u₁) − ℓ(0)] − (1/(2λ)) [𝒢(u₁) − u₁ ∂_u𝒢(0)].

*Proof.* Write β = β₊(θ,u). We have

- b = h(β)S + h′(β)C and u = h(β)C − h′(β)S (eq. after the chord
  quantities);
- ∂_β[h(β) sin(β−θ) + h′(β) cos(β−θ)] = ϱ(β)C = PC.

By the derivative rules with m = 2, β₊ is C¹, so b is C¹, and:

- ∂_ub = PC·β_u = −C/S;
- ∂_θb = PC·β_θ + [−h(β)C + h′(β)S] = PC·b/(PS) − u = (C/S) b − u
  = −b ∂_ub − u.

This proves (i).

For (ii), (∂_θb)(θ,−u) = −b(−u)(∂_ub)(−u) + u. Adding this to (i) gives
∂_θℓ = −[b(u) ∂_ub(u) + b(−u) ∂_ub(−u)] = −∂_u𝒢.

For (iii), by (i):
- ∂_θ(b(u)²/2) = −b(u)² ∂_ub(u) − u b(u);
- ∂_θ(b(−u)²/2) = −b(−u)² ∂_ub(−u) + u b(−u).

Also ∂_uℋ = b(u)² ∂_ub(u) − b(−u)² ∂_ub(−u). Subtracting the two lines
gives ∂_θ𝒢 = −∂_uℋ − uℓ.

For (iv), ℓ is C¹ on {|u| < h} and u₁ ≤ u₀ < h₋. So

    Φ_λ′ = (1/(2λ)) [λh′ ℓ(u₁) + ∫₀^{u₁} ∂_θℓ du] = (h′/2) ℓ(u₁) − (𝒢(u₁) − 𝒢(0))/(2λ),

by (ii), and 𝒢(θ,0) = 0. The second expression follows from
𝒢 = ½(b(u) − b(−u)) ℓ. Next, F = h b(θ,0) is C¹, and by (i),
F′ = h′ b(0) + h(−b(0) ∂_ub(0)). Since ℓ(0) = 2b(0) and
∂_u𝒢(0) = 2b(0) ∂_ub(0), this is the stated formula.

For (v), subtract the two derivatives, use u₁/(2λ) = h/2 and
lem:functionals. □

*Remarks.*
1. Φ_λ′(θ) = 0 says that the midpoint of the chord {⟨x,e(θ)⟩ = λh(θ)} is
   the point λx(θ): this is the Dupin/Meyer–Reisner midpoint property
   (prop:MR), in differential form.
2. (i)–(iii) are the planar analogue of the identities used for X-ray
   transforms: a θ-derivative of a chord moment is a u-derivative of the
   next moment plus a lower-order term. They let us trade ∂_θ for ∂_u, and
   that is what removes the fourth derivative.

**Lemma D.3 [proved].** Let f ∈ C³ and assume (SA). Then b, ℓ and 𝒢 are C²
jointly, ∂_ub ∈ C², and Φ_λ ∈ C³ and 𝓜 ∈ C¹. Moreover:

- (a) Y + 1 = −U/(PS³), and ∂²_u𝒢(θ,s) = Y(θ,s) − Y(θ,−s).
- (b) ∂³_ub = −(P₁S + 3PC)/(P³S⁵), and

      W = −P₁/(PS²) + V/(PS³) − 2UP₁/(P²S³) − U²(P₁S + 3PC)/(P³S⁵).

  In particular W ≡ 0 at the disc (U = V = P₁ = 0).
- (c) ∂²_u(∂_θ𝒢)(θ,s) = −[W(θ,s) − W(θ,−s)].
- (d) With J := (1/(2λ)) ∫₀^{u₁} (u₁ − s)[W(θ,s) − W(θ,−s)] ds,

      𝓜′ = λ²𝓔″ = (h″/2)[ℓ(u₁) − ℓ(0)] − h′[∂_u𝒢(u₁) − ∂_u𝒢(0)]
               + (λh′²/2) ∂_uℓ(u₁) + J.

*Proof.* **Regularity.** With m = 3, β₊ ∈ C². Hence
b = h(β)S + h′(β)C ∈ C² and ∂_ub = −cot(β₊ − θ) ∈ C², so ℓ, 𝒢 ∈ C²
jointly.

By Lemma D.2(iii), ∂_θ𝒢 = −∂_uℋ − uℓ. Here
∂_uℋ = b(u)² ∂_ub(u) − b(−u)² ∂_ub(−u) is C² in u, so ∂²_u ∂_θ𝒢 exists
and is continuous.

By Lemma D.2(iv), Φ_λ′ = (h′/2) ℓ(θ,λh) − 𝒢(θ,λh)/(2λ) is C², so
Φ_λ ∈ C³. 𝓜 is C¹ by the formula of Lemma D.2(v).

(a) Y = (∂_ub)² + b ∂²_ub = C²/S² − b/(PS³). With b = PS + U this gives
Y + 1 = 1/S² − 1/S² − U/(PS³) = −U/(PS³). The second formula is
∂_u[b(u) ∂_ub(u) + b(−u) ∂_ub(−u)].

(b) Since ∂²_ub = −1/(PS³),

    ∂³_ub = β_u (P₁S³ + 3PS²C)/(P²S⁶) = −(P₁S + 3PC)/(P³S⁵).

With φ = b² ∂_ub, we have φ″ = 2(∂_ub)³ + 6b ∂_ub ∂²_ub + b² ∂³_ub, so

    W = 2∂_ub((∂_ub)² + 1) + 6b ∂_ub ∂²_ub + b² ∂³_ub + u ∂²_ub.

Use (∂_ub)² + 1 = 1/S², ∂_ub ∂²_ub = C/(PS⁴), b = PS + U and u = PC − V:

- 2∂_ub/S² = −2C/S³;
- 6b ∂_ub ∂²_ub = 6C/S³ + 6UC/(PS⁴);
- b² ∂³_ub = −P₁/(PS²) − 3C/S³ − 2UP₁/(P²S³) − 6UC/(PS⁴)
  − U²(P₁S + 3PC)/(P³S⁵);
- u ∂²_ub = −C/S³ + V/(PS³).

The C/S³ terms cancel (−2 + 6 − 3 − 1 = 0), and so do the UC/(PS⁴) terms.
What remains is the formula for W.

(c) By Lemma D.2(iii),

    ∂²_u ∂_θ𝒢 = −∂³_uℋ − 2∂_uℓ − u ∂²_uℓ,

with ∂³_uℋ(s) = φ″(s) − φ″(−s), ∂_uℓ(s) = ∂_ub(s) − ∂_ub(−s) and
∂²_uℓ(s) = ∂²_ub(s) + ∂²_ub(−s). Collecting terms gives
−[φ″ + 2∂_ub + s ∂²_ub](s) + [φ″ + 2∂_ub + (−s) ∂²_ub](−s), which is
−W(s) + W(−s).

(d) Differentiate Lemma D.2(v) in θ, using du₁/dθ = λh′, Lemma D.2(ii)
and, since 𝒢 ∈ C², ∂_θ[∂_u𝒢(θ,0)] = ∂_u ∂_θ𝒢(θ,0) (Schwarz). This gives
the first three terms and

    J = −(1/(2λ)) [∂_θ𝒢(θ,u₁) − u₁ ∂_u ∂_θ𝒢(θ,0)].

Since 𝒢(θ,·) is odd for every θ, s ↦ ∂_θ𝒢(θ,s) is odd and C², and
Taylor's formula with integral remainder plus (c) gives the stated form
of J. □

`code_D/e3e4_check_D.py` checks (i), (a), (b) and (d) on a random body
with d₃ = 0.01 [numerical]. The residuals are:

| check | residual |
|---|---|
| transport identity | 9.5·10⁻¹² |
| Y + 1 = −U/(PS³) | 1.6·10⁻¹¹ (with \|U/(PS³)\| up to 8.7·10⁻⁴) |
| W, closed form vs definition | 9.3·10⁻⁸ (with \|W\| up to 5.9·10⁻³) |
| 𝓜 vs finite differences of Φ_λ − Φ₀ | 7·10⁻¹² |
| 𝓜′ vs finite differences | 1.6·10⁻⁸ (with \|𝓜′\| up to 10⁻³) |

---

## 4. C³ expansion estimates

**Lemma D.4 [proved].** Assume (SA), f ∈ C³ and d₃ ≤ η₀. For all θ and
|s| ≤ u₀,

    |Y(θ,s) + 1| ≤ ξ₀ d₂,   |W(θ,s)| ≤ V₀ d₃,

where

    V₀ = 1/(ϱ₋S₋²) + 1/(ϱ₋S₋³) + 2η₀/(ϱ₋²S₋³) + η₀²/(ϱ₋³S₋⁴) + 3η₀C₊/(ϱ₋²S₋⁵).

V₀ ≤ 2.6058 for λ₀ = 2/5 and V₀ ≤ 3.0451 for λ₀ = ½.

*Proof.* lem:B1 gives P ≥ ϱ₋, S ≥ S₋, |C| ≤ C₊, |U|, |V| ≤ d₂ ≤ d₃ and
|P₁| ≤ d₃, and d₃ ≤ η₀. Bound the terms of Lemma D.3(b) one by one:

- |P₁|/(PS²) ≤ d₃/(ϱ₋S₋²);
- |V|/(PS³) ≤ d₃/(ϱ₋S₋³);
- 2|U||P₁|/(P²S³) ≤ 2η₀d₃/(ϱ₋²S₋³);
- U²|P₁|/(P³S⁴) ≤ η₀²d₃/(ϱ₋³S₋⁴), using U² ≤ η₀d₂ and |P₁| ≤ η₀;
- 3U²|C|/(P²S⁵) ≤ 3η₀C₊d₃/(ϱ₋²S₋⁵).

The first claim is Lemma D.3(a) with |U| ≤ d₂. The numbers come from
`constants_D.py`. □

**Lemma D.5 (E3′) [proved].** Assume (SA), f ∈ C³ and d₃ ≤ η₀. Then

    ‖λ²𝓔″‖ = ‖𝓜′‖ ≤ C′_{E3} λ d₃,

with

    C′_{E3} = λ₀ξ₀h₊²/2 + 2h₊η₀ξ₀ + λ₀h₊ξ₀η₀ + h₊²V₀/2.

C′_{E3} ≤ 1.6348 for λ₀ = 2/5 (the four terms, each rounded up, are
0.2733, 0.0271, 0.0055 and 1.3291) and C′_{E3} ≤ 2.0027 for λ₀ = ½.

*Proof.* Use Lemma D.3(d) with 0 ≤ u₁ = λh ≤ λh₊ ≤ u₀.

- Since ℓ(θ,·) is even and C² with |∂²_uℓ| = |Λ| ≤ 2ξ₀, we get
  |ℓ(u₁) − ℓ(0)| ≤ ξ₀u₁² and |∂_uℓ(u₁)| ≤ 2ξ₀u₁.
- By Lemma D.4, |∂²_u𝒢| ≤ |Y(s) + 1| + |Y(−s) + 1| ≤ 2ξ₀d₂, so
  |∂_u𝒢(u₁) − ∂_u𝒢(0)| ≤ 2ξ₀d₂u₁.
- |J| ≤ (1/(2λ)) · 2V₀d₃ · u₁²/2 ≤ λh₊²V₀d₃/2.

Hence

    |𝓜′| ≤ (d₂/2) ξ₀λ²h₊² + 2ξ₀λh₊ d₁d₂ + ξ₀λ²h₊ d₁² + λh₊²V₀d₃/2.

Now use d₂ ≤ d₃, d₁d₂ ≤ η₀d₃, d₁² ≤ η₀d₃ and λ ≤ λ₀. □

**Lemma D.6 (E4′) [proved; computer-assisted].** Assume (SA), f ∈ C³ and
d₃ ≤ η₀. Then

    osc(𝓔 − Ψ₂) ≤ C′_{E4} λ d₃,   C′_{E4} = 2h₊⁴ (c′₁₁/24 + λ₀M₄^B/48).

C′_{E4} ≤ 1.7023 for λ₀ = 2/5 and C′_{E4} ≤ 3.1634 for λ₀ = ½. Here
c′₁₁ = sup|∂_Pg| + sup|∂_{P₁}g| + S₋⁻¹ sup|∂_αg|, where:

- g(P,P₁,α) = −(P₁ sin α + 3P cos α)/(P³ sin⁵α), so that ∂_uΞ = g(P,P₁,β−θ)
  by Lemma D.3(b);
- the suprema are over the box 𝔅′ = [ϱ₋,ϱ₊] × [−η₀,η₀] × I_α, with
  I_α = [arccos C₊, π − arccos C₊];
- the partial derivatives are
  - ∂_Pg = (3P₁S + 6PC)/(P⁴S⁵),
  - ∂_{P₁}g = −1/(P³S⁴),
  - ∂_αg = (4P₁SC + 3PS² + 15PC²)/(P³S⁶).

The certified values are:

| λ₀ | sup\|∂_Pg\| | sup\|∂_{P₁}g\| | sup\|∂_αg\| | c′₁₁ |
|---|---|---|---|---|
| 2/5 | 4.2245 | 1.5011 | 9.2884 | 15.9295 |
| ½ | 7.0782 | 1.9090 | 16.2878 | 27.9884 |

*Proof.* As in the proof of (E4) in lem:E,

    (𝓔 − Ψ₂)(θ) = ¼ ∫₀^h (h − v)² 𝒟(θ,λv) dv,   𝒟(θ,w) = Λ(θ,w) − Λ(θ,0).

For f ∈ C³, Ξ is C¹ (derivative rules with m = 3) and Λ(θ,·) is even. So
𝒟(θ,w) = ∫₀^w ∂_uΛ(θ,s) ds with ∂_uΛ(θ,s) = ∂_uΞ(θ,s) − ∂_uΞ(θ,−s).

For the disc, (Ξ^B)′(s) = g(1, 0, arccos s), and 𝒟^B, G_B are as in lem:E.
By lem:B1 we have |P − 1| ≤ d₂, |P₁| ≤ d₃ and
|β − θ − arccos s| ≤ d₁/S₋. Both points (P, P₁, β − θ) and
(1, 0, arccos s) lie in the convex box 𝔅′. The mean value theorem gives
|∂_uΞ(θ,s) − (Ξ^B)′(s)| ≤ c′₁₁d₃ for |s| ≤ u₀. Hence:

- |∂_uΛ(θ,s) − (Λ^B)′(s)| ≤ 2c′₁₁d₃;
- |𝒟(θ,w) − 𝒟^B(w)| ≤ 2c′₁₁d₃|w|;
- |(𝓔 − Ψ₂)(θ) − G_B(h(θ))| ≤ ½ c′₁₁ λ d₃ ∫₀^h (h − v)² v dv = c′₁₁λh⁴d₃/24.

As in lem:E,

    |G_B(h(θ)) − G_B(1)| ≤ M₄^B λ² h₊⁴ d₀/48 ≤ (λ₀M₄^B h₊⁴/48) λ d₃.

Twice the sum of the two bounds bounds the oscillation.

*Computer-assisted part* (`constants_D.py`, function `c11_sup`): exactly
as in lem:xi. I_α is widened outward by 10⁻¹² and covered by 400 equal
cells. On each cell the three partial derivatives are enclosed with P and
P₁ ranging over their whole intervals, and the largest endpoint modulus is
taken. □

*Sharpness.* The linear-level ratios in §2 (0.31 and 0.047) are below
C′_{E3} and C′_{E4} by factors of about 5 and 36. The order λ·d₃ is
optimal; the constants are not.

---

## 5. The C³ expansion step (Proposition D.7) [proved]

**Proposition D.7.** Assume (SA), f ∈ C³, d₃ ≤ η₀ and (N). If Φ_λ(K) is
constant, then

    d₂ ≤ C″_A λ d₃,   C″_A = C_S A′₄.

C″_A ≤ 100.75 for λ₀ = 2/5 and C″_A ≤ 174.59 for λ₀ = ½.

*Proof.* We follow the proof of prop:A, with (E3) and (E4) replaced by
Lemmas D.5 and D.6 and d₄ replaced by d₃. Let c be the constant value of
Φ_λ(K), so F = c − λ²𝓔, F′ = −λ²𝓔′ and F″ = −𝓜′; F is C² by lem:identity
(h ∈ C³). Let Q = −6Ψ₂ = F³/(q∘ψ) (lem:psi2), so F ∈ [F₋,F₊] and
Q ∈ [Q₋,Q₊]. Fix θ₀ and put c′ = F(θ₀).

*Step 1.* lem:defect and (E2) give

    0 ≤ 𝓔∘ψ − 𝓔 ≤ C_*λ²𝓔′² ≤ C_*C_{E2}²η₀λ²d₃ ≤ C_*C_{E2}²η₀λ₀·λd₃.

With Lemma D.6 and the decomposition of Step 1 of prop:A,

    ‖Q − Q∘ψ‖ ≤ A′₁λd₃,   A′₁ = 6(C_*C_{E2}²λ₀η₀ + C′_{E4}) ≤ 10.2369.

*Step 2.* lem:identity gives Q·(Q∘ψ) = F³(1 + e₁∘ψ)/(F∘ψ). Using
|F′| ≤ λ²C_{E2}d₃, |F″| ≤ C′_{E3}λd₃ (Lemma D.5), λ⁴d₃² ≤ λ₀³η₀·λd₃ and
d₁d₃ ≤ η₀d₃,

    ‖e₁‖ ≤ E′₁λd₃,   E′₁ = (2h₊λ₀³C_{E2}²η₀ + h₊F₊C′_{E3} + 2λ₀F₊C_{E2}η₀)/(F₋²ϱ₋) ≤ 1.7842.

As in prop:A, osc F ≤ (π/2)C_{E2}λ²d₃, so F/c′ and (F∘ψ)/c′ lie in
[1 − δ_F, 1 + δ_F]. Here δ_F ≤ (π/2)C_{E2}λ₀·λd₃/F₋ ≤ δ_max ≤ 0.00325,
and κ₃ ≤ 4.0229. Hence

    ‖Q(Q∘ψ) − c′²‖ ≤ A′₂λd₃,   A′₂ = F₊²[κ₃(π/2)C_{E2}λ₀/F₋ + (1 + κ₃δ_max)E′₁] ≤ 5.2792.

*Step 3.* As in prop:A,

    ‖Q − c′‖ ≤ A′₃λd₃,   A′₃ = (A′₂ + Q₊A′₁)/(Q₋ + F₋) ≤ 8.8036,

and, using |F³ − c′³| ≤ 3F₊² osc F,

    ‖q − c′²‖ ≤ A′₄λd₃,   A′₄ = [3F₊²(π/2)C_{E2}λ₀ + F₊²A′₃]/Q₋ ≤ 12.8717.

*Step 4.* lem:stability gives d₂ ≤ C_S‖q − c′²‖ ≤ C_SA′₄λd₃. The λ₀ = ½
values are A′₁ ≤ 19.0321, E′₁ ≤ 2.1954, A′₂ ≤ 8.0328, A′₃ ≤ 15.4217 and
A′₄ ≤ 22.3043. All values come from `constants_D.py`. □

Compare prop:A: d₂ ≤ 189.3λ²d₄. Here one power of λ is lost; by §2 and §7
that loss is intrinsic to any C³ argument of this type.

---

## 6. Rigidity in C³ and C² with D-dependent neighbourhoods

**Theorem D.8 (C³) [proved].**

- (a) Let λ₀ = 2/5 and Γ₃ = 2.58·10⁻⁴. If h_K = 1 + f with f ∈ C³, (N)
  holds, ‖f‖_{C³} ≤ Γ₃λ, and K^D = λK with D ∈ (0,½) and λ ∈ (0, 2/5],
  then K = B.
- (b) Let K be origin-symmetric with K^D = λK for some D ∈ (7/18, ½) and
  λ > 0. If ‖h_{AK} − 1‖_{C³} < γ₃(½ − D) for some A ∈ GL(2), with
  γ₃ = 3.3·10⁻⁶, then K is an ellipse centred at 0.
- (c) With λ₀ = ½: (a) holds for λ ∈ (0,½] with Γ₃ = 1.244·10⁻⁴, and (b)
  holds for D ∈ (0.348, ½) with γ₃ = 1.59·10⁻⁶.

*Proof.* (a) We have d₂ ≤ d₃ ≤ Γ₃λ₀ < η₀, so (SA) holds, d₃ ≤ η₀ and
K = K₁. By prop:reform, λ < 1 and Φ_λ(K) is constant. Prop D.7 gives

    d₂ ≤ C″_Aλd₃ ≤ C″_AΓ₃λ² ≤ c′₀λ²,

because C″_AΓ₃ ≤ 0.026 = c′₀ (`constants_D.py`: Γ₃ ≤ c′₀/C″_A, with
c′₀/C″_A ≥ 2.5806·10⁻⁴). prop:Cprime then gives f = 0.

(b) Put L = AK, f₁ = h_L − 1 and η = ‖f₁‖_{C³} < γ₃/9 < 0.01.

1. lem:normalise with M = 3 gives K′ = te^Y AK with h_{K′} = 1 + f, (N),
   and ‖f‖_{C³} ≤ C₃η. Here C₃ ≤ 122.24 (eq:normconst evaluated in
   interval arithmetic at η = 0.01, s = 2.284; the bound is monotone in η
   as in the paper).
2. K′ is origin-symmetric with K′^D = λK′ (affine invariance), and
   ‖f‖ ≤ Γ′ := C₃γ₃/9 ≤ 4.48·10⁻⁵, so (1 − Γ′)B ⊂ K′ ⊂ (1 + Γ′)B.
3. prop:limit(b) with r = 1 − Γ′ and R = 1 + Γ′ gives
   λ ≤ π(R/r)²(½ − D) < π(R/r)²/9 ≤ 0.34913 < 2/5, and
   ½ − D ≤ (2/π)(R/r)²λ.
4. Hence ‖f‖_{C³} ≤ C₃η < C₃γ₃(½ − D) ≤ C₃γ₃(2/π)(R/r)²λ ≤ Γ₃λ, because
   C₃γ₃ ≤ 4.0339·10⁻⁴ ≤ Γ₃(π/2)(r/R)², whose right side is
   ≥ 4.0519·10⁻⁴.

By (a), K′ = B, so K is an ellipse.

(c) The same proof with the λ₀ = ½ constants (`constants_D.py`):
C₃γ₃ ≤ 1.9436·10⁻⁴ ≤ 1.9538·10⁻⁴, Γ′ ≤ 2.95·10⁻⁵ and λ ≤ 0.47758 ≤ ½. □

**Theorem D.9 (C²) [proved; part (a) is the paper's prop:Cprime].**

- (a) Under (SA) and (N), if Φ_λ(K) is constant and d₂ ≤ c′₀λ², then
  f = 0. Here c′₀ = 0.026 for λ₀ = 2/5 and c′₀ = 0.02173 for λ₀ = ½.
- (b) Let K be origin-symmetric with K^D = λK for some D ∈ (7/18, ½). If
  ‖h_{AK} − 1‖_{C²} < γ₂(½ − D)² for some A ∈ GL(2), with
  γ₂ = 1.37·10⁻³, then K is an ellipse.
- (c) With λ₀ = ½: (b) holds for D ∈ (0.348, ½) with γ₂ = 1.14·10⁻³.

*Proof of (b).* Same as Theorem D.8(b), with M = 2 and C₂ ≤ 46.50
(s = 1.73). Then η < γ₂/81, Γ′ = C₂γ₂/81 ≤ 7.86·10⁻⁴ ≤ η₀, so (SA)
holds, and λ ≤ 0.35017 < 2/5. Next,

    ‖f‖_{C²} ≤ C₂η < C₂γ₂(½ − D)² ≤ C₂γ₂(2/π)²(R/r)⁴λ² ≤ c′₀λ²,

because C₂γ₂ ≤ 6.3705·10⁻² ≤ c′₀(π/2)²(r/R)⁴, whose right side is
≥ 6.3750·10⁻². By prop:reform, Φ_λ(K′) is constant, and (a) gives f = 0.
For (c): C₂γ₂ ≤ 5.3010·10⁻² ≤ 5.3094·10⁻², and λ ≤ 0.47987 ≤ ½. □

*Remarks.*

1. Theorem C4 of the paper is uniform in D ∈ (7/18, ½), in C⁴. Theorems
   D.8 and D.9 trade one, respectively two, derivatives for one,
   respectively two, factors (½ − D) ≍ λ in the size of the
   neighbourhood. They are the first statements below C⁴ that remain
   meaningful, with explicit constants, all the way to D → ½.
2. ANRSY Thm 1.1 needs only C⁰ (Banach–Mazur) closeness, but its γ(I) is
   non-explicit and degenerates as I → ½, because
   c(α) = min_k μ_k(α)² ~ λ⁶ on the modes k ≡ 2 mod 4. Neither result
   contains the other.
3. Since ‖·‖_{C²} ≤ ‖·‖_{C³}, Theorem D.9 already gives a C³ statement,
   but only with a neighbourhood ∝ (½ − D)². Prop D.7 improves this to
   the linear dependence (½ − D) in C³.

---

## 7. Sharpness: the bilinear symbol and an obstruction

### 7.1 Linear level [proved in the paper; numerical]

rem:m3 shows that, already for h = 1 + s cos kθ with kβ₀ ≈ π, the
linearisations of 𝓔″ and 𝓔 − Ψ₂ have size ≈ λ⁻¹·λ²d₃. So the factor λ
in Lemmas D.5 and D.6 is optimal (`e3e4_check_D.py`(e), see §2).

At the disc, ψ = θ + π/2. So the linearisation of
(𝓔 − Ψ₂) − (𝓔 − Ψ₂)∘ψ has symbol
(1 − i^k)[(m_k − 1 − i^k)/λ² + (3 + i^k(k² − 1))/6]. This vanishes for
k ≡ 0 mod 4 and equals 2[m_k/λ² − (k² − 4)/6] for k ≡ 2 mod 4. By the
sinc expansion of m_k = (β₀/sin β₀)[sinc 2β₀ − sinc kβ₀] (proof of
lem:multipliers(b)), it equals
−(k⁴ − 16)(λ²/60)(1 + O(k²λ²)) + (k² − 4)λ²/6 for |k| ≪ 1/λ, and O(λ⁻²)
at |k| ≈ 1/λ. So
Step 1 of the expansion step pays exactly four derivatives at |k| ≈ 1/λ,
and three derivatives plus a factor 1/λ is the best possible trade
[proved: explicit symbol, from lem:multipliers and lem:psi2].

### 7.2 The bilinear symbol (Lemma D.10) [proved; numerical check]

**Lemma D.10.** Let g and g̃ be real trigonometric polynomials with even
frequencies, and put τ^∓ = θ + π/2 ∓ β₀. Then
(t, t̃) ↦ Φ_λ(1 + tg + t̃g̃)(θ) is C^∞ near 0. Its mixed derivative at 0 is
B_λ[g,g̃](θ), where, with g = g(θ) and g̃ = g̃(θ),

    B_λ[g,g̃] = (1/(2cos β₀)) [g(g̃(τ⁻) + g̃(τ⁺)) + g̃(g(τ⁻) + g(τ⁺)) − 2λ²gg̃
                               − g(τ⁺)g̃(τ⁺) − g(τ⁻)g̃(τ⁻)]
               + (1/(2λ)) ∫_{τ⁻}^{τ⁺} (gg̃ − g′g̃′) dβ.

Extended complex-bilinearly, B_λ[e^{ij·}, e^{il·}] = b(j,l)e^{ikθ}, where
k = j + l and

    b(j,l) = (1/cos β₀)[i^j cos jβ₀ + i^l cos lβ₀ − i^k cos kβ₀ − λ²] + i^k (jl + 1) sin(kβ₀)/(kλ).

For k = 0, replace sin(kβ₀)/k by β₀. Moreover b(j,l) = b(l,j) and
b(2,2) = m₄.

*Proof.* For smooth g the function G(β,θ,u,t) of the proof of
lem:firstvar is C^∞, so β₊^t, b_t and Φ_λ(K_t) are C^∞ in all variables
(implicit function theorem). Therefore Q(g) := d²/dt² Φ_λ(1 + tg)|₀ can be
computed by differentiating eq:firstvar at t = 0, and the mixed derivative
is the polarisation ¼(Q(g + g̃) − Q(g − g̃)). At t = 0 we have h₀ = ϱ₀ = 1,
τ₀^∓ = τ^∓, and sin(τ^∓ − θ) = cos β₀.

1. From the proof of lem:firstvar, ∂_tb_t = g(β)/sin(β − θ). So
   d/dt[ℓ_t(θ, λh_t(θ))]|₀ = [g(τ⁻) + g(τ⁺)]/cos β₀ − 2λ²g/cos β₀, using
   ∂_uℓ₀(θ,λ) = −2λ/cos β₀.
2. Also ∂_tβ = (g(β)C − g′(β)S)/(ϱS), with C = ±λ at u = ±λ, and
   β_u = −1/(PS). This gives
   - ∂_tτ⁻ = [λg(τ⁻) − cos β₀ g′(τ⁻) − λg]/cos β₀,
   - ∂_tτ⁺ = [−λg(τ⁺) − cos β₀ g′(τ⁺) + λg]/cos β₀.
3. ∂_tϱ_t = g + g″.

Inserting these into the t-derivative of eq:firstvar, the boundary terms
−(1/(2λ))[gg′]_{τ⁻}^{τ⁺} coming from ∂_tτ^∓ cancel the boundary term of
∫g g″ = [gg′] − ∫g′². This leaves

    Q(g) = (1/(2cos β₀))[2g(g(τ⁻) + g(τ⁺)) − 2λ²g² − g(τ⁺)² − g(τ⁻)²] + (1/(2λ)) ∫_{τ⁻}^{τ⁺} (g² − g′²),

whose polarisation is B_λ.

On exponentials:
- e^{ijτ^∓} = i^j e^{∓ijβ₀} e^{ijθ};
- e^{ijτ⁻}e^{ilτ⁻} + e^{ijτ⁺}e^{ilτ⁺} = 2i^k cos(kβ₀) e^{ikθ};
- ∫_{τ⁻}^{τ⁺} e^{ikβ} dβ = 2i^k sin(kβ₀) e^{ikθ}/k.

This gives b(j,l). Symmetry is evident. For b(2,2) − m₄, write c = cos β₀
and use λ = sin β₀ and sin 4β₀/λ = 4c(2c² − 1). The bracket equals
−2(2c² − 1) − [2(2c² − 1)² − 1] − λ² − c² = −4c²(2c² − 1). So
b(2,2) − m₄ = −4c(2c² − 1) + 4c(2c² − 1) = 0.

This is forced by the ellipse family. Φ_λ(e^{tY}B) is constant, and
h_{e^{tY}B} = 1 + t cos 2θ + t²w + O(t³), where the coefficient of e^{4iθ}
in w is −1/8. So ¼b(2,2) − ¼m₄ = 0. □

*Numerical check* (`bilinear_D.py`, part 1): mixed second differences of
Φ_λ for (j,l) ∈ {(2,2), (4,2), (6,4), (8,14), (20,14), (30,24)} and
λ ∈ {0.4, 0.1}. The error drops by a factor of 4.0 when the step is
halved, i.e. it is pure truncation error; e.g. for (2,2) at λ = 0.4 it is
2.3·10⁻⁷ and then 4.6·10⁻⁸. b(2,2) − m₄ evaluates to 2·10⁻¹⁶ and 4·10⁻¹⁶
[numerical].

*Size of the symbol [proved from the formula].* The first bracket is at
most 4/cos β₀ in modulus. The second term is at most
|jl + 1|·min(β₀/λ, 1/(|k|λ)). As λ → 0 at fixed j and l, b(j,l) tends to
i^j + i^l + i^k jl. This is the symbol of the quadratic part
f·f(·+π/2) − ½f′(·+π/2)² of Φ₀(1+f), since ρ_K = 1 + f − ½f′² + O(f³).
Hence, with k = j + l:

- low × high (|j| ≪ |l|, k ≈ l): |b| ≲ 1 + |j|·min(|l|, 1/λ);
- high × high: |b| ≲ 1 + |jl|·min(1, 1/(|k|λ)).

### 7.3 The obstruction (Proposition D.11)

**Proposition D.11 [proved: (i)–(iii); numerical: (iv)].** Let
0 < λ ≤ ½, let K be even with K ≥ max(10, 1/λ), and let
v = a(cos Kθ + cos(K−6)θ) with a > 0. Put n₃ = Σ_{j=0}^{3}(K^j + (K−6)^j).

- (i) v̂₀ = v̂_{±2} = 0, d₃(v) ≤ a·n₃, and d₂(v) ≤ 3.2λd₃(v). So for
  a = γ/n₃, v lies in the class {d₃ ≤ γ, d₂ ≤ C″_Aλd₃} that Prop D.7
  leaves open.
- (ii) Let N₆ be the coefficient of e^{6iθ} in ½D²Φ_λ(1)[v,v]. Then
  N₆ = b(K, 6−K)a²/4. The induced degenerate-mode response
  ρ := |N₆|/(m₆‖v‖_{L²}) = |b(K,6−K)|a/(4m₆) satisfies

      b(K, 6−K) = (K² − 6K − 1) sin(6β₀)/(6λ) + O(1),   m₆ ≤ (16/3) β₀³/sin β₀.

  Hence, for a = γ/n₃ and K = 2⌈1/(2λ)⌉,

      λρ/γ → 3/128 ≈ 0.0234   (λ → 0).

- (iii) If instead a = γ/n₄, which is the C⁴ ball, then ρ/γ stays
  bounded: ρ/γ → 3/128 at K ≈ 1/λ. With the C^{3,α} normalisation
  a ≈ γ/K^{3+α}, the response is ρ ≍ γλ^{α−1}.
- (iv) [numerical] With γ = 0.01:

  | λ | sup over K ≥ 1/λ of λρ/γ (C³) | λ^{½}ρ/γ (C^{3,½}) | ρ/γ (C⁴) |
  |---|---|---|---|
  | 0.1 | 0.0151 | 0.0098 | 0.0158 |
  | 0.05 | 0.0228 | 0.0152 | 0.0247 |
  | 0.025 | 0.0240 | 0.0160 | 0.0254 |
  | 0.0125 | 0.0239 | 0.0161 | 0.0247 |
  | 0.00625 | 0.0237 | 0.0161 | 0.0241 |

  The full nonlinear coefficient of cos 6θ in N = Φ_λ(1+v) − Φ_λ(1) − L_λv
  agrees with the bilinear prediction to relative errors 4.6·10⁻⁷
  (λ = 0.1, K = 34) and 8.7·10⁻⁶ (λ = 0.05, K = 64) (`bilinear_D.py`,
  part 2).

*Proof.* (i) The frequencies are K and K − 6, both ≡ 0 mod 2 and ≥ 4, and
d_j(v) ≤ a Σ_{i≤j}(K^i + (K−6)^i). Also

    d₃(v) ≥ ‖v‴‖ ≥ ‖v‴‖_{L²} = a((K⁶ + (K−6)⁶)/2)^{1/2} ≥ aK³/√2.

So d₂/d₃ ≤ 2√2(1 + K + K²)/K³ ≤ 3.2/K ≤ 3.2λ for K ≥ 10.

(ii) The pairs with j + l = 6 in the spectrum of v are (K, 6−K) and
(6−K, K), each with coefficient product a²/4. By symmetry of b,
N₆ = ½ · 2 · b(K,6−K) · a²/4. For even K, i^{6−K} = −i^K, so

    b(K,6−K) = (K² − 6K − 1) sin(6β₀)/(6λ) + (1/cos β₀)[i^K(cos Kβ₀ − cos(K−6)β₀) + cos 6β₀ − λ²].

Here sin(6β₀)/(6λ) = sinc(6β₀)·β₀/sin β₀ = 1 + O(λ²). For m₆, use the
paper's formula m₆ = (β₀/sin β₀)[sinc 2β₀ − sinc 6β₀] and
−sinc′(x) = x∫₀¹ σ² sinc(xσ) dσ ≤ x/3, which gives m₆ ≤ (16/3)β₀³/sin β₀.
With n₃ = 2K³(1 + O(1/K)) we get ρ ≥ (3/128)(γ/(Kλ²))(1 − O(1/K + λ²)),
which is (3/128 + o(1))γ/λ at K = 2⌈1/(2λ)⌉.

(iii) The same computation with n₄ = 2K⁴(1 + O(1/K)), respectively with
K^{3+α}. □

*Interpretation.* The paper's linear step (prop:Cprime) bounds the
degenerate coefficients f̂_k, k ∈ S_low, by |N̂_k(f)|/m_k. Suppose N(f) is
estimated using only the information that Prop D.7 delivers in C³:
d₃ ≤ γ and d₂ ≤ C″_Aλd₃. The class then contains pairs whose quadratic
response at the degenerate mode k = 6 is (3/128 + o(1))γ/λ times their
size. So no such argument gives a contraction uniformly in λ, and in
C^{3,α} it fails by λ^{α−1}. In C⁴ the response is bounded, consistent
with Theorem C4.

A genuine solution, however, cannot contain such a pair with a free
amplitude. At |k| ≥ κ/λ the multipliers are bounded below, so the
equation m_k f̂_k = −N̂_k slaves the high modes to quadratic size. That is
the content of the conditional route in §8. This also explains the
paper's remark (rem:m3) that "the scheme fails by exactly one factor
1/λ, carried by the frequencies |k| ≈ 1/λ".

---

## 8. Uniform C³ rigidity via high-frequency slaving [conditional]

### 8.1 Splitting

Fix κ ∈ (0,1), let 0 < λ ≤ κ/2 and put N₀ = ⌈κ/λ⌉, so that
κ ≤ λN₀ ≤ 3κ/2. Let V_{N₀} be the de la Vallée Poussin operator (symbol 1
on |k| ≤ N₀, 0 on |k| ≥ 2N₀, linear in between; ‖V_{N₀}‖_{C→C} ≤ 3). Put
f_< = V_{N₀}f and f_> = f − f_<. Classical facts [proved]:

- Bernstein: ‖p′‖ ≤ 2N₀‖p‖ for deg p < 2N₀. Since V_{N₀} commutes with
  derivatives, d₂(f_<) ≤ 3d₂, ‖f_<‴‖ ≤ 6N₀d₂ and ‖f_<⁗‖ ≤ 12N₀²d₂. Hence
  λ²d₄(f_<) ≤ (3λ² + 6λ·λN₀ + 12(λN₀)²)d₂ ≤ 33κ²d₂.
- Bohr–Favard (Favard constant π/2): ‖g‖ ≤ (π/(2(N₀+1)))‖g′‖ when ĝ_k = 0
  for |k| ≤ N₀. So ‖f_>^{(j)}‖ ≤ (πλ/(2κ))^{3−j}‖f_>‴‖ for j ≤ 3. Since
  πλ/(2κ) ≤ π/4 < 1, this gives ‖f_>‖_{C²} ≤ 3(πλ/(2κ))‖f_>‴‖.

Let N_λ(f) = Φ_λ(1+f) − Φ_λ(1) − L_λf be the remainder. For a solution,
L_λf = c − Φ_λ(1) − N_λ(f). Since I − V_{N₀} kills constants and commutes
with L_λ, this gives

    L_λ f_> = −(I − V_{N₀}) N_λ(f).     (8.1)

By Lemma D.3, N_λ(f) ∈ C³ for f ∈ C³ [proved]. The λ-average gains the
derivative that Φ₀ lacks.

### 8.2 The two hypotheses

**(T1) Two-scale expansion step [conditional; sketch].** There are
absolute constants η₁ ∈ (0, η₀], A_<, A_> and A₀ such that every
κ ∈ (0,1), every λ ∈ (0, κ/2] and every normalised solution with
d₃ ≤ η₁ satisfy

    d₂ ≤ A_< λ² d₄(f_<) + A_> κ⁻³ λ ‖f_>‴‖ + A₀ λ² d₃.

*Sketch.* Rerun prop:A for K and split each λ-dependent quantity as
"value at K_< (h = 1 + f_<) plus difference".

- At K_<, use the paper's (E3) and (E4). Their proofs need only
  d₃(f_<) ≤ η₀: in ∂²_θΞ and ∂²_uΞ the variable P₂ enters linearly, so
  d₄(f_<) need not be small. They give λ²d₄(f_<).
- Bound the differences by Lipschitz estimates along h_s = 1 + f_< + sf_>,
  using the first variation at a general body:
  - DΦ_λ[g] = ½ℓ g + (1/(2λ))∫_{τ⁻}^{τ⁺} gϱ and
    DΦ₀[g] = g b(θ,0) + h g(ψ)/sin(ψ − θ) are C⁰-Lipschitz with O(1)
    constants, so λ⁻²‖(Φ_λ − Φ₀)(K) − (Φ_λ − Φ₀)(K_<)‖ ≲ λ⁻²‖f_>‖ ≲ κ⁻³λ‖f_>‴‖;
  - Ψ₂ and 𝓜′ (Lemma D.3(d): J carries the only third derivative, with a
    factor λ) are Lipschitz in ‖f_>‖_{C²} + λ‖f_>‖_{C³}
    ≲ (λ/κ + λ)‖f_>‴‖.
- The terms (E2) and osc F are already O(λ²d₃).

The constants have not been computed.

**(T2) High-frequency slaving [conditional; this contains the missing
lemma].** For every κ ∈ (0,1) there is C_HF(κ) such that, for
λ ∈ (0, κ/2], every normalised solution with d₃ ≤ η₁ satisfies

    ‖f_>‴‖ ≤ C_HF(κ) (d₃ + d₂/λ)(d₂ + d₁/λ).

By (8.1), (T2) follows from two parts.

- **(T2a′) Tame C³ estimate of the remainder.** For f ∈ C³ with (SA),
  d₃ ≤ η₀ and 0 < λ ≤ λ₀,

      ‖N_λ(f)‴‖ ≤ C_N (d₃ + d₂/λ)(d₂ + d₁/λ).

  Then ‖((I − V_{N₀})N_λ)‴‖ ≤ 4C_N(…), since I − V_{N₀} commutes with
  derivatives.
- **(T2b) Inversion on high frequencies.** For g ∈ C³ with ĝ_k = 0 for
  |k| ≤ N₀, ‖g‴‖ ≤ C_L(κ)‖(L_λg)‴‖.

  *Status: standard [conditional; not written out].*
  - On X_n = {g ∈ C: ĝ_k = 0 for |k| < n} with n ≥ M/λ and
    M > π/(2cos β₀): L_λ = cos β₀ + 𝒜, where 𝒜 averages over
    [θ + π/2 − β₀, θ + π/2 + β₀] and has
    ‖𝒜‖_{X_n→X_n} ≤ π/(2nλ) < cos β₀ (Bohr–Favard applied to a
    primitive). A Neumann series then gives the inverse.
  - On the band κ/λ < |k| < M/λ: split by k mod 4 (translations by π/2).
    On each class, 1/m_k is a smooth function of kλ, with derivatives
    bounded by C(κ), times a smooth cutoff at scale 1/λ. Its kernel has
    L¹ norm C(κ) uniformly in λ.
  - Wiener-algebra (ℓ¹) estimates cannot replace this. N_λ involves
    composition with the body-dependent endpoint maps τ^∓, and by the
    Beurling–Helson theorem only affine changes of variable act boundedly
    on A(T) [failed route].

### 8.3 The conditional theorem and the smallest missing lemma

**Theorem D.12 [conditional on (T1) and (T2)].** There is an explicit
γ_u > 0, depending only on the constants in (T1), (T2) and the paper's
constants, with the following property. Every normalised solution
((SA), (N), Φ_λ(K) constant) with ‖f‖_{C³} ≤ γ_u and any λ ∈ (0, λ₀]
equals B. Consequently, there is γ′_u > 0 such that every origin-symmetric
K with K^D = λK, D ∈ (7/18, ½) and ‖h_{AK} − 1‖_{C³} < γ′_u for some
A ∈ GL(2) is an ellipse. This is uniform C³ local rigidity, which would
lower m in Theorem C4 from 4 to 3.

*Proof (given T1, T2).*

1. Choose κ ∈ (0,1) with 33A_<κ² ≤ ¼, and put λ₁ = κ/2.
2. For λ ∈ [λ₁, λ₀], Theorem D.8(a) applies if γ_u ≤ Γ₃λ₁.
3. For λ < λ₁, (T1) and the Bernstein bound of §8.1
   (A_<λ²d₄(f_<) ≤ 33A_<κ²d₂ ≤ ¼d₂) give

       d₂ ≤ ¼d₂ + A_>κ⁻³λ‖f_>‴‖ + A₀λ²d₃.

4. By Prop D.7, d₂ ≤ C″_Aλd₃, and d₁ ≤ d₂. So (T2) gives

       λ‖f_>‴‖ ≤ C_HF (λd₃ + d₂)(d₂ + d₁/λ)
               ≤ C_HF (1 + C″_A)λd₃ · 2d₂/λ
               = 2C_HF(1 + C″_A) d₃ d₂.

5. If also γ_u ≤ κ³/(8A_>C_HF(1 + C″_A)), then d₂ ≤ ¼d₂ + ¼d₂ + A₀λ²d₃,
   so d₂ ≤ 2A₀λ²d₃ ≤ 2A₀γ_uλ².
6. With γ_u ≤ c′₀/(2A₀), prop:Cprime gives f = 0.

The GL(2) form follows as in Theorem D.8(b), with lem:normalise (M = 3)
and prop:limit(b). □

**Smallest missing lemma: (T2a′).** It is a statement about the explicit
functional Φ_λ alone (no solution, no inversion):

> For f ∈ C³(T) real, π-periodic, with ‖f‖_{C²} ≤ η₀ and ‖f‖_{C³} ≤ η₀,
> and 0 < λ ≤ λ₀,
>
>     ‖(Φ_λ(1+f) − Φ_λ(1) − L_λf)‴‖_∞ ≤ C_N (d₃ + d₂/λ)(d₂ + d₁/λ),
>
> with C_N independent of λ and f.

Evidence and route:

1. **Meaningful [proved].** For f ∈ C³, Φ_λ(1+f) ∈ C³ by Lemma D.2(iv)
   and D.3. Differentiating the midpoint form twice more and using
   Lemma D.2(iii) repeatedly (∂_θℋ = −∂_u𝒦 − 2u𝒢 with
   𝒦 = ¼(b(u)⁴ − b(−u)⁴)) expresses Φ_λ‴ through h‴, through
   u-derivatives of order ≤ 2 of b, 𝒢, ℋ, 𝒦 at u = u₁, and through a
   factor 1/λ. All of these are continuous for h ∈ C³. One checks that
   ∂²_θ𝒢 = ∂²_u𝒦 + 2𝒢 + 3u∂_u𝒢.
2. **Quadratic level [proved from Lemma D.10].** The bilinear part of
   N_λ‴ at output frequency k has coefficients ½k³ b(j,l) f̂_j f̂_l. By the
   size bounds of §7.2:
   - low × high, k ≈ l: k³|j| min(|l|, 1/λ)|f̂_j||f̂_l| ≲ (|j||f̂_j|)·λ⁻¹|l|³|f̂_l|,
     which is of type (d₁/λ)·d₃;
   - high × high: if |k|λ ≲ 1, then k³|jl||f̂_j||f̂_l| ≲ (j²|f̂_j|)(|l|³|f̂_l|)
     (type d₂·d₃, using |k| ≲ |j| + |l| and symmetry); if |k|λ ≳ 1, then
     k²|jl||f̂_j||f̂_l|/λ ≲ (j²|f̂_j|)(l²|f̂_l|)·(…)/λ (type d₂²/λ or d₃d₁/λ);
   - the O(1) part of b gives at most k³|f̂_j||f̂_l| ≲ d₃·d₀.

   So every bilinear interaction is bounded, coefficient by coefficient,
   by the right side of (T2a′). This does not prove the sup-norm bound,
   but it shows the structure is right. The limit functional itself
   (λ = 0) violates it: its quadratic part −½f′(·+π/2)² has a third
   derivative containing f′f⁗, which matches the symbol i^k jl with
   k³jl ~ j·k⁴. The cutoff min(|l|, 1/λ) in the symbol at λ > 0 is
   exactly what the λ-average buys.
3. **Route.** Expand the formula of item 1 around the disc using the
   endpoint geometry of lem:Rprime:
   - |τ^∓_t − τ^∓_0| ≤ C_αd₁;
   - |τ⁺_t − τ⁻_t − 2β₀| ≤ C_wλd₂;
   - |(τ^∓_t)′ − 1| ≤ δ_b ≲ d₂.

   For example, the term (1/(2λ))[f″(τ⁺_t) − f″(τ⁻_t)] differs from its
   linearisation by (1/λ)·d₃·d₁ + d₃·d₂. This is a finite, mechanical
   computation that we did not complete.
4. **Numerical test [numerical]** (`code_D/slaving_D.py`). There are
   eight families of f with d₃ = 0.01, at λ = 0.2, 0.1, 0.05, 0.025 and
   0.0125:
   - random low modes 4–12;
   - low + high pairs (4, K) with K ≈ 1/λ and K ≈ π/λ;
   - high + high pairs (K, K + 6) with K ≈ 1/λ, (K, K − 6) with K ≈ 3/λ,
     and (K, 2K − 6) with K ≈ 3/λ;
   - random broadband spectra up to 3/λ, decaying like k^{−3} and
     k^{−3.5}.

   Results:
   - For the exact quadratic part Q = ½D²Φ_λ(1)[f,f], computed from
     Lemma D.10, the ratio ‖Q‴‖/[(d₃ + d₂/λ)(d₂ + d₁/λ)] is at most 0.213
     in all forty cases. It does not grow as λ → 0. The largest increase
     is for the (1/λ, 1/λ + 6) pair, 0.110 → 0.213, and it levels off
     (0.196 at λ = 0.025, 0.213 at 0.0125); by the symbol bounds its limit
     is a constant.
   - In the 35 cases where round-off is controlled, the nonlinear ‖N‴‖
     agrees with ‖Q‴‖ to a relative error ≤ 4.3·10⁻³.

   Round-off matters here. Φ_λ is accurate to about 10⁻¹⁶, and three
   derivatives at |k| ≈ 2000 amplify that to about 10⁻⁶. A first run
   without spectral truncation was dominated by this noise in the
   high-frequency families, and showed a spurious growth of the ratio.
   The reported run cuts the spectrum of N at 4 × (top mode of f),
   measures the noise in the band above, and suppresses Rnl when the
   noise exceeds a tenth of the signal.
5. Constructor C's attempt at a two-scale estimate "for all test functions
   v" does not close [failed]. Neither does treating N_λ in the Wiener
   norm (Beurling–Helson) [failed]. (T2a′) avoids both: it is an L^∞
   statement for one explicit functional.

---

## 9. C^{3,α} [conditional; sketch]

Let d_{3,α} = d₃ + [f‴]_α. In Lemma D.3(d), W(s) − W(−s) contains
P₁(s) − P₁(−s), where P₁ = ϱ′(β₊(θ,±s)) and |β₊(θ,s) − β₊(θ,−s)| ≤ 2s/(ϱ₋S₋).
The other factors are C¹ in s with O(1) bounds. So

    |W(s) − W(−s)| ≤ c_α s^α [f‴]_α + c′ s d₃,

hence |J| ≲ λ^{1+α}[f‴]_α + λ²d₃. In the same way,

    |∂_uΛ(θ,s) − (Λ^B)′(s)| ≲ s^α [f‴]_α + s d₃

(compare the odd parts in Lemma D.6), and osc(𝓔 − Ψ₂) ≲ λ^{1+α}d_{3,α}.
The chain of Prop D.7 then gives d₂ ≲ λ^{1+α}d_{3,α}. So d_{3,α} ≤ cλ^{1−α}
forces f = 0, and the GL(2) form has a neighbourhood ∝ (½ − D)^{1−α} in
C^{3,α}.

At α = 1 (W^{4,∞} = C^{3,1}) this would extend Theorem C4 to W^{4,∞}.
Prop D.11(iii) shows the exponent 1 − α is optimal for this scheme. The
constants c_α and c′ have not been computed.

On an "H^{1/2}-type norm": any λ-independent norm with
‖e^{iKθ}‖ ≍ K^{3+α} gives response λ^{α−1} (Prop D.11). So only
λ-dependent norms, i.e. two-scale arguments as in §8, can give uniformity
in C³.

---

## 10. Novelty and literature

- **ANRSY** (Alfonseca, Nazarov, Ryabogin, Stancu, Yaskin), *Two results
  on the homothety conjecture for convex bodies of flotation on the
  plane*, Rev. Un. Mat. Argentina 69 (2026) 93–108.
  - Thm 1.1 is local rigidity near the disc in Banach–Mazur/C⁰ distance,
    for D in a compact I ⊂ (0,½), with non-explicit γ(I). Their spectral
    gap c(α) = min_{k≥4 even} μ_k(α)² tends to 0 as D → ½.
  - Thm 1.2 gives asymmetric non-elliptic solutions accumulating at
    D = ½.
  - Our Theorems D.8 and D.9 work in the complementary regime D → ½, with
    C³ or C² closeness and explicit neighbourhoods ∝ (½ − D) and
    (½ − D)². The C⁴ uniform theorem is the paper's Theorem C4.
- **Ryabogin's flotation papers.**
  - D. Ryabogin, *A negative answer to Ulam's problem 19 from the Scottish
    Book*, Ann. of Math. (2) 195 (2022) 1111–1150. It constructs bodies
    floating in equilibrium in every direction, a perturbative
    construction near the ball in a different equation (centroid
    condition, density ≠ ½).
  - Alfonseca–Nazarov–Ryabogin–Yaskin, Adv. Math. 390 (2021) 107920:
    local Busemann–Petty problems 5 and 8 near the ball for n ≥ 3. In the
    plane, BP5 is exactly our limit equation Φ₀ = const, whose
    non-elliptic (Radon) solutions show that the λ → 0 limit alone cannot
    give rigidity.
  - Fish–Ryabogin–Sun–Yaskin, *On determination of convex bodies by their
    section functions*, arXiv:2610.10229 (2026): homothety over an
    interval of densities (planar: ellipses), and n ≥ 3.
  - None of these treats a single density near ½ with regularity below
    C⁴.
- **Zawalski**, *On the homothety conjecture for the body of flotation and
  the body of buoyancy on a plane*, arXiv:2507.11850 (2025). It gives the
  D → ½ limit, the polar intersection body, and its link to BP5 and Radon
  curves; the paper's prop:limit is known in substance from it. It has no
  quantitative local rigidity.
- **Recent citing and related works** (checked today):
  - J. Rodriguez Marcondes and A. Stancu, *On certain infinitesimal
    homothetic conditions in affine geometry* (2026, Concordia
    repository) [RMS of the paper];
  - Dann, Herscovici, Myroshnychenko, *Flotation rigidity for convex
    polytopes*, arXiv:2605.09776 (v2 2026-11-11): determination of
    polytopes from liquid-level and buoyancy data at densities ≠ ½, a
    different problem;
  - C. Reuter, *Local fixed point results for centroid body operators*,
    arXiv:2312.10574 (2023): for n ≥ 3, bodies Banach–Mazur-close to the
    ball that are fixed points of the p-centroid operators, or whose
    centroid body is a dilate of the polar intersection body (our limit
    object as D → ½), are ellipsoids. It uses spherical harmonics, and it
    is a different equation with no small parameter;
  - Florentin, Schütt, Werner, Zhang, *Convex floating bodies of
    equilibrium*: Ulam's problem for symmetric bodies at density ½.

  Constructor C's arXiv and web re-check of 2026-12-09 (constructor_C.md
  §1) found nothing newer that settles N123.
- **What is new here.**
  - (a) The chord transport identities (Lemma D.2(i)–(iii)) as a tool to
    lower regularity. They are elementary, but we did not find them
    stated, nor used, for flotation bodies.
  - (b) The C³ expansion estimates with the sharp order λ.
  - (c) Rigidity in C³ and C² with explicit (½ − D)- and
    (½ − D)²-neighbourhoods.
  - (d) The explicit second variation b(j,l) of Φ_λ at the disc.
  - (e) The obstruction of Prop D.11, which shows that uniform C³
    rigidity needs slaving.
  - (f) The reduction of uniform C³ rigidity to one tame estimate (T2a′).
- **Openness.** N123 (the global symmetric case, a single D) is still
  open. Our results are local.

---

## 11. Claims ledger

| # | claim | tag | where |
|---|---|---|---|
| D.1 | C⁴ enters only via (E3), (E4) | [proved] | §2 |
| D.2 | transport identity, ∂_θℓ = −∂_u𝒢, ∂_θ𝒢 = −∂_uℋ − uℓ, midpoint form, formula for 𝓜 | [proved] + [numerical check] | §3 |
| D.3 | Y + 1, ∂³_ub, W closed form, formula for 𝓜′; Φ_λ ∈ C³ for f ∈ C³ | [proved] + [numerical check] | §3 |
| D.4 | \|Y + 1\| ≤ ξ₀d₂, \|W\| ≤ V₀d₃, V₀ ≤ 2.6058 | [proved] (interval) | §4 |
| D.5 | (E3′) ‖λ²𝓔″‖ ≤ 1.6348λd₃ | [proved] (interval) | §4 |
| D.6 | (E4′) osc(𝓔 − Ψ₂) ≤ 1.7023λd₃ | [proved] (computer-assisted, interval) | §4 |
| D.7 | d₂ ≤ 100.75λd₃ for normalised solutions | [proved] (interval) | §5 |
| D.8 | C³ rigidity: Γ₃ = 2.58·10⁻⁴ (normalised, × λ); γ₃ = 3.3·10⁻⁶ × (½ − D) | [proved] (interval) | §6 |
| D.9 | C² rigidity: γ₂ = 1.37·10⁻³ × (½ − D)² | [proved] (interval; (a) = prop:Cprime) | §6 |
| D.10 | bilinear symbol b(j,l), b(2,2) = m₄ | [proved] + [numerical check] | §7.2 |
| D.11 | obstruction: λρ/γ → 3/128 (C³), bounded (C⁴), ~λ^{α−1} (C^{3,α}) | [proved] (asymptotics) + [numerical] | §7.3 |
| D.12 | uniform C³ rigidity | [conditional on (T1), (T2)] | §8 |
| T1 | two-scale expansion step | [conditional; sketch] | §8.2 |
| T2a′ | tame C³ estimate of N_λ: smallest missing lemma | [conditional]; evidence: symbol bounds [proved], ratio ≤ 0.213 on 8 families, λ ≥ 0.0125 [numerical] | §8.3 |
| T2b | inversion of L_λ on \|k\| > κ/λ in C³ | [conditional; standard, not written] | §8.2 |
| C^{3,α} | neighbourhood ∝ λ^{1−α} | [conditional; sketch] | §9 |
| F1 | direct C³ rerun of the scheme gives only d₂ ≲ λd₃: not uniform | [failed] (for uniformity) | §5, §7 |
| F2 | Wiener-algebra treatment of N_λ | [failed] (Beurling–Helson) | §8.2 |
| F3 | two-scale estimate for all test functions v (constructor C) | [failed] | §8.3 |
| F4 | any λ-independent C^{3,α}/H^s-type norm | [failed] (Prop D.11) | §9 |
| L | N123 still open; no prior sub-C⁴ result near D = ½ | [bibliographic] | §10 |

---

## 12. Files and reproduction

All scripts run in a few seconds each with `nice -n 10 python3 X.py`, use
at most one core, and need `mpmath` and `numpy`. They reuse
`code_B/nb.py` (`Body`, `Phi`, `E`, `Psi2`, `m_k`).

- `code_D/constants_D.py` → `constants_D_output.txt`. Interval arithmetic
  (40 digits, outward rounding) for everything in §§4–6:
  - the paper's constants, recomputed;
  - V₀, C′_{E3}, c′₁₁ (400 cells), C′_{E4};
  - the chain A′₁, …, A′₄, C″_A and Γ₃;
  - C₂ and C₃ from eq:normconst, with an s-search;
  - the GL(2) thresholds for γ₂ and γ₃, for λ₀ = 2/5 and ½.

  It ends with "all checks passed".
- `code_D/e3e4_check_D.py` → `e3e4_check_D_output.txt`. Finite-difference
  checks of Lemmas D.2 and D.3 and the sharpness ratios of §2.
- `code_D/bilinear_D.py` → `bilinear_D_output.txt`. Lemma D.10 against
  mixed second differences, the table of Prop D.11, and the nonlinear
  check.
- `code_D/slaving_D.py` → `slaving_D_output.txt`. The test of (T2a′) in
  §8.3: the exact quadratic part from b(j,l), and the nonlinear N_λ with
  spectral truncation and a noise check. It takes about 30 seconds.

Naming in the code: `Vclosed` is W, `E` is the paper's V = PC − u, and
`G` is 𝒢.
