# Hostile audit (with literature duty) — small-order-argument (P031-Q1, N061)

Role: hostile auditor with literature duty. Date: 2026-12-06.
Version audited: `constructor_A.md` (377 lines, sha256 prefix 94301a73506af822) and `code_A/` (aligned.py fb3e0f28…,
cage.py 842cb3d3…, constants.py dd36d2eb…, percircle.py 1cb91212…).
Scratch code for this audit is in `/tmp/audit_soa/` and is not part of the repository: constants_check.py, percircle_audit.py,
thmB_check.py, smallrho_check.py.

**Bottom line.** I found no fatal error. Theorem A, and with it κ*(ρ) ≥ 1 − 86ρ (the NS04 conjecture κ(ρ) → 1 with a linear
rate), survives a line-by-line check. The verdict is **VALID WITH FIXES**: all fixes are minor and specified in §4, and none
changes a statement or a constant. Theorem B is **VALID**. Novelty: Theorem A and Corollaries 5.1–5.2 are **NEW AS FAR AS WE
CAN TELL**. Theorem B's qualitative part (κ*(ρ) < 1) is essentially implicit in NS04; its explicit rate is new but elementary.
Per `ROLES.md`, an independent blind reconstruction is still needed before anything is tagged [proved].

## 0. Verdict table

