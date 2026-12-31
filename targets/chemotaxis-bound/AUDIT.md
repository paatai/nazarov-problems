# AUDIT — target chemotaxis-bound (P126-Q2, P126-Q1)

Claims (constructor_A.md): (1) the γ-free bound ||ρ(t)||_∞ ≤ C||ρ_0||_1 (t ≥ 1) of Kiselev–Nazarov–Ryzhik–Yao Remark 6.3 is false:
for γ ≥ 10^8, 1 ≤ T ≤ 10^{−4}γ^{1/2}, some time near T has ||ρ||_∞ ≥ 2.4·10^{−4}γ^{1/2}/T (general data), ≥ 4.4·10^{−3}γ^{1/4}T^{−1/2}
(radial data); (2) a γ-free bound can hold only for t ≳ γ^{1/2}; (3) Q1 radial: τ_C > L²/(100γ) when εM_0L²/γ < 25πe^{2.11γ}.

## Blind reconstruction (level 1)
- Agent: fresh subagent, 2026-12-06 01:46 PT. File: `blind_reconstruction.md`.
- Phase 1: independent proofs — general data 4.5·10^{−4}γ^{1/2}/T at exactly time T; radial 4.9·10^{−3}γ^{1/4}T^{−1/2}; τ_C ≥ L²/(82γ) in an
  explicit regime within Theorem 1.1's hypotheses.
- Phase 2: A's proofs check line by line; A's constants recompute to ≥ 2.647·10^{−4} (claimed 2.4·10^{−4}) and ≥ 4.467·10^{−3} (claimed
  4.4·10^{−3}); A's general-data bound holds at a time just after T (consistent with the claim). Minor issue outside the claims: A's
  Corollary A3 needs t_0 ≥ 1. Verdict: **VALID** (all three claims).

## Hostile audit (+ literature)
- Agent: fresh subagent, 2026-12-06 01:46 PT. File: `audit_hostile.md`.
- (1) **VALID** — the disproof matches the survey exactly (same equation, potential (4.11), dimension 2, L¹→L^∞, universal C, t ≥ 1,
  general data); every step and constant re-derived.
- (2) **VALID WITH FIXES** — Cor A3 needs "t_0 ≥ 1, or γ > (K/2.4·10^{−4})²" (false for t_0 < 1 if K may grow with γ); "γ-free inside
  |x| < r_1" holds only at fixed depth δ (distance δ from the rim), with constant 40δ^{−2} (Prop C).
- (3) **VALID** under Theorem B's hypotheses (upper half of B′ rests on the survey's Theorem 1.1).
- Independent solver matches the constructor's peaks within 0.1% (ring data up to γ = 10^6, point data up to 3·10^4): γ^{1/4} growth for
  radial data, γ^{1/2}× slowly growing factor for point data.
- Novelty: (1), Cor A3 and (3) NEW AS FAR AS WE CAN TELL; Prop C standard.

## Conclusion
Hostile (1) VALID, (2) VALID WITH FIXES, (3) VALID + blind VALID (all) ⇒ **verified (passed hostile audit and blind reconstruction)**,
2026-12-06 03:40 PT: the γ-free L¹→L^∞ bound of KNRY Remark 6.3 is false (lower bounds ≳ γ^{1/2}/T general, ≳ γ^{1/4}T^{−1/2} radial);
γ-free bounds can hold only for t ≳ γ^{1/2} (Cor A3 with the corrected hypothesis); radial Q1 lower bound τ_C ≳ L²/γ in a nonempty regime.

## Second pass (constructor B, finished 2026-12-09 01:23 PT; `constructor_B.md` v3, md5 e620e3fced4a8cfb425c7d20f7bde1f6, commit 6e1eb629)
Target: Problem `prob:kernel` of the final paper (a γ-uniform rim bound for the radial transition density) and its consequences. Claims:
B-R1 (resistance inequality), B-R2 (on-diagonal bound from one ball in the scale metric); **Theorem K** (Problem prob:kernel:
e^{H(0)}q_u(r_1, r_1) ≤ 16 + 4√2 u^{−1/2} for all u, γ > 0, and e^{H(0)}q_u(x, x) ≤ 8x^{−2} + 4x^{−1}u^{−1/2} for x ≤ r_1); Theorem K′ (boundary
layer); Lemma V; Lemma H (Girsanov bound for the hitting density of the rim); Lemma E; Lemma W; Proposition A
(E_{r_0}[(t − τ_{r_1})^{−1/2}; τ_{r_1} < t] ≤ 25γ^{1/4}); **Theorem P** (radial data, t ≥ 1: sup_{|x|≤r_1} P_t ρ_0 ≤ 320 + 34γ^{1/4}; unconditional
320 + 2.6γ^{1/2}); Theorem P′ (boundary layer of width ≍ γ^{−1/2}); **Corollary LB** (exact order γ^{1/4} on the plateau); Corollary D (delay
coefficient ½ log γ, granting Remark rem:route). Conditional/numerical: Lemma F, (F2) for x > 2(μ+1), local estimates (L)(ii), (iii), and the full
bound sup_{t≥1}‖P_t‖^rad ≲ γ^{1/4}.
- Hostile audit B (bc-305bc066…, `audit_hostile_B.md`, md5 ff3deb000618d17bc4830122f672d412), finished 01:54 PT: no fatal or serious error. Theorem K
  VALID, uniform in γ > 0 (a standard one-ball resistance estimate, new only for this problem); Lemmas E, W VALID; Lemma H VALID WITH FIXES (0.305 →
  0.307); Proposition A VALID WITH FIXES (0.62 → 0.606, 0.91 → 0.931; total 22.2γ^{1/4} < 25γ^{1/4}); Theorems P, P′ and Corollary LB VALID; Corollary
  D VALID WITH FIXES (relies on rem:route as labelled; "nonnegative data"); conditional items not used in any proof (four places understate what
  Lemma F still needs). Independent numerics confirm every inequality with wide margins.
- Blind reconstruction B, level 3 (bc-fe987440…, `blind_reconstruction_B.md`, md5 aeae89b669cca3425cb480838eec303a), finished 03:21 PT, from
  `blind_statements_B.md`: R1 (Theorem K) proved as stated for all γ > 0 (numerically the true kernel is about a quarter of the bound); R2
  (Theorem P) proved with better constants (plateau ≤ max{320, 5.1 + 7.0γ^{1/4}}, hitting-time bound 5.2γ^{1/4}; the unconditional 320 + 2.6γ^{1/2}
  holds); R3 (Corollary LB) proved in a stronger form (from γ ≥ 10⁸ with constant 4.9·10⁻³). None false.

