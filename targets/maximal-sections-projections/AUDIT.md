Curated by Paata Ivanisvili

# AUDIT — target `maximal-sections-projections` (N110; 22 December 2026, PT)

**Status: VERIFIED in two parts (each with a hostile audit and a blind reconstruction). N110 stays partial; its question stays open.**

* Part I (Sections 1–6, recorded 10:44): ℝ⁴, by invariant curves of a map of the plane.
* Part II (Sections 7–12, recorded 13:10): ℝ^d for every d ≥ 3, in particular ℝ³, and all dimensions of sections and projections, by the second-order equation at the ball and a Nash–Moser theorem. Its statement contains that of Part I and is the one on the sheet.

"Almost all directions" means in this file: all directions outside a set of positive but arbitrarily small measure.

# Part I: dimension 4

## 1. Object

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 93b39104439bca98d309b4e1e4ff73fb as audited (10:17); b01c2f5f8289f627cec740d6601344a2 with the appended errata | Theorem 1, Corollary, Proposition 2, Theorem 3; code in `code_A/` |
| `audit_hostile_A.md` | b4b59f4e4e20e2a7e974c88448d07f20 (final 10:40) | hostile audit; code in `code_audit_A/` |
| `blind_statements_A.md` | 95b138cd3acfee1f904ed420b1bcc09d | Claims 1–4 and three questions |
| `blind_reconstruction_A.md` | a37a20db958b07297a3d8d082234c2e4 (closed 10:40) | own complete proofs of Claims 1–4; code in `code_blind_A/` |

Notation: M_K(u) is the volume of the largest section of K orthogonal to u, P_K(u) the volume of the projection on u^⊥, ℝe the axis, c₂ = 4π/3.

Recorded statement (sheet N110, Part B, item (iv), from 10:44 to 13:10; since then the more general statement of Part II):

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
3. Open as before: the question itself in every dimension, also near the ball; the smallest missing step is Lemma V. Open in addition: an analogue of the theorem for plane sections in ℝ³ (the main case of the question) and for hyperplane sections in ℝ^d, d ≥ 5. In ℝ³ the position of the largest section depends on the whole arc of the meridian between its end points, so the method does not apply as it stands; both checkers looked at this and have no proof. *(Answered later the same day for every d ≥ 3 by another method: Part II.)*

## 6. Not recorded

* Section 8 of `constructor_A.md` (consequences for possible proofs, numerical experiments in ℝ⁸ and for d = 3, expectation for other d).
* Section 9 of `audit_hostile_A.md`: a route for ℝ³, not a proof.

Recorded 22 December 2026, 10:44 PT: sheet N110 (head, item (iv) of Part B, credits, open points, references), `catalog/openness/D_convex.md`, entries for `catalog/recheck/LOG.md` and `PROGRESS.md`, index entry.

---

# Part II: every dimension d ≥ 3, in particular ℝ³ (recorded 13:10)

Two reports, recorded in one step: `constructor_A2.md` (3 ≤ d ≤ 6, and the reduction to the second-order equation for all d ≥ 3) and `constructor_A3.md` (d ≥ 7).

## 7. Object

| File | md5 | Content |
|---|---|---|
| `constructor_A2.md` | 4e6fb612d4a3fa2815ff8188c901de4b as audited (11:14); eae139f61492100accced8907c0dc64d with the appended errata | Theorems 1, 2, 3, Corollary; code in `code_A2/` |
| `supplement_A2.md` | b504721ed978bcffdea54f170d558a8e (11:17) | self-contained proof of the Nash–Moser theorem that is used |
| `audit_hostile_A2.md` | cde37f9e598036091d5c3cdb31b1ee0f (final 12:04) | hostile audit; code in `code_audit_A2/` |
| `blind_statements_A2.md` | 7f08dbf75aeb9a038a15ce20b80f3e7b | Claims 1–5 and three questions |
| `blind_reconstruction_A2.md` | fa245e32a53a42abe1b20ff4efdbf4c3 (final 12:31) | own complete proofs of Claims 1–5; code in `code_blind_A2/` |
| `constructor_A3.md` | afbfba82b80d17f11e43f0edf3699b66 as audited (12:05); 500c74150f61f2905b4a219ae578f45e with the appended errata | Theorems 4, 5, Proposition 10, Lemma 11; code in `code_A3/` |
| `audit_hostile_A3.md` | bddfb31d0f6063271eb02b3abcf5de37 (final 12:37) | hostile audit; code in `code_audit_A3/` |
| `blind_statements_A3.md` | fadb015d61549e5ea2d67001f5ef7c96 | Claims 1–4 |
| `blind_reconstruction_A3.md` | 504d2116f8ab9f08d0d89f096ac2aa68 (final 12:33) | own complete proofs of Claims 1, 3, 4; Claim 2 with the lemmas of `blind_reconstruction_A2.md`; code in `code_blind_A3/` |

