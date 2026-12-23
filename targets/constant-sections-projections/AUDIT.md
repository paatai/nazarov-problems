Curated by Paata Ivanisvili

# AUDIT — target `constant-sections-projections` (N109; 22 December 2026, PT)

## Object
`constructor_A.md` (01:32 PT, md5 8da2001cc291b891cc2573ad4fc3e2e9; with the appended Section 13, "Errata after the audit", md5 95c1cc6bc182dd4219088fb97a425c9a). `code_A/` is evidence, not part of the proof. Working notes: `SKETCH.md`, `MAIN_READY.txt`.
Question (Bonnesen 1929; catalogue P073-Q1, P137-Q2, P137-Q9): is a convex body in ℝ³, or in ℝ^d with d odd, determined up to isometries by its maximal section function M_K and its projection function P_K?

Claims:
- **Theorem 1.** Let d ≥ 3, d ≠ 4. In every C^∞ neighbourhood of the unit ball of ℝ^d there are convex bodies of revolution K₁, K₂ with C^∞ boundaries of positive curvature, M_{K₁} ≡ M_{K₂}, P_{K₁} ≡ P_{K₂}, and K₂ is not the image of K₁ under an isometry. One can take h_{K₁} = 1 + (odd polynomial of degree 9 in ⟨v,e⟩), and then there is a family K₂(c), 0 < |c| < c₀, with h_{K₂(c)} → h_{K₁} in C^∞ as c → 0.
- **Corollary.** For odd d ≥ 3, in particular in ℝ³, M_K and P_K do not determine K up to isometries.
- **Theorem 2** (d = 3). The bilinear form B of the second-order theory has zero divisors: B(a,b) ≡ 0 for an odd polynomial a of degree 9 in ⟨θ,e⟩ and an odd zonal b ∈ C^∞(S²), b ≢ 0, b = 0 near the equator; neither is linear.

## Checks
- **Hostile audit A** (bc-b0b5ad42; `audit_hostile_A.md`, md5 95c9b85fe3f6ae2bcb34df597e4f5b0d), finished 02:45 PT: Theorem 1, Corollary, Theorem 2 and all lemmas **VALID**; no gap. All citations of Hamilton's paper compared with the text. Own computation of a pair in ℝ³ in 113-bit arithmetic: |M_{K₂} − M_{K₁}| ≤ 8.5·10⁻²², while one of the two caps alone contributes up to 3.5·10⁻¹⁰. Recommendations R1–R4, none mathematical.
- **Hostile audit B** (bc-51f590ff; `audit_hostile_B.md`, md5 5f02a29159d7fdf1817d300356654303), first version 02:48 PT, final version 03:10 PT, independent of audit A: all claims **VALID**; no gap. The final version also checks the errata E1 to E6 (correct) and makes one reservation on the novelty: the sentence of the workshop report 26w5574 should be clarified with one of its authors before the result is announced as new. Own computation of another pair by collocation from the definition of M alone. One required credit for the sheet (F1), three optional remarks (R1–R3).
- **Blind reconstruction A, level 1** (bc-88875b02; `blind_reconstruction_A.md`, md5 d2d3abdd383437e4a3f4312c2ba80155), first complete version 02:17 PT with all verdicts, second written-out version saved before the literature was searched (after 02:45 PT), final version 02:52 PT (small clarifications, numerics, literature). It used `blind_statements_A.md` only; the hints file was not opened. The report discloses one search result at 02:48 PT with lines of an older public record of the partial results; it was not used. Verdict: Theorem 1 for d = 3 and for all d ≥ 5, the family K₂(c), the Corollary and Theorem 2 **VALID**, with an own complete proof. Same reduction; the kernel of the linear equation comes from an index argument and a maximum principle, and the iteration of Nash–Moser type is proved there.

## Verdict (22 December 2026, 02:53 PT): VERIFIED. N109 is recorded as **disproved**
Uniqueness fails in every odd dimension, also near the ball.

