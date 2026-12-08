STATUS: FINAL (2026-12-08 12:05 UTC) — hostile audit B (with literature check) of `constructor_B.md` v2 (2026-12-08 11:35 UTC) and `code_B/`. **Overall verdict: VALID WITH FIXES; no fatal error.** Theorem B, Proposition 3.1, Lemma 4.1, Theorem B_k and Corollary C are correct as written. Lemma 5.2 and Proposition 5.3 are false as stated (the hypothesis n > c/π is too weak; fix F1, no application affected). Corollary D has one false intermediate inequality (F2; the conclusion is true). Six further minor fixes (F3–F8). Literature: the main results are NEW AS FAR AS WE CAN TELL; Lemma 5.1 is KNOWN (Barta); Proposition 5.3, Corollary 5.4 and Proposition 5.5 are routine consequences of known tools and were not found stated.

# Hostile audit B — target quasisymmetry-scale, N083 / P034-Q3 (second pass)

Audited: `constructor_B.md` v2 (status line 2026-12-08 11:35 UTC), `code_B/kinked_sign.py` and `code_B/out_*.txt`.
Used as verified black boxes: (T1)–(T3) and Proposition B of the first pass (`paper/quasisymmetry-scale/main.tex`, Lemmas
closed / integral / kernel); (T2) was re-derived independently (§2.4). Audit code: `code_auditB/` (single-threaded; python-flint
0.9.0 ball arithmetic, mpmath 1.3.0, numpy, scipy). Notation as in `constructor_B.md`.

## 1. Verdict table

| # | Claim (`constructor_B.md`) | Verdict | Fixes |
|---|---|---|---|
| 1 | Lemma 1.1 (Mehler–Heine for F_{n,j}; Λ_j decreasing on [0, j_{j,1}]) | VALID | – |
| 2 | Lemma 1.2 (erf bounds (i)–(iii)) | VALID | – |
| 3 | Lemma 2.1 (jump function S: entire, symmetry, (S1)–(S4), all constants) | VALID WITH FIXES | F3 |
| 4 | §3 construction, tail bound τ_n, Proposition 3.1 (u ≤ −3πμ/16 off the strip) | VALID | – |
| 5 | Theorem B (k = 1, every c < j_{1,1}, ratio ≤ 4.04/log n ≤ 8.1/log λ_n, every r ≤ c/n) | VALID | F6 (remark only) |
| 6 | Lemma 4.1 (vein-set geometry) | VALID | – |
| 7 | S_k: symmetry, sign identity, estimate (4.1) | VALID (uses "S odd", see F3) | F3 |
| 8 | Theorem B_k (background, endpoint, path, τ_n, area 2k(1+ε²)/ρ_n, (A1_k), (N1_k)–(N5_k), existence of n_0(k,c)) | VALID | F8 (remark only) |
| 9 | Corollary C ((b_c) for every c > 0 with C = 8.1k(c); j_{ν,1} > ν; asymptotics of j_{k,1}) | VALID | – |
| 10 | Corollary D (c_n → ∞, ratio → 0) | VALID WITH FIXES | F2 |
| 11 | Lemma 5.1 (Barta-type) | VALID (classical) | – |
| 12 | Lemma 5.2 (metric comparison) | VALID WITH FIXES (false as stated) | F1 |
| 13 | Proposition 5.3 (= Proposition E, star obstruction) | VALID WITH FIXES (false as stated) | F1 |
| 14 | Corollary 5.4 (sharpness of j_{k,1}; star patterns; density) | VALID WITH FIXES | F1, F4 |
| 15 | Proposition 5.5 (= Proposition F, fixed backgrounds) | VALID as a statement; its concluding interpretation is wrong | F7 |
| 16 | §6 open problems, heuristics, Conjecture B.1 | correctly tagged [open] / [heuristic] | – |
| 17 | §7 numerics and `code_B/` (evidence only) | REPRODUCED independently for k = 1, 2; one false code comment | F5, F8 |

**Fatal errors: none.** All fixes are minor and fully specified in §5.

## 2. Detailed checks

### 2.1 Lemma 1.1 (Mehler–Heine for F_{n,j}) — VALID
- (−n)_k(n+1)_k = ∏_{i<k}(n−i)(n+1+i), and (n−i)(n+1+i) = λ_n − i(i+1) ∈ [0, λ_n] for i ≤ n (the product vanishes for k > n). This gives
  the majorant |a_k| ≤ (λ_nξ)^k/(k!(1+j)_k) ≤ (c²/2)^k/(k!)², since λ_n sin²(y/2n) ≤ (1+1/n)y²/4 ≤ c²/2. Termwise limits plus dominated
  convergence: correct.
- d/dy(y^{−j}J_j) = −y^{−j}J_{j+1} (DLMF 10.6.6) and j_{j,1} < j_{j+1,1} (interlacing), so Λ_j decreases on [0, j_{j,1}]. Correct.
- Numerics (`code_auditB/lemma_checks.py mh`): max_{[0,c]}|F_{n,j}(sin²(y/2n)) − Λ_j(y)| ≈ 0.5/n for j = 0..4, c = j_{j,1} − 0.01.

