# Paper audit 2 (independent referee) — `paper/nazarov-q9/main.tex`

## Verdict: PASS WITH MINOR REVISIONS

No mathematical error was found. Every proof was checked line by line (Sections 1–8). Each statement agrees with the
verified record `targets/nazarov-q9/AUDIT.md`:

- Theorems A–D;
- Lemmas 2.2, 3.1, 4.1–4.6, 6.1, 6.2;
- Theorem 6.3 and Corollaries 5.1, 6.4;
- Proposition 7.1 and Corollary 7.2;
- Theorem 8.1 and Corollary 8.2.

Independent numerics support the transfer inequality, the terminal-diagonal mechanism and the proportion of good phases,
and they reproduce the paper's evidence numbers. All tight constants hold in interval arithmetic. The probabilistic
inputs are quoted in their correct form. The quotation of Problem 9 is exact, and the bibliography data are correct. No
earlier solution was found (search up to December 2026). The writing rules are respected, and the paper compiles
cleanly to 19 pages.

### Required revision (presentation only; no mathematics changes)

**R1.** Theorem C (lines 93–99) is the formal statement of the lower bounds. It states only the ln ln K bounds, and in
line 98 the ln ln log₂Λ span bound. The headline claims of the abstract (line 47: "c ln K − C′ ≤ C(K)", "C(K) is of
order log K", "the best constant is of order log log Λ") rest on Theorem 8.1 (line 580) and Corollary 8.2 (line 626).
In the introduction these appear only in prose (line 111). State them among the main results: for example, add to
Theorem C "C(K) ≥ 1.9·10⁻⁸ ln K − 10⁻⁵ for every K ≥ 2 (realized with λ_t = 2^{−t}), and for Λ ≥ 2 the best constant
for λ_k ∈ [λ_*, Λλ_*] is at least 1.56·10⁻⁸ log₂log₂Λ − 5.5·10⁻⁷", or state them as a separate main theorem. Then
shorten line 111 and adjust the Organization paragraph (line 130) accordingly.

### Optional suggestions (not required)

- **O1 (line 96).** The bound 6.1·10⁻⁶ ln ln K − 10⁻⁴ is dominated by (3/344) ln ln K − 0.03 wherever it is positive.
  It is positive only for ln ln K > 16.39, where the second bound exceeds 0.11. It is worth one half-sentence that it is
  kept as the explicit form of the Section 4 construction (Corollary 5.1).
- **O2 (line 616; Section 8, Step 2).** The constants 0.972816 and 0.0723879 are correct, but their margins are only
  6.5·10⁻⁷ and 4.3·10⁻⁷. Step 3 (line 618) needs only P(Ω_k) ≥ ρ = 0.05, so rounder constants would make the chain
  visibly robust. For example: window length > 0.97, Gaussian mass ≥ 0.97·φ(1.8326) ≥ 0.0721, P(ℰ_k) ≥ 0.0712, and
  P(Ω_k) ≥ 0.75·0.0712 = 0.0534 ≥ 0.05. (In Lemma 4.4(iii), line 346, φ(1.9347) ≥ 0.061392 also has margin 3.2·10⁻⁷.
  There the slack is genuinely small, as Remark 4.5 explains.)
- **O3 (line 655; Section 9).** The frequencies "0.017, 0.058 and 0.075" come from 120 points. The exact probabilities
  for a central start, computed by binomial sums, are 0.0151, 0.0303 and 0.0606. A rerun with another seed gave 0,
  0.025 and 0.042. Report the exact values, or add standard errors (about 0.012–0.024).
- **O4 (line 123).** "W_k ≈ 8^k" hides a factor 2(3k+1), since W_k = (3k+1)·2^{3k+1}. Consider writing W_k = r_k2^{r_k}.
- **O5 (code only, not in the paper).** The docstring of `code/cascade_mc.py` says w_i = c·√((N−i)/2), but the code and
  line 657 use √((N−i+1)/2).

For independence, I did not read `AUDIT_paper_1.md` or `paper/nazarov-q9/STATUS.md`. No git write command was used. All
scratch work is in `/tmp/audit2` (at most 2 cores).

---

## 0. Independent plan (written before reading the paper's proofs; only the problem text of W001 Problem 9 had been read)

This section is kept verbatim from the first version of this file.

Notation: f_k = 1_{B_k}, {B_k} a partition of [0,1); I_m(x) = dyadic interval of length 2^{-m} containing x; E_m = conditional
expectation on the dyadic sigma-algebra of level m; P(B | F_m)(x) = E_m 1_B(x).

(i) Counterexample through a dyadic model with offsets (lambda_k = 2^{-k}).
- Dyadic model: S(x) = sup_{n in Z} Z_n(x), Z_n(x) = sum_k E_{n+k} 1_{B_k}(x) (colour k read at level n+k; n is the common offset).
- Transfer: I_m(x) is contained in [x-2^{-m}, x+2^{-m}] (length 2^{1-m}), so A(f, x, 2^{-m}) >= E_m f(x)/2; with t = 2^{-n},
  lambda_k t = 2^{-n-k}, hence M(x) >= S(x)/2 pointwise. To check: open/closed endpoints (measure zero), levels n+k < 0
  (interval longer than [0,1)), points near the ends of [0,1).
- Obstruction to keep in mind: for a FIXED offset n, Z_n = sum_m P(C = m-n | F_m) (C = colour of x) has E[Z_n] <= 1 and
  E[Z_n - (part up to level m) | F_m] <= 1 for every m; by the Garsia-Neveu (John-Nirenberg) lemma Z_n has an exponential
  tail with absolute constants. So no single offset can give a weak-(1,1) counterexample; the offset must be chosen in
  hindsight (sup over n) and the counterexample needs many offsets with (nearly) independent chances, each of probability
  about e^{-Cy} of giving Z_n >= y.
- Construction I would try: B_k built from blocks of binary digits so that the colour read along a diagonal moves one colour per
  level on a run of "good" digits (density about 1/2 of the next colour in the sibling half), restart in a new block/phase after a
  bad digit, colours cycled so that different blocks use different offsets; then a positive proportion of x have a long good run
  in some block.
- Points to verify in any such construction: the colour sets must form a partition (no colour is used twice in one interval at
  conflicting densities); sum ||f_k||_1 = 1 exactly; the good event is a union of dyadic intervals of the claimed measure.

(ii) The log K lower bound and the matching upper bound.
- Lower bound: with ~K^c offsets/phases and independent-looking chances P(Z_n >= y) >= e^{-Cy}, choose y = c' log K so that a
  set of measure >= c'' has S >= y; then y |{M > y/2}| >= c log K while sum ||f_k||_1 = 1, so C(K) >= c log K. The
  probabilistic input would be a CLT/large-deviation or longest-run estimate for i.i.d. digits plus a second-moment or
  disjointness argument across phases. Anything giving more than log K must be wrong (see upper bound).
- Upper bound: M <= sum_k M f_k (centred Hardy-Littlewood maximal function, weak (1,1) with an absolute constant) and the
  Stein-Weiss lemma ||sum_{k<=K} g_k||_{L^{1,inf}} <= C (1 + log K) sum_k ||g_k||_{L^{1,inf}} give C(K) <= C (1 + log K).
  Dyadic sanity check: the integral of S over [0,1) is at most sum_k |B_k| (1 + log(1/|B_k|)) <= 1 + log K.
- Things to check in the paper: the exact form of the probabilistic inequalities used (constants, lattice vs non-lattice,
  third-moment ratio), whether the "good" sets for different offsets are handled by disjointness or by a union bound, and
  that the final constant is absolute and the dependence on K is exactly log K (not log K / log log K, not sqrt K).

---

## 1. The proofs checked against the plan

**How the paper compares with the plan.**

- **(i) Dyadic model and transfer.** These are exactly as planned: 𝒮(x) = sup_a Σ_j dens(E_{j−a}, D_j(x)), with a = −n.
  - Lemma 2.2 (lines 155–165) handles the plan's three check items. Levels t+a < 0 are dropped as nonnegative terms.
    D_j(x) ⊂ (x − 2^{−j}, x + 2^{−j}) with strict inequalities. Near the ends of [0,1) the averages only see f_t = 0
    outside [0,1).
  - The fixed-diagonal obstruction appears as "integral ≤ 1 per diagonal" (line 166) and in the remark of Section 8
    (line 641). The paper never needs the Garsia–Neveu lemma itself; Section 7 proves the related submultiplicativity
    dichotomy.
  - The construction differs from my plan. Labels are level sets of a weighted digit sum, so densities form a nearly
    Gaussian profile, and a diagonal moves one unit per level relative to the centre. It still realizes the planned
    "runs of good phases, restarted with a fresh offset" (Lemma 4.6). The offset a_r is chosen at the start of each
    block (F_{J_{k_r}}-measurable) instead of cycling colours.
  - All three of the plan's verification points hold. The E_t partition [0,1) (line 220). The total mass is exactly 1.
    The good events are expressed through conditional probabilities on atoms of F_j, which are dyadic intervals.
- **(ii) The log K bound.** The paper takes a cleaner route than the plan's "many independent offsets with chance
  e^{−Cy}":
  - A single hindsight offset (the terminal diagonal a*, Section 8) gains γ in each phase where Ω_k holds.
  - E ν ≥ 0.0536 m, and a reverse-Markov counting step gives |{ν ≥ ρm/2}| ≥ 1/40.
  - With K ≤ 2^{6m+29} labels this gives 𝒮 ≳ m ≍ log K.
  - The upper bound is exactly the planned Stein–Weiss argument with explicit constants (Lemma 3.1, Theorem B).
- **The plan's specific checks.**
  - Berry–Esseen is used in its non-identically distributed form with the correct third-moment ratio.
  - The lattice issue is avoided by convolving with the Bin(L, ½) tail (Lemma 4.3), which is the role of the tail digits.
  - Level ranges [J_k, h_k] are disjoint, so contributions add and no union bound is needed.
  - The dependence on K is exactly log K, matching the upper bound up to constants.

**Section by section** (✓ = verified line by line):

- **§1 (lines 50–131).**
  - Reformulation (Q) is correct, including that {M>y} versus {M≥y} is immaterial.
  - Equal λ: M is M_HL of the sum. Equal f_k: the mixture of centred interval averages is an average against an even,
    radially nonincreasing density, so M ≤ K·M_HL f. ✓
  - The example Σ_k M_HL 1_{[(k−1)/K, k/K)} ≥ ½ ln(K/2) on [0,1) (line 68) holds, because the sum is at least
    ½ H_{⌈K/2⌉}. ✓
  - The mechanism paragraph (line 121) matches the proofs: 0.98 ≤ 0.984375, γ, and q₀.
- **§2 (lines 132–168).** C(1) = C_HL ✓. Lemma 2.1 (monotone convergence) ✓. Lemma 2.2 (transfer) ✓. Per-diagonal
  integral ≤ 1 ✓.
- **§3 (lines 169–199).**
  - Lemma 3.1 ✓: δ = y/(4K), the truncation identity off U, layer cake ∫_δ^y μ(g>σ)dσ ≤ a ln 4K, Chebyshev at ¾y.
  - Theorem B(i) ✓.
  - Theorem B(ii) ✓: classes [2^qλ_*, 2^{q+1}λ_*), 0 ≤ q ≤ N−1, valid since 2^N > Λ; A(f, x, λs) ≤ 2A(f, x, Λ_q s).
- **§4 (lines 200–385).**
  - (4.1): T ≤ (16/7 + 1)s₁³ < 4s₁³ ✓.
  - (4.3)–(4.5): conditional laws and the increment 1 − w(b − ½) ✓.
  - (4.6), (4.7) ✓.
  - Lemma 4.1 and its interval consequence with 2Δ ✓ (limit from the left).
  - Lemma 4.2 ✓.
  - Lemma 4.3 ✓:
    - binomial local bound: P_n ≥ 1/(2√n) by induction; ratio ≥ e^{−1−2/√L}; 0.26 ≥ ¼;
    - |c − ER′| ≤ σ′ + √L/2, so |α′|, |β′| < 1.0091;
    - Δ ≤ C₀u_k/(2σ′); (0.2397 − 0.0887)/4 ≥ 0.0377 ≥ 1/32.
  - Lemma 4.4 ✓:
    - (i) 1/(32·1.033) ≥ 1/33.06, and η/33.06 > 3.02·10⁻⁴;
    - (ii) Kolmogorov with λ = 0.8 n_k;
    - (iii) window centre ≤ 1.9/√0.99, half-width 0.025/√0.99, Berry–Esseen error 2·0.7975/1989.9, product
      0.002282·0.984375 > 1/450.
  - Remark 4.5 (c* = 0.82233…; fails for C₀ = 1) ✓.
  - Lemma 4.6 (tower property; disjoint ranges) ✓. Proof of Theorem A ✓.
- **§5 (lines 387–435).**
  - Corollary 5.1 ✓, including both small-K cases and the condition that the right-hand side is positive only for
    log₂K > 1.9000114·10⁷.
  - Theorem D(i)–(iii) ✓; (iii) holds for p = ∞ as well.
  - Last assertion of Theorem C ✓. Remark 5.2 (balls: Q_j ⊂ B(x, √d·2^{−j}); cubes 2^{−d}) ✓.
- **§6 (lines 437–531).**
  - Lemma 6.1 ✓ (averaging over v ∈ [W, 2W)).
  - Lemma 6.2(i) ✓ (independent geometric G_k).
  - Lemma 6.2(ii) ✓: χ, G′, H independent given χ = 1; g₁ = 2^r, g₂ = 3·2^{r−1} − 2; e^{−1} − e^{−11/8} > 0.115;
    Markov gives P(H ≥ W/2) ≤ 2/7.
  - Theorem 6.3 ✓ (Step 1 range condition; 8/70 < 0.115; (1 − e^{−86A})^n ≤ e^{−3}).
  - Corollary 6.4 ✓ (N(A) + 1 ≤ 2^{4n_A+5}; constants).
- **§7 (lines 533–575).**
  - Proposition 7.1 ✓: the stopping level J* gives a disjoint dyadic family with union {𝒮 > λ}; splitting at J* uses
    V_{J*−1} ≤ λ and the restricted partition of Q; the dichotomy follows, with alternative (b) by Lemma 4.6.
  - Corollary 7.2 ✓: 𝒮 ≤ Σ_t M^d 1_{E_t}; Lemma 3.1 gives ω_K(λ_K) ≤ ½ for λ_K = 2 + (8/3) ln 4K, hence
    |{𝒮 > λ}| ≤ 2·2^{−λ/λ_K} and ∫𝒮 ≤ 2λ_K/ln 2.
  - The remark at line 566 (unbounded averages ∫𝒮 would already suffice) follows from the dichotomy.
- **§8 (lines 576–644).** Theorem 8.1 ✓, step by step:
  - Step 0: a* is an integer because L is even, and Y_{J_{m+1}}(a*) = 0.
  - Step 1: Lemma 4.3 applies pointwise for every integer offset, so hindsight is harmless.
  - Step 2: Ω_k ⊃ ℰ_k ∩ ℰ′_k; independence holds because the two events use disjoint digits; Kolmogorov gives 0.25;
    Var Ξ_k and d_k lie in the stated ranges; the window length, endpoint modulus and Berry–Esseen bound
    Σ E|ξ|³ ≤ s_k Var Ξ_k all hold.
  - Step 3: E ν ≤ ρm/2 + m·P(ν ≥ ρm/2).
  - Step 4: m ≥ log₂K/7 for log₂K ≥ 245; 9.375·10⁻⁸/7 ≥ 1.339·10⁻⁸; 1.339·10⁻⁸/ln 2 ≥ 1.93·10⁻⁸.
  - Corollary 8.2 ✓ (m = ⌊(log₂log₂Λ − 29)/6⌋, 2^T < Λ, 9.375·10⁻⁸/6 = 1.5625·10⁻⁸).
- **§9–10 (lines 646–685).** Accurate descriptions of the scripts and their outputs (see §2.5 below). The open questions
  are well posed.

## 2. Independent numerics (evidence only; code in `/tmp/audit2`)

### 2.1 Exact continuous M for step functions; transfer M ≥ 𝒮/2

**Algorithm.** Leaves of length 2^{−D} carry labels, and the configuration is f_t = 1_{E_t}, λ_t = 2^{−t}. For a point x
and dilation u, Σ_t A(f_t, x, 2^{−t}u) = 1 + ½ Σ_{b: u_b ≤ u} δ_b(1 − u_b/u). Here u_b = 2^t|x − e_b| runs over the
endpoints e_b of the maximal runs of each E_t, and δ_b = ±1 is the slope change.

- The function is continuous, and monotone between breakpoints. It equals 1 at 0+ and 0 at ∞.
- Hence M(x) = max(1, max_b value at u_b), accumulated in exact integer arithmetic.
- Validation: on 40 random small configurations (200 points) it agrees with direct evaluation to 2·10⁻¹⁶, and a dense
  grid never exceeds it.

𝒮(x) is computed exactly from the label histograms of the D+1 dyadic ancestors, including the levels below the leaves.
At every point I also verified the exact rational inequality Σ_t A(f_t, x, 2^{−t−a*}) ≥ 𝒮(x)/2 at the maximizing
diagonal a*; this is the precise content of Lemma 2.2.

| instance (points: half leaf centres, half random interior) | D | labels | min M/(𝒮/2) | max 𝒮 |
|---|---|---|---|---|
| paper construction s = (2,1), L = 4 (400 pts) | 9 | 23 | 1.246 | 2.48 |
| paper construction s = (2,1), L = 8 (400) | 13 | 27 | 1.303 | 2.33 |
| paper construction s = (3), L = 6 (400) | 15 | 61 | 1.372 | 2.59 |
| paper construction s = (4), L = 0 (400) | 16 | 129 | 1.691 | 1.75 |
| paper construction s = (2), L = 12 (400) | 16 | 29 | 1.429 | 2.14 |
| §6 stopping time, blocks (7,4), N = 16 (300) | 16 | 17 | 1.973 | 1.25 |
| §6-type stopping time, blocks (4,3,2), N = 14 (300) | 14 | 15 | 1.675 | 1.50 |
| random labels D = 10, 12, 12; T = 5, 30, 200 (300 each) | — | — | 1.333 | 2.25 |
| random dyadic partition D = 14, T = 40 (300) | 14 | 41 | 1.469 | 2.15 |
| first/last leaves, both sides of ½, points 2^{−30} from an endpoint (72) | — | — | 1.0645 | — |

The transfer inequality holds at every point. The exact check at a* never failed. The factor ½ is nearly sharp at
points next to dyadic endpoints, where the ratio falls to 1.06.

### 2.2 Growth of 𝒮 along the terminal (hindsight) diagonal; toy size, exact label laws

The toy parameters are those of the Remark in Section 8: s_k = 4·2^{m−k}, L = 256, and 400 random points with a seed of
my own. The gain in phase k is g_k = Σ_{J_k ≤ j < J_{k+1}} π_j(j − a* − μ_j), with π_j built by exact sparse
convolution. My code was written before I looked at `terminal_toy.py`, which uses the same definition.

| m | mean g_k, k = 1..m (mine) | Σ_k g_k (mine) | paper (line 641; script output ± s.e.) |
|---|---|---|---|
| 3 | 0.309 0.326 0.350 | 0.985 | 1.02 (1.015 ± 0.015) |
| 4 | 0.323 0.329 0.339 0.350 | 1.341 | 1.33 (1.332 ± 0.018) |
| 5 | 0.329 0.322 0.323 0.335 0.339 | 1.647 | 1.66 (1.655 ± 0.021) |
| 6 | 0.316 0.313 0.330 0.331 0.343 0.347 | 1.979 | 1.99 (1.989 ± 0.025) |

- The gain is linear in m, about 0.33 per phase. It agrees with the paper within sampling error, and the paper's range
  "0.31 to 0.36" is confirmed.
- The full 𝒮 (supremum over all diagonals, all levels) also grows. Its mean is 1.862 for m = 3 (200 points), 2.159 for
  m = 4 (40 points) and 2.455 for m = 5 (16 points). It always exceeds the terminal diagonal (minimum excess 0.026).
  For m = 3 and 4 the maximizing diagonal was never a* itself.

### 2.3 Proportion of good phases

**Toy size.** The event Ω_k (max over the first ⌈ηn_k⌉ levels of |Y_j(a*)| ≤ 0.91 n_k) occurs in 0.28–0.39 of the
phases, so the mean ν/m is 0.32–0.34. On Ω_k the phase gain averages 0.44–0.45 (minimum 0.09); off Ω_k it averages
0.27–0.28.

**Real parameters of Section 4** (s_k = 1000·2^{2m−k}). Window digits are simulated one by one, and the remaining
0.99 n_k digits of each phase are sampled exactly as a binomial.

| m (samples) | P(Ω_k), k = 1..m | E ν/m | P(ν ≥ ρm/2) | proof guarantees |
|---|---|---|---|---|
| 1 (4000) | 0.402 | 0.402 | 0.402 | P(Ω_k) ≥ 0.0536, P(ν ≥ ρm/2) ≥ 0.025 |
| 2 (1500) | 0.334, 0.415 | 0.374 | 0.577 | same |
| 3 (250) | 0.312, 0.304, 0.396 | 0.337 | 0.688 | same |

- Exact P(ℰ_k), from binomial sums: 0.2443 for m = 1, and 0.1904 and 0.2442 for m = 2. These match the paper's checker
  (0.24431, 0.19045, 0.24418); the bound used in the proof is 0.07158.
- Lemma 4.4(iii) at m = 1, computed as E[1_{A_1}·P(B_1 | F_h)] with the conditional probability evaluated exactly:
  P(A_1 ∩ B_1) = 0.0123 for Y_{J_1} = 0, 0.0111 for +0.1 n_1 and 0.0136 for −0.1 n_1, against q₀ = 1/450 = 0.00222.
- The proven constants are conservative by factors of 5–8. Nothing contradicts them.

### 2.4 Section 9 toy numbers, s = (32, 16, 8), L = 256, 120 points (independent rerun)

- Mean of max_a Σ_{j≤D} π_j(j − a − μ_j): 2.066 ± 0.028 (paper: 2.09).
- Gain of the diagonal that is central at the start of a phase: 0.341, 0.333, 0.338 (paper: about 0.34).
- Frequency of ending near the centre: 0, 0.025, 0.042 (paper: 0.017, 0.058, 0.075); exact values 0.0151, 0.0303,
  0.0606. Both samples are consistent with the exact values, hence O3.

### 2.5 The paper's own scripts, rerun in `/tmp/audit2/code_copy`

- `verify_constants.py` (371 checks), `verify_constants_extra.py` (36) and `verify_constants_F1.py` (23) all end with
  ALL OK, and their outputs are byte-identical to the recorded files.
- `cascade_mc.py` reproduces the recorded runs exactly for N = 64 and 128. The rows of Table 1 (including N = 512 and
  1024 from the recorded files) are rounded correctly.
- `check_mc.py` reproduces the stated agreement of exhaustive enumeration and Monte Carlo within 0.012 (largest
  deviation 0.0116, line 657).

## 3. Probabilistic inputs and tight constants

- **Berry–Esseen (Lemma 4.1, lines 266–274).** Van Beek (1972) proves sup_x |P(S ≤ σx) − Φ(x)| ≤ C₀ σ⁻³ Σ E|X_i|³ with
  C₀ ≤ 0.7975 for independent, not necessarily identically distributed, summands with finite third moments. This is
  exactly the form stated.
  - The interval consequence (error 2Δ, closed endpoints, via the left limit and continuity of Φ) is derived correctly.
  - Shevtsova (2010) is cited only as context. Remark 4.5's threshold c* = 0.8223306 is correct, and the argument fails
    at C₀ = 1, as stated.
  - Third-moment ratios: in Lemma 4.3, Σ w³/8 ≤ (u_k/8)·4V′_j; in Lemma 4.4(iii), n′s³/(s√n′)³ = 1/√n′; in Step 2 of
    Theorem 8.1, Σ E|ξ|³ ≤ s_k Var Ξ_k. All ✓.
- **Kolmogorov's maximal inequality (Lemma 4.2, lines 276–281).** P(max_i |Z_i| ≥ λ) ≤ λ⁻² Σ E ξ_i² (Durrett, 5th ed.,
  §2.5). The statement is exact, and it is applied with "≥" consistently: lines 338 and 611, where ℰ′_k is defined with
  a strict "<".