| Claim (constructor_A.md) | Verdict | Novelty |
|---|---|---|
| 1.1 genus-0 form; n(t) = O(t^{ρ+ε}) | VALID (wording fix F4) | KNOWN (standard) |
| 1.2 H, φ; (H1)–(H3) | VALID | standard |
| 2.1 one-factor identity; (S1)–(S4) | VALID | standard |
| 2.2 decomposition; bounds on E_near, E_far, V₀ and the L¹ bound on E_mid | VALID (one-sentence fix F6) | standard |
| 2.3 rational structure: ≤ 2M solutions of E_mid = c, ≤ 4M zeros of E_mid′ | VALID | standard |
| Lemma 3.1 (counting with bounded variation) | VALID | elementary, known type |
| Lemma 3.2 (per-circle lemma) | VALID WITH FIX F1 (an unjustified side remark; δ unaffected) | NEW AS FAR AS WE CAN TELL |
| Theorem A (C_A = 85.19) | VALID WITH FIXES F2, F3 | NEW AS FAR AS WE CAN TELL |
| Cor. 5.1: κ*(ρ) ≥ 1 − 86ρ, so κ*(ρ) → 1 | VALID | NEW AS FAR AS WE CAN TELL |
| Cor. 5.2: order zero, multiplicative lower bound | VALID | NEW AS FAR AS WE CAN TELL |
| Cor. 5.3 | VALID | immediate from 5.1 |
| §6 Lemma 6.1 / Cor. 6.2 (forward peak) | VALID (citation fix F7) | technique KNOWN (Pólya peaks); result superseded by Theorem A |
| §7 order of f = 1 + P is exactly ρ | VALID | KNOWN (Borel's theorem) |
| Lemma 7.1 | VALID | new as a written lemma; it is what Fryntov's example is built for |
| Theorem B, qualitative: κ*(ρ) < 1 for all ρ ∈ (0,1) | VALID | essentially implicit in NS04 (see §5) |
| Theorem B, explicit: 1 − κ*(ρ) ≥ exp(−3.85/ρ − 3.5) for ρ ≤ 1/2 | VALID | NEW AS FAR AS WE CAN TELL (elementary) |
| §8 (H1, N2, G1, G2) | heuristic/numerical, so no verdict; the cage density formula is correct | — |
| §9 numerics | reproduced | — |

## 1. Line-by-line checks

### §1 Setup
- **1.1.** Jensen's inequality must be applied to the counting function n_a(t) = n(t) − m of the zeros of f/z^m. Then
  n_a(t) log 2 ≤ log M(2t, f/z^m) − log|c|, and adding m gives n(t) = O(t^{ρ+ε}). Hadamard gives deg Q ≤ ρ < 1, so Q is
  constant, and a transcendental f has infinitely many zeros. All correct; the only issue is the n vs n_a wording (F4).
- **1.2.** H(t) = ∫_1^∞ n(tv)v^{−2}dv ≥ n(t). The right derivative φ′₊ = 1 − n/H follows from right-continuity of n.
  φ is locally Lipschitz, hence absolutely continuous, and φ′₊ ∈ [0,1] makes it 1-Lipschitz.
  (H3): the Stieltjes integration by parts gives the closed form H(T) = n(T) + T·Σ_{|a|>T} 1/|a|. This identity is exact,
  and I used it in the numerics. The bound in (H1) is correct.

### §2 One circle
- F′ = Re(zf′/f) = m + Σ Re(z/(z − a_k)), and the series converges uniformly because Σ1/|a_k| < ∞. Correct.
- **2.1.** Re(1/(1−w)) = ½ + (1−|w|²)/(2|1−w|²) with w = a/z, and both Poisson forms follow. Unimodality gives
  V(P/2) = 4q/(1−q²). (S1)–(S3) follow from q ≤ 1/K and 1 − q̃ ≥ (K−1)/K. (S4) holds because (1 + P)/2 has integral 2π and
  |1 − P̃| ≤ 1 + P̃. All correct.
- **2.2.** The identity F′ = N′ + E_near + E_mid + E_far is correct. Both sup bounds are correct. For V₀: near terms contribute
  ≤ 4K/(K²−1) each (since q < 1/K), and far terms sum to ≤ 4K²Φ/(K²−1). Subadditivity of total variation for the infinite
  far series needs one sentence: variation is lower semicontinuous under pointwise (here uniform) convergence (F6).
  ‖E_mid‖₁ ≤ 2πM by (S4).
- **2.3.** Re(z/(z−a)) = ½[z/(z−a) + s²/(s² − āz)] on |z| = s. D has degree 2M and no zeros on the circle, because
  |a| ≠ s and |s²/ā| ≠ s. deg P ≤ 2M and deg z(P′D − PD′) ≤ 4M. Correct.
  Edge case: E_mid can be constant with M ≥ 1. A reflection pair (a, s²/ā) contributes exactly 1 on the circle. The lemma's
  case split (B = ∅, or G = ∅) covers this, and I checked it numerically (§3).

### Lemma 3.1
I checked each step:
- the change of variables and Tonelli, giving the count as ∫_Ω W;
- the case q = 0 (then |J| < 2π/λ);
- the tiling: I₁ = [y₀, y_1] has length < 2π, I_j has length exactly 2π, ω ≤ ω(y_j) + V_{I_j}(ω), and the leftover
  [y_q, y₁] costs < 2π/λ;
- the full period: N ≥ 1 is automatic from F′ ≥ λ > 0; the intervals [y_j − 2π, y_j] tile exactly one period of the
  2πN-periodic ω, and V over one period equals V_circle;
- V(1/F′) ≤ V(F′)/λ².

Sanity checks: F = Nθ gives W ≡ 1 against the bounds 1 − 1/N (arc version, J = [0,2π]) and 1 (period version). On an arc
J it gives the bound |J|/2π − 1/N, against the true value |J|/2π + O(1/N). **VALID.**

### Lemma 3.2
- **Step 1** (Chebyshev): |B|/2π ≤ μ/η. If G = ∅ then δ ≥ 1, so the claim is trivial.
- **Step 3.** ∂B ⊂ Z = {|E_mid| = ηN′}, and |Z| ≤ 4M when B ≠ ∅ (otherwise E_mid ≡ ±ηN′ would give B = ∅). B is a finite
  union of open arcs, and each nondegenerate component of G has two endpoints in Z. Distinct components have disjoint
  endpoint sets, because two components sharing an endpoint would form a connected subset of G. So p ≤ 2M.
- **Steps 4–6.** There are ≤ p + 4M ≤ 6M monotone pieces, so ΣV_J(E_mid) ≤ 12ηMN′. On G, F′ ≥ (1 − η − β)N′ = λ.
  Summing Lemma 3.1 over the arcs gives δ exactly as stated. **The constant δ is correct.**
- **Issue F1.** The last bullet of Step 6 ("the full-circle case gives the even better bound |Ω|(1 − V₀/λ²)") is
  unjustified. If B = ∅ but E_mid is non-constant, F′ also carries V_circle(E_mid), which can be as large as 8ηMN′
  (Step 4, "at most 4M arcs"). V₀ does not contain this term. The correct full-circle bound is |Ω|(1 − (V₀ + 8ηMN′)/λ²),
  which is still ≥ |Ω|(1 − δ). So the lemma's conclusion is unaffected.
- The "O(1/(KN′))" for V₀/λ² in the NOTE ledger (row A0) is only true when KΦ = O(N′) (F5). That holds where Theorem A uses
  the lemma, since there KΦ/N′ ≤ 1 + μ₀.
- **Verdict:** VALID WITH FIX F1.

### Theorem A
- **Step 0 (polynomials).** With K(s) = s/(2max|a_k|), every zero is near, M = Φ = 0, and δ = V₀/λ² → 0. Correct.
  Polynomials have order 0 anyway.
- **Transcendental f.** Then n(t) → ∞, so N′(s) ≥ 1 for s ≥ s₁. The factor z^m adds exactly m to F′ with no variation, enters
  both N′ and n(Ks) = N′ + M, and is invisible to (H3) because dn on (T,∞) does not see m. Correct.
- **Step 1.** μ ≤ e^ℓ − 1 (from n(Ks) ≤ H(Ks)) and KΦ/N′ ≤ e^ℓ (from (H3)) are correct. When ℓ ≤ ℓ₀: β ≤ β₀ = (2+μ₀)/(K−1),
  δ is increasing in β, the bound is C₁μ + C₂/N′, and the chord bound gives e^ℓ − 1 ≤ (μ₀/ℓ₀)ℓ. When ℓ > ℓ₀ the bound is
  trivial. Inequality (4.2) is correct.
- **Step 2.** The identity ℓ = [φ(w+c) − φ(w−c)] + ψ(w−c) holds with ψ = −log(1 − φ′₊). The bound
  min{1, C₃ψ} ≤ (C₃+1)φ′₊ is checked in both cases (x ≤ or > 1/(C₃+1)), so (4.3) is correct.
- **Step 3.** The substitution s = re^{−u} gives weight 2e^{−2u}du. The convention for s < s₁ is harmless because h ≥ 0.
  ε₁(r) → 0. Correct.
- **Step 4.** ∫_a^b[φ(x+c) − φ(x−c)]dx = ∫_{b−c}^{b+c}φ − ∫_{a−c}^{a+c}φ ≤ 2c[φ(b+c) − φ(a−c)]. The Lipschitz shift costs
  u + c, and ∫2u e^{−2u}du = ½. So (4.4) holds with the constant 2cC₃ + C₃ + 1 = C_A. Correct.
- **Step 5.** h ≤ C_A, so Ĥ is bounded and measurable, and a point V ∈ [τV₂, V₂] with Ĥ(V) ≤ mean exists. Correct.
  The radii depend only on n, never on Ω, which gives uniformity in Ω (including α → 0). The quantifier order is the one
  κ* needs.
- **Issue F2 (measurability).** D(r) integrates 1 − min{1, X(s)}, but the measurability of s ↦ X(s) is not addressed.
  It is true and easy to prove; see F2 in §4 for two ways to fix it, and for the measurability of {arg f ∈ Ω}.
- **Order vs lower order.** The genus-0 representation needs upper order < 1, i.e. the standard notion used in NS04 and the
  NOTE. The averaging step uses only φ(V₂ + c) ≤ (ρ′ + o(1))V₂ along some sequence V₂ → ∞, so (A) even holds with ρ replaced
  by liminf_{V→∞} φ(V)/V. That is an optional strengthening, not needed and not claimed. I make no claim about the lower
  order of f itself.
- **Constants (recomputed independently with exact arithmetic).** With K = 9, μ₀ = 1/15, η = 0.14:
  - β₀ = 31/120;
  - 1 − η − β₀ = 0.6016667;
  - C₁ = 15.107805;
  - C₂ = 2.569041;
  - ℓ₀ = 0.0645385;
  - C₁μ₀/ℓ₀ = 15.605982 > 1/ℓ₀ = 15.494622, so C₃ = 15.605982;
  - **C_A = 85.18568** (< 86).

  My own grid search gives a minimum of 85.146; the constructor's Nelder–Mead gives 85.134, and I reproduced it.
- **Verdict:** VALID WITH FIXES (F2; cosmetic F3).

### Corollaries 5.1–5.3
- Any κ < 1 − C_Aρ is admissible for every f of order ρ ∈ (0,1). The two-sided bound uses the complementary arc, giving
  |A − α/2π| ≤ C_Aρ + ε.
- 5.2: at ρ = 0 take ρ′ → 0. The lower bound is multiplicative; the upper bound is additive, as in NS04.
- All VALID.

### §6
- (P1): the right derivative of ψ₁ at a maximum point on [U,∞) is ≤ 0. (P2) is immediate.
- Cor. 6.2: N′(s) ≥ n(t₀) because s/K > t₀, and H(Ks) ≤ H(K²Tt₀) ≤ (K²T)^{ρ₁}H(t₀). The inner disc costs T^{−2}.
  With T = ρ^{−1/2} one gets ℓ* ≈ (ρ/2)log(1/ρ) ≤ ℓ₀ for small ρ, and the asymptotic (C₁/2 + o(1))ρ log(1/ρ) is correct.
- **Verdict:** VALID. Lemma 6.1 is the classical Pólya-peak device (A. Edrei, J. Analyse Math. 14 (1965); NS04 §4 itself
  maximizes n(r)/r^δ), which should be cited (F7).

### §7 Theorem B
- **Order.** n_P(t) ≤ t^ρ/(1 − T^{−ρ}) and n_P(T^k) ≥ T^{kρ} − 1. P is a genus-0 canonical product of order ρ (Borel), and
  |M(r,f) − M(r,P)| ≤ 1. Correct. Note m_k ≥ 1 because T^{kρ} > 1.
- **Lemma 7.1.** For j < k: 1 + (3/2)T^{k−j} ≤ 2T^{k−j}, since T^{k−j} ≥ 2. For j > k:
  1 + (3/2)T^{k−j} ≤ exp(2T^{k−j}). Then m_k log ϱ ≤ (T^{kρ} − 1)log ϱ because log ϱ < 0, and m_j ≤ T^{jρ} turns both sums
  into T^{kρ}Γ. Correct for every ρ ∈ (0,1), not only ρ ≤ 1/2. P is holomorphic, so the sup over D_k is attained on ∂D_k;
  that is what I tested numerically.
- **Theorem B.** The disc {|w − 1| < sin(α/2)} lies in S_α. The D_k are disjoint because (3/2)T^k < (1/2)T^{k+1}. Choosing
  k maximal with (1+ϱ)T^k ≤ r gives A(r,S_α,f) > c for all large r. The complement S′_α has opening 2π − α. NS04's
  definition (θ₁ < arg w < θ₂) allows this, and NS04 itself applies its lower bound to the complementary sector C∖S. If
  one insists on openings ≤ π, split S′_α into two sectors; the conclusion is the same, because κ* asks for all sectors at
  the same r. Letting α → 0 gives κ ≤ 1 − c. Correct.
- **Explicit bound** (exact arithmetic):
  - Γ(e^{1/ρ}, ρ) ≤ 0.92068/ρ + 1.5674 holds analytically for ρ ≤ 1/2: the constant part is
    (log 2 + 2)e^{−1}/(1−e^{−1}) = 1.56735, and T^{−(1−ρ)} ≤ e^{−1}. I also checked it at 11 values ρ ∈ [0.001, 1/2]. It is
    tight at ρ = 1/2: 3.408696 ≤ 3.40876.
  - Γ ≥ 0.92067/ρ ≥ 1.84 there, so e^{−Γ} < 1/2.
  - log c₀(T = e^{1/ρ}) ≥ −3.8414/ρ − 3.43 ≥ −3.85/ρ − 3.5 at every tested ρ. Analytically the bound is
    −2(0.92068/ρ + 1.5674) − 2/ρ − 2 log(1 + e^{−1.84}) = −3.84136/ρ − 3.4296.
  - Taking T = e^{x/ρ} and optimizing over x, the limiting constant is 2·min_x[x e^{−x}/(1−e^{−x})² + x] = 3.8387
    (at x = 1.037), consistent with "log c₀ ≈ −3.84/ρ".
- **Verdict:** VALID.

### §8–§9
- §8 is correctly labelled heuristic. I checked the cage density analytically: the coefficients σ̂(n) = N(−1)^{n+1}R^n give
  log-potential −N log|z| + const in |z − 1| < R, and positivity holds iff p > 2NR/(1 − R).
- cage.py and aligned.py rerun to outputs identical to cage_out.txt and aligned_out.txt. constants.py reproduces the
  numbers quoted in §5.1 and §7: refined C_A = 85.134, and ρ·log c₀ = −3.913 at ρ = 0.1 and −3.846 at ρ = 0.01.
- Cosmetic: the rows of percircle_out.txt labelled "aligned m=… d=…" use equally spaced angles 2πj/m and are not the aligned
  construction. The §9 table correctly takes its "aligned jumps" rows from aligned_out.txt (F8).

## 2. Attacks attempted (all failed to break the proof)
- **Mid zeros just outside the circle, where F′ is very negative.** Those θ fall in B. Measured deficiency ≤ μ/2, against a
  lemma bound of at least 11μ for every admissible K and η.
- **Reflection pairs, where E_mid is constant with M ≥ 1.** These are handled by the case split; δ_obs = 0.
- **A single zero (m = 0) at |a| = qs.** The true deficiency is exactly q. The lemma's bound is 4K/((K²−1)(1−η−β)²) with
  K < 1/q, which is at least 4q. Consistent; this is the case where the lemma is tightest (ratio 0.22).
- **Huge far sums Φ.** These enter through β and V₀; in Theorem A they are controlled by KΦ/N′ ≤ e^ℓ.
- **Irregular n(t) with huge jumps.** Bad circles sit in log-windows of width 2 log K around the jumps. ψ is large only where
  φ′₊ ≈ 1, and there it is truncated by min{1,·} and charged to φ′₊, whose log-average is ≤ ρ.
- **Consistency with Theorem B and with Fryntov's example.** e^{−3.85/ρ} ≪ 85ρ. No contradiction for any ρ.

## 3. Independent numerics (evidence only; code in /tmp/audit_soa)
- **percircle_audit.py** is my own implementation of Lemma 3.2's setting. It computes an exact continuous branch, the
  push-forward of the piecewise-linear interpolant with exact splitting across bin boundaries, and the minimum of the
  lemma's δ over K ∈ [2, 200] and η.
  - 22 adversarial configurations: single zeros (m = 0), coincident zeros, large Φ, mid zeros just outside the circle
    (d = 10^{−3}, 10^{−4}, 0.2), reflection pairs, and aligned jumps with m = 20–100.
  - 60 random mixed configurations.
  - **No violation.** The worst ratio δ_obs/δ_lemma overall is 0.22: a single zero at |a| = 0.05s with m = 0 gives
    δ_obs = 0.0500 against 0.229.
  - With mid zeros present, the worst ratio is 0.043 (aligned jumps, where δ_obs ≈ 0.95–0.97·μ/2). Among the random
    configurations it is 0.035.
- **smallrho_check.py** is a non-vacuous regime: ρ = 0.002, 700 zeros at log|a_k| = (log k)/ρ plus N(0, 0.3) jitter, with
  random arguments. It adds 8 groups of 6 zeros with nearly equal moduli (spread 0.002 in log-radius), and uses 24 circles
  with N′ = 248–444.
  - δ_obs ≤ 0.0095 (mean 0.0005), against Lemma 3.2 bounds of 0.0024–0.32 (all satisfied).
  - The mean of the Step-1 bound min{1, C₃ℓ} + min{1, C₂/N′} is 0.187, against C_Aρ = 0.170. So the averaging
    bookkeeping of Theorem A is of the right size.
- **thmB_check.py** tests (T, ρ) = (10, 0.5), (10, 0.3), (6, 0.8) with ϱ = e^{−Γ}/2 and k = 1…6. The observed
  max_{∂D_k} log|P| lies far below the proved bound in every case (e.g. −262.7 vs −65.8 at T = 10, ρ = 0.5, k = 4).
  This holds for ρ > 1/2 too.
- **constants_check.py**: the values quoted in §1 above.

## 4. Required fixes (all minor)
- **F1** (Lemma 3.2, Step 6, last bullet). Replace it with: "If G is the whole circle (B = ∅), Lemma 3.1 (full period)
  and Steps 4–5 give |Ω|(1 − (V₀ + 8ηMN′)/λ²) ≥ |Ω|(1 − δ)."
- **F2** (Theorem A, Proof, before (4.1)). Use either option.
  - **(a) Prove X is Borel.** For s ∉ E := {|a_k|}, F_s′ ≢ 0: if N(s) ≥ 1 its mean is N(s); if N(s) = 0, F_s′ ≡ 0 would make
    the harmonic function arg f constant on the disc, so f would be constant. So F_s is piecewise strictly monotone with
    finitely many pieces, and the push-forward μ_s of dθ is absolutely continuous. By Lebesgue differentiation,
    X(s) = inf_I μ_s(I)/|I| over arcs I with rational endpoints. For fixed I, s ↦ μ_s(I) is continuous on each component
    of (0,∞)∖E (dominated convergence; F_s(θ) ∈ ∂I + 2πZ only at finitely many θ). Hence X is Borel.
  - **(b) Replace X by a Borel majorant.** Put b(s) := min{1, h(log s) + min{1, C₂/N′(s)}} for s ≥ s₁ outside the countable
    exceptional set, and b := 1 otherwise. Steps 1–2 give |{θ : arg f(se^{iθ}) ∈ Ω}| ≥ |Ω|(1 − b(s)). Then use
    D(r) := (2/r²)∫_0^r b(s)s ds; Steps 3–5 are unchanged.
  - **Also add:** for Lebesgue-measurable Ω the set {z : f(z) ≠ 0, arg f(z) ∈ Ω} is measurable, because arg f is a smooth
    submersion off the discrete set {ff′ = 0} and therefore pulls null sets back to null sets.
- **F3** (header of constructor_A.md). Change "C_A ≈ 86 with the choices in §5" to "C_A ≈ 85.19 (< 86)".
- **F4** (1.1). State Jensen's inequality for n(t) − m, the zeros of f/z^m.
- **F5** (NOTE ledger, row A0). Replace "+ O(1/(KN′))" by "+ V₀/λ², V₀ = (4K/(K²−1))(N′ + KΦ)". The O(1/(KN′)) form holds
  only if KΦ = O(N′).
- **F6** (2.2). Add one sentence: total variation is lower semicontinuous under pointwise convergence, so V(E_far) is at
  most the sum of the variations of its terms.
- **F7.**
  - §6: cite Pólya peaks for Lemma 6.1: A. Edrei, "Sums of deficiencies of meromorphic functions", J. Analyse Math. 14
    (1965), 79–107.
  - §7 Remarks: state that κ*(ρ) < 1 also follows, for ρ > 1/2, from NS04's other example (f → 1 uniformly in an angle)
    combined with the same complementary sector. So only the explicit rate, and the fact that one construction covers all
    ρ ∈ (0,1), are new.
- **F8** (§9 / percircle.py). Rename the equally-spaced "aligned" rows to avoid confusion with aligned.py.

## 5. Literature (searches done 2026-12-06)
- **Citations of NS04.**
  - OpenAlex: the only record is W1769431056 (2004, arXiv; a title search finds no separate journal record). It has
    cited_by_count 0, and the filter for works referencing it returns 0.
  - A second scholarly citation index lists 1 citing record, which is unrelated to the problem.
  - zbMATH Open API: Zbl 1076.30031, reviewed by M. Jarnicki; the review only restates the results. The query
    ci:1076.30031 returns no citing documents; I validated the syntax on Zbl 0115.06203, which returns 17.
- **arXiv API.** all:"coarse equidistribution" and abs:"argument of entire functions" each return only math/0410341
  (NS04 itself).
- **Web searches** (English and Russian) on the distribution of arg f for small-order and order-zero functions, value
  distribution in sectors, Fryntov's example, cos πρ/Kjellberg/Barry, Edrei–Fuchs, Drasin, Eremenko and Hayman:
  - Goldberg–Ostrovskii, *Value distribution of meromorphic functions*: Ch. VI concerns the distribution of a-points in
    angles, not areas of preimages of sectors under arg f.
  - Hayman–Lingham, *Research Problems in Function Theory* (2019): no problem on areas of sector preimages.
  - The Eremenko–Langley survey (2008) and Eremenko's 2003 progress list: nothing.
  - The cos πρ literature, including a 2021 paper "On subharmonic and entire functions of small order: after Kjellberg":
    only log m(r) vs log M(r).
  - M. Sodin (Sib. Mat. Zh. 1990): a-points by arguments.
  - Fryntov's papers: minimum modulus and spread.
- **Why classical theorems do not give the result.** cos πρ/Barry-type statements control log|f| on circles only up to
  o(log M(r)). That is far coarser than the angular scale 2π/n(r) needed for a multiplicative bound at small α. NS04's
  Theorem 1.2 method gives only an additive error.
- **Conclusion.**
  - κ(ρ) → 1, any quantitative version of it, and a multiplicative order-zero version: NEW AS FAR AS WE CAN TELL.
  - The ingredients are standard: Poisson splitting, Koksma-type bounded-variation counting, and Pólya-peak averaging over
    log r. The per-circle O(μ) lemma, via the rational structure of E_mid, appears new.
  - Theorem B: the qualitative part is implicit in NS04's two examples plus the complementary-sector trick NS04 itself uses
    after its Theorem 1.2. The explicit exp(−3.85/ρ − 3.5) is new but elementary.