### 2.2 Lemma 1.2 (erf bounds) — VALID
(i) The contour [Z, Z+∞) is legitimate (on [T, T+Z], Re u² ≥ T² − |Z|² when Re Z > 0), and ∫₀^∞e^{−2t ReZ−t²}dt ≤ min(1/(2ReZ), √π/2).
(ii) and (iii) are correct. Random tests give ratios ≤ 0.9989 and 0.9976; (iii) equals 0.25 to 40 digits.

### 2.3 Lemma 2.1 (the jump function S) — VALID WITH ONE PRESENTATIONAL FIX (F3)
- Identities checked: Z² = −2A²(cosh ζ − 1), Re Z = 2A cosh(x/2) sin(y/2), Re Z² = 2A²(1 − cosh x cos y), s(ζ̄) = −conj s(ζ), s odd,
  s(iy) = erf(2A sin(y/2)).
- ∂̄ bookkeeping: ∂_{w̄}h(Im w) = (i/2)h′(Im w). The function χs + (1−χ)sgn = sgn + χ(s − sgn) is smooth (1 − χ = 0 near ℝ), and its
  ∂̄ is (i/2)χ′(s − sgn) = g. Since ∂̄(1/(πζ)) = δ, we get ∂̄S = 0 in 𝒟′, so S is entire (Weyl). Correct: g is C^∞, bounded and
  integrable, and the convolution identity follows by Fubini.
- Symmetry: χ even ⇒ χ′ odd ⇒ g(w̄) = −conj g(w) ⇒ v(ζ̄) = −conj v(ζ) ⇒ S(ζ̄) = −conj S(ζ) ⇒ S_j ∈ iℝ. Correct.
- **Gap (F3, presentational):** §4 uses "S odd" in the proof that S_k(ζ̄) = −conj S_k(ζ), but Lemma 2.1 neither states nor proves it.
  It is true: s is odd and χ(Im(−w)) = χ(Im w), so g(−w) = g(w), hence v(−ζ) = −v(ζ) (substitute w ↦ −w), hence S is odd. Add one line.
- Constants (recomputed, `lemma_checks.py const`):
  - 1/(2√(3π)) = 0.16287; ‖g‖₁ coefficient 1.71007; ‖wg‖_∞ 0.78100; ‖wg‖₁ 8.52755 (A ≥ 1 is used to absorb 2/A³ ≤ 2/A²).
  - 2·0.163 + 1.71/π = 0.87031 ≤ 0.88; (1.71+8.6)/π + 2·0.79 = 4.8618 ≤ 4.9; max u/cosh u = 0.662743 (at u = 1.19968).
  - (S1) coefficient (1.32549 + 4π/3)/√(2π) = **2.199878 ≤ 2.2**. The margin is only 1.2·10⁻⁴, but the bound is correct.
  - On L: cos y ≤ −1/2 and sin(|y|/2) ≥ √3/2. On [π/2, 4π/3]: cos y ≤ 0 and sin(y/2) ≥ sin(π/4).
  - An explicit even C^∞ χ (exp(−1/t) gluing) has max|χ′| = 0.955 ≤ 1. The text's justification ("transition length 2π/3 > 2") is
    odd, since length > 1 suffices, but harmless.
- Proofs of (S1)–(S4), all correct:
  - (S1): case split y ≥ 4π/3 (S − 1 = −v) and π/2 ≤ y ≤ 4π/3 (S − 1 = χ(s−1) − v).
  - (S2): sin(y/2) ≥ y/π on [0, π], erfc is decreasing, and symmetry handles σ = −1.
  - (S3): |sinh(ζ/2)|² = sinh²(x/2) + sin²(y/2) ≤ cosh²(x/2).
  - (S4): Cauchy estimate on r_j = log j − log log j − log(4kA²); both "large j" conditions hold eventually. The threshold j_1 is
    astronomically large: about 10⁵ for A = 1 and 2.35·10⁶ for A = 1.5, with k = 1 (`lemma_checks.py s4`).
- **Independent construction of S** (`code_auditB/jump_S.py`): explicit χ, and v by midpoint quadrature with a Gaussian subtraction at
  the singularity (quadrature error ≤ 10⁻⁸).
  - S is entire to quadrature accuracy. The mean-value defect on circles crossing the gluing layer is ≤ 8·10⁻⁸ for A = 1 and
    ≤ 7·10⁻¹⁰ for A = 1.5. For comparison, the unglued χs + (1−χ)sgn has defect 3·10⁻⁴–9·10⁻⁴ and 2·10⁻⁶–3·10⁻⁶ respectively.
  - S is odd and S(ζ̄) = −conj S(ζ) to 10⁻¹⁸.
  - max|v| = 1.5·10⁻³ (A = 1; bound 4.4·10⁻²) and 6.8·10⁻⁶ (A = 1.5; bound 6.9·10⁻⁴).
  - max|ζv| = 5.1·10⁻³ (bound 0.244) and 2.3·10⁻⁵ (bound 3.8·10⁻³).
  - (S1): max |ζ||S − sgn Im ζ| over |Im ζ| ∈ [π/2, 3π], |x| ≤ 15 is 0.137·η_A (A = 1) and 0.211·η_A (A = 1.5), attained on |Im ζ| = π/2.
  - (S2): the ratio is ≤ 0.957 (A = 1) and 0.9993 (A = 1.5). The latter is tight only at y = 0, where both sides are ≈ 1; the bound is
    trivially sharp there because S(0) = 0.

