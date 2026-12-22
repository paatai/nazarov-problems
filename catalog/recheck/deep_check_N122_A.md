Curated by Paata Ivanisvili

# Deep check A (first reader) of a claimed solution of N122 for n = 3 (Meissner's conjecture)

**Verdict: VALID. No gap found.** (Report of 22 December 2026, 00:33 PT; work started 21 December 2026, 22:53 PT.) I read the complete proof (61 pages, TeX source and PDF) line by line, re-derived every definition, lemma and proposition on which Theorem 1.1 depends, and recomputed every number with my own programs. The proof is analytic. It contains no computer-assisted step; all numerical statements are finite decimal comparisons, and all of them are correct. Under the project rules the status can change only after a second independent reader.

Source: M. Liu, *The minimum volume of a body of constant width in three dimensions*, preprint, 12 December 2026, 61 pp., DOI 10.5281/zenodo.25122121, version v1 (only version; checked 21 December 2026, PT). md5 of the PDF: eadbb026e2964eb26a2485591fe35339; md5 of the source archive: 4e6b88361bc1a23d1436d2b660959a8d. Unrefereed. Automated assistance disclosed by the author, who states that he checked the proofs himself. Theorem and equation numbers below are those of the PDF.

## 1. Match with the question

- **Sheet (verbatim source):** "... the problem of finding the least volume body of constant width (Blaschke-Lebesgue problem) is more difficult and remains open for all n >= 3 ..."
- **Sheet (precise restatement):** "For n >= 3, determine m_n(w) and the minimizers. For n = 3 this is Meissner's conjecture: the minimizers are the two Meissner tetrahedra, of volume (pi/12)(8 - 3 sqrt 3 arccos(1/3)) w^3 = 0.419860045965... w^3."
- **Theorem 1.1:** "Every convex body K in R^3 of constant width w > 0 satisfies vol(K) >= (pi/12)(8 - 3 sqrt 3 arccos(1/3)) w^3. Equality holds precisely when w^{-1}K is congruent to one of the two Meissner tetrahedra of width one."

Same class (all convex bodies of constant width, no regularity or symmetry assumed), same constant (I get V_M = 0.41986004596508), minimizers included. So the theorem settles the case n = 3 completely. **Everything for n >= 4 stays open.**

## 2. Structure of the proof, and what it does not use

Normalize w = 1. A minimizer K exists (Blaschke selection). By A = 2V + 2 pi/3 one can minimize area.

1. **Rectangular comparison (Prop. 2.2, Section 11, App. A).** Four points p_+-, q_+- of K with all |p_i - q_j| = 1 fix the support function and its gradient on the boundary of a rectangle in a gnomonic chart, and on the antipodal rectangle. Among *all* fillings, the least area is attained only by the filling that keeps the circular arc over the shorter chord (either arc if the chords are equal). If K contains a regular unit tetrahedron, this leaves 2^3 = 8 bodies, the two Meissner bodies up to congruence.
2. **First variation (Section 3).** At a minimizer there is a positive symmetric measure Lambda ("pressure") on the diameters, of mass T = 2 pi - A, with a one-sided inequality (3.1) for all set-valued displacement fields.
3. **Counting (Sections 4 to 10).** The pressure must concentrate on three or four "high" vertices. If there is no regular unit tetrahedron, only three contact graphs remain, and each of them is excluded.

The proof does **not** use a reduction to Meissner polyhedra, a density theorem, regularity of minimizers or a second variation. So these usual weak points do not occur. Limits are exchanged only in Lemma 4.1 (finite samples), in Prop. 3.1 (epsilon -> 0) and in Section 11 (difference quotients). I checked all three places.

Black boxes used for Theorem 1.1, all classical: Blaschke selection theorem; first variation of volume; area formula for Lipschitz maps; separation of convex sets and weak compactness of probability measures; Lusin-Souslin theorem (measurability of the crease parametrization). The completion theorem for sets of diameter one is proved in the text. The results on Meissner polyhedra that are cited are used only for Corollary 2.3, which Theorem 1.1 does not need.

## 3. Table of the proof

