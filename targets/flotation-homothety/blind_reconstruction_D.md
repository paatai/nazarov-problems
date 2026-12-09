# Blind reconstruction D — flotation-homothety (N123), fourth pass

Role: blind reconstructor, level 1, for the statements R1–R4 of `blind_statements_D.md`.
Read: `targets/ROLES.md`, `blind_statements_D.md`, `AUDIT.md`, `paper/flotation-homothety/main.tex` (version 3).
Not read: `constructor_D.md`, `audit_hostile_D.md`, `code_D/`, or any other file of this pass.
Code: `code_blind_D/` (two scripts and their two text outputs). No git writes, and nothing was appended to `AUDIT.md`.

**Level reached: 1**

## Verdicts

| | verdict | constants obtained here (λ₀ = 2/5) | claimed | extra hypotheses |
|---|---|---|---|---|
| R1 | **[proved]** | — | — | none |
| R2 | **[proved]**, with better constants | C′_E3 ≤ 0.6357, C′_E4 ≤ 0.9770. The order λ is sharp: for every λ ∈ (0, 2/5] the best constants are at least 0.1215·λ and 0.0139·λ | 1.635, 1.703 | none beyond (SA) and f ∈ C³; no smallness of d₃ is needed |
| R3 | **[proved]**, with better constants | normalised form Γ₃ = 3.5·10⁻⁴ (any Γ₃ ≤ 3.595·10⁻⁴); GL(2) form γ₃ = 5.3·10⁻⁶ | 2.58·10⁻⁴, 3.3·10⁻⁶ | none (Prop A′ needs d₃ ≤ η₀; the hypothesis implies it) |
| R4 | **[proved]**, with a better constant | γ₂ = 1.5·10⁻³ | 1.37·10⁻³ | none |

The claimed constants follow a fortiori: the R2 bounds here are smaller, and the R3 and R4 thresholds here are larger. Every
constant is certified in interval arithmetic by `code_blind_D/constants_interval.py`; every check in its output prints [OK].
The claimed values are reproduced exactly when two choices are made: the claimed (E3′) and (E4′) constants are fed into the
chain of Proposition A (remark after Proposition 3.1), and the normalisation constants are taken at η = 0.01 (§3.4).

## 0. Conventions and cited results

The notation is that of the paper, Sections ss:setup to ss:proofB:
- h = 1 + f with f π-periodic, and d_j = ‖f‖_{C^j} = Σ_{i≤j} ‖f^{(i)}‖ (the sum norm). I write a_i = ‖f^{(i)}‖, so d₃ = a₀ + a₁ + a₂ + a₃.
- (SA): f ∈ C², d₂ ≤ η₀ = 1/100 and 0 < λ ≤ λ₀ ∈ {2/5, 1/2}.
- (N): f̂₀ = f̂_{±2} = 0.
- t = 1 throughout. β = β₊(θ,u), S, C, P = ϱ(β), P₁ = ϱ′(β), U, V, Ξ = −1/(PS³) and Λ(θ,u) = Ξ(θ,u) + Ξ(θ,−u) are as in the paper.
- h_± = ϱ_± = 1 ± η₀, u₀ = λ₀h₊, C₊ = u₀ + η₀, S₋ = (1 − C₊²)^{1/2}, ξ₀ = 1/(ϱ₋S₋³). F_±, Q_±, C_E2, δ_max and κ₃ are as in
  Table tab:constants; C_* and C_S are as in Lemmas defect and stability. All of them are recomputed in interval arithmetic in
  section A of the script and agree with the paper.

Cited verified results:
- Prop reform and Prop limit(b);
- Lemmas chord, psi2, functionals and B1, and the derivative rules (rules);
- Lemmas multipliers, identity, defect and stability;
- Lemma xi for ξ₀ and ξ₁ only, and Lemma E for (E2) only;
- Prop A, whose Steps 1–4 serve as a template;
- Prop Cprime;
- Lemma normalise, through formula (normconst) of Step 4 of its proof;
- Theorem thm:local.

**Which remainder 𝓔 is meant.** Here 𝓔 = 𝓔_λ(K) of (Elambda), the exact remainder in Φ_λ = Φ₀ + λ²𝓔_λ (Lemma functionals).
It is not 𝓔_λ − Ψ₂, the remainder after the second-order term of Lemma expansion. For that function the C³ form of (E3) is
false (Remark 2.7).

## 1. R1 — [proved]

*Statement.* In the proof of Theorem thm:local, f ∈ C⁴ is used only in (E3) and (E4); every other step holds for f ∈ C³ or for f ∈ C².

*Proof (dependency audit).* The proof of Theorem thm:local runs as follows:
- (a) combines (SA), Prop reform, Prop A and Prop Cprime;
- (b) combines Lemma normalise, Prop limit(b) and (a);
- (c) repeats (a) and (b) with λ₀ = 1/2.

