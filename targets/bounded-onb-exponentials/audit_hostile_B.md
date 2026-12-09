# Hostile audit B — N187: `constructor_B.md` (v3) and `code_B/`

Audited: `constructor_B.md` version 3 (319 lines, "final for this pass") and all of `code_B/`, against the final paper
`paper/bounded-onb-exponentials/main.tex` (Definition `def:good`, Lemmas `lem:rescale`, `lem:invariance`, `lem:cheb`,
`lem:bessel`, Theorem `thm:A`, Propositions `prop:poly`, `prop:sharp`, Problem `prob:two`) and the earlier audited
material (`AUDIT.md`, `audit_hostile.md`, `blind_reconstruction.md`). Line numbers refer to `constructor_B.md`.
Scratch code and outputs are in `code_hostile_B/` (list in §7). Numbers tagged [arb] are certified with python-flint
ball arithmetic at 200 bits (`code_hostile_B/verify_constants.py`, `.txt`).

## Verdicts

| Claim (ledger, lines 305–315) | Verdict |
|---|---|
| B1: Theorem B1 (3.31-good pairs for {0^(n), D}, all n ≥ 1, D ∈ ℝ) | **VALID WITH FIXES** (S1; M1–M7). The constant 3.31 survives |
| B1a: Lemma 3.1 (structure of g) | VALID |
| B1a: Lemma 3.2 (identity) | VALID |
| B1a: Lemma 3.3 (Jacobi–Anger partial sums, bound a(δ) under (3.1)) | VALID (M8 cosmetic) |
| B2: Proposition B2 (sup_I \|r_l\| ≤ 4.6 for L = 3, D ≥ 1.56n) | VALID |
| N1(a): fixed-L growth n^{1/6} in the window | VALID (confirmed to n = 4096) |
| N1(b): "the switched bases of B1 are ≤ 1.4 (n ≤ 1024)" | **INVALID** (M9): they reach 1.69 on I, C ≈ 1.50 after rescaling |
| N2(a): GS with L = 3 "flat in n for D ≥ 3n, sup ≤ 1.33, n ≤ 256" | **INVALID as stated** (S2): grid artifact; resolved values 1.354 at n = 256 and increasing |
| N2(b): GS with L = 1.1 flat at D = n (central sup ≤ 1.13, n ≤ 64) | VALID (confirmed on a 20× finer grid) |
| Novelty of Theorem B1 and Lemma 3.3 | new as far as we can tell (§5) |

No fatal issue. Two serious issues. S1 is a false inequality in the proof of Theorem B1, repaired by changing one
parameter, with no stated constant changing. S2 is an under-resolved evaluation grid in the numerical evidence for
Conjecture B3(a); no proof depends on it.

## 1. Fatal

None.

## 2. Serious

### S1. Theorem B1, above regime, step (i): δ = 0.625 violates hypothesis (3.1) of Lemma 3.3 (lines 166–168)

*Claim.* "Take δ = 0.625: sin(φ_0 − δ) > 0.5698 ≥ (n−1)/Λ".

*Fact* [arb]. sin(φ_0 − 0.625) = 0.5695509 < 0.5698 (φ_0 = arccos(1/3) = 1.2309594). Step (i) needs
Λ sin(φ_0 − δ) ≥ n − 1 for all D ≥ 1.17(n+1), i.e. 1.755(n+1)·sin(φ_0 − δ) ≥ n − 1 at the switch point. With δ = 0.625,
1.755·0.5695509 = 0.9995619, so this fails for every n ≥ 4565, on 1.17(n+1) ≤ D < (n−1)/(1.5·0.5695509). For these
(n, D) Lemma 3.3 is applied outside its hypothesis and the bound |A_{n−1}| ≤ 2.86 on I is unproved. This is a gap in
the proof, not a counterexample (the lemma is far from tight, §4.3).

*Fix.* Take δ = 0.62. Then sin(φ_0 − 0.62) = 0.5736536 > 1/1.755 = 0.5698006 ≥ (n+1)/Λ > (n−1)/Λ for all n and all
D ≥ 1.17(n+1), and a(0.62) = 2.8599568 < 2.86 [arb], so steps (ii)–(iv) are unchanged. Any δ ∈ [0.6199, 0.62469]
works: the lower end comes from a(δ) < 2.86, the upper end is φ_0 − arcsin(1/1.755) = 0.6246963. The code is not affected:
`code_B/case1_constants.py` picks δ ≈ 0.6231 from its grid under the stronger condition sin(φ_0 − δ) ≥ (n+1)/Λ. Only
the write-up has the wrong δ.

