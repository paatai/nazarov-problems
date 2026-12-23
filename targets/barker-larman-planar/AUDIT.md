# AUDIT — barker-larman-planar (P137-Q5 / N116)

Question (Alfonseca–Nazarov–Ryabogin–Yaskin, Problem 5; Barker–Larman): if convex bodies K₁, K₂ contain the closed unit disc B in their interiors and
every line tangent to the unit circle cuts chords of equal length from K₁ and K₂, must K₁ = K₂? STILL OPEN (even in the plane). Notation of NOTE §2:
𝒦 = {K : B ⊂ int K}, chord lengths ℓ_K, Poncelet map σ_K, rotation number ρ(σ_K); (BL) = uniqueness; (CE_{p/q}) = counterexamples near sec(πp/q)·B.

## Claims under audit (constructor A, finished 2026-12-08 12:54 PT; `constructor_A.md`, md5 36d60ad3911f1fd401ecaacb9572b392, commit f8c0757)
Proposition 1 (coordinates, Poncelet map, chord map); Theorem A (first variation L_σh = h + (h∘σ)σ′; kernel trivial for irrational or odd-denominator
rotation number; for even N nontrivial iff σ^N = id on an open arc; the disc case); Proposition 2 (two bodies with equal chords: Z ≠ ∅, invariance,
sign alternation, equal rotation numbers — reproving Barker–Larman's Lemma 2); Theorem C ((a) rotation number near discs; (b) at least π/(qη)
intersection components near discs with q odd; (c) uniqueness in finite-dimensional classes near discs with q odd; (d) at most 3 intersection
components ⇒ K₁ = K₂); Propositions 3–4 (exact identities near a disc; the reduction ℓ_K = ℓ_{R_{π/2}K} ⇔ P(v+w) = P(v−w)); Propositions 5–6 (formal
solutions to all orders; the obstruction for fixed w); numerics (§7: convex pairs K ≠ R_{π/2}K near √2·B with chord defect ≤ 2·10⁻¹³). Missing: Lemma
L* (an exact solution), being attacked in phase 2 (`constructor_A_phase2.md`).

## Launched (2026-12-08 12:58 PT)
- Constructor A phase 2 on Lemma L* (computer-assisted Newton–Kantorovich or analytic Newton scheme): bc-ca9da313… → `constructor_A_phase2.md`.
- Hostile audit of the frozen file, with an independent high-precision check of the near-counterexample: bc-a00223de… → `audit_hostile.md`.
- Blind reconstruction, level 1 (H1 = Theorem A, H2 = Proposition 2, H3 = Theorem C(b), (d)): bc-8303ae02… → `blind_reconstruction.md`.

## Blind reconstruction, level 1 (bc-8303ae02…, `blind_reconstruction.md`, md5 27d3e335…), finished 2026-12-08 13:14 PT — recorded by the coordinator
All three statements **VALID** with independent proofs: H1 (implicit differentiation of σ_t^{−1} = id − 2 arctan r_t; L_σh = 0 means μ = h dθ satisfies
μ∘σ = −μ; unique ergodicity of σ² for irrational ρ; for ρ = p/N, |μ| lives on Fix σ^N where μ = (−1)^N μ; a twisted bump for even N); H2 (sgn(r₁ − r₂)(σ_iθ)
= sgn(r̃₁ − r̃₂)(θ) for any two bodies, so equal chords give sign alternation); H3 (Z ≅ ∂K₁ ∩ ∂K₂; σ₁ rotates the m gaps of Z, sign alternation forces an
even orbit length n with ρ = c′/n, ρ ∈ (0, ½) excludes n = 2, so m ≥ 4; near sec β·B, 1/(nq) ≤ |ρ − p/q| ≤ η/π). Bonus: an area identity reproves
Barker–Larman's Lemma 2.

## Hostile audit (bc-a00223de…, `audit_hostile.md`, md5 9962d4a7…), finished 2026-12-08 13:35 PT — recorded by the coordinator
No fatal error. VALID: Proposition 1, Theorem A, Proposition 2, Theorem C, Propositions 3, 4 and 6. VALID WITH FIXES: Proposition 5 (state that g is
R-odd; quantify "small" in 5(d)). Numerics: the near-counterexample is confirmed at 40 digits; every row of the §7 table reproduces, with convexity and
B ⊂ int K certified; the auditor's own solver finds pairs (K, R_{π/2}K) differing by 0.78 with defect 3.6·10⁻¹⁴ and pairs (K, −K) differing by 0.24 with
defect 5·10⁻¹⁵ — in the same symmetry class 10⁸ to 10^{11.5} times below the fixed-w floor. Reporting issues: δ is normalised two ways (δ_r ≈ √2·δ_ρ);
the fixed-w law depends on the family (about 23·e^{−π²/(2δ_r)} in the class the candidates use); two stored runs unreported; minor citation and
attribution fixes. Novelty: Proposition 1 and Theorem C(d) known in substance; the parity part of Proposition 2 is Barker–Larman's Lemma 2; Theorem A(ii)–
(iii), Theorem C(b)–(c), Propositions 3–6 and the planar near-counterexamples NEW AS FAR AS WE CAN TELL. Added: a compactness reformulation — a
counterexample exists iff the minimum of the chord defect over a compact class of bodies is zero. Lemma L* is unproved; the problem remains open.