The table lists every ingredient with the regularity its proof actually uses.

| ingredient | regularity used |
|---|---|
| Prop reform, Prop limit(b) | none (convex body) |
| (SA), with K_t ∈ 𝒦(h₋, R_x, ϱ₋, ϱ₊) | C² |
| Lemmas chord, psi2, functionals | C² (that is, K ∈ 𝒦) |
| Lemma B1 | C². The bound \|P₁\| ≤ d₃ needs C³. The bound \|P₂\| ≤ d₄ needs C⁴ and is used only for ξ₂ and ξ₃ in Lemma xi |
| derivative rules | C^m for any m ≥ 2 |
| Lemmas firstvar, multipliers | C² |
| Lemma identity | C³ |
| Lemma defect | K ∈ 𝒦 (F is C¹) |
| Lemma stability | C² |
| Lemma xi: ξ₀; ξ₁; ξ₂ and ξ₃ | C²; C³; C⁴ (through P₂). ξ₂ and ξ₃ enter only (E3) and (E4) |
| Lemma E, "𝓔 is C²" | The paper proves it with m = 4, but it holds for f ∈ C³: Lemma 2.2 below, for every K; or, for solutions, F = c − λ²𝓔 is C² by Lemma identity |
| (E2) | C³ (one θ-derivative of Ξ, so m = 3) |
| (E3), (E4) | C⁴ (∂²_θΞ and ∂²_uΞ contain P₂ = f″ + f⁗) |
| Prop A, Steps 1–4 apart from (E3) and (E4) | C³ ((E2), identity, defect and stability, with d₃² ≤ η₀d₃) |
| Prop Cprime (Lemma Rprime, multipliers, duality) | C² ("only (SA) is assumed") |
| Lemma normalise | C^M for every M ≥ 1 |

So C⁴ *regularity* is used only through (E3) and (E4). The C⁴ *norm* also appears in the hypothesis d₄ ≤ Γ of (a) and in the
choice M = 4 in (b), but only because the conclusion of Prop A, d₂ ≤ C_Aλ²d₄, is written with d₄. That d₄ comes from (E3) and
(E4); the other inputs of Prop A need only d₃ ≤ η₀. This agrees with the first sentence of the paper's Remark m3, checked here
independently. ∎

## 2. R2 — [proved]: C′_E3 ≤ 0.6357 and C′_E4 ≤ 0.9770 (λ₀ = 2/5); the order λ is sharp

### 2.1 Once-integrated form of 𝓔

**Lemma 2.1.** Assume (SA). Let Z(θ,u) = cot(β₊(θ,u) − θ) = C/S and 𝒵(θ,u) = Z(θ,u) − Z(θ,−u). Then for every θ
> (2.1) 𝓔(θ) = −(1/(2λ)) ∫₀^{h(θ)} (h(θ) − v) 𝒵(θ, λv) dv,

and ∂_uZ = 1/(PS³) ∈ (0, ξ₀] for |u| ≤ u₀. Hence |𝒵(θ,u)| ≤ 2ξ₀|u|.

*Proof.* Write h = h(θ) and H = λh, so H ≤ u₀ < h₋ ≤ h.
1. By (Phi), Φ_λ − Φ₀ = (1/(2λ)) ∫₀^H (ℓ(θ,u) − ℓ(θ,0)) du.
2. By Lemma chord, ℓ(θ,·) = b(θ,·) + b(θ,−·) is C² on (−h, h) and ∂_ub = −Z. So ∂_uℓ(θ,u) = −𝒵(θ,u), and therefore
   ℓ(θ,u) − ℓ(θ,0) = −∫₀^u 𝒵(θ,s) ds.
3. By Fubini, ∫₀^H ∫₀^u 𝒵(θ,s) ds du = ∫₀^H (H − s) 𝒵(θ,s) ds.
4. With Lemma functionals this gives λ²𝓔 = −(1/(2λ)) ∫₀^H (H − s) 𝒵(θ,s) ds. Substituting s = λv gives (2.1).
5. Finally, ∂_uZ = −∂_uβ₊/S² = 1/(PS³) by Lemma chord, and 0 < 1/(PS³) ≤ 1/(ϱ₋S₋³) = ξ₀ by Lemma B1. ∎

Formula (2.1) is (Elambda) integrated by parts once along the chord. It is the step that Remark m3 anticipates but does not
carry out.

### 2.2 Second derivative

**Lemma 2.2.** Assume (SA) and f ∈ C³. Then Z is C² on {|u| < h(θ)}, with

    Z_θ  = −U/(PS³),
    Z_θθ = [f‴(β) − f″(β)C/S]/(PS²) + 2P₁U/(P²S³) + P₁U²/(P³S⁴) + 3CU²/(P²S⁵).

