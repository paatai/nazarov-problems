# Constructor H (eighth pass) — chemotaxis-bound (N178): the gap regime (Lemma T)

Curated by Paata Ivanisvili

Status: version 3 (2026-12-10), unaudited. All proofs written (§§1.3–5); numerics in §6 (evidence only); ledger and open items in §7.

## 0. Summary

All statements are under the standing hypotheses (S) of the paper (radial data, `ρ₂(·,0)=θη`, `χ_{B₁}≤η≤1`, `supp η⊂B₂`,
`ρ₁(·,0)=0` on `B_{L/2}`, `L≥8`, `γ=θχ`), and "the paper" is `paper/chemotaxis-bound/main.tex` (version 7).

1. **[proved] Lemma T as posed (Proposition 3.6).** If `γ ≥ 100`, `t ≥ 0` and `t+1 ≤ τ_C`, then
   `D(t+1) − D(t) ≥ 0.0396·(1 − e^{−εθ})·M(½,t)/(γ(1 + log 25γ))`. Hence `∫_t^{t+1}∫ρ₁ρ₂ dx ds ≥ κθγ^{−C}M(½,t)` with
   `(κ, C) = (0.0249, 3/2)` if `εθ ≤ 1`, and `(κ, C) = (0.0249·min{1,c}, 7/2)` under the hypothesis `χγ/ε ≥ c` of Theorem B.
   Neither (1.6) nor `t ≥ 1` is needed. The extra `γ²` in the second case comes from `∫_t^{t+1}∫ρ₁ρ₂ = (D(t+1) − D(t))/ε ≤ ‖ρ₁(t)‖₁/ε`:
   when `εθ = γ²/c` and `γ` is large, no bound of the form (T) with `C < 2` holds at a time when `‖ρ₁(t)‖₁ ≤ 2M(½,t)`. So (T) in
   the form posed must lose a factor of order `1/(εθ)`; the consumed-mass form above does not. This answers the second question of
   prob:twosided; item 4 answers the first.
2. **[proved] Lemma T′ (trapped reaction, window form; C = 1).** If `γ ≥ 100`, `t ≥ 0`, `w ≥ γ/4` and `t+w ≤ τ_C`, then
   `D(t+w) − D(t) ≥ (3/(2γ))·(1 − e^{−εθw})·M(½,t)`; in particular, if `εθw ≤ 1`,
   `∫_t^{t+w}∫ρ₁ρ₂ dx ds ≥ (0.94/γ)·θ·w·M(½,t)`. This is (T) with `κ ≈ 1`, `C = 1` and no logarithm, on windows of length `≥ γ/4`
   instead of unit windows; for the application it is better than (T). No relaxation estimate, no static bound and no Harnack
   inequality is used in items 1–2.
3. **[proved] Theorem H (gap-regime upper bound, unconditional).** Assume (S), `supp ρ₁(·,0) ⊂ {L/2≤|x|≤L}`, `γ ≥ 1000`. Let
   `C₅ := 14/c₃` (`c₃` of lem:trap) and `Λ_T := log min{εM₀L², M₀/θ} − log(C₅γ)`. If `Λ_T ≥ 1`, then
   `τ_C ≤ L²/Λ_T + γ/4 + ½`. Variant (Theorem H′, from item 1): with `C₇ := 510/c₃` and
   `Λ′ := log min{εM₀L², M₀/θ} − log(C₇γ(1 + log 25γ)) ≥ 1`, `τ_C ≤ L²/Λ′ + 3/2` (no additive `γ/4`).
4. **[proved] Theorem H2 (two-sided formula in all regimes).** Let `c > 0`. Under (S), `supp ρ₁(·,0) ⊂ {L/2≤|x|≤L}`,
   `χγ/ε ≥ c` and (1.6) with `B ≥ B₂(c)`, put `Q* := max{γ, log min{εM₀L², M₀/θ}}`. Then
   `L²/(1152·Q*) < τ_C ≤ 4L²/Q* + 2`.
   So `τ_C ≍ L²/max{γ, log min{εM₀L², M₀/θ}}` up to the additive constant, with no gap left: this answers
   prob:twosided (radial case) and settles the gap regime.
5. **[proved] Consequences.** (a) In the gap regime the formula `τ_C ≍ L²/max{γ, log(εM₀)}` fails: there `τ_C·max{γ,log(εM₀)}/L² → 0`.
   (b) The example of rem:gap(c) (`γ=χ=B`, `θ=1`, `ε=e^{−N}`, `M₀=B²e^N`, `L=e^{N/2}`) now holds unconditionally:
   `τ_C ≍ e^N/N`, so `τ_Cγ/L² → 0` and (1.7) is not sharp up to a logarithmic correction in `γ` there.
   (c) A new example, `γ=χ=B`, `θ=1`, `ε=e^{−N}`, `M₀=e^{KB+N}`, `L=e^{N/2}`: here `γ = log(εM₀)/K ≪ log(εM₀)` for large `K`, yet the
   chemotactic gain `τ_D/τ_C ≥ (KB+N)/(256KB)·(1 + o(1)) → ∞` as `N → ∞`. So, in the gap regime, `γ ≫ log(εM₀)` is not necessary for a
   significant (even unbounded) improvement, contrary to the source's belief as read in version 7 of the paper ("exactly when
   `γ ≫ log(εM₀)`"). The gain comes from trapping, not from faster arrival.
6. **[proved] Proposition S (static bound, C = 1).** For every radial `0≤ρ₂≤θη` with `∫(θη−ρ₂) ≤ πθ/2` and `γ ≥ 100`, the Gibbs
   measure `π_Φ ∝ e^Φ`, `Φ = χ(−Δ)^{−1}ρ₂`, satisfies `∫ρ₂ dπ_Φ ≥ 3.98·θ/γ`. (The static half of rem:gap(d), with a two-line proof.)
   It is sharp up to `O(log γ)`: the partially eaten core of rem:gap(d) has `∫ρ₂dπ_Φ ≤ 24θ log γ/γ`, and the linear flow in that
   static potential shows that the density `1.66θ/γ` of item 2 cannot be improved beyond `48θ log γ/γ` from the hypotheses its
   proof uses (Example 3.7).
7. **[proved] Corollary R (risky regime).** If `γ ≥ 1000` and `M₀/θ ≥ C₆γ` (`C₆ := 32π/(3c₃)`), then
   `τ_C ≤ 4L²/γ + ½ + max{γ/4, 27γ/(c₃εM₀)}`, while always `τ_C ≥ π/(2εM₀)`: for radial data the "excessive concentration" of
   KNRY §9 costs at most a factor `γ` in the reaction phase.

**Mechanism.** For one particle of the linear flow driven by the *actual* potential `Φ(·,u)`, started in `B_{1/2}`, two Itô identities
hold: the virial identity for `|X|²` forces the time average of `χA(|X_u|,u)` (enclosed mass) to be `≈ 2`; the potential identity for
`Φ̃ := Φ − Φ(0,·) ≤ 0`, whose time derivative is `≥ 0` because `ρ₂` only decreases, gives `χE∫ρ₂ ≥ E∫|∇Φ|² − γ/16`; and Cauchy–Schwarz
with `|∇Φ| = χA/|x|` and the second-moment bound `E|X_u|² ≤ 2.01` (bathtub bound plus comparison with the flat-top flow) gives
`E∫|∇Φ|² ≥ (2w−1)²/(2.01w)`. So the trapped particle sees `ρ₂` at average density `≥ 1.5θ/γ`. The boundary term `γ/16` is the
only obstacle to unit windows; it is `O(1)` once the particle is in the top level set `{Φ̃ ≥ −0.04} ⊃ B_{0.4γ^{−1/2}}`, which, by
comparison with planar Brownian motion and an occupation-time bound, it reaches within time `⅓` with probability
`≥ 0.984/(1 + log 25γ)`. This gives item 1.

**What remains** (§7): whether the factor `1/log γ` in the unit-window form is needed; the regime `L² ≲ Q*`, where only `τ_C = O(1)`
is known; non-radial data; the exact power of `γ` in the risky regime. Proposition T0 and Lemma B1, which were single-pass before,
are re-derived in §1.3.

---

## 1. Setting and cited results

### 1.1 Notation

(S) is as in the paper (§1.4 there): `ρ₂(·,0) = θη`, `η ∈ C₀^∞` radial, `χ_{B₁} ≤ η ≤ 1`, `supp η ⊂ B₂`, `ω = ‖η‖₁/π ∈ [1,4]`;
`0 ≤ ρ₁(·,0) ∈ L¹∩H²` radial, `‖ρ₁(·,0)‖₁ = M₀`, `ρ₁(·,0) = 0` on `B_{L/2}`, `L ≥ 8`; `γ = θχ > 0`, `ε > 0`.
For radial functions we write `f(r)` for the value at `|x| = r`. Put

* `A(r,u) := ∫_0^r ρ₂(v,u) v dv = (2π)^{−1}∫_{B_r}ρ₂(·,u)` (enclosed mass), so `0 ≤ A(r,u) ≤ min{θr²/2, θω/2}`;
* `Φ̃(x,u) := −χ∫_0^{|x|} A(v,u) v^{−1} dv` and `b(x,u) := −χA(|x|,u)·x/|x|²` (`b(0,u) := 0`);
* `M(r,t) := ∫_{B_r}ρ₁(x,t)dx`, `D(t) := ε∫_0^t∫ρ₁ρ₂ = ‖ρ₂(0)‖₁ − ‖ρ₂(t)‖₁ = ‖ρ₁(0)‖₁ − ‖ρ₁(t)‖₁`, and `τ_C` as in the paper;
* `H` the flat-top potential of the paper ((4.11), eq:Hprime), `r₁ = 2^{−1/2}`, `A_H(r) := (θ/2)(min{r²,1} − ½)⁺`, so that
  `rH′(r) = −χA_H(r)` for all `r > 0` (check on `[0,r₁)`, `[r₁,1]`, `[1,∞)` from eq:Hprime);
* `X^{H,y}` the solution of `dX = ∇H(X)dt + √2 dW`, `X₀ = y` (paper eq:SDE).

### 1.2 Facts used (all verified in earlier passes unless marked)

* **(S1)–(S5)** of the paper, §"The half-time" (from KNRY §3; verified, passes 1 and 7): `ρᵢ ≥ 0`, `ρᵢ ∈ C([0,∞); L¹∩H²)`, the system holds
  in distributions; `0 ≤ ρ₂(·,t) ≤ ρ₂(·,0)`; `sup_t ‖∇Φ‖_∞ < ∞`; uniqueness, hence radial symmetry; `ρ₂(x,t) = θη(x)exp(−ε∫_0^tρ₁(x,s)ds)`;
  `D` is continuous, nondecreasing, `D < πθ/2` on `[0,τ_C)`, `D(τ_C) = πθ/2` if `τ_C < ∞`.
