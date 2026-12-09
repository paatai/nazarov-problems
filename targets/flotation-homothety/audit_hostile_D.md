# Hostile audit of constructor D (fourth pass) — flotation-homothety (N123)

Curated by Paata Ivanisvili

## Version audited

| file | md5 / commit |
|---|---|
| `targets/flotation-homothety/constructor_D.md` | 2d8395a401d69e3d7c1f7eafe53a6ae1 (commit 487c3a1f, 2026-12-09 17:53 UTC; unchanged at the end of this audit) |
| `code_D/constants_D.py` | c5e3169e679a349e926f79056ef2aa3d |
| `code_D/e3e4_check_D.py` | df48dfd2379cb69ead566acc1bd2d1c3 |
| `code_D/bilinear_D.py` | 4909f4c865c8cc0e9a738efa4b2a5437 |
| `code_D/slaving_D.py` | c4ec5cea083fabbacfff30e39bb39d52 |
| `paper/flotation-homothety/main.tex` (version 3) | abbcc99a2476c24970b0ffb612e66b9b |

The auditor's own scripts are in `code_hostile_D/`. They are written from
scratch and do not import `code_D` or `code_B`.

- `symbolic_D.py` → `symbolic_D_output.txt`: Lemmas D.2, D.3, D.6, D.10 and
  D.11(ii).
- `intervals_D.py` → `intervals_D_output.txt`: Lemmas D.4–D.6, Prop. D.7,
  the normalisation constants, and the thresholds of Theorems D.8 and D.9.

## Overall verdict

**VALID WITH FIXES.** I found no fatal and no serious issue.

- Every result tagged [proved] (D.1–D.10, D.11(i)–(iii)) holds as stated.
- Every numerical constant used in a proof re-certifies in independent
  interval arithmetic, in most cases with a margin.
- D.11(iv) is correctly labelled [numerical], and D.12 correctly
  [conditional].

There are eight minor issues (m1–m8 below). None affects a proof:

- two false side remarks;
- a few printed bounds rounded the wrong way (the asserted inequalities use
  exact values);
- one omitted smallness condition in a conditional proof;
- labelling and citation details.

| # | item | verdict |
|---|---|---|
| 1 | Lemma D.1 (where C⁴ enters) | **VALID** |
| 2 | Lemmas D.2, D.3 (exact chord identities, Φ_λ ∈ C³) | **VALID WITH FIXES** (m1) |
| 3 | Lemmas D.4–D.6, (E3′), (E4′), the computer-assisted part | **VALID** |
| 4 | Proposition D.7 (d₂ ≤ 100.75λd₃) | **VALID** |
| 5 | Theorems D.8, D.9 (normalisation, λ ↔ D, closing, constants) | **VALID WITH FIXES** (m2) |
| 6 | Lemma D.10, Proposition D.11, sharpness of the order λ | **VALID WITH FIXES** (m3, m4, m5) |
| 7 | Theorem D.12 (conditional), the missing lemma (T2a′) | **VALID WITH FIXES** (m6) |
| 8 | Novelty | assessed below; **VALID WITH FIXES** (m7, m8) |

## Findings by severity

**Fatal:** none.

**Serious:** none.

**Minor:**