Moreover 𝓔 ∈ C²(𝕋) and

    (2.2)  𝓔″ = −(1/(2λ)) [ h′² 𝒵(θ,λh) + h″ ∫₀^h 𝒵(θ,λv) dv + 2h′ ∫₀^h ∂_θ𝒵(θ,λv) dv + ∫₀^h (h−v) ∂²_θ𝒵(θ,λv) dv ].

Only ϱ′ = f′ + f‴ appears; ϱ″ does not.

*Proof.*
1. By the derivative rules with m = 3, β₊ is C², so Z is C².
2. By (rules), and since D_θS = C(β_θ − 1) = CU/(PS), we get Z_θ = −(β_θ − 1)/S² = −U/(PS³).
3. Use D_θU = V − P₁β_θS, D_θP = P₁β_θ and D_θ(PS³) = P₁β_θS³ + 3SCU. This gives
   Z_θθ = −V/(PS³) + P₁β_θ/(PS²) + UP₁β_θ/(P²S³) + 3CU²/(P²S⁵).
4. Substitute β_θ = 1 + U/(PS), V = f″(β)C + f′(β)S and P₁ = f′(β) + f‴(β). The f′(β) terms cancel in −V/(PS³) + P₁/(PS²), and
   the stated formula for Z_θθ follows.
5. For (2.2), let g(θ,v) = (h(θ) − v)𝒵(θ,λv). It is defined for v ∈ [0, h₊], because λv ≤ u₀ < h₋. It is C² in θ, ∂_θg and ∂²_θg are
   continuous on 𝕋 × [0, h₊], and g(θ, h(θ)) = 0. Leibniz's rule, applied twice with the upper limit h ∈ C³, gives 𝓔 ∈ C² and
   (2.2). ∎

### 2.3 Pointwise bounds

**Lemma 2.3.** Assume (SA), f ∈ C³ and |u| ≤ u₀.
- (a) |U| ≤ a₁ + a₂ ≤ η₀, |P − 1| ≤ a₀ + a₂, |P₁| ≤ a₁ + a₃ and |C − u| ≤ C₊a₀ + a₁.
- (b) |Z_θ| ≤ ξ₀|U| ≤ ξ₀η₀; hence |∂_θ𝒵| ≤ 2ξ₀η₀.
- (c) |Z_θθ| ≤ z₃a₃ + z₂a₂ + z₁a₁, where
  - z₃ = 1/(ϱ₋S₋²) + 2η₀/(ϱ₋²S₋³) + η₀²/(ϱ₋³S₋⁴);
  - z₂ = C₊/(ϱ₋S₋³) + 3C₊η₀/(ϱ₋²S₋⁵);
  - z₁ = 2η₀/(ϱ₋²S₋³) + η₀²/(ϱ₋³S₋⁴) + 3C₊η₀/(ϱ₋²S₋⁵).
- (d) |∂_uΞ(θ,u) − (Ξ^B)′(u)| ≤ D₃* := p₃(a₁ + a₃) + p₂(a₀ + a₂) + p₁(C₊a₀ + a₁), where
  - p₃ = 1/(ϱ₋³S₋⁴);
  - p₂ = 3C₊(1 + ϱ₋)/(ϱ₋²S₋⁵);
  - p₁ = 3(S₋⁻⁴ + 5C₊²S₋⁻⁶)/S₋.

*Proof.*
- (a) This is the proof of Lemma B1(i) and (iv) with t = 1, keeping the individual norms: U = f′(β)C − f″(β)S,
  P − 1 = (f + f″)(β), P₁ = (f′ + f‴)(β) and C − u = −f(β)C + f′(β)S, together with |C| ≤ C₊ and |S|, |C| ≤ 1.
- (b) Follows from Lemma 2.2 and 1/(PS³) ≤ ξ₀.
- (c) Lemma B1 gives P ≥ ϱ₋, S ≥ S₋ and |C| ≤ C₊. Bound the four terms of Z_θθ separately, using
  |P₁||U| ≤ η₀(a₁ + a₃), |P₁|U² ≤ η₀²(a₁ + a₃) and U² ≤ η₀(a₁ + a₂).
- (d) For f ∈ C³, Ξ is C¹. By the derivative rules, ∂_uΞ = −P₁/(P³S⁴) − 3C/(P²S⁵), and for the disc (Ξ^B)′(u) = −3u(1 − u²)^{−5/2}.
  Write φ(α) = cos α/sin⁵α, α = β − θ and α_B = arccos u. Then

      ∂_uΞ − (Ξ^B)′ = −P₁/(P³S⁴) − 3(C/S⁵)(P⁻² − 1) − 3[φ(α) − φ(α_B)].

  - The first term is at most p₃(a₁ + a₃).
  - Second term: |P⁻² − 1| = |1 − P|(1 + P)/P² ≤ (1 + ϱ₋)ϱ₋⁻²(a₀ + a₂).
  - Third term: α and α_B both lie in I_α = [arccos C₊, π − arccos C₊] (Lemma B1). On I_α,
    |φ′| = sin⁻⁴α + 5cos²α·sin⁻⁶α ≤ S₋⁻⁴ + 5C₊²S₋⁻⁶. Also |α − α_B| ≤ |C − u|/S₋, because arccos is S₋⁻¹-Lipschitz on [−C₊, C₊]. ∎

