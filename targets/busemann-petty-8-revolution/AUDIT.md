Curated by Paata Ivanisvili

# AUDIT — target `busemann-petty-8-revolution` (N113, N112 and N108; sixteenth pass; 21 December 2026, PT)

## Constructor A (delivered 15:25 PT)
`constructor_A.md` (md5 8e4e617cfaf0bf1b299a56ed875a35aa at 15:55 PT); `code_A/` (evidence, unless the report says otherwise).

Bodies of revolution that solve the eighth or the fifth Busemann–Petty problem are ellipsoids in every dimension n ≥ 3; strictly convex bodies of revolution with Π²K = cK are ellipsoids; a necessary volume inequality for all solutions of the eighth problem; bodies with O(p)×O(q) symmetry.

**Launched 15:20–15:30 PT:** hostile audit A (bc-e56e3dc3) and blind reconstruction A at level 1 (bc-4775bb2a; claims in `blind_statements_A.md`). Nothing is recorded before both have passed.

## Hostile audit A (bc-e56e3dc3; 16:05 PT; `audit_hostile_A.md`, md5 becdcdf061fe8b3af8f7cda415a13f06)
**Theorems 1–3 and the volume inequality VALID**; corrections of wording and credits. The volume inequality is known in substance (Lutwak 1986, Ivaki 2020). Addition A1 (circular cylinders are the only solutions of revolution of Π²K = cK that are not strictly convex, in every dimension). An addendum on the stronger statements of the blind reconstruction is being written.

## Blind reconstruction A, level 1 (bc-4775bb2a; `blind_reconstruction_A.md`, md5 edc89ce1812eef653e8ccadf9e734339)
**All statements VALID, with shorter independent proofs and stronger conclusions:** the eighth problem for all O(p) × O(q)-invariant bodies, p + q = n ≥ 3; the fifth problem for the same bodies without smoothness; the cylinder part for Π² in every dimension (a second, independent proof of A1).

## Coordinator's verdict (16:12 PT)
**VERIFIED** for N113 (items (i) and (ii)) and for N108 (item (ix)); both are recorded as partial. The proof of (i) on the sheet of N113 is the one of the blind reconstruction, checked line by line by the coordinator. The version of the fifth problem (N112) for O(p) × O(q)-invariant bodies *without smoothness* waits for the auditor's addendum; N112 is not changed yet.

## Addendum of the hostile audit (bc-e56e3dc3; 16:20 PT; `audit_hostile_A.md`, md5 05c24e80e6c7c0c1085d33e413abe46a)
**VALID:** the fifth problem for all O(p) × O(q)-invariant bodies, p + q = n ≥ 3, without any smoothness assumption (Theorem B of the blind reconstruction, checked step by step), and the cylinder part for Π² in every dimension. For q = 1 there are two independent proofs; for p, q ≥ 2 there is one proof without smoothness (blind reconstruction) with this check, and a second one for C² bodies of positive curvature (constructor).

## Coordinator's verdict on N112 (16:25 PT)
**VERIFIED.** N112, item (viii), is recorded as partial: in every dimension n ≥ 3 every solution of the fifth problem that is a body of revolution, or that is invariant under O(p) × O(q), p + q = n, is an ellipsoid. The coordinator read the proof line by line; the text on the sheet follows it.

**Note (22 December 2026, 16:54 PT), credit.** The statements on Problems 5 and 8 for bodies invariant under O(p) × O(q) are contained in earlier proposed proofs of A. Vázquez (public repository https://github.com/aadrianvv/kiwi-math-slopdrop, 14 December 2026, folder `busemann-petty-fifth-two-blocks`: `PROOF.md`, `MANY-BLOCKS.md`, `EIGHTH.md`, commits d39f729cd, d24e99054, 41c167b86), which allow every product of groups O(d_i) of which at most two have d_i < 3. Unrefereed; not checked by this project; known here only since 22 December. The theorem on Π²K = cK for bodies of revolution is not in these texts.

## Dated note, 2026-12-30 05:37 PT
Problem 5 of Busemann and Petty is solved in the literature for every n ≥ 3: S. Shao, arXiv:2612.41854v1 (submitted on 24 December 2026, 23:00 PT; unrefereed; computer-assisted), Theorem 1.1. Two readers of this project checked the proof independently, repaired one wrong constant (90 ≤ n ≤ 164) and, because the data of the computer tests are not public, the project proved n = 3, 4 and n ≥ 14 again with own certificates (`catalog/recheck/deep_check_N112_A.md`, `catalog/recheck/deep_check_N112_B.md`, `catalog/recheck/code_deep_check_N112_A/`). The result of this record on Problem 5 (solutions that are bodies of revolution or invariant under O(p) × O(q); 21 December) is earlier than that preprint, with another proof, and stays valid. N112 is now listed as solved in the literature.
