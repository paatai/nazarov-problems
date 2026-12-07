# AUDIT_paper_2 — paper/lattice-lebesgue (paper auditor 2, independent)

**Status: FINAL (started 2026-12-07 15:48 UTC, finished 16:35 UTC; incremental saves at about 15:55, 16:00 and 16:20). All five
duties done. Verdict: PASS WITH MINOR REVISIONS (R1–R3, O1–O9).**
**Re-review (round 1), appended at the end (16:36–16:49 UTC): not yet PASS; one required change remains (RR1, the reproducibility
sentence of §8).**
**Version 2 audit, appended at the end: IN PROGRESS (started 18:10 UTC).**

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
  is not needed). The last sentence ("A proof of (Q*₂) must show …") is informal commentary (O3).
- **Item 15, Remark 7.4: VALID** (induction as in my derivation; the Hardy inequality form Σ_{j≥0}|c_j|/(j + 1) ≤ π‖f‖₁ is the classical
  one; its location in DEKL is checked under Duty 4).
- **Item 16, Problems 9.4, 9.5: VALID as formulated** (well posed; the 9.4 normalisation reduces to MPS for |u_j| = 1; the "rough count"
  sentence is labelled; 9.5 correctly explains why (2.1) for the fibres gives only ln²). Optional precision for 9.5: O9.

### Numerical item 17 (evidence only) — reproduced, with two inaccuracies in the reported digits

Own code: `code_audit2/check_numerics.py`, `code_audit2/check_single_point.py`, `code_audit2/check_table_rows.py` (the first two
written from the paper's definitions before reading
`code/example_o.py`; own membership tests for the rotated cusps, half-shifted grids of other sizes, Fejér's closed formula
L = 1/ℓ + (2/π)Σ_{k≤(ℓ−1)/2} tan(πk/ℓ)/k for odd interval lengths, mpmath cross-checks). Rerun of `code/example_o.py` (copy in /tmp,
single-threaded, 9 s): **output identical to `code/example_o.txt`**.

- ‖{0,…,7}‖ = 1.8323840768 (GL, mpmath agree to 10 digits), ‖Q₈‖ = 3.357631: **3.3576 confirmed.** The grid value 3.3550 is the
  unshifted M = 256 grid (the grid of the single-point check, M = 16·2N); confirmed.
- Table 1, N = 16, 32, 64, 128: all six computed columns reproduced to two decimals (e.g. L_N(W_O) = 8.553, 12.157, 16.487, 22.431;
  converged at N = 64: 16.487 for M = 2048 and 3072). The H columns agree exactly (they involve no grid).
- **Table 1, N = 256, 384 (grid factor 4): not accurate to two decimals.** Exact values via Fejér: L_N(square) = ‖{0,…,N}‖² = 10.4872
  (N = 256) and 11.5749 (N = 384), table 10.47 and 11.55. Fine grids (half-shifted, M from 6144 to 16384; at M = 12288 and 16384 the
  square is within 0.001 of exact): W_O 30.866 and 36.9335 (table 30.87, 36.94); linear cusps 26.223 and 29.5777 (table 26.23, 29.59).
  An emulation of the paper's unshifted grid at f = 4 reproduces all six published entries exactly (10.4699, 30.8705, 26.2316;
  11.5509, 36.9401, 29.5871), so grid factor 4 is the cause. Script: `code_audit2/check_table_rows.py` (two-stage transform,
  about 90 s). Errors ≤ 0.025 (≤ 0.25 %); ratios L_N(W_O)/ln²N (1.00, 1.04) and all
  statements of the Reading paragraph are unaffected. The Method paragraph's f = 4 vs 8 comparison (0.04 %, 0.02 %) is for W_O only;
  for the square the f = 4 error is about 0.2 %. → R1.
- Reading paragraph: ratio range 0.953–1.113 ⊂ [0.95, 1.12] ✓; L_N(W_O) > L_N(square) ✓; H(W_O)/ln N ∈ [2.155, 2.267] ✓; increments per
  doubling 2.487→3.746 (square), 1.720→2.311 (linear), 1.299–1.493 (W_O) ✓.
- **Single-point additions: the reported minima are coarse-grid values.** On the script's grid (unshifted, M = 32N) I get 0.2478 (N = 8)
  and 0.2514 (N = 12), as stated; on finer grids the minima are **0.2452 / 0.2448 / 0.2450** (N = 8; unshifted M = 1024, half-shifted
  M = 512, 1024; at (0, −1), (−1, 0) and their symmetric images) and **0.2479 / 0.2480 / 0.2480** (N = 12; same grids; at (−1, 0) etc.),
  i.e. 0.245 and 0.248. All 192 resp. 432 increments are positive on
  every grid, so the qualitative statement stands. Also "grid factor 16" means M = 16·(2N) (the box side), not 16·(3N + 1) as the Method
  paragraph's convention suggests. → R2.

## Duty 2 — The verified core as written

Read line by line against `targets/lattice-lebesgue/constructor_A.md` §§2–8, with the fix list of `AUDIT.md` (F1–F7, L1–L4 from the
hostile audit; ε ≤ 1 and bounded line subsets from blind A; C4.1 from blind B). **No error found; every listed fix is applied.**

