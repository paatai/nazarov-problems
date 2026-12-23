Curated by Paata Ivanisvili

# AUDIT — target `barker-larman-planar-2` (N116; 22 December 2026, PT)

**Problem.** N116, the planar Barker–Larman problem: Problem 5 of Alfonseca–Nazarov–Ryabogin–Yaskin (2023), Conjecture 2 of Barker–Larman (2001) for n = 2. Must two planar convex bodies with the unit disc in their interiors and with equal chords on all tangent lines of the unit circle coincide?
**Result.** No. **VERIFIED**; the conjecture is disproved (the question as worded in the source, "Do there exist two convex bodies … but K₁ ≠ K₂?", has the answer yes).

## 1. Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | b2d8467c4b6ea5c035b554d7821a1a6d as audited; d06f55468d7db5fadfce663ead44c371 with the appended errata | Theorem 1 (near √2B), Theorem 2 (reduction to a twist map), Proposition 3; proof with two separatrices |
| `constructor_A2.md` | 6ad562e085db7346d10df98df710efd4 | one correction of a numerical remark |
| `audit_hostile_A.md` | e2f15fae1940574cd018ca87bf6635da | audit A; Section 8: extension to other discs |
| `audit_hostile_B.md` | dc261348c9f72de3d389504b1fbea4a3 | audit B |
| `blind_statements_A.md` | d67267dc0344aff9d1add6a06f92a0b0 | level 1 (statement only); the level-2 file was not opened |
| `blind_reconstruction_A.md` | 84edc51f8a341d6e0baedb831c5fcba5 | own complete proof of Theorem 1 |
| `code_A/`, `code_audit_A/`, `code_audit_B/`, `code_blind_A/`, `code_recorder/` | – | numerical evidence only; no proof uses a computation |

## 2. Checks of the case N = 4 (disc of radius √2)

| Check | Time (PT) | Verdict |
|---|---|---|
| Hostile audit A | 21 December 22:50 – 22 December 01:05 | every claim VALID; five fixes (one misprint, wording) |
| Hostile audit B | 21 December 22:47 – 22 December 00:57 | every claim VALID, "No mathematical fix is required"; two editorial corrections |
| Blind reconstruction, level 1 | on file 22 December 01:12; clarifications and a literature section until 02:01 | Theorem 1 and its consequence VALID, own complete proof, different method; no correction |
| Reading of the blind proof by the recorder (= author of audit A) | 22 December 01:15–01:35 | no gap; details in Section 4 |

Both audits contain own numerical tests (one function f with corrections on both sides of the fixed point; the chords of the final body measured by geometry; the splitting of the true separatrix after several stages).

**Fixes.** All fixes of both audits are listed in the section "Errata after the audit" at the end of `constructor_A.md`. They concern a misprint, wording, credits and the list of open questions. No step of the proof changes. The sheet uses the corrected wording.

## 3. Other discs

**General theorem.** Let N ≥ 4 be even, 1 ≤ p < N/2 coprime to N. For every k ≥ 2 and ε > 0 there is a convex body K with C^∞ boundary of positive curvature, invariant under the rotation by 4π/N, B ⊂ int K, ‖ρ_K − sec(πp/N)‖_{C^k} < ε, such that K and its rotation by 2π/N are different and have equal chords on every tangent line of the unit circle.
**Corollary.** For every r ≥ 1, every C^k neighbourhood of rB contains two different centrally symmetric such bodies (N = 2^m). For r = 1 this answers the last sentence of the source ("even in a small neighborhood of the unit ball").