### 2.4 Construction, Proposition 3.1, Theorem B — VALID
- **(T2) re-derived.** For p = t^j, integration by parts gives 2Re[p(z) − ∫_0^z R_z′p dt] = 2Re[j∫_0^z R_z(t)t^{j−1}dt]. With t = zs and
  P_n(1−2y) = ₂F₁(−n,n+1;1;y), the Beta integral gives j∫_0^1 ₂F₁(−n,n+1;1;x(1−s))s^{j−1}ds = Σ_k (−n)_k(n+1)_k x^k/(k!(1+j)_k) = F_{n,j}(x).
  The integrand is entire in t, so the formula holds for every path.
- **Coefficients.** S_j ∈ iℝ, so iS_{j−1}(ρ/ε)^j ∈ ℝ. Since f_n(0) = 0 and deg f_n ≤ n, (T1) gives u ∈ ℋ_n and u(**n**) = 0.
- **Tail.** For |t| ≤ ε, |f − f_n| ≤ ρΣ_{m≥n}|S_m|ρ^m. (S4) applies for m ≥ n ≥ j_1, and ρ = ½log n ≤ ½log m gives the factor 27/32.
  Since 1/(1 − 27/32) = 6.4, the tail is ≤ τ_n.
- **(a) Background.** Re(iw) = −Im w, so T_n[q](z) = −2σ Im ζ_1 F_{n,1}(x) = −2|Im ζ_1|F_{n,1}(x) ≤ −πμ/2. This uses |Im ζ_1| ≥ π/2, (N3),
  and θ = 2arctan|z| ≤ r ≤ c/n.
- **(c) Endpoint.** Follows from (S1).
- **(d) Path.**
  - iσπ/2 ∈ D̄(0,|ζ_1|) because |ζ_1| ≥ |Im ζ_1| ≥ π/2. The disc is convex, so Γ ⊂ D̄(0,|ζ_1|), |t| ≤ |z| and |t − z| ≤ 2ε. Then (T3) and
    (N2) give |R_z′| ≤ λ_nε I_0(2√(2λ_nε²)) ≤ λ_nεI.
  - First segment: (S2), with ∫_0^∞ y erfc(2Ay/π)dy = π²/(16A²) (Lemma 1.2(iii)) and ∫_0^{π/2} y dy = π²/8.
  - Second segment: Im ζ moves monotonically from σπ/2 to Im ζ_1, so |Im ζ| ≥ π/2 and (S1) applies. Its length is ≤ ρ + π/2.
  - Truncation: length(Γ) ≤ ρ + π.
  - Conversion: |dt| = (ε/ρ)|dζ|, 2λ_nε² ≤ c², ρ > 1. All correct.
- **(e) Sum.** The three error groups are bounded by (A1), (A2) and (N4) respectively, giving −πμ/2 + πμ/8 + πμ/8 + πμ/16 = −3πμ/16.
- **Theorem B.**
  - u ≢ 0 at z = iε. The positive set lies in Σ, whose Euclidean area is ≤ 2πε²/ρ. The area element is ≤ 4dm and
    Area B = 4πε²/(1+ε²). Hence ratio ≤ 2(1+ε²)/ρ_n = 4(1+ε²)/log n ≤ 4.04/log n (using ε ≤ 1/10).
  - 4.04/log n ≤ 8.1/log λ_n ⟺ 4.04 log λ_n ≤ 8.1 log n. Since log λ_n ≤ 2 log n + 1/n, this holds once n log n ≥ 202. The condition
    n ≥ j_1(1,A) (§2.3) already implies this, but n_0 should list it (cosmetic).
- **Where c < j_{1,1} is used:** only in (N3) and in μ > 0. This is confirmed numerically (§3): the sign pattern breaks at j_{1,1}.
- **Quantifiers and uniformity in r.**
  - u depends on r, through ε in ζ = ρ_n t/ε. This is the quantifier order of question (b) / (b_c) in `NOTE.md` §2 (one f_i per disc
    D_i; for (b_c) take r = c/√λ_n < c/n).
  - Every estimate uses only ε ≤ ε_n, (N2), and (N3) on θ ≤ r ≤ c/n. So n_0(c) is uniform in r ∈ (0, c/n].
  - The dependence on r is unavoidable. S(0) = 0 and iS′(0) = 2A/√π + O(e^{−3A²}) ≠ 0, so near **n**,
    u = 2·iS_1(ρ/ε)²Re(z²)(1 + o(1)): the nodal set of a fixed u is an "X" (the pinch). Hence for a single u the ratio on B(**n**, r′)
    tends to 1/2 as r′ → 0.
  - Remark (3) is correct: one u serves all radii in [r/K, r] with (4K + o(1))/log n. Proposition 3.1 holds on all |z| ≤ ε, and the
    strip has area ≤ 2ε′·πε/ρ inside |z| ≤ ε′.
- Remark (1), that u > 0 on part of the annulus for c > j_{1,1}, is a statement about this construction only, and it agrees with the
  numerics. Remark (2): see F6.