- **§2 (tools).** MPS (Theorem 2.2) is stated exactly as in [Ha, Thm 1.1] and [JS, Thm B] (integers a₁ < … < a_m, complex u_j); C₀ ≤ 1 from
  m = 1; (2.1) via Σ_{j≤m} 1/j ≥ ln(1 + m). Hanson (Theorem 2.3) = [Ha, Thm 1.2] (ranks j over the nonempty fibres in increasing order);
  the one-line proof (MPS for fixed y with u_j = F_{A_{m_j}}(y), then Fubini) is Hanson's. Lemma 2.4: the rank of level m₀ + i is ≤ i + 1.
  Corollary 2.6 (Kronecker substitution): φ injective for |d_j| < M; ∫₀¹P(γ_M) = ∫P for frequencies with 2max|h_j| < M; Fejér
  approximation; cube count M′ⁿ and ln(1 + M′ⁿ) ≥ n ln M′ — all correct ("standard", L3). Lemma 2.7: (a) closed and open intervals;
  (b) {ξ·k = m} = k_m + ℤτ with |τ| = |ξ|, so open segments are allowed (F2); (c) i + 1 ≤ t + 2 ≤ 3t on [i − 1, i], t ≥ 1. Lemma 2.8: annihilator
  Γ*/ℤⁿ of order q, orthogonality of characters, the dilation identity via Lemma 2.1(e); finite index only (L1). Lemma 2.1(c) (x ↦ Uᵀx,
  completion of a primitive row by column operations) and (f) (1 + ln N) correct.
- **§3 (Theorem 1.2, Corollary 1.3, Remark 3.1).** (i): b + Q_M ⊂ Λ with M = ⌊2λr/√n⌋; Λ − b ⊂ [−2λD − 1, 2λD + 1]ⁿ; CM ≥ 3λD ≥ 2λD + 1
  (λD ≥ √n ≥ 1); M ≥ λr/√n ≥ max{1, N₀(C)}; λr/√n ≥ λ^{1/2} from λ ≥ n/r². (ii): Bertrand prime N/2 < p_i ≤ N with N ≥ max{4, 2p_{i−1} + 1};
  ln N ≤ 2 ln p_i; coprimality gives ℤⁿ ∩ p_iZ = R_i \ p_iℤⁿ; |E_i| ≤ (4C + 1)ⁿ; W Borel, W \ [0,1)ⁿ null, ball of radius ⅓. (iii) and the
  descent (product with {0, …, N − 1}, ln N ≥ ln 3 > 1) correct. Remark 3.1(a)–(c) correct.
- **§4 (Proposition 4.1, Lemma 4.2, Corollary 4.3, Theorem 1.7).** D′ > ρ − ½ ≥ ρ/2, D′ ≥ 32; sections K_{w₁+s} contain (n−1)-balls of radius
  ρs/D′; levels s ∈ (i − ½, i + 1); thresholds i₀ + 1 ≤ D′/32 + 2 ≤ D′ − 2 ≤ I, 1 ≤ ρi₀/(2D′b_{n−1}) < 2, ρI/(2D′b_{n−1}) ≥ 16ρ/b_n ≥ 16,
  ln^n 2 ≤ ½ ln^n x for x ≥ 16; constant C₀a_{n−1}/(6n) = a_n. Theorem 1.7: K = λUW₋ + Ub ⊃ B̄(x₀, λρ₁), ρ₁ = r₁/‖U⁻¹‖; A_m = ℤ^{n−1} ∩ K_m for
  m < x_{0,1} because points of W at those levels lie in W₋; second threshold via λρ₁/b_n ≥ λ^{2^{−1/n}}. The constant a_n/2 agrees with the
  hostile audit; uniformity in b is credited to DEKL (1.10) (L2).
- **§5 (Theorem 1.5, Lemma 5.2, Corollary 1.6, Remark 5.4).** Theorem 1.5: only fibre cardinalities are used (Lemma 2.7(b)); i_* ≥ 1;
  I ≥ s₀λ/2; I/i_* ≥ (λ/X)^{1/γ} ≥ λ^{1/(2γ)} ≥ 3; ln²2 ≤ ln²λ/(8γ²) from λ ≥ 9^γ and ln²3 ≥ 2 ln²2; final constant C₀²/(48γ); λ₀ as in F1.
  Sector lemma: |ψ₀| ≤ π/2 − α, cos ψ > sin(α/2), tan′ ≥ 1 — correct. Corollary 1.6: (a) θ ∈ [s/(2d), 2/3], κ = min{1, r/d}, s₀ = min{1, d/2};
  (b) cone with vertex at the boundary point from the chart (F3(ii)), minimum of ξ·x on Ω̄ attained on ∂Ω, constants κ = min{1, α/|ξ|},
  s₀ = min{1, ½|ξ|ρ sin(α/2)} with the strict inequality respected (F3(i)); (c) the polygon class of F4 and the sector argument (sets Y,
  connectedness, W = cl int W); (d) (H) only in the direction ξ, with min{κ, 1} and min{s₀, 1} (F5, C4.1; the header says "in every primitive
  direction in cases (a)–(c), and in the given direction ξ … in case (d)"). Remark 5.4(c) example checked (u₋ = −2 in direction (−1, 0);
  sections are single points). Definition 5.3 is implied by Grisvard's Definition 1.2.1.1, and the proof of (b) uses only the chart at p.