- **Interval arithmetic** (mpmath interval type, 60 digits; 69 checks). 65 inequalities are certified. 4 decimal
  identities (2.025·10⁷/10¹² = 2.025·10⁻⁵; η/0.64 = 0.015625; 1.909574 + 0.025126 = 1.9347; 3·10⁻⁴·0.05/2 = 7.5·10⁻⁶)
  cannot be certified as exact equalities by binary intervals, but are confirmed exactly in rational arithmetic, together
  with 11 further decimal steps.

| step (line) | certified value | claimed | margin |
|---|---|---|---|
| φ(1.0091) (316) | 0.23976885 | ≥ 0.2397 | 6.9·10⁻⁵ |
| e^{−1−2/36000}/√2 (300) | 0.2601 | ≥ 0.26 | 1.2·10⁻⁴ |
| 1.9/√0.99 (346) | 1.90957185 | < 1.909574 | 2.2·10⁻⁶ |
| φ(1.9347) (346) | 0.0613923172 | ≥ 0.061392 | 3.2·10⁻⁷ |
| 0.05025·φ(1.9347) (346) | 0.00308496 | > 0.003084 | 9.6·10⁻⁷ |
| 2·0.7975/1989.9 (346, 616) | 0.00080155 | < 0.000802 | 4.5·10⁻⁷ |
| c* (353) | 0.82233056 | 0.82233… | — |
| 1/√(0.99 + 1/15) (616) | 0.97281665 | > 0.972816 | 6.5·10⁻⁷ |
| (0.99 + 1/3 + 0.5)/√0.99 (616) | 1.83251895 | ≤ 1.8326 | 8.1·10⁻⁵ |
| 0.972816·φ(1.8326) (616) | 0.07238833 | ≥ 0.0723879 | 4.3·10⁻⁷ |
| −ln ln 2 − ln 7 (Cor. 5.1) | −1.5793972 | ≥ −1.58 | 6.0·10⁻⁴ |
| Cor. 5.1 right-hand side > 0 | iff log₂K > 1.9000114·10⁷ | (checker) | — |
| (3/344)(−ln ln 2 − ln 21) (523) | −0.0233547 | ≥ −0.0234 | 4.5·10⁻⁵ |
| C_HL = (11 + √61)/12 (68) | 1.5675208 | ≈ 1.5675 | — |

