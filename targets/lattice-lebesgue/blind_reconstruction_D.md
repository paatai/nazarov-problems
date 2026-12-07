STATUS: COMPLETE (2026-12-07 ~18:05 UTC) — D1–D7 all VALID (complete independent proofs); numerics (evidence only) in §Numerics.

# Blind reconstruction D (level 1) — target lattice-lebesgue, claims D1–D7

Level 1. Inputs used: `blind_statements_D.md`, `NOTE.md` §§1–5, the tool statements (lines 1–10 only) of `blind_statements_C.md`,
general literature. Not opened: `constructor_A.md`, `constructor_B.md`, `NOTE.md` §6, any audit file, `code_A/`, `code_B/`,
the paper, other agents' blind files. Own code: `code_blindD/` (evidence only).

Notation as in `blind_statements_D.md`. Throughout, h_L(x) := min(1, (8L/(πx))⁴) for x > 0, h_L(0) := 1; this is a decreasing
majorant of β̂(x/L)², since |sin y| ≤ 1 and |sin y/y| ≤ 1. C₀ = MPS constant.

Three facts used repeatedly:

* (F1) Σ_{j∈ℤ} β̂(j/L)² = (16/3) L for every L > 1/4. (Poisson summation applied to φ(x) = L(β*β)(Lx), whose Fourier transform is
  β̂(ξ/L)² ∈ L¹; β*β is supported in [−1/4, 1/4], so Σ_m φ(m) = φ(0) = L∫β² = 16L/3.) Numerically 5.3333·L at L = 8, …, 256.
* (F2) Σ_{j∈ℤ} h_L(|j|) ≤ 1 + 2∫₀^∞ h_L = 1 + (64/(3π)) L ≤ A₀ L for L ≥ 8, with A₀ := 1/8 + 64/(3π) < 6.916.
* (F3) Tail. For r > 0 put T(L₁,L₂,r) := (L₁L₂)^{−1} Σ_{|k| ≥ r} w(k)², w(k) = β̂(k₁/L₁)β̂(k₂/L₂). If |k| ≥ r then |k₁| ≥ r/√2 or
  |k₂| ≥ r/√2; with (F1) for the free coordinate and Σ_{j ≥ x} j^{−4} ≤ x^{−4} + x^{−3}/3,
  T ≤ (16/3)·2(8/π)⁴ (x^{−3}/3 + x^{−4}) (L₁³ + L₂³), x = r/√2, i.e.
  **T(L₁,L₂,r) ≤ 423 (1 + 4.25/r)(L₁³ + L₂³)/r³** (valid for all L_i ≥ 8, r > 0). Numerically (code) the true tail at
  L_i = 3·10⁻³ r is ≈ 3.0·10⁻⁶, against the bound 2.3·10⁻⁵.

## Verdicts

| claim | verdict | constants |
|---|---|---|
| D1 | VALID | K = 4 and ¼ exactly as stated |
| D2 | VALID | 0.1321 and 0.0174 exactly as stated ("half-planes" must mean coordinate half-planes, see remark) |
| D3 | VALID | exactly as stated |
| D4 | VALID | (a) c = 1.2·10⁻³, (b) c = 7·10⁻⁴ for all 0 < ε ≤ 1, (c) works for ε₁ up to ≈ 5·10⁻⁶ |
| D5 | VALID | stated constants 3·10⁻³ and 3.6·10⁻⁵ reproduced |
| D6 | VALID | — |
| D7 | VALID | cubic case proved; my bound C₀²[½ln²(N^{2/3}/(624Λ⁵)) − 0.87], i.e. (2/9 − o(1))C₀² ln² N; implies the stated (C₀²/12)ln²(N^{2/3}/(1344Λ²)) for N ≥ N₀(α), but 1344 and 1/12 themselves not re-derived |

No claim was found false. Comparison with the written proofs is not possible under the blindness rule (constructor_B.md not
opened); the coordinator should compare the mechanisms recorded in the final section.

---

## D1 (multiscale localization) — VALID

**General form.** Let F ∈ L¹(𝕋²). For a.e. t, |F*ν_i(t)| ≤ ∫|F(t−u)| d|ν_i|(u) ≤ ∫|F(t−u)| dμ_i(u). By Tonelli and the substitution
x = t − u (Haar measure is translation invariant),

∫_{D_i} |F*ν_i| ≤ ∫∫ 1_{D_i}(x+u) |F(x)| dx dμ_i(u) = ∫ |F(x)| μ_i({u : x + u ∈ D_i}) dx.