- **§6 (Lemma 6.1, Theorem 1.8, Corollary 1.9, Remark 6.2).** Hyperplanes without lattice points meet no residue class (F6); rank of
  {v·k = 0} ≤ n − 1, so ≤ q^{n−1} classes per hyperplane and pq^{n−1} < qⁿ; Λ_N(W) ∩ (a + qℤⁿ) = ℤⁿ ∩ NW₀ ∩ (a + qℤⁿ), then Lemma 2.8 twice;
  Corollary 1.9(iii) with 0 < ε ≤ 1 (used in q ≤ 2N^{1−ε}); bounded subsets in Remark 6.2(a) and in the example after Corollary 1.9 (blind A).
- **§7 fixes.** F7(i) (line 539: "The closure of W_O meets the boundary of D only at the four tips, which are not in W_O"), F7(ii) (line 570:
  "these norms are at least of the same order, and we have no upper bound for them"), F7(iii) (line 573: "equivalent to the following
  restatement of (Q*₂)", with both directions) — applied. L4 is Remark 5.4(b).
- **Rerun of `code/example_o.py`** (copy in /tmp, `OMP_NUM_THREADS=1`, about 9 s): output identical to `code/example_o.txt` (diff empty).

## Duty 3 — Wording versus status

- **Nothing proved is overclaimed.** The title and abstract claim only what is proved, namely the lattice reformulation, the descent, the planar
  fat-extreme bound, its classes and the protrusion theorem. The open status is stated three times: §1.1 ("For n ≥ 2 it is open"), §1.5
  ("none of them settles Conjecture 1.1 in any dimension n ≥ 2") and the abstract ("The conjecture remains open for this set"). The abstract
  never says in general terms that the conjecture is open for n ≥ 2 (O5).
- **Novelty.** The paper says only "As far as we can tell, … are new", and only for Theorem 1.2, Corollary 1.3, Theorem 1.5,
  Corollary 1.6(a), (b), (d), Theorem 1.8 and Corollary 1.9. That is exactly the hostile audit's "new as far as we can tell" list.
  Theorem 1.7 is called "close to known arguments … we did not find the statement for general W", matching "partly known".
  Proposition 4.1 and Corollary 4.3 are credited to Yudin, with uniformity to DEKL (1.10) (L2). Corollary 1.6(c) is "known [Be, NP, Tr]".
  Lemma 2.8 and Corollary 2.6 are "standard".
- **Credits.** Yudin 1979, Belinsky (honestly "cited after [Li, §6.1]"), Nazarov–Podkorytov 1995, Travaglini 1993, DEKL 2017, MPS 1981
  together with Konyagin, and Hanson 2021 together with Petridis are all credited where their results are used. One exception: Travaglini's
  Theorem 1 is described without its origin hypothesis, and without his own attribution of the theorem to Podkorytov (R3).
- **Heuristics labelled.** Heuristic 7.2 is labelled "(not a proof)". "Heuristically" is used in §1.4 and "a heuristic count suggests" in
  the abstract. The numerics are called "evidence only" (§1.4) and "consistent with" (§8). Problem 9.4 says "We have not checked whether it
  holds … a rough count suggests". There are two unlabelled informal sentences, both harmless: the last sentence of Remark 7.3 ("A proof of
  (Q*₂) must show …"; O3), and the last sentence of §7.1 ("A protrusion that is two-dimensional, but sub-polynomially thin at its tip,
  defeats all three"). The §7.1 sentence holds when such tips are extreme in every direction, as in W_O. A single thin cusp attached to a
  square does not defeat Theorem 1.5, because the opposite side of the square is a fat extreme (O4).
- §8 "Reading" is accurate apart from R1 and R2. One small point: "about 2.16 ln N for all N" sits beside a stated range of 2.15–2.27 (O6).

## Duty 4 — Citations and quotations

Sources were downloaded to `/tmp/llp_audit2/src` only (journal PDF of Liflyand; arXiv sources of Hanson, DEKL, Jaming–Saba; Crossref API).
NP95 was read in the local, git-ignored copy `data/pdf/arch_kkr.tex`. Travaglini was read through the publisher's page text (the full
PDF returned HTTP 403). Not obtained: MPS81 (paywalled), Be77, Gr85, Ko81, Pe13, Yu79 (each is checked through Crossref and secondary sources).