## Coordinator's verdict (interim, 2026-12-08 13:36 PT)
**VERIFIED (hostile audit + blind reconstruction):** Theorem A (first-variation kernel: trivial for irrational or odd-denominator rotation numbers;
the even case; the disc case), Proposition 2 (equal rotation numbers and sign alternation; parity = Barker–Larman Lemma 2), Theorem C(b) (near a
disc sec β·B with β/π = p/q, q odd, two distinct bodies with equal chords have at least π/(qη) boundary-intersection components) and its consequence
C(c) (uniqueness near such discs in finite-dimensional classes), C(d) (at most 3 components ⇒ K₁ = K₂; known in substance). **Hostile only:**
Propositions 3–6 (the exact reduction near √2·B and the formal solutions). **Numerical (evidence only):** convex pairs K ≠ R_{π/2}K and K ≠ −K with
chord defects down to 10⁻¹⁴–10⁻¹⁵, confirmed independently at 40 digits.
**N116 PARTIAL (modest).** Open: Lemma L* — an exact counterexample (phase 2 running); a positive answer would be a counterexample to (BL), i.e. the
answer to Problem 5 would be negative.

## Phase 2 (constructor A, Lemma L*; finished 2026-12-08 14:54 PT; `constructor_A_phase2.md`, md5 53b93d99176e955640b95812deec20ec)
Outcome: **Lemma L* not proved.** Claims: **Theorem 3** [computer-assisted, rigorous; 512-bit ball arithmetic] — at δ = 0.08 an explicit centrally
symmetric strictly convex body K with 129 cosine coefficients (`code_A/hp_gn_coeffs_…`) satisfies 1.3379B ⊂ K ⊂ 1.498B, radial gap to R_{π/2}K ≥ 0.1599,
and sup_θ|ℓ_K − ℓ_{R_{π/2}K}| ≤ 2.44·10⁻⁹⁰ (interval Newton at 1201 nodes, a contraction lemma giving holomorphy on |Im θ| ≤ 0.2, an interpolation bound
with Lebesgue factor < 9 and aliasing tail ≤ 2.2·10⁻¹⁰³); five further δ (up to 0.35) certified similarly (§1, §1b). **Proposition 11** [proved] —
compactness reduction: an exact counterexample exists iff the infimum of the defect over a compact class C(r_0, R_0, c) is zero. §2 exact structure of
the linearisation; §3 [proved] a standard radii-polynomial / Newton–Kantorovich proof is impossible (composition operators make DF norm-discontinuous;
analyticity width is lost at every step). Remaining gap L*₁: a tame right inverse for the desingularised map G = Q(wg, w)/w² and an explicit Nash–Moser
theorem; the linear tail behaves like a Fourier integral operator, numerically with smallest singular value ≈ 2.5δ in H¹–H². Evidence: geometric decay
of the coefficients up to M = 256.
Launched 14:58 PT: hostile audit of phase 2 (bc-0275b37f…, `audit_hostile_phase2.md`) and an independent re-certification of Theorem 3 with own code,
blind to the constructor's scripts (bc-ad39adac…, `blind_reconstruction_phase2.md`).
- Hostile audit of phase 2 (bc-0275b37f…, `audit_hostile_phase2.md`), finished 15:31 PT: no fatal error. **Theorem 3** (with Theorems 1–2, Lemmas 1–2,
  Corollaries 1–2) **VALID**, certification trustworthy: all six 512-bit runs reproduce the stored logs exactly; an independent 220-digit evaluator built
  on a different chord equation agrees at random θ; perturbed inputs move the bound as expected; the script refuses when the strip hypothesis fails;
  every step from the nodes to all θ holds (cosmetic: `raise` instead of `assert`; certify Σ|c_k| inside the script). **Proposition 11** VALID but routine
  (the "iff" covers only pairs (K, R_{π/2}K) in the stated class). §2: Props 7, 9 VALID; Prop 8 VALID WITH FIXES (a missing hypothesis, notation);
  Prop 10 valid as a conditional result. §3 VALID WITH FIXES: rules out only the fixed-space scheme with a Lipschitz Z₂ bound for the ℓ-form ("whatever A
  is" needs A injective; the "≥ 1" tail claim is heuristic — the ℓ² rows give 2^{−1/2}; the §0 heading overstates). L*₁ description VALID WITH FIXES
  ("Equivalently" → "Alternatively"; Hamilton's Nash–Moser theorem gives no explicit smallness threshold). §0 overstates the numerics for (H_lin).
- Independent re-certification, level 1 (bc-ad39adac…, `blind_reconstruction_phase2.md`, md5 0049f46f…), finished 15:33 PT, blind to the constructor's
  scripts: Taylor models in θ with Lagrange remainders on 1609 subintervals of [0, π/4] plus an exact symmetry reduction, done twice (python-flint arb;
  mpmath iv with own series code), 21 points checked by direct chord computation. The coordinator's brief named the M128 file by mistake (Theorem 3 uses
  the M256 files); the reconstructor certified both bodies at δ = 0.08: **M256 (Theorem 3): VALID** — strict convexity, 1.3379B ⊂ K ⊂ 1.498B, radial
  gap ≥ 0.1599, sup_θ|ℓ_K − ℓ_{R_{π/2}K}| ≤ 2.73·10⁻⁹¹ (9× better than the claimed 2.44·10⁻⁹⁰; true value ≥ 2.717·10⁻⁹¹); **M128 (Theorem 2's body):**
  convexity, inclusions and gap hold, sup ≤ 3.763·10⁻⁵⁸ (Theorem 2 claims ≤ 3.29·10⁻⁵⁷ — consistent), with a node where the defect is ≥ 3.762·10⁻⁵⁸.

## Coordinator's verdict, phase 2 (15:33 PT)
**VERIFIED (hostile audit + independent re-certification):** **Theorems 2 and 3** [computer-assisted, rigorous] — rigorous ε-counterexamples to the
planar Barker–Larman problem near √2·B: explicit centrally symmetric strictly convex bodies K ≠ R_{π/2}K (δ = 0.08: 1.3379B ⊂ K ⊂ 1.498B, radial gap
≥ 0.1599) whose tangent-chord functions agree with those of R_{π/2}K up to 2.44·10⁻⁹⁰ (M256 body; independently ≤ 2.73·10⁻⁹¹) and 3.29·10⁻⁵⁷ (M128
body; independently ≤ 3.763·10⁻⁵⁸); the other five δ values were reproduced exactly by the hostile audit. **Hostile only:** Proposition 11 (routine
compactness reduction, for pairs (K, R_{π/2}K) in the stated class), §2 (Props 7–10, with fixes), §3 (rules out only the fixed-space scheme with a
Lipschitz Z₂ bound for the ℓ-form, with fixes). Lemma L* (an exact counterexample) remains unproved; the remaining step L*₁ needs a tame right inverse
and a Nash–Moser argument. **N116 stays PARTIAL (modest)**, with the numerical near-counterexamples upgraded to rigorous ones.

## Constructor E (exact counterexample attempt; `constructor_E.md`, 10:45 PT)
An exact counterexample is NOT proved. Recorded unaudited: in the doubly symmetric class the phase-2 fold constraint is the hyperplane ρ(π/4) = √2,
and the linearization reduces to one drift equation on the orbit circle with end jets matched at all orders [proved, unaudited]; with the
Ekeland–Séré theorem a uniform tame right inverse L*₁(δ) would give exact counterexamples for all small δ [conditional]; Route 2 with explicit
constants and closing L*₂ by finite computation [failed]; by duality, L² drift inversion is a non-invariance inequality for the twist t ↦ t + a(t),
proved on each high dyadic band at a fixed body with a non-explicit constant, assuming a monotonicity of a(t) observed numerically [proved modulo
an uncertified numerical hypothesis]; high-band constant in [1.01, 1.17] up to orbit frequency 1600 [numerical].

## Coordinator's decision (10:45 PT)
No audit commissioned (reductions and conditional statements only). **N116 stays PARTIAL (modest)** with the verified rigorous ε-counterexamples.
Smallest missing estimate: a quantitative non-invariance (drift-inversion) bound across all frequency scales, uniform in δ.


## Coordinator note on constructor F, continuation run (2026-12-21 00:52 PT)
Constructor F (bc-ced3458f) was stopped at about 00:46 PT by an automated content filter, which was a false positive. Its
partial report `constructor_F.md` (md5 a00e86da…, 161 lines) and `code_F/` are committed as they stood.

**Results (not yet audited, not recorded on the sheet):**
- F1 [proved; a routine variant of the classical rapidly convergent scheme]: the true Newton method, re-inverting at every
  iterate, closes in an analytic scale despite a multiplicative loss of strip width. This corrects the heuristic of phase 2
  §3(b) and of constructor E's E7, which hold only for a fixed approximate inverse.
- F2 [proved, with the certified phase-2 inputs]: holomorphy of the defect map near the certified M256 body, and the
  quadratic estimate (H1) with k = 2.
- F3 [conditional on (H_F)]: an exact counterexample to (BL) near the M256 body follows from (H_F). This is a right inverse
  of DF(ρ) with bounds C₁s^{−k} and a multiplicative width loss γ₁, at every body ρ of the class 𝒢 within 10⁻⁶⁰ of ρ̄
  (C^{15}-close suffices).
- F4 [proved; elementary, possibly known]: two ellipses containing B with the same tangent-chord function on an interval
  coincide.
- [failed]:
  - one Newton step or a fixed inverse;
  - descent and minimisation (interiority cannot be forced);
  - "soft" four-periodic constructions (excluded by the ε³ twist).

**Assessment:** no sheet change. The exact counterexample now hinges on the single linear hypothesis (H_F). Phase 2's L*₁
needed tame estimates and Nash–Moser constants; constructor E needed a tame inverse uniform as δ → 0. A continuation
(constructor G) is launched on (H_F).

## Coordinator note on constructor G (2026-12-21 02:24 PT)
Constructor G (bc-6be64b4e) attacked (H_F): `constructor_G.md` (md5 43646c43…, 709 lines) and `code_G/`. STATUS: PARTIAL.
(H_F) is neither proved nor refuted, and there is no exact counterexample.

**Results (not audited, not recorded on the sheet):**
- G0 [proved]: a gap in F3 as written, and its repair. F3 used the real-line defect 2.44e−90 as the strip-norm ε₀, but the
  certificate bounds the defect only on the real line. Three-lines with |D| ≤ 4.53 on |Im θ| ≤ 0.2 (phase 2, Lemma 2) gives
  |F(ρ̄)| ≤ 1.9e−82 on |Im θ| ≤ 0.02, so F3 holds with s₀ = 0.024 and ε₀ = 1e−81. F3 was never recorded; no recorded
  result is affected.
- G1, G2, G3, G4, G8, G9, G10 and G13 [proved, unaudited]:
  - DF(u)h = f is equivalent to a two-orbit-sum problem with no end conditions;
  - analytic orbit sums cost a multiplicative loss of strip width;
  - (H_F) on the iterate set is equivalent to quantitative solvability of that problem;
  - the range is dense in C^∞;
  - Galerkin bounds give a right inverse;
  - F1 tolerates sub-exponential losses;
  - finite sections are stable;
  - Lemma M is necessary.
- G11 [conditional on Lemma M and (Fin)]: an exact counterexample, via F3 and G0, if the constants meet F3's conditions.
- The precise obstruction is **Lemma M**: uniform weighted-Galerkin stabilisation above frequency 1000 over the iterate set.
  It is exactly the high-frequency part of (H_F).
- [numerical, float64]: a right inverse at ρ̄ with constant 4.4–7.1 and no s^{−k} loss, stable under perturbation and in δ.
- Main risk [heuristic]: Stokes-type (Écalle–Voronin) effects at the parabolic 4-cycle. They would act near frequency 3e5
  and cost about e^{164/s}, which is beyond the numerics and beyond what G9 tolerates.

**Decision:** no audit commissioned (reductions and conditional statements only), as for constructors E and F. **N116 stays
PARTIAL (modest)**; the sheet is unchanged. The attack on N116 is paused: the Stokes risk suggests the analytic route may not
close, and capacity goes to the seventh-pass targets unless the planner ranks N116 again. Wherever F3 is cited later,
G0's correction applies.

*Credit, added on 22 December 2026, 17:15 PT:* the equality of the rotation numbers and the even denominator in Proposition 2 were proved, by the same conservation of area, by A. Kravatskiy, `results/geometry/barker-larman-even-period/solution.md`, commit b85eef11a2, 7 December 2026, 21:03 PT, 16 hours before `constructor_A.md`, and again by A. Vázquez Velasco, `barker-larman-poncelet-parity.md`, commit 16ceb71f9, 17 December, 12:05 PT. Both texts are not refereed and not checked by us. Proposition 2 was never called new here.