Notation: κ_n is the volume of the unit ball of ℝⁿ, S = √(1−⟨u,e⟩²), and t ∈ [0,1] is random with a density proportional to (1−t²)^{(d−4)/2}.

Recorded statements (sheet N110, Part B, item (iv), which now contains the statement of Part I):

* **Every dimension d ≥ 3.** Let e ∈ S^{d−1}, δ > 0, and let 𝒲 be a neighbourhood of 1 in C^∞(S^{d−1}). There is a closed set 𝒟 ⊂ S^{d−1} whose complement has measure less than δ, such that for every c₁ < κ_{d−1} that is close enough to κ_{d−1} there is a convex body of revolution K ⊂ ℝ^d with the axis ℝe and C^∞ boundary of positive curvature, not a ball, with support function in 𝒲, such that P_K = κ_{d−1} on S^{d−1} and M_K = c₁ on 𝒟. [A3, Theorem 4; Claim 1 of A3]
* **3 ≤ d ≤ 6, in particular ℝ³:** one can take 𝒟 = {u : a₀ ≤ |⟨u,e⟩| ≤ a₁} with arbitrary 0 < a₀ < a₁ < 1. [A2, Theorem 1 and Corollary; Claims 1, 2 of A2] For d ≥ 7 the set 𝒟 is {u : S ∈ I₁ ∪ … ∪ I_J} with finitely many intervals.
* **The exceptional set has positive measure.** M_K is continuous, and M_K = P_K at ±e and on e^⊥ (Part I, Proposition 2). So "almost all directions" must not be read as "all directions outside a null set".
* **Every dimension k, 2 ≤ k < n, in ℝⁿ.** There are bodies of revolution, not balls, and constants c₁ < c₂ such that vol_k(K|H) = c₂ for all k-dimensional subspaces H and max_x vol_k(K∩(H+x)) = c₁ for all H outside a set of arbitrarily small invariant measure. [A3, Theorem 5; Claim 4 of A3] For 2 ≤ k ≤ 5 one can take all H with a₀ ≤ sin∠(e,H) ≤ a₁. [A2, Theorem 3; Claim 5 of A2]
* **The reduction, for all d ≥ 3** (on the sheet only in the idea of the proof). Let I₁, …, I_J ⊂ (0,1) be disjoint closed intervals, and let g₀ ∈ C^∞[0,1] be constant near 0 with Var g₀(St) = 1/(1−S²) and g₀(S) ≠ E g₀(St) for all S in these intervals. Then for every small ε > 0 there is a body of revolution K as above with P_K ≡ κ_{d−1} and M_K = κ_{d−1} − ½|S^{d−2}|ε² for S ∈ I₁ ∪ … ∪ I_J. [A2, Theorem 2; A3, Proposition 10; Claim 3 of A2, Claim 2 of A3] Such a function g₀ exists for one interval [S₀,S₁] if 3 ≤ d ≤ 6 [A2, Lemmas 6–9; Claim 4 of A2], and for intervals that fill [S₀,S₁] up to a set of arbitrarily small length if d ≥ 7 [A3, Lemma 11; Claim 3 of A3].

## 8. Checks

