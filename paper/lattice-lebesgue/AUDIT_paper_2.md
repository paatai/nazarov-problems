# AUDIT_paper_2 — paper/lattice-lebesgue (paper auditor 2, independent)

**Status: IN PROGRESS (started 2026-12-07 15:48 UTC; save 2 at ~16:45 UTC). Duty 1 done (items 10–17); core proofs, wording,
citations and build pending.**

Audited version: `paper/lattice-lebesgue/main.tex` / `main.pdf` as committed at the start of this audit (main.tex 685 lines, 76271 bytes).

## Duty 1 — Blind checks of STATUS items 10–17

### Blind derivations (written from the statements only, before reading the paper's arguments)

**Item 10 (Remark 6.2(a), divisor example).** S bounded, S ⊂ ⋃_{j≥1}{x₂ = 1/j}. A lattice point k ∈ NS has k₂ = N/j ∈ ℤ, so j | N; hence
Λ_N(W) \ NW₀ ⊂ ⋃_{j|N}{x₂ = N/j} and p_N ≤ d(N). Divisors pair as (j, N/j) with min ≤ √N, so d(N) ≤ 2√N; and 2√N ≤ N^{2/3} ⟺ N^{1/6} ≥ 2
⟺ N ≥ 64. So p_N ≤ N^{1−1/3} for N ≥ 64 and Corollary 1.9(iii) applies with ε = 1/3. (Since d(N) = N^{o(1)}, every ε < 1 works; ε = 1/3 is
a valid, weaker choice.)

**Item 11 (Lemma 7.1).**
(a) At the nodes, g(1/j) = e^{−j}: decreasing in j, so g is increasing (piecewise linear, continuous). e^{−j} < 1/j, and g(s) − s is linear
on each [1/(j+1), 1/j] and negative at both ends, so g(s) < s. In fact e^{−j} ≤ 1/(ej) ⟺ j ≤ e^{j−1} (true for j ≥ 1), so g(s) ≤ s/e,
which is stronger than the stated g(s) ≤ 2s/e. For s ∈ [1/(j+1), 1/j]: g(s) ≤ g(1/j) = e^{−j} = e^{1−(j+1)} ≤ e^{1−1/s}. All of (a) holds.
(b) For x = (2 − t, y) ∈ T₁ (0 < t ≤ 1, |y − ½| ≤ g(t)): ‖x − c‖₁ = (3/2 − t) + |y − ½| ≤ 3/2 − (t − g(t)) < 3/2 (c = (½,½)), so
T₁ ⊂ int D; the closure adds only t = 0, i.e. the tip P₁ ∉ W_O. Rotations give T₂–T₄; [0,1]² ⊂ int D (corners at ℓ¹-distance 1 from c).
(c) Depth argument: for x ∈ D and unit ξ, ξ·x − min_D ξ·z ≥ dist(x, ∂D) ≥ (3/2 − ‖x − c‖₁)/√2 (the faces of D have normals (±1, ±1)/√2).
For x ∈ T_ν at axial distance t from its tip this is ≥ (t − g(t))/√2 ≥ t(1 − 2/e)/√2 = t/C₁. Since cl W_O ∋ P_ν, u₋ = min_D ξ·x =
min_ν ξ·P_ν. So a point of W_O on ℓ_s = {ξ·x = u₋ + s} lies in a cusp at axial distance t ≤ C₁s/|ξ| (for s < |ξ|/(2√2) the square is not
met). A cusp whose tip is not a minimiser (gap γ_ν = ξ·P_ν − u₋ > 0) is missed for s < γ_ν/(1 + 2C₁) (points with t ≤ C₁s/|ξ| satisfy
ξ·x ≥ u₋ + γ_ν − 2C₁s). For a minimising tip, the normal cone of D gives |ξ·e_ν| ≥ |ξ|/√2 (e_ν = axis of T_ν), so along ℓ_s the coordinate
across the cusp changes at rate ≥ 1/√2; the cross-coordinate of points of the cusp with t ≤ C₁s/|ξ| ranges over an interval of length
≤ 2g(C₁s/|ξ|) (g increasing). Pieces near two minimising tips (ξ ∥ (±1, ±1)) are at positive distance, so a segment lies in one cusp.
Hence every segment has length ≤ 2√2 g(C₁s/|ξ|) for s < δ(ξ), and g(u) ≤ e^{1−1/u} (needs C₁s/|ξ| ≤ 1) gives ≤ 2√2 e·exp(−|ξ|/(C₁s)).
As this is o(s^γ) for every γ, (H) fails in every direction. **Reconstructed: VALID** (constant 2/e could be 1/e; harmless).