### S2. N2 / Table A / evidence for Conjecture B3(a): "flat in n for D ≥ 3n, sup ≤ 1.33" is a grid artifact (lines 18–19, 204–226, 268, 313)

*Claim.* GS with L = 3 is "flat in n for D ≥ 3n (L = 3, n ≤ 256, sup ≤ 1.33)". Table A rows D/n = 3, 4, 6 read
1.30/1.32/1.33, 1.23/1.21/1.23 and 1.15/1.16/1.16 at n = 64/128/256, and line 226 says "D/n ≥ 3 looks saturated".

*Fact.* Table A takes the maximum over 241 equispaced points of I (line 205). Writing u_m = p + e_D q, |u_m|² contains
the beat term 2Re(p̄ q e^{iDx}), whose period is 2π/D = 0.0082 at n = 256, D = 3n. That is 2 grid steps (h = 1/240 = 0.0042), so the
grid cannot resolve it. I re-evaluated the *same* bases on refined grids, using `code_B/two_cluster_flint.gs_values` at
1500–2400 bits with certified ball radii ≤ 3.2e-168 (`code_hostile_B/finegrid.py`, `finegrid.txt`):

| D/n | n = 64: 241 / 1441 / 4801 pts | n = 128: 241 / 1441 / 4801 pts | n = 256: 241 / 1201 / 4801 pts | Table A (64 / 128 / 256) |
|---|---|---|---|---|
| 3 | 1.3026 / 1.3067 / 1.3071 | 1.3155 / 1.3207 / 1.3212 | 1.3256 / 1.3473 / **1.3543** | 1.30 / 1.32 / 1.33 |
| 4 | 1.2276 / 1.2287 / 1.2290 | – / – / **1.2395** | – / – / **1.2483** | 1.23 / 1.21 / 1.23 |
| 6 | 1.1533 / 1.1534 / 1.1541 | – / – / 1.1663 | – / – / 1.1709 | 1.15 / 1.16 / 1.16 |

A grid maximum is a lower bound for the supremum. So sup_I|u_510| ≥ 1.354 at n = 256, D = 3n (certified ball at the
grid point x = 0.00708), and the stated "sup ≤ 1.33" is false. On resolved grids every row rises at each doubling of n:
D = 3n by +0.014 then +0.033; D = 4n by +0.011 then +0.009; D = 6n by +0.012 then +0.005. The non-monotone 1.23/1.21/1.23
is an artifact. The maxima lie near the left end of I (x ≤ 0.041), in the endpoint layer that missing lemma (M1)
(§4.4, lines 275–282) is about. At n ≤ 256 the data cannot distinguish saturation from slow growth, and at D = 3n the
last increment is the larger one.

*Fix.* Evaluate on at least about 3D points of I (≈ 20 points per period 2π/D; e.g. 4801 points for n ≤ 256, D ≤ 6n),
or refine around grid maxima. Replace the D/n ≥ 3 entries of Table A for n ≥ 128 by the resolved values. Replace
"flat"/"saturated" by "slowly increasing at n ≤ 256 (D = 3n: 1.307, 1.321, 1.354)" in §0 (lines 18–19), line 226, §4.3
(line 268), §4.4 (line 275, "c_1 = 3 numerically suffices") and ledger N2 (line 313). Conjecture B3(a) stays a
conjecture, but its numerical support is weaker than stated.

Other numerics in §4.2 were checked for the same defect and are not affected. Table B (L = 1.1, n = 64, D/n = 1.75
and 2) is unchanged on 4801 points (2.4185, 2.4234; the maximum is at the grid point x = 0). The §4.2a central sup for
L = 1.1, D = n is 1.1227, 1.1304, 1.1303 for n = 16, 32, 64 on 4801 points, compared with 1.1227, 1.1304, 1.1227 on 241
points, so N2(b) stands (`finegrid_centre.txt`).