(Measurability: if D_i is Borel the integrand is Borel on 𝕋²×𝕋²; a Lebesgue-null modification Z ⊂ Z' (Z' Borel null) of D_i changes it
only on {(x,u) : x + u ∈ Z'}, which has product measure ∫|Z' − u| dμ_i(u) = 0.) Since μ_i(𝕋² \ supp μ_i) = 0,
μ_i({u : x + u ∈ D_i}) ≤ 1 if some u ∈ supp μ_i has x + u ∈ D_i, i.e. if x ∈ D_i − supp μ_i, and = 0 otherwise. Summing over i
(monotone convergence for countably many i): Σ_i ∫_{D_i}|F*ν_i| ≤ ∫ |F| Σ_i 1_{D_i − supp μ_i} ≤ K‖F‖₁. (No measurability of
D_i − supp μ_i is needed; only the pointwise bound.) ∎

**Dyadic form.** Take F = F_f, ν_{a,b}(du) = e(v_{a,b}·u) μ_{a,b}(du), so |ν_{a,b}| = μ_{a,b}. Since μ̂_{a,b}(n) = ∫e(−n·u)dμ_{a,b} =
β̂(n₁/L₁)β̂(n₂/L₂) = w_{a,b}(n) (Poisson: ρ_L(s) = Σ_j β̂(j/L)e(js)),

F_f * ν_{a,b}(t) = Σ_k f(k) e(k·t) μ̂_{a,b}(k − v_{a,b}) = Σ_k f(k) w_{a,b}(k − v_{a,b}) e(k·t)

(absolutely convergent, f ∈ ℓ¹, |w| ≤ 1). supp ρ_{2^a} = {‖s‖ ≤ 2^{−a−3}}, so S_a − supp ρ_{2^a} ⊂ {(3/8)2^{−a} ≤ ‖s‖ < (9/8)2^{−a}}.
For fixed s ∈ 𝕋 the admissible a satisfy 2^{−a} ∈ ((8/9)‖s‖, (8/3)‖s‖] (none if s = 0), a half-open interval of ratio 3 < 4,
which contains at most two powers of 2. As D_{a,b} − supp μ_{a,b} = (S_a − supp ρ_{L₁}) × (S_b − supp ρ_{L₂}),
Σ_{a,b} 1_{D_{a,b} − supp μ_{a,b}} ≤ 2·2 = 4. The general form with K = 4 gives the claim with the factor ¼. ∎

## D2 (quadrant model) — VALID, stated constants reproduced

Write c_j = β̂(j/L) (even, real, c₀ = 1, Σ|c_j| < ∞). Since ρ_L(s) = Σ_j c_j e(js),
Re g_L(s) = c₀ + Σ_{j≥1} c_j cos 2πjs = ½ + ½ρ_L(s). For ‖s‖ ≥ 1/(2L) > 1/(8L), ρ_L(s) = 0, so **Re g_L = ½** there.

Im g_L(s) = Σ_{j≥1} c_j sin 2πjs = ½ ρ̃_L(s), where ρ̃ is the conjugate function, ρ̃(s) = p.v.∫ρ(u) cot π(s−u) du (the multiplier
−i sgn j of the kernel cot πv). For s ∈ [1/(2L), 1/L) and u ∈ supp ρ_L = [−1/(8L), 1/(8L)] we have s − u ∈ [3/(8L), 9/(8L)] ⊂ (0, 9/64]
(L ≥ 8), no principal value is needed, cot π(·) is positive and decreasing there, and ρ_L is a probability density, so

Im g_L(s) ≥ ½ cot(9π/(8L)) = (4/(9π)) · x cot x · L, x = 9π/(8L).

x cot x is decreasing on (0, π/2) (derivative (sin x cos x − x)/sin²x < 0), so the worst case is L = 8:
½cot(9π/64)/8 = 0.132145… ≥ 0.1321. Hence Im g_L ≥ 0.1321 L on [1/(2L), 1/L), and by oddness Im g_L ≤ −0.1321 L on
(−1/L, −1/(2L)]. (Numerically the true minimum of |Im g_L|/L on the set is 0.1515 at L = 8 and → 1/(2π) = 0.1592.)

Quadrant: for k ∈ S(v,σ) write k − v = (σ₁j₁, σ₂j₂), j_i ≥ 0; w(k − v) = β̂(j₁/L₁)β̂(j₂/L₂) (β̂ even), so
Σ_{k∈S(v,σ)} w(k−v)e(k·t) = e(v·t) g_{L₁}(σ₁t₁) g_{L₂}(σ₂t₂). With L₁ = 2^a, |S_a| = 2^{−a} = 1/L₁ and |g_{L₁}| ≥ 0.1321 L₁ on S_a
(S_a symmetric), ∫_{D_{a,b}} |…| = ∫_{S_a}|g_{L₁}| ∫_{S_b}|g_{L₂}| ≥ 0.1321² = 0.017450… ≥ 0.0174 for a, b ≥ 3. (Numerically the
integral is ≈ 0.050.)