| Check | Time (PT) | Result |
|---|---|---|
| Hostile audit A2 | 11:18–12:04 | all claims VALID, no gap; required fixes R1–R4 concern only descriptions and one reference |
| Blind reconstruction A2, level 1 | 11:17–12:31 | Claims 1–5 VALID, own complete proofs, no correction of the statements; the hints were not opened |
| Hostile audit A3 | 12:07–12:37 | all claims VALID, no gap; four minor fixes (wording, text for the sheet, one missing half-sentence, one outdated sentence) |
| Blind reconstruction A3, level 1 | 12:08–12:33 | Claims 1–4 VALID, own complete proofs of Claims 1, 3, 4; for Claim 2 the reader checked and used the lemmas of the blind reconstruction of A2 and found the right inverse for several intervals and both signs; the hints were not opened |
| Third reading, when recording | 12:04–13:10 | both blind reports and `constructor_A3.md` read completely, their formulas recomputed by hand; no gap |

The auditor of A2 and the recorder are the same reader; the report on A2 was closed before the first blind report was opened. The auditor of A3 and the two blind readers are three other readers.

**Comparison of the proofs.** The reduction is the same in all texts: for constant P_K one free function is left; the defect P_K − M_K is a variance at second order; the linearized exact equation compares the two ends of a section and is a difference equation with a step of order ε; its right inverse is bounded uniformly in ε because of a weight e^{Lz}; a Nash–Moser theorem with constants independent of ε. The realizations differ:

| Step | Constructor | Blind readers |
|---|---|---|
| second order | radial functions up to ε²; division by ε² by the symmetry ε → −ε | exact formula for P_K − A as an integral over the strip between the great sphere and the section, smooth up to ε = 0; no symmetry needed |
| linearization | derivative of the section integral in the support function; the unknown is a fractional integral | velocity of the boundary, an integral over the relative boundary of the section; the unknown is the velocity itself |
| several intervals, both signs of W | solved from left to right; for W < 0 the roles of ε and −ε are exchanged | solved from left to right; W < 0 is reduced to W > 0 by the mirror image g → −g |
| second-order equation, d = 3 | Volterra equation for Sg′(S), bounds from the signs of all terms; first the solution that is singular at 0, then the singularity is removed by perturbation | equation for φ = g − E g(St); the singularity is removed first, then the solution is continued; lower bound of φ by a maximum principle for the derivative of E g(St) |
| second-order equation, d = 4, 5, 6 | φ² = q₂ + Γ with Γ ≥ 0 | the same identity, found independently |
| second-order equation, d ≥ 7 | rapidly alternating signs of W make Γ small; Γ is written with the averages for the dimensions d, d−2, …; the jumps are smoothed one after the other, each time with a new right side | the same idea, found independently; Γ is given by a bounded kernel (a product formula for the averaging operator); fixed point in a weighted norm; mollification and a correction by a Volterra equation; regularity by difference quotients |

All use the theorem of X. Saint Raymond (1989) with constants that do not depend on ε. In the source the map is defined on all of H^∞(ℝⁿ). The constructor applies the theorem to a map that is defined on a ball; the iterates stay in the ball, and this is proved in `supplement_A2.md`. The blind readers extend the map by a cut-off in the norm. The self-contained proof in `supplement_A2.md` covers all applications, also for a finite union of intervals. The article could not be downloaded; its statement was read in the text given by a search index, and one garbled line was compared with a later article that repeats the hypotheses (Bull. Korean Math. Soc. 40 (2003), no. 2, 289 ff.); see the disclosures in `blind_reconstruction_A2.md`.

*Remarks on the blind text A2, without consequence.* Section 4: for the bounds of Φ′ and Φ″ the auxiliary functions v, w must be small, not only of norm at most 1; then use homogeneity. Section 5.5: the interval on which the derivative of E g(St) is positive begins where g_η stops being constant.

**Numerical evidence** (no proof uses it). d = 3, 5, 6: the program of the auditor of A2 solves the exact equation for three or four values of ε between 0.02 and 0.0025, up to 2·10^{−9} (relative to c₂ − c₁) at the collocation points and 3·10^{−5} between them, with P_K computed from the support function of the projection (constant up to 5·10^{−15}) and M_K as the maximum over all translates; the inverse of the linearized equation does not deteriorate as ε → 0. For planes in ℝ⁴ the statement on dimension k was tested by a search over all translates. d = 4: program of the blind reader of A2. d = 7: the program of the auditor of A3 does the same for three intervals with alternating signs and ε = 0.002, 0.001, 0.0005 (error at most 2·10^{−7} between the collocation points after two Newton steps).