## 3. Minor

**M1** (lines 170–171, step (ii)). "sup_I|S_n| ≤ 2.86 + 2·0.3836·b_3 < 3.673" is false: the left side is 3.6737385
[arb]. Fix: "< 3.6738".

**M2** (lines 172–173, step (iii)). "(4/π)(arcsin v − v(1−v²)^{1/2}) ≤ 0.1754" is false: at v = 1/1.755 it equals
0.1757207 [arb], and 0.1757201 at v = 0.5698. Fix: "≤ 0.17573, so κ ≥ 0.82427". `code_B/case1_constants.txt` already
prints κ ≥ 0.8243; only the transcription is wrong.

**M3** (lines 174–175, step (iv)). With M1 and M2 the chain becomes sup_I|g| ≤ (1 + 3.6738)/0.82427^{1/2} < 5.1480 and
C_above < 5.1480·(m_3M_3)^{1/4} < 3.3048 [arb]. The stated "< 5.147" is false; "< 3.305" survives, and C = 3.31
survives comfortably. The below regime is unchanged: 3.7098·0.88858 < 3.2965.

**M4** (line 166). "v := (n+1)/Λ ≤ 0.5698" is false by 5.7e-7 (1/1.755 = 0.56980057). Fix: "v ≤ 1/1.755". All later
bounds are monotone in v and were checked at v = 1/1.755.

**M5** (line 169). The citation "(`lem:bessel`(a), Watson §13.74)" is outside the paper's lemma: `lem:bessel`(a)
assumes |Λ| ≥ 2ν, which can fail here (Λ ≥ 1.755(n+1) may be < 2n). What the proof uses is Watson's inequality
J_ν² + Y_ν² ≤ 2/(π(Λ² − ν²)^{1/2}) for Λ > ν ≥ 1/2, which the paper quotes inside the proof of `lem:bessel`. Its
hypotheses hold (ν ≤ n + 1 < Λ), also in step (iii). Fix: cite Watson §13.74(1) directly.

**M6** (lines 104–105, 110). D = 0 is included in "every real D" but not treated. For D = 0 the multiset is 0 with
multiplicity n + 1, so H = P_n (main.tex line 71), covered by `prop:poly` with C = 1. Fix: add this to the reductions.

**M7** (line 110). "n = 1: {0, D} is a progression (Theorem `thm:A`, C = (9/8)^{1/4})": `thm:A` states
(π/√3)^{1/2} ≈ 1.347; (9/8)^{1/4} is `prop:sharp`. Either is < 3.31. Fix: cite `prop:sharp`.

**M8** (line 146, Lemma 3.3). In max{0, −a, −(b+1)} the term −(b+1) is redundant (b ≥ a), and so is 0 (sin ψ > 0
because δ < min{φ, π − φ}). Cosmetic; the proof handles all cases correctly.

**M9** (N1(b); lines 13, 178, 311–312). "The switched bases of B1 are ≤ 1.4 (n ≤ 1024)" is false and unsupported.
- For L = 1.24 the polynomial block alone has sup_I|U_k∘t_L| → b_{1.24} = 1.691, attained at the ends of I. sup_I|g|
  also reaches 1.69 for small D, because g → U_n∘t_L up to a unimodular factor as D → 0.
- Computed directly (`code_hostile_B/switched_bases.py`; Miller backward recurrence, so no underflow; 6001–12001 grid
  points; 152 values of D in the below regime and 180 in the above regime): max sup_I = 1.6912 at n = 1024. After
  rescaling by (1.2) this gives C = 1.433, 1.479, 1.502, 1.503, 1.503 for n = 2, 16, 64, 256, 1024. In the above regime
  (L = 3), sup_I|g| = 1.06–1.21 and κ ≥ 0.911 (the proof needs κ ≥ 0.824).
- The cited source (§2.2, `single_point_scan.txt`) never computes L = 1.24, and its n = 1024 rows are inf/nan in the
  maximum column. The figure "1.4" is probably inherited from the v1 strategy with L = 2 (line 39).

Fix: "numerically the B1 bases are bounded on I by 1.70 before rescaling, i.e. C ≤ 1.51 (n ≤ 1024)".