- **Liflyand quote and page.** The block quote in §1.1 is verbatim (word by word, including "[Y2]", "“all reasonable”", "This problem is
  still open."). It is item 4.2 of §4, on **p. 38** of the 112-page article (the article's own page numbers). The paper's "p. 38" is
  correct; p. 37 is wrong. [Y2] = Yudin, Mat. Zametki 25 (1979) 119–122 = [Yu79]. The normalisation of (1.1) matches the paper's.
- **Liflyand (6.1)** (§6.1, p. 57) reads: "there exist two positive constants C₁ and C₂, C₁ < C₂, such that for each polyhedron E we have
  C₁ lnⁿN ≤ ∫_{𝕋ⁿ}|Σ_{k∈NE} e^{ikx}| dx ≤ C₂ lnⁿN", then "Actually this was proved by Belinsky [Be2]; nothing new was added in later
  publications [P3, Bb1]". So it is a two-sided lnⁿN bound for polyhedra, attributed to Belinsky, as the paper says. Li Theorems 1.1 (ball),
  1.3 (smoothness [(n + 2)/2], nonvanishing principal curvatures at one point) and 6.1 (Podkorytov, convex sets with lnᵖN, p > 2) and the
  Skopina asymptotics of §6 are described correctly. [Be2] bibliographic data = [Be77].
- **Hanson** (arXiv:2003.01561 TeX; counter numbered within sections). Theorem 1.1 is MPS with complex coefficients. Theorem 1.2 is the
  fibre inequality ∫|Σ_{a∈A}e(a·t)| ≥ C_MPS Σ_j (1/j)∫|Σ_{a*∈A₁*(a_{1,j})}e(a*·t)| over A₁ = {a_{1,1} < … < a_{1,n}}. That is the paper's
  Theorem 2.3 with C₀ = C_MPS, and the paper's proof is Hanson's. Lemma 3.4 is the periodic-multiplier lemma; with K = 1_{s+Rℤ} it gives
  one-dimensional coset restriction, so "for a one-dimensional form see [Ha, Lemma 3.4]" is accurate.
- **Jaming–Saba** (arXiv:2311.17714v1). Theorem B (MPS) is stated for integers n₁ < … < n_N and complex a_k, with "C_MPS = 1/30 would do".
  So the paper's "by [JS, Theorem B] one may take C₀ = 1/30" is accurate. Crossref shows a published version: Adv. Pure Appl. Math. 15 (2024),
  no. 3, 12–76, doi:10.21494/ISTE.OP.2024.1173 (O7).
- **DEKL** (arXiv:1608.03451). (1.10) is "for all convex sets E ⊂ ℝ^d containing a ball with radius r ≥ 1, L(E ∩ ℤ^d) ≳ (ln(r + 1))^d",
  credited to [31] = Yudin, Math. Notes 25 (1979) 63–65; it is uniform, with the constant depending only on d. That matches §1.2 and L2.
  (2.62) is the Hardy–Littlewood inequality ½∫_{[−π,π)}|Σ_{γ=0}^N c_γe^{iγt}| dt ≥ Σ|c_γ|/(γ + 1) (via Zygmund). With normalised measure this is
  Σ|c_j|/(j + 1) ≤ π‖f‖₁, exactly as in Remark 7.4. Proposition 2.16 and (2.62)–(2.67) are Yudin's fibre decomposition with the induction from
  Rudin's book, so Remark 2.5 is accurate.
- **NP95** §0. The setting is "a closed polygon (of very general nature: we assume it neither convex, nor connected; just bounded)". Item 1)
  reads "for every polygon W, c(W) log²λ ≤ L_λ ≤ C(W) log²λ for large λ", introduced by "Let's recall what has been already known". The
  paper's "recall the bounds" and "a larger class than ours" are accurate. Note that NP's general set-up assumes W contains the origin.
- **Travaglini 1993.** A "summability polyhedral set" is a finite union of non-overlapping convex polyhedra with integer vertices
  **containing the origin strictly in its interior**. Theorem 1 is the two-sided bound c₁ logⁿN ≤ ‖D_N‖₁ ≤ c₂ logⁿN, and it is introduced by
  "The following theorem has been proved in [14]. Here we propose a different (perhaps more elementary) proof", where [14] = A. N. Podkorytov,
  *Summation of multiple Fourier series over polyhedra*, Vestnik Leningrad. Univ. Math. 13 (1981), 69–77 (= [P2] of Liflyand). The lower bound
  is derived from Yudin's argument localised at a vertex. The paper (lines 85 and 142) omits the origin hypothesis and credits the result to
  Travaglini alone ("Travaglini … obtained"). The bound itself is right, and line 178 ("localisation at a vertex … appears in [Tr]") is
  accurate. → R3.
- **Crossref** (all eight DOIs in the bibliography resolve). Titles, journals, volumes, issues, pages and years agree with the bibliography
  for DEKL17, Ha21, Ko81 (Math. USSR-Izv. 18 (1982) no. 2 205–225), Li06 (issue 1, pp. 1–112, 2006), MPS81 (113 no. 3, first page 613), Pe13,
  Tr93 and Yu79. NP95 has no DOI; its English translation year 1996 (St. Petersburg Math. J. 7 no. 4 663–680) matches the citation in Ash,
  J. Fourier Anal. Appl. 2009. Liflyand's own list gives "(1995)", which is the Russian year. Grisvard (Pitman 1985, MSM 24) is standard
  bibliographic data, but Definition 1.2.1.1 was not re-read (book not accessible). The paper's description (graph y₂ < φ(y₁) in local
  orthonormal coordinates) agrees with the standard statement.

## Duty 5 — Build and writing rules

- **Build.** I ran three `pdflatex -interaction=nonstopmode` passes (TeX Live 2023) on a copy in `/tmp/llp_audit2/build`; all exited 0.
  After pass 3 the log has **no warnings, no undefined references or citations, and no overfull or underfull boxes**. The only grep hit
  for "warning" is the package line of `infwarerr`. Pass 1 has the expected undefined-citation warnings, and they are gone by pass 2.