Full plane: the sum is e(v·t)ρ_{L₁}(t₁)ρ_{L₂}(t₂) = 0 on D_{a,b}. Coordinate half-plane {σ₁(k₁ − c) ≥ 0} (any integer offset c;
likewise in k₂): the sum factors as (one-sided series in t₁)·e(v₂t₂)ρ_{L₂}(t₂) = 0 on D_{a,b}. ∎

*Remark (precision, not an error).* "Half-planes" has to mean coordinate half-planes. For a slanted lattice half-plane the windowed sum
is not 0 on D_{a,b}: e.g. for H = {k₁ + k₂ ≥ 0}, a = b, at t = (s,s), Σ_{k∈H} w(k)e(k·t) = Σ_{n≥0} (c*c)_n e(ns), whose real part is
½(c*c)₀ = ½Σ_j β̂(j/L)² = 8L/3 by (F1); by continuity the integral over D_{a,a} is positive.

## D3 (perturbation theorem) — VALID, stated constants

Apply D1 (dyadic form) to f = 1_R and drop the pairs not in P (all terms are ≥ 0). For (a,b) ∈ P write S = S_{a,b}, v = v_{a,b},
w = w_{a,b}. As Σ_k w(k) < ∞, Σ_{k∈R} w(k−v)e(k·t) = Σ_{k∈S} w(k−v)e(k·t) + Σ_k (1_R − 1_S)(k) w(k−v) e(k·t). By D2 the first term
has ∫_{D_{a,b}} ≥ 0.0174. By Cauchy–Schwarz on D_{a,b} (|D_{a,b}| = 1/(L₁L₂)) and Parseval, using |1_R − 1_S| = 1_{R△S},

∫_{D_{a,b}} |Σ_k (1_R − 1_S)(k)w(k−v)e(k·t)| dt ≤ (L₁L₂)^{−1/2} (Σ_{k∈R△S} w(k−v)²)^{1/2} = δ_{a,b}(R△S, v)^{1/2}.

So ∫_{D_{a,b}}|F_R * ν_{a,b}| ≥ [0.0174 − δ^{1/2}]₊ (it is also ≥ 0), and D1 gives ‖R‖ ≥ ¼ Σ_{(a,b)∈P}[0.0174 − δ^{1/2}]₊. ∎

## D4 (consequences) — VALID

Common step. For (a,b) with a, b ≥ 3 put E' = R △ S(v,σ) and split E' = (E' ∩ B(v,r)) ∪ (E' \ B(v,r)); δ is additive and monotone in
the set, and δ_{a,b}(E' \ B(v,r), v) ≤ T(L₁,L₂,r). Whenever δ_{a,b}(E', v) ≤ 7.5·10⁻⁵ the (a,b)-term of D3 is
≥ ¼(0.0174 − 0.00866) > 0.00218.

**(a)** Here E' ∩ B(v,r) = ∅. Take the pairs with 8 ≤ 2^a, 2^b ≤ κr, κ = 4·10⁻³ (non-empty only if r ≥ 2000). By (F3),
δ ≤ T ≤ 423·2κ³(1 + 4.25/2000) < 5.5·10⁻⁵, so each term is ≥ ¼(0.0174 − 0.0075) > 0.0024, and there are (⌊log₂ κr⌋ − 2)² ≥
(log₂ r − 11)² such pairs. Hence ‖R‖ ≥ 0.0024 (log₂ r − 11)² ≥ 0.0006 log₂² r ≥ 1.2·10⁻³ ln² r for log₂ r ≥ 22. The constant is
absolute and C₀ does not enter. ∎

**(b)** Let E' ∩ B(v,r) ⊂ ℓ₁ ∪ … ∪ ℓ_m, 0 < ε ≤ 1, m ≤ r^{1−ε}. (For ε > 1 the hypothesis forces m = 0 and the claimed bound
c ε² ln² r cannot hold uniformly in ε, so 0 < ε ≤ 1 is the meaningful range.)

*Lines.* For a line ℓ: if ℓ ∩ ℤ² has ≤ 1 point, Σ_{ℓ∩ℤ²} w(k−v)² ≤ 1. Otherwise ℓ ∩ ℤ² = {k₀ + jd}, d primitive. If d is horizontal, the
k₁ run through all of ℤ once and β̂(·/L₂)² ≤ 1, so the sum is ≤ Σ_n β̂(n/L₁)² = 16L₁/3 by (F1); symmetrically ≤ 16L₂/3 if vertical;
if d₁d₂ ≠ 0 both coordinates are injective along ℓ, so the sum is ≤ (16/3)min(L₁,L₂). In all cases
δ_{a,b}(ℓ ∩ ℤ², v) ≤ (16/3)/min(L₁,L₂).