## Coordinator's verdict, second pass (03:23 PT)
**VERIFIED (hostile audit + blind reconstruction):** **Theorem K** — Problem prob:kernel has a positive answer: e^{H(0)}q_u(r_1, r_1) ≤ 16 + 4√2u^{−1/2}
for all u > 0, uniformly in γ > 0 (and the bound for x ≤ r_1); **Theorem P** — for radial probability densities and t ≥ 1, the plateau supremum is
at most 320 + 34γ^{1/4} (unconditionally 320 + 2.6γ^{1/2}); **Corollary LB** — for suitable radial data the plateau supremum is ≳ γ^{1/4}T^{−1/2},
so the plateau rate is exactly γ^{1/4}. Hostile only (valid): Theorem P′ (boundary layer), Lemmas H, E, W, Proposition A (with constant fixes),
Corollary D (delay coefficient ½ log γ, granting the paper's Remark rem:route; nonnegative data). The blind's better constants are blind-only.
NEW AS FAR AS WE CAN TELL (the resistance estimate is standard; its use here is new). **N178 stays PARTIAL (stronger):** the full bound
sup_{t≥1}‖P_t‖^rad ≲ γ^{1/4} deeper in the annulus (Lemma F, local estimates), non-radial data and Problem prob:delay remain open. Paper: version 2
of `paper/chemotaxis-bound/`.

## Third pass (constructor C, finished 2026-12-10 04:17 PT; `constructor_C.md`, 463 lines, md5 d5397bae4bb213d687cf858089aa6801) — UNAUDITED
Claims (all [proved] unless noted): Bessel bounds (F2a) everywhere with the sharp C₂ = (2√(2π))⁻¹ and (F2b) with C₂′ = (2√e)⁻¹ (Poisson–Gamma mixture, Lemma 1.1);
**Conjecture conj:F** (Theorem 2.2, C_F ≤ 0.655; flux identity via Laplace transforms); **conj:L(iii) in a stronger form** (Prop. 3.1: density ≤ ε(γ) ≤ 51.4, absolute);
universal on-diagonal bound D_u(x,x) ≤ 8/x² + 4/(x√u) (Theorem 4.1); **Theorem 5.1: for γ ≥ 100, sup_{t≥1}‖P_t‖^rad_{1→∞} ≤ max{320, 10.7 + 9.7γ^{1/4}} — with
Cor. cor:B the exact order γ^{1/4} (Problem prob:radial)**, using no hostile-only item of the paper; conj:L(ii): the form without the exponential factor for all a;
with the factor for a ∈ [a₂, 1] (C = 98, c = 0.16); as stated it fails for large a [numerical + heuristic]; corrected form proved for a ≥ 2 − r₁, open on (1, 2 − r₁)
(missing lemma (M)).

## Launched (2026-12-10 04:22 PT)
- Hostile audit C (bc-60b933ae…) → `audit_hostile_C.md` (code in `code_hostile_C/`).
- Blind reconstruction C, level 1 (`blind_statements_C.md`: R1 Bessel bounds, R2 conj:F, R3 conj:L(iii), R4 on-diagonal bound, R5 global radial bound, R6 test of
  conj:L(ii); bc-76edd811…) → `blind_reconstruction_C.md` (code in `code_blind_C/`).

## Hostile audit C (bc-60b933ae…, `audit_hostile_C.md`), finished 2026-12-10 04:45 PT — recorded by the coordinator
**VALID WITH FIXES; no fatal, serious or moderate finding; 13 minor fixes.** VALID: (F2a), (F2b), Lemma 2.1, Lemmas 3.2–3.4, Cor. 4.2, Lemmas 4.3–4.5, 6.1, 6.2,
Prop. 6.5, **Theorem 4.1** (every x > 0; H nonincreasing everywhere). VALID WITH FIXES: mixture lemma and Lemma 2.1 (citation nits); Theorem 2.2 (1.527 → 1.5271);
Prop. 3.1 ('superexponentially' wrong: exponential in γ); **Theorem 5.1** (case (β) wording; Remark 5.2(a)'s dependency list incomplete; the claim that it uses no
single-pass result still holds); Theorem 6.3 (six under-rounded constants; the constant 98 holds). §6.4 (conj:L(ii) fails as stated): confirmed with an independent
solver recording visits to a′ (a²S(a) levels off near 6·10⁻⁸ out to a = 128); exact scaling proves the failure, so the tag can become [proved]; the '≈ 1.22' ratio
holds only for a ≤ 4 at γ = 100. Constants confirmed (ball arithmetic): C_F = 0.65492; ε(100) = 51.310 (rigorous sup 51.361 on [100, 10⁴]); A = 7.7507γ^{1/2};
66.796/2π = 10.63 ≤ 10.7, 60.814/2π = 9.679 ≤ 9.7, 640π/2π = 320. Scripts reproduce (two γ = 400 rows at the double-precision floor). Novelty: mixture formula KNOWN
(noncentral chi-square); **conj:F's index-uniform bound NEW AFAWCT** (Byczkowski–Małecki–Ryznar's constants depend on the index); **the γ^{1/4} radial bound NEW
AFAWCT** (none of the 17 works citing the source address it). Awaiting blind C before the verdict.

## Blind reconstruction C (bc-76edd811…, `blind_reconstruction_C.md`), finished 2026-12-10 04:59 PT — recorded by the coordinator
**R1, R2, R4, R5 PROVED; R3 PROVED with a larger absolute constant; R6: conj:L(ii) false as stated (proved).** R1 (Bessel bounds) for all μ > 0, same constants.
R4 (on-diagonal) for all γ, x, u, better: 4/x² + 2√2/(x√u). R2 (conj:F) for γ ≥ 100 with C_F ≤ 0.655 (≈ 0.233 with an optimized split, outer sup numerical).
**R5 (global radial bound) for γ ≥ 100, t ≥ 1, without conj:L: ‖P_t‖^rad ≤ max{320, 4.46 + 3.10γ^{1/4}}** (claimed 10.7 + 9.7γ^{1/4}), citing Prop. C, Lemma E,
the mean formula of Lemma arrival and Lemma H(a)'s Girsanov bound extended to every a ≥ r₁. R3 for a ∈ [r₁, 1) only with constant ≤ 570 (566 at γ = 400): the
claimed ≤ 51.4, the decrease in γ and ≤ 0.015 at γ = 400 not reproduced (numerically the true density ≤ 10⁻⁸). R6: item (ii) of conj:L is false as stated (Brownian
scaling: the excess decays only like a⁻², so (ii) fails for any C, c once γ > max{100, 8/c} and a is large); the exponent H(a′) − H(a) fits the numerics (not proved).
**Paper error found:** the remark 'sup √y p₁ ≤ 0.1962' (paper v2, around line 1002) is false — the supremum is ≥ 0.19947. Disclosure: the blind saw the third-pass
claims summary in AUDIT.md (no proof text).