## 4. Quotation, archive, bibliography, novelty

- **Quotation (lines 55–57).** It matches `data/pdf/W001/unsolvedbody_plain.txt` and the archived HTML word for word.
  The only differences are LaTeX typesetting and the original's space before the final period of the formula sentence.
  The title "Fancy maximal function" and the number 9 are correct.
- **Archive (line 58 and [Naz]).** The archive index lists captures on 2 September 2006, 28 August 2008 and 16 June
  2010, and the three local copies have the same md5. The cited archive URL was fetched live (HTTP 200). Its raw capture
  is byte-identical to `data/pdf/W001/unsolvedbody_20080828.html` (md5 c2c34084…). The URL renders and links correctly
  in the compiled PDF.
- **Bibliography.** All 9 entries were checked for authors, title, journal, volume, issue, year and pages:
  - Berry, Trans. AMS 49 (1941) 122–136;
  - Durrett, 5th ed., CUP 2019;
  - Esseen, Ark. Mat. Astr. Fys. 28A no. 9 (1942) 1–19;
  - Fefferman–Stein, Amer. J. Math. 93 (1971) 107–115;
  - Melas, Ann. of Math. (2) 157 no. 2 (2003) 647–688;
  - Nazarov web page (as above);
  - Shevtsova, Dokl. Math. 82 no. 3 (2010) 862–864;
  - Stein–N. J. Weiss, Trans. AMS 140 (1969) 35–54;
  - van Beek, Z. Wahrsch. verw. Gebiete 23 (1972) 187–196.

  All are correct.
