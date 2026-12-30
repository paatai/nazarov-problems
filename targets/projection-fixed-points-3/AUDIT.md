Curated by Paata Ivanisvili

# AUDIT — target `projection-fixed-points-3` (problem N108; 29 December 2026, PT)

**Question.** Fish, Nazarov, Ryabogin and Zvavitch (Adv. Math. 226 (2011), §1) on the projection body operator Π: "Still the general question of the description of all fixed points remains open." The sheet listed as open whether real-analytic solutions of Π²K = cK can be close to a cube of dimension at least 3. This target answers it: they cannot. More precisely, this holds for all solutions whose surface area measure has a positive continuous density.

A *solution* is a convex body K with Π²K = cK, c > 0. 𝒦_+ is the class of symmetric bodies with a positive continuous curvature density. A *prism* is a linear image of C×[−1,1], C = −C ⊂ ℝ².

## Files

| File | md5 | Time (PT, 29 Dec) |
|---|---|---|
| `constructor_A.md` (audited version) | 9135b1ba8c18a678fe2944ab786b908e | 14:53 |
| `blind_statements_A.md` | 0ccd112c50c4e99477f2beda305c6ab9 | – |
| `audit_hostile_A.md` | d6ceeb5c4c1852e785d5311e533c846d | started 15:19 |
| `blind_reconstruction_A.md` | 67a06eb7d6a60683d8bf6424c56dddf8 | 15:20–16:05 |

`constructor_A2.md` (second constructor, inequality S(ΠK) ≤ S(K)) is not checked, and nothing from it is used.

## Verdict (29 December 2026): VERIFIED (hostile audit and blind reconstruction passed)

| Claim | Hostile audit | Blind reconstruction (level 1) | Place in `paper/projection-body-entropy` |
|---|---|---|---|
| Theorem A: solutions in 𝒦_+ stay away from the cube (d ≥ 3) and from all prisms (d = 3) | VALID | PROVED | Theorem 1.1 |
| Theorem C(i): entropy identity; change of sign for solutions | VALID | PROVED | Theorem 1.2 |
| Theorem C(ii): entropy gap near the cube | VALID | PROVED | Theorem 1.3 |
| Corollary B (a), (b), (c): compactness | VALID as conditional statements | PROVED from the quoted inputs | Corollary 1.4 |
| Claim 1: reduction to S(ΠK) ≤ S(K); the inequality itself is not claimed | VALID | PROVED | Theorem 1.5(a), (b) |
| Claim 2: second variation at the ball | VALID | PROVED | Theorem 1.5(c) |
| Claim 3 (a), (b), (c): two random triangles, d = 3 | VALID | PROVED | Proposition 10.1 |
| Claim 4 (a), (b), (c): necessary conditions, d = 3 | VALID | PROVED | Proposition 10.2 |
| Claim 5: only the inequality t_i ≥ 0 | VALID | PROVED | Proposition 10.4 |
| Claim 6: known statement, new proof | VALID | PROVED | Proposition 10.3 |

**Conditional inputs.** Corollary B and the full list of solutions in Claim 1 depend on O. Abas, DOI 10.5281/zenodo.25693580, Theorem 1; Corollary B(c) for d ≥ 4 also on DOI 10.5281/zenodo.25693637, Corollary 2, and on the theorem on direct sums (E1 of `targets/projection-fixed-points-petty`). Both preprints are unrefereed. The integrator compared the quotations with the PDFs: they are correct. Theorems A and C and Claims 2–6 use none of this.

## Which proof is in the paper

The two proofs of Theorem C(ii) are different. The constructor bounds the loss by a function of a second parameter θ and verifies the conditions of his "two observers" proposition by lists of positions of the vertices. The blind reader bounds the loss by compactness and works with limits of the measures divided by their mean deviation.