## Coordinator's verdict, third pass (2026-12-10 05:02 PT)
**VERIFIED (hostile audit C: VALID WITH FIXES; blind reconstruction C, level 1: R1, R2, R4, R5 proved, R3 with a larger constant, R6 proved).** The blind's sight
of the claims-only summary does not affect the verdict. Verified by both passes: the Bessel bounds (F2a) (sharp constant, all x, y) and (F2b); Conjecture conj:F
(C_F ≤ 0.655); item (iii) of conj:L in the strong form with an absolute constant (the value 51.4 and its decrease in γ: hostile only, †; the blind proves ≤ 570);
the universal on-diagonal bound; **Theorem 5.1: for γ ≥ 100, sup_{t≥1}‖P_t‖^rad_{1→∞} ≤ max{320, 10.7 + 9.7γ^{1/4}} (blind: 4.46 + 3.10γ^{1/4}) — with Cor. cor:B the
exact order γ^{1/4}, at every radius (Problem prob:radial)**, independent of conj:L(ii) and of every single-pass item of the paper; **conj:L(ii) is false as stated**
(both passes, by exact/Brownian scaling). Owner directive: constants are not pursued further. Paper erratum for version 3: the [numerical] remark 'sup √y p₁ ≤ 0.1962'
is false (≥ 0.19947). Required fixes: hostile C §9 (13 minor). Novelty: the index-uniform conj:F bound and the γ^{1/4} radial bound NEW AS FAR AS WE CAN TELL; the
mixture formula KNOWN. **N178 stays PARTIAL (stronger).** Open: non-radial data; the two-sided form outside the regime; whether log γ is needed. Paper version 3 writer launched.