So δ_{a,b}(E', v) ≤ (16/3)m/min(L₁,L₂) + T(L₁,L₂,r) ≤ 3·10⁻⁵ + 4.5·10⁻⁵ whenever max(8, 1.78·10⁵·m) ≤ 2^a, 2^b ≤ κ'r with
κ' = 3.7·10⁻³ (T ≤ 423·2κ'³·1.01 < 4.5·10⁻⁵). The number of such pairs is ≥ (log₂(κ'r/max(8, 1.78·10⁵ m)) − 1)²₊ ≥ (ε log₂ r − 27)²₊
(m ≤ r^{1−ε}; for m = 0 use the lower limit 8). If ε log₂ r ≥ 54 this is ≥ (ε log₂ r)²/4 and
‖R‖ ≥ 0.00218·(ε log₂ r)²/4 ≥ 1.1·10⁻³ ε² ln² r.

If ε log₂ r < 54 then ε² ln² r < (54 ln 2)² < 1401, and it suffices that ‖R‖ ≥ 1, i.e. R ≠ ∅ (‖R‖ ≥ |1̂_R(k)| = 1 for k ∈ R). If m = 0,
v ∈ S ∩ B ⊂ R. Suppose m ≥ 1 and R = ∅. Then E' ∩ B = S ∩ B, which (wlog σ = (+,+), v = 0, by a reflection in GL₂(ℤ)) is the down-set Q = {(i,j) ∈ ℤ²_{≥0} : (i,j) ∈ B(0,r)},
whose row j has λ_j ≥ √(r² − j²) points (j ≤ r) and which has ≥ r non-empty rows. If m lines cover Q, let J be the first row whose
horizontal line is not among them. If there is no such non-empty row, m ≥ #rows ≥ r. Otherwise rows 0, …, J−1 use J horizontal lines and
each of the λ_J points of row J needs its own non-horizontal line, so m ≥ J + √(r² − J²) ≥ r. Either way m ≥ r > r^{1−ε}, a
contradiction. Hence **‖R‖ ≥ 7·10⁻⁴ ε² ln² r for all r ≥ 2 and 0 < ε ≤ 1**, with absolute constants; r₀ need not depend on ε. ∎

**(c)** Let E = E' ∩ B(v,r) satisfy #(E ∩ (v + [−ℓ₁,ℓ₁]×[−ℓ₂,ℓ₂])) ≤ ε₁(2ℓ₁+1)(2ℓ₂+1). With H_i(ℓ) := h_{L_i}(ℓ) (decreasing in
ℓ ∈ ℤ_{≥0}, → 0) and ΔH_i(ℓ) = H_i(ℓ) − H_i(ℓ+1) ≥ 0, write H₁(|x₁|)H₂(|x₂|) = Σ_{ℓ₁≥|x₁|, ℓ₂≥|x₂|} ΔH₁(ℓ₁)ΔH₂(ℓ₂). Then (summation by parts)

Σ_{k∈E} w(k−v)² ≤ Σ_{ℓ₁,ℓ₂≥0} ΔH₁(ℓ₁)ΔH₂(ℓ₂) #(E ∩ (v + box(ℓ₁,ℓ₂))) ≤ ε₁ Π_i Σ_{ℓ≥0}ΔH_i(ℓ)(2ℓ+1) = ε₁ Π_i Σ_{j∈ℤ}H_i(|j|) ≤ ε₁A₀²L₁L₂

by (F2). So δ(E, v) ≤ 47.9 ε₁ ≤ 3.36·10⁻⁵ for ε₁ ≤ 7·10⁻⁷. With κ'' = 3.4·10⁻³, T < 3.4·10⁻⁵ for 2^a, 2^b ≤ κ''r, so
δ(E', v) < 6.8·10⁻⁵ and each term is ≥ ¼(0.0174 − 0.00825) > 0.0022; there are ≥ (log₂ r − 11.3)² such pairs, so
‖R‖ ≥ 0.0022(log₂ r − 11.3)² ≥ c ln² r (e.g. c = 10⁻³ for log₂ r ≥ 24). The same argument works for any ε₁ < (0.0174² − T)/A₀²,
about 5·10⁻⁶; 7·10⁻⁷ is comfortably inside. ∎

## D5 (necessary structure of a counterexample) — VALID, stated constants reproduced

Let v be a corner of Q_N and σ the sign vector pointing into Q_N (v = (0,0), σ = (+,+); v = (N−1,0), σ = (−,+); etc.), S = S(v,σ).
If k ∈ S and |k − v| < N then |k_i − v_i| < N, so k ∈ Q_N: S ∩ B(v,N) ⊂ Q_N ⊂ R_N. Hence (R_N △ S) ∩ B(v,N) = (R_N \ S) ∩ B(v,N) ⊂
R_N \ Q_N, and δ_{a,b}(R_N △ S, v) ≤ δ_{a,b}(R_N \ Q_N, v) + T(L₁,L₂,N). For 8 ≤ 2^a, 2^b ≤ 3·10⁻³N (so N ≥ 2667), (F3) gives
T ≤ 423·2·(3·10⁻³)³(1 + 4.25/2667) < 2.29·10⁻⁵. Call (a,b) *bad* if δ_{a,b}(R_N \ Q_N, v) < 3.6·10⁻⁵. For a bad pair,
δ(R_N △ S, v)^{1/2} < (5.89·10⁻⁵)^{1/2} < 0.00768, so its D3-term is ≥ ¼(0.0174 − 0.00768) > 0.00243. D3 with P = bad pairs gives
#bad ≤ ‖R_N‖/0.00243 < 412‖R_N‖ = o(ln² N). (R_N ⊂ [−CN, CN]² is not needed.) The threshold 3.6·10⁻⁵ could be raised to about
2.8·10⁻⁴ with the same proof. ∎

## D6 (fractional relaxation is false) — VALID

f_N = 1 on Q_N (k/N ∈ [0,1]²), 0 ≤ f_N ≤ 1, and f_N(k) ≠ 0 ⇒ k/N ∈ (−C,C)². Poisson summation for the Schwartz function x ↦ θ(x/N):
F_{f_N}(t) = Σ_k θ(k/N)e(k·t) = Σ_{m∈ℤ²} N²θ̂(N(m − t)) (θ̂(ξ) = ∫θ(x)e(−x·ξ)dx). Hence
‖f_N‖_W ≤ ∫_{𝕋²} Σ_m N²|θ̂(N(m−t))| dt = ∫_{ℝ²} N²|θ̂(Nξ)| dξ = ‖θ̂‖_{L¹(ℝ²)} < ∞, independent of N. (Such θ exist for every C > 1,
e.g. θ = 1_{[−η,1+η]²} * φ_η with a mollifier φ_η and η small.) ∎

## D7 (quasi-periodic dithering) — VALID (my constant: (2/9 − o(1))C₀² ln² N, absolute; implies the stated form for N ≥ N₀(α))

Hypothesis (H): ‖q·α‖ ≥ c_α|q|^{−2} for q ∈ ℤ² \ {0} (|·| Euclidean, |·|_∞ the max norm). Λ := max(1, (2/c_α)^{2/3}).
B_N := [−N/2, 3N/2)², B̄_N its closure.

**Step 0 (cubic irrationals satisfy (H)).** Let θ be real cubic with minimal polynomial a₃x³ + a₂x² + a₁x + a₀ ∈ ℤ[x] (a₃ ≥ 1),
conjugates θ = θ₁, θ₂, θ₃, and K = ℚ(θ). For q ≠ 0 let p be the integer nearest to q₁θ + q₂θ², γ_j := q₂θ_j² + q₁θ_j − p.
γ₁ ≠ 0 because 1, θ, θ² are ℚ-linearly independent. a₃θ is an algebraic integer (root of x³ + a₂x² + a₁a₃x + a₀a₃²), hence so is
a₃²γ₁ = q₂(a₃θ)² + a₃q₁(a₃θ) − a₃²p, and its K/ℚ-conjugates are a₃²γ_j. Its norm a₃⁶γ₁γ₂γ₃ is a non-zero rational integer, so
|γ₁| ≥ a₃^{−6}/(|γ₂||γ₃|). Since |p| ≤ |q|(|θ| + θ²) + ½, |γ_j| ≤ B_θ|q| with B_θ := max_j(|θ_j| + |θ_j|²) + |θ| + θ² + ½.
Hence ‖q·(θ,θ²)‖ = |γ₁| ≥ a₃^{−6}B_θ^{−2}|q|^{−2}. (For θ = 2^{1/3}: c_α ≥ 1/B_θ² = 0.0261; numerically the minimum of
‖q·α‖|q|² over 0 < |q|_∞ ≤ 2000 is 0.1056, attained at q = (5, 8).)

**Step 1 (Lemma M, Minkowski II).** For every T ≥ 1 there are linearly independent u, u' ∈ ℤ² and p, p' ∈ ℤ with
|u|_∞, |u'|_∞ ≤ ΛT, |ε₁| := |u·α − p| ≤ ΛT^{−2}, |ε₂| := |u'·α − p'| ≤ ΛT^{−2}, and D := |det(u,u')| ≥ T²/(3Λ).

*Proof.* L := {(k, k·α − p) : (k,p) ∈ ℤ²×ℤ} = Mℤ³ with det M = −1, so L has covolume 1. C_T := {(x,y) ∈ ℝ²×ℝ : |x|_∞ ≤ T, |y| ≤ T^{−2}}
is convex, symmetric, of volume 8. Minkowski's second theorem: λ₁λ₂λ₃·8 ≤ 2³·1, i.e. λ₁λ₂λ₃ ≤ 1. If 0 ≠ (k, k·α − p) ∈ λC_T: for k = 0,
p ≠ 0 forces λ ≥ T² ≥ 1; for k ≠ 0, λT^{−2} ≥ ‖k·α‖ ≥ c_α|k|^{−2} ≥ c_α/(2|k|_∞²) ≥ c_α/(2λ²T²), so λ³ ≥ c_α/2. Hence
λ₁ ≥ min(1, (c_α/2)^{1/3}) and λ₃ ≤ (λ₁λ₂)^{−1} ≤ λ₁^{−2} ≤ Λ. Take independent v_i = (k_i, y_i) ∈ λ_iC_T ∩ L, i = 1,2,3; then
|k_i|_∞ ≤ ΛT, |y_i| ≤ ΛT^{−2}. det(v₁,v₂,v₃) = det M · (non-zero integer), so 1 ≤ |det(v₁,v₂,v₃)| = |y₁det(k₂,k₃) − y₂det(k₁,k₃) +
y₃det(k₁,k₂)| ≤ 3ΛT^{−2} max|det(k_j,k_l)|. Let (u,u') be a pair with |det(u,u')| maximal: D ≥ T²/(3Λ) > 0. ∎

**Step 2 (one coset sees an affine phase).** Let U = (u u'), Γ = Uℤ² (index D), ε = (ε₁,ε₂). adj U = ((u'₂, −u'₁), (−u₂, u₁)), so
|U^{−1}w|_∞ ≤ 2ΛT|w|_∞/D. For a' ∈ ℤ² and real x with a' + Ux ∈ B̄_N and a' ∈ B̄_N: |Ux|_∞ ≤ 2N, so |x|_∞ ≤ 4ΛTN/D ≤ 12Λ²N/T and
|x·ε| ≤ 2·(12Λ²N/T)·ΛT^{−2} = 24Λ³N/T³. For m ∈ ℤ²: (a' + Um)·α = a'·α + m₁p + m₂p' + m·ε ≡ {a'·α} + m·ε (mod 1).

Now fix **T := Λ(96N)^{1/3}**, so |x·ε| ≤ ¼ on X := {x : a' + Ux ∈ B̄_N}. Choose a' ∈ Q_N with {a'·α} ∈ [¼, ½]: by pigeonhole there is
q ∈ {1,…,4} with δ := ‖qα₁‖ < ¼, and δ ≥ c_α/16 by (H) with q = (q,0); stepping by ±δ, some n ≤ 8/c_α + 1 has {nqα₁} ∈ [¼, ½], so
a' = (nq, 0) works once N > 32/c_α + 4. Put ℓ(x) := {a'·α} + x·ε. Then **ℓ(X) ⊂ [0, ¾]**, and for m ∈ ℤ² with a' + Um ∈ B_N,
{(a' + Um)·α} = ℓ(m) exactly (no wrap-around).

**Step 3 (the coset set is convex).** Let R' := {m ∈ ℤ² : a' + Um ∈ R_N}. For such m, since 0 ≤ ℓ(m) < 1:
{(a'+Um)·α} < ϑ(a'+Um) ⟺ ℓ(m) < min(1, φ(a'+Um)) (if φ ≤ 0 both sides are false because ℓ ≥ 0). Hence R' = ℤ² ∩ K with

K := {x ∈ ℝ² : a' + Ux ∈ B_N, ψ(x) > 0}, ψ(x) := min(1, φ(a' + Ux)) − ℓ(x).

ψ is concave (min of concave functions composed with an affine map, minus an affine function), so K is convex. With
P := {x : a' + Ux ∈ [0, N−1]²}: on P, φ ≥ 1 and ℓ ≤ ¾, so ψ ≥ ¼ > 0. Thus **P ⊂ K ⊂ X**.

**Step 4 (Lemma Y: uniform convex bound from Hanson + MPS).** *Let K ⊂ ℝ² be convex with B(z,ρ) ⊂ K ⊂ B̄(z,Rρ), R ≥ 1, and A = ℤ² ∩ K
finite. Then ‖A‖ ≥ C₀² Σ_{i=2}^{I} ln₊(2(i−1)/R)/i with I = ⌊ρ − R⌋, and so ‖A‖ ≥ C₀²[½ ln²((ρ − R)/R) − 0.87] when
ρ − R ≥ (e+1)R.*

*Proof.* Let p ∈ K̄ minimize the first coordinate; z₁ − p₁ ∈ [ρ, Rρ]. For integer j ∈ (p₁, z₁] put λ = (j − p₁)/(z₁ − p₁) ∈ (0,1].
Since p ∈ K̄ and B(z,ρ) ⊂ int K, (1−λ)p + λB(z,ρ) = B(p + λ(z−p), λρ) ⊂ K; its centre has first coordinate j, so the column
C_j = {y : (j,y) ∈ A} is an integer interval containing an open interval of length 2λρ ≥ 2(j − p₁)/R, hence |C_j| ≥ 2(j − p₁)/R − 1.
All integers j ∈ [p₁ + R, z₁] (at least ⌊ρ − R⌋ of them) give non-empty columns. Let j₁ < j₂ < … be the non-empty columns
(j₁ ≥ p₁); then j_i ≥ p₁ + i − 1, and j_i ≤ z₁ for i ≤ I. Hanson's weighted fibre inequality and MPS
(‖C‖ ≥ C₀Σ_{l≤|C|}1/l ≥ C₀ ln(1 + |C|)) give ‖A‖ ≥ C₀ Σ_i ‖C_{j_i}‖/i ≥ C₀² Σ_{i=2}^{I} ln₊(2(i−1)/R)/i. For i ≥ 2, 2(i−1) ≥ i;
g(x) = ln(x/R)/x decreases on [eR, ∞), so Σ_{i=⌈eR⌉}^{I} g(i) ≥ ∫_{eR+1}^{I+1} g = ½[ln²((I+1)/R) − ln²(e + 1/R)] and
½ln²(e+1) < 0.87. ∎

(This replaces Yudin's theorem; no uniformity statement from the literature is needed.)

**Step 5 (geometry of P and X).** P is the parallelogram U^{−1}([0,N−1]² − a'), with edges (N−1)U^{−1}e_i of Euclidean length
≤ (N−1)√2ΛT/D and area (N−1)²/D, so both its widths are ≥ (N−1)/(√2ΛT), and B(z, ρ) ⊂ P for its centre z and
**ρ = (N−1)/(2√2ΛT)**. For x ∈ X, x − z = U^{−1}(y − c) with y ∈ B̄_N, c = ((N−1)/2, (N−1)/2), |y − c|_∞ ≤ N + ½, so
|x − z| ≤ √2·2ΛT(N+½)/D ≤ 6√2Λ²(N+½)/T =: Rρ, i.e. **R = 24Λ³(N+½)/(N−1)** (≤ 25Λ³ for N ≥ 38).
Note that D cancels in ρ, and D large (Step 1) is exactly what makes the phase variation and R small.

**Step 6 (conclusion).** By coset restriction and the coset identity (tools),
‖R_N‖ ≥ ‖R_N ∩ (a' + Γ)‖ = ‖R'‖. By Lemma Y with Steps 3 and 5, and ρ/R = (N−1)²/(48√2·96^{1/3}Λ⁵N^{1/3}(N+½)) ≥ N^{2/3}/(312Λ⁵)
for N ≥ 1000:

**‖R_N‖ ≥ C₀² [½ ln²(N^{2/3}/(624Λ⁵)) − 0.87]** for N ≥ N₀(α)

(N₀ such that a' exists, N^{2/3} ≥ 624(e+2)Λ⁵, N ≥ 1000). Hence ‖R_N‖ ≥ (2/9 − o(1)) C₀² ln² N, with an absolute constant; α enters only
through N₀. Comparison with the stated bound: with x = ln N^{2/3} and a = ln(624Λ⁵), for x ≥ 2a + 2 one has
½(x − a)² − 0.87 ≥ x²/8 + x/2 − 0.37 ≥ x²/12 ≥ (1/12)ln²(N^{2/3}/(1344Λ²)), so the stated (C₀²/12)ln²(N^{2/3}/(1344Λ²)) follows for
N ≥ max(N₀, e³(624Λ⁵)³). I did not reproduce the specific numbers 1344 and 1/12 (my leading constant 2/9 is larger, my Λ-power inside
the logarithm is worse), but the claim as stated (some c(α) > 0, N ≥ N₀(α)) is proved. ∎

*Mechanism in one line.* On a coset of the rank-2 "Bohr lattice" Γ given by Minkowski's second theorem at scale T ≍ N^{1/3}, the
phase k·α is affine with total variation ≤ ¼, so the dithered set becomes the lattice-point set of a convex body containing a
parallelogram of inradius ≍ N^{2/3} (with Λ-bounded eccentricity), and Hanson + MPS give ln² of that inradius.

*Remarks.* (i) Step 2 needs a coset whose phase does not wrap around 0 mod 1. Choosing a' with {a'·α} ∈ [¼, ½] and variation ≤ ¼
settles this; with a wrap the coset set would be a union of two convex sets separated by a line, and Lemma Y would not apply
directly. (ii) The bound is asymptotic only: with the proven c_α for θ = 2^{1/3} it becomes positive only for astronomically large N
(N^{2/3} ≫ 624Λ⁵). This does not affect the claim, which only asks for N ≥ N₀(α). (iii) Only (H) is used, not the specific cubic
structure; Schmidt's subspace theorem and Yudin's theorem are not needed.

---

## Numerics (evidence only; code in `code_blindD/`, outputs reproduced here)

`check_constants.py` (double precision; Im g_L via mpmath quadrature of ½∫ρ_L(u)cot π(s−u)du, cross-checked against the series to
≤ 7·10⁻⁸):
* Re g_L − ½ = O(10⁻¹¹) on [1/(2L), 1/L) (L = 8, 16). min |Im g_L|/L on the set: 0.1515 (L = 8), 0.1525 (8.5), 0.1557 (11.3),
  0.1577 (16), 0.1596 (64), 0.15977 (10⁴). Proven lower bound ½cot(9π/64)/8 = 0.132145.
* ∫_{S}|g_L| ≈ 0.2245 (L = 8) … 0.2215 (L ≥ 64), so the windowed-quadrant integral is ≈ 0.049–0.050 (≥ 0.0174, as claimed).
* Σ_j β̂(j/L)²/L = 5.3333 = 16/3 (L = 8, …, 256), as (F1) says; majorant sum Σ h_L/L = 6.789…6.791 ≤ A₀.
* Tails T(L₁,L₂,r) at max L_i/r = 3·10⁻³: 1.5·10⁻⁶ to 3.0·10⁻⁶, against the (F3) bounds 1.5·10⁻⁵ to 3.0·10⁻⁵.

`check_D7.py` (θ = 2^{1/3}, mpmath with 60 digits, LLL plus enumeration for the successive minima of C_T): numerical c_α ≈ 0.1056,
attained at q = (5,8), so Λ ≈ 7.1. For N = 10⁶, 10⁹, 10¹², 10¹⁵ (T = Λ(96N)^{1/3}): λ₁λ₂λ₃ ∈ [0.40, 0.75] (Minkowski: between 1/6
and 1), |u|_∞/(ΛT) ≤ 0.15, |ε_i|T²/Λ ≤ 0.12, D/(T²/(3Λ)) ∈ [15, 28], phase variation V ≤ 10⁻⁴ (≤ ¼ needed). All Lemma M/Step 2
inequalities hold with room.

`check_D7_coset.py` (N = 10⁶, φ = min of the four affine ramps 1 + x₁/W, …, W = N/4): the chosen coset (u = (−881,−2809),
u' = (−3175,2028), D = 10 705 243, a' = (1,0)) has 373 645 points in B_N, its phase lies in [0.25988, 0.25993] (no wrap), and the
coset set R' has 175 335 points. All 665 columns are intervals, and no lattice point of conv(R') is missing from R', so R' is
lattice-convex, as Step 3 says. (The ln² bound itself cannot be tested at accessible N.)

---

## Key ideas (for the coordinator)

* D1: the triangle inequality |F*ν| ≤ |F|*μ, then Tonelli; the dyadic shells enlarged by the window supports overlap at most 2×2 times.
* D2: Re g_L = ½ + ½ρ_L. Im g_L = ½(conjugate function of ρ_L) = ½∫ρ_L cot π(s−u), and cot is monotone on [3/(8L), 9/(8L)].
* D3: D1 plus the D2 quadrant model; the error term is bounded by Cauchy–Schwarz on D_{a,b} and Parseval.
* D4: tail bound (F3) for the far field; (F1) shows a lattice line costs O(1/min L); summation by parts with a monotone majorant for
  sparse sets; R ≠ ∅ (row-covering argument) handles the small-ε ln r regime.
* D5: at a corner, S ∩ B(v,N) ⊂ Q_N, then D3 and counting.
* D6: Poisson summation, ‖f_N‖_W ≤ ‖θ̂‖_{L¹}.
* D7: the norm argument in ℚ(θ) gives (H). Minkowski II at scale T ≍ N^{1/3} gives a sublattice of index ≳ T² on which the phase is
  affine with small variation, so one coset is a convex lattice set. A uniform Yudin-type bound (Hanson + MPS on columns, with a cone
  from the leftmost point) then gives ‖R_N‖ ≥ (2/9 − o(1))C₀² ln² N.