### 2.5 Lemma 4.1 and the product S_k — VALID
- (i): the nearest lines are the bounding lines; the distance r|sin(θ − πl/k)| increases with the angular distance (≤ π/2); and
  {dist ≥ π/2 to both bounding lines} = P_j + V̄_j, an intersection of two half-planes. (ii): Re(e^{−i(j+½)π/k}w) ≥ |w|cos(π/2k) ≥ 0.
  (iii): α ≥ sin α ≥ π/(2r), and sin kα ≥ (2/π)kα ≥ k/r. All checked by hand.
- Numerically there is no violation for k = 2..8: on random samples of O ∩ {|ζ| ≤ 30}, min |Im ζ^k|/(k r^{k−1}) = 1.0168
  (`lemma_checks.py geom`).
- Symmetry: e^{iπl/k} = −e^{−iπ(k−l)/k} and S is odd (F3), so ∏_l S(e^{iπl/k}ζ) = (−1)^{k−1}∏_l S(e^{−iπl/k}ζ). With S(w̄) = −conj S(w)
  this gives S_k(ζ̄) = (−1)^{k−1}(−1)^k(−1)^{k−1} conj ∏_l S(e^{−iπl/k}ζ) = −conj S_k(ζ). Numerically the identity holds to 2.4·10⁻³⁹.
- Sign identity: ∏_{l<k} sin(θ − πl/k) = (−1)^{k−1}2^{1−k} sin kθ (checked to 5.6·10⁻¹⁶), so (−1)^{k−1}∏ sgn = sgn Im ζ^k.
- (4.1): telescoping gives |∏a_l − ∏b_l| ≤ Σ_l|a_l − b_l|∏_{m<l}|a_m| ≤ kδ(1+δ)^{k−1} with δ = η_A/r ≤ η_A (r ≥ s_0 ≥ 1). Multiply by r^k.

### 2.6 Theorem B_k — VALID
- **Coefficients.** Real, deg ≤ n, f_n(0) = 0.
- **Truncation τ_n.**
  - The coefficient of t^j is iS_{k,j−k}(ρ/ε)^j, so |f − f_n| ≤ ρ^kΣ_{m≥n−k+1}|S_{k,m}|ρ^m.
  - (S4) applies for m ≥ n−k+1 ≥ j_1(k,A), and ρ = ½log n ≤ ½·1.0074·log m gives the factor 27·1.0074/32 = 0.849994 ≤ 0.85.
  - Σ_{m≥M}0.85^m = 0.85^M/0.15 ≤ 7·0.85^M.
- **Background.** q = iσ_jζ^k gives T_n[q](z) = −2σ_j Im(ζ_1^k)F_{n,k}(x) = −2|Im ζ_1^k|F_{n,k}(x) ≤ −kμ_k r_1^{k−1}, by Lemma 4.1(iii)
  and (N3_k). (N3_k) holds for large n by Lemma 1.1, since Λ_k ≥ Λ_k(c) = μ_k on [0, c].
- **Endpoint.** Follows from (4.1).
- **Path.**
  - |P_j| = s_0 ≤ r_1, so Γ ⊂ D̄(0, r_1) and (T3) applies.
  - [P_j, ζ_1] ⊂ T_j (convex), so (4.1) applies there with |ζ| ≤ r_1, and its length is ≤ 2r_1 ≤ 2ρ.
  - On [0, P_j], |f − q| ≤ s_0^k(M_k+1), and the length is s_0.
  - Truncation contributes ≤ 3ρτ_n (s_0 ≤ ρ by (N1_k)).
- **Sum.** u ≤ −kμ_kr_1^{k−1} + 2(1+c²I)kr_1^{k−1}η′_A + (c²I/ρ)s_0^{k+1}(M_k+1) + (2+3c²I)τ_n ≤ −kμ_kr_1^{k−1}(1 − ¼ − ⅛ − ⅛), by
  (A1_k), (N5_k), (N4_k) and r_1^{k−1} ≥ 1. This is exactly the stated −(k/2)μ_k|ζ_1|^{k−1}.
- **u ≢ 0.** ρe^{iπ/2k} = P_0 + (ρ − s_0)e^{iπ/2k} ∈ T_0.
- **Area.** k strips, each of width πε/ρ and length ≤ 2ε, give ratio ≤ 2k(1+ε²)/ρ_n.
- **n_0(k,c) exists.** First choose A = A(k,c) from (A1_k) (η′_A → 0). Then (N1_k)–(N5_k) all hold for large n: ρ_n → ∞, τ_n → 0,
  λ_nε_n² → c²/4, and Lemma 1.1. The M_k bound follows from (S3).
- **Size of n_0, and numerics for k ≥ 3 (remark; F8).** The proof is correct, but the cost of the first path segment differs sharply
  between k = 2 and k ≥ 3.
  - For k = 2, the bisector of V_j makes angle π/4 with both bounding lines. Since cosh x cos x ≤ 1 on [0, π/2] (because
    tanh x ≤ tan x), all factors of S_2 stay O(1) on [0, P_j]. The pinch is passable, which is why the k = 2 numerics work.
  - For k ≥ 3, every direction makes angle ≤ π/(2k) < π/4 with some line L_l. So near 0 every ray enters the region cosh x cos y > 1
    of some factor, where |s| ≈ exp(2A²(cosh x cos y − 1)); along the k = 3 bisector this reaches e^{1.152A²} (at |ζ| ≈ 2.04).
  - The proof pays for this only through (N5_k), which needs ρ_n ≳ M_k. That makes n_0(k,c) at least doubly exponential in A²e^{s_0},
    and the sign pattern invisible at accessible n.
  - The audit's run with k = 3, n = 2000, ρ = 3.8, A = 1.5 gives max u off the strips between +13.1 (c = 5.5) and +2.2 (c = 7.0), with
    |u − bg| ≈ 16–26 (`out_sign_k3_n2000.txt`). This is not a counterexample, since n is far below n_0. It means NB1 is evidence for
    k = 1, 2 only.