- **Committed PDF versus source.** The rebuilt PDF has the same size as the committed one (475801 bytes) and also has 15 pages. The bytes
  differ only in CreationDate, ModDate and the trailer /ID, and the `pdftotext -layout` outputs are identical.
- **Author and metadata.** The title page reads "Curated by Paata Ivanisvili" (`\author{\NoCaseChange{…}}`), and the PDF Author field is the
  same string. Creator and Producer are empty (`/Creator()`, `/Producer()`). There is no PTEX banner (`\pdfsuppressptexinfo=-1`) and no XMP
  stream. The Title field is the paper's title.
- **Acknowledgment.** The last source line before `\begin{thebibliography}` is exactly the required one-sentence acknowledgment, under
  `\subsection*{Acknowledgments}`. That is the form used in every paper of the repository; in the PDF it renders as a run-in heading
  followed by the sentence, immediately before "References".
- **Names.** I searched the source, the PDF text and the bookmarks for company, lab, product and agent names. They occur only in the
  required acknowledgment sentence. "arXiv" occurs only as preprint identifiers in the bibliography.

## Verdict

**PASS WITH MINOR REVISIONS.** All mathematical items are **VALID**: items 10–16 and the whole verified core, with every fix of
`AUDIT.md` applied. Item 17 is reproduced, but two sets of reported digits are inaccurate (R1, R2). One citation lacks a hypothesis
and the original author's credit (R3). The build and the writing rules pass.

### Required changes

**R1 (§8, line 585, and Table 1, lines 604–605: the N = 256, 384 rows are not accurate to two decimals).**
- The cause is the grid factor f = 4. On that grid the square gives 10.4699 and 11.5509, which are the table's values. The exact values
  (Fejér) are 10.4872 and 11.5749. W_O at N = 384 and the linear cusps at both N are also off by 0.01.
- Rerun `code/example_o.py` for N = 256, 384 with f = 8 (M = 6152 and 9224; single-threaded, a few GB). Then update
  `code/example_o.txt` and make two edits.
- In line 585, replace "the grid factor is $f=8$ for $N\le128$ and $f=4$ for $N=256,384$. For $W_O$ the values with $f=4$ and $f=8$
  differ by $0.04\%$ at $N=64$ and $0.02\%$ at $N=128$." by "the grid factor is $f=8$. For the square the grid values differ from the
  exact values $\|\{0,\dots,N\}\|^2$ by less than $0.004$ for every $N$ in the table." I checked this claim: at f = 8 the square's errors
  are −0.0016, +0.0006, +0.0009, −0.0001, −0.0021 and −0.0035.
- Replace rows 604–605 by the recomputed values, which should be the ones below. I emulated the paper's unshifted grid, and at f = 8
  it gives W_O 30.8651 and 36.9331, linear 26.2234 and 29.5781, square 10.4851 and 11.5714. At f = 16 the rounded values are the same.
  At f = 4 the same emulation reproduces the published rows exactly. Half-shifted grids up to M = 16384, where the square is within 0.001
  of exact, give W_O 30.866 and 36.9335 and linear 26.223 and 29.5777. The H and ln² columns are unchanged.
  `256 & 10.49 & 30.87 & 26.22 & 19.85 & 11.95 & 14.56 & 30.75 & 1.00\\`
  `384 & 11.57 & 36.93 & 29.58 & 22.22 & 12.83 & 16.01 & 35.41 & 1.04\\`
  The Reading paragraph, the abstract and §1.4 (0.95–1.12) are unaffected.
- *Alternative without a rerun:* in line 592, replace "rounded to two decimals." by "rounded to two decimals; for $N=256,384$ ($f=4$)
  the $L_N$ columns may be off by up to $0.03$ (for the square the exact values are $10.487$ and $11.575$)."

**R2 (§8, line 614 "Single-point additions", and line 585).**
- "Grid factor 16" is measured against the box side, not against 3N + 1 as in the Method paragraph: the code uses M = 16·2N = 32N,
  unshifted. On that grid the minima are 0.2478 and 0.2514, as stated. Converged minima are 0.2452 (N = 8) and 0.2479 (N = 12) on the
  unshifted M = 1024 grid, and 0.2450 and 0.2480 on half-shifted M = 512 and 1024 grids.
- Only additions from the box were tested.
- Rerun `single_flip_check` with M = 1024 (a few seconds). Then replace "and computed the norm with grid factor $16$. The smallest
  increase was $0.248$ for $N=8$ and $0.251$ for $N=12$. Thus $Q_N$ is a strict local minimum of the norm under single-point additions in
  these cases," by "and computed the norm on the grid with $M=1024$ (the grid with $M=32N$ gives the same signs). The smallest increase
  was $0.245$ for $N=8$ and $0.248$ for $N=12$. Thus, in these cases, $Q_N$ is a strict local minimum of the norm under the addition of a
  single point of this box,"
- In line 585, replace "while the grid used below for $Q_8$ gives $3.3550$" by "while the grid with $M=256$ gives $3.3550$".