Certified values for λ₀ = 2/5: z₃ ≤ 1.246244, z₂ ≤ 0.574703, z₁ ≤ 0.047481, p₃ ≤ 1.501068, p₂ ≤ 4.034937 and p₁ ≤ 9.764659.

### 2.4 (E3′)

**Theorem 2.4.** Assume (SA) and f ∈ C³. Then

    ‖λ²𝓔″‖ ≤ λ (c₃a₃ + c₂a₂ + c₁a₁) ≤ C′_E3 λ d₃,

where c₃ = ½h₊²z₃, c₂ = ½h₊²(λ₀ξ₀ + z₂), c₁ = ξ₀h₊η₀(λ₀ + 2) + ½h₊²z₁ and C′_E3 = max(c₁, c₂, c₃).
- For λ₀ = 2/5: c₃ ≤ 0.635647, c₂ ≤ 0.566350 and c₁ ≤ 0.056680, so **C′_E3 ≤ 0.6357** < 1.635.
- For λ₀ = 1/2: C′_E3 ≤ 0.8477.

*Proof.* In (2.2) use |h′| ≤ a₁ ≤ η₀ (so h′² ≤ η₀a₁), |h″| ≤ a₂, h ≤ h₊ and λ ≤ λ₀, together with Lemmas 2.1 and 2.3:
- |𝒵(θ,λh)| ≤ 2ξ₀λh₊;
- ∫₀^h |𝒵(θ,λv)| dv ≤ ξ₀λh₊²;
- ∫₀^h |∂_θ𝒵| dv ≤ 2ξ₀η₀h₊;
- ∫₀^h (h − v)|∂²_θ𝒵| dv ≤ h₊² sup|Z_θθ|.

Hence

    |λ²𝓔″| ≤ (λ/2) [2ξ₀λ₀h₊η₀a₁ + ξ₀λ₀h₊²a₂ + 4ξ₀h₊η₀a₁ + h₊²(z₃a₃ + z₂a₂ + z₁a₁)],

which is the first inequality. The second follows from Σ c_j a_j ≤ (max_j c_j)·d₃. ∎

### 2.5 (E4′)

**Theorem 2.5.** Assume (SA) and f ∈ C³. Let m_B = 3(1 − u₀²)^{−5/2} and w = h₊⁴/12. Then

    osc(𝓔 − Ψ₂(K)) ≤ λ w (D₃* + m_Bλ₀a₀) = λ(e₃a₃ + e₂a₂ + e₁a₁ + e₀a₀) ≤ C′_E4 λ d₃,

where e₃ = wp₃, e₂ = wp₂, e₁ = w(p₃ + p₁), e₀ = w(p₂ + C₊p₁ + m_Bλ₀) and C′_E4 = max e_j.
- For λ₀ = 2/5: e₃ ≤ 0.130168, e₂ ≤ 0.349898, e₁ ≤ 0.976930 and e₀ ≤ 0.862919, so **C′_E4 ≤ 0.9770** < 1.703.
- For λ₀ = 1/2: C′_E4 ≤ 1.7423.

*Proof.*
1. As in the paper's proof of (E4), which uses only Lemma psi2, (𝓔 − Ψ₂)(θ) = ¼∫₀^h (h − v)² 𝓓(θ,λv) dv with
   𝓓(θ,w) = Λ(θ,w) − Λ(θ,0).
2. For f ∈ C³, Λ(θ,·) is C¹ on [−u₀, u₀] with ∂_uΛ(θ,s) = ∂_uΞ(θ,s) − (∂_uΞ)(θ,−s). So 𝓓(θ,w) = ∫₀^w ∂_uΛ(θ,s) ds. Likewise
   𝓓^B(w) = ∫₀^w (Λ^B)′(s) ds, with (Λ^B)′(s) = (Ξ^B)′(s) − (Ξ^B)′(−s).
3. By Lemma 2.3(d), |𝓓(θ,w) − 𝓓^B(w)| ≤ 2D₃*|w|.
4. Let G_B(H) = ¼∫₀^H (H − v)² 𝓓^B(λv) dv. Then
   |(𝓔 − Ψ₂)(θ) − G_B(h(θ))| ≤ ¼∫₀^h (h − v)²·2D₃*λv dv = D₃*λh⁴/24.