### 2.7 Corollaries C and D
- **Corollary C — VALID.**
  - j_{ν,1} > ν (Watson §15.3; in fact j_{ν,1} > √(ν(ν+2))), so k(c) ≤ max(1, ⌈c⌉).
  - j_{k,1} = k + 1.8557571k^{1/3} + 1.033150k^{−1/3} + O(k^{−1}) (DLMF 10.21.40), so k(c) = c − (1.856 + o(1))c^{1/3}, with integer
    rounding O(1).
  - Since r = c/√λ_n < c/n, Theorems B and B_k cover (b_c).
- **Corollary D — VALID WITH FIX F2.**
  - N_k, k_n and c_n are well defined; k_n → ∞, c_n → ∞, and k_n ≤ c_n + 1 (because j_{k,1} > k).
  - n ≥ N_{k_n} ≥ n_0(k_n, c_n), so Theorem B_{k_n} applies at r = c_n/n and gives ratio ≤ 4.04k_n/log n.
  - **But** the step "4.04(c_n+1)/log n ≤ 4.04 log log n/log n" needs c_n + 1 = j_{k_n,1} ≤ log log n. Only k_n ≤ log log n is known, and
    j_{k,1} ≈ k + 1.86k^{1/3} > k, so the step is false whenever k_n is close to log log n.
  - The conclusion still holds directly: ratio ≤ 4.04k_n/log n ≤ 4.04 max(1, log log n)/log n → 0. The §0 statement
    "≤ 4.04(c_n+1)/log n → 0" is also true. Any cap max(1, ω(n)) with ω → ∞ would do; log log n is arbitrary.

### 2.8 Obstructions
- **Lemma 5.1 — VALID (classical).**
  - Strong minimum principle: w = −f ≥ 0 is superharmonic, and w ≢ 0 on Ω by analyticity.
  - Ground-state transform: ψ = φ/w ∈ C_c^∞(Ω), |∇(wψ)|² = w²|∇ψ|² + ∇w·∇(wψ²), and ∫∇w·∇(wψ²) = −∫Δw·wψ² = λ_n∫φ².
  - No boundary regularity is needed. See §4 for references.
- **Lemma 5.2 and Proposition 5.3 are false as stated (fix F1).**
  - The proof squares the bound a ≥ 1 − r²/6, which requires 1 − c²/(6n²) > 0, i.e. n > c/√6. The hypothesis n > c/π is weaker.
  - Counterexample (a), Lemma 5.2 with c/n ∈ (√6, π): take n = 2, c = 6, U/n = {2.9 < r < 3, |φ| < d}. Wirtinger in φ gives
    λ₁^D(U_n) ≥ (π/2d)²/sin²2.9, while the claimed bound n²λ^flat(U)(1 − c²/6n²)^{−2} is ≤ 4[(π/0.1)² + (π/2d)²/2.9²]. For d = 0.01 the
    left side is 4.3·10⁵ and the right side is 1.6·10⁴ (`lemma_checks.py lemma52`).
  - Counterexample (b), Proposition 5.3: n = 2, c = 6, one diameter (α = π), w = 6.06. The hypothesis holds for every f ∈ ℋ₂∖{0}, since
    all of D(0,6) lies within 6 < w of the diameter. The conclusion reads 6 ≤ 6.06 + 3.8317/(1 − 1.5) = −1.60, which is false.
  - With "n > c/√6" (or simply n ≥ c) both proofs are correct. In Proposition 5.3:
    - W is convex (α ≤ π) and the rays lie outside W, so dist(v, ∪R_i) ≥ dist(v, ∂W) ≥ the distance to the bounding lines.
    - Q has distance w from both lines, so Q + W ⊂ W∖N̄_w.
    - G is convex and contains the sector of radius c − |Q|, whose first Dirichlet eigenvalue is (j_{π/α,1}/(c−|Q|))² (classical).
    - Domain monotonicity, Lemma 5.2, Lemma 5.1 and λ_n > n² finish the proof.
  - No application is affected: all of them use n → ∞ with c fixed.
- **Corollary 5.4 — VALID WITH FIXES F1, F4.**
  - (i) is correct after F1 (2k rays, α = π/k). The bound w_n ≤ πc/ρ_n holds because arctan s/s ∈ [1 − s²/3, 1] and the radial map
    preserves rays. So the sign pattern of Theorem B_k cannot extend beyond j_{k,1}, as claimed.
  - (ii) invokes Proposition 5.3, which needs α ≤ π. For a single ray (m = 1, α = 2π) or clustered rays (α > π) it does not apply as
    written. The claim is still true:
    - For α > π and m ≥ 2, use a sub-sector W′ ⊂ W of opening π. Since dist(v, W^c) ≥ dist(v, ∂W′), this gives
      c ≤ w + j_{1,1}(1 − c²/6n²)^{−1}, and j_{1,1} ≤ j_{m/2,1}.
    - For m = 1, use domain convergence: D(0,c)∖N̄_w ↑ D(0,c)∖ray as w ↓ 0, so λ₁ ↓ (j_{1/2,1}/c)² = (π/c)².
  - The last sentence of (ii) ("for stars, ratio ≪ 1/log n needs rescaled vein width w ≪ 1/log n") is heuristic: the vein area
    fraction bounds the ratio from above, not from below.
  - (iii) is the first pass's Proposition B.