**M10** (line 179). "Lemma 3.3's constant is 4× too large": over all admissible index pairs (not only symmetric ones)
the worst |A_{a,b}|/a(δ) is 0.24–0.33 for δ ∈ [0.05, 1.4] (0.328 at δ = 0.62), i.e. about 3×. Fix: "3–4×".

**M11** (lines 180–181). "The switch of L is essential for Gram–Schmidt-type bases" overstates the evidence. The data
show only that Gram–Schmidt with a fixed *semicircle* weight W_L grows like n^{1/6}; fixed weights of other shapes are
not tested. Fix: "with a fixed semicircle weight W_L".

**M12** (lines 80–82). "same" in the last column of the §2.2 table is inexact for L = 1.5 at n = 16
(`single_point_scan.txt`: crit = 1.1921, crit/n^{1/6} = 0.7510, against 1.1673 and 0.7353 for L = 3, 2.5, 2). Fix: give
the L = 1.5 entries.

**M13** (lines 198–199 and 279). "‖X^*X‖_{1→1} … grows like log n" is untagged; it is a numerical observation
(1.04–2.82 at n ≤ 64) plus a heuristic. Fix: tag [numerical]/[heuristic].

## 4. Checks that passed

### 4.1 Theorem B1 (apart from S1, M1–M7)
- **Reductions.** For D < 0, `lem:invariance`(ii) applies (x ↦ 1 − x maps H({0^(n), D}) onto H({0^(n), −D}) and
  preserves I, 3I). For n = 1, `thm:A` applies.
- **Framework (§1).** Checked: ∫W_L = 1; W_L dx = (2/π)(1 − t²)^{1/2}dt; m_L, M_L, M_L/m_L = b_L; |U_k| ≤ (1 − t²)^{−1/2}
  ≤ b_L on I; c_k = (2/Λ)i^k(k+1)J_{k+1}(Λ) = i^k(J_k + J_{k+2}) (DLMF 10.6.1); Σ|c_k|² = 1.
- **Formula (1.2)** is `lem:rescale` with m = m_L, M = M_L: (M_L/m_L)^{1/2} = (1 − L^{−2})^{−1/4} and
  (m_LM_L)^{1/4} = (2/(πL)^{1/2})(1 − L^{−2})^{1/8}. Values [arb]: 0.8885793 for L = 1.24 and 0.6419488 for L = 3.
- **C-admissibility, exactly as in `def:good`.** With λ = (m_LM_L)^{−1/2}: λW_L ≥ (1 − L^{−2})^{1/4} on I, since
  I ⊂ [α, β]. Also λW_L ≤ (1 − L^{−2})^{−1/4} on [α, β] = [(1−L)/2, (1+L)/2] ⊂ [−1, 2] = 3I (equality for L = 3) and
  λW_L = 0 elsewhere. So λW_L is C-admissible for every C ≥ (1 − L^{−2})^{−1/4}, which is 1.3005 (L = 1.24) or 1.0299
  (L = 3).
- **Orthonormality and boundedness.** Gram–Schmidt of 1, …, x^{n−1}, e_D in L²(W_L) gives U_k∘t_L followed by
  e^{iD/2}R/‖R‖ (Lemma 3.1). Multiplying by λ^{−1/2} keeps the basis orthonormal in L²(λW_L) (`lem:rescale`). The bound
  B in (1.2) has to cover the polynomial block too: B = max(b_L, sup|g|), which equals the sup|g| bound in both regimes
  (3.7098 ≥ 1.691 and 5.148 ≥ 1.061). `case1_constants.py` uses max(B, b) accordingly. Final constants: C = 3.2965
  (below) and 3.3048 (above), both < 3.31.