| Statement | Verdict | What I checked |
|---|---|---|
| Lemma 2.1 (support map x_K, 0 <= Q <= I, A = 2V + 2 pi/3, "wedge observation") | VALID | Re-derived. V((1-t)K + t(-K)) is symmetric of degree <= 2 in t; the value pi/6 at t = 1/2 gives the identity. |
| (2.2)-(2.7), admissibility of U, L, gluing | VALID | Jets, matching on the interfaces, det D^2(g-U) = g^{-4}(1 - Rg/k) >= 0, area factor g. (2.7) was also checked by exact quadrature to 15 digits, and it equals the published area formula for Meissner polyhedra. |
| Section 2.3 (reduction of Theorem 1.1 to Theorem 1.2 and Prop. 2.2; uniqueness) | VALID | Cuboctahedral partition, 3 independent pairs of squares, A_M, V_M; the two bodies are not congruent. |
| Corollary 2.3 (completions of finite extremal sets) | not needed | Read; consistent with the published "keep the shorter edge" rule. |
| Lemma 2.4 (common mates; exactly one retained arc) | VALID | Two reciprocal arcs would give distance^2 = 1 + 2uv > 1. Normals at interior arc points run exactly between the backers. |
| Lemma 2.5 (cut by a unit triangle; arms) | VALID | Section = projection = Reuleaux triangle; diameters that avoid the pins cross the plane; arms lie on one side (distance formula recomputed). |
| Prop. 3.1 (measure on diameters) | VALID | See Section 4, point 2. Dilation field: L(f_0) = A - 3V = T/2 > 0; min-max by separation; vertex order (3.4). |
| Lemma 3.2 (crease measures) | VALID | See Section 4, point 3. Endpoint loads, split (3.12), ratios (3.13), B_1, B_e, kappa, C_1. |
| Lemma 4.1 (concave majorant) | VALID | Truncation \|v\| <= L, finite samples dense in the graph, bounded convergence. |
| Lemma 4.2 (simplex integrals) | VALID | Radial projection, convexity in the squared chords, extreme triangles (1,1,q), closed forms; checked by quadrature. |
| Lemma 4.3 (balancing triangle, losses (4.10), (4.11)) | VALID | Uniqueness of the triangle with q > 0; tent comparison; B is exactly the value at beta = pi/6. |
| Lemmas 4.4, 4.5, 4.6 | VALID | C_1, C_2, Omega/3; the mixed bound with K_* (norm inequality (4.18)); profile q > 0.4489. |
| Lemma 5.1 (at least three high vertices) | VALID | T_M - B A_M = 0.0388056 > 2 S_* = 0.0386306. |
| Lemmas 5.2, 5.3 (returns; cost of an arc) | VALID | Second derivative of g along the arc; segment area (5.6), also by Monte Carlo. |
| Lemma 5.4 (separation; 3 <= \|H\| <= 4) | VALID | Variance identity (5.9), signed coordinates, all entries of table (5.7), interpolation (5.8), Radon partition argument. |
| Lemma 5.5 (no exterior triple contact) | VALID | (5.13) and the four corner values. |
| Lemmas 6.1, 6.2, 6.3, 6.4 (three contact graphs) | VALID | All coefficients and constants recomputed. The case list is complete: \|H\| = 4 with 4, 5, 6 edges; \|H\| = 3 with 0, 1, 2, 3 edges. |
| Lemmas 7.1 to 7.4 (deep mate, locked caps, sector bound, facing mates) | VALID | (7.4) and (7.5) re-derived; tables recomputed. |
| Lemma 7.5, (7.13), (7.14), Lemma 7.6 | VALID | Test field e_3 sgn(z); projected area (pi - sqrt 3)/2 on both sides. |
| Prop. 7.7, Cor. 7.8 (five unit distances) | VALID | Both cases expanded; contradiction constants recomputed. |
| Prop. 8.1, Lemma 8.2 (triangle with pendant edge) | VALID | (8.2), (8.3), (8.6), all five sub-cases (no arm / arm, A high / low, k = 1, 2, 3). |
| Prop. 9.1 (all three arms are present) | VALID | (9.2), (9.3), rounding in (9.4), (9.5). |
| Section 10, Theorem 1.2 | VALID | (10.2)-(10.8); per-arm inequality (10.7) at both ends of the range of e. |
| Section 11 (identities (11.3), inequality (11.7), multipliers (11.9), (11.10), crossing (11.15), (11.16)) | VALID | See Section 4, point 1. |
| Lemma 11.2, App. A | VALID | All series coefficients, polynomial expansions and endpoint fractions reproduced in exact rational arithmetic. |
| Prop. 12.1 | not needed | Read. |
| **Theorem 1.2, Theorem 1.1** | **VALID** | |