- **Proposition 5.5 — VALID; interpretive sentence wrong (F7).**
  - (i): Chebyshev's inequality, plus area distortion 1 + O(c²/n²). (ii): b ≤ 0 everywhere by continuity, and the flat Lemma 5.1 on
    D(0,c) gives j_{0,1}²/c² ≥ 1.
  - The hypothesis "b ∈ C² solves Δb + b = 0" is automatic. U_n solves Δ_{g_n}U_n + (λ_n/n²)U_n = 0 with g_n → Euclidean in C^∞(D̄(0,c)).
    So ∫U_n(Δ_{g_n}φ + (λ_n/n²)φ)dA_{g_n} = 0 passes to the L¹ limit, and Weyl's lemma makes b analytic with Δb + b = 0.
  - Consequently a kinked b is never an L¹ limit. The sentence "beyond j_{0,1} either b ≡ 0 in L¹ … or b is kinked (not C² across the
    veins), as in §§3–4" is wrong in its second alternative.
  - Correct reading: for c > j_{0,1} and ratio → 0, every L¹ limit of every normalization is b ≡ 0. In §§3–4, U_n converges to the
    kinked profile only locally uniformly off the shrinking veins, and it is huge on the veins.

### 2.9 Remarks and heuristics
- F6: §3 Remark (2) says "Inside the strip u is of size up to ≈ exp(4A²√n)". (S3) gives the upper bound exp(4A²e^ρ) = exp(4A²√n), but
  the actual size is |s(ρ)| = erfi(2A sinh(ρ/2)) ≈ exp(4A² sinh²(ρ/2)) = exp((1+o(1))A²√n).
- §6 is consistently tagged [open] / [heuristic], and Conjecture B.1 is labelled as weak heuristic evidence. No [proved] tag is misused.

## 3. Independent numerics (evidence only, never proof)

Code in `code_auditB/`; all scripts are single-threaded.

**Lemma-level checks:**
- `lemma_checks.py`: Lemmas 1.1, 1.2, 2.1 (constants), 4.1, (S4) thresholds, and the F1 counterexamples. Outputs in
  `out_lemma_checks_part{1,2}.txt`.
- `jump_S.py`: the true S, with the ∂̄ correction (§2.3). Outputs in `out_jump_S_A1.txt` and `out_jump_S_A1.5.txt`.

**Sign pattern (`sign_check.py`).** This recomputes the experiment of `code_B` independently at every step:
- Taylor coefficients come from Arb's power-series erf composed with −2iA sinh(ζ/2), not from the ODE recursion of `code_B`. For k = 1,
  ρ = 3 they are cross-checked against a ball-arithmetic DFT (agreement 1.7·10⁻⁵⁵ at A = 1.5, and 5·10⁻⁸ at A = 2.5, where the DFT
  aliases more). For k = 1 and A = 1.5 they agree with `code_B` (e.g. j = 500: 2.86448·10⁻¹⁴; same truncation degree N = 518).
- F_{n,j} comes from Arb's ₂F₁.
- The polar grid is different (offset radii and angles) and includes the outer rim nθ = c and the strip edges.
- Truncation uses certified upper bounds (tail ≤ 3·10⁻¹⁵).
- Every printed sign is certified: there are 0 uncertified points in every run.
- As in `code_B`, the surrogate s (no ∂̄ correction) is used. The computed u = T_n[p_N] is still an exact element of ℋ_n, so each
  certified sign is the sign of a genuine spherical harmonic with the predicted structure (not the u of the theorem).
- "bg" = −2|Im ζ_1^k|F_{n,k}(x).

| k | n | A | ρ | c : max u off the strips | max\|u − bg\| off | frac(u>0) | output |
|---|---|---|---|---|---|---|---|
| 1 | 600 | 1.5 | 3.0 | 2.0: −1.872; 3.0: −0.738; 3.5: −0.250; 3.75: −0.046; 3.82: +0.007; 3.86: +0.037; 4.0: +0.185; 4.3: +0.485 | 0.05–0.11 | 0.19–0.32 | `out_sign_k1_n600.txt` |
| 1 | 2000 | 1.5 | 3.8 | 3.0: −0.731; 3.6: −0.164; 3.8: −0.011; 3.82: +0.004; 3.9: +0.095; 4.1: +0.382 | 0.06–0.09 | 0.18–0.25 | `out_sign_k1_n2000.txt` |
| 1 | 2000 | 2.5 | 3.0 | 3.5: −0.252; 3.75: −0.055; 3.80: −0.019; 3.82: −0.005; 3.83: +0.002; 3.84: +0.009; 3.9: +0.082 | 0.031–0.034 | 0.19 | `out_sign_k1_n2000_A2.5*.txt` |
| 2 | 600 | 1.5 | 3.0 | 4.0: −2.908; 4.5: −1.400; 5.0: −0.300; 5.1: −0.125; 5.2: +0.045; 5.4: +0.333; 5.8: +0.714 | 0.12–0.18 | 0.34–0.42 | `out_sign_k2_n600.txt` |
| 2 | 2000 | 2.5 | 3.0 | 4.8: −0.668; 5.05: −0.169; 5.12: −0.047; 5.16: +0.024; 5.25: +0.177 | 0.021–0.026 | 0.37 | `out_sign_k2_n2000_A2.5.txt` |
| 3 | 2000 | 1.5 | 3.8 | 5.5: +13.09; 6.0: +12.03; 6.3: +10.04; 6.45: +8.71; 6.6: +7.16; 7.0: +2.16 | 16–26 | 0.51–0.53 | `out_sign_k3_n2000.txt` |