5. For |w| ≤ u₀, |𝓓^B(w)| = 2[(1 − w²)^{−3/2} − 1] ≤ 3w²(1 − u₀²)^{−5/2} = m_Bw². Hence
   |G_B′(H)| = |½∫₀^H (H − v) 𝓓^B(λv) dv| ≤ m_Bλ²H⁴/24, and so |G_B(h(θ)) − G_B(1)| ≤ m_Bλ²h₊⁴a₀/24.
6. So (𝓔 − Ψ₂)(θ) differs from the constant G_B(1) by at most (h₊⁴/24)(λD₃* + m_Bλ²a₀). The oscillation is at most twice this;
   finally use λ² ≤ λ₀λ. ∎

### 2.6 Sharpness of the order λ

**Proposition 2.6.** Let λ ∈ (0, 2/5]. Take the suprema over origin-symmetric K with h_K = 1 + f, where f is a trigonometric
polynomial satisfying (SA) and (N) and d₃ may be arbitrarily small. Then

    sup ‖λ²𝓔_λ(K)″‖ / (λ d₃) ≥ 0.1215    and    sup osc(𝓔_λ(K) − Ψ₂(K)) / (λ d₃) ≥ 0.0139.

Consequences:
- Neither ‖λ²𝓔″‖ ≤ Cλ²d₃ nor osc(𝓔 − Ψ₂) ≤ Cλ²d₃ can hold with C independent of λ. This remains true for d₃ → 0, in the
  normalised class and for C^∞ bodies.
- The order λ in R2 cannot be improved. The optimal constants for λ₀ = 2/5 lie in [0.1215, 0.6357] for (E3′) and in
  [0.0139, 0.9770] for (E4′).

*Proof.* Fix an even k ≥ 4 and let h_s = 1 + s cos kθ, with K_s the corresponding body. For small |s|, (SA) and (N) hold and
d₃(K_s) = |s|(1 + k + k² + k³).

(i) *Smoothness.*
- G(β,θ,u,s) = h_s(β)cos(β − θ) − h_s′(β)sin(β − θ) − u is real-analytic. At β = β₊ we have ∂_βG = −ϱ_s(β)sin(β − θ) ≠ 0,
  provided |s| < 1/(k² − 1).
- By the implicit function theorem, β₊ is real-analytic in (θ,u,s) on {|u| < h_s(θ)}. Hence so are b_s and ℓ_s, and so are
  Φ_λ(K_s)(θ) = (1/(2λ))∫₀^{λh_s(θ)} ℓ_s(θ,u) du, Φ₀(K_s)(θ) = h_s(θ)b_s(θ,0), and Ψ₂(K_s)(θ), which is given by (Psi2) with
  ψ_s(θ) = β₊^s(θ,0).
- Therefore E(s,θ) := λ²𝓔_λ(K_s)(θ) = (Φ_λ − Φ₀)(K_s)(θ) is real-analytic. Since E(0,·) is constant,
  ∂²_θE(s,·) = s·∂²_θ∂_sE(0,·) + O(s²) uniformly in θ. The same holds for (𝓔 − Ψ₂)(K_s).

(ii) *First variation.*
- By Lemma multipliers(c) (𝓛_λ is linear, and m_{−k} = m_k) and Lemma functionals, ∂_sE(0,θ) = (m_k − 1 − i^k) cos kθ. This is the
  computation of Remark m3.
- By Lemma psi2, Ψ₂ = −F³/(6(ϱh³)∘ψ). At s = 0: F = 1, ϱh³ ≡ 1, (ϱh³)′ ≡ 0, ∂_sF = (1 + i^k) cos kθ and ∂_s(ϱ_sh_s³) = (4 − k²) cos kβ.
  Hence ∂_s[(ϱh³)∘ψ] = (4 − k²) i^k cos kθ and ∂_sΨ₂ = −(1/6)(3 + (k² − 1)i^k) cos kθ.
- Put n_k = m_k − 1 − i^k + (λ²/6)(3 + (k² − 1)i^k). As s → 0,

      ‖λ²𝓔″‖/(λd₃) → k²|m_k − 1 − i^k| / (λ(1 + k + k² + k³)),
      osc(𝓔 − Ψ₂)/(λd₃) → 2|n_k| / (λ³(1 + k + k² + k³)).

(iii) *Choice of k.* By Lemma multipliers(a), m_k = cos β₀ + i^k sin(kβ₀)/(k sin β₀) with sin β₀ = λ. So |m_k − cos β₀| ≤ 1/(kλ),
and cos β₀ ≥ √0.84.
- *(E3′).* Take k = 4⌈1/(2λ)⌉. Then i^k = 1, k ≥ 8 and 2 ≤ kλ < 2 + 4λ ≤ 3.6, so |m_k − 2| ≥ 2 − 1 − ½ = ½. The first limit is
  therefore at least 1/(2kλ(1 + 1/8 + 1/64 + 1/512)) > 1/(2·3.6·1.14258) ≥ **0.12156**.