## Fourth pass (constructor D, finished 2026-12-10 05:56 PT; `constructor_D.md`, 246 lines, md5 191c82714c3d1b388755ccfe7227ad49) — UNAUDITED
Target (coordinator's task): the non-radial exponent β of N(γ,1). **Correction by the constructor: the task's goal γ^{1/4} for all data is false — the first pass's
verified Theorem A1 already gives β ≥ 1/2 for general (point-like) data** (the coordinator's task statement wrongly listed only β ≥ β_rad = 1/4). Claims [proved]:
Lemma 2.1 (skew product; standard); **Theorem D1** (p_t(x,y) ≤ (1/2π)E[ϑ(A_s)D_{t−s}(R_s,|y|)] ≤ κ_γ(12.2 + 1.78|x|/√s), γ ≥ 100, t ≥ s + 1; uses C's Theorem 5.1);
**Corollary D1′** (data in B_ρ: ≤ κ_γ(12.2 + 1.78ρ), the radial order γ^{1/4} in any fixed ball); **Theorem D2 (all data, γ ≥ 100, t ≥ 2: ‖P_t‖_{1→∞} ≤ 10³γ^{3/4})**,
hence 1/2 ≤ β_2 ≤ 3/4 for N(γ,2) (the source: ≤ Cγ). [conditional] N(γ,1) ≲ γ^{3/4} (C's Theorem 5.1 at time 1/2); Q2(b): log γ coefficient 3/(2c) (general data),
1/(2c) (data in a ball) via Remark rem:route — cannot remove log γ for general data; ‖P_t‖ ≲ γ^{1/2}log γ for t ≥ 3 given the missing lemma (M2D) (integrated
short-time bound from a circle). [failed] reversibility + Cauchy–Schwarz alone; D1 at short times. No numerics.
Coordinator (06:00 PT): item 0 checked against the first-pass verdict (lower bound ≳ γ^{1/2}/T at times near T, 1 ≤ T ≤ 10⁻⁴γ^{1/2}). Hostile audit D and blind
reconstruction D (level 1, `blind_statements_D.md`: R1–R5, any absolute constants) launched.

## Hostile audit D (bc-905b056c…, `audit_hostile_D.md`, md5 39af8aaf568284a62bd43d9ae3db0010), finished 2026-12-10 06:21 PT — recorded by the coordinator
**Both exponents proved: γ^{3/4} for all data (t ≥ 2) and γ^{1/4}(1 + ρ) for data in B_ρ.** VALID: Lemma 2.1, Theorem D1, Lemmas 3.1, 4.1, 4.2, the D2′ reduction.
VALID WITH FIXES: item 0, Corollary D1′, Proposition 4.3, **Theorem D2 (so ½ ≤ β₂ ≤ ¾)**, the 'any T > 1' claim, D5. **INVALID: item 6 — the missing lemma (M2D) is
false for every γ (p_v(y,y) ≥ 0.008/v for small v, so the integral diverges for |y| = a); the conditional Theorem D3 is vacuous and needs a reformulation; D1, D1′, D2
do not use it.** Fixes: F1 (Theorem A1 at T = 2 needs γ ≥ 4·10⁸; define β₂ by liminf/limsup); F2 (duality step to the operator norm); F3 (Proposition C applied to
the law of X_ε); F4 (cite lem:rep(f) for non-hitting of 0); F5 (changes for T ∈ (1,2)); F6 (grant rem:route from start time 2; drop the (M2D) clause); F7 (not minor:
retag (M2D) and D3 as failed/false). All 26 constants pass; every cited result used within its hypotheses; numerics confirm the skew product; D1's intermediate bound
grows like γ^{0.75–0.81}, the true density like γ^{0.4–0.6}. Novelty: the skew-product technique KNOWN; both bounds NEW AS FAR AS WE CAN TELL.

## Blind reconstruction D (bc-384c6422…, `blind_reconstruction_D.md`, md5 8bb26c06860d34c3f003bb6eb2dc80b8), finished 2026-12-10 06:31 PT — recorded by the coordinator
Level 1 (`blind_statements_D.md`): **R1–R5 all PROVED (VALID); none false.** R1 for t > 0 (at t = s = 0 it fails for a point mass: cosmetic); R2 with C₁ = 1 + 2√(3π) ≈ 7.14,
C₂ = √π (not improvable); R3 with C ≤ 723; **R4 with C ≤ 790** (starts with |x| ≤ 4γ^{1/2} via R2; farther starts even get O(γ^{1/4}) via first passage, large deviations
and Proposition C of constructor A); R5 (Theorem A1 at T = 2 gives N(γ,2) ≥ 1.2·10⁻⁴γ^{1/2} for γ ≥ 4·10⁸). R4 uses Lemma 4.5 of constructor C only up to an absolute
constant (the one-pass ε ≤ 51.4 is irrelevant); Lemma 4.4 (not on the allowed list) replaced by its own lemma. Disclosure: the blind read the fourth-pass claims
summary in this file past the allowed point; nothing depends on it (the summary contains only the claims, which were already its statements). Numerics: at t = 2
the maximal density ≈ 0.055γ^{1/2}.

## Coordinator's verdict, fourth pass (2026-12-10 06:33 PT)
**VERIFIED (hostile audit D: main claims VALID / VALID WITH FIXES; blind reconstruction D, level 1: R1–R5 proved).** The blind's sight of the claims-only summary does
not affect the verdict. Verified by two passes: Lemma 2.1 (skew product, t > 0); Theorem D1 (angular–radial domination); **Corollary D1′: non-radial data supported in a
ball B_ρ obey ‖P_tρ₀‖_∞ ≤ Cγ^{1/4}(1 + ρ)‖ρ₀‖₁ for t ≥ 2 (the radial order)**; **Theorem D2: ‖P_t‖_{1→∞} ≤ Cγ^{3/4} for all data, γ ≥ 100, t ≥ 2 (the source: Cγ)**; hence,
with the first pass's Theorem A1 (at T = 2 for γ ≥ 4·10⁸), **½ ≤ β₂ ≤ ¾** for the exponent of N(γ, 2) (lim inf/lim sup). **FAILED: the proposed missing lemma (M2D) is
false as stated (p_v(y,y) ≥ 0.008/v for small v, so the integral diverges); the conditional γ^{1/2} log γ bound (D3) is vacuous** — a reformulation is needed.
Required fixes: hostile F1–F7 (F7: retag (M2D) and D3). Novelty: the skew-product technique KNOWN; Corollary D1′ and Theorem D2 NEW AS FAR AS WE CAN TELL.
**N178 stays PARTIAL (stronger).** Open: the exact non-radial exponent in [½, ¾] (the numerics suggest ½ up to a logarithm); Q2(b) (the delay); the two-sided form
outside the regime. Paper version 4 writer launched.

## Fifth pass (constructor E, finished 2026-12-10 07:15 PT; `constructor_E.md`, 335 lines, md5 3e4201391b61cb0091b516ccca134f36) — UNAUDITED
Target: the exact non-radial exponent. Claims [proved, from passes 1–4 plus three new lemmas]: **Theorem E: ‖P_t‖_{1→∞} ≤ Cγ^{1/2}log γ for all γ ≥ 100, t ≥ 2**
(C absolute, e.g. 4.3·10³); **Corollary E1: with Theorem A1, lim log N(γ,2)/log γ = ½ (β₂ = ½)**; Lemma E2 (upcrossing ≤ C(1+V)γ²e^{−3γ/32}); Lemma E3 (radial
kernel next to a level); **Lemma E4 (the correct replacement of the false (M2D): the angular-weighted integrated kernel from a circle is O(1 + log⁺(V/α)))**;
Proposition E5 (two-clock decomposition at the hitting time of a circle just outside the target). [conditional on rem:route] the log γ coefficient of the delay is
exactly 1/c on that route. [numerical] max sup p₂/γ^{1/2} = 0.057, 0.054, 0.052 (γ = 100, 400, 1600). Open: whether the log γ is needed; T ∈ (1,2).
Hostile audit E and blind reconstruction E (level 1, `blind_statements_E.md`: R1–R4) launched (07:19 PT).

## Hostile audit E (bc-3705946f…, `audit_hostile_E.md`, md5 e9a81827adfa30ccdb168171c9fba736), finished 2026-12-10 07:35 PT — recorded by the coordinator
**No fatal or serious error. Theorem E VALID WITH FIXES (all minor); Corollary E1 (non-radial exponent exactly ½) VALID.** VALID: the reduction (2.1)–(2.3), the shells,
Lemma E2, Lemma E3, Proposition E5 (the angle is integrated out at the final time, so the strong Markov step involves only the radial path), Corollary E1, Q2(b) as a
conditional statement. Lemma E4 VALID WITH FIXES: removes the diagonal singularity uniformly in γ for every h in the shell; exact Green's-function sums within 4% of
the bound; on the circle they grow like ½log(1/α) (the (M2D) divergence made finite). Coverage: no start or target region uncovered; the worst bound outside E5 is
O(γ^{1/2}). Fixes: F1 (E4: the first-passage identity holds for a.e. target at each time; argue at the level of h); F2 (planar density Φ/2π, not 2πΦ, in a remark);
F3 (wording, §8); F4 (note that C's Lemma 4.5 is one-pass in the paper's ledger — re-derived independently in this audit); F5 (the γ = 1600 peak is 0.055γ^{1/2} at
|x| ≈ 39.3, not 0.052; independent solver: 0.057, 0.054, 0.055); F6, F7 optional. Novelty: NEW AS FAR AS WE CAN TELL (none of the 17 works citing KNRY). Most dangerous
step: the O(γ^{1/2}) density of the hitting time on [½, ∞) from C's Lemma 4.5 — the only source of γ^{1/2}.

## Blind reconstruction E (bc-c727e4f2…, `blind_reconstruction_E.md`, md5 868132bdca836d677789e215b579c4b6), finished 2026-12-10 07:37 PT — recorded by the coordinator
Level 1 (`blind_statements_E.md`): **R1–R4 all PROVED; none false; no extra hypothesis.** **R1: ‖P_t‖_{1→∞} ≤ (269 + 45.1·C_A)γ^{1/2}log γ for γ ≥ 100, t ≥ 2** (C_A the
arrival-density constant of C's Lemma 4.5; cut at the first hit of a circle just outside the target; the angle has spread ≥ 1/(8|x|²) before the hit; R3 integrated
against the arrival density O(γ^{1/2}); the log γ only from this step); R4 stronger (e^{−γ/8} instead of e^{−3γ/32}, via the first pass's drawup lemma; numerically
2^{−γ/4}); R3 for γ ≥ 100 at every level a ≥ r₁ (shell [a − 4/γ, a)) and at a₁ = r₁ + γ^{−1/2} (shell [r₁/2, a₁)), C = 727, ε(γ,V) = 0.028(1+V)γ²e^{−γ/8} — so the targets
r₁/2 ≤ |y| < 1 are covered; R2 (limit ½, Theorem A1 at T = 2 for γ ≥ 4·10⁸). Numerics: R3 ratio ≤ 0.22; R4 far below the bound.

## Coordinator's verdict, fifth pass (2026-12-10 07:40 PT)
**VERIFIED (hostile audit E: Theorem E VALID WITH FIXES, Corollary E1 VALID; blind reconstruction E, level 1: R1–R4 proved).** Verified by two passes: Lemma E2
(upcrossing; the blind's stronger e^{−γ/8}), Lemma E3, **Lemma E4 (the correct replacement of the false (M2D): the angular-weighted integrated kernel from a circle is
O(1 + log⁺(V/α)))**, Proposition E5, **Theorem E: ‖P_t‖_{1→∞} ≤ Cγ^{1/2}log γ for all γ ≥ 100 and t ≥ 2**, **Corollary E1: lim log N(γ,2)/log γ = ½ — the non-radial
exponent is exactly ½ (the first-pass lower bound is of order γ^{1/2})**. Dependence to disclose: Theorem E uses the arrival-density bound of C's Lemma 4.5 (paper
Lemma 8.16) at levels a ∈ [a₁, 1) for targets r₁/2 ≤ |y| < 1; that weak form A(γ) ≤ Cγ^{1/2} was checked by the third-pass audit and re-derived independently by this
pass's hostile audit (F4) — two independent audits, no blind reconstruction of that lemma itself. Required fixes: hostile F1–F5 (F5: the γ = 1600 peak is 0.055γ^{1/2}).
Novelty: Theorem E and Corollary E1 NEW AS FAR AS WE CAN TELL. **N178 stays PARTIAL (substantially stronger).** Open: whether the factor log γ is needed (a lower bound
cγ^{1/2}log γ); N(γ,1) and times T ∈ (1,2); Q2(b) (the delay; on the route of Remark rem:route the log γ coefficient is exactly 1/c); the two-sided form of τ_C outside
the regime. Paper version 5 writer launched.

## Sixth pass (constructor F, finished 2026-12-10 09:07 PT; `constructor_F.md`, 480 lines, md5 f70c6ea270dc2a0ad26cf681f4a49620) — UNAUDITED
Targets: is log γ needed; times T ∈ (1,2) and N(γ,1). Claims [proved]: **Theorem F1 (the factor log γ is needed): for γ ≥ γ₀ (huge, ~10^26.5 with the constants used)
and 1 ≤ T ≤ γ^{1/2}, some bounded compactly supported density gives ‖P_Tρ₀‖_∞ ≥ cγ^{1/2}T⁻¹log γ (c = 4·10⁻⁶), at every fixed T**; **Theorem F8: ‖P_t‖_{1→∞} ≤ Cγ^{1/2}log γ
for all γ ≥ 100 and t ≥ 1**; **Corollary F9: exact order γ^{1/2}log γ for every t ∈ [1,2]** (β₁ = β₂ = ½); Lemmas F-A, F2 (arrival-window lower bound matching Theorem J),
F3 (E₁τ_{r₁} ≤ 2γ⁻¹log γ), F4 (rim kernel D_v ≥ 0.1v^{−1/2}), F5/F6 (hitting densities on [1/16, ∞), [1/8, ∞)), Proposition F7 (radial γ^{1/4} for t ≥ ¼; answers
rem:Ltimes); lem:tail re-derived; delay on the route of rem:route c⁻¹(log γ + 2 log log γ + log σ⁻¹) + O(1). [numerical] capture-time ratio ≈ 0.45–0.48 of log γ;
√v·D_v ≈ 0.71–0.82. Open: T-decay for T > 2; the constant 1/(16π^{3/2}); Q2(b).
Hostile audit F and blind reconstruction F (level 1, `blind_statements_F.md`: R1–R6) launched (09:10 PT).

## Hostile audit F (bc-bebcb1f2…, `audit_hostile_F.md`, md5 34d35266ad59f6fdd5315b94748fdb0d), finished 2026-12-10 09:32 PT — recorded by the coordinator
**No fatal, serious or moderate error.** **Theorem F1 (log γ needed at every fixed T ∈ [1, γ^{1/2}]) VALID** (the binding condition (G2) puts γ₀ at ~10^26); F0, F-A, F2, F3, F4,
the assembly, the lem:tail re-derivation, F5, F7 VALID; F6 VALID WITH FIXES (wording); **Theorem F8 VALID** (dependency to disclose); **Corollary F9 VALID**; the route
remark VALID WITH FIXES (tag). Fixes: (1) e^{−1/4}(4π)^{−1/2} = 0.219696 (not ≥ 0.2197; c = 4·10⁻⁶ still holds); (2) F6 is the paper's lem:densitya argument with thresholds
1/16 and 1/8, not an independent route; (3) retag the route remark '[proved, granting rem:route]'; (4) rename |S|_m (it is ∫ρdρ). Numerics (independent): F3 to four
digits up to γ = 10⁸; F4 floors with margin ≥ 5.8; F2's window arrival density 0.12–0.14 vs 0.023 used. Dependency: F8 needs the case a < 1 < r₀ of the γ^{1/2}
hitting-density bound — three audits have re-derived it (same argument), no blind reconstruction. Novelty: NEW AS FAR AS WE CAN TELL (the only new work citing KNRY,
flux-limited chemotaxis 2026, treats a bounded-drift model). Most dangerous steps: in F1 the arrival mass per dyadic block (F2's deconvolution error 1/Γ(μ+1) beaten
through (G3), where T ≤ γ^{1/2} is essential); in F8 the a < 1 < r₀ hitting density.

## Blind reconstruction F (bc-dbb011d4…, `blind_reconstruction_F.md`, md5 823e155fd6e4707266290d1eab9bdd4a), finished 2026-12-10 09:36 PT — recorded by the coordinator
Level 1 (`blind_statements_F.md`): **R1–R6 all PROVED; none false; no extra hypothesis.** **R1 (log γ needed) for γ ≥ γ₀ (~10^11 with its constants), every 1 ≤ T ≤ γ^{1/2},
c ≈ 10⁻⁶** (ρ₀ the normalized indicator of a small polar rectangle at radius ≈ (γT/2)^{1/2}; its own arrival-window lower bound, Lemma 4.2, by deconvolution of the
Gamma law of the hitting time of 0; a Chebyshev bound on the angular clock before arrival; R5, R6). **R2 (upper bound from t ≥ 1) for every γ ≥ 100**: the fifth-pass
two-clock proof at final time 1, split at ¼, with R4 and **Lemma 5.3: the density of τ_a on [1/8, ∞) is ≤ 16C_Fγ^{1/2} + C₁₆ for every a ≥ a₁ and r₀ > a, including the
case a < 1 < r₀** (from (AD), the Girsanov and lag bounds (C3.2)–(C3.3), and a re-proof of C Lemma 3.4; C₁₆ < ∞ proved, ≈ 982 numerically). R3 from R1 + R2. R4: radial
D_t ≤ Kγ^{1/4} for t ≥ ¼ (K ≤ 745). R5: rim kernel, γ ≥ 10⁴, c₁ = 1/100, c₂ = 0.036, c₃ = 0.075. R6: E₁τ_{r₁} ≤ 1.25γ⁻¹log γ for γ ≥ 100. Numerics (evidence only): R6
ratio 0.45–0.47 of log γ; √v·D_v ≈ 0.73–0.89 against c₃ = 0.075; window constant ≥ 0.0627 against the proved 0.0195. Disclosure: one early workspace-wide search
returned a single line of AUDIT.md past the fifth-pass verdict (sixth-pass claim names only, no proof text); afterwards only named allowed files were searched.

## Coordinator's verdict, sixth pass (2026-12-10 09:40 PT)
**VERIFIED (hostile audit F: Theorems F1, F8 and Corollary F9 VALID; blind reconstruction F, level 1: R1–R6 proved).** The line seen by the blind contained only claim
names, all of which are stated in `blind_statements_F.md` anyway, and no proof text; the blind's proofs differ in form from the constructor's (its own Lemma 4.2, a
Chebyshev clock bound, Lemma 5.3). Judged immaterial: the blind stands as independent. Verified by two passes: **Theorem F1 (the factor log γ is needed: for γ ≥ γ₀ and
every 1 ≤ T ≤ γ^{1/2} some bounded compactly supported probability density gives ‖P_Tρ₀‖_∞ ≥ cγ^{1/2}T⁻¹log γ)**; **Theorem F8 (‖P_t‖_{1→∞} ≤ Cγ^{1/2}log γ for all γ ≥ 100
and t ≥ 1)**; **Corollary F9 (‖P_t‖_{1→∞} ≍ γ^{1/2}log γ for every t ∈ [1,2]; N(γ,1) ≍ N(γ,2) ≍ γ^{1/2}log γ)**; Proposition F7 (radial Kγ^{1/4} from t ≥ ¼; answers
rem:Ltimes); Lemma F3 (capture time); Lemma F4 (rim kernel); Lemmas F5/F6 (hitting densities on [1/16, ∞) and [1/8, ∞)). **The dependence recorded in the fifth-pass
verdict is closed:** the weak form of C's Lemma 4.5 (paper Lemma 8.16) at levels a ∈ [a₁, 1), including a < 1 < r₀, now has hostile checks (third-pass audit, hostile E
(F4), hostile F) and an independent level-1 blind reconstruction (blind F, Lemma 5.3), so Theorem E and Theorem L no longer carry that caveat. Single-pass (hostile
only): Lemmas F-A and F2 as stated (the blind proved R1 through its own analogues); the delay remark on the route of rem:route (tag '[proved, granting rem:route]').
Required fixes: hostile (1)–(4). Novelty: NEW AS FAR AS WE CAN TELL. **N178 stays PARTIAL (substantially stronger).** Open: the dependence on T for T > 2 (between
cγ^{1/2}T⁻¹log γ, for T ≤ γ^{1/2}, and Cγ^{1/2}log γ); the two-sided form of τ_C outside the regime; whether the additive log γ of Theorem 1.1 is ever needed; Q2(b) (the
delay). Paper version 6 writer launched.

## Seventh pass (constructor G, finished 2026-12-10 10:31 PT; `constructor_G.md`, 438 lines, md5 a75da2795f9c4964ee1962a0efc9f1ff) — UNAUDITED
Target: the main question Q1 (two-sided form of τ_C). Setting (S): radial, χ_{B₁} ≤ η ≤ 1, supp η ⊂ B₂, ρ₁(·,0) = 0 on B_{L/2}, L ≥ 8. Claims [proved]: **Theorem A
(all parameters): τ_C > L²/(16(ω+4)Λ_A), Λ_A = max{1, γ, 8 min{log⁺(εM₀L²), log⁺(2M₀/θ)}}** (the paper's Theorem D(ii) plus an 'arrival constraint': the reacted
mass is ≤ 2M₀e^{−Λ/8}); Lemma B1 (Gamma-law early arrival: P(τ₁ ≤ s) ≥ e^{−|y|²/(4s)}); **Lemma B2 (trapping: from the unit circle the flat-top flow keeps mass
≥ c₃ in B_{1/2} at every time ≥ ½, γ ≥ 1000; replaces the L¹-convergence step that produced the log γ)**; Proposition P (KNRY's pass-through with the needed mass
m* ≍ γ/ε; Harnack with a time gap); **Theorem B: if supp ρ₁(·,0) ⊂ {L/2 ≤ |x| ≤ L}, χγ/ε ≥ c, γ ≥ γ₀ and a = log(M₀/(C₀(c)(γ/ε + θ))) ≥ 0, then
τ_C ≤ min{4L²/γ, L²/(4a)} + 2**; **Corollary C (under (1.6)): τ_C ≤ 4L²/max{γ, log(εM₀)} + 2; two-sided τ_C ≍_K L²/max{γ, log(εM₀)} whenever
min{L², 2/(εθ)} ≤ (εM₀)^K**; **Corollary D: the additive log γ of (1.7) is never needed for such data; τ_C ≍ L²/γ already for L² ≥ γ** (extends the paper's
Corollary E); Proposition T0 (trapping in the gap regime). [conditional on the missing Lemma T (trapped mass reacts at rate ≥ κεθγ^{−C})] Theorem T: in the gap regime
(L² and 1/(εθ) super-polynomial in εM₀) τ_C ≍ L²/max{γ, log min{εM₀L², M₀/θ}}, so the sheet's formula and the source's belief would fail there.
Hostile audit G (bc-ecb9b3a6…) and blind reconstruction G (bc-e6176284…; level 1, `blind_statements_G.md`: R1–R4; isolated packet /tmp/n178_blindG with the
audit record through the sixth pass, NOTE, the paper v5, constructor A, the source TeX, the sheet; no repository access) launched (10:36 PT).

## Correction to the coordinator's sixth-pass verdict (2026-12-10 11:22 PT; found by paper v6 audit 2, fix 2)
The verdict said that the AUDIT.md line seen by blind F 'contained only claim names, all of which are stated in blind_statements_F.md anyway'. That is inaccurate:
besides Corollary F9 the line also named Lemmas F-A and F2 ('arrival-window lower bound matching Theorem J'), which are not among the blind statements. The
arrival-window ingredient is, however, listed in `constructor_E.md` §6 (ingredient (L-a)), which the blind was allowed to read, and the line contained no proof text;
the blind's own proof of it (its Lemma 4.2, a deconvolution of the Gamma law) differs from the constructor's. The judgment 'immaterial' and the verdict stand.

## Hostile audit G (bc-ecb9b3a6…, `audit_hostile_G.md`, md5 8537b7724c7253486bc89e9b56b2c842), finished 2026-12-10 11:18 PT — recorded by the coordinator
**No main statement fails.** Lemma A1 / Theorem A VALID; Lemma B1 VALID; **Lemma B2 (trapping) VALID** (numerically the trapped fraction is ≈ 0.45 at every u ≥ ½);
Proposition P VALID WITH FIXES; **Theorem B VALID**; Corollaries C and D VALID WITH FIXES; Proposition T0 VALID; Theorem T and §5.4 VALID as conditional statements
(correctly tagged). Required fixes (minor): R1 (attribution: KNRY Theorem 7.3 shows that a quarter of ρ₂ reacts by C₁L²/γ, and the remark after it sketches the
half-time without proof; Corollary D's 'the additive log γ is never needed' must cite this); R2 (Proposition P: u = 2πrρ₁ ∈ W^{2,1}_{2,loc}); R3 (one precise
Harnack statement; the time gap is necessary — KNRY's adjacent-interval Lemma 8.2 is false as a local statement); R4 (the enlargement of the paper's Corollary E
needs B ≥ max{B(c), B₁(c)}); R5 (measure the gap regime against max{εM₀, e^γ}); R6 (the §5.1 heuristic factor is L²/a, not L²/a²). Most dangerous steps: Proposition
P's Harnack chain (regularity of u, the time gap, coefficient bounds on (¼, 5/4)); then KNRY Prop. 4.3 for a general η at time T — both hold. Numerics (evidence):
in a coupled simulation τ_C·log(εM₀)/L² ∈ [0.052, 0.054] in the diffusion-dominated regime; on Theorem A's arrival branch τ_C does not depend on ε. Novelty:
**KNOWN in substance: the removal of the additive log γ (KNRY Theorem 7.3 and the remark after it, a sketch for the half-time); NEW AS FAR AS WE CAN TELL:
Theorem A's arrival branch, the diffusion-dominated upper bound (Theorem B with a = log(M₀/(C₀(γ/ε + θ)))), Corollary C(c) (the two-sided formula in the
polynomial regime), Corollary D's two-sided bound, Proposition T0.** Searches: OpenAlex citing works (17), a second citation index (16), arXiv, web. Awaiting blind G.

## Blind reconstruction G (bc-e6176284…, `blind_reconstruction_G.md`, md5 0dd2ea709afb980624935ac3e1e1b177), finished 2026-12-10 11:37 PT — recorded by the coordinator
Level 1 (`blind_statements_G.md`), from the isolated packet (no repository access; no seventh-pass material seen): **R1–R4 all PROVED; no extra hypothesis.**
R1 (c = 1/2048, all γ, ε > 0): lem:lyap with the reaction term kept gives D(t) ≤ 2M₀e^{−Λ/8} next to the εθt branch. R2 (γ₁ = 16, c₃ = 0.004; any γ > 8 with
c₃ = 0.0054(1 − 2^{2−γ/4})): exact invariance of e^H (uniqueness in lem:rep(b)), a monotone coupling of radial paths (additive noise), P(|X_t| < 2) ≥ 1 − 2^{2−γ/4} at
every time, then free Brownian motion over a last step ½ — no convergence to equilibrium. R3 (γ₀ = 64, C₁ = 5, C₀(c) = 2000·max{2π, 14C_H(c)}): arrival via the
squared Bessel identification and the Göing-Jaeschke–Yor law with Gamma tails (a fraction ½e^{−a} reaches the unit circle by s ≤ 4L²/max{γ, a}); trapping by R2;
KNRY Prop. 4.3 used at the single time t₃ = s + ½ (only when τ_C > t₃); lem:lyap for the early slab; the radial mass equation and a Harnack chain with a time gap
for the flux through ½ < r < 1; consumption via ρ₂ = θ exp(−ε∫ρ₁). R4 ((a) C = 10, (b) c = 1/2048, (c) c_K = 1/(2048(1+K)); B₁(c) = max{64, 2C₀(c), γ*(c)}). Problems
found in the source (none affects R1–R4): Prop. 4.3 for a general η (closed by its Lemma C); Prop. 4.2's hypothesis is known only up to τ_C (freeze the potential
after T ≤ τ_C); KNRY Lemma 8.2 is false without a time gap (heat-equation counterexample). Numerics (evidence): trapped fraction ≥ 0.17 (γ = 16) to 0.45 (γ = 1024);
in the full nonlinear system τ_C ≈ 0.33L²/γ with no log γ growth for γ = 64…4096; τ_C ∝ L²/a on the huge-mass branch.