- **Lemma 3.1.** Orthogonality integral, Parseval and the projection argument re-derived.
- **Below regime.**
  - Step 1: Sturm comparison for u = x^{1/2}J_μ gives J_μ > 0 on (0, (μ² − 1/4)^{1/2}], and (μ² − 1/4)^{1/2} ≥ 0.986μ >
    θμ ≥ Λ for μ ≥ 3.
  - Step 2: q_{μ−1} = Λ/(2μ − Λq_μ) follows from J_{μ−1} + J_{μ+1} = (2μ/Λ)J_μ, with J_{μ−1} ≠ 0 by Step 1. Base: q_μ → 0
    for fixed Λ, so q_μ ≤ r for all large μ. Inductive step: uses q_μ > 0, Λ ≤ θ(n+1), and that Λ/(2μ − Λr) increases
    in Λ and decreases in μ. Since the base can be taken arbitrarily far out, the induction reaches every μ ≥ n + 1.
  - Step 3: telescoping of the ratios, tail factor 1/(1−r) + r/((n+1)(1−r)²) with worst case n = 2, and ‖R‖ ≥ |c_n|.
  - Numbers [arb]: r = 0.4296560, tail factor 2.1936045, b_{1.24} = 1.6911886, product 3.7097990 < 3.7098,
    C_below = 3.2964506.
- **Above regime.**
  - (ii) Watson within its hypotheses (Λ ≥ 1.755(n+1) > n + 1 ≥ ν ≥ 2): |J_ν| ≤ (2/(πΛ))^{1/2}(1 − v²)^{−1/4} ≤ 0.3835856
    < 0.3836 [arb].
  - (iii) Integral comparison: f(u) = u²(Λ² − u²)^{−1/2} increases on [0, Λ), so Σ_{ν=1}^{n} f(ν) ≤ ∫_1^{n+1} f ≤
    ∫_0^{n+1} f (n + 1 < Λ). This is the right direction for an upper bound. The closed form is
    (Λ²/2)(arcsin v − v(1−v²)^{1/2}), and it increases in v (derivative 2v²(1−v²)^{−1/2}). Only the numerical value is
    off (M2).
  - (iv) |R| ≤ 1 + |S_n| on I and ‖R‖ = κ^{1/2}.
- **Code.** `case1_constants.py` agrees with the corrected chain (sup_I|S_n| ≤ 3.6725, κ ≥ 0.8243, sup_I|g| ≤ 5.1465,
  C = 3.3038). Rerun output is identical.

### 4.2 Lemma 3.2
Re-derived using U_1 = 2T_1, U_k − U_{k−2} = 2T_k and i^{−k}J_{−k} = i^kJ_k. A rerun of `check_identity_JA.py` gives
identical output (identity checked to 50 digits).

### 4.3 Lemma 3.3
- **Proof re-derived.**
  - Generating function exp((Λ/2)(w − 1/w)) at w = iζ.
  - Cauchy representation with K(ζ) = G(ζ)[(z/ζ)^{b+1} − (z/ζ)^a]/(z − ζ); the singularity at ζ = z is removable.
  - |G(re^{iψ})| = exp(−(Λ/2)(r − r^{−1})sin ψ). For c < 0, −c log r ≤ −c(r − r^{−1})/2, so |G||ζ|^{−c} ≤ 1 when
    Λ sin ψ ≥ −c, which is (3.1) for c = a. The case c = b + 1 is redundant, and c ≥ 0 is trivial.
  - Unit-circle remainder: (2/π) log cot(δ/4), using ∫dθ/sin(θ/2) = 2 log tan(θ/4).
  - Outer arc: 2δρ/(π(ρ−1)). Radial segments: (ρ−1)/(π sin(δ/2)), since |1 − re^{iδ}| increases for r ≥ 1.
  - The optimum ρ − 1 = (2δ sin(δ/2))^{1/2} gives a(δ).
  - Values [arb]: a(0.2) = 3.3082369, a(0.3) = 3.1144369, a(0.6) = 2.8677699, a(0.62) = 2.8599568, a(0.625) = 2.8581105.
- **Stress test** (`check_lemma33.py`). For fixed (Λ, φ, δ) the worst admissible |A_{a,b}| equals diam{P(k): k ≥ −M−1},
  where P is the cumulative sum and M = ⌊Λ min sin ψ⌋. Over 9 values of Λ ∈ [0.5, 3000], 217 values of φ and 8 values of
  δ, the worst ratio to a(δ) is 0.24–0.33. There is no violation. Double-precision Bessel values agree with arb at
  2000 bits to 3e-15.