**R3 (§1.2, line 85, and line 142: Travaglini's Theorem 1).**
- In Travaglini's paper, a polyhedral set must contain the origin strictly in its interior. He introduces Theorem 1 (two-sided) with
  "The following theorem has been proved in [14]. Here we propose a different (perhaps more elementary) proof"; [14] is Podkorytov,
  Vestnik Leningrad Univ. Math. 13 (1981), 69–77.
- In line 85, replace "For finite unions of non-overlapping convex polyhedra with integer vertices, Travaglini \cite[Theorem~1]{Tr}
  obtained the lower bound of order $\ln^nN$, in every dimension." by "For finite unions of non-overlapping convex polyhedra with integer
  vertices that contain the origin in their interior, the two-sided bound of order $\ln^nN$ holds in every dimension; Travaglini
  \cite[Theorem~1]{Tr} attributes it to Podkorytov (Vestnik Leningrad Univ. Math. \textbf{13} (1981), 69--77) and gives another proof, in
  which the lower bound comes from Yudin's argument localised at a vertex."
- In line 142, replace "covers finite unions of non-overlapping convex polygons with integer vertices" by "covers finite unions of
  non-overlapping convex polygons with integer vertices that contain the origin in their interior".
- A separate bibitem for Podkorytov, "cited after [Tr] and [Li]" as for [Be77], is equally acceptable. Its data, from Liflyand's list:
  Vestnik Leningrad. Univ. Matem. 1980, no. 1, 51–59 (Russian); English transl. Vestnik Leningrad Univ. Math. 13 (1981), 69–77.

### Optional changes

- **O1** (Remark 6.2(a)): note that any ε < 1 works, because d(N) = N^{o(1)}. The choice ε = 1/3 is correct as written.
- **O2** (Lemma 7.1(a)): in fact g(s) ≤ s/e, since e^{−j} ≤ 1/(ej). C₁ could therefore be √2/(1 − 1/e). No change is needed.
- **O3** (Remark 7.3, line 573, last sentence): "A proof of $(\mathrm Q^*_2)$ must show that" → "So a proof of $(\mathrm Q^*_2)$ along these
  lines would have to show that".
- **O4** (§7.1, line 523, last sentence): "defeats all three." → "defeats all three when such tips are the extreme points of $W$ in every
  direction, as for the set $W_O$ below." A single thin cusp on a square does not defeat Theorem 1.5.
- **O5** (abstract): after "for convex $W$ this is a theorem of Yudin." insert "For $n\ge2$ the conjecture is open."
- **O6** (§8 Reading, line 612): "about $2.16\ln N$ for all $N$ in the table ($H(W_O)/\ln N$ lies between $2.15$ and $2.27$)" → "about
  $2.16\ln N$ for $N\ge64$ ($H(W_O)/\ln N$ lies between $2.15$ and $2.27$ for all $N$ in the table)".
- **O7** ([JS23]): add the published version, Adv. Pure Appl. Math. 15 (2024), no. 3, 12–76, doi:10.21494/ISTE.OP.2024.1173. Keep the arXiv
  number, or check that Theorem B keeps its label in the journal version.
- **O8** (§7.2, line 570): "for each ν" could cite Lemma 2.1(b),(c) directly. We have ℛ(x, y) = (1 − y, x), so
  Nℛ(x) = R(Nx) + (N, 0) with R ∈ GL₂(ℤ), and Theorem 1.5's uniformity in b is not needed.
- **O9** (Problem 9.5): the fibres are not confined to boxes of side comparable to their cubes. The box-to-cube ratio grows like λ/i, so
  the needed fibre bound is (Q*_{n−1}) with C growing with the depth. "Of the type of" is acceptable as it stands.

## Re-review (round 1)

Started 16:36 UTC, finished 16:49 UTC.

**Inputs.** `main.tex` md5 38293c88…, `main.pdf` afced374… (16 pp.), `code/example_o.py` 810721ea… and `code/example_o.txt` 44d5f81f…, as
listed in `REVISIONS.md`. I diffed them against `/tmp/llp_main_before_rev.tex`, `/tmp/example_o_before.py` and `/tmp/example_o_before.txt`.

The source diff has 16 hunks: lines 51, 85, 142, 178, 252, 476, 515, 523, 573, 585, 592, 600–605, 612, 614 and 660, and the new entry
[Po81]. All are in the body text and the bibliography. I read each hunk in context and found no new mathematical or textual error, apart from
the reproducibility sentence of §8 (RR1 below).

### My requested changes

- **R1 (Table 1, grid factor 8): applied correctly.**
  - The script now uses f = 8 for every N (M = 6152 and 9224 for N = 256 and 384). It also prints the Table 1 rows, each entry rounded once
    from the four-decimal values.
  - The new rows N = 256 (10.49, 30.87, 26.22) and N = 384 (11.57, 36.93, 29.58) agree with my own two-stage FFT on the same unshifted grid
    to four decimals (10.4851, 30.8651, 26.2234; 11.5714, 36.9331, 29.5781). My f = 16 values (30.8660, 26.2236; 36.9332, 29.5783) round to
    the same entries.
  - I recomputed the H entries of the rows N = 16, 256 and 384 with my own fibre sums. H(square) is 7.35284, 19.84560, 22.22228; H(W_O) is
    6.28469, 11.94997, 12.82932; H(linear) is 6.50099, 14.56265, 16.00457. All round to the printed entries.
  - The new Method sentence is right. My exact values ‖{0,…,N}‖² (Fejér's formula, N + 1 odd) are 4.56989, 5.79135, 7.18910, 8.75592,
    10.48715 and 11.57490. The grid errors are −0.0016, +0.0006, +0.0009, −0.0001, −0.0021 and −0.0035, so "less than 0.004" holds. The
    0.04 % and 0.02 % are the printed relative differences 3.67·10⁻⁴ and 1.70·10⁻⁴.
  - The Reading paragraph still fits the new rows. The increments per doubling run from 2.49 to 3.75 for the square, from 1.72 to 2.31 for
    the linear cusps, and between 1.30 and 1.49 for W_O (1.2990 and 1.4930 unrounded). The ratio ranges from 0.9528 to 1.1127, consistent
    with "between 0.95 and 1.12" in §1.4 and §8.
- **Correction to my round-1 report.** My R1 said that the H and ln² columns needed no change, and my proposed row N = 384 kept
  H(linear) = 16.01. That digit was a double rounding of the old three-decimal output 16.005. The value is 16.00457, so audit 1's 16.00 is
  right, and so is its 6.28 for H(W_O) at N = 16 (6.28469).
- **R2 (single-point minima): applied correctly, apart from one provenance point (RR1(b)).**
  - `single_flip_check` now runs with factors 64 and 128. It prints minima 0.24524 and 0.24512 for N = 8 (M = 1024 and 2048), and 0.24818
    and 0.24802 for N = 12 (M = 1536 and 3072).
  - My own code (`code_audit2/check_single_point.py`, unshifted grids) gives the same values on the same grids: ‖Q₈‖ = 3.35759 with minimum
    0.24512 at M = 2048, and ‖Q₁₂‖ = 3.98624 and 3.98640 with minima 0.24818 and 0.24802. The minimising points differ only among symmetric
    ties.
  - The new text of line 614 is accurate: M = 64·2N; "doubling M changes the smallest increase by less than 0.0002" (the changes are
    0.00012 and 0.00016); minima 0.245 and 0.248; a strict local minimum "under the addition of a single point of this box".
  - Line 585's "the grid with M = 1024 gives 3.3575" is right (3.35747).
- **R3 (Travaglini): applied correctly.**
  - Line 85 now states that the origin lies in the interior and credits the theorem to Podkorytov [Po]. Its new clause says the lower bound
    in [Tr] "comes from Yudin's argument localised at a vertex". I checked this against [Tr], p. 107: "When P is a convex polyhedron, the
    left hand side inequality is a consequence of a general result of Yudin [19]. When P is a polyhedral set, fix a vertex a … Now Yudin's
    proof works for the polynomial ψ_N ∗ D_N with minor changes."
  - Line 142 also states the origin hypothesis, and line 178 cites [Po].
  - The new entry [Po81] agrees with reference [14] of [Tr] and with [P2] of [Li]: Russian original 1980, no. 1, 51–59; English
    translation 13 (1981), 69–77. It is in alphabetical order. All 13 entries are cited, and no citation is undefined.
- **O1, O3–O7: applied as proposed and correct in context.** They are at lines 515, 573 and 523, in the abstract, and at lines 612 and 660.
  For O7, the note "cited from the arXiv version" settles the label question for Theorem B. O2, O8 and O9 asked for no change, so not
  applying them is fine.

### Audit 1's changes

- **R1 (Corollary 2.6, "if W is bounded").** Correct and needed, since ‖·‖ is defined only for finite sets. The corollary is used only at
  line 87, where W is bounded.
- **R2 (after Corollary 1.6).** "(H) is asserted only in the direction ξ; … it may fail in other directions" is correct. The old "holds
  only" claimed failure in every other direction. That is false, for instance, for a closed disc, which lies in class (d) and satisfies (H)
  in every direction.
- **R3 (6.28 and 16.00).** Correct; see the correction above.
- **R4.** The same as my R3; see above.
- **O1 (three-decimal ratio column).** The entries 1.113, 1.012, 0.953, 0.953, 1.004 and 1.043 are single roundings of the printed
  four-decimal ratios 1.1127, 1.0123, 0.9532, 0.9528, 1.0038 and 1.0430; none of these lies on a rounding boundary. The caption was updated
  to match ("the last column to three").
- **O4 (line 476).** The added reason is correct.
- **O5.** The same as my O6.
- **O6 (line 142).** Removing "(a larger class than ours)" is right. Nazarov and Podkorytov assume that W contains the origin, so the two
  classes are not nested. In round 1 I called the old phrase accurate; that was too generous.
- **O7 (abstract).** Correct.
- **O8 ([Po81] and the citation at line 178).** Correct; see my R3 above.
- **Not applied: audit 1's O2 and O3.** They are cosmetic, so leaving them out is fine.

### Rerun of `code/example_o.py`

I ran a copy in `/tmp/llp_audit2/rerun2/` with `OMP_NUM_THREADS=1` (and the same for the BLAS thread variables) and `python3 -B`. It exited
with code 0 after 162 s, with empty stderr. Its output is byte-identical to `code/example_o.txt` (md5 44d5f81f…). For comparison, the
pre-revision script takes about 8 s and reproduces `/tmp/example_o_before.txt`.

### Build

- **Passes and log.** I ran three pdflatex passes on a copy in `/tmp/llp_audit2/build2/`; each exited with code 0. The final log has no
  warnings, no undefined references or citations, and no overfull or underfull boxes; the only matches are `rerunfilecheck` info lines. The
  PDF has 16 pages and 478063 bytes.
- **Match with the committed PDF.** The fresh PDF differs from the committed `main.pdf` only in CreationDate, ModDate and /ID, and the
  `pdftotext -layout` outputs are identical. The committed PDF therefore matches the source.
- **Metadata, author line and acknowledgment.**
  - pdfinfo shows the title unchanged, the author "Curated by Paata Ivanisvili", empty Creator and Producer, no XMP stream, and no PTEX
    keys. The author line on page 1 is unchanged.
  - The required acknowledgment sentence is unchanged. It is still the last paragraph before the bibliography, and still the only place
    where such names occur, in both the source and the PDF text.
  - None of the 16 hunks touches the preamble, the metadata, the author line or the acknowledgment.

### Remaining required change

- **RR1 (§8, line 582, with line 585).** Since the revision, the sentence "The script `code/example_o.py` (single-threaded, about ten
  seconds) reproduces all numbers below" is untrue in three ways:
  - (a) With f = 8 for N = 256 and 384, the script takes about three minutes (162 s here; `REVISIONS.md` reports 2 min 48 s), not ten
    seconds.
  - (b) The script no longer prints line 585's "the grid with M = 256 gives 3.3550". The factor-16 run that produced it (old output line
    "N=8, h=0.5: ||Q_N|| = 3.3550") was replaced by factors 64 and 128. The value itself is right; my code gives 3.3550.
  - (c) The script does not print the exact values ‖{0,…,N}‖² behind the new "less than 0.004" sentence. Its Dirichlet kernel check covers
    only lengths 8 to 64. The bound itself is right; see R1 above.

  The simplest complete fix has three parts:
  - in the script, loop over factors (16, 64, 128) in the single-point check, and print ‖{0,…,N}‖² next to L(square), using the script's
    quadrature routine or Fejér's formula for the odd length N + 1;
  - regenerate `example_o.txt`;
  - change "about ten seconds" to "about three minutes".

  A text-only fix also works: delete "the grid with $M=256$ gives $3.3550$ and", change the run time, and qualify "all numbers below" so
  that it does not cover the exact square values.

