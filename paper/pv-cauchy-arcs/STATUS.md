Curated by Paata Ivanisvili

# STATUS: paper/pv-cauchy-arcs, version 2 (problem N054)

Status: DRAFT, paper audit of the new Sections 1.7, 8 and 9 pending. Version 1.1 (final, two paper audits, main.tex md5 51cbe83e0d53ab13c0e8d1c40ba50df6) stays valid; everything from it is in version 2 without a change of a statement or a proof.

"Positive measures on finite unions of arcs with vanishing Cauchy transform". **Version 2**, 30 December 2026, 04:00 PT, 28 pages, amsart, 28 references. Target: `targets/cauchy-transform-zero-4`, supplement.

main.tex md5 d8f6b8c25ccf9396526559e64fafe4b4. Build: three runs of pdflatex, no errors, no undefined references, no overfull boxes.

## Why an addition and not a new paper

The supplement uses all of Section 7 (symmetry, lines, comb, Lemma 7.4) and completes the subject of the paper: Theorem 1.5 describes the solutions that fill finite unions of arcs, Theorem 1.12 those that are only carried by them. A separate paper would repeat about six pages.

## What is new in version 2

| paper | target | printed proof | read by |
|---|---|---|---|
| Section 1.7: Definition 1.11, Theorem 1.12 | Theorem 10 of `constructor_supplement.md` | constructor; statement and uniqueness in (a) corrected after `blind_reconstruction_3.md`, Remark U and Section 4, Step A | hostile audit 2 (VALID WITH FIXES G1 to G3), blind reader 3 (own proof, level 1), integrator |
| Lemma 8.1 (one-sided condition and density) | Lemma S1 | constructor | hostile audit 2, blind reader 3 (own proof), integrator |
| Section 8.2, "Uniqueness" | Theorem 10(a) | integrator, with the idea of blind reader 3 | the integrator only: **please read this part first** |
| Section 8.3 | Theorem 10(b) | constructor, with G2, G3 | as Theorem 1.12 |
| Corollary 1.13, Section 9 | Corollary 11 | constructor | hostile audit 2 (VALID), blind reader 3 (own proof), integrator |

Numbers: 1.1 to 1.10, Sections 2 to 7 and all their equations keep their numbers. Old Sections 1.7 and 1.8 are 1.8 and 1.9. New references: Lehto and Virtanen (1957), Ransford (1995).

## The correction in Theorem 1.12(a)

In the first text, and still after fix G1 of the hostile audit, the property "a line that ends on e at the distance t ends at the level H_e(t) + u_0" was asked for 0 < t < l_e only. Then the uniqueness is false: blind reader 3 has a decorated tree T and another one T*, in which a folded edge is longer by a gap at its end, such that ν_T has all these properties for T*, too, although ν_T and ν_{T*} are different. The property is now asked for t in [0, l_e], with the levels of the ends for t = 0 and t = l_e. The proof has a new step (no folded edge has a piece without charge at one of its ends). Existence, part (b) and the corollary are not affected.

## Points to attack

1. Section 8.2, new step: facts (i) and (ii), and the case of a tip.
2. Section 8.3, Step 5: here the goodness of E is now taken from the new step.
3. Lemma 8.1, Step 3 (comparison in a sector with an opening larger than π).
4. Section 9: E contains no set p⁻¹(I).

Known limits: solutions with infinitely many gaps on analytic arcs that meet are not described; for given arcs with dim N(E) ≥ 2 there is no test (Section 1.8).

The records of version 1.1 (who read what, sources, literature) are in `STATUS_v1.1.md`; the audits are `AUDIT_paper_1.md` and `AUDIT_paper_2.md`; all changes are in `REVISIONS.md`.