- **Novelty (searches run 6 Dec 2026).**
  - Searched: web search on the problem name and text; the arXiv API ("fancy maximal", Nazarov together with maximal
    function, "sum of averages" together with maximal, Fefferman–Stein and Stein–Weiss variants); the OpenAlex
    full-text index.
  - No earlier or concurrent solution, and no other discussion of the problem, was found. Recent related but different
    work (2026 preprints on lacunary maximal operators of a single measure, including disproofs of Wright's Problems 14
    and 15, and dilation maximal operators on the affine group) does not address the coupled sum.
  - The statement "We are not aware of earlier work on Nazarov's question" (line 127) is consistent with this.

## 5. Writing rules and compilation

- **Author.** The sole author is Paata Ivanisvili: line 40, the hyperref metadata on line 8, and the PDF Author field.
- **Disclosure.** The permitted disclosure sentence appears exactly once, at line 689 (Acknowledgments). That is the last
  line of the text, before the references.
- **Company names.** A case-insensitive search of `main.tex`, `code/` and the PDF text finds none elsewhere. The one PDF
  hit is a false positive on page 13 (Theorem 6.3): text extraction merged a summation sign into the words "stopping
  time".
- **Compilation.** A fresh copy built in `/tmp/audit2/compile` with pdflatex (three passes) has no errors, no
  overfull or underfull boxes, and no undefined references or citations. It has 19 pages, and its extracted text is
  identical to the repository's `main.pdf`. The second pass shows the usual outline-changed notice of a fresh build;
  the third pass is clean.