- *(E4′).* Take k = 4⌈1/λ⌉. Then i^k = 1, k ≥ 12 and 4 ≤ kλ < 5.6. So n_k = m_k − 2 + (λ²/6)(k² + 2) ≥ √0.84 − ¼ − 2 + 16/6 ≥ 1.33318,
  and the second limit is at least 2·1.33318/(5.6³(1 + 1/12 + 1/144 + 1/1728)) ≥ **0.01392**. ∎

Numerical evidence, not used in the proof:
- The linear suprema over k at λ = 0.4, 0.2, 0.1, 0.05 are 0.309, 0.306, 0.310, 0.314 for (E3′) and 0.0435, 0.0456, 0.0466, 0.0471
  for (E4′). This is consistent with Remark m3's 0.317/λ and 0.047/λ, which are normalised by λ²d₃.
- Nonlinear evaluations at s = 10⁻⁶ agree with the linear values to within 4·10⁻³.

### 2.7 Remarks on how R2 should be read

1. No smallness of d₃ beyond (SA) is used; R2's phrase "d₃ small" is not needed.
2. R2 is a statement about 𝓔 = 𝓔_λ. For the second-order remainder 𝓔_λ − Ψ₂, the C³ form of (E3) is false:
   - Ψ₂ contains ϱ∘ψ = (1 + f + f″)∘ψ, which in general is only C¹ when f ∈ C³, so (𝓔 − Ψ₂)″ need not exist;
   - even in the linearisation, ‖λ²(𝓔 − Ψ₂)″‖ ~ k²|n_k| ~ λ²k⁴/6 as k → ∞, which is not O(d₃) = O(k³).
   (E4′) involves no derivative and holds as proved.

## 3. R3 — [proved]: Γ₃ = 3.5·10⁻⁴ and γ₃ = 5.3·10⁻⁶

### 3.1 The C³ expansion step

**Proposition 3.1 (Prop A′).** Assume (SA), f ∈ C³, d₃ ≤ η₀ and (N). If Φ_λ(K) is constant, then

    d₂ ≤ C′_A λ d₃,    C′_A = C_S A′₄,

with C′_A ≤ 72.323 for λ₀ = 2/5 and C′_A ≤ 123.18 for λ₀ = 1/2.

*Proof.* Follow Steps 1–4 of the proof of Prop A, with three changes: keep (E2), which is a C³ estimate; replace (E3) and (E4)
by (E3′) and (E4′); and replace the bookkeeping factor λ²d₄ by λd₃, using λ² ≤ λ₀λ and d₃² ≤ η₀d₃.

Notation: c ≡ Φ_λ(K); F = Φ₀(K) = c − λ²𝓔, which is C² by Lemma 2.2; Q = −6Ψ₂ = F³/(q∘ψ) ∈ [Q₋, Q₊];
c′ = F(θ₀) ∈ [F₋, F₊].

- *Step 1.* By Lemma defect and (E2), 0 ≤ 𝓔∘ψ − 𝓔 ≤ C_*λ²𝓔′² ≤ C_*C_E2²η₀λ₀·λd₃. With (E4′) this gives ‖Q − Q∘ψ‖ ≤ A′₁λd₃, where
  A′₁ = 6(C_*C_E2²η₀λ₀ + C′_E4).
- *Step 2.* Lemma identity gives Q(Q∘ψ) = F³(1 + e₁∘ψ)/(F∘ψ).
  - We have |F′| ≤ λ²C_E2d₃, |F″| = λ²|𝓔″| ≤ C′_E3λd₃ and |h′| ≤ η₀. Hence ‖e₁‖ ≤ E′₁λd₃ with
    E′₁ = (2h₊λ₀³C_E2²η₀ + h₊F₊C′_E3 + 2η₀F₊λ₀C_E2)/(F₋²ϱ₋).
  - osc F ≤ (π/2)C_E2λ²d₃. So δ_F ≤ (π/2)C_E2λ₀λd₃/F₋, and δ_F ≤ δ_max because d₃ ≤ η₀.
  - Therefore ‖Q(Q∘ψ) − c′²‖ ≤ A′₂λd₃, where A′₂ = F₊²[κ₃(π/2)C_E2λ₀/F₋ + (1 + κ₃δ_max)E′₁].
- *Step 3.* ‖Q − c′‖ ≤ A′₃λd₃ with A′₃ = (A′₂ + Q₊A′₁)/(Q₋ + F₋). Then ‖q − c′²‖ ≤ A′₄λd₃ with
  A′₄ = [3F₊²(π/2)C_E2λ₀ + F₊²A′₃]/Q₋.
- *Step 4.* Lemma stability (with d₀ ≤ η₀) gives d₂ ≤ C_S A′₄ λd₃.

Certified values for λ₀ = 2/5: A′₁ ≤ 5.8850, E′₁ ≤ 0.7018, A′₂ ≤ 4.1380, A′₃ ≤ 5.6462, A′₄ ≤ 9.2398 and C′_A ≤ 72.3223. ∎