## Coordinator's verdict, seventh pass (2026-12-10 11:40 PT)
**VERIFIED (hostile audit G: no main statement fails, fixes R1–R6; blind reconstruction G, level 1, clean access: R1–R4 proved).** Verified by two passes:
**Theorem A** (= R1: τ_C ≥ cL²/Λ_A, Λ_A = max{1, γ, min{log⁺(εM₀L²), log⁺(M₀/θ)}}, all parameters; the arrival-constraint branch is new); **Lemma B2 (trapping)** (= R2);
**Theorem B** (= R3: under (S), supp ρ₁(·,0) ⊂ {L/2 ≤ |x| ≤ L}, χγ/ε ≥ c, γ ≥ γ₀, a = log(M₀/(C₀(c)(γ/ε + θ))) ≥ 0: τ_C ≤ C(min{L²/γ, L²/a} + 1)); **Corollaries C and D**
(= R4: under (1.6) with B ≥ B₁(c), τ_C ≤ C(L²/max{γ, log(εM₀)} + 1) — no additive log γ — and τ_C ≥ cL²/max{γ, log(εM₀) + min{2 log L, log⁺(1/(εθ))}}; hence
**τ_C ≍ L²/max{γ, log(εM₀)} whenever min{L², 1/(εθ)} ≤ (εM₀)^K**, and τ_C ≍ L²/γ already for L² ≥ γ under the alternative of Theorem A). Single pass (hostile only):
Lemma B1 and Proposition P as stated (the blind proved R3 through its own versions), Proposition T0; Theorem T and §5.4 remain conditional on the missing Lemma T.
Required fixes: hostile R1–R6 (R1: credit KNRY Theorem 7.3 and the remark after it for the absence of the additive log γ; R3: Harnack with a time gap; KNRY Lemma 8.2
is false as stated — both checks found this). Novelty: the removal of the additive log γ is KNOWN in substance (KNRY Theorem 7.3: a quarter of ρ₂ reacts by C₁L²/γ;
the half-time is sketched after it without proof) and is proved here; NEW AS FAR AS WE CAN TELL: Theorem A's arrival branch, the diffusion-dominated upper bound,
the two-sided formula in the polynomial regime (Corollary C(c)), Corollary D's two-sided bound, Proposition T0. **N178 stays PARTIAL (substantially stronger):** the
sheet's two-sided formula holds in the polynomial regime; open: the gap regime (L² and 1/(εθ) super-polynomial in max{εM₀, e^γ}; conditionally on Lemma T the
formula fails there), the dependence on T for T > 2 in the L¹→L∞ problem, and the delay of the convergence estimate (N179(b)). Paper version 7 writer launched.