## 6. Comparison with the verified record (`targets/nazarov-q9/AUDIT.md`)

- Every result of the paper corresponds to a verified item of the record with the same constants:
  - C1–C7;
  - F1: C(K) ≥ 1.9·10⁻⁸ ln K − 10⁻⁵, the span bound 1.56·10⁻⁸ log₂log₂Λ − 5.5·10⁻⁷, and the upper bound
    C_HL(1 + (4/3) ln 4K);
  - the paper additions: Theorem D(ii), Remark 5.2, Section 6, Proposition 7.1 and Corollary 5.1.
- The cosmetic items listed in the record are fixed in the current text (C_d(K) in line 684; the N = 10 weights in
  line 657; the phrase "bounded data" no longer occurs) or no longer apply.
- No discrepancy was found between the record and the paper.

## 7. Scratch files (`/tmp/audit2`, not part of the project)

| file | contents |
|---|---|
| `exactM.py`, `test_exactM.py`, `transfer_check.py`, `ends_check.py` | exact M and the transfer check |
| `toy_terminal.py`, `full_S.py`, `block_check.py` | toy-size dyadic model |
| `real_mc.py` | real-parameter Monte Carlo of good phases, P(ℰ_k), Lemma 4.4(iii) |
| `ia_constants.py` | interval arithmetic |
| `code_copy/` | the paper's scripts, rerun |
| `compile/` | the independent build |