**Item 12 (§7.2, Theorem 1.7 does not apply to W_O).** Slopes of g: on [1/(j+1), 1/j] the slope is σ_j = (1 − e^{−1}) j(j+1) e^{−j}:
σ₁ ≈ 0.465, σ₂ ≈ 0.513, σ₃ ≈ 0.378, σ₄ ≈ 0.232, decreasing for j ≥ 2. At the node 1/j the left slope is σ_j and the right slope σ_{j−1};
σ_{j−1} > σ_j for j ≥ 3, so g has a strictly convex kink at every 1/j, j ≥ 3 (and a concave kink at ½). For any direction ξ (lattice or not)
and any s₀ > 0, W₋ contains T_ν ∩ {t < s₀/(2|ξ|)} for a minimising tip P_ν (since ξ·(x − P_ν) ≤ |ξ|(t + g(t)) ≤ 2|ξ|t). Two points on the
upper edge of the cusp at t = 1/j ± h (j large, h small) lie in W₋; their midpoint has cross-coordinate (g(1/j + h) + g(1/j − h))/2 > g(1/j),
so it is outside T_ν, and (being near the tip) outside the square and the other cusps. So W₋ is not convex for any ξ, s₀.
**Reconstructed: VALID.**

**Item 13 (§7.2, (H) for each cusp).** For T₁ and ξ = (1, 0): inf_{T₁} x₁ = 1 (attained on the base; not attained for T₁ \ [0,1]²). The
section x₁ = 1 + σ is the closed segment of length 2g(1 − σ) ≥ 2g(½) = 2e^{−2} ≥ 2e^{−2}σ for σ ∈ (0, ½]. So (H) holds with κ = 2e^{−2} ≤ 1,
γ = 1, s₀ = ½, and λ₀ = max{(2|ξ|/(κs₀))², 9} = max{(2e²)², 9} = 4e⁴ ≈ 218.4. The other cusps follow by the rotation ℛ, whose linear part
(x, y) ↦ (−y, x) lies in GL₂(ℤ) (directions (0, 1), (−1, 0), (0, −1); the translation part is irrelevant because Theorem 1.5 is uniform
in b). **Reconstructed: VALID.**

**Item 14 (Remark 7.3, weight computation).** With Hanson's inequality in the direction e₁, if at least a ≥ cN nonempty columns precede
the block I (|I| = N), the columns of I have ranks a + 1, …, a + N, and Σ_{j=a+1}^{a+N} ‖R_{m_j}‖/j ≤ max_{m∈I}‖R_m‖ · ln(1 + N/a)
≤ max · ln(1 + 1/c) ≤ max/c. Needing this from both sides (both orders) is why "on each side" is required. **Reconstructed: VALID**
(the sharper factor is ln(1 + 1/c)).

**Item 15 (Remark 7.4).** (i) Induction: n = 1 by (2.1) (|R| ≥ N, so ‖R‖ ≥ C₀H_N); for n ≥ 2, R_m = ∅ for m < 0, Lemma 2.4 with μ = 0 gives
‖R‖ ≥ C₀ Σ_{i=0}^{N−1}‖R_i‖/(i+1), and each R_i (0 ≤ i < N) satisfies Q^{(n−1)}_N ⊂ R_i ⊂ ℤ^{n−1}_{≥0}; so ‖R‖ ≥ C₀ⁿH_Nⁿ ≥ C₀ⁿlnⁿ(N + 1).
(ii) Hardy's inequality Σ_{k≥0}|c_k|/(k + 1) ≤ π‖f‖₁ for analytic polynomials f = Σ_{k≥0}c_k e(kt), applied in x₁ for fixed x′, then
integrated in x′ and iterated (each coefficient polynomial is again analytic in the remaining variables), gives
‖f‖₁ ≥ π^{−n} Σ_k |c_k| Π_j (k_j + 1)^{−1}; with c = 1_R and R ⊃ Q_N this is ≥ π^{−n}H_Nⁿ. **Reconstructed: VALID**, provided the cited
inequality is exactly Hardy's with constant π and weights 1/(k + 1) (to be checked in DEKL (2.62)).