## Fixes
| Fix | Content | State |
|---|---|---|
| A-R1 | evidence for the reading of the sentence "the Klee and Bonnesen problems" in the report of the Banff workshop 26w5574 | errata E1; sheet |
| A-R2 | even d ≥ 4 is due to Nazarov–Ryabogin–Zvavitch (2013), with equal central sections in addition; new are the odd d | errata E2; sheet |
| A-R3 | sentences of the sheet on openness, best known result and smallest missing step | sheet rewritten |
| A-R4 | the earlier paper calls the question and Lemma U open | applied in version 1.1 of `paper/bonnesen-klee-uniqueness` (22 December 2026, 03:27 PT; `REVISIONS.md` there) |
| B-F1 | credit: Ryabogin–Yaskin (2013), Cor. 2.3 (equal central sections and projections in every dimension) | errata E3; sheet |
| B-R1 | the bodies K₂(c) are pairwise non-congruent (also in the blind reconstruction) | errata E4; sheet |
| B-R2 | d = 4: T′(y₀) = ν(y₀) exactly, so the method cannot work there (re-derived when recording) | errata E5; sheet |
| B-R3 | the hypotheses hold numerically already for d = 3, y₀ = 0.9, ε = 0.05 | not needed on the sheet |

## Exact state of the literature against the printed question
- *Printed question* (survey of Alfonseca, Nazarov, Ryabogin, Yaskin 2023, §7, Problem 2; Nazarov–Ryabogin–Zvavitch 2013, §1): two convex bodies in ℝ³ with M_{K₁} ≡ M_{K₂}, P_{K₁} ≡ P_{K₂} that are not congruent. Answered: yes, there are such bodies. Isometries include reflections, so the statement is stronger than "not by a rigid motion", and it covers the local version "even in a small neighborhood of the unit ball".
- *§6 of the survey* (P137-Q9): "The case of odd dimensions still remains open as far as we know". The question of Bonnesen in odd dimensions is answered. In the catalogue P137-Q9 is restated with A_{K₁} ≡ A_{K₂} in addition; **this stronger version stays open** and is named on the sheet and in the index entry.
- *Known:* d = 2 (bodies of constant width); every even d ≥ 4, d = 4 included, with equal central sections in addition (Nazarov–Ryabogin–Zvavitch, Mathematika 59 (2013), Theorem 2). For even d ≥ 6 Theorem 1 is weaker than this. For central sections and projections alone: every dimension (Ryabogin–Yaskin 2013, Cor. 2.3).
- *Workshop report 26w5574 (2026)* and *Gardner's update of 14 September 2026* call the question resolved; both mean the even dimensions (details in `audit_hostile_A.md`, Section 9). No solution in odd dimensions was found. N109 is not a literature solution.

## New (as far as we can tell)
Theorem 1 for odd d; Theorem 2; for this problem also the method: normal latitudes at the two ends of the maximal section, a functional equation E∘T = νE + (Volterra terms) with a double zero of T(z) − z, and the Nash–Moser theorem.

## Open
1. For odd d: non-congruent bodies with A_{K₁} ≡ A_{K₂} in addition. 2. Pairs with real-analytic boundaries. 3. Bodies with constant M_K and constant P_K (N110); bodies of revolution are excluded there.
Not claimed: explicit bodies; anything for d = 4 by this method.

## Relation to the earlier results on N109 (`targets/bonnesen-klee-uniqueness/`)
They stay true: no zero divisors of B among odd *polynomials*; local uniqueness for support functions of bounded degree; partners of bodies of revolution. Lemma U (no zero divisors among smooth odd functions), called open there, is **false** by Theorem 2, also with one polynomial factor. N110: Lemma V (V_φ constant) is not affected. No sentence on the sheets N110–N114 became outdated (checked 02:48 PT).

Outdated sentences in version 1 of `paper/bonnesen-klee-uniqueness/main.tex` (corrected in version 1.1; lines of version 1): line 59 (abstract: "in odd dimensions it is open, even near the ball"; "which is open"), line 145 ("in odd dimensions the question for such pairs is open"), lines 151–158 (Lemma U [open]), line 478 ("we do not know whether this is possible"), lines 480–482 (Lemma U_m [open]), lines 494 and 499 (case (b) of the conditional proposition has a false hypothesis), line 514 ("Even Lemma U with one polynomial factor is open"), line 527 (last sentence), line 565 ("left open").

## By-products of the blind reconstruction (one check only, not on the sheet)
Theorem 2 holds for every d ≠ 4 and its analogue for d = 4 is false; for d ≥ 5 degree 7 is enough.

## Files changed when recording
`targets/constant-sections-projections/AUDIT.md` (new), `targets/constant-sections-projections/constructor_A.md` (Section 13 appended), `problems/N109-bonnesen-klee-uniqueness-from-maximal-sections-a/problem.tex` and `problem.pdf`, `catalog/openness/D_convex.md` (one line in the block of P073-Q1 / P137-Q2 / P137-Q9). Index entry, log and progress entry were handed to the coordinator.