## Re-review of the revision

### Final verdict: PASS

The revision applies R1 and all of O1–O5 correctly. It also applies the two items of audit 1 as REVISIONS.md describes
them; I did not read `AUDIT_paper_1.md`. No new error was found. The rounder Step 2 chain of Theorem 8.1 holds in
interval arithmetic, and every downstream constant still follows from it, because Steps 3–4 and Corollary 8.2 use only
P(Ω_k) ≥ ρ = 0.05. The exact probabilities and standard errors added to §9 are right. All checkers in `code/` were
rerun, and their outputs are byte-identical to the recorded ones. A copy compiles cleanly to 19 pages. No further
revision is needed.

Versions compared: the audited `main.tex` (md5 `21ca60d2…`, 740 lines) and the revised one (md5
`5340fcebc5a77008be3348b6044c13bc`, 749 lines; `main.pdf` md5 `93e2e278314b8f10c37bba979933fc46`), as listed in
REVISIONS.md. The diff has 18 hunks, and I read each one in the source and in the extracted PDF text. Line numbers below
refer to the revised file.

### R.1 The requested items

| item | where | status |
|---|---|---|
| R1 | lines 93–107, 132, 135, 392, 434, 534, 647–649, 685 | applied |
| O1 | line 106; one check added to `verify_constants_extra.py` | applied |
| O2 | lines 611, 621, 623, 660; checks in `verify_constants_F1.py` | applied |
| O3 | line 664; new `code/block_exact.py` | applied |
| O4 (same as audit 1, item 2) | line 128 | applied |
| O5 | usage line of `code/cascade_mc.py` | applied |
| audit 1, item 1 | line 652; `terminal_toy.py` prints six decimals | applied |