**Item 16 (Problems 9.4, 9.5).** 9.4: for |u_j| = 1 the weights are 1/(1 + (j − 1)) = 1/j, so it is MPS up to the constant. Each term is
≤ |u_j|, so the right side is ≤ cΣ|u_j|, consistent with ‖f‖₁ ≤ Σ|u_j|. Test families (geometric growth, |u_j| = j^α, a large coefficient
before or after many unit ones, decreasing coefficients) do not refute it (in each case ‖f‖₁ ≥ max|u_j| or MPS covers the right side).
Neither MPS nor the proposal implies the other. Well posed and not trivially decided; labelled as unchecked. 9.5: for n ≥ 3 the fibres are
lattice points of hyperplane sections containing (n − 1)-balls of radius ≍ κ(λs)^γλ^{1−γ}…; with only (2.1)/Corollary 2.6 for the fibres
(exponent one), Lemma 2.4 gives ≍ ln²λ, not lnⁿλ; the missing fibre bound is "of the type of (Q*_{n−1})" (loosely: the fibres are not
confined to [−CN, CN]^{n−1} with C bounded, since the ratio box/cube grows like λ/i). Well posed as an open-ended problem.

### Comparison with the paper's text (read after the derivations above)

- **Item 10, Remark 6.2(a): VALID.** Same argument (j | N, d(N) ≤ 2√N ≤ N^{2/3} for N ≥ 64). The first sentence (p_N ≤ m for a bounded
  subset of m hyperplanes) is also correct. Optional: ε may be taken arbitrarily close to 1, since d(N) = N^{o(1)}.
- **Item 11, Lemma 7.1(a)–(c): VALID.** (a): the paper proves g ≤ 2s/e by comparing g ≤ e^{−j} at the right end with s ≥ 1/(j+1) at the left
  end (this is where 2/e, hence C₁ = √2/(1 − 2/e), comes from); every step checked ((j+1)e^{1−j} ≤ 3/e for j ≥ 2; the linear piece on
  [½, 1]). (b): the ℓ¹-distance computation and the closure with g(0) = 0 are correct. (c): the paper's δ₁ (compactness: [0,1]² and the
  closures of the non-minimising cusps miss the face F) is cleaner than my gap estimate; the minimising-tip inequalities ξ₁ ≤ 0,
  ξ₁ ≤ ξ₂, ξ₁ ≤ −ξ₂, the bound ξ·x − u₋ ≥ |ξ|s′/C₁, the discs B(P_ν, 2C₁δ/|ξ|) (points of T₁ on the line are within √2C₁s/|ξ|), the
  connectedness step and the y-extent bound ℓ/√2 ≤ 2g(C₁s/|ξ|) are all correct. The reduction "replace ξ by a rotated vector" is fine
  because (c) is stated for all real ξ ≠ 0.
- **Item 12, Theorem 1.7 does not apply: VALID.** The paper's reason "g interpolates the strictly convex function exp(−1/s)" is right:
  (e^{−1/s})″ = e^{−1/s}(1 − 2s)/s⁴ > 0 on (0, ½), so consecutive chord slopes increase strictly at the interior nodes 1/j, j ≥ 3, of
  (0, ½] (matches my slope computation σ_{j−1} > σ_j). The points (2 − s′, ½ + g(s′)) lie in W₋ for small s′, the midpoint across a node
  lies above the graph, and W_O coincides with T₁ near P₁. The added sentence that Yudin's theorem, the polygon bounds and [Li06, Thm 1.3]
  do not apply is correct (not convex; boundary has countably many segments; no curved arc).
- **Item 13, (H) for each cusp: VALID.** Same computation; λ₀ = (2/(2e^{−2}·½))² = 4e⁴; "the same holds for T_ν \ [0,1]²" correct (the
  infimum need not be attained). The rotated cusps are covered because Theorem 1.5 is uniform in b and ℛ is affine with linear part in
  GL₂(ℤ) (the paper leaves this implicit; harmless). The triangle-inequality paragraph is correct: L_N([0,1]²) = ‖{0,…,N}‖² ≤
  (1 + ln(N + 1))², and the cusp parts have norm ≥ (C₀²/48)ln²N.