- **Side observation, not a defect** (`all_partial_sums.py`). Numerically, *all* partial sums, with no condition (3.1),
  satisfy sup_{a≤b}|A_{a,b}(φ)| ≤ 1.54 for Λ ∈ [0.5, 3000]: 1.47 for Λ ≥ 100, on 1441 values of φ, resolved for
  Λ ≤ 316. So, numerically, (3.1) is not needed for an O(1) bound; it comes from the proof method. A proved uniform
  bound without (3.1) would remove the restriction D ≥ 1.56n in Proposition B2.

### 4.4 Proposition B2
- **Isometry.** ‖f‖²_{L²(W_L)} = (2/π)∫_0^π|f(cos φ)|² sin²φ dφ = (1/π)∫_{−π}^{π}|f(cos φ) sin φ|²dφ, onto the odd
  functions.
- **Projection.** U_k ↦ sin((k+1)φ), so P_{n−1} ↦ span{sin jφ : 1 ≤ j ≤ n}. On odd functions the orthogonal
  projection onto this span is the symmetric partial sum s_n. Since s_n is linear on all of L²(𝕋), it may be applied to
  Ee^{±imφ} separately.
- **Index pairs** (m = l + 1). s_n(Ee^{imφ}) = e^{imφ}A_{−n−m, n−m} and s_n(Ee^{−imφ}) = e^{−imφ}A_{−n+m, n+m}.
  Condition (3.1) reads Λ sin ψ ≥ n + m and Λ sin ψ ≥ n − m, and the first dominates. On I, sin φ ≥ b_3^{−1}.
- **Numbers** [arb]. (4/3)/sin(φ_0 − 0.2) = 1.5543774 < 1.56 and b_3(1 + a(0.2)) = 4.5695753 < 4.6.
- **Numerical check** (`check_lemma33.py`). The Fourier-side formula agrees with the direct projection Σ_k X_kl U_k
  (exact cross-Gram of `lem:cheb`(b)) to 4e-14. max_l sup_I|r_l| ≤ 1.20 for n ≤ 128, D/n ∈ {1.56, 2, 3}, against the
  bound 4.57.

### 4.5 N1(a): fixed L
`window_growth.py` (Miller recurrence; cross-checked against `code_B/single_point_scan.g_sup` to 6 digits):

| L | max sup_I\|g\| for n = 16 / 64 / 256 / 1024 / 4096 | ratio per factor 4 (4^{1/6} = 1.260) |
|---|---|---|
| 3 | 1.2267 / 1.6187 / 2.0699 / 2.5855 / 3.2456 | 1.32, 1.28, 1.25, 1.255 |
| 1.24 | 1.3943 / 1.6770 / 2.0700 / 2.5830 / 3.2456 | 1.20, 1.23, 1.25, 1.257 |

For large n the maxima lie inside the windows [2/L, 2/(L²−1)^{1/2}], and max/n^{1/6} → 0.81. This confirms the n^{1/6}
law up to n = 4096. It also fills in the n = 1024 rows of `single_point_scan.txt`, which are inf/nan in the maximum
column; their underflow for D ≪ n is avoided here by the ratio recurrence.

### 4.6 N2: arithmetic and precision setup
mpmath at 300 digits (`two_cluster_gs.py`) and python-flint balls at 1500–8000 bits with a radius filter
(`two_cluster_flint.py`) are adequate. s_min(I − X^*X) is tiny only for D ≲ 2n, and the ball arithmetic certifies
every reported value. An independent implementation (`independent_gs.py`: Gram matrix by Gauss quadrature for the
semicircle weight at 80 digits rather than the Bessel cross-Gram, then Cholesky) reproduces code_B to 4 digits: 1.2881,
1.1667, 1.4769, 1.2231 for n = 8, 16 and D/n = 1, 3. A rerun of `two_cluster_gs.py` at n = 8 is identical. The defect is
the evaluation grid (S2), not the arithmetic.

## 5. Novelty

- **Theorem B1.** The paper lists exactly this configuration as open (main.tex line 552: "as a further test case that
  is not an instance of Problem prob:two, the point 0 with multiplicity n ≥ 2 together with one point at distance of
  order n"). Theorem B1 settles it for all D. We found no prior result. The ingredients are classical: Sturm
  comparison, the Bessel ratio recursion, Watson's (Nicholson's) inequality, and the Chebyshev-U expansion of e^{iΛt}.