| Step | Taken from | Reason |
|---|---|---|
| Identity | blind reconstruction (projection along one vertex, induction) | no summation by parts |
| Loss near the cube; information from bad deviations | blind reconstruction, Section 4 | shorter, no modulus of continuity |
| Information from deviations parallel to a coordinate plane | constructor, Proposition 3.3 (two observers) | one page instead of two and a half |
| Its hypotheses near the cube | blind reconstruction, Section 5, adapted by the integrator | no lists of cases, no generic radius |
| Prisms over other bases | constructor, 3.4 | short |
| Centring of K and ΠK | blind reconstruction, Section 6 (Brouwer) | medians exactly 0 |
| Corollary B | constructor, 3.11 | – |
| Claims 2, 3, 4, 5 | blind reconstruction, Sections 8, 9, 11, 12 | shorter; Claim 4(a) needs only the Blaschke–Santaló inequality in the plane |
| Claim 6 | constructor, 4.8 | ten lines, uses Claim 4(a) |

**Change by the integrator.** In the two-observer proposition the hypothesis (A4) of the constructor is weakened: triangles whose two vertices X₂, X₃ both lie near the pole are allowed. That they are rare follows from the small information (Step 2 of the proof). So the quantity θ(N̄_T) is not needed for d ≥ 4. This variant (Proposition 4.3, Lemma 7.4) has been read only by the integrator; a paper auditor should read it first.

## Fixes required by the hostile audit, and where they are

1. *Text on the sheet (issue 1):* the claim "it holds in the limit of finitely many separated atoms" is not made. Paper, Section 10.6, and sheet: Claim 5 concerns R′ = R + D(m‖V̄_ΠL) ≥ R and only a formal leading term.
2. *Finite entropies (issue 2):* Lemma 2.2(a) and the paragraph after it.
3. *Null sets on the equator (issue 3):* Section 5, sets G_j and M_j.
4. *Cosmetic (issues 4–7):* the places 4 and 5 do not occur any more; the L² norm is named in Proposition 10.1(c); (Ab2) is quoted with the Banach–Mazur distance.

## Corrections and credits

- The second inequality of Claim 4(a) is **not new**: it is the case of an ellipsoid as reference body in Theorem 6 of `paper/projection-body-fixed-points-3d` (sheet, "Comparison of two solutions", ninth pass). The first inequality is new as far as we can tell.
- The functional S is known: Paouris and Werner (Proc. LMS 104 (2012)), S(K) = −(1/d) log Ω_{K°} − 2 log|K|, with its minimality at ellipsoids. New is its use for Π.
- The discrete identity for d = 3 without the geometric term is on the sheet (eighth pass).
- For prisms whose base is not a parallelogram the result was on the sheet, without regularity (tenth pass). New are the cubes and, for d = 3, the uniformity in the prism.
- Saroglou and Zvavitch (2017, Section 1) consider it plausible that Π^mK tends to the ball if S_K is absolutely continuous; Theorem A confirms a part of this.
- *Internal record.* For d = 3 the statement D1(b) of `targets/projection-fixed-points-petty` (no solution that is not a prism is close to a parallelepiped, without regularity) has a valid hostile audit since 22 December, but no complete blind reconstruction, and is not recorded. Theorem A gives an independent proof for solutions with a density.

## Third reading

The integrator recomputed every step that is in the paper, among them the constant ½ in the Blaschke–Petkantschin formula, the one-step formula, (3.2), Lemma 4.1, all of Proposition 4.3, the cases of Lemma 6.2, the second-order terms in Claims 2 and 3(c), and the formal computation behind Claim 5. No error was found. Own test: 1499 bodies of revolution, 3 ≤ d ≤ 8, no violation of S(ΠK) ≤ S(K); the second variation agrees with the formula. No proof depends on numerics. All checks were made by automated readers.

## Status word

Unchanged: **partial**. Open: is every solution with positive curvature an ellipsoid?

Written 17:45 PT, 29 December 2026.