**Repairs:** none needed. Harmless remarks: the bound L_i >= t_i^3/32 in Section 9 is proved in Lemma 5.3, not in Section 8 as the text says; the constant 1.435 in (5.5) could be 1.475.

## 4. The weakest points, and why they hold

1. **Prop. 2.2 (all fillings, final margin 0.001).** This is the core of the proof. A scaled difference P from one ordinary filling is concave in y, and MN - P is concave in x. Two tangents are compared at a mixed point and integrated against measures with zero first moment. I re-derived the two identities (11.3), including the fact that no area is lost where the slope jumps; the sign conditions (11.9) (both monotonicity proofs; the derivative identity for the second one was also confirmed by computer algebra); the completion of the endpoint masses (11.13); and the passage to (11.16). The last scalar inequality has margin 21056841/21568000000 = 0.00098 at d = e = 1/2. This is thin, but it is an exact rational number. Direct quadrature gives max sigma_M = 0.01149 (<= 0.0125), max sigma_N = 0.0301 (<= 0.031), max of (Delta + min(0,D)/Q_*)/(p Lambda) = 2.204 (<= 2.22) on 2500 pairs (d,e).
2. **Prop. 3.1 (first variation without differentiating a completion).** The displaced set is rescaled to diameter <= 1 and completed. Only the *upper* bound (3.5) for the radial function of the completion is used, and it holds at almost every boundary point because the mate p - n is displaced as well. Minimality then gives L(f) <= 0. So no derivative of the completion is needed, and the inequality has the right sign.
3. **Lemma 3.2 (creases).** Delicate point: at a crease with a *fixed* endpoint mate, J(0) = v. It follows by differentiating n = P(y) - p at density points, where P' is orthogonal to the plane of the normals. The measurable parametrization is complete: slopes are Lipschitz because segments do not cross, and the Jacobian is positive almost everywhere. Infinite crease length is allowed.
4. **Counting with thin margins (Lemmas 5.1, 6.4, Prop. 8.1).** Smallest gaps: 0.0388056 against 0.0386306; 0.014582 against 0.012379; 0.015630 against 0.013597; 0.097406 against 0.096016; 0.009045 against 0.006733. All roundings go in the safe direction. I also gave the systems of Lemmas 6.2 and 6.4 and of Prop. 8.1 (case with an arm) to a linear programming solver as feasibility problems. All are infeasible.
5. **Lemma 5.4 (separation).** The bound is a minimum over signed coordinates that is first reduced to extreme triangles by concavity. The interpolation (5.8) needs joint concavity in the sides *and* in the trial distance, which holds.

## 5. Own computations (evidence and verification; programs in /tmp/n122/chk, one process)