*Remark.* Feeding the claimed constants 1.635 and 1.703 into the same chain gives C′_A ≤ 100.775 and
C′_A·2.58·10⁻⁴ ≤ 0.02599986 < 0.026. The claimed Γ₃ = 2.58·10⁻⁴ is therefore exactly what this chain yields from the claimed
constants; it closes, with a relative margin of only 6·10⁻⁶ (certified).

### 3.2 Normalised form

**Theorem 3.2.** Let K be origin-symmetric with h_K = 1 + f, where f ∈ C³ satisfies (N) and d₃ ≤ Γ₃λ with Γ₃ = 3.5·10⁻⁴.
Suppose K^D = λK for some D ∈ (0, ½) and λ ∈ (0, 2/5]. Then K = B. The theorem holds a fortiori with the claimed
2.58·10⁻⁴; any Γ₃ ≤ 0.026/C′_A, which is at least 3.595·10⁻⁴, works.

*Proof.*
1. d₂ ≤ d₃ ≤ 0.4Γ₃ = 1.4·10⁻⁴ ≤ η₀, so (SA) holds with λ₀ = 2/5, and so does d₃ ≤ η₀.
2. By Prop reform, λ < 1 and Φ_λ(K) is constant.
3. By Prop 3.1, d₂ ≤ C′_Aλd₃ ≤ 72.323·3.5·10⁻⁴·λ² ≤ 0.02532λ² < c₀′λ².
4. By Prop Cprime, f = 0. ∎

### 3.3 GL(2) form

**Theorem 3.3.** Let K be origin-symmetric with K^D = λK for some D ∈ (7/18, ½) and λ > 0. Suppose
‖h_{AK} − 1‖_{C³} < γ₃(½ − D) for some A ∈ GL(2), with γ₃ = 5.3·10⁻⁶. Then K is an ellipse centred at 0. The theorem holds a
fortiori with the claimed 3.3·10⁻⁶.

*Proof.*
1. L = AK is origin-symmetric and L^D = λL. Put η = ‖h_L − 1‖_{C³}. Since ½ − D < 1/9, η < γ₃/9 < 6·10⁻⁷ ≤ 0.01.
2. Apply Lemma normalise with M = 3. It gives K′ = te^YL with h_{K′} = 1 + f, (N), and d₃ ≤ C₃(η)η. Here C₃(η) is the right
   side of (normconst) divided by η (with M = 3 and ν = 3η). By Step 4 of that proof, C₃(η) is a non-decreasing function of η,
   so C₃(η) ≤ C₃(6·10⁻⁷) ≤ 102.772 (with s = 2.48). Also K′^D = λK′.
3. Put δ = 102.772·6·10⁻⁷ < 6.2·10⁻⁵. Then d₀ ≤ d₃ ≤ δ, so (1 − δ)B ⊂ K′ ⊂ (1 + δ)B.
4. Prop limit(b) gives λ ≤ π((1+δ)/(1−δ))²(½ − D) < 0.34915 < 2/5, and also ½ − D ≤ (2/π)((1+δ)/(1−δ))²λ.
5. Hence d₃ ≤ C₃η < C₃γ₃(½ − D) ≤ C₃γ₃(2/π)((1+δ)/(1−δ))²λ ≤ 3.4685·10⁻⁴·λ < Γ₃λ.
6. By Theorem 3.2, K′ = B, so K = (te^YA)⁻¹B. ∎

### 3.4 The GL(2) norm change

(normconst) is evaluated here at the small η that actually occurs. Lemma normalise quotes its constants at η = 0.01, where
C₃(0.01) ≤ 122.24 (s = 2.28) and C₂(0.01) ≤ 46.49 (s = 1.73). With those values the chain gives exactly the claimed constants:
- γ₃ = 3.3·10⁻⁶, since C₃γ₃(2/π)(R/r)² ≤ 2.5686·10⁻⁴ < 2.58·10⁻⁴;
- γ₂ = 1.37·10⁻³, since C₂γ₂(4/π²)(R/r)⁴ ≤ 0.025978 < 0.026 (the largest admissible value there is 1.3711·10⁻³).

Both evaluations are valid, because C_M(η) is non-decreasing, but they are not optimal.

As a check of the implementation, the paper's C₄ is reproduced: C₄(0.01) ≤ 357.5727 at s = 2.65, against 357.5728 in the paper.

## 4. R4 — [proved]: γ₂ = 1.5·10⁻³

**Theorem 4.1.** Let K be origin-symmetric with K^D = λK for some D ∈ (7/18, ½) and λ > 0. Suppose
‖h_{AK} − 1‖_{C²} < γ₂(½ − D)² for some A ∈ GL(2), with γ₂ = 1.5·10⁻³. Then K is an ellipse centred at 0. The theorem holds a
fortiori with the claimed 1.37·10⁻³; the method gives up to about 1.54·10⁻³.