- **Item 14, Remark 7.3: VALID.** The restatement (with I × J; ⇐ from (Q*₂) with 2C after translation, and it contains (Q*₂) with C) is
  correct. Weight computation: rank ≥ cN + 1 gives weight ≤ 1/(cN), N columns give ≤ (1/c)·max — correct (my sharper factor ln(1 + 1/c)
  is not needed). The last sentence ("A proof of (Q*₂) must show …") is informal commentary; see O-list.
- **Item 15, Remark 7.4: VALID** (induction as in my derivation; the Hardy inequality form Σ_{j≥0}|c_j|/(j + 1) ≤ π‖f‖₁ is the classical
  one; its location in DEKL is checked under Duty 4).
- **Item 16, Problems 9.4, 9.5: VALID as formulated** (well posed; the 9.4 normalisation reduces to MPS for |u_j| = 1; the "rough count"
  sentence is labelled; 9.5 correctly explains why (2.1) for the fibres gives only ln²). Optional precision for 9.5 in the O-list.

### Numerical item 17 (evidence only) — reproduced, with two inaccuracies in the reported digits

Own code: `code_audit2/check_numerics.py`, `code_audit2/check_single_point.py` (written from the paper's definitions before reading
`code/example_o.py`; own membership tests for the rotated cusps, half-shifted grids of other sizes, Fejér's closed formula
L = 1/ℓ + (2/π)Σ_{k≤(ℓ−1)/2} tan(πk/ℓ)/k for odd interval lengths, mpmath cross-checks). Rerun of `code/example_o.py` (copy in /tmp,
single-threaded, 9 s): **output identical to `code/example_o.txt`**.

- ‖{0,…,7}‖ = 1.8323840768 (GL, mpmath agree to 10 digits), ‖Q₈‖ = 3.357631: **3.3576 confirmed.** The grid value 3.3550 is the
  unshifted M = 256 grid (the grid of the single-point check, M = 16·2N); confirmed.
- Table 1, N = 16, 32, 64, 128: all six computed columns reproduced to two decimals (e.g. L_N(W_O) = 8.553, 12.157, 16.487, 22.431;
  converged at N = 64: 16.487 for M = 2048 and 3072). The H columns agree exactly (they involve no grid).
- **Table 1, N = 256, 384 (grid factor 4): not accurate to two decimals.** Exact values via Fejér: L_N(square) = ‖{0,…,N}‖² = 10.4872
  (N = 256) and 11.5749 (N = 384), table 10.47 and 11.55. Fine grids (M = 8192, 9216, half-shifted): W_O 30.866 and 36.934 (table 30.87,
  36.94); linear cusps 26.223 and 29.578 (table 26.23, 29.59). Errors ≤ 0.025 (≤ 0.25 %); ratios L_N(W_O)/ln²N (1.00, 1.04) and all
  statements of the Reading paragraph are unaffected. The Method paragraph's f = 4 vs 8 comparison (0.04 %, 0.02 %) is for W_O only;
  for the square the f = 4 error is about 0.2 %. → R-fix.
- Reading paragraph: ratio range 0.953–1.113 ⊂ [0.95, 1.12] ✓; L_N(W_O) > L_N(square) ✓; H(W_O)/ln N ∈ [2.155, 2.267] ✓; increments per
  doubling 2.487→3.746 (square), 1.720→2.311 (linear), 1.299–1.493 (W_O) ✓.
- **Single-point additions: the reported minima are coarse-grid values.** On the script's grid (unshifted, M = 32N) I get 0.2478 (N = 8)
  and 0.2514 (N = 12), as stated; on converged grids (M = 1024 unshifted, M = 4096 and 8192 half-shifted) the minima are **0.2451**
  (N = 8, at (0, −1) and its symmetric images) and **0.2480** (N = 12, at (−1, 0) etc.). All 192 resp. 432 increments are positive on
  every grid, so the qualitative statement stands. Also "grid factor 16" means M = 16·(2N) (the box side), not 16·(3N + 1) as the Method
  paragraph's convention suggests. → R-fix.

## Duty 2 — The verified core as written
(pending)

## Duty 3 — Wording versus status
(pending)

## Duty 4 — Citations and quotations
(pending)

## Duty 5 — Build and writing rules
(pending)

## Verdict
(pending)