- **All numerical constants and strict inequalities** used in the estimates of Sections 3 to 11 were recomputed with 30 digits, and those of Appendix A in exact rational arithmetic. All are correct.
- **Consistency on the true minimizers.** Both Meissner bodies satisfy the balance (5.1): star type 0.019315 + 3 x 0.007033, triangle type 0.000892 + 3 x 0.013174, both equal to T_M - B A_M + crease deficit = 0.0404151 (agreement 1e-15). The vertex order (3.4) holds at a Meissner vertex for 20000 random sublinear functions.
- **Lemmas 4.3 to 4.6:** 20000 random spherical disks with admissible measures (2823 of them high): no violation, slack tending to 0 where sharpness is claimed.
- **Lemma 5.4:** constrained minimization of the distance gives 0.7533, 0.8832, 1.0000 for the three rows; claimed lower bounds 0.74, 0.85, 0.90.
- **Prop. 2.2:** (11.16) holds on 392 explicit competitors; no violation in 200000 recursively subdivided fillings. An adversarial linear programming search over general fillings finds nothing below min(A(U), A(L)) beyond a grid error that decreases from 2.4e-5 to 5e-7 under refinement.
- **Theorem 1.1 on Meissner polyhedra** (these are dense among all bodies of constant width, by a published theorem). Random point sets were completed to extremal sets, and the least volume over all choices of retained edges was computed: 5867 sets with 4 to 40 vertices, none below V_M. In the last run (3842 sets) V = V_M up to 1e-9 for 716 sets, and all of them contain a regular tetrahedron (distances equal to 1 up to 1e-6). The 3109 sets without one are all strictly larger; for the closest ones V - V_M is about 0.2 times the defect of the best quadruple. Smallest V without a regular tetrahedron: 0.4225 for 10 to 19 vertices, 0.4429 for 20 to 29. The volume formula was confirmed by direct integration for seven bodies (difference at most 3e-6).
- **Adversarial descent:** 664 descents from random extremal sets (47308 volume evaluations, perturbation of the generating points with volume decrease). All of them end at V_M within 5e-5, at a (nearly) regular tetrahedron. No value below V_M.
- **Bodies of revolution:** 40000 random ones, minimum 0.448 (grid error 5e-4), consistent with the known minimum 0.44946 (rotated Reuleaux triangle).

## 6. Comparison with known results

- Lower bounds in the literature, 0.36492, 0.38080, 0.41275 (and an unrefereed 0.4144), all lie below 0.41986.
- The necessary condition of Duan and Zhang (for almost every antipodal pair one point is non-regular, and at the other point the smallest principal curvature is 1/w) holds for the Meissner bodies.
- The refereed area formula 2 pi - sum f(theta(e_i), theta(e_i')) for Meissner polyhedra and the rule "round the longer edge" (Bogosel, Discrete Comput. Geom. 75 (2026), Theorem 3.6 and Corollary 3.8) agree exactly with (2.7) and Prop. 2.2.
- Two tetrahedrally symmetric bodies that contain a regular tetrahedron are known in the refereed literature (Arman, Bondarenko, Prymak, Radchenko, SIGMA 21 (2025), 109). By Prop. 2.2 both must have volume larger than V_M. They do: their body U_3 exceeds V_M by 0.137 percent, and the Minkowski average of the two Meissner bodies by "slightly more than 0.2%". My evaluation of (2.4) for the average filling (U+L)/2 gives 0.241 percent.

## 7. Provenance and reception

Preprint of 12 December 2026, also posted on a second preprint server on the same day. Automated assistance disclosed by the author. I found no later version, erratum, withdrawal or objection (web search, 21 December 2026, PT). An online encyclopedia entry of 16 December 2026 says that the claim awaits independent verification. One index lists a manuscript of 16 December 2026 as "conflicting"; it only says that no minimizer has the full rotation group of the tetrahedron, which agrees with Theorem 1.1. I know of no published human check.

## 8. Proposed text for the sheet (to be used only after a second reader agrees)

> **Solved for n = 3 (preprint).** M. Liu [Liu26] (12 December 2026, 61 pp., unrefereed; automated assistance disclosed by the author) proves Meissner's conjecture: every convex body K in R^3 of constant width w has Vol(K) >= (pi/12)(8 - 3 sqrt 3 arccos(1/3)) w^3, with equality exactly for the two Meissner bodies. The proof is analytic: a first variation measure on the diameters forces every minimizer to contain a regular tetrahedron of side w, and a comparison of opposite boundary patches determines all least-volume completions. Proof checked independently twice by this project. For n >= 4 the problem is open; the bounds above are the best known to us.

Bibliography entry (unchanged): [Liu26] M. Liu, *The minimum volume of a body of constant width in three dimensions*, preprint (2026), DOI 10.5281/zenodo.25122121; unrefereed.

## 9. Limits of this check

I am one reader. The books cited for classical facts (area formula, Lusin-Souslin theorem, first variation of volume) were not opened; I compared the use in the text with the standard statements known to me, and the hypotheses are satisfied (Lipschitz maps, Borel injections on Borel sets, multilinearity of mixed volumes). The numerical experiments are evidence, not part of the argument. The verdict rests on the line by line derivation.