## Eighth pass (constructor H, finished 2026-12-10 13:54 PT; `constructor_H.md`, 671 lines, md5 86fc5155748f8f6eca68c77b840b3939) — UNAUDITED
Target: the missing Lemma T (the gap regime of τ_C). Claims [proved], radial data under (S): **Proposition 3.3 (Lemma T′, window form): for γ ≥ 100, w ≥ γ/4,
t + w ≤ τ_C: D(t+w) − D(t) ≥ (3/(2γ))(1 − e^{−εθw})M(½,t)**; **Proposition 3.6 (Lemma T as posed, unit windows): D(t+1) − D(t) ≥ 0.0396(1 − e^{−εθ})M(½,t)/(γ(1 + log 25γ)),
i.e. (κ, C) = (0.0249, 3/2) if εθ ≤ 1 and (0.0249 min{1,c}, 7/2) under χγ/ε ≥ c** (a loss of order 1/(εθ) is necessary in the posed form); mechanism: Feynman–Kac
for the linear flow in the actual potential, a virial identity (time average of χA(|X|) ≈ 2), a potential identity (Φ̃ nondecreasing in time since ρ₂ decreases),
Cauchy–Schwarz with |∇Φ| = χA/|x| and E|X_u|² ≤ 2.01; Proposition S (static bound ∫ρ₂dπ_Φ ≥ 3.98θ/γ; sharp up to log γ, Example 3.7); **Theorems H, H′ (gap-regime upper
bounds: τ_C ≤ L²/Λ_T + γ/4 + ½, Λ_T = log min{εM₀L², M₀/θ} − log(C₅γ); without (1.6))**; **Theorem H2: under (S), supp ρ₁(0) ⊂ {L/2 ≤ |x| ≤ L}, χγ/ε ≥ c, (1.6) with
B ≥ B₂(c): L²/(1152Q*) < τ_C ≤ 4L²/Q* + 2, Q* = max{γ, log min{εM₀L², M₀/θ}} — the two-sided formula in all regimes (radial)**; **Corollary 4.3: in the gap regime the
formula L²/max{γ, log(εM₀)} fails, and the source's belief fails (an unbounded gain τ_D/τ_C with γ ≪ log(εM₀))**; Corollary R (risky regime: penalty at most a factor γ).
[failed] non-radial data. Open: the 1/log γ loss in unit windows; the regime L² ≲ Q*; non-radial data; the exact power of γ in the risky regime.
Hostile audit H (bc-88abc730…) and blind reconstruction H (bc-bca8b0bf…; level 1, `blind_statements_H.md`: R1–R6; isolated packet /tmp/n178_blindH) launched (13:58 PT).