## 9. Fixes

| Fix | Content | State |
|---|---|---|
| A2, R1 | sheet: item (iv), the head and the open points name ℝ⁴ only and say that nothing is proved for ℝ³ | replaced on the sheet |
| A2, R2 | "almost all directions" means "all directions outside a set of positive but arbitrarily small measure" | errata E1 of both reports; sheet |
| A2, R3 | Remark 2 of Section 10: two sentences say more than is proved | errata E2 of A2; not on the sheet |
| A2, R4 | refer to `supplement_A2.md` for the Nash–Moser theorem | errata E3 of A2 |
| A3, R1, R2 | wording as in A2, R2; text for the sheet | errata E1, E2 of A3; sheet |
| A3, R3 | Lemma 11, Step 1: add the condition |Γ[g⁰]| ≤ ½ to "as long as Y ≤ 1" | errata E4 of A3 |

## 10. Known and new

* **Known:** as in Section 4. In addition the theorem of Saint Raymond, and the calculus of tame maps (Hamilton 1982).
* **New as far as we can tell** (searches of 22 December 2026 by the auditors and by the blind readers; lists in their reports): the recorded statements; for d = 4 and for k = 3 they are those of Part I. Limits: Gardner's book was not available; the lists of citing works may be incomplete.
* *Openness.* The report of the workshop 26w5574 in Banff (April/May 2026) names "the Klee and Bonnesen problems" in a list of resolved problems, without a reference. As far as we can tell this means the theorems of Nazarov, Ryabogin and Zvavitch. Gardner's update of 14 September 2026 says on his Problem 8.9: "Parts (ii) and (iii) appear to be open"; part (ii) is the question of N110.

## 11. What this gives for N110, and what remains

1. In every dimension d ≥ 3, also in the main case ℝ³, constant P_K together with M_K = c₁ < c₂ on the set 𝒟 does not force a ball, not even for smooth bodies near the ball. A proof of uniqueness cannot use such a set of directions only.
2. It is not a step towards a counterexample: all bodies are bodies of revolution, and no body of revolution satisfies both conditions for all directions.
3. Open as before: the question itself in every dimension, also near the ball; the smallest missing step is Lemma V. For the form of 𝒟 in the dimensions d ≥ 7 see Section 12.

## 12. Not recorded

* Section 10 of `constructor_A2.md`: Remark 1 (numerical, even d ≥ 8) and Remark 2 (see errata E2 of A2). The numerical remarks of the auditor and of the blind reader of A2 on d ≥ 7 are no proof either.
* **A stronger statement (Theorem A), cross-check pending.** For every d ≥ 3 one can take the directions {a₀ ≤ |⟨u,e⟩| ≤ a₁}, and all 2 ≤ k < n in the last form of the statement on dimension k. There are two proofs, by two readers: `audit_hostile_A3.md`, Section 6 (checked line by line by the recorder: no gap), and `addendum_one_interval.md` (md5 b53d1ff3f63f876a6116b648dfe41267; written before the first proof was opened; not yet checked by another reader). It is not on the sheet. *Update (22 December 2026, 23:18 PT):* checked since then. Theorem A for all d ≥ 3 and the form for all 2 ≤ k < n are in Theorems 1 and 2 of `paper/constant-projections-maximal-sections`, with a third proof (Section 4 there); both paper audits read it line by line and found it complete and correct. The sheet N110, item (iv) of Part B, refers to the paper for it. The proof in `addendum_one_interval.md` itself has no second reader.

Recorded 22 December 2026, 13:10 PT: sheet N110 (head, item (iv) of Part B, open points, audit records, references), `catalog/openness/D_convex.md`, entries for `catalog/recheck/LOG.md` and `PROGRESS.md`, index entry.
