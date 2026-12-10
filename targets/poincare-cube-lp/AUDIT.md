# AUDIT — poincare-cube-lp (N205)

## First pass (constructor A; `constructor_A.md`, md5 b5b9cb2a5a34e0bd1a0116a0e99ed30e, commit af02d501)
Claims: A1 (1 − s_{p'} = σδ + O(δ²), σ = (e^{1/2}∫_0^1 e^{−t²/2}dt − 1)/2 = 0.20534…, δ = 2 − p); **A2** (Theorem A2: the dictator x_1 is a strict local
minimizer of R_p, uniformly in the dimension, with an explicit radius); **A7** (Proposition A7: for every n there is p_n < 2 with κ_{p,n} = 1 on
[p_n, 2)); A4/A3 (ceiling: any function M satisfying the two-point inequality of INV proves at most κ ≤ 1/s_p, Davis' constant, and
1/s_p = 1 − σδ + O(δ²)); A4′ (Boolean functions: R_p ≥ 1 for p ≥ 2 log₂(3/2), via Kahn–Park); **A5** (κ_p < 1 for every p ∈ [1, 1.1122], certified
interval arithmetic with explicit symmetric functions); A6 numerics (min R_p = 1 for p ≥ 1.12; conjecture κ_p = 1 on [p_*, 2), p_* ≈ 1.1156).
- Hostile audit A (bc-d4811829…, `audit_hostile_A.md`, md5 425f97df56e9fa9f5eda83e3c317f228), finished 05:40 PT: **no fatal error.** A1, A7, the
  ceiling and the Boolean result VALID; A2 and A5 VALID WITH FIXES (A2's radius had been certified only at sample p — the auditor certified
  η = 0.43 on all of (1, 2); the limit radius is 0.43128, not 0.4315; U(1.109) rounded below its proof; label and reference slips); numerics
  correctly labelled. **Serious S1 (novelty):** the ceiling κ ≤ 1/s_p is implicit in INV18 §3.2 together with INV18 §1 (any two-point M gives a
  non-sharp square-function bound), so it is not new. Novelty otherwise: A2, A7 and A5's explicit range NEW AS FAR AS WE CAN TELL; the Boolean
  result is a corollary of Kahn–Park.
- Blind reconstruction A, level 1 (bc-8c9fc13f…, `blind_reconstruction_A.md`, md5 f1ecde026d37fde2817b592a932b9234), finished 06:13 PT, from
  `blind_statements_A.md`: R1 (A1), R2 (A2, stronger: η₀ = 1/3 works for every p ∈ (1, 2) and every n; η₀ = 1/2 for p ≤ 1.5), R3 (A7, via R2;
  p_n from compactness, not explicit), R4 (the ceiling, proved without citation; Davis 1976 used only to identify s_p), R5 (A5, its own explicit
  function on {−1,1}^20001, rigorously certified on p-intervals covering [1, 1.1122], margin ≥ 0.00225), R6 (Boolean, citing Kahn–Park Thm 1.1) —
  all **proved** independently, no other extra hypotheses.

## Coordinator's verdict (06:14 PT)
**VERIFIED (hostile audit + blind reconstruction), with the fixes of `audit_hostile_A.md`:** A2 — the dictator is a strict local minimizer of the
Poincaré ratio uniformly in the dimension (radius 1/3 for every p ∈ (1, 2)); **A7 — in every fixed dimension the sharp constant equals 1 near
p = 2, so it is not s_{p'} there**; A5 — **κ_p < 1 for every p ∈ [1, 1.1122]** (the first explicit range with an upper bound below 1, certified
by two independent computations); A1 — the first-order expansion of s_{p'} at p = 2. New as far as we can tell (A2, A7, A5). The ceiling of the
two-point method is correct but implicit in INV18 §3.2 (credited, not claimed); the Boolean case is a corollary of Kahn–Park. Open: whether
κ_p = 1 near p = 2 uniformly in the dimension (the missing lemma sup_n p_n < 2), which would show that s_{p'} is not sharp near p = 2, not even
to first order; numerics support κ_p = 1 on [1.1156, 2). **N205: PARTIAL (modest).** Paper: `paper/poincare-cube-lp/`.

## Second pass (constructor B, finished 2026-12-10 03:58 PT; `constructor_B.md`, 519 lines, md5 2a056e745747573464a6a81fccc58e66) — UNAUDITED
Claims: **Theorem 1** (Ehrhard rearrangement: for 1 < p < ∞, u ∈ W^{1,p}(γ_n) ⟹ u^♯ ∈ W^{1,p}(γ_1), equimeasurable, ∫|(u^♯)′|^p dγ_1 ≤ ∫|∇u|^p dγ_n; self-contained
Gaussian Pólya–Szegő via isoperimetry, Sard, coarea; the best constant in (G) is dimension-free); **Theorem 2** (Ent_p(ψ) ≤ (1 − 0.00285δ)E|ψ′|^p for p ∈ [2 − δ₀, 2),
δ₀ non-explicit; blow-up lemma); **Theorem 2E / Corollary 3E: (G) for all n, all φ ∈ W^{1,p}(γ_n), p ∈ [2 − 10⁻⁶, 2) — Problem prob:gauss answered positively**;
explicit lemmas: E ψ′ = 0 case for p ≥ 1.769 (Lemma 2.4), large perturbations (2.5), Φ_p(a + Z) ≥ 0.0228δ (2.6), linear term ≤ 45.1δ‖g‖_p (2.7), quantitative
remainder with the gradient split at e^{6000} (4.1). [failed]: half-line decoupling (numerical counterexample); pointwise Bregman bound (first-order loss).
[numerical]: true threshold p_* ≈ 1.1156 in every dimension. Remaining for the cube: a mixed cube–Gaussian Pólya–Szegő inequality.

## Launched (2026-12-10 04:05 PT)
- Hostile audit B (bc-2c0065e6…) → `audit_hostile_B.md` (code in `code_hostile_B/`).
- Blind reconstruction B, level 1 (`blind_statements_B.md`: R1 dimension reduction, R2 1D inequality near p = 2, R3 prob:gauss, R4 mean-zero derivative, R5 affine
  functions; bc-2a077d0a…) → `blind_reconstruction_B.md` (code in `code_blind_B/`).

## Hostile audit B (bc-2c0065e6…, `audit_hostile_B.md`), finished 2026-12-10 04:26 PT — recorded by the coordinator
**VALID WITH FIXES; no fatal or serious finding; the positive answer to Problem prob:gauss stands.** VALID: Lemmas 1.1–1.5 and Theorem 1 (moderate: Theorem 1 is
Ehrhard's principle and must be credited as KNOWN — Ehrhard 1983/84, Carlen–Kerce 2001), (E1)–(E3), Lemma T, Lemma P, Lemmas 2.4, 2.7, identity (2.4), Lemma 3.1,
Theorem 2, Lemma 4.1, Theorem 2E, Corollaries 3 and 3E. Lemma 2.6 VALID WITH FIXES (at p = 1.9 the proof gives c_A = 0.022797 < 0.0228; splitting at |a| = 1 gives
c_A = 0.044; nothing downstream changes: Theorem 2E has c_A ≥ 0.02484 for δ ≤ 10⁻⁶). Minor: Lemma 2.5 rounding 0.916 → 0.9161; §8 CLT paragraph is a remark, not
proved; the '§4: δ ≈ 10⁻³–10⁻⁴' estimate is unsupported (Lemma 4.1 as built limits δ to ~10⁻⁵). Constants confirmed by interval arithmetic: 8√(π/2) ≈ 10.0265,
κ₀ = 0.397496, Lemma 4.1 coefficients 0.786 and 0.0801 (≤ 0.79), C₂ ≤ 127.5624, C₂²/0.84 ≤ 19383, final margin 0.0034δ; the argument works up to δ = 1.177·10⁻⁶.
Numerics: adversarial remainder ratio 0.4999 (vs 0.79 allowed); 2D rearrangement tests strict; §5.1 counterexample reproduced. Novelty: Theorem 1 KNOWN; elementary
lemmas standard; **Theorems 2/2E and Corollaries 3/3E NEW AS FAR AS WE CAN TELL** (checked the works citing INV17, INV18 and related literature). Awaiting blind B.

## Blind reconstruction B (bc-2a077d0a…, `blind_reconstruction_B.md`), finished 2026-12-10 04:51 PT — recorded by the coordinator
**R1, R4, R5 PROVED; R3 proved conditional on R2; R2 NOT RECONSTRUCTED; no discrepancy.** R1 (dimension reduction) for every 1 < p < ∞, signed u: Bobkov's
functional Gaussian isoperimetric inequality and the coarea formula for C¹ functions without critical points (critical points removed by adding an independent
Gaussian coordinate u(x) + εy). R5 with 0.205δ (δ/2 for |a| ≥ 1; claimed 0.0228δ; true minimum ≈ 0.347δ at p = 1.9, a = 0). R4 on [1.769, 2] in a stronger form,
Ent_p ≤ 0.886 E|ψ′|^p (the threshold 1.769 looks methodological; numerical minimum ratio 1.86 at p = 1.5). R2 (the 1D inequality near p = 2) not reconstructed:
the missing piece is a modular (Orlicz-type) Poincaré inequality with constant below 1 covering derivatives with tall narrow spikes; splitting by convexity fails
at first order in δ. Numerics: infimum 1 + 0.349δ (p = 1.9), 1 + 0.363δ (p = 1.99), grid-stable — the claimed p₀ = 2 − 10⁻⁶ and gain 0.00285δ are plausible (far from
sharp). → R2 needs an independent check before Corollary 3E can be verified: blind reconstruction B2 (level 2, R2 only, qualitative p₀ < 2 suffices) launched.

## Launched (2026-12-10 04:55 PT)
- Blind reconstruction B2, level 2 (R2 only; hint: the constructor's strategy, compactness route allowed; bc-ef894317…) → `blind_reconstruction_B2.md` (code in `code_blind_B2/`).

## Blind reconstruction B2 (bc-ef894317…, `blind_reconstruction_B2.md`), finished 2026-12-10 05:20 PT — recorded by the coordinator
**R2 PROVED (level 2, R2 only; non-explicit p₀ < 2; no extra hypotheses; signed ψ allowed).** Route: density to C_c^∞; global compactness (a normalized
counterexample sequence converges to ±Z, so E ψ′ → ±1 and E Q_p(g′) → 0 — the cases E ψ′ = 0 and large perturbations need no direct treatment); local theorem near
a + Z: main term Φ_p(a + Z) ≥ 0.1δ for δ ≤ 0.005 uniformly in a, linear term O(δ)‖g‖_p (orthogonality to {1, x}), quadratic remainder split at E Q_p(g′) = ε₂δ
(crude bounds below; blow-up above gives E R ≤ ¾ E Q_p(g′); gradient spikes have vanishing L¹ mass and a Gaussian Hardy inequality removes them). By-product:
Ent_p(ψ) ≤ (1 − δ/40) E|ψ′|^p near p = 2. The explicit p₀ = 2 − 10⁻⁶ and the constant 0.00285 not attempted (owner directive). Numerics: 1D minimum ≈ 1 + 0.363δ.

## Coordinator's verdict, second pass (2026-12-10 05:22 PT)
**VERIFIED (hostile audit B: VALID WITH FIXES; blind reconstruction B: R1, R4, R5 proved, R3 given R2; blind reconstruction B2, level 2: R2 proved).** Verified by
two passes: Theorem 1 (dimension reduction by Ehrhard rearrangement; KNOWN — Ehrhard 1983/84, Carlen–Kerce 2001; credit it); **Theorem 2 (there is δ₀ > 0 such that
Ent_p(ψ) ≤ (1 − cδ) E|ψ′|^p for p ∈ [2 − δ₀, 2) and every ψ ∈ W^{1,p}(γ₁))**; **Corollary 3: Problem prob:gauss has a positive answer — there is p₀ < 2 such that
∫|φ|^p dγ_n − |∫φ dγ_n|^p ≤ ∫|∇φ|^p dγ_n for all n, all φ ∈ W^{1,p}(γ_n) and all p ∈ [p₀, 2)**; Lemmas 2.4 (E ψ′ = 0, p ≥ 1.769), 2.6 (affine functions) in their
corrected forms. One pass (hostile): the explicit p₀ = 2 − 10⁻⁶ (Theorem 2E / Corollary 3E) and the gain 0.00285δ (†). Owner directive: constants not pursued.
Fixes (hostile B): credit Theorem 1 as known; Lemma 2.6 constant at p = 1.9; Lemma 2.5 rounding; §8 CLT paragraph a remark; drop the unsupported 'δ ≈ 10⁻³–10⁻⁴'.
Novelty: Theorems 2/2E and Corollaries 3/3E NEW AS FAR AS WE CAN TELL. **N205 stays PARTIAL (stronger)**: the Gaussian obstruction to κ_p = 1 near p = 2 is removed;
open: the cube problem itself (a mixed cube–Gaussian Pólya–Szegő inequality would be needed), the threshold p_* ≈ 1.1156 [numerical]. Paper version 2 writer launched.

## Third pass (constructor C, finished 2026-12-10 07:39 PT; `constructor_C.md`, md5 53659d37a7d5057b5b16a8dc0beb7f65) — UNAUDITED; no audit commissioned
Target: the cube problem uniformly in n near p = 2 (missing lemma K5). **Not reached.** Claimed [proved]: C1 (δ-uniform invariance: for f of degree ≤ d, Var f = 1,
maximal influence ≤ τ and p ∈ [3/2, 2): |Φ_p(f) − Φ_p^G(f̃)| ≤ 7.54 δ ε^{1/2}, ε = 0.6·3^{3(d−1)/2} d^{5/2} τ^{1/2} ≤ 1, δ = 2 − p, every n and mean); C3–C5 (invariance on mixed
cube/Gauss spaces; Ehrhard rearrangement for separable mixed functions g(x) + a(y); Var_p f ≤ Σ_j E|D_j f|^p); obstructions by example (the two-point inequality does not
tensorize; smoothing does not remove the degree bound; the heat-flow route fails). [conditional on the verified Corollary H and Theorem B] C2 (degree ≤ d and maximal
influence ≤ τ_d Var f ⟹ Φ_p(f) ≥ (c/2)3^{−(d−1)/2}δ(Var f)^{p/2} for all n and p ∈ [p₀, 2)); Corollary 2.3 (bounded-degree transitive-symmetric functions satisfy the
inequality for p ∈ [p₀(d), 2), uniformly in n). [failed] ordering a martingale to combine C5 with C2. Missing lemma (7.1) ('dictator plus a Gaussian function'):
∫[(1 + a′²)^{p/2} − ½(|1 + a|^p + |1 − a|^p)]dγ₁ + |∫a dγ₁|^p ≥ 0 for p near 2 — necessary (CLT) and true for affine a; not sufficient. [numerical] (7.1) at p = 1.6, 1.9,
1.99: minimal ratio > 1, affine minimizers.
Coordinator's decision (2026-12-10 07:42 PT, owner directive): restricted-class and conditional results that do not change the status of N205 (PARTIAL (stronger));
recorded unaudited, no audit commissioned now.