This is not in `constructor_A.md`. It was found twice, independently: in `audit_hostile_A.md`, Section 8 (the proof of the report uses the kinetic function only through K(0) = 0, K'(0) = 1, K''(0) ≠ 0, K₋(t) = −K₊(−t)), and in the paper `paper/barker-larman-counterexample`, whose Sections 2–10 are written for general N and p (Remark 11.1 of draft 2, main.tex md5 cb33d1031f1ee5b1569c01d0ace60dc4, the version read by both paper auditors; Theorem 1 and Corollary 1 of the final version of 22 December, 01:39 PT, md5 c9571e2afa4d85a2b49484b9a7139d30). Checks:

| Check | Verdict on the general case |
|---|---|
| `paper/barker-larman-counterexample/AUDIT_paper_1.md` (22 December, from 00:30) | ACCEPT WITH FIXES (5 minor); all proofs complete and correct for general N, p; Remark 11.1 can be promoted to the main theorem |
| `paper/barker-larman-counterexample/AUDIT_paper_2.md` (22 December, from 00:30) | ACCEPT WITH FIXES (4 minor); the same conclusion |
| `audit_hostile_A.md`, Section 8 | own proof; numerical tests for the discs sec(π/6), sec(π/8), sec(3π/8), sec(π/10), sec(3π/10), sec(π/12), sec(5π/16), sec(21π/64), sec(π/40), sec(9π/20) |

There was no blind reconstruction of the general case. The two paper audits are complete readings of a complete proof by two readers who did not know each other's reports; together with the independent derivation in audit A the general theorem counts as verified.

*Remark of the recorder (one reading, not on the sheet).* The blind proof works for the other discs too. Replace e(x) = tan(π/4 + x/2) by e(x) = 2cos²β·tan(β + x/2), β = πp/N, and the shifts π, π/2 by 4π/N, 2π/N. Section 2 of the blind report uses only that 2β is an odd multiple of 2π/N. Sections 4–8 use only that e is smooth near 0 with e'(0) = 1 and e''(0) = tan β > 0; then B(a) = a + ⅔tan β·a² + O(a³) and κ ≈ ⅔tan β·a, and the constants depend on β. The length X of the landing interval must be chosen smaller than π/N. Tested numerically for (N, p) = (6, 1) and (8, 3), see Section 4.

## 4. Notes of the recorder on the blind proof

Read completely in the version of 01:15 PT (md5 991a04664b2874780aba1113a21ae6e1), then all changes up to the version in Section 1; these are clarifications (reference points of the states, hypotheses of the flux identity, order of the choices, notation) and a literature section written after the proof, no step is different. Recomputed:

1. *Reduction (Sections 1–3).* e*(x) = −e(−x), e' = 1/(1 − sin x); (1.1); the end points x(θ), x(θ₋) of the chord with θ₋ = σ^{−1}(θ − π/2); (2.2), (2.1); Lemma 3: σ = g on J, σ = h^{−1}(· − π/2) + π/2 on J + π/2, so the kick function has period π/2; the symmetric continuation of the landing (both formulas give a translation for |s| ≤ c).
2. *Flux identity (Lemma 5).* ∫w ds = Θ(M−1) − Θ(−1) by summation by parts, and Θ = ∫₀¹Q*(d)dY in a free interval, since xe*(x) − E*(x) = Q*(x). The same for the upper family gives Q(a₊) − Q(a₋). So the mean value of the defect is conserved exactly; there is no zero mode.
3. *Halving (Lemma 6).* Adiabatic invariant δ² − Δ(ζ)²; derivatives of the iterates bounded over O(1/ϵ) steps of size ϵ; the label enters only through pϵ, so a 1-periodic function of the label has derivatives O(ϵ^i) for every i and is constant up to O(ϵ^l) (periodic functions: sup|f'| ≤ sup|f''| ≤ …); the constant is fixed by Lemma 5. Orbits do not interact, so general states follow by substitution.
4. *Correction (Lemma 7).* w = N − N∘g^{−1}; g^{−1} is v ↦ v − 1 + κ to first order, κ = 1 − a/b ≈ ⅔a; sum over the orbit ν(y) − ν(y+κ); b·ν̂(j)(1 − e^{2πijκ}) = −η(j/n_a)𝔢̂(j); the small divisors are at least 4|j|κ because |jκ| ≤ ½. All other terms are quadratic: a^{−8}‖𝔢‖₀‖𝔢‖_m.
5. *Convergence (Lemma 8).* The factor Λ in (7.5) does not depend on m, since the smoothing operators are convolutions with kernels of bounded L¹ norm and compositions with id + small change the top norm by a factor 1 + O(ϵ). Then (7.6) with large m gives decay faster than every power of a_r. The induction for (7.2) closes with q = 2k + 10, m₀ = k + q + 2 + ⌈log₂ 2Λ⌉.
6. *Landing (Section 8).* a_rW_r^{−i} → 0 for every i, so g − id and h − id are flat at X; (8.1): a_r^{−2k−3}a_r^{2k+10} ≤ a_r.

*Own numerical test of this proof* (`code_recorder/landing_check.py`, independent of `code_blind_A/`). One correction reduces a defect of relative size 1.3·10⁻⁶ to 9·10⁻¹¹ (quadratic remainder); with the opposite sign in ν̂(j) the defect doubles. Nine stages with a₀ = 0.01: with the corrections max|𝔢_r|/a_r² goes from 3·10⁻⁶ (stages 2, 3) down to rounding level 10⁻¹⁰; without them it grows by the factor 4 per stage until the orbits are no longer ordered (stage 7). The mean value of the defect is zero up to rounding. The same for (N, p) = (6, 1) and (8, 3).

The proof uses only calculus. It gives a little more than Theorem 1: ∂K coincides with the circle of radius √2 outside four short arcs. It does not use hyperbolic fixed points, exponentially small splitting or Gevrey norms.

## 5. Known and new

- *Known:* the chord map, its area preservation, the necessary condition (equal and even numbers of vertices), and the remark that the conjecture concerns two invariant circles of one map (Barker–Larman 2001, method attributed to C. A. Rogers). Exponentially small splitting (Fontich–Simó 1990); near-invariant functions of maps close to the identity (Benettin–Giorgilli 1994); Gevrey norms with a composition rule (Marco–Sauzin 2003); two broken separatrices restored by one function when a free strip is available (Berger–Turaev 2019, Section 5).
- *New as far as we can tell:* the planar counterexample, near √2B and near every disc. Searches of 21 and 22 December 2026 by both audits, the paper audits and the blind report's author (arXiv, OpenAlex, Crossref, Zenodo, web). In dimensions 3 and 4 there are unrefereed counterexamples of 2026 in which one body is a ball (S. Chen; J. Haddad, arXiv:2612.32525); this is impossible in the plane.
- *Consistency:* N = 4 (even); ∂K and ∂Rot K meet in exactly four points in the construction with separatrices, and in four arcs in the construction of the blind proof; the older rigidity results of `targets/barker-larman-planar` are not contradicted (near odd discs the number of boundary intersections of the new pairs tends to infinity).

## 6. Open

Pairs with real-analytic boundaries; a description of all pairs; an exact pair near the certified bodies of `targets/barker-larman-planar` (radial distance at least 0.1599).

*Addition, 22 December 2026, 03:01 PT.* The first point is settled: there are pairs with real-analytic boundaries, for the same N, p and near every disc of radius r ≥ 1 (`targets/barker-larman-analytic/AUDIT.md`, VERIFIED).

## 7. Record

Sheet N116: "disproved" (progress full), recorded 22 December 2026, 01:32 PT. The verbatim question of the source is a question of existence, and its answer is yes; the label refers to the problem as restated on the sheet (must K₁ = K₂?) and to Conjecture 2 of Barker and Larman. Literature status: STILL OPEN (no answer for the plane in the literature). Paper: `paper/barker-larman-counterexample` (proof with two separatrices, all discs), final since 22 December, 01:39 PT (both paper audits: ACCEPT WITH FIXES, all fixes applied). The earlier paper `paper/barker-larman-planar` has new status sentences (version 1.2).

*Credit, added on 22 December 2026, 17:15 PT:* Conjecture 2 of Barker and Larman was shown to be false before our theorem for inner bodies other than a ball, in every dimension n ≥ 2, also in the plane: A. Vázquez Velasco, `barker-larman-ellipsoid-general-inner.md`, commit fa1c02611, 17 December 2026, 12:11 PT (a ball and an ellipsoid); for finitely many nested inner bodies `yaskin-zhang-many-nested-tangent-section-counterexamples.md`, commit 0bd248d11, 18 December, 15:56 PT. Both texts say that the disc is not settled. They are not refereed; checked by us is only the planar example of the first one (short computation). So "new" refers here to a disc as inner body, the question of the source.
