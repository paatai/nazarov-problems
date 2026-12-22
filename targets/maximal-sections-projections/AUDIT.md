Curated by Paata Ivanisvili

# AUDIT — target `maximal-sections-projections` (N110; 22 December 2026, PT)

**Status: VERIFIED (hostile audit and blind reconstruction). N110 stays partial; its question stays open.**

## 1. Object

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 93b39104439bca98d309b4e1e4ff73fb as audited (10:17); b01c2f5f8289f627cec740d6601344a2 with the appended errata | Theorem 1, Corollary, Proposition 2, Theorem 3; code in `code_A/` |
| `audit_hostile_A.md` | b4b59f4e4e20e2a7e974c88448d07f20 (final 10:40) | hostile audit; code in `code_audit_A/` |
| `blind_statements_A.md` | 95b138cd3acfee1f904ed420b1bcc09d | Claims 1–4 and three questions |
| `blind_reconstruction_A.md` | a37a20db958b07297a3d8d082234c2e4 (closed 10:40) | own complete proofs of Claims 1–4; code in `code_blind_A/` |

Notation: M_K(u) is the volume of the largest section of K orthogonal to u, P_K(u) the volume of the projection on u^⊥, ℝe the axis, c₂ = 4π/3.

Recorded statement (sheet N110, Part B, item (iv)):

* **ℝ⁴.** Let e ∈ S³, 0 < a₀ < a₁ < 1, and let 𝒲 be a neighbourhood of 1 in C^∞(S³). For every c₁ < c₂ that is close enough to c₂ there is a convex body of revolution K ⊂ ℝ⁴ with the axis ℝe, not a ball, with support function in 𝒲, such that P_K = c₂ on S³ and M_K(u) = c₁ for all u with a₀ ≤ |⟨u,e⟩| ≤ a₁. The measure of the set of the other directions tends to 0 if a₀ → 0, a₁ → 1. [Theorem 1 and Corollary; Claims 1, 2]
* **The exceptional set is not empty.** For every body of revolution in ℝ^d, d ≥ 3, M_K(u) = P_K(u) if u = ±e or u ⊥ e. [Proposition 2; Claim 3]
* **ℝ^d, d ≥ 4, dimension 3.** There are bodies of revolution, not balls, and constants c₁ < c₂ such that vol₃(K|H) = c₂ for all three-dimensional subspaces H and max_x vol₃(K∩(H+x)) = c₁ if a₀ ≤ sin∠(e,H) ≤ a₁. [Theorem 3; Claim 4]

*The quantifier over c₁.* The statements given to the checkers say "there is a number c₁ < c₂". Both proofs give a body for every small ε, with c₁ = c₂(1−ε²)³ in the first and c₁ = c₂(1−ε²)^{3/2} in the second; so every c₁ in an interval (c₂−δ, c₂) occurs. The stronger form was stated by the auditor and compared with both texts when recording.

## 2. Checks

| Check | Time (PT) | Result |
|---|---|---|
| Hostile audit A | 10:23–10:40 | all claims VALID, no gap; five required fixes (description for N110, one false sentence outside the claims, credit, one missing word, a warning about Section 8) |
| Blind reconstruction A, level 1 | 10:23–10:40 | Claims 1–4 VALID, own complete proofs, no correction of the statements; the hints were not opened |
| Third reading, when recording | 10:40–10:44 | blind report read completely; Lemma 4, the differential equation and the expansions (6.1) recomputed; no gap |

The auditor and the recorder are the same reader; the blind reader worked independently of the constructor and of the auditor.

**Comparison of the two proofs.** Both use the same reduction: constant P_K is a relation between the two boundary points with antipodal normals; in ℝ⁴ the largest section joins points at the same distance from the axis (Theorem 3 of Nazarov, Ryabogin and Zvavitch 2013), so constant M_K is a relation between the two points at equal distance from the axis; together they say that a curve is invariant under a composition of two involutions, a map of the form id + O(ε). They differ in the existence of smooth invariant curves:
* constructor: the map is approximated by a flow up to the order ε^{m+2}; the curve is defined on one fundamental arc and iterated;
* blind reader: the map is changed near the equator so that the approximate curve is exactly invariant there, and the curve is extended step by step from the equator to the pole, with ‖error‖_{C^m} = O(ε).
Both end with two scalar conditions, two free parameters and the theorem of Poincaré and Miranda. The two limit profiles agree after the change of scale (r = 1−ε² against R² = 1−ε²): recomputed.

**Numerical evidence** (no proof uses it): three independent programs build such bodies and compute M_K as the maximum over all translations, and P_K; the auditor's program computes P_K from the support function of the projection and finds (c₂−M_K)/(c₂−c₁) = 1.0000000 on the range, and values that are not constant if one of the two scalar conditions is violated.

## 3. Fixes

| Fix | Content | State |
|---|---|---|
| F1 | say that the theorem concerns hyperplane sections in ℝ⁴, not ℝ³, and that the bodies cannot be counterexamples | errata E1; sheet |
| F2 | "a proof of uniqueness has to use every direction" (Section 8) is false as it stands | errata E2; not on the sheet |
| F3 | credit to J. Haddad and D. Ryabogin, arXiv:2605.00299 (section problems for bodies of revolution in ℝ⁴ as dynamical systems) | errata E3; sheet |
| F4 | Lemma 1: supports in a fixed compact set | errata E4 |
| F5 | the rest of Section 8 is not audited | errata E5; nothing of it on the sheet |

## 4. Known and new

* **Known:** the description of the largest sections in ℝ⁴ (Nazarov–Ryabogin–Zvavitch 2013, Theorem 3); bodies with M_K constant (the same authors, 2013 for d = 4, 2014 for all d ≥ 3), for which P_K is not constant; bodies of constant brightness (Blaschke); equality M_K = P_K at a mirror hyperplane (item (i) of the sheet).
* **New as far as we can tell** (searches of 22 December 2026 by the auditor and by the blind reader; lists in their reports): the statements on both conditions for almost all directions. Limits: the list of citing works may be incomplete; Gardner's book was not available.

## 5. What this gives for N110, and what remains

1. In ℝ⁴ constant P_K together with M_K = c₁ < c₂ on the directions a₀ ≤ |⟨u,e⟩| ≤ a₁ does not force a ball, not even for smooth bodies near the ball. A proof of uniqueness cannot use such a set of directions only.
2. It is not a step towards a counterexample: no body of revolution satisfies both conditions for all directions.
3. Open as before: the question itself in every dimension, also near the ball; the smallest missing step is Lemma V. Open in addition: an analogue of the theorem for plane sections in ℝ³ (the main case of the question) and for hyperplane sections in ℝ^d, d ≥ 5. In ℝ³ the position of the largest section depends on the whole arc of the meridian between its end points, so the method does not apply as it stands; both checkers looked at this and have no proof.

## 6. Not recorded

* Section 8 of `constructor_A.md` (consequences for possible proofs, numerical experiments in ℝ⁸ and for d = 3, expectation for other d).
* Section 9 of `audit_hostile_A.md`: a route for ℝ³, not a proof.

Recorded 22 December 2026, 10:44 PT: sheet N110 (head, item (iv) of Part B, credits, open points, references), `catalog/openness/D_convex.md`, entries for `catalog/recheck/LOG.md` and `PROGRESS.md`, index entry.