* **(S6)** (paper, proof of prop:pass, "Regularity"; verified pass 7): `∂_tρ₁ = Δρ₁ − ∇·(ρ₁∇Φ) − ερ₁ρ₂ ∈ L^∞_loc([0,∞); L²)`, as the
  distributional derivative of the `L²`-valued map `t ↦ ρ₁(t)`; hence this map is locally Lipschitz into `L²` and the identity holds
  for a.e. `t` in `L²`.
* **(F1)** eq:radialdrift (KNRY (4.2)): `x·∇Φ(x,u) = −χA(|x|,u)`; since `Φ(·,u)` is radial, `∇Φ = b`.
* **(F2) Bathtub bound** (first lines of the proof of lem:masscomp; verified pass 7). For finite `u ≤ τ_C` and all `r ≥ 0`:
  `A(r,u) ≥ A_H(r)`. *Proof (repeated):* `θη − ρ₂(·,u) ≥ 0` has integral `D(u) ≤ πθ/2`, and `η ≥ χ_{B₁}`, so
  `∫_{B_r}ρ₂(·,u) ≥ θπ min{r²,1} − πθ/2`; also `∫_{B_r}ρ₂ ≥ 0`. Divide by `2π`.
* **(F3)** lem:rep (a), (b), (e), (f) for `X^{H,y}` (verified): strong Markov, the identification of `P_t`, rotation invariance, and for
  `y ≠ 0` the radial equation `d(R²) = (4 + 2RH′(R))dt + 2√2 R dβ` with a standard Brownian motion `β`.
* **(F4) Invariance** (Step 2 of the proof of lem:trap; verified): for `γ > 8`, `v ≥ 0` and Borel `E`:
  `∫e^{H(x)} P(X^{H,x}_v ∈ E) dx = ∫_E e^H dx`.
* **(F5)** Bounds for `H` (proof of lem:trap): `e^{H(r)−H(0)} = 1` on `[0,r₁]`, `≤ e^{−3γ(r−r₁)²/8}` on `[r₁,1]`, `= (2/e)^{γ/8} r^{−γ/4}`
  for `r ≥ 1`.
* **(F6) lem:trap (Lemma B2)** (verified pass 7): absolute `c₃ > 0` with `P(|X^{H,z}_u| < ½) ≥ c₃` for `γ ≥ 1000`, `|z| = 1`, `u ≥ ½`.
* **(F7) lem:early (Lemma B1)** (marked single-pass): for `γ ≥ 8`, `|y| > 1`, `s > 0`: `P(τ₁^y ≤ s) ≥ e^{−|y|²/(4s)}`, and `≥ 1/8` if
  `s ≥ 4|y|²/γ`; `τ₁^y` is the hitting time of `B̄₁` by `X^{H,y}`. See §1.3.
* **(F8) prop:T0 (Proposition T0)** (marked single-pass): under (S), `supp ρ₁(·,0) ⊂ {L/2≤|x|≤L}`, `γ ≥ 1000`, for finite
  `t ∈ (½, τ_C]`: `M(½,t) ≥ c₃M₀ e^{−L²/(4(t−½))} − 2πθ`. See §1.3.
* **(F9) thm:O (Theorem A)** (verified): under (S), `τ_C > L²/(16(ω+4)Λ_A)`,
  `Λ_A = max{1, γ, 8 min{log⁺(εM₀L²), log⁺(2M₀/θ)}}`.
* **(F10) thm:P (Theorem B)** (verified): if moreover `supp ρ₁(·,0) ⊂ {L/2≤|x|≤L}` and `χγ/ε ≥ c`, there are an absolute `γ₀ ≥ 1000` and
  `C₀(c)` such that, if `γ ≥ γ₀` and `a_B := log(M₀/(C₀(γ/ε+θ))) ≥ 0`, then `τ_C ≤ min{4L²/γ, L²/(4a_B)} + 2`.
  As in the proof of cor:Q, `χγ/ε ≥ c` gives `θ ≤ γ²/(cε)`, hence `a_B ≥ log(εM₀) − 2log γ − C₁`, `C₁ := log(C₀(1+1/c))`.
* **(F11) cor:Q(a)** (verified): under its hypotheses (including (1.6) with `B ≥ B₁(c)`), `τ_C ≤ 4L²/max{γ, log(εM₀)} + 2`.

Classical results cited: [RY] Revuz–Yor, *Continuous martingales and Brownian motion*, 3rd ed.: Ch. IV (Itô's formula, Lévy's
characterization), Ch. IX: Thm 1.7 (Yamada–Watanabe: pathwise uniqueness and weak existence give strong solutions and uniqueness in
law), Thm 2.1 (Lipschitz coefficients), Thm 3.5(ii) (pathwise uniqueness for `|σ(x)−σ(y)|² ≤ ρ(|x−y|)`, `∫_{0+}dr/ρ = ∞`, Lipschitz
drift), Thm 3.7 (comparison theorem for one-dimensional equations with the same such `σ`, bounded Borel drifts `b¹ ≥ b²`, one of
them Lipschitz). [Fr] A. Friedman, *Partial differential equations of parabolic type* (1964), Ch. 1: for `∂_s v = Δv + β·∇v − κv`
in `ℝⁿ×[0,S]` with `β, κ` bounded and uniformly Hölder continuous in `(x,s)`, the fundamental solution `Γ` exists, satisfies
`|D_x^mΓ(x,s;ξ,σ)| ≤ C(s−σ)^{−(n+m)/2}exp(−λ|x−ξ|²/(s−σ))` for `m = 0,1,2` (and the same for `∂_sΓ`), and
`v(x,s) = ∫Γ(x,s;ξ,0)f(ξ)dξ` is the classical solution of the Cauchy problem with bounded continuous data `f`, continuous on
`ℝⁿ×[0,S]`.

### 1.3 Proposition T0 and Lemma B1, re-derived [proved, from verified ingredients]

Both are short; we re-derive them because they were single-pass.