What this shows:
- **The constructor's table is reproduced for k = 1 and 2.** Our maxima are slightly less negative, or more positive, because our grid
  includes the rim nθ = c and the strip-edge points.
- **The sign transition sits at the Bessel zero, to within the background error.** At A = 2.5:
  - k = 2: negative at c = 5.12 and positive at 5.16, which brackets j_{2,1} = 5.1356.
  - k = 1: negative at 3.82 and positive at 3.83. Since j_{1,1} = 3.8317 and the rim background is
    −2|Im ζ|Λ_1(3.83) ≈ −0.002 ≪ |u − bg| ≈ 0.033, the positive value at 3.83 is within the resolution.
  - At A = 1.5, the positive rim values just below j_{1,1} (c = 3.82) are also within the larger error, about 0.10.
- **The background error |u − bg| scales like A⁻².** From A = 1.5 to A = 2.5 at c ≈ 3.8 it drops from 0.10 to 0.033 (ratio 0.33,
  compared with (1.5/2.5)² = 0.36). This matches the proof's mechanism: the dominant error is the pinch-crossing term π²c²I/(16A²),
  controlled by (S2).
- **The positive fraction is not small at accessible n** (0.18–0.37). The 1/log n decay is purely asymptotic, as the constructor says.
- **For k = 3 the pattern is absent at n = 2000** (§2.6). The constructor's numerics, and NB1, are evidence for k = 1, 2 only.

What this does not show: anything about n → ∞, the true S (beyond `jump_S.py`), or the sizes of n_0.

## 4. Literature

**The question.** Nazarov–Polterovich–Sodin, *Sign and area in nodal geometry of Laplace eigenfunctions*, Amer. J. Math. 127 (2005),
879–910, §7.2 "At which scale does quasisymmetry break?". The discs of their Theorem 1.5 have rapidly decaying radii, and they ask
whether the C/log λ asymmetry at a nodal point can occur at the wavelength scale r ~ λ^{−1/2}. The project's first pass
(`paper/quasisymmetry-scale/main.tex`) answered this for radii c/n with c < j_{0,1}.

**Searches done (2026-12-08):**
1. OpenAlex. NPS is W2019921075; `filter=cites:W2019921075` returns 54 citing works, all screened by title. Every potentially relevant
   citer from 2021–2026 was opened:
   - Muirhead–Wigman, arXiv:2604.22567 (2026)
   - Z. Wang, arXiv:2609.11444 (unrefereed 2026 preprint)
   - X. Hu, arXiv:2611.25952 (2026)
   - an unrefereed 2026 preprint on automated mathematical reasoning, arXiv:2611.37608, which cites NPS only for a lemniscate-area
     argument
   - Mukherjee–Saha, Potential Anal. (2026)
   - Martínez–Torres de Lizaur, Anal. Math. Phys. 13 (2023)
   - Chanillo–Logunov–Malinnikova–Mangoubi, J. Differential Geom. 126 (2024)
   - Mangoubi, Comm. PDE 33 (2008) and Canad. Math. Bull. 51 (2008)
   - the Logunov–Malinnikova survey (2018) and lecture notes (PCMS 27, 2020)
   - the toral sign-balance papers (2021)
2. Web and arXiv searches: "local asymmetry" with wavelength and spherical harmonics; NPS §7.2 and the scale of quasisymmetry; Barta's
   inequality with sectors/wedges and j_{ν,1}; entire functions of erf∘sinh type bounded off a strip.

**Findings:**
- **Theorems B and B_k, Corollary C (C/log λ at a zero on caps of radius c/n for every c, in particular c ≥ j_{0,1}) and Corollary D
  (radii c_n/n, c_n → ∞, ratio → 0): NEW AS FAR AS WE CAN TELL.** No work found constructs a C/log λ (or any o(1)) positive fraction on
  caps of radius ≍ λ^{−1/2} centred at zeros.
  - Muirhead–Wigman restate the NPS question (their §1.1) and pose a sign-balance conjecture for chaotic manifolds (their Conjecture
    2.1). Their deterministic sign-barrier for the sphere (their Proposition 5.4) gives an O(1) imbalance at a much larger scale (one
    over the square root of the frequency). It is not a 1/log λ statement at a zero.
  - Wang adapts NPS §6.1 to harmonic functions in ℝⁿ, n ≥ 3 (sharpness of the log order), not to eigenfunctions at the wavelength
    scale.
  - Mangoubi (2008), Chanillo–Logunov–Malinnikova–Mangoubi (2024), Mukherjee–Saha (2026) and Georgiev–Mukherjee (2018) concern lower
    bounds, inner radius, or nodal-domain counts.
  - The best lower bound remains NPS Theorem 1.4, a/(log λ·√(log log λ)). So Theorems B and B_k are sharp up to the √(log log λ)
    factor and the constant.