- **R1.** Theorem C now has three parts:
  - (i) C(K) ≥ 1.9·10⁻⁸ ln K − 10⁻⁵ for K ≥ 2, of order log K by Theorem B(i);
  - (ii) for Λ ≥ 2, the best constant in Theorem B(ii) is at least 1.56·10⁻⁸ log₂log₂Λ − 5.5·10⁻⁷, of order
    log log Λ;
  - (iii) the old Theorem C, word for word.

  Theorem B(ii) (line 89) concerns the best constant in (1.1) over configurations with λ_k ∈ [λ_*, Λλ_*]. That is the
  C^span(Λ) of Corollary 8.2, so part (ii) is exactly Corollary 8.2. The final sentence of Theorem C says that the
  bounds of (i) and (iii) are realized with λ_t = 2^{−t}, 0 ≤ t ≤ K−1. For (i) this follows from the new proof
  (lines 647–649): the configuration has T + 1 ≤ 2^{6m+29} ≤ K, and for log₂K < 245 the bound is negative. For (iii) it
  holds as before (Corollaries 5.1 and 6.4).

  The old prose paragraph (old lines 111–112) is replaced by two sentences after Theorem C (line 106), which agree with
  Theorem 8.1. The cross-references now cite the right parts: the Organization paragraph (line 135), the title of
  Section 5 (line 392), the proof headings (lines 434 and 534), §1.4 (line 132) and Question 10.1 (line 685).
  Theorem 8.1 still states the bound as its last assertion (line 590), and the new proof of C(i) cites it; this is
  consistent.
- **O1.** The added sentence (line 106) is correct. The first bound of (iii) is positive only for
  ln ln K > 10⁻⁴/(6.1·10⁻⁶) = 16.3934…. There the second bound is at least 0.11297, and the difference of the two
  bounds increases with ln ln K (slope 3/344 − 6.1·10⁻⁶ > 0).
- **O2 and O3.** Checked in R.2 and R.3 below.
- **O4.** W_k = (3k+1)2^{3k+1} (line 128) equals r_k2^{r_k} with r_k = 3k+1, as defined at line 462.
- **O5.** The usage line now reads w_i = c·sqrt((N−i+1)/2), as in the code (its line 13) and at line 666. The other
  docstring edits in `cascade_mc.py` and `block_mc.py` are also correct: the equation they cite, (2.1), is the
  definition of 𝒮.
- **Audit 1, item 1.** Remark 8.3 (line 652) now gives the totals 1.01, 1.33, 1.66 and 1.99. The rerun gives 1.014507,
  1.331977, 1.655045 and 1.988501, so each printed total is one correct rounding.

### R.2 The other changed passages

- **Step 2 of Theorem 8.1 (lines 611–621).** The new chain is valid.
  - Var Ξ_k ∈ [0.99, 0.99 + 1/15]·n_k², since phase k′ > k contributes n_{k′}² = 16^{−(k′−k)} n_k². Similarly,
    d_k ∈ [0.99, 0.99 + 1/3]·n_k.
  - After standardization, the window has length at least 1/√(0.99 + 1/15) = 0.97282 > 0.97, and all its points have
    modulus at most (0.99 + 1/3 + 0.5)/√0.99 = 1.83252 ≤ 1.8326.
  - Since φ decreases in |t|, the Gaussian mass is at least 0.97·φ(1.8326) = 0.072179 ≥ 0.0721.
  - With s_k ≥ 2000, the Berry–Esseen error is at most 2·0.7975/1989.9 = 0.00080155 < 0.000802. Hence
    P(ℰ_k) ≥ 0.071298 ≥ 0.0712.
  - ℰ_k and ℰ′_k depend on disjoint sets of digits, so P(Ω_k) ≥ 0.75·0.0712 = 0.0534 exactly.

  The two small margins noted in O2 (6.5·10⁻⁷ and 4.3·10⁻⁷) are now 2.8·10⁻³ and 7.9·10⁻⁵.
- **Downstream.** Step 3 (line 623) needs 0.0534 ≥ ρ = 0.05, with slack 0.0034. From there on only ρ and γ enter:
  - P(ν ≥ ρm/2) ≥ 1/40, 𝒮 ≥ 7.5·10⁻⁶ m and M ≥ 3.75·10⁻⁶ m (Step 3);
  - C(T+1) ≥ 9.375·10⁻⁸ m, and C(K) ≥ 1.93·10⁻⁸ ln K for log₂K ≥ 245 (Step 4, lines 625–627);
  - the lower bound 1.5625·10⁻⁸ log₂log₂Λ − 5.46875·10⁻⁷ of Corollary 8.2 (lines 640–642).

  These passages are unchanged, and I rechecked all their constants (R.3). None of the superseded numbers (0.0536,
  0.07158, 0.972816, 0.0723879, "1.02", "W_k ≈ 8^k", "first part") remains in the source.
- **The new proof of Theorem C(i) and (ii) (lines 647–649)** is correct. For log₂K < 245,
  1.9·10⁻⁸ ln K − 10⁻⁵ < 3.3·10⁻⁶ − 10⁻⁵ < 0. Otherwise, Step 4 uses the configuration with m phases, where m is the
  largest integer with 2^{6m+29} ≤ K, so T ≤ K − 1.
- **§9, line 660.** `verify_constants_F1.py` prints the exact P(ℰ_k) as 0.24431 (m = 1), and 0.19045 and 0.24418
  (m = 2). So "between 0.19 and 0.25" is right, and the bound cited is now 0.0712, as in the proof.
- **§9, line 664.**
  - Standard errors: √(f(1−f)/120) for f = 2/120, 7/120 and 9/120 gives 0.01169, 0.02140 and 0.02404, which round to
    0.012, 0.021 and 0.024.
  - Exact probabilities, recomputed in rational arithmetic: C(1024,528)/2¹⁰²⁴ = 0.01513, C(256,136)/2²⁵⁶ = 0.03027
    and C(64,36)/2⁶⁴ = 0.06065. In each phase exactly one value of the number of 1-digits lands in the window. These
    round to 0.015, 0.030 and 0.061.
  - The event: `block_exact.py` evaluates the success test of `block_mc.py`, |y| ≤ ε n_{k+1}, or
    |y| ≤ ε⌊√L⌋ = ε√L = 1.6 after the last phase. That is the event described in the text. The central diagonal starts
    at relative position 0 because the weights 2s_k and L are even, and the probabilities are the same for a start at
    ±1/2.
  - Consistency: the recorded frequencies agree with the exact values. The binomial probabilities of at least 2, 7
    and 9 successes out of 120 are 0.54, 0.073 and 0.30.

  The conclusion that γ = 3·10⁻⁴ and q₀ = 1/450 ≈ 0.0022 are very pessimistic still holds.