*Lemma B1, first bound.* For `R = |X^{H,y}| ≥ 1`, (F3) and `2RH′(R) = −γ/2` give `d(R²/2) = (2 − γ/4)dt + 2(R²/2)^{1/2}dβ`, so up to `τ₁^y`
the process `R²/2` coincides (pathwise uniqueness, [RY IX.3.5]) with the squared Bessel process `Y` of dimension `2 − 2μ`, `μ = γ/8 ≥ 1`,
started at `|y|²/2` and driven by `β`; `τ₁^y` is its hitting time of `½`, which is at most its hitting time `T₀` of `0`. By [GJY],
`T₀ =ᵈ |y|²/(4G_μ)` with `G_μ` Gamma(`μ`,1) (this identification is the one of the paper's §"besq", verified in earlier passes). Since
`G_μ =ᵈ G₁ + G′` with `G′ ≥ 0` independent of the standard exponential `G₁`, `P(τ₁^y ≤ s) ≥ P(G_μ ≥ |y|²/(4s)) ≥ e^{−|y|²/(4s)}`.
The second bound: Paley–Zygmund, as in the paper.

*Proposition T0.* Let `t ∈ (½, τ_C]` be finite, `s := t − ½`. By lem:masscomp (verified) and lem:rep(b),
`M(½,t) ≥ ∫ρ₁(y,0)P(|X^{H,y}_t| < ½)dy − D(t)` and `D(t) ≤ πθ/2 ≤ 2πθ`. For `y ∈ supp ρ₁(·,0)`, `|y| > 1`, `|X^{H,y}_{τ₁}| = 1`; by the strong
Markov property at `τ₁^y` (lem:rep(a)) and (F6), `P(|X^{H,y}_t| < ½) ≥ E[1{τ₁^y ≤ s} φ(t − τ₁^y)] ≥ c₃P(τ₁^y ≤ s) ≥ c₃e^{−L²/(4s)}`
for `|y| ≤ L`. Integrate against `ρ₁(y,0)`. ∎

---

## 2. The linear flow in the actual potential

### Lemma 2.1 (coefficients) [proved]

Assume (S) and fix `T′ > 0`. Then:

(i) `|b(x,u)| ≤ min{γ|x|/2, γω/(2|x|)} ≤ γ`, and `b(·,u)` is globally Lipschitz with constant `3γ/2`, uniformly in `u`.

(ii) `b` and `k := ερ₂` are bounded on `ℝ²×[0,T′]`; `b` is Lipschitz in `u`, `|∂_u b| ≤ γεK₁` with `K₁ := sup_{u≤T′}‖ρ₁(u)‖_∞ < ∞`;
`k` is Lipschitz in `u` (`|∂_u k| ≤ ε²θK₁`) and uniformly `α`-Hölder in `x` for every `α ∈ (0,1)`.

(iii) `Φ̃ ∈ C^{1,2}(ℝ²×[0,∞))`, `∇Φ̃ = b = ∇Φ`, `ΔΦ̃ = −χρ₂`, `−γ|x|²/4 ≤ Φ̃ ≤ 0`, and
`∂_uΦ̃(x,u) = χε∫_0^{|x|} v^{−1}∫_0^v ρ₁(s,u)ρ₂(s,u) s ds dv ≥ 0`.

*Proof.* By (S1) and `H²(ℝ²) ⊂ C_b(ℝ²) ∩ C^{0,α}(ℝ²)` (`α < 1`), `ρ₁` is bounded and jointly continuous on `ℝ²×[0,T′]`, with
`sup_{u≤T′}[ρ₁(u)]_{C^{0,α}} < ∞`; by (S5) so is `ρ₂ = θη e^{−εI}`, `I(x,u) := ∫_0^uρ₁(x,v)dv`, and `∂_uρ₂ = −ερ₁ρ₂` pointwise.
Hence `A` is `C¹` in `r` with `∂_rA = ρ₂ r`, jointly continuous, and `∂_uA(r,u) = −ε∫_0^rρ₁ρ₂ v dv` (differentiation under the integral,
continuous bounded integrand), with `|∂_uA| ≤ εθK₁ min{r²/2, 2}` because `ρ₂ ≤ θ1_{B₂}`.

(i) `0 ≤ A ≤ min{θr²/2, θω/2}` gives the bound on `|b| = χA/r`; the minimum is at most `γ√ω/2 ≤ γ`. For `x ≠ 0`, `Db(x,u)` is the Hessian of
`Φ̃(·,u)`, with eigenvalues `φ″(r) = −χρ₂ + χA/r²` (radial) and `φ′(r)/r = −χA/r²` (tangential), where `φ(r) := Φ̃(r,u)`; both lie in
`[−3γ/2, γ/2]` because `0 ≤ χρ₂ ≤ γ` and `0 ≤ χA/r² ≤ γ/2`. As `b(·,u)` is continuous on `ℝ²` (`|b| ≤ γ|x|/2`) and `C¹` off `0` with
`|Db| ≤ 3γ/2`, it is `3γ/2`-Lipschitz (segments through `0` are limits of segments avoiding `0`).

(ii) `|k| ≤ εθ`. `∂_u b = −χ ∂_uA(r,u) x/r²`, so `|∂_u b| ≤ χεθK₁ min{r/2, 2/r} ≤ γεK₁`. `|∂_uk| = ε²ρ₁ρ₂ ≤ ε²θK₁`. For the Hölder bound,
`|k(x,u) − k(y,u)| ≤ εθ(|η(x)−η(y)| + ε|I(x,u)−I(y,u)|) ≤ εθ(‖∇η‖_∞|x−y| + εT′ sup_{v≤T′}[ρ₁(v)]_{C^{0,α}}|x−y|^α)`, and `|k| ≤ εθ`
handles `|x−y| ≥ 1`.

(iii) `φ′ = −χA/r → 0` and `φ″, φ′/r → −χρ₂(0,u)/2` as `r → 0`, uniformly for `u ≤ T′`; so `Φ̃(·,u) ∈ C²(ℝ²)` with `D²Φ̃(0,u) = −(χρ₂(0,u)/2)I`,
and `D²Φ̃` is jointly continuous. `ΔΦ̃ = φ″ + φ′/r = −χρ₂`. `∇Φ̃ = φ′(r)x/r = b`, and `b = ∇Φ` by (F1) since `∇Φ(·,u)` is radial. `Φ̃ ≤ 0` as
`A ≥ 0`; `Φ̃ ≥ −χ∫_0^{|x|}θv/2 dv = −γ|x|²/4`. Finally `∂_uΦ̃ = −χ∫_0^{|x|}∂_uA(v,u)v^{−1}dv` (differentiation under the integral; the
integrand is bounded by `χεθK₁v/2`), which is the stated nonnegative, jointly continuous function. ∎

By (i)–(ii), for every `(x,t)` the equation `dX_u = b(X_u,u)du + √2dW_u` (`u ≥ t`), `X_t = x`, has a pathwise unique strong solution
`X^{x,t}` ([RY IX.2.1]: Borel drift, Lipschitz in `x` uniformly in `u`, bounded); `x ↦ X^{x,t}` is continuous in probability.

### Lemma 2.2 (Feynman–Kac representation) [proved]

Assume (S) and `0 ≤ t < T < ∞`. For every bounded Borel `f ≥ 0`,

    ∫ρ₁(y,T) f(y) dy = ∫ρ₁(x,t) E[ f(X^{x,t}_T) exp(−ε∫_t^T ρ₂(X^{x,t}_u,u) du) ] dx.          (2.1)

In particular, with `J^x := ∫_t^T ρ₂(X^{x,t}_u,u)du`,

    D(T) − D(t) = ∫ρ₁(x,t) E[1 − e^{−εJ^x}] dx.                                                  (2.2)

*Proof.* Let `f ∈ C_c^∞`, `f ≥ 0`. Put `ŝ := T − u` and consider `∂_ŝψ̂ = Δψ̂ + b̂·∇ψ̂ − k̂ψ̂` on `ℝ²×[0,T−t]`, `ψ̂(·,0) = f`, with
`b̂(x,ŝ) := b(x,T−ŝ)`, `k̂(x,ŝ) := k(x,T−ŝ)`. By Lemma 2.1(i)–(ii) the coefficients are bounded and uniformly Hölder in `(x,ŝ)`, so [Fr, Ch. 1]
gives the classical solution `ψ̂ = ∫Γ(·,ŝ;ξ,0)f(ξ)dξ`, continuous and bounded on `ℝ²×[0,T−t]`. Put `ψ(x,u) := ψ̂(x,T−u)`; then
`∂_uψ + Δψ + b·∇ψ − kψ = 0` on `ℝ²×[t,T)`, `ψ(·,T) = f`. Because `f` has compact support, the Gaussian bounds for `Γ, ∇Γ, D²Γ, ∂Γ` give,
for each `δ ∈ (0,T−t)`, constants with `|ψ| + |∇ψ| + |D²ψ| + |∂_uψ| ≤ C_δ e^{−c_δ|x|²}` on `ℝ²×[t,T−δ]`.

*Feynman–Kac.* Fix `(y,s) ∈ ℝ²×[t,T)`, let `X = X^{y,s}` and `E_u := exp(−∫_s^u k(X_v,v)dv)`. Itô's formula on `[s,T−δ]` and the equation for
`ψ` give `d(ψ(X_u,u)E_u) = √2E_u∇ψ(X_u,u)·dW_u`, a martingale (bounded integrand). So `ψ(y,s) = E[ψ(X_{T−δ},T−δ)E_{T−δ}]`; letting `δ → 0`
(bounded convergence; `ψ` is continuous and bounded up to `u = T`), `ψ(y,s) = E[f(X^{y,s}_T)exp(−∫_s^Tk(X^{y,s}_v,v)dv)]`. In particular
`0 ≤ ψ ≤ ‖f‖_∞` and `ψ(y,T−δ) → f(y)` as `δ → 0`.

*Duality.* Let `g(u) := ∫ρ₁(y,u)ψ(y,u)dy` on `[t,T−δ]`. By (S6), `u ↦ ρ₁(u) ∈ L²` is Lipschitz with derivative
`Δρ₁ − ∇·(ρ₁b) − kρ₁` a.e.; and `u ↦ ψ(·,u) ∈ L²` is `C¹` with derivative `∂_uψ` (dominated convergence with the Gaussian bounds). So `g` is
absolutely continuous and, for a.e. `u`,
`g′(u) = ∫(Δρ₁ − ∇·(ρ₁b) − kρ₁)ψ + ∫ρ₁(−Δψ − b·∇ψ + kψ) = 0`,
by `∫Δρ₁ψ = ∫ρ₁Δψ` (`ρ₁(u), ψ(u) ∈ H²`) and `∫∇·(ρ₁b)ψ = −∫ρ₁b·∇ψ` (`ρ₁b ∈ H¹` since `b ∈ W^{1,∞}`; `ψ ∈ H¹`). Hence
`g(t) = g(T−δ)`. As `δ → 0`, `|g(T−δ) − ∫ρ₁(T)f| ≤ ‖f‖_∞‖ρ₁(T−δ) − ρ₁(T)‖₁ + ∫ρ₁(T)|ψ(·,T−δ) − f| → 0` by (S1) and bounded convergence.
So `∫ρ₁(T)f = g(t) = ∫ρ₁(x,t)ψ(x,t)dx`, which is (2.1) for `f`.

*Extension.* Both sides of (2.1) are finite measures in `f` (the right side is measurable in `x` by continuity in probability of
`x ↦ X^{x,t}` and a monotone class argument), and they agree on `C_c^∞`; hence on bounded Borel `f`. With `f ≡ 1`,
`‖ρ₁(T)‖₁ = ∫ρ₁(x,t)E[e^{−εJ^x}]dx`, and (2.2) follows from `D(T) − D(t) = ‖ρ₁(t)‖₁ − ‖ρ₁(T)‖₁` (S5). ∎

*Remark.* (2.1) is the probabilistic form of "each particle of `ρ₁` moves by the diffusion with drift `∇Φ` and is killed at rate
`ερ₂`". The killing term in (2.2) is what turns time spent in `ρ₂` into consumed mass.

---

## 3. Trapped reaction

### Lemma 3.1 (second moment up to τ_C) [proved]

Assume (S) and `γ ≥ 100`. Let `0 ≤ t < T < ∞` with `T ≤ τ_C`, `|x| ≤ ½`, and `X = X^{x,t}`. Then `E|X_u|² ≤ K₂ := 2.01` for all `u ∈ [t,T]`.

*Proof.* (a) *Radial equation.* Let `e(y) := y/|y|` (`y ≠ 0`), `e(0) := e₁`, and `β_u := ∫_t^u e(X_v)·dW_v`. Then `β` is a continuous local
martingale with `⟨β⟩_u = u − t`, a standard Brownian motion (Lévy), and `X·dW = |X|dβ`. By Itô's formula and `x·b(x,u) = −χA(|x|,u)`,
`Y := |X|²` solves

    dY_u = b₁(u,Y_u)du + σ(Y_u)dβ_u,   b₁(u,y) := 4 − 2χA(√y,u) (y ≥ 0),  b₁(u,y) := 4 (y < 0),  σ(y) := 2√2·√(y⁺).

(b) *Comparison equation.* Let `b₂(y) := 4 − γ(min{y,1} − ½)⁺` (`y ∈ ℝ`): bounded, `γ`-Lipschitz; and `|σ(y) − σ(y′)|² ≤ 8|y−y′|`. For
`z₀ ≥ 0` the equation `dZ = b₂(Z)du + σ(Z)dβ`, `Z_t = z₀`, has pathwise uniqueness [RY IX.3.5] (the Yamada–Watanabe condition:
`|σ(y)−σ(y′)|² ≤ 8|y−y′|`, Lipschitz drift) and a weak solution: for `|x′|² = z₀`,
`|X^{H,x′}|²` is one, by the computation of (a) for the flow of `H` (using `2rH′(r) = −2χA_H(r) = −γ(min{r²,1} − ½)⁺`; for `x′ ≠ 0` this
is (F3)). By [RY IX.1.7] there is a strong solution `Z^{(z₀)}` driven by our `β`, and `(Z^{(z₀)}_{t+v})_{v≥0}` has the law of
`(|X^{H,x′}_v|²)_{v≥0}`.

(c) *Y ≤ Z.* For `u ≤ T ≤ τ_C` and `y ≥ 0`, (F2) gives `2χA(√y,u) ≥ 2χA_H(√y) = γ(min{y,1} − ½)⁺`, so `b₁ ≤ b₂` everywhere (for `y < 0`
both are `4`). Both drifts are bounded Borel and `b₂` is Lipschitz, so the comparison theorem [RY IX.3.7] gives `Y_u ≤ Z^{(|x|²)}_u` for
`u ∈ [t,T]` a.s. (Directly: by [RY IX.3.3] the local time of `Y − Z` at `0` vanishes because `d⟨Y−Z⟩ ≤ 8|Y−Z|du`; Tanaka's formula gives
`E(Y_u − Z_u)⁺ = E∫_t^u 1{Y>Z}(b₁(v,Y) − b₂(Z))dv ≤ γ∫_t^u E(Y_v − Z_v)⁺dv`, using `b₁(v,Y) − b₂(Z) ≤ b₂(Y) − b₂(Z)`; Gronwall.) The same
theorem gives the monotone coupling `Z^{(z₀)} ≤ Z^{(z₀′)}` for `z₀ ≤ z₀′`.

(d) *Averaging over the invariant measure.* Let `u ∈ [t,T]`, `v := u − t`. For every `x′` with `|x′| ≥ ½ ≥ |x|`,
`E Y_u ≤ E Z^{(|x|²)}_u ≤ E Z^{(|x′|²)}_u = E|X^{H,x′}_v|²`. Multiply by `e^{H(x′)}`, integrate over `{|x′| ≥ ½}`, and use (F4) in the form
`∫e^{H(x′)}E f(X^{H,x′}_v)dx′ = ∫f e^H` for Borel `f ≥ 0` (simple functions and monotone convergence):

    E Y_u · ∫_{|y|≥½} e^H ≤ ∫ E|X^{H,x′}_v|² e^{H(x′)} dx′ = ∫|y|² e^{H(y)} dy,   i.e.   E Y_u ≤ E_{π_H}|y|² / π_H(|y| ≥ ½),

with `π_H := e^H dy/∫e^H`.

(e) *Numbers.* By (F5), `∫e^{H−H(0)} ≥ πr₁² = π/2`; hence `π_H(B_{1/2}) = (π/4)/∫e^{H−H(0)} ≤ ½`, and
`E_{π_H}[|y|²; |y| ≥ 1] ≤ (2/π)·2π(2/e)^{γ/8}∫_1^∞ r^{3−γ/4}dr = 4(2/e)^{γ/8}/(γ/4 − 4) ≤ 0.0042` for `γ ≥ 100`, while
`E_{π_H}[|y|²; |y| < 1] ≤ 1`. So `E Y_u ≤ 1.0042/0.5 ≤ 2.01`. ∎

### Lemma 3.2 (virial and potential identities) [proved]

Assume (S). Let `0 ≤ t < T < ∞`, `x ∈ ℝ²`, `X = X^{x,t}`, `R := |X|`, `J := ∫_t^T ρ₂(X_u,u)du`. Then

    (a)  E∫_t^T χA(R_u,u)du = 2(T−t) − (E R_T² − |x|²)/2;
    (b)  χ E J = E∫_t^T |b(X_u,u)|²du + E∫_t^T ∂_uΦ̃(X_u,u)du + Φ̃(x,t) − E Φ̃(X_T,T)  ≥  E∫_t^T |b(X_u,u)|²du − γ|x|²/4;
    (c)  (E∫_t^T χA(R_u,u)du)² ≤ E∫_t^T R_u²du · E∫_t^T |b(X_u,u)|²du.

*Proof.* (a) Itô: `d|X|² = (4 + 2X·b)du + 2√2X·dW` with `X·b = −χA(R,u)`; the stochastic integral is a martingale since
`|X_u| ≤ |x| + γ(u−t) + √2|W_u − W_t|`. (b) By Lemma 2.1(iii), `Φ̃ ∈ C^{1,2}`, `∇Φ̃ = b`, `ΔΦ̃ = −χρ₂`; Itô gives
`dΦ̃(X_u,u) = (∂_uΦ̃ + |b|² − χρ₂)(X_u,u)du + √2 b·dW`, a martingale part with bounded integrand (`|b| ≤ γ`). Take expectations. The
inequality uses `∂_uΦ̃ ≥ 0`, `Φ̃ ≤ 0` and `Φ̃(x,t) ≥ −γ|x|²/4` (Lemma 2.1(iii)). (c) `χA(R_u,u) = R_u|b(X_u,u)|` (both sides vanish if
`X_u = 0`), and Cauchy–Schwarz in `L²(Ω×[t,T])`. ∎

The identity (b) is where the time dependence enters, and it enters with the favourable sign: `ρ₂` only decreases, so the well
`Φ̃(·,u)` only becomes shallower, and a particle sitting in it gains potential energy (`∂_uΦ̃ ≥ 0`) instead of losing it.

### Proposition 3.3 (Lemma T′: trapped reaction, window form) [proved]

Assume (S) and `γ ≥ 100`. Let `t ≥ 0`, `w ≥ γ/4`, and `T := t + w ≤ τ_C` (finite). For `|x| ≤ ½`, with `J^x := ∫_t^T ρ₂(X^{x,t}_u,u)du`:

    (a)  E J^x ≥ 1.66·θw/γ ≥ (3/2)·θw/γ;
    (b)  E[1 − e^{−εJ^x}] ≥ (3/(2γ))·(1 − e^{−εθw});
    (c)  D(t+w) − D(t) ≥ (3/(2γ))·(1 − e^{−εθw})·M(½,t);  if εθw ≤ 1, then ∫_t^{t+w}∫ρ₁ρ₂ dx ds ≥ (0.94/γ)·θ·w·M(½,t).

*Proof.* (a) Let `α := E∫_t^TχA(R_u,u)du`. Lemma 3.2(a) and Lemma 3.1 give `α ≥ 2w − K₂/2 ≥ 2w − 1.005 > 0`, and Lemma 3.1 with Fubini
gives `E∫_t^TR_u²du ≤ K₂w`. By Lemma 3.2(c), `E∫|b|² ≥ α²/(K₂w) ≥ (2w − 1.005)²/(2.01w)`. As `w ≥ γ/4 ≥ 25`,
`(2w − 1.005)² ≥ 4w² − 4.02w ≥ (4 − 4.02/25)w² = 3.8392w²`, so `E∫|b|² ≥ 1.910w`. Lemma 3.2(b) with `|x|² ≤ ¼` and `γ/16 ≤ w/4` gives
`χEJ ≥ 1.910w − 0.25w ≥ 1.66w`. Divide by `χ = γ/θ`.

(b) `0 ≤ J ≤ θw` because `ρ₂ ≤ θ`, and `j ↦ 1 − e^{−εj}` is concave with value `0` at `0`; so `1 − e^{−εJ} ≥ (J/(θw))(1 − e^{−εθw})`. Take
expectations and use (a).

(c) In (2.2) the integrand is nonnegative; restrict to `B_{1/2}` and use (b). For the second claim, `D(t+w) − D(t) = ε∫_t^{t+w}∫ρ₁ρ₂` and
`1 − e^{−εθw} ≥ (1 − e^{−1})εθw` for `εθw ≤ 1`; `(3/2)(1 − e^{−1}) ≥ 0.948`. ∎

So Lemma T holds with `C = 1` (and `κ = 0.94`) on windows of length `w ≥ γ/4`: on such a window, the mass in `B_{1/2}` at its start
meets `ρ₂` at average density at least `θ/γ`, uniformly over all histories of the potential allowed by the system up to `τ_C`.

### Remark 3.4 (unit windows; what the proof uses) [proved]

(a) *Unit windows near the top of the well.* With `w = 1` the proof of (a) gives `χEJ^x ≥ (2 − 1.005)²/2.01 + Φ̃(x,t) ≥ 0.49 + Φ̃(x,t)`.
So for `x ∈ U(t) := {y ∈ B_{1/2} : Φ̃(y,t) ≥ −¼}`, which contains `B_{γ^{−1/2}}` (as `Φ̃ ≥ −γ|y|²/4`), `E J^x ≥ 0.24θ/γ`, and as in (c),
for `t + 1 ≤ τ_C` and `εθ ≤ 1`: `∫_t^{t+1}∫ρ₁ρ₂ ≥ 0.15·θγ^{−1}·∫_{U(t)}ρ₁(x,t)dx`. This is (T) with `C = 1` for the part of the trapped
mass in the top level set of the current potential. For `x` lower on the slope the boundary term `Φ̃(x,t)` (as low as `−γ/16`) can
exceed what one unit of time pays for; Lemma 3.5 and Proposition 3.6 handle such `x` at the cost of a factor `1/log γ`, and
Proposition 3.3 avoids the cost by taking windows of length of order `γ`.

(b) The proof of Proposition 3.3 uses, about the potential, only: radial symmetry, `0 ≤ ρ₂ ≤ θ1_{B₂}`, `∂_uρ₂ ≤ 0`, the bathtub bound
(F2) on `[t,T]`, and the regularity of Lemma 2.1. It uses nothing about `ρ₁` except through (2.2).

### Lemma 3.5 (reaching the top of the well) [proved]

Assume (S) and `γ ≥ 16`; let `δ := 0.2γ^{−1/2}`, `t ≥ 0`, `|x| ≤ ½`, `X = X^{x,t}`, and
`σ := inf{u ≥ t : |X_u| ≤ ½ and Φ̃(X_u,u) ≥ −0.04}` (a stopping time: the hitting time of a closed set by the continuous process
`(X_u,u)`). Then `P(σ ≤ t + ⅓) ≥ 0.984/(1 + log(25γ))`.

*Proof.* On `B̄_{2δ}` we have `Φ̃(·,u) ≥ −γ(2δ)²/4 = −0.04` (Lemma 2.1(iii)) and `2δ ≤ 0.1 ≤ ½`, so `σ` is at most the hitting time of
`B̄_{2δ}` by `X`, and it suffices to bound the latter from below; if `|x| ≤ 2δ` it is `t`. Let `|x| > 2δ`.

*Comparison with planar Brownian motion.* Let `R := |X|` and `β` as in Lemma 3.1. While `R > 0`, Itô's formula gives
`dR = R^{−1}(1 − χA(R,u))du + √2dβ`. Let `R̄` be the solution of `dR̄ = max{R̄,δ}^{−1}du + √2dβ`, `R̄_t = |x|` (Lipschitz drift), and let
`S` be the first time `u ≥ t` at which `R` or `R̄` equals `δ`. On `[t,S]` the difference `R − R̄` has no martingale part and is
absolutely continuous with derivative `R^{−1}(1 − χA(R,u)) − R̄^{−1} ≤ R^{−1} − R̄^{−1}`, which is `< 0` wherever `R > R̄`; as
`R_t = R̄_t`, we get `R ≤ R̄` on `[t,S]`. Hence `R` reaches `[0,2δ]` no later than `R̄` does: if `R̄` reaches `2δ` first at `T̄`, then
either `S ≥ T̄` and `R_{T̄} ≤ R̄_{T̄} = 2δ`, or `S < T̄`, and then `R_S = δ` because `R̄ > 2δ` on `[t,T̄)`. As in Step 1 of the proof of
lem:trap (Itô's formula and uniqueness in law), `R̄` has, up to its hitting time of `δ`, the law of `|B|`, where `B = x + √2W′` is a
planar Brownian motion with generator `Δ`. So `P(σ ≤ t + h) ≥ P_x(T ≤ h)` for every `h > 0`, where `T := inf{s : |B_s| ≤ 2δ}`.

*Occupation time.* Let `h := ⅓` and `O := ∫_0^h 1{|B_s| ≤ 2δ}ds`. The density of `B_s` is `(4πs)^{−1}e^{−|z−x|²/(4s)}`, and
`|z − x| ≤ 0.6` for `|z| ≤ 2δ`, so `E_xO ≥ 4πδ²∫_0^h(4πs)^{−1}e^{−0.09/s}ds = δ²E₁(0.09/h) = δ²E₁(0.27) ≥ 0.984δ²`
(`E₁(0.27) = 0.98493…`, from the series `E₁(z) = −γ_E − log z − Σ_{k≥1}(−z)^k/(k·k!)`). For every `y`,
`E_yO ≤ ∫_0^h min{1, 4πδ²/(4πs)}ds = δ²(1 + log(h/δ²))`. By the strong Markov property at `T`, `E_xO ≤ P_x(T ≤ h)·sup_yE_yO`. Hence
`P_x(T ≤ h) ≥ 0.984/(1 + log(h/δ²))`, and `h/δ² = 25γ/3 ≤ 25γ`. ∎

### Proposition 3.6 (Lemma T with unit windows) [proved]

Assume (S) and `γ ≥ 100`. For `t ≥ 0` with `t + 1 ≤ τ_C` and `|x| ≤ ½`,

    E∫_t^{t+1} ρ₂(X^{x,t}_u,u)du ≥ 0.0396·θ/(γ(1 + log(25γ))),
    D(t+1) − D(t) ≥ 0.0396·(1 − e^{−εθ})·M(½,t)/(γ(1 + log(25γ))).

Consequently (T) of rem:gap(b) holds, for all `t ≥ 0` with `t + 1 ≤ τ_C`:

* `∫_t^{t+1}∫ρ₁ρ₂ dx ds ≥ 0.0249·θγ^{−3/2}M(½,t)` if `εθ ≤ 1` (so `C = 3/2`, `κ = 0.0249`);
* under the hypothesis `χγ/ε ≥ c` of Theorem B, `∫_t^{t+1}∫ρ₁ρ₂ dx ds ≥ 0.0249·min{1,c}·θγ^{−7/2}M(½,t)` (so `C = 7/2`,
  `κ = 0.0249 min{1,c}`).

This is Lemma T exactly as posed (even without `t ≥ 1`).

*Proof.* Let `σ` be as in Lemma 3.5 and `w′ := ⅔`. For `(y,s)` with `|y| ≤ ½`, `Φ̃(y,s) ≥ −0.04` and `s + w′ ≤ τ_C`, Lemma 3.2(b) (its
identity, with `∂_uΦ̃ ≥ 0` and `Φ̃ ≤ 0` at the final time, but keeping `Φ̃(y,s)`), Lemma 3.2(a), (c) and Lemma 3.1 give, as in the proof
of Proposition 3.3(a), with `α ≥ 2w′ − K₂/2 ≥ 0.328 > 0`,
`G(y,s) := χE∫_s^{s+w′}ρ₂(X^{y,s}_u,u)du ≥ (2w′ − 1.005)²/(2.01w′) + Φ̃(y,s) ≥ 0.08044 − 0.04 = 0.04044`.
On `{σ ≤ t + ⅓}` we have `σ + w′ ≤ t + 1 ≤ τ_C`, `|X_σ| ≤ ½` and `Φ̃(X_σ,σ) ≥ −0.04` (continuity of paths and of `Φ̃`). The space–time
process `(X_u,u)` solves an equation with Lipschitz coefficients (Lemma 2.1(i)–(ii)), so it is strong Markov [RY, Ch. IX], and, in the
form with the `F_σ`-measurable parameter `(X_σ,σ)` used in the paper (proof of prop:twoclock; [RY, Ch. III, §3]),
`χE[∫_σ^{σ+w′}ρ₂(X_u,u)du | F_σ] = G(X_σ,σ) ≥ 0.04044` on `{σ ≤ t + ⅓}`. Since `ρ₂ ≥ 0`,
`E∫_t^{t+1}ρ₂(X_u,u)du ≥ (0.04044θ/γ)·P(σ ≤ t + ⅓)`, and Lemma 3.5 gives the first claim (`0.04044·0.984 ≥ 0.0397`).

The second claim follows from (2.2) and `1 − e^{−εJ} ≥ (J/θ)(1 − e^{−εθ})` for `0 ≤ J ≤ θ`. For the consequences, divide by `ε` and use
`(1 − e^{−εθ})/ε ≥ 0.632θ min{1, 1/(εθ)}`, `1/(εθ) ≥ c/γ²` when `χγ/ε ≥ c` (as `θ = γ/χ`), `0.0396·0.632 ≥ 0.0249`, and
`1 + log(25γ) ≤ γ^{1/2}` for `γ ≥ 100`. ∎

The factor `1/log γ` is the two-dimensional cost of finding the top of a possibly narrow well within one unit of time; on windows of
length `≥ γ/4` it disappears (Proposition 3.3). The exponent `7/2` in the second case only reflects that `∫∫ρ₁ρ₂ ≤ ‖ρ₁‖₁/ε` per unit
time when `εθ ≫ 1`, so that (T) in the form posed must lose the factor `min{1, 1/(εθ)}`; the consumed-mass form
`D(t+1) − D(t) ≥ c(1 − e^{−εθ})M(½,t)/(γ log γ)` has no such loss.

### Proposition S (static bound) [proved]

Let `γ ≥ 100`, and let `ρ₂` be radial and Borel with `0 ≤ ρ₂ ≤ θη` and `∫(θη − ρ₂) ≤ πθ/2`. Define `A`, `Φ̃` from `ρ₂` as in §1.1, and
`π_Φ := e^{Φ̃}dx/∫e^{Φ̃}` (the Gibbs measure of `Φ = χ(−Δ)^{−1}ρ₂`, normalized at `0`). Then `∫ρ₂ dπ_Φ ≥ 4θ/(1.0042γ) ≥ 3.98·θ/γ`.

*Proof.* As in (F2), `A ≥ A_H`, so with `φ := Φ̃(r)` and `h := H(r) − H(0)`, `(φ − h)′ = −χ(A − A_H)/r ≤ 0` and `φ(0) = h(0) = 0`; thus
`e^φ ≤ e^h ≤ (2/e)^{γ/8}r^{−γ/4}` for `r ≥ 1`, `π_Φ` is well defined, and `e^{φ−h}` is nonincreasing. All integrals below converge
absolutely (`|φ′| = χA/r ≤ min{γr/2, 2γ/r}`).
(1) `∫_0^∞(4 − 2χA)e^φ r dr = ∫_0^∞(4r + 2r²φ′)e^φ dr = ∫_0^∞(2r²e^φ)′dr = 0`, so `E_{π_Φ}[χA(R)] = 2` (`R := |x|`).
(2) `∫_0^∞ φ′²e^φ r dr = [rφ′e^φ]_0^∞ − ∫_0^∞(rφ′)′e^φ dr = χ∫_0^∞ρ₂ e^φ r dr`, since `rφ′ = −χA` is absolutely continuous with derivative
`−χρ₂r` and the boundary terms vanish; so `E_{π_Φ}|∇Φ̃|² = χE_{π_Φ}[ρ₂]`.
(3) `χA(R) = R|∇Φ̃|`, so by Cauchy–Schwarz `4 = (E_{π_Φ}[R|∇Φ̃|])² ≤ E_{π_Φ}[R²]·χE_{π_Φ}[ρ₂]`.
(4) The law of `R` under `π_Φ` has density proportional to `e^{φ−h}` with respect to its law `ν` under `π_H`; as `e^{φ−h}` is nonincreasing
and `r²` nondecreasing, Chebyshev's integral inequality gives `E_{π_Φ}R² ≤ E_{π_H}R² ≤ 1.0042` (Lemma 3.1(e)). ∎

This is the static half of the heuristic reduction in rem:gap(d), with `C = 1`; the dynamic statement, Proposition 3.3, is its
time-averaged form, in which stationarity is replaced by the two boundary terms of Lemma 3.2 (of size `O(1)` and `O(γ)`).

### Example 3.7 (the order θ/γ is sharp up to log γ) [proved]

Let `γ ≥ 100`, `q := 8 log γ/γ` (so `q ≤ 0.37`), `r_c := (2(1 − q))^{−1/2} ∈ [r₁, 1)`, and let `ρ₂ := qθ` on `B_{r_c}` and `ρ₂ := θη` off
`B_{r_c}` (the partially eaten core of rem:gap(d)). Then `ρ₂` is admissible in Proposition S (eaten mass `πθr_c²(1 − q) = πθ/2`), and:

(i) `∫ρ₂ dπ_Φ ≤ 3qθ = 24·θ log γ/γ`. So Proposition S is sharp up to the factor `6.1 log γ`.

(ii) For the linear flow `dX = ∇Φ̃(X)du + √2dW` in this *time-independent* potential (which satisfies every hypothesis used in the
proof of Proposition 3.3, Remark 3.4(b)), and `μ := π_Φ(· | B_{1/2})`: `∫E J^x dμ(x) ≤ 48·θw log γ/γ` for every `w > 0`, where
`J^x := ∫_0^wρ₂(X^x_u)du`. So the constant `1.66` in Proposition 3.3(a) cannot be replaced by more than `48 log γ` on the basis of
those hypotheses alone.

*Proof.* On `B_{r_c}`, `A = qθr²/2` and `Φ̃ = −qγ|x|²/4`; `Φ̃` is radially nonincreasing, so `e^{Φ̃} ≤ e^{−qγr_c²/4} ≤ e^{−qγ/8} = γ^{−1}`
off `B_{r_c}`. Hence `∫e^{Φ̃} ≥ ∫_{B_{r_c}}e^{−qγ|x|²/4}dx = (4π/(qγ))(1 − e^{−qγr_c²/4}) ≥ (4π/(qγ))(1 − γ^{−1}) ≥ 2π/(qγ)`, and, since
`ρ₂ ≤ qθ` on `B_{r_c}` and `ρ₂ ≤ θ1_{B₂}`, `∫ρ₂e^{Φ̃} ≤ qθ∫e^{Φ̃} + θγ^{−1}|B₂|`. Dividing, `∫ρ₂dπ_Φ ≤ qθ + 4πθγ^{−1}·qγ/(2π) = 3qθ`.
(ii) `∫_{B_{1/2}}e^{Φ̃} = (4π/(qγ))(1 − e^{−qγ/16}) = (4π/(qγ))(1 − γ^{−1/2}) ≥ 0.9·4π/(qγ)`, while
`∫e^{Φ̃} ≤ 4π/(qγ) + (π/2)γ^{−1} + ∫_{|x|≥1}e^{H−H(0)} ≤ 4π/(qγ) + π/(2γ) + 2π(2/e)^{γ/8}/(γ/4 − 2) ≤ 1.2·4π/(qγ)` (the bound
`e^{Φ̃} ≤ e^{H−H(0)}` is from the proof of Proposition S; `4π/(qγ) = π/(2 log γ)`), so `π_Φ(B_{1/2}) ≥ ½`. As in (F4) — the argument
uses only that the drift `∇Φ̃` is a bounded Lipschitz gradient (Lemma 2.1(i), whose proof uses only `0 ≤ ρ₂ ≤ θ1_{B₂}`; here `b` is
`C¹` off `{0} ∪ ∂B_{r_c}` and continuous) with `e^{Φ̃} ∈ L¹` — `e^{Φ̃}` is a stationary solution of the
Fokker–Planck equation of the flow, hence invariant: `∫e^{Φ̃(x)}Eρ₂(X^x_u)dx = ∫ρ₂e^{Φ̃}` for all `u`. By Tonelli,
`∫E J^x dπ_Φ = w∫ρ₂dπ_Φ`, and `∫E J^x dμ ≤ 2w∫ρ₂dπ_Φ ≤ 48θw log γ/γ`. ∎

Numerically (§6(D)), for maximally thinned cores the minimum over `q` of `γ∫ρ₂dπ_Φ/θ` is about `5.3 log γ` for `γ = 10³,…,10⁶`
[numerical]. So in the static problem the truth is `θγ^{−1}log γ` up to constants, at least within this family; whether the dynamic
density in Proposition 3.3 can actually be as small as `θγ^{−1}log γ` along a solution of the system is not known.

---

## 4. The half-time in the gap regime

### Theorem H (upper bound) [proved]

Assume (S), `supp ρ₁(·,0) ⊂ {L/2 ≤ |x| ≤ L}` and `γ ≥ 1000`. Let `c₃` be the constant of lem:trap, `C₅ := 14/c₃`, and

    m := log min{εM₀L², M₀/θ},     Λ_T := m − log(C₅γ).

If `Λ_T ≥ 1`, then `τ_C ≤ L²/Λ_T + γ/4 + ½`; if moreover `L² ≥ γΛ_T`, then `τ_C ≤ L²/Λ_T + ½`.

No relation between `ε`, `χ`, `γ` (such as `χγ/ε ≥ c`) and no part of (1.6) is assumed.

*Proof.* Put `Λ₁ := log(M₀/(C₅γθ))`, `Λ₂ := log(εM₀L²/(C₅γ))`, so `Λ_T = min{Λ₁,Λ₂} ≥ 1`, and `a := min{Λ₁, Λ₂ − log Λ₂}`. Since
`log y ≤ y/2` (`y > 0`), `a ≥ min{Λ₁, Λ₂/2} ≥ Λ_T/2 > 0`; also `a ≤ Λ_T`, and `a + log a ≤ Λ₂` (as `a ≤ Λ₂ − log Λ₂` and `log a ≤ log Λ₂`).
Let `s := L²/(4a) + ½` and `w := max{L²/(4a), γ/4}`, and suppose that `τ_C > s + w`.

By Proposition T0 (F8, §1.3) at the time `s ∈ (½, τ_C]`: `M(½,s) ≥ c₃M₀e^{−a} − 2πθ`. As `a ≤ Λ₁`, `M₀e^{−a} ≥ C₅γθ = 14γθ/c₃`, so
`c₃M₀e^{−a} ≥ 14γθ ≥ 4πθ` and `M(½,s) ≥ c₃M₀e^{−a}/2`. By Proposition 3.3(c) on `[s, s+w]` (`w ≥ γ/4`, `s + w ≤ τ_C`), with
`x := εθw ≥ εθL²/(4a)` and `1 − e^{−x} ≥ (1 − e^{−1})min{x,1} ≥ 0.632 min{x,1}`,

    D(s+w) ≥ (3/(2γ))·0.632·min{x,1}·c₃M₀e^{−a}/2 ≥ (0.474 c₃/γ)·min{x,1}·M₀e^{−a}.

If `x ≥ 1`, this is `≥ (0.474c₃/γ)(14γθ/c₃) ≥ 6.6θ`. If `x < 1`, it is `≥ (0.474c₃/γ)·θ·εM₀L²e^{−a}/(4a)`, and `a e^a ≤ e^{Λ₂} = εM₀L²/(C₅γ)`
gives `εM₀L²e^{−a}/a ≥ 14γ/c₃`, so `D(s+w) ≥ 0.1185·14θ ≥ 1.65θ`. In both cases `D(s+w) ≥ πθ/2`, contradicting `s + w < τ_C` (S5). Hence
`τ_C ≤ s + w ≤ L²/(2a) + γ/4 + ½ ≤ L²/Λ_T + γ/4 + ½`. If `L² ≥ γΛ_T ≥ γa`, then `w = L²/(4a)` and `τ_C ≤ L²/(2a) + ½ ≤ L²/Λ_T + ½`. ∎

### Theorem H′ (upper bound without the additive γ/4) [proved]

Under the hypotheses of Theorem H, let `C₇ := 510/c₃` and `Λ′ := m − log(C₇γ(1 + log 25γ))`. If `Λ′ ≥ 1`, then `τ_C ≤ L²/Λ′ + 3/2`.

*Proof.* Put `ℓ_γ := 1 + log(25γ)`, `Λ₁′ := log(M₀/(C₇γℓ_γθ))`, `Λ₂′ := log(εM₀L²/(C₇γℓ_γ))`, `a := min{Λ₁′, Λ₂′ − log Λ₂′}`; as in
the proof of Theorem H, `Λ′ = min{Λ₁′,Λ₂′}`, `a ≥ Λ′/2 > 0` and `ae^a ≤ e^{Λ₂′}`. Let `s := L²/(4a) + ½`, `k := ⌈L²/(4a)⌉ ≥ 1`, and suppose
`τ_C > s + k`. For `t ∈ [s, s+k]`, Proposition T0 gives `M(½,t) ≥ c₃M₀e^{−a} − 2πθ ≥ c₃M₀e^{−a}/2`, because `M₀e^{−a} ≥ C₇γℓ_γθ` and
`510γ ≥ 4π`. Proposition 3.6 on the `k` windows `[s+j, s+j+1]` gives
`D(s+k) ≥ k·0.0396(1 − e^{−εθ})c₃M₀e^{−a}/(2γℓ_γ)`; note `0.0396(1 − e^{−1}) ≥ 0.02503`.
If `εθ ≥ 1`, this is `≥ 0.02503·(c₃/(2γℓ_γ))·C₇γℓ_γθ ≥ 6.38θ`. If `εθ < 1`, then `1 − e^{−εθ} ≥ (1 − e^{−1})εθ` and `k ≥ L²/(4a)`, so
`D(s+k) ≥ 0.02503·(c₃θ/(8γℓ_γ))·εM₀L²/(ae^a) ≥ 0.02503·c₃C₇θ/8 ≥ 1.59θ`, because `εM₀L²/(ae^a) ≥ εM₀L²e^{−Λ₂′} = C₇γℓ_γ`. Both
contradict `D < πθ/2` on `[0,τ_C)`. Hence `τ_C ≤ s + k ≤ L²/(2a) + 3/2 ≤ L²/Λ′ + 3/2`. ∎

Compared with Theorem H, the additive `γ/4` is gone and `log(C₅γ)` becomes `log(C₇γ(1 + log 25γ))`. In Theorem H2 (Case 2, `m > γ`)
this gives `τ_C ≤ 2L²/m + 3/2` directly once `log(C₇γ(1 + log 25γ)) ≤ m/2`, without the split into Cases 2a and 2b.

### Theorem H2 (two-sided bound in all regimes) [proved]

Let `c > 0`. There is `B₂(c)` such that the following holds. Assume (S), `supp ρ₁(·,0) ⊂ {L/2 ≤ |x| ≤ L}`, `χγ/ε ≥ c`, and (1.6) with
`B ≥ B₂(c)`. Put `m := log min{εM₀L², M₀/θ}` and `Q* := max{γ, m}`. Then

    L²/(1152·Q*) < τ_C ≤ 4L²/Q* + 2.

*Proof.* Let `γ₀`, `C₀(c)`, `C₁ = log(C₀(1+1/c))` be as in (F10), `B₁(c)` as in (F11), and choose `γ₆(c) ≥ 1000` such that for
`γ ≥ γ₆(c)`: `log(C₅γ) ≤ γ/2`, `γ/2 − log γ ≥ 3 log γ + C₁`, and `2γ ≥ 4 log γ + 2 log⁺(1/c)`. Put `B₂(c) := max{B₁(c), γ₀, γ₆(c)}`. By
(1.6), `γ ≥ B`, `εM₀ ≥ Bγ ≥ 1` and `M₀/θ ≥ B ≥ 1`, so `m ≥ 0`.

*Lower bound.* `log⁺(εM₀L²) = log(εM₀L²)` and `log⁺(2M₀/θ) = log 2 + log(M₀/θ)`, so the minimum in `Λ_A` is at most `log 2 + m`, and
`Λ_A ≤ max{γ, 8m + 8 log 2} ≤ 8Q* + 6 ≤ 9Q*`. Theorem A (F9) and `16(ω+4) ≤ 128` give `τ_C > L²/(1152Q*)`.

*Upper bound.* Case 1: `m ≤ γ`. Then `Q* = γ`, and (F11) gives `τ_C ≤ 4L²/γ + 2`.
Case 2: `m > γ`, so `Q* = m` and `Λ_T = m − log(C₅γ) ≥ m − γ/2 ≥ m/2 ≥ 1`.
(2a) If `L² ≥ γm`, then `L² ≥ γΛ_T`, and Theorem H gives `τ_C ≤ L²/Λ_T + ½ ≤ 2L²/m + ½`.
(2b) If `L² < γm`, then `log(εM₀) = log(εM₀L²) − log L² > m − log(γm)`, so by (F10)
`a_B ≥ log(εM₀) − 2log γ − C₁ > m − 3log γ − log m − C₁ ≥ m/2`, because `m/2 − log m ≥ γ/2 − log γ ≥ 3log γ + C₁` (the function
`y/2 − log y` increases on `[2,∞)` and `m > γ ≥ 2`). Theorem B gives `τ_C ≤ L²/(4a_B) + 2 ≤ L²/(2m) + 2`.
In all cases `τ_C ≤ 4L²/Q* + 2`. ∎

So, under the hypotheses of cor:Q and in every regime,

    τ_C ≍ L² / max{γ, log min{εM₀L², M₀/θ}}     (up to the additive constant 2 in the upper bound).

This is the formula that rem:gap(b) derived from (T), now without the corrections `C log γ + 2 log ℓ`, and it answers
prob:twosided for radial data: the lower bound of Theorem A is the truth in the gap regime.

### Corollary 4.1 (comparison with the formula L²/max{γ, log(εM₀)}) [proved]

Under the hypotheses of Theorem H2, let `Q := max{γ, log(εM₀)}`. Note the identity
`m = log(εM₀) + min{log L², log(1/(εθ))}`. Then `Q ≤ 2Q*` and `Q* ≤ Q + min{log L², log⁺(1/(εθ))}`. Consequently:

(a) `τ_C ≤ 8L²/Q + 2` always (cor:Q(a) up to the constant); and if `min{log L², log⁺(1/(εθ))} ≤ KQ`, then
`L²/(1152(1+K)Q) < τ_C ≤ 8L²/Q + 2` (this is cor:Q(c) up to constants).

(b) Along any family of admissible parameters with `Q*/Q → ∞` and `L² ≥ Q*`, `τ_C·Q/L² ≤ 4Q/Q* + 2Q/L² → 0`. Since `log(εM₀) ≥ 0`,
`Q*/Q → ∞` holds as soon as `min{log L², log(1/(εθ))}/Q → ∞`, i.e. in the gap regime of the paper.

*Proof.* `Q* ≥ γ`. If `log(εM₀) ≤ 2γ`, then `Q ≤ 2γ ≤ 2Q*`. Otherwise `log(εM₀L²) ≥ log(εM₀)` and, as `εθ ≤ γ²/c`,
`log(M₀/θ) = log(εM₀) − log(εθ) ≥ log(εM₀) − 2log γ − log⁺(1/c) ≥ log(εM₀)/2` (by the choice of `γ₆(c)`, since `log(εM₀) > 2γ`); so
`Q = log(εM₀) ≤ 2m ≤ 2Q*`. The upper bound for `Q*` follows from the identity for `m`. (a) and (b) follow from Theorem H2. ∎

### Lemma 4.2 (pure reaction–diffusion; KNRY §2.1 with a constant) [proved]

Let `χ = 0`, with data as in (S) (`supp η ⊂ B₂`, `L ≥ 8`, `ρ₁(·,0) = 0` on `B_{L/2}`), and `εM₀ ≥ e`. Then the half-time `τ_D` of `ρ₂`
satisfies `τ_D > L²/(64 log(εM₀))`.

*Proof.* For `χ = 0` the solution has the regularity (S1), (S6) (the construction of KNRY Theorem 3.3 applies verbatim; the system
is a semilinear heat equation coupled to an ODE), so Lemma 2.2 holds with `b ≡ 0`, by the same proof. Dropping the killing factor,
`∫ρ₁(T)f ≤ ∫ρ₁(x,0)E f(x + √2W_T)dx` for `f ≥ 0`, i.e. `ρ₁(T) ≤ g₁(T) := e^{TΔ}ρ₁(0)` (this is the comparison of KNRY §2.1).
For `|x| ≤ 2` and `|y| ≥ L/2` we have `|x − y| ≥ L/4`, so `g₁(x,s) ≤ M₀(4πs)^{−1}e^{−L²/(64s)}`. By (S5) and `1 − e^{−z} ≤ z`,
`D(t) ≤ εθ∫_0^t∫_{B₂}ρ₁ ≤ εθM₀∫_0^t s^{−1}e^{−L²/(64s)}ds = εθM₀E₁(L²/(64t)) ≤ εθM₀(64t/L²)e^{−L²/(64t)}`, where
`E₁(z) = ∫_z^∞e^{−y}y^{−1}dy ≤ e^{−z}/z`. At `t = L²/(64λ)`, `λ := log(εM₀) ≥ 1`, this is `θ/λ ≤ θ < πθ/2`; `D` is nondecreasing. ∎

### Corollary 4.3 (the examples; failure of the belief) [proved]

(a) *The example of rem:gap(c).* `c = 1`, `B ≥ B₂(1)` fixed, `γ = χ = B`, `θ = 1`, `ε = e^{−N}`, `M₀ = B²e^N`, `L = e^{N/2}`, `N → ∞`. Here
`m = N + 2log B`, and Theorems H2 and H give

    e^N/(1152(N + 2log B)) < τ_C ≤ e^N/(N + log(B/C₅)) + ½     (N ≥ N₀(B)),

so `τ_C ≍ L²/log L²`, `τ_Cγ/L² → 0`, and `τ_C` is not of order `L²/max{γ, log(εM₀)} = L²/B`: (1.7) is not sharp up to a logarithmic
correction in `γ` there, contrary to the belief quoted in the paper's introduction. (The upper bound is Theorem H, applicable once
`L² ≥ γΛ_T`; then `τ_C ≤ L²/Λ_T + ½` with `Λ_T = N + log(B/C₅)`.)

(b) *A chemotactic gain without γ ≫ log(εM₀).* `c = 1`, `B ≥ B₂(1)` and `K ≥ 1` fixed, `γ = χ = B`, `θ = 1`, `ε = e^{−N}`,
`M₀ = e^{KB+N}`, `L = e^{N/2}`, `N → ∞`. Then (1.6) holds (`εM₀/γ = e^{KB}/B ≥ B`, `M₀/θ ≥ B`), `χγ/ε = B²e^N ≥ 1`, `log(εM₀) = KB`,
`m = KB + N = Q*`, and Theorem H2 and Lemma 4.2 give

    e^N/(1152(KB+N)) < τ_C ≤ 4e^N/(KB+N) + 2,      τ_D > e^N/(64KB),      τ_D/τ_C → ∞  (N → ∞),

more precisely `τ_D/τ_C ≥ (KB+N)/(256KB)·(1 + o(1))`. So chemotaxis shortens the half-time by an unbounded factor although
`γ = log(εM₀)/K ≤ log(εM₀)`. The source writes after Theorem 1.1: "We believe that, possibly up to a logarithmic in `γ` correction,
the result of Theorem 1.1 is sharp. It provides an indication that the presence of chemotaxis can significantly improve reaction
rates if `γ ≫ log(M₀ε)`. In particular, in the framework of (1.4), one can expect chemotaxis to provide significant improvement only
if `γ` is sufficiently large." Version 7 of the paper reads this as "significant improvement exactly when `γ ≫ log(εM₀)`" and
confirms it in the polynomial regime. Example (b) shows that in the gap regime the condition `γ ≫ log(εM₀)` is not necessary for
an unbounded improvement, and example (a) that Theorem 1.1 is not sharp up to any factor depending only on `γ`. In the proof of
Theorem H the arrival estimate `e^{−L²/(4s)}` (Lemma B1) is no better than for free diffusion; the gain comes from trapping: the
arrived mass stays in `B_{1/2}` and keeps reacting (Proposition 3.3), whereas without chemotaxis it diffuses away (Lemma 4.2,
rem:gap(a)).

(c) *General form.* Under the hypotheses of Theorem H2 with `L² ≥ Q*` and `εM₀ ≥ e`, `τ_D/τ_C > Q*/(384 log(εM₀))`
(since `4L²/Q* + 2 ≤ 6L²/Q*`). In the gap regime `Q*/log(εM₀) ≥ Q*/Q → ∞`: there the chemotactic gain is unbounded, whatever the
ratio `γ/log(εM₀)`.

---

## 5. The risky regime and the "excessive concentration"

### Corollary R [proved]

Assume (S), `supp ρ₁(·,0) ⊂ {L/2 ≤ |x| ≤ L}`, `γ ≥ 1000` and `M₀/θ ≥ C₆γ`, `C₆ := 32π/(3c₃)`. Then

    π/(2εM₀) ≤ τ_C ≤ 4L²/γ + ½ + max{γ/4, 27γ/(c₃εM₀)}.

*Proof.* Lower bound: `D(t) = ε∫_0^t∫ρ₁ρ₂ ≤ εθ∫_0^t‖ρ₁(s)‖₁ds ≤ εθM₀t` by (S2), and `D(τ_C) = πθ/2`.
Upper bound: let `t₀ := 4L²/γ + ½`, `w := max{γ/4, 27γ/(c₃εM₀)}`, and suppose `τ_C > t₀ + w`. As in §1.3 (lem:masscomp at `t₀`, strong
Markov property, lem:trap), now with the second bound of Lemma B1 (`t₀ − ½ = 4L²/γ ≥ 4|y|²/γ` for `|y| ≤ L`),
`M(½,t₀) ≥ c₃M₀/8 − πθ/2 ≥ c₃M₀/16`, because `M₀/θ ≥ C₆γ ≥ 8π/c₃`. Proposition 3.3(c) on `[t₀, t₀+w]` gives
`D(t₀+w) ≥ (3c₃M₀/(32γ))(1 − e^{−εθw})`, which is `≥ πθ/2` iff `1 − e^{−εθw} ≥ q := 16πγθ/(3c₃M₀)`; and `q ≤ ½` by the hypothesis. If
`εθw ≥ 1`, then `1 − e^{−εθw} ≥ 1 − e^{−1} > q`. If `εθw < 1`, then `1 − e^{−εθw} ≥ 0.632εθw ≥ 0.632·27γθ/(c₃M₀) ≥ q` (`16π/3 ≤ 16.76`,
`0.632·27 ≥ 17.06`). Either way `D(t₀+w) ≥ πθ/2`, a contradiction. ∎

In the risky regime `εM₀ ≤ 1` (where `w = 27γ/(c₃εM₀)`), the reaction phase therefore costs between `π/(2εM₀)` and `Cγ/(εM₀)`. The
source (KNRY §9) expects that in this regime, "even in the radial case", "the reaction after the transport stage incurs the same
penalty due to the aforementioned excessive concentration", the penalty described there being that `ρ₁` "is smaller than `M₀` by a
factor that is exponential in `γ` on most of the support of `ρ₂`", with the adjustment of `ρ₁` to the depletion of `ρ₂` "not
straightforward to control". For radial data, Corollary R shows that the penalty is at most a factor `γ` (not exponential), and
Proposition 3.3 is exactly a control of that adjustment: whatever the depletion history, the trapped mass meets `ρ₂` at average
density `≥ 1.5θ/γ` on windows of length `γ/4`. The heuristic expectation `τ_C ∼ L²/γ + 1/(εM₀)` of KNRY §2.2 is thus proved up to a
factor `γ` in the second term (and the additive `½`), when `M₀/θ ≥ C₆γ`.

### Remark 5.1 (non-radial data) [failed]

The proof does not extend to non-radial data. Three ingredients use the radial symmetry: (i) `x·∇Φ = −χA(|x|)`, which makes the
virial identity close; (ii) `∂_uΦ̃ ≥ 0` for `Φ̃ = Φ − Φ(0,·)`: for non-radial `ρ₂`, `∂_u(Φ(x,u) − Φ(0,u)) = −(χ/2π)∫log(|x−y|/|y|)∂_uρ₂(y,u)dy`
has no sign; (iii) the comparison of `|X|²` with the flat-top flow. For non-radial data the source (KNRY §9) also expects a slow
transport stage, which is a different issue.

---

## 6. Numerical evidence [numerical]

Evidence only; no proof uses it. Script `code_H/check_T.py` (radial grids, `θ = 1`, `χ = γ`; implicit Euler with Scharfetter–Gummel
fluxes for `n = 2πrp`, as in `code_hostile_G/coupled_radial.py`); outputs `code_H/out_A.txt`, …, `code_H/out_D.txt`
(`python3 check_T.py A|B|C|D`).

(A) *Static bound.* For about 1000 radial configurations `0 ≤ ρ₂ ≤ 1_{B₁}` with eaten mass `≤ π/2` (an intact disk of radius `d` plus a
maximally eaten annulus plus an intact rim; a uniformly thinned core `q1_{B_{r_c}}`; a thin intact ring inside an eaten disk), the
identity `E_{π_Φ}[χA] = 2` holds to four digits, no configuration violates `γE_{π_Φ}[ρ₂] ≥ 4/E_{π_Φ}R² ≥ 3.98`, and the minimum of
`γE_{π_Φ}[ρ₂]` is `20.1`, `47.3`, `93.8` for `γ = 10², 10³, 10⁴` (intact core: `γ`; fully eaten core `B_{r₁}`: `28.8`, `105`, `347`).
So in these families `∫ρ₂dπ_Φ` stays far above the proved `3.98θ/γ`; the scan does not reach the `γ^{−1}log γ` test case of
rem:gap(d).

(B) *Lemma T′ along adversarial histories.* For the linear flow in the potential of a prescribed `ρ₂(r,u)` (nonincreasing in `u`,
eaten mass `≤ π/2`), started on the circle `|x| = ½` or at `0`, with `w = γ/4`, the ratio `E J/(θw/γ)` (proved `≥ 1.5`) and
`max_u E|X_u|²` (proved `≤ 2.01`) were:

| history (γ = 100, w = 25) | start `|x| = ½` | start `0` |
|---|---|---|
| intact core | 100 / 0.217 | 100 / 0.040 |
| eaten core `B_{r₁}` (static) | 28.8 / 0.364 | 28.7 / 0.364 |
| intact until `u = 1`, then eaten core | 31.6 / 0.364 | 31.6 / 0.364 |
| eaten from inside out, `r_c(u) = r₁min{1, u/0.05}` | 28.8 / 0.364 | 28.7 / 0.364 |
| eaten from inside out, `r_c(u) = r₁min{1, 2u/w}` | 41.7 / 0.364 | 41.7 / 0.364 |
| support shrinking from `B₁` to `B_{r₁}` | 100 / 0.217 | 100 / 0.040 |
| thin ring at `r = 0.2` plus rim, from `u = ½` | 28.2 / 0.342 | 28.2 / 0.342 |
| self-consistent depletion `ρ₂ = 1_{B₁}e^{−κ∫p}`, `κ = 3` (frozen at eaten mass `π/2`) | 23.8 / 0.306 | 23.8 / 0.306 |
| same, `κ = 30` | 23.9 / 0.317 | 23.9 / 0.316 |

For `γ = 400` (`w = 100`) the same histories give, for both starts, ratios `400`, `64`, `67.3`, `64`, `108`, `400`, `47.2`, `48`, `48.1`
and second moments at most `0.305`. The eaten-core values (`28.8`, `64`) grow like `γ^{1/2}`, as the static value `∫ρ₂dπ_Φ ≍ θγ^{−1/2}`
for the eaten core predicts.

The proved constant `1.5` is pessimistic by a factor of about `15`–`270` in these histories, and the smallest ratio grows with `γ`
(`23.8`, `47.2` for `γ = 100`, `400`); the second moment stays below `0.37`, against the proved `2.01`.

(C) *Unit windows (Proposition 3.6).* Same scheme, `w = 1` (output `code_H/out_C.txt`), static histories: intact disk; eaten core
`B_{r₁}`; a narrow intact core `B_{2γ^{−1/2}}` inside a maximally eaten annulus with intact rim (the case where reaching the top of
the well is slowest); a thinned core `χρ₂ = 4` on `B_{r₁}`; the ring of (B). Over both starts, the minimum of `γE J/θ` was `23.2`,
`43.0`, `78.8` for `γ = 100`, `400`, `1600` (thinned core or ring), against the proved `0.0045`, `0.0039`, `0.0034`; the narrow core
gave `42`–`45`, `123`–`134`, `383`–`419`. So the `1/log γ` of Proposition 3.6 is not visible in these histories: the minimum
grows roughly like `γ^{1/2}`, consistent with item 1 of §7.2.

(D) *Static, thinned cores on a fine grid* (output `code_H/out_D.txt`). For `ρ₂ = q1_{B_{r_c}} + 1_{r_c<|x|≤1}`,
`r_c² = 1/(2(1−q))`, with `q` on a logarithmic grid, the minimum of `γ∫ρ₂dπ_Φ` is `20.1`, `36.9`, `50.6`, `62.5`, `73.4` for
`γ = 10², …, 10⁶`, attained at `qγ/log γ ≈ 2.8`–`4.6`; that is, about `5.3 log γ` for `γ ≥ 10³`, matching the test case of rem:gap(d)
and Example 3.7. Here `4/E_{π_Φ}R²` (the Cauchy–Schwarz bound in the proof of Proposition S) is `16.5`–`63.4`, so the Cauchy–Schwarz
step loses only a bounded factor and the slack is in `E_{π_Φ}R² ≤ 1.0042`. No attempt was made to simulate the coupled system in the gap regime itself: it needs `L²` and
`1/(εθ)` super-polynomial in `e^γ` with `γ` large enough for trapping, out of reach of a grid computation.

---

## 7. Claim ledger and what remains

### 7.1 Ledger

| Claim | Tag |
|---|---|
| §1.3: Lemma B1 (first bound) and Proposition T0, re-derived from verified ingredients | [proved] |
| Lemma 2.1 (regularity of the coefficients; `Φ̃ ∈ C^{1,2}`, `∂_uΦ̃ ≥ 0`) | [proved] |
| Lemma 2.2 (Feynman–Kac representation (2.1), (2.2)) | [proved] (cites [Fr, Ch. 1]) |
| Lemma 3.1 (`E|X_u|² ≤ 2.01` up to `τ_C`, `γ ≥ 100`) | [proved] |
| Lemma 3.2 (virial and potential identities, Cauchy–Schwarz) | [proved] |
| Proposition 3.3 = Lemma T′ (window form of (T), `C = 1`, windows `≥ γ/4`) | [proved] |
| Remark 3.4(a) ((T) with unit windows and `C = 1` for the mass in `{Φ̃(·,t) ≥ −¼}`) | [proved] |
| Lemma 3.5 (the top level set is reached within time `⅓` with probability `≥ 0.984/(1 + log 25γ)`) | [proved] |
| Proposition 3.6 = Lemma T as posed (unit windows; `C = 3/2` if `εθ ≤ 1`, `C = 7/2` under `χγ/ε ≥ c`) | [proved] |
| Proposition S (static bound `∫ρ₂dπ_Φ ≥ 3.98θ/γ`) | [proved] |
| Example 3.7 (`∫ρ₂dπ_Φ ≤ 24θ log γ/γ` for a partially eaten core; Proposition 3.3's method cannot beat `48θ log γ/γ`) | [proved] |
| Theorem H (`τ_C ≤ L²/Λ_T + γ/4 + ½`) | [proved] |
| Theorem H′ (`τ_C ≤ L²/Λ′ + 3/2`, `Λ′ = m − log(C₇γ(1 + log 25γ))`) | [proved] |
| Theorem H2 (`L²/(1152Q*) < τ_C ≤ 4L²/Q* + 2`) | [proved] |
| Corollary 4.1 (formula `L²/max{γ, log εM₀}` holds outside the gap regime and fails in it) | [proved] |
| Lemma 4.2 (`τ_D > L²/(64 log εM₀)`) | [proved] |
| Corollary 4.3 (examples; failure of the sharpness belief; unbounded gain with `γ ≤ log εM₀`) | [proved] |
| Corollary R (risky regime, penalty `≤ γ`) | [proved] |
| Remark 5.1 (non-radial extension) | [failed] |
| §6 numerics | [numerical] |

Dependencies on earlier passes: (S1)–(S6), (F1)–(F6), (F9)–(F11) are verified (two passes); Lemma B1 and Proposition T0 were
single-pass and are re-derived in §1.3 (Lemma B1's first bound uses only the squared-Bessel identification and the Gamma law [GJY],
both verified earlier). Theorem B enters only through Theorem H2 (Case 1 and Case 2b) and Corollary 4.1; Theorems H and H′ use only
(S1)–(S6), (F1)–(F8). Lemma 3.5 and Proposition 3.6 use, besides §§2–3, only Step 1 of the proof of lem:trap (the radius of planar
Brownian motion solves `dR̄ = R̄^{−1}dt + √2dβ`, with uniqueness in law up to a positive level), which is verified.

### 7.2 What remains

1. **The logarithm in unit windows.** Proposition 3.6 gives `E∫_t^{t+1}ρ₂(X^{x,t}_u,u)du ≥ cθ/(γ log γ)` for `|x| ≤ ½`. Whether
   `≥ cθ/γ` holds (i.e. (T) with `C = 1` on unit windows when `εθ ≤ 1`) is open. Smallest missing lemma: a lower bound `≥ c` for the
   probability that the particle reaches, within time `⅓`, a point `y` with `|y| ≤ ½` and `Φ̃(y,u) ≥ −0.04`, *or* spends time
   `≳ 1/γ` where `ρ₂ ≥ θ/2`. (Planar Brownian motion reaches `B_{γ^{−1/2}}` within unit time only with probability `≍ 1/log γ`, so the
   first alternative alone does not suffice.) Not needed for any consequence above.
2. **Additive constants.** Theorem H2 has `+2` (from Theorem B) and Theorem H′ has `+3/2` (Theorem H: `+γ/4 + ½`). They matter only
   when `L² ≲ Q*`, where the lower bound `L²/(1152Q*)` is below `1`; the order of `τ_C` there, like the case `L² < γ` that the paper
   leaves aside, needs a separate short-time analysis.
3. **Non-radial data** (Remark 5.1). Smallest missing lemma: a lower bound `E∫_t^{t+w}ρ₂(X_u,u)du ≥ θγ^{−C}w` for the linear flow in a
   non-radial potential `Φ = χ(−Δ)^{−1}ρ₂`, `ρ₂` nonincreasing in time with the bathtub bound.
4. **The exact power of `γ` in the risky regime.** Corollary R gives `π/(2εM₀) ≤ τ_C ≤ 4L²/γ + ½ + Cγ/(εM₀)`. Whether the reaction
   phase is `≍ 1/(εM₀)` or genuinely penalized by a power of `γ` is open. Statically the answer is `θγ^{−1}log γ` up to constants in
   the thinned-core family (Proposition S, Example 3.7, §6(D)), which suggests a penalty of order `γ/log γ` if the trapped mass
   equilibrates; the smallest missing statement is a dynamic upper bound: a solution of the system (not a prescribed potential) along
   which `∫∫ρ₁ρ₂` over the reaction phase is `≤ Cθγ^{−1}log γ` times the trapped mass.