- **Jump function S, ∂̄-gluing, transplantation: PARTLY KNOWN.** The gluing is the technique of NPS §6.1 and the transplantation that of
  NPS §6.2 (made quantitative in the first pass). The specific two-sided jump function erf(−2iA sinh(ζ/2)) with (S1)–(S4), and the
  product S_k, were not found. Compositions of erf∘sinh type occur in double-exponential quadrature, but not in this role.
- **Lemma 5.1: KNOWN.** This is Barta's inequality (J. Barta, C. R. Acad. Sci. Paris 204 (1937)) in its positive-supersolution form
  (Allegretto 1974; Piepenbrink 1974; Moss–Piepenbrink 1978). That a nodal domain has first Dirichlet eigenvalue λ is classical. The
  constructor correctly tags the lemma "classical".
- **Proposition 5.3 and Corollary 5.4: NEW AS FAR AS WE CAN TELL, but routine.** They are immediate consequences of Barta's inequality,
  domain monotonicity and the explicit sector eigenvalue (j_{π/α,1}/R)². No statement of the star/sector form was found. Corollary
  5.4(iii) is the first pass's Proposition B; the cruder C·λ^{−1/2}-density of nodal sets is classical (it is used in NPS's proof of
  Theorem 1.4).
- **Proposition 5.5: PARTLY KNOWN** (standard ingredients: Chebyshev's inequality, Barta, and blow-up limits solving the Helmholtz
  equation). It uses the same mechanism as the first pass's Proposition 7.2; the statement was not found elsewhere.

## 5. Required fixes (all minor; none affects a main result)

- **F1 (Lemma 5.2, Proposition 5.3, Corollary 5.4, §0 Proposition E, ledger B5).** Replace the hypothesis "n > c/π" by "n > c/√6".
  Alternatively keep n > c/π and replace 1 − c²/(6n²) everywhere by a_n := (n/c) sin(c/n), so the bound reads
  λ₁^D(U_n) ≤ n²λ₁^flat(U)/a_n². Counterexamples to the current statements are in §2.8 (n = 2, c = 6).
- **F2 (Corollary D).** Replace "≤ 4.04(c_n+1)/log n ≤ 4.04 log log n/log n" by "≤ 4.04k_n/log n ≤ 4.04 max(1, log log n)/log n".
- **F3 (Lemma 2.1).** Add "S is odd", with the proof: s odd and χ even give g(−w) = g(w), hence v(−ζ) = −v(ζ). §4 uses this. Replace
  "(possible: the transition has length 2π/3 > 2)" by "(possible since the transition length 2π/3 exceeds 1; e.g. the standard
  exp(−1/t) gluing has max|χ′| ≈ 0.955)".
- **F4 (Corollary 5.4(ii)).** Either add the cases where the largest gap exceeds π (a sub-sector of opening π for m ≥ 2; domain
  convergence to the slit disc for m = 1, see §2.8), or restrict (ii) to configurations whose largest gap is ≤ π. Tag the final
  sentence about vein width [heuristic].
- **F5 (`code_B/kinked_sign.py` docstring).** "the correction v is < 1e-10 there" is false: for A = 1.5, |S − s| ≈ 8·10⁻⁶ on |ζ| ≤ 3
  and 5·10⁻⁵ on |ζ| ≤ 3.8 (`out_jump_S_A1.5.txt`). Say instead that the code uses the surrogate s. This is legitimate, because
  u = T_n[p_N] is an exact element of ℋ_n and s obeys the analogue of (S1) on |Im ζ| < 3π/2; but it is not the u of the theorem.
- **F6 (§3 Remark (2)).** Replace "of size up to ≈ exp(4A²√n)" by "at most exp(4A²√n) by (S3); in fact ≈ exp((1+o(1))A²√n)".
- **F7 (Proposition 5.5).** Note that the regularity hypothesis is automatic for L¹ limits (§2.8), and replace the last sentence of the
  statement by: "Beyond j_{0,1}, if ratio → 0 then every L¹ limit of every normalization U_n is 0; in §§3–4, U_n converges to the
  kinked profile only locally uniformly off the veins."
- **F8 (§4 remarks, §7, ledger NB1).** State that the numerics are evidence for k = 1, 2 only. For k ≥ 3 the segment [0, P_j] must cross
  the large region of some factor of S_k (no straight pinch: every direction is within π/(2k) < π/4 of a line). The proof handles this
  only through (N5_k), so n_0(k,c) is at least doubly exponential, and the pattern is absent at n = 2000 (§2.6, §3).
- Cosmetic: list "n log n ≥ 202" among the conditions defining n_0(c) in Theorem B (it is implied by n ≥ j_1, but the 8.1 conversion
  uses it).

Hygiene note: the audit's one-off coefficient cross-check imported `code_B/kinked_sign.py` once, which created the bytecode cache
`code_B/__pycache__/`. It was deleted at 11:59 UTC. No other file outside `audit_hostile_B.md` and `code_auditB/` was written, and no
git write command was run.
