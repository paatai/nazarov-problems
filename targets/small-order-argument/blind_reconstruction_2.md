# Blind reconstruction 2 — Proposition 3.4 (sharpness of the per-circle bound)

Role: blind reconstructor, **level 1** (given only the hypotheses and the claimed conclusion; read `targets/ROLES.md` and
`NOTE.md` §§1–3 only; did not open the paper folder, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`,
`AUDIT.md` or any code in this folder). Scratch work in `/tmp/br2/`.

Status: **complete — verdict VALID** (see §3). The limit is in fact exact: lim_{d→0} X_d(1) = 2/(2+μ), approached from above.

## 0. Claim audited (as given to me)

Let m, M, L ≥ 1 be integers with (L−1)M < m − 1/2, v := m + M/2, θ_j := π((2L−1)j + 1)/v (1 ≤ j ≤ M), and for
0 < d < 1/2, f_d(z) := z^m ∏_{j=1}^M (1 − z/((1−d)e^{iθ_j})). With X(s) := inf_{|Ω|>0} |{θ : arg f(se^{iθ}) ∈ Ω}|/|Ω| and
μ := M/m: liminf_{d→0+} (1 − X_d(1)) ≥ μ/(2+μ).

## 1. Reconstruction (independent, from the statement only)

Notation: r := 1 − d ∈ (1/2, 1), a_j := r e^{iθ_j}, 𝕋 := ℝ/2πℤ, ⟨x⟩ := x mod 2π ∈ [0, 2π).
P_r(t) := (1 − r²)/(1 − 2r cos t + r²) = d(2−d)/(d² + 4r sin²(t/2)) (Poisson kernel, ∫_𝕋 P_r = 2π).
The zeros of f_d are 0 (order m) and a_j, |a_j| = r < 1, so f_d ≠ 0 on |z| = 1 and Φ_d(θ) := arg f_d(e^{iθ}) ∈ 𝕋 is a
smooth map 𝕋 → 𝕋; F_d : ℝ → ℝ denotes a continuous lift.

### 1.1 Derivative (Lemma 1) [proved]
F_d′(θ) = Re(z f_d′(z)/f_d(z))|_{z=e^{iθ}} = m + Σ_j Re(z/(z − a_j)). For a = re^{iφ}, τ = θ − φ:
Re(z/(z−a)) = Re 1/(1 − re^{−iτ}) = (1 − r cos τ)/(1 − 2r cos τ + r²) = 1/2 + P_r(τ)/2
(because 2(1 − r cos τ) − (1 − 2r cos τ + r²) = 1 − r²). Hence

  **F_d′(θ) = v + ½ Σ_j P_r(θ − θ_j) ≥ v > 0,  v = m + M/2,**

each spike ½P_r(· − θ_j) has mass π, ∫_𝕋 F_d′ = 2πv + Mπ = 2π(m+M) (degree m+M, as it must be), and
½P_{1−d}(· − θ_j) → π δ_{θ_j} weakly as d → 0, while sup_{|t|≥δ} P_r(t) ≤ 2d/(4r sin²(δ/2)) → 0.
A globally continuous lift is F_d(θ) = (m+M)θ + Σ_j (π − θ_j) + Σ_j Arg(1 − r e^{i(θ_j − θ)}) (principal Arg; the real part
1 − r cos(·) ≥ d > 0), using 1 − z/a = −(z/a)(1 − a/z). This is the formula used in the numerics.

### 1.2 Density (Lemma 2) [proved]
Φ_d is a C^∞ covering of degree m+M with Φ_d′ = F_d′ > 0, so for measurable Ω, |Φ_d^{-1}(Ω)| = ∫_Ω ρ_d with the continuous
density ρ_d(ψ) = Σ_{θ∈Φ_d^{-1}(ψ)} 1/F_d′(θ) (exactly m+M terms). Hence X_d(1) = min_𝕋 ρ_d: every ratio
|Φ_d^{-1}(Ω)|/|Ω| = (1/|Ω|)∫_Ω ρ_d is ≥ min ρ_d, and arcs shrinking to a minimiser give ratios → min ρ_d.
(Only §1.6 and the numerics use this; the claim itself needs just one test arc.)

### 1.3 Limit map (Lemma 3) [proved]
f_d(e^{iθ}) → f_0(e^{iθ}) := e^{imθ} ∏_j (1 − e^{i(θ−θ_j)}) uniformly on 𝕋, and f_0(e^{iθ}) = 0 iff θ ∈ {θ_j}.
For t ∈ (0, 2π), 1 − e^{it} = 2 sin(t/2) e^{i(t−π)/2}, so arg(1 − e^{it}) = (t − π)/2. Thus for θ ∉ {θ_j}

  Φ_0(θ) := arg f_0(e^{iθ}) ≡ mθ + Σ_j (⟨θ − θ_j⟩ − π)/2  (mod 2π),

and Φ_d(θ) → Φ_0(θ) in 𝕋 for every θ ∉ {θ_j} (w ↦ w/|w| is continuous on ℂ∖{0}).

**Where the hypothesis enters.** θ_j is increasing in j, θ_1 = 2πL/v > 0, and
θ_M < 2π ⟺ (2L−1)M + 1 < 2v = 2m + M ⟺ (L−1)M < m − 1/2. So the hypothesis says exactly
**0 < θ_1 < θ_2 < … < θ_M < 2π** (in particular the θ_j are distinct mod 2π). Put θ_0 := 0, θ_{M+1} := 2π. For
θ ∈ (θ_k, θ_{k+1}), 0 ≤ k ≤ M: ⟨θ − θ_j⟩ = θ − θ_j (j ≤ k), = θ − θ_j + 2π (j > k), so

  **Φ_0(θ) ≡ C + vθ + πk,  C := Mπ/2 − ½ Σ_j θ_j**   (using −πk ≡ πk).

So Φ_0 has slope v and jumps by +π at each θ_k (the "π-jump" of the continuous F_d, which rises by ≈ π inside a window of
width O(d) — indeed of width O(√d) as far as values near the jump ends are concerned, see §2.1, "Explicit arc").

**Alignment.** vθ_k = π((2L−1)k + 1), so for 1 ≤ k ≤ M
  Φ_0(θ_k−) ≡ C + vθ_k + π(k−1) = C + 2πLk ≡ C,  Φ_0(θ_k+) ≡ C + vθ_k + πk ≡ C + π.
Every jump skips the **same** open half-circle **Ω\* := (C, C + π) ⊂ 𝕋**.

### 1.4 Preimage of Ω* under the limit map (Lemma 4) [proved]
On the piece I_k = (θ_k, θ_{k+1}), Φ_0 lifts to the affine map θ ↦ C + vθ + πk, which sweeps the real interval
J_k = (C + vθ_k + πk, C + vθ_{k+1} + πk) once at speed v, so |I_k ∩ Φ_0^{-1}(Ω\*)| = |J_k ∩ (Ω\* + 2πℤ)|/v with
Ω\* + 2πℤ = ⋃_n (C + 2πn, C + 2πn + π).
- k = 0: J_0 = (C, C + 2πL) contains L translates: measure πL.
- 1 ≤ k ≤ M−1: J_k = (C + 2πLk + π, C + 2πL(k+1)) (from the right end of one translate to the left end of another,
  length π(2L−1)) contains L − 1 translates: π(L−1).
- k = M: J_M = (C + 2πLM + π, C + 2πv + πM) = (C + 2πLM + π, C + 2π(m+M)), length 2π(m+M−LM) − π, contains
  m − 1 − (L−1)M translates — **this is ≥ 0 exactly because (L−1)M ≤ m − 1 (the hypothesis again)**: π(m−1−(L−1)M).

Sum: π[L + (L−1)(M−1) + m − 1 − (L−1)M] = πm. Hence **|Φ_0^{-1}(Ω\*)| = πm/v**, and the same count for sub-arcs shows the
limiting push-forward density is ρ_0 = m/v on Ω\* and (m+M)/v on 𝕋 ∖ cl Ω\* (check: π·m/v + π(m+M)/v = 2π).

### 1.5 Passage to the limit: proof of the claim [proved]
Let E := {θ_j} ∪ Φ_0^{-1}({C, C+π}) — finite, since Φ_0 is strictly monotone on each of finitely many pieces. For
θ ∈ [0, 2π) ∖ E, Φ_d(θ) → Φ_0(θ) ∉ ∂Ω\*, so 1_{Ω\*}(Φ_d(θ)) → 1_{Ω\*}(Φ_0(θ)). Dominated convergence (bound 1 on
[0, 2π)) gives |Φ_d^{-1}(Ω\*)| → |Φ_0^{-1}(Ω\*)| = πm/v. Since X_d(1) ≤ |Φ_d^{-1}(Ω\*)|/|Ω\*| for every d,

  limsup_{d→0+} X_d(1) ≤ m/v = 2m/(2m+M) = 2/(2+μ),  i.e.  **liminf_{d→0+} (1 − X_d(1)) ≥ μ/(2+μ).**  ∎

The explicit Ω is Ω\* = (C, C+π) with C = Mπ/2 − (π/2v)[(2L−1)M(M+1)/2 + M] (or any fixed sub-arc of it); note C is
the limit of arg f_d(1) = Σ_j arg(1 − e^{−iθ_j}/(1−d)) → Σ_j (π − θ_j)/2.

### 1.6 The bound is exactly the limit: lim_{d→0} X_d(1) = 2/(2+μ) [proved]
*Lemma 5.* For every ψ ∈ 𝕋 at least m points θ\* ∈ Φ_0^{-1}(ψ) satisfy dist(θ\*, {θ_j}) ≥ π/(2v).
Proof. Cyclically, the arcs between consecutive jumps are A_k = (θ_k, θ_{k+1}) (1 ≤ k ≤ M−1) and A_M = (θ_M, θ_1 + 2π).
In lifted coordinates Φ_0 sweeps, on A_k, an interval (C + π + 2πa_k, C + 2πb_k) with b_k − a_k = L (k < M) and
b_M − a_M = m − (L−1)M + L ≥ L + 1; Σ_k (b_k − a_k − 1) = (M−1)(L−1) + m − (L−1)M + L − 1 = m. Write ψ = C + s.
If s ∈ (0, π), the lifts of ψ in sweep k are n = a_k+1, …, b_k−1 (b_k − a_k − 1 of them), each at distance ≥ π from both
ends. If s ∈ [π, 3π/2] (resp. [3π/2, 2π)), the lifts are n = a_k, …, b_k−1 and all but n = a_k (resp. n = b_k−1) are at
distance ≥ π/2 from both ends. Either way ≥ Σ_k(b_k − a_k − 1) = m lifts lie at distance ≥ π/2 from the ends of their
sweep, i.e. the corresponding θ\* lie at distance ≥ π/(2v) from the ends θ_k of their arc. ∎

*Perturbation.* Let δ := π/(4v), R := {θ : dist(θ, {θ_j}) ≥ δ}, ε_d := (M/2) sup_{|t|≥δ} P_r(t) → 0. Since f_d → f_0
uniformly and |f_0| ≥ c_δ > 0 on R, Φ_d → Φ_0 uniformly on R. Take d so small that sup_R dist_𝕋(Φ_d, Φ_0) < π/8 and
ε_d < v/2. For a good θ\* put J := [θ\* − δ, θ\* + δ] ⊂ R; Φ_0 is affine of slope v on J with Φ_0(θ\* ± δ) = ψ ± π/4.
Choose the lift F̃ of Φ_d on J with F̃(θ\* − δ) ∈ (ψ − 3π/8, ψ − π/8); then F̃(θ\* + δ) − F̃(θ\* − δ) = ∫_J F_d′ ∈
[π/2, π/2 + 2δε_d] ⊂ [π/2, 3π/4], so F̃(θ\* + δ) > ψ + π/8 and F̃ (strictly increasing) hits ψ exactly once in J. The J's of
distinct good points are disjoint (same-arc good points are 2π/v = 8δ apart; different arcs are separated by a jump point
at distance ≥ 2δ from both). On R, F_d′ ≤ v + ε_d. Hence ρ_d(ψ) ≥ m/(v + ε_d) for every ψ, so
liminf X_d(1) ≥ m/v. With §1.5: **lim_{d→0+} X_d(1) = 2/(2+μ), lim (1 − X_d(1)) = μ/(2+μ)** — the claimed bound is
attained as a limit and cannot be improved within this family.

### 1.7 Remarks on the hypothesis [proved]
- The hypothesis (L−1)M < m − 1/2 is equivalent to θ_M < 2π and is used twice: to order the jumps (alignment) and to make
  the last count m − 1 − (L−1)M nonnegative. It is **sufficient, not necessary**: the same computation done cyclically only
  needs θ_M − θ_1 < 2π ⟺ (2L−1)(M−1) < 2m + M ⟺ **(L−1)(M−1) ≤ m**. Under this weaker condition the jumps are in cyclic
  order, Φ_0 ≡ C + vθ + πk on A_k (k = 1, …, M), the alignment Φ_0(θ_k∓) ≡ C, C + π still holds (at θ_1 approached from A_M:
  C + v(θ_1 + 2π) + πM ≡ C + 2πL), the long arc A_M contains m − (L−1)(M−1) ≥ 0 copies of Ω\*, and the total is again m.
  Example outside the stated hypothesis but inside the weak one: (m, M, L) = (1, 2, 2), θ = (2π, 7π/2): limit X = 1/2.
- If (L−1)(M−1) > m the jumps wrap around more than once and the alignment generally fails (§2.4).

## 2. Numerics [numerical — evidence, not proof]

Code in `/tmp/br2/` (scratch, not in the repository). Two independent methods:
- **A (exact density):** continuous lift F_d of §1.1, preimages of ψ + 2πk by interpolation in an adapted θ-table
  (uniform 40001 points plus θ_j + d·tan(u) clusters) followed by safeguarded Newton to 1e-15; ρ_d(ψ) = Σ 1/F_d′;
  X_d(1) = min ρ_d (12000-point ψ grid + 4 rounds of local refinement). Sanity checks: F_d(2π) − F_d(0) = 2π(m+M) to 1e-8,
  mean of ρ_d = 1 to 1e-8. Preimage measure of an arc is computed exactly from the inverse.
- **B (brute force, definition only):** uniform grid of N = 2^25 values of θ, arg f_d(e^{iθ}) from the complex product,
  histogram mod 2π into 720 bins, ratio = count·B/N (discretisation noise ≈ (m+M)·B/N ≈ 1e-4).

### 2.1 X_d(1) → 2/(2+μ) = m/v, from above, linearly in d (method A; all cases satisfy the hypothesis)

| (m,M,L) | m/v = 2/(2+μ) | X_d, d=1e-2 | d=1e-3 | d=1e-4 | d=1e-5 | (X_d−m/v)/d at 1e-5 | κ = M − D (first order) |
|---|---|---|---|---|---|---|---|
| (1,1,1) | 0.666667 | 0.675453 | 0.667555 | 0.666756 | 0.666676 | 0.88888 | 0.88889 |
| (3,2,1) | 0.750000 | 0.767534 | 0.751814 | 0.750182 | 0.750018 | 1.82100 | 1.82107 |
| (1,4,1) | 0.333333 | 0.370646 | 0.337153 | 0.333716 | 0.333372 | 3.82924 | 3.82934 |
| (2,5,1) | 0.444444 | 0.490302 | 0.449203 | 0.444922 | 0.444492 | 4.77834 | 4.77854 |
| (4,3,2) | 0.727273 | 0.752380 | 0.729911 | 0.727538 | 0.727299 | 2.65324 | 2.65339 |
| (5,1,3) | 0.909091 | 0.917341 | 0.909959 | 0.909178 | 0.909100 | 0.87255 | 0.87260 |
| (7,2,4) | 0.875000 | 0.891090 | 0.876733 | 0.875175 | 0.875017 | 1.74762 | 1.74777 |
| (10,3,3) | 0.869565 | 0.892875 | 0.872159 | 0.869827 | 0.869591 | 2.62552 | 2.62585 |
| (20,6,3) | 0.869565 | 0.911241 | 0.874691 | 0.870090 | 0.869618 | 5.25512 | 5.25646 |

((7,2,4) is the tightest admissible case: (L−1)M = 6 < 6.5, θ_M = 2π·0.9375.) Observations:
- **1 − X_d(1) → μ/(2+μ)**, e.g. (1,4,1): 1 − X_d = 0.62935, 0.66285, 0.66628, 0.66663 → 2/3; (2,5,1): → 5/9 = 0.55556.
- The minimiser of ρ_d is the centre of the skipped half-circle, ψ\* = C + π/2 (|ψ\* − (C+π/2)| ≤ 2e-6 in every run).
- **X_d(1) > m/v at every tested d** (also d = 0.005, 0.02, 0.05, 0.2, 0.3, 0.4, 0.49: X_d − m/v > 0 in all nine cases), i.e.
  1 − X_d(1) < μ/(2+μ) for each fixed d > 0: the claimed bound is the exact limit, approached from below, not attained.
  First-order heuristic (matches the fits to 4–5 digits): ρ_d(C+π/2) = m/v + d(M − D) + O(d²), where each of the M spike
  preimages contributes 1/F_d′ ≈ d (spike height ≈ 1/d), and D = v^{−2} Σ_k Σ_j 1/(4 sin²((θ_k − θ_j)/2)) over the m regular
  preimages θ_k of C + π/2 is the loss from the spike tails ½P_r(t) ≈ d/(4 sin²(t/2)). Since regular preimages of points of
  Ω\* are ≥ π/v from every θ_j and 2π/v apart, D ≤ Mπ²/16 < M, so κ > 0 (observed D/M ∈ [0.04, 0.13]).
- Explicit arc: |Φ_d^{-1}(Ω\*)|/π at d = 1e-5 is 0.668309, 0.752011, 0.337981, 0.449187, 0.729844, 0.909948, 0.876421,
  0.871342, 0.872076 (same order of cases) → m/v, but only at rate ≈ 2M√(d/v)/π (inside each spike the values in Ω\* are taken
  on a θ-window of length ≈ 2√(d/v)); e.g. (1,1,1), d = 1e-4: excess 0.005185 vs predicted 0.005198. A fixed shrunk arc
  (C + π/10, C + 9π/10) gives 0.666690, 0.750047, 0.333429, 0.444565, 0.727342, 0.909114, 0.875046, 0.869635, 0.869704
  (rate O(d)).

### 2.2 Limit map counts (exact, d = 0)
For the admissible cases (1,1,1), (3,2,1), (4,3,2), (7,2,4), (20,6,3) the multiplicity of Φ_0 is exactly m on Ω\* and m+M
off Ω\* (on a 4·10^5-point ψ grid), as in Lemma 4.

### 2.3 Brute-force cross-check (method B vs A)
| (m,M,L), d | X_d (A) | bin of width 2π/720 at ψ\*: A / B | B, min over 720 fixed bins |
|---|---|---|---|
| (1,4,1), 1e-3 | 0.337153 | 0.337153 / 0.337164 | 0.337121 |
| (2,5,1), 1e-3 | 0.449203 | 0.449203 / 0.449152 | 0.449152 |
| (10,3,3), 1e-3 | 0.872159 | 0.872159 / 0.872169 | 0.872104 |
| (3,2,1), 1e-4 | 0.750182 | 0.750182 / 0.750139 | 0.750139 |
| (1,1,1), 1e-4 | 0.666756 | 0.666756 / 0.666776 | 0.666733 |

Agreement within the brute-force noise (≈ 1e-4); earlier runs at d = 0.05, 0.01, 0.002 agree to ≤ 8e-5.

### 2.4 The role of the hypothesis (limit d → 0 by exact counting, confirmed by method A at d = 1e-4)
| (m,M,L) | stated hyp | weak (L−1)(M−1) ≤ m | lim X_d | m/v |
|---|---|---|---|---|
| (1,1,2) | no | yes | 0.666667 | 0.666667 |
| (1,2,2) | no | yes | 0.500000 | 0.500000 |
| (2,3,2) | no | yes | 0.571429 | 0.571429 |
| (2,2,3) | no | yes | 0.666667 | 0.666667 |
| (3,4,2) | no | yes | 0.600000 | 0.600000 |
| (1,3,2) | no | no | **0.800000** | 0.400000 |
| (2,3,3) | no | no | **0.857143** | 0.571429 |
| (3,5,2) | no | no | **0.909091** | 0.545455 |
| (2,4,2) | no | no | **1.000000** | 0.500000 |
| (1,2,3), (1,2,4), (2,5,3) | no | no | = m/v (accidental parity alignment) | |

So: the stated hypothesis is sufficient (it is equivalent to 0 < θ_1 < … < θ_M < 2π); the cyclic condition
(L−1)(M−1) ≤ m already suffices (§1.7); without it the alignment can fail, even completely ((2,4,2): the limit is exact
equidistribution). In all these examples the angles stay distinct mod 2π, so what the condition really secures is the
cyclic order of the jumps (and hence the alignment), not just distinctness.

## 3. Verdict

**VALID.** Independent reconstruction (§1.1–1.5) proves the claim: F_d′ = v + ½Σ_j P_{1−d}(θ − θ_j), the limit map is
Φ_0 ≡ C + vθ + πk on (θ_k, θ_{k+1}), every jump skips the same half-circle Ω\* = (C, C+π) with C = Mπ/2 − ½Σθ_j, the limit
preimage measure is |Φ_0^{-1}(Ω\*)| = πm/v (the hypothesis being exactly θ_M < 2π, used for the ordering and for the
nonnegative count m − 1 − (L−1)M), and dominated convergence gives limsup X_d(1) ≤ 2/(2+μ).

Additional facts (not needed for the claim):
1. [proved, §1.6] lim_{d→0} X_d(1) = 2/(2+μ) exactly, so μ/(2+μ) is the exact limit of 1 − X_d(1) for this family.
2. [numerical + first-order heuristic, §2.1] X_d(1) = 2/(2+μ) + κd + O(d²) with κ = M − D > 0; hence **1 − X_d(1) <
   μ/(2+μ) for every tested d > 0**. The "liminf" formulation is therefore essential: a version asserting
   1 − X_d(1) ≥ μ/(2+μ) for all small d fails in every tested case (not proved in general; the first-order expansion
   with D ≤ Mπ²/16 < M indicates it always fails).
3. [proved, §1.7; numerical, §2.4] The hypothesis can be weakened to (L−1)(M−1) ≤ m; without such a condition the
   alignment can fail.
4. The explicit Ω\* attains the bound only in the limit, with error ≍ √d; the infimum X_d(1) itself is attained on
   arcs shrinking to the gap centre C + π/2.

No comparison with the written proof was made: per the task I was not allowed to open the written proof (paper folder,
`constructor_A.md`) or the earlier audits. A coordinator should check that the written proof's arc and limit interchange
match §1.4–1.5, and that the proposition is stated with liminf (fact 2).