## Hostile audit H (bc-88abc730…, `audit_hostile_H.md`, md5 5619114dc1a97a38e8b2f1f48923855c), finished 2026-12-10 14:34 PT — recorded by the coordinator
**No numbered result fails.** VALID: Lemma B1 and Proposition T0 (§1.3); Lemmas 2.1, 2.2 (with (S6)), 3.1, 3.2, 3.5, 4.2; **Propositions 3.3, S, 3.6 (Lemma T holds as
posed)**; Remark 3.4; **Theorems H, H′, H2**; Corollaries 4.1, R; Remark 5.1 (correctly [failed]). VALID WITH FIXES: Example 3.7, Corollary 4.3, the ledger. NOT PROVED:
the remark that (T) in the posed form 'must lose a factor 1/(εθ)'. Fixes (minor): F1 (that remark needs a time t ≤ τ_C − 1 with ‖ρ₁(t)‖₁ ≤ 2M(½,t), not shown and
doubtful — reword as conditional, also in the record of constructor H above); F2 (Example 3.7's potential is C^{1,1}, not C²: smooth it or cite Krylov's
Itô formula); F3 (example (a) refutes the sharpness belief; example (b) refutes only the 'exactly when' reading — fix §0 item 5(c)); F4 ((S6) had one earlier check,
not two). Most dangerous steps: Lemma 3.1 at the end of the window (its only use of τ_C); then Lemma 2.2 with (S6) — both hold. Numerics (evidence): along coupled
solutions Proposition 3.3(c) holds with margin ≥ 23 (γ = 100) and ≥ 44 (γ = 400); Monte Carlo confirms Lemma 3.2's identities incl. the sign of ∂_uΦ̃. Novelty:
Propositions 3.3, 3.6, Theorems H, H′, H2, Corollaries 4.3, R NEW AS FAR AS WE CAN TELL (Corollary R's flux-limited analogue and Lemma 4.2 known). Awaiting blind H.

## Blind reconstruction H (bc-bca8b0bf…, `blind_reconstruction_H.md`, md5 75aef4dda579d50e9508d19dc5658d02), finished 2026-12-10 14:48 PT — recorded by the coordinator
Level 1 (`blind_statements_H.md`), from the isolated packet (clean access; no eighth-pass material seen; no † result used): **R1–R6 all PROVED; no extra hypothesis.**
R1 (γ₁ = 200, c = 1); R2 (γ₁ = 10⁴, c = 2, C = 2; in fact D(t+1) − D(t) ≥ 2.07(1 − e^{−εθ})M(½,t)/(γ(1 + log 2γ)), hence Lemma T (T) with C = 4, κ = min{1,c} under
χγ/ε ≥ c, and C = 2, κ = 1 when εθ ≤ 1); R3 (γ₀ = 1000, C = 8/c₃; needs only Λ > 0); R4 (c₀ = 1/1735, C = 8/c₃, B₂(c) = max{B₁(c), 1000, m₀}); R5 (c = 4(1 − 16/γ));
R6 (the family γ = χ = B, θ = 1, ε = e^{−N}, M₀ = B²e^N, L = e^{N/2}). Mechanism (its own): Feynman–Kac by duality with the weak form; a pathwise Itô identity for the
well depth U = Φ(0,·) − Φ (ΔU = χρ₂; ∂_sU ≤ 0 because consumption only makes the well shallower; 0 ≤ U ≤ γ/16 on B_{1/2}), so the exposure is at least the
accumulated squared field minus γ/16; a dynamic Cramér–Rao inequality with the radial balance E∫μ ≈ 2w and the confinement E∫|X|² ≤ wγ/(γ − 16); for unit windows,
waiting for entry into B_{γ^{−1/2}} (small-ball estimate, probability ≥ 1.588/(1 + log 2γ) by time ½) and the second-moment bound ≤ 0.616 after arrival. R5 from three
radial integration-by-parts identities. R3 re-proves the trapped-mass bound from verified results only. Numerics (evidence): PDE ratios 52–96 against the proved 1;
static minimum ≈ 5θ log γ/γ against the proved 4θ/γ.

## Coordinator's verdict, eighth pass (2026-12-10 14:52 PT)
**VERIFIED (hostile audit H: no numbered result fails, fixes F1–F4; blind reconstruction H, level 1, clean access: R1–R6 proved).** Verified by two passes:
**Proposition 3.3** (trapped reaction, windows w ≥ γ/4) = R1; **Proposition 3.6** (Lemma T as posed, unit windows, a loss 1/log γ) = R2; **Theorem H** (gap-regime upper
bound τ_C ≤ L²/Λ + γ/4 + O(1), Λ = log min{εM₀L², M₀/θ} − log(Cγ)) = R3; **Theorem H2 (under (S), supp ρ₁(·,0) ⊂ {L/2 ≤ |x| ≤ L}, χγ/ε ≥ c and (1.6) with B ≥ B₂(c):
τ_C ≍ L²/Q*, Q* = max{γ, log min{εM₀L², M₀/θ}}, up to the additive constant)** = R4; **Proposition S** (static bound) = R5; **Corollary 4.3(a) (the formula
L²/max{γ, log(εM₀)} of the problem fails in the gap regime: τ_C·max{γ, log(εM₀)}/L² → 0 along an explicit family satisfying all hypotheses)** = R6. Single pass
(hostile only): Theorem H′, Corollary 4.3(b),(c) (with F3: (b) refutes only the 'exactly when' reading), Corollary R, Example 3.7 (with F2), Lemma 4.2 (known);
NOT PROVED: the remark that (T) in the posed form must lose a factor 1/(εθ) (F1: conditional only). Novelty: Propositions 3.3, 3.6, Theorems H, H′, H2, Corollaries
4.3, R NEW AS FAR AS WE CAN TELL. **N178 → ANSWERED for radial data (progress full; result disproved):** the formula τ_C ≈ L²/max{γ, log(εM₀)} of the problem holds
whenever min{L², 1/(εθ)} is at most a power of εM₀ (seventh pass) and fails in the gap regime; the exact two-sided order is τ_C ≍ L²/max{γ, log min{εM₀L², M₀/θ}}
(and the additive log γ of (1.7) is never needed). Open beyond the question: non-radial data; the 1/log γ loss in unit windows; the T-dependence for T > 2 of the
L¹→L∞ problem; the delay of the convergence estimate (N179(b)). Paper version 8 writer launched.

Note (2026-12-11 00:40 UTC; found by paper v8 audit 1, O3): `audit_hostile_H.md` line 305 describes the audit's initial datum as a Gaussian ring of width 0.3 at
|x| = L − 1 also for L = 16; in its scheme (computational disk {|x| ≤ 12} with a no-flux boundary) the datum for L = 16 sits at the outer boundary. The quoted minima come
from the L = 8 runs and are unaffected; the paper (v8, item (i) of §11) states this.

31 December 2026, 06:18 PT (commit c3e6be721): the delay of the convergence estimate, N179(b), which the entries above call open (Problem 12.5 of the paper), is settled. Theorem 6.2 of the source holds with t₁ = C(1 + log σ⁻¹), without log γ. Statement, proof and checks: `targets/chemotaxis-delay/` (AUDIT.md there); the complete proof is also the appendix of the sheet N179. The paper `paper/chemotaxis-bound` was not changed.