- **Code.** `verify_constants.py` is byte-identical to the audited version. The other changes are those listed in
  REVISIONS.md:
  - the O1 check;
  - the new Step 2 checks, with the import of `Fraction` they need;
  - the six-decimal total in `terminal_toy.py`;
  - the docstrings and `README.txt`;
  - the new `block_exact.py`.

### R.3 Interval arithmetic

mpmath `iv` at 60 digits; exact decimal identities in `fractions.Fraction`. Script
`/tmp/audit2/rerev/ia_revision.py`: 34 checks, 0 failures.

| claim (line) | computed | stated | result |
|---|---|---|---|
| 1/√(0.99 + 1/15) (621) | 0.9728166… | > 0.97 | OK |
| (0.99 + 1/3 + 0.5)/√0.99 (621) | 1.8325189… | ≤ 1.8326 | OK |
| 0.97·φ(1.8326) (621) | 0.0721787… | ≥ 0.0721 | OK |
| 2000·√0.99 (621) | 1989.9748… | ≥ 1989.9 | OK |
| 2·0.7975/1989.9 (621) | 0.00080154… | < 0.000802 | OK |
| 0.0721 − 0.000802 (621) | 0.071298 (exact) | ≥ 0.0712 | OK |
| 0.75·0.0712 (621, 623) | 0.0534 (exact) | = 0.0534 ≥ ρ = 0.05 | OK |
| η/33.06 (606) | 3.02480…·10⁻⁴ | > 3.02·10⁻⁴ > γ | OK |
| ρ/2, γρ/2, half of it, divided by 40 (623–625) | 1/40, 7.5·10⁻⁶, 3.75·10⁻⁶, 9.375·10⁻⁸ (exact) | as stated | OK |
| 1.9·10⁻⁸·245·ln 2 (625) | 3.2266…·10⁻⁶ | < 3.3·10⁻⁶ < 10⁻⁵ | OK |
| (x − 35)/6 ≥ x/7 for x ≥ 245 (625) | equality at x = 245 (exact) | as used | OK |
| 9.375·10⁻⁸/7 (627) | 1.33928…·10⁻⁸ | ≥ 1.339·10⁻⁸ | OK |
| 1.339·10⁻⁸/ln 2 (627) | 1.93176…·10⁻⁸ | ≥ 1.93·10⁻⁸ ≥ 1.9·10⁻⁸ | OK |
| 1.56·10⁻⁸·35 (640) | 5.46·10⁻⁷ (exact) | < 5.5·10⁻⁷ | OK |
| 9.375·10⁻⁸/6 and its product with 35 (642) | 1.5625·10⁻⁸, 5.46875·10⁻⁷ (exact) | ≥ 1.56·10⁻⁸, ≤ 5.5·10⁻⁷ | OK |
| O1: 10⁻⁴/(6.1·10⁻⁶), and the second bound there (106) | 16.39344…, 0.112966… | > 0.11 | OK |
| §9 exact probabilities (664) | 0.01513, 0.03027, 0.06065 | 0.015, 0.030, 0.061 | OK |
| §9 standard errors (664) | 0.01169, 0.02140, 0.02404 | 0.012, 0.021, 0.024 | OK |
| Remark 8.3 totals (652) | 1.014507, 1.331977, 1.655045, 1.988501 | 1.01, 1.33, 1.66, 1.99 | OK |

### R.4 Checkers and experiments, rerun

A copy of `code/` in `/tmp/audit2/rerev/code` was run on at most 2 cores.

| script | result | compared with the recorded output |
|---|---|---|
| `verify_constants.py` | 371 checks, ALL OK | byte-identical |
| `verify_constants_extra.py` | 37 checks, ALL OK | byte-identical |
| `verify_constants_F1.py` | 23 checks, ALL OK | byte-identical |
| `block_exact.py` | 0.01513, 0.03027, 0.06065 | byte-identical |
| `terminal_toy.py 4 m 256 400 1`, m = 3, 4, 5, 6 | totals 1.014507, 1.331977, 1.655045, 1.988501 | byte-identical |

### R.5 Compilation and writing rules

- **Compilation.** Three pdflatex passes on a copy in `/tmp/audit2/rerev/compile` give no warnings, no undefined
  references or citations, and no overfull or underfull boxes. The PDF has 19 letter-size pages and no "??". Its
  extracted text is identical to that of the repository `main.pdf` (md5 `93e2e278…`, as in REVISIONS.md).
- **Author.** The sole author is still Paata Ivanisvili: line 40 and the PDF Author field.
- **Disclosure.** The permitted disclosure sentence is still the only mention of the agents. It is at line 698
  (Acknowledgments), the last line of the text before the references.
- **Company names.** The search finds none in `main.tex`, `code/` or REVISIONS.md. In the PDF text, the only other hit
  is the same extraction false positive as before, on page 13 (Theorem 6.3).

New scratch files are in `/tmp/audit2/rerev/`: `main_old.tex`, `main_new.tex`, `main.diff`, `ia_revision.py` with its
output, the rerun outputs, `code/` and `compile/`. As in the first round, I did not read `AUDIT_paper_1.md` or
STATUS.md, edited no other file, and used no git write command.