- **Lemma 3.3.** An equivalent form: the degree-m Chebyshev partial sums of e^{iΛt} (equivalently, Fourier partial
  sums of e^{iΛ cos φ}) are bounded by an absolute constant at points where m ≤ Λ sin ψ on a δ-neighbourhood, i.e.
  below the turning point, uniformly in Λ and m. The truncation bounds we found are all in the opposite regime,
  truncation order above the argument, where the Bessel tail is small:
  - Carayol–Collino, M2AN 38 (2004) 371–394 (spherical Jacobi–Anger series, truncation order ≈ v + const·v^{1/3}
    above the argument v, up to a Lambert-W factor);
  - explicit 2-D fast-multipole bounds, arXiv:1806.08512 (p ≥ |y|);
  - Jacobi–Anger degree bounds for qubitized Hamiltonian simulation, arXiv:2608.02734 (d > αt).

  Partial sums with general index ranges are Lommel functions of two variables (Watson §16.5) at |w| = |z|. We found
  no uniform bound in that regime; the cited works on Lommel functions and Neumann series give integral
  representations and convergence results only. Verdict: new as far as we can tell. The method (Cauchy integral for
  the partial sum, outward contour shift using |G| ≤ 1 off the unit circle) is standard, so the lemma should be
  presented as elementary, as the constructor does.
- **Searches** (web, 2026-12-09): "Jacobi–Anger truncation error bound", "uniform bound partial sums Jacobi–Anger
  expansion", "Lommel functions of two variables uniform bound", "Neumann series of Bessel functions partial sums
  bound".

## 6. Corrected text for the above regime of Theorem B1 (drop-in)

"Λ = 1.5D ≥ 1.755(n+1), v := (n+1)/Λ ≤ 1/1.755. (i) Take δ = 0.62: sin(φ_0 − δ) > 0.5736 > v > (n−1)/Λ, so by Lemma 3.3
(a = −(n−1), b = n − 1) |A_{n−1}(φ)| ≤ a(0.62) < 2.86 on I. (ii) Watson §13.74(1) (Λ > ν ≥ 1/2) gives, for
ν ∈ {n, n+1}, |J_ν(Λ)| ≤ (2/(πΛ))^{1/2}(1 − v²)^{−1/4} ≤ 0.3836 (Λ ≥ 5.265). By Lemma 3.2,
sup_I|S_n| ≤ 2.86 + 2·0.3836·b_3 < 3.6738. (iii) … = (4/π)(arcsin v − v(1−v²)^{1/2}) ≤ 0.17573, so κ ≥ 0.82427.
(iv) sup_I|g| ≤ (1 + 3.6738)/0.82427^{1/2} < 5.1480 and C = max{(9/8)^{1/4}, 5.1480·0.64195} < 3.3048."
Each inequality is checked in `verify_constants.txt` (section "corrected chain"; all True). Also add the D = 0 case
(M6) and cite `prop:sharp` for n = 1 (M7).

## 7. Files in `code_hostile_B/` (evidence only; single-threaded, run with `nice -n 10`, `timeout 600`)

- `verify_constants.py` / `.txt`: arb certification of every B1/B2 constant, the admissible δ window, the n ≥ 4565
  failure of δ = 0.625, and the corrected chain.
- `check_lemma33.py` / `.txt`: Lemma 3.3 over all admissible (a, b); tails violating (3.1); the Proposition B2
  identity and remainder sizes.
- `all_partial_sums.py` / `.txt`: sup over all index ranges (side observation in §4.3).
- `switched_bases.py` / `.txt`, `switched_bases_large.txt`: the actual Theorem B1 bases, n = 2…1024 (M9).
- `window_growth.py` / `.txt`: fixed-L growth up to n = 4096 (N1(a)).
- `independent_gs.py` / `.txt`: independent two-cluster Gram–Schmidt (N2 cross-check).
- `finegrid.py` / `.txt`: Table A and Table B on refined grids (S2).
- `finegrid_centre.py` / `.txt`: §4.2a central sup on refined grids (N2(b)).
- Reruns of `code_B` (copies in /tmp): `case1_constants.py` and `check_identity_JA.py` give identical output;
  `two_cluster_gs.py` at n = 8 is identical.