### Optional

- **Ro1.** The script's "Table 1 rows" block prints the last column with two decimals, but Table 1 now has three. Printing `{Lf / L2:.3f}`
  there would make the block match the table verbatim.
- **Ro2 (line 142).** "(neither convex nor connected)" reads as a property of the polygons, while the intended sense is "not necessarily
  convex or connected". Line 85 ("convex or not") already makes the meaning clear.

### Verdict (round 1)

**Not yet PASS: one required change remains (RR1, the reproducibility sentence of §8).** All revisions requested by both audits are applied
correctly. Every number in Table 1 and §8 checks out independently, the rerun reproduces `code/example_o.txt`, and the build is clean. Once
RR1 is applied, and any regenerated output reproduces the printed values, the paper may be marked final. I have no further mathematical or
citation issues.

## Version 2 audit

**Status: IN PROGRESS (started 18:10 UTC). Duty 6 done; the other duties are under way.**

Audited files: `main.tex` md5 3b58a010742559d56d0dedf921ae073e, `main.pdf` md5 b560789ec3dea1aceb927255ee82b9ac (29 pp.), `code/lemma_q.py`
md5 a93ad4a8…, `code/lemma_q.txt` md5 eb9faaf8…, `code/example_o.py` md5 dfa318c9…, `code/example_o.txt` md5 8ae7a9da…. The checksums of
`main.tex` and `main.pdf` match the request and `STATUS.md`. Scratch files are in `/tmp/llp_audit2/v2/`.

### Duty 6: build, PDF, metadata

- **Build.** Three pdflatex passes on a copy in `/tmp/llp_audit2/v2/build/` all exit with code 0. The final log has no warnings, no undefined
  references or citations, and no overfull or underfull boxes. The PDF has 29 pages and 607195 bytes.
- **Match with the committed PDF.** The fresh PDF differs from the committed `main.pdf` only in CreationDate, ModDate and /ID. The
  `pdftotext -layout` outputs are identical, so the committed PDF matches the source. There are no auxiliary files in the paper directory.
- **Metadata.** pdfinfo shows Title = the new title, Author "Curated by Paata Ivanisvili", empty Creator and Producer, no XMP stream; there are
  no PTEX keys (`\pdfsuppressptexinfo=-1`). The source has `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, and page 1 shows that line.
- **Acknowledgment and names.** The required acknowledgment sentence is the unnumbered "Acknowledgments" paragraph directly before
  `\begin{thebibliography}`, worded exactly as required. A search of the source and of the PDF text finds the names of companies, labs,
  products and agents only in that sentence.