*Proof.*
1. Let L = AK and η = ‖h_L − 1‖_{C²}. Then η < γ₂/81 < 1.9·10⁻⁵.
2. Lemma normalise with M = 2 gives K′ = te^YL with (N) and d₂ ≤ C₂(1.9·10⁻⁵)η ≤ 41.384η (with s = 1.79).
3. Put δ = 41.384·1.9·10⁻⁵ < 7.9·10⁻⁴, so d₀ ≤ δ. Prop limit(b) gives λ < (π/9)((1+δ)/(1−δ))² < 0.35017 < 2/5, and also
   (½ − D)² ≤ (4/π²)((1+δ)/(1−δ))⁴λ².
4. So (SA) holds (d₂ < 7.9·10⁻⁴ ≤ η₀), and
   d₂ ≤ C₂η < C₂γ₂(½ − D)² ≤ C₂γ₂(4/π²)((1+δ)/(1−δ))⁴λ² ≤ 0.025317λ² < c₀′λ².
5. Prop Cprime needs only (SA) and (N), and gives K′ = B. ∎

With the claimed γ₂ = 1.37·10⁻³ the same chain gives 0.023107λ².

## 5. The four points to be careful with

- **λ versus D.** Prop limit(b) gives (r/R)²λ/π ≤ ½ − D ≤ (2/π)(R/r)²λ.
  - The direction used is λ ≥ (π/2)(r/R)²(½ − D). It is sharp at the disc as λ → 0, since for B, ½ − D = 2λΦ_λ(B)/π ≤ 2λ/π.
  - So C³ smallness proportional to (½ − D) gives d₃ ≲ λ. Prop A′ then gives d₂ ≲ λd₃ ≲ λ², which is what Prop Cprime needs.
  - C² smallness proportional to (½ − D)² gives d₂ ≲ λ² directly.
  - The other direction, λ ≤ π(R/r)²(½ − D) < 0.35, gives λ ≤ λ₀.
- **GL(2) normalisation.** It costs C₃ ≤ 102.78 in C³ and C₂ ≤ 41.39 in C², at the η that occur (≤ 122.24 and ≤ 46.49 at
  η = 0.01). The near-disc factor enters as (R/r)² ≤ 1.0003 in R3 and as (R/r)⁴ ≤ 1.0064 in R4.
- **Remainder.** 𝓔 = 𝓔_λ, the exact remainder (§0 and Remark 2.7).
- **Sharpness of the order λ.** Proposition 2.6.

The neighbourhoods in R3 and R4 shrink as D → ½, because they are proportional to γ₃(½ − D) and γ₂(½ − D)². So R3 and R4 do not
answer Problem prob:m2, or its C³ analogue, which ask for a γ independent of D. They are consistent with Remark m3's heuristic
that for m = 3 the scheme falls short by exactly one factor 1/λ.

## 6. Numerical evidence (not used in any proof)

`code_blind_D/numeric_checks.py`, in double precision, writes `numeric_checks_output.txt`. On 16 random bodies with d₂ = 0.009,
λ ∈ {0.05, 0.2, 0.4} and modes up to k = 100:
- (2.1) agrees with (Elambda) and with (Φ_λ − Φ₀)/λ² to within 2·10⁻¹³.
- (2.2) agrees with spectral differentiation to a relative error below 3·10⁻⁸.
- The worst observed ratios are ‖λ²𝓔″‖/(λd₃) ≤ 0.281 and osc(𝓔 − Ψ₂)/(λd₃) ≤ 0.040.
- The pointwise bounds of Lemma 2.3(c) and (d), checked on (θ,u) grids, and the component bounds Σc_ja_j and Σe_ja_j hold with
  every ratio ≤ 0.936.
- §2.6 includes the linearisation check.

## 7. Code

- `code_blind_D/constants_interval.py` (mpmath.iv, 40 digits, outward rounding) writes `constants_interval_output.txt`. In order:
  - A: recomputes the standing constants;
  - B: C′_E3 and C′_E4, together with z_j, c_j, p_j and e_j;
  - C: the chain of Prop A′, Γ₃, and the chain with the claimed constants;
  - D: C₂, C₃ and C₄ from (normconst), using the Bell-polynomial recurrence;
  - E: every inequality of §§3–4, for both the constants obtained here and the claimed ones;
  - F: c₁ and c₂ of Proposition 2.6.
  Every check prints [OK]; the script also covers λ₀ = 1/2.
- `code_blind_D/numeric_checks.py` (evidence only) writes `numeric_checks_output.txt`.
- Run with `nice -n 10 python3 <script>`; each script takes under 15 s on one core.

## 8. Comparison with the written proof

Not done. By instruction `constructor_D.md` was not read; the comparison is left to the coordinator.