- **m1. "Φ₀(K) is in general only C²" is false.**
  - *Location:* §0 item 2 (lines 29–30); §8.1 (line 729: "The λ-average
    gains the derivative that Φ₀ lacks").
  - *Why it is false:* if h ∈ C³ and h + h″ > 0, then Φ₀(K) ∈ C³. This
    follows from the document's own Lemma D.2(iv):
    - F′ = h′b(θ,0) + h b(θ,0) cot(β₊(θ,0) − θ);
    - with m = 3 the derivative rules give β₊ ∈ C², so b(θ,0) ∈ C² and
      F′ ∈ C².
  - *Geometric version:* ρ_K′∘φ = h′|x|/h ∈ C², so ρ_K ∈ C³ and
    F = h·ρ_K(·+π/2) ∈ C³.
  - *Consequence:* 𝓜 = Φ_λ′ − F′ is then C², not merely C¹. The paper's
    lem:identity states only F ∈ C², which is true but not sharp. The claim
    is used in no proof.
  - *Fix:* replace it with: "Φ₀(K) is also C³. However, its linearisation
    L₀f = f + (f + f″)(·+π/2) is only C¹ for f ∈ C³, and its nonlinear
    remainder is not tame in C³: the third derivative of the quadratic part
    f·f(·+π/2) − ½f′(·+π/2)² contains f′f⁗(·+π/2). L_λ, by contrast, is
    smoothing, so N_λ(f) ∈ C³." Rephrase line 729 accordingly. The point
    concerns the linear/remainder split, not Φ₀ itself.

- **m2. Three printed bounds on Γ′ are rounded down, so as written they are
  false.**
  - *Location:* Theorem D.8(b), step 2 (line 486), D.8(c) (line 497) and
    D.9(b) (line 509).
  - *Exact values* (`intervals_D_output.txt`):

    | location | printed | exact |
    |---|---|---|
    | C₃γ₃/9 | ≤ 4.48·10⁻⁵ | 4.4821·10⁻⁵ |
    | D.8(c) | ≤ 2.95·10⁻⁵ | 2.9543·10⁻⁵ |
    | C₂γ₂/81 | ≤ 7.86·10⁻⁴ | 7.8648·10⁻⁴ |

  - *Cause:* `constants_D.py` prints `hi(Gp)` with `%.2e`, which rounds to
    nearest. The same applies to "C₃γ₃ ≤ 4.0339·10⁻⁴" when C₃ is taken as
    122.24; the exact product is 4.03392·10⁻⁴.
  - *Effect:* none. Every inequality is asserted on the exact interval
    endpoints, and I re-verified all of them independently (table in §5).
  - *Fix:* print 4.49·10⁻⁵, 2.96·10⁻⁵ and 7.87·10⁻⁴, and round printed upper
    bounds up in `gl2`.

- **m3. Wrong factor in the ellipse-family check.**
  - *Location:* Lemma D.10, end of proof (line 610), "¼b(2,2) − ¼m₄ = 0".
  - *Derivation:*
    - |e^{tY}e|² = cosh 2t + sinh 2t cos 2θ gives
      h = 1 + t cos 2θ + t²(¾ − ¼cos 4θ) + O(t³), so ŵ₄ = −1/8.
    - The e^{4iθ} coefficient of the t² term is
      m₄ŵ₄ + ½·b(2,2)·(½)² = (b(2,2) − m₄)/8.
  - *Fix:* write "⅛(b(2,2) − m₄) = 0". The conclusion is unchanged.

- **m4. Only the lower bound is written in D.11(ii).**
  - *Location:* Proposition D.11(ii), proof (lines 682–683).
  - *Problem:* the limit λρ/γ → 3/128 also needs the matching upper bound,
    which is not written.
  - *Fix:* add the matching estimates:
    - m₆ ≥ (16/3)λ²(1 − O(λ²)), from m₆ = (β₀/sin β₀)[sinc 2β₀ − sinc 6β₀]
      and the Taylor series of sinc;
    - |b(K, 6−K)| ≤ K²(1 + O(λ²)) + 4/cos β₀, using
      sin(6β₀)/(6λ) ≤ β₀/λ;
    - n₃ ≥ 2K³(1 − O(1/K)).

    Together these give ρ ≤ (3/128)γ/(Kλ²)·(1 + O(1/K + λ²)). I checked
    the formula for b(K,6−K) symbolically for K = 10, 12, 34 (exact
    agreement), and the leading constant by hand:
    ρ ≈ K²·(γ/2K³)/(4·(16/3)λ²) = 3γ/(128Kλ²), with Kλ → 1.

- **m5. Interpretive sentences should be labelled heuristic.**
  - *Location:* line 454 ("that loss is intrinsic to any C³ argument of
    this type") and §7.3 "Interpretation" (line 693: "no such argument
    gives a contraction uniformly in λ").
  - *What is proved:* the λ-order of the *inequalities* (E3′) and (E4′) is
    sharp. For a single mode with kβ₀ = π the linear ratio is
    osc(𝓔 − Ψ₂)/(λd₃) → 2(π²/6 − 1)/π³ ≈ 0.0416 as λ → 0. This matches the
    constructor's 0.044–0.047, and the paper's rem:m3 gives the same for
    (E3′).
  - *What is not proved:* that d₂ ≤ Cλd₃ cannot be improved for solutions,
    or that no C³ argument can work. For solutions f = 0, and D.11 only
    shows that one specific method is insufficient.
  - *Fix:* tag both sentences [heuristic] or [interpretation].

- **m6. Missing smallness condition in the proof of D.12.**
  - *Location:* Theorem D.12, proof (lines 802–819).
  - *Problem:* (T1) and (T2) are applied under d₃ ≤ η₁, but the list of
    conditions on γ_u does not include γ_u ≤ η₁.
  - *Fix:* add "γ_u ≤ η₁" to steps 2–6. With this condition the conditional
    proof is correct. I checked each step: the Bernstein constant 33κ², the
    absorption 2C_HF(1 + C″_A)d₃d₂, and d₂ ≤ 2A₀λ²d₃ ≤ c′₀λ².

- **m7. D.9 is essentially a corollary of the paper.**
  - *Location:* §10 "What is new", item (c).
  - *Problem:* Theorem D.9 is an immediate corollary of the paper's
    prop:Cprime, lem:normalise (M = 2) and prop:limit(b). No new estimate
    enters. The novelty list should say so.
  - *Fix:* add "(D.9: a direct corollary of the paper's linear step)".

- **m8. Literature list: one omission.**
  - *Location:* §10.
  - *Problem:* §10 omits the related local result for the *body of
    buoyancy*, which is a different body: "On the Homothety Conjecture for
    the Body of Buoyancy in the Euclidean Plane" (UBC repository, DOI
    10.14288/1.0452427). For each δ it gives ε(δ) local rigidity for the
    buoyancy body near the disc. It is not a flotation result and does not
    affect novelty, but it belongs in the list.

*Not an issue, for the record.* Recomputing c′₁₁ from the *rounded* table
entries gives 4.2245 + 1.5011 + 9.2884/0.91027 = 15.9296, slightly above
the printed 15.9295. The code works with unrounded enclosures, and the
true value is lower anyway: my finer enclosure is 15.6724, and the exact
supremum is 15.6356. So 15.9295 is a valid upper bound.

---

## 1. Lemma D.1 — VALID

I re-read every step of the proof of thm:local(a)/(b) (paper ll. 994–1013)
and its dependencies.

- prop:A uses:
  - (E2), which needs f ∈ C³ because ξ₁ bounds ∂_θΞ;
  - (E3) and (E4), which need f ∈ C⁴, because ∂²_θΞ and ∂²_uΞ contain
    P₂ = ϱ″;
  - lem:identity, which needs h ∈ C³ (stated so in the paper, l. 705);
  - lem:defect, which needs C² (K ∈ 𝒦);
  - lem:stability, which needs C².
- prop:Cprime needs only (SA), (N) and f ∈ C².
- lem:normalise works for any M ≥ 1.
- prop:reform and prop:limit are C⁰ statements.

So C⁴ enters only through (E3) and (E4), exactly as the table on
ll. 128–136 states.

## 2. Lemmas D.2 and D.3 — VALID WITH FIXES (m1)

**Method.** `symbolic_D.py` uses independent jet variables for h, h′, …, h⁽⁶⁾
at β = β₊(θ,u) and at β₂ = β₊(θ,−u). Total derivatives come from the implicit
function theorem applied to the endpoint equations. Each identity is
evaluated in 60 digits at six random admissible points; both endpoint
equations are imposed exactly. All residuals are at most 2·10⁻⁶⁰.

| identity | residual |
|---|---|
| eq:rules: β_u = −1/(PS), β_θ = b/(PS) | 1.6·10⁻⁶¹ |
| ∂_ub = −C/S, ∂²_ub = −1/(PS³) | ≤ 3.1·10⁻⁶¹ |
| D.3(b): ∂³_ub = −(P₁S + 3PC)/(P³S⁵) | 1.9·10⁻⁶⁰ |
| D.3(a): Y + 1 = −U/(PS³) | 2.4·10⁻⁶¹ |
| D.3(b): closed form of W; W ≡ 0 at the disc | 6.4·10⁻⁶¹; exactly 0 |
| D.2(i): ∂_θb = −b∂_ub − u | 0 |
| D.2(ii): ∂_θℓ = −∂_u𝒢 | 4.7·10⁻⁶¹ |
| D.2(iii): ∂_θ𝒢 = −∂_uℋ − uℓ | 1.2·10⁻⁶⁰ |
| §8.3: ∂_θℋ = −∂_u𝒦 − 2u𝒢; ∂²_θ𝒢 = ∂²_u𝒦 + 2𝒢 + 3u∂_u𝒢 | ≤ 8.2·10⁻⁶¹ |
| D.3(c): ∂²_u∂_θ𝒢 = −[W(u) − W(−u)] | 1.9·10⁻⁶⁰ |

**Checked by hand.**

- *Midpoint form D.2(iv).* It is the Leibniz rule plus (ii) and
  𝒢(θ,0) = 0.
- *D.2(v).* It uses u₁/(2λ) = h/2.
- *Formula D.3(d) for 𝓜′ = (Φ_λ − Φ₀)″.* I re-derived it term by term:
  - differentiating D.2(v) gives the three explicit terms and
    J = −(1/(2λ))[∂_θ𝒢(u₁) − u₁∂_u∂_θ𝒢(0)];
  - the Schwarz step needs 𝒢 ∈ C² jointly, which D.3 proves;
  - Taylor's formula for the odd C² function s ↦ ∂_θ𝒢(θ,s), together with
    (c), gives the stated J.
- *Regularity.* W contains P₁ = f′ + f‴ but no P₂, so no fourth derivative
  appears.

**Φ_λ(K) ∈ C³ for h ∈ C³.** This is correct. Φ_λ′ = (h′/2)ℓ(θ,λh) −
𝒢(θ,λh)/(2λ) is a composition of C² maps:

- h′ ∈ C²;
- ℓ and 𝒢 are C² jointly, because β₊ ∈ C²;
- λh ∈ C³.

So Φ_λ′ ∈ C². The accompanying side claim about Φ₀ is false; see m1.

## 3. Lemmas D.4–D.6 — VALID

**Hand checks.**

- *D.4.* Each of the five W-terms is bounded as written, using lem:B1(iv)
  and d₂ ≤ η₀.
- *D.5.* I re-derived the chain:
  - |ℓ(u₁) − ℓ(0)| ≤ ξ₀u₁² and |∂_uℓ(u₁)| ≤ 2ξ₀u₁;
  - |∂_u𝒢(u₁) − ∂_u𝒢(0)| ≤ 2ξ₀d₂u₁, via
    ∂²_u𝒢 = (Y(s) + 1) − (Y(−s) + 1);
  - |J| ≤ λh₊²V₀d₃/2.
- *D.6.*
  - The representation (𝓔 − Ψ₂)(θ) = ¼∫₀^h(h − v)²𝒟(θ,λv)dv holds, since
    ∫(h − v)² = h³/3 and Λ(θ,0) = 2Ξ(θ,0).
  - ∂_uΞ = g(P,P₁,β − θ) (symbolic check above).
  - (Ξ^B)′(s) = g(1,0,arccos s) (exact sympy simplification).
  - The partial derivatives of g agree exactly with sympy.
  - Both points lie in the convex box 𝔅′. This uses |P − 1| ≤ d₂,
    |P₁| ≤ d₃, |C| ≤ C₊ and |s| ≤ u₀ < C₊.
  - The MVT gives c′₁₁d₃, using d₁/S₋ ≤ d₃/S₋.
  - ∫₀^h(h − v)²v dv = h⁴/12, which gives c′₁₁λh⁴d₃/24.
  - The G_B term is the paper's.
  - Twice the sum bounds the oscillation.

**Independent certification** (`intervals_D.py`, mpmath `iv`, 50 digits,
outward rounding). It differs from `code_D` in four ways:

- The lower end A of I_α is certified without any arccos evaluation. A
  float candidate is accepted only if the interval cos(A) exceeds C₊.
- The box is cut into 3000 α-cells × 8 P-cells; `code_D` uses 400 α-cells
  and does not subdivide P.
- The paper's certified table values are used for ξ₁, C_*, C_S and M₄^B.
- M₄^B is also recomputed from 6(1 + 4u₀²)(1 − u₀²)^{−7/2}: the result is
  18.50298 ≤ 18.503 and 33.96473 ≤ 33.965.

| quantity (λ₀ = 2/5) | claimed | my enclosure (upper end) | exact supremum |
|---|---|---|---|
| V₀ | 2.6058 | 2.605717 | — |
| C′_E3 (terms 0.273223, 0.027052, 0.005410, 1.329046) | 1.6348 | 1.634731 | — |
| sup\|∂_Pg\| | 4.2245 | 4.152011 | 4.14166 |
| sup\|∂_{P₁}g\| | 1.5011 | 1.501068 | 1.50107 |
| sup\|∂_αg\| | 9.2884 | 9.120386 | 9.09632 |
| c′₁₁ | 15.9295 | 15.672433 | 15.6356 |
| C′_E4 | 1.7023 | 1.679971 | — |

For λ₀ = ½ the claims are V₀ ≤ 3.0451, C′_E3 ≤ 2.0027, c′₁₁ ≤ 27.9884 and
C′_E4 ≤ 3.1634. Mine are 3.045097, 2.002639, 27.519646 and 3.122757.

The "exact supremum" column is the value at the extremal point P = ϱ₋,
|P₁| = η₀, α = arccos C₊. Each partial derivative is monotone there in P,
in |P₁| and in |C| (for fixed sign), so this is the true supremum. It
confirms that the interval values are conservative.

**Outward rounding and coverage in `code_D`.**

- `_mono` evaluates arccos at the interval endpoints in 60 digits and widens
  by 10⁻³⁵. This is rigorous.
- The cell endpoints are computed in double precision, but consecutive cells
  share bit-identical endpoints, since they come from the same expression.
- The first cell starts at A. The last cell ends within one ulp of B, and
  I_α was widened by 10⁻¹², so I_α is covered.
- P = [ϱ₋.a, ϱ₊.b] and P₁ = [−η₀, η₀] are the full ranges.

## 4. Proposition D.7 — VALID

Each step mirrors prop:A, with λ²d₄ replaced by λd₃:

- *Step 1.* C_*λ²C_E2²d₃² ≤ C_*C_E2²η₀λ₀·λd₃.
- *Step 2.* The three terms of E′₁ are:
  - λ⁴d₃² ≤ λ₀³η₀·λd₃;
  - |F″| = |𝓜′| ≤ C′_E3λd₃;
  - 2d₁F₊λ²C_E2d₃ ≤ 2λ₀F₊C_E2η₀·λd₃.

  Also δ_F ≤ (π/2)C_E2λ₀/F₋·λd₃.
- *Step 3.* 3F₊²osc F ≤ 3F₊²(π/2)C_E2λ₀·λd₃.
- *Step 4.* lem:stability; (N) is used here.

All inputs exist under f ∈ C³: F ∈ C³ by m1, and F ∈ C² is all that
lem:identity needs. The independent chain (λ₀ = 2/5) gives:

| quantity | mine | claimed |
|---|---|---|
| A′₁ | 10.10318 | 10.2369 |
| E′₁ | 1.784196 | 1.7842 |
| δ_max | 0.003247 | — |
| κ₃ | 4.02281 | — |
| A′₂ | 5.279180 | 5.2792 |
| A′₃ | 8.725115 | 8.8036 |
| A′₄ | 12.78149 | 12.8717 |
| **C″_A** | **100.0446** | 100.75 |
| Γ₃ = c′₀/C″_A | ≥ 2.59884·10⁻⁴ | quoted 2.58·10⁻⁴ |

For λ₀ = ½: C″_A ≤ 173.2948 (claimed 174.59), and Γ₃ ≥ 1.25393·10⁻⁴
(quoted 1.244·10⁻⁴).

## 5. Theorems D.8 and D.9 — VALID WITH FIXES (m2)

**Norms.** The paper uses the sum norm ‖f‖_{C^m} = Σ_{j≤m}‖f^{(j)}‖ (l. 97),
so ‖f‖_{C³} = d₃. This convention is consistent with eq:normconst: the
Faà di Bruno and Leibniz constants β_M and L_M are maxima over k of column
sums.

**Normalisation constants.** I implemented eq:normconst independently,
expanding the incomplete Bell polynomials with sympy instead of the
recurrence `code_D` uses.

| constant | mine (at s) | claimed |
|---|---|---|
| C₂ | 46.4925 (s = 1.73) | 46.50 |
| C₃ | 122.2372 (s = 2.284); 122.2377 at my grid optimum s = 2.28 | 122.24 |
| C₄ | 357.5711 | paper 357.6 |

**Monotonicity in η (proved, not only spot-checked).** Fix s. Then:

- W₀/η and W_s/η are power series in ν = 3η with nonnegative coefficients;
- hence M_a/η, M_ϑ/η, α_j/η, x_j, β_M, L_M, A_M/η and m₀/η are
  non-decreasing in η, and so is 1/(1 − m₀).

So the bound at η = 0.01 covers every η ≤ 0.01. My spot checks at
η = 0.008 down to 10⁻⁹ agree.

**λ ↔ D and the closing step.** prop:limit(b) gives λ ≤ π(R/r)²(½ − D) and
½ − D ≤ (2/π)(R/r)²λ, with r = 1 − Γ′ and R = 1 + Γ′; here Γ′ bounds
‖f‖_∞ ≤ ‖f‖_{C^M}. In D.8(b):

- C₃η < C₃γ₃(½ − D) ≤ C₃γ₃(2/π)(R/r)²λ;
- this is at most Γ₃λ if C₃γ₃ ≤ Γ₃(π/2)(r/R)².

In D.9(b) the same step with squares, C₂γ₂ ≤ c′₀(π/2)²(r/R)⁴, gives
d₂ ≤ c′₀λ², and prop:Cprime closes. Throughout, (½ − D) enters only through
η < γ(½ − D)^p and ½ − D < 1/9 (D > 7/18), respectively ½ − D < 0.152.
That is correct.

**Thresholds** (`intervals_D.py`, with C₂ = 46.50 and C₃ = 122.24):

| case | Γ′ (exact) | λ bound | need ≤ have |
|---|---|---|---|
| D.8(b): γ₃ = 3.3·10⁻⁶ | 4.48213·10⁻⁵ | 0.349128 ≤ 2/5 | 4.03392·10⁻⁴ ≤ 4.05193·10⁻⁴ |
| D.9(b): γ₂ = 1.37·10⁻³ | 7.86482·10⁻⁴ | 0.350166 ≤ 2/5 | 6.37050·10⁻² ≤ 6.37501·10⁻² |
| D.8(c): γ₃ = 1.59·10⁻⁶ | 2.95430·10⁻⁵ | 0.477579 ≤ ½ | 1.94362·10⁻⁴ ≤ 1.95384·10⁻⁴ |
| D.9(c): γ₂ = 1.14·10⁻³ | 1.22474·10⁻³ | 0.479867 ≤ ½ | 5.30100·10⁻² ≤ 5.30939·10⁻² |

All four pass. The tightest margin is D.9(b), at 0.07%. In every case
Γ′ ≤ η₀, so (SA) holds, and η < 0.01, so lem:normalise applies. In D.8(a)
the step "Γ₃λ₀ < η₀" holds.

## 6. Lemma D.10 and Proposition D.11 — VALID WITH FIXES (m3, m4, m5)

**Lemma D.10.**

- b(2,2) − m₄ = 0 by exact simplification.
- For (j,l) = (4,6), (2,10), (6,−2), (8,8), (10,−10), the limit
  lim_{λ→0} b(j,l) equals i^j + i^l + i^k jl. For (10,−10) this uses the
  k = 0 rule β₀ in place of sin(kβ₀)/k.
- I derived the quadratic part of Φ₀(1+f) independently, from
  ρ_K = 1 + f − ½f′² + O(f³): it is f·f(·+π/2) − ½f′(·+π/2)². Its
  polarised symbol is i^j + i^l + i^k jl.

The two independent derivations agree. This is a non-trivial check of the
formula for b(j,l), on top of `code_D`'s finite differences.

**Proposition D.11.**

- (i): d₂/d₃ ≤ 2√2(1 + K + K²)/K³ ≤ 3.2/K holds for K ≥ 10.
- (ii) and (iii): the asymptotics hold (see m4 for the missing upper bound).
  The C⁴ value 3/128 at K ≈ 1/λ, and ρ ∝ 1/K above it, are right.
- (iv) is labelled [numerical]. It is consistent with the asymptotics: the
  values 0.0237–0.0240 approach 3/128 ≈ 0.0234.

**"The order λ cannot be improved."** This holds for the inequalities (E3′)
and (E4′), by the single-mode limit in m5 and the paper's rem:m3. It is
not a statement about Proposition D.7 or about C³ methods in general; label
those sentences as heuristic (m5).

## 7. Theorem D.12 — VALID WITH FIXES (m6)

**Labelling.** The labels are honest:

- D.12 is [conditional on (T1) and (T2)];
- (T1) is "[conditional; sketch]", with constants not computed;
- (T2b) is "[conditional; standard, not written]".

**The missing lemma.** (T2a′) is stated as a self-contained estimate on the
explicit functional:

  ‖(Φ_λ(1+f) − Φ_λ(1) − L_λf)‴‖_∞ ≤ C_N(d₃ + d₂/λ)(d₂ + d₁/λ).

It is correctly identified as what is missing beyond (T1) and (T2b).

**Plausibility at the quadratic level.** It is consistent with the symbol
bounds of D.10:

- low × high: k³|b| ≲ l³(1 + |j|/λ);
- high × high: k³|jl|/(|k|λ).

Both fit (d₃ + d₂/λ)(d₂ + d₁/λ).

**Proof structure.** Given (T1) and (T2), the argument is correct, with the
one omission m6:

- splitting by de la Vallée Poussin;
- the Bernstein bound λ²d₄(f_<) ≤ 33κ²d₂, checked:
  3λ² + 9λκ + 27κ² ≤ 32.25κ² for λ ≤ κ/2;
- Bohr–Favard;
- absorption, using D.7 and d₁ ≤ d₂;
- closing with prop:Cprime.

The claim "uniform C³ rigidity" is nowhere asserted as proved.

## 8. Novelty

**ANRSY** (Rev. Un. Mat. Argentina 69 (2026) 93–108;
doi:10.33044/revuma.5089; local text `data/pdf/P144.txt`). Thm 1.1: for
every compact I ⊂ (0,½) there is γ > 0 such that every origin-symmetric K
with (1 − γ)B ⊂ K ⊂ (1 + γ)B, or Banach–Mazur distance below γ, and
K^D = λK with D ∈ I is an ellipse.

- **So C⁰ local rigidity, and hence C² and C³ local rigidity, at any fixed
  D ∈ (0,½) is already known**, with a non-explicit γ(I).
- What is not in ANRSY is any explicit size, or any control as D → ½.
- §10 of constructor D states this correctly ("Neither result contains the
  other").

**Novelty of D.8 and D.9.** The new content is the explicit neighbourhoods,
which shrink only like (½ − D) in C³ and (½ − D)² in C², all the way to
D → ½. The paper's Theorem C4 is uniform in D, but in C⁴.

- D.9 is an immediate corollary of the paper's prop:Cprime (m7).
- D.8 genuinely needs the new C³ expansion step (D.4–D.7).

As far as I can determine, nothing in the literature gives quantitative
local rigidity below C⁴ that remains meaningful as D → ½.

**Searches done for this audit (2026-12-09).**

- Web and arXiv searches on the flotation homothety conjecture, local
  uniqueness near the disc, and densities near ½.
- An open bibliographic citation index lists 4 works citing ANRSY:
  - Zawalski, arXiv:2507.11850;
  - Rodriguez Marcondes–Stancu (2026);
  - "The triangular width of convex bodies in the plane" (2026, a different
    topic);
  - Fish–Ryabogin–Sun–Yaskin, arXiv:2610.10229.

**Findings on the cited and related works.**

- *Zawalski.* Its §3.3, "Limiting cases for centrally symmetric body",
  contains the polar intersection body, BP5 and Radon curves, as §10
  says. It has no quantitative local rigidity.
- *Fish–Ryabogin–Sun–Yaskin.* It exists (submitted 2026-10-07). Thm 5.2
  gives planar ellipses from homothety for an *interval* of δ, and Thm 5.1
  the case n ≥ 3 near δ = vol/2. Neither treats a single density.
- *The buoyancy-body thesis* (m8): related, but a different equation.
- *Werner–Ye.* It treats C³ bodies at a single small δ (density near 0).
  This is the opposite regime and is not a threat.

**The transport identities D.2(i)–(iii).** They are elementary and in the
spirit of X-ray-transform identities. I did not find them stated for
flotation bodies. They are modest but genuine tools, and the document's
claim (a) is phrased appropriately.

**The obstruction D.11.** It is new as far as I can tell. It is correctly
presented as an obstruction to a method, not to the theorem.

**N123 remains open.** It is a global question at a single D. All of
constructor D's results are local.

## Reproduction

```bash
cd targets/flotation-homothety/code_hostile_D
nice -n 10 python3 symbolic_D.py    # about 3 s  -> symbolic_D_output.txt
nice -n 10 python3 intervals_D.py   # about 8 s  -> intervals_D_output.txt
```
