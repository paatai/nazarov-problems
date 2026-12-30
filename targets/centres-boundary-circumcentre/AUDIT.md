Curated by Paata Ivanisvili

# AUDIT: target `centres-boundary-circumcentre` (problem N121, dimensions d ≥ 3; 30 December 2026, times PT)

**Subject.** The centroid b of the boundary and the circumcentre o of a convex body K ⊂ ℝ^d, relative to the circumradius R and to the diameter. β_d = sup |b−o|/R and β′_d = sup |b−o|/diam K (B_d and Δ_d in the text of the constructor); c_n is the sharp constant for the centroid and the circumcentre in ℝⁿ.

## Claims and verdicts

| Claim | Statement | Hostile audit (`audit_hostile.md`, 03:51 PT) | Blind reconstruction (`blind_reconstruction.md`, 04:06 PT) |
|---|---|---|---|
| Theorem 1 | β_d > c_{d−1} for every d ≥ 3, and β_d is attained by a convex body | VALID (with Lemma 1.1) | PROVED, level 1 (Claim 1) |
| Theorem 2 | β_d ≤ (d²−d+√(2d))/(d²+1); so d(1−β_d) → 1 | VALID; Lemma 2.1 with a fix of two lines (F1, non-smooth bodies) | PROVED, level 1 (Claim 2) |
| Theorem 3 | β′_d = (1/√2)(1−4/d)+O(d^(−3/2)); nearly extremal bodies have diam K = √2(1+(1+o(1))/d)R and at least (½−o(1))d contact points; for d = 3, 4 β′_d is attained and > ½c_{d−1} | VALID | PROVED, level 1 (Claim 3) |
| Theorem 4 | structure of the bodies with \|b−o\| = β_d R | VALID | PROVED, level 1 (Claim 4) |
| Section 5 | numerical values, no proof (β₃ ≈ 0.527, …) | own optimisation 0.5268 for d = 3, in agreement | explicit bodies: 0.525 (d = 3), 0.642 (d = 4) |

The exact constants stay open. All proofs are without a computer, except that Theorem 3 for d = 4 uses Δ_3 = ½c_3 (target `centroid-circumcentre-diameter`, with a rigorous computation).

## A better upper bound

After these checks the constructor found β_d < d/(d+1) for every d ≥ 2 (second text, `constructor_A2.md`, md5 9a4303f6282060001a975897736a12bc, 04:22 PT, Theorem 5). It is stronger than Theorem 2 and than 1−1/(2d) for every d, and its proof has five lines (the field ½(1−|x|²)x in the divergence inequality). The integrator read and derived it; it is Theorem 2 of the paper and Theorem I(a) of the sheet, with the complete proof in both places. Both checks of the second text are finished (05:19 PT): Theorem 5 is VALID (hostile audit) and PROVED, level 1 (blind reconstruction), and so is its Theorem 6 (the second term, β_d = 1−1/d−((9/8)^(1/3)+o(1))d^(−4/3)). Theorem 6 is not in version 1.0 of the paper.

## The second text (`constructor_A2.md`)

| Claim | Statement | Hostile audit (05:19 PT) | Blind reconstruction (06:00 PT) |
|---|---|---|---|
| Theorem 5 | \|b−o\| < (d/(d+1)) R for every d ≥ 2; with Jung's theorem \|b−o\| < (1/√2)(d/(d+1))^(3/2) diam K | VALID | PROVED, level 1 (Claim 5) |
| Theorem 6 | β_d = 1−1/d−((9/8)^(1/3)+o(1)) d^(−4/3) as d → ∞; c_{d−1}, the value of thin cylinders, has the same expansion | VALID | PROVED, level 1 (Claim 6) |
| Lemma 2 | a lemma on the projection of a random vector to the intersection of half-spaces, used for Theorem 6 | VALID | PROVED, level 1 (Claim 7) |

The reports are in the folder `../centres-all-dimensions`: `audit_hostile_T67_BO2.md` (Sections 1, 2) and `blind_reconstruction_T67_BO2.md` (Sections 1 to 3). No computer is used. Theorem 6 is on the sheet since version 4 (Theorem I(a)). It says that thin cylinders over the extremal bodies of the pair centroid, circumcentre in ℝ^(d−1), which are never optimal, are optimal up to o(d^(−4/3)). The value of β_d is not known for any d ≥ 3. The auditor's additional remark is F8 in `ERRATA.md`.

## Which proofs the paper uses

`paper/centres-two-distances`, Sections 3 to 6.

| Step | Source |
|---|---|
| divergence inequality on ∂K (Lemma 3.1) | blind reader, Lemma T |
| bodies that become flat (Lemma 3.2) | *new, by the integrator:* b is a mean of centroids of projections (Cauchy's formula); 15 lines in place of Lemma 1.1 of the constructor or Lemma D of the blind reader |
| β_d > c_{d−1}: wedges | the same proof in both reports |
| Remark 4.1: β₃ > 0.525, β₄ > 0.642, β₅ > 0.715, β₆ > 0.765 | formula (1.1) of the blind reader, evaluated by the integrator in ball arithmetic (`code/wedge.py`) |
| Theorem 3(a), (b) | vector field of the blind reader; *simplified by the integrator:* only contact points with small ⟨p_j,v⟩ (idea of the constructor), no truncation of the quadratic functions, no moment estimates. The integrator compared the divergence formula with finite differences at 200 random points |
| Theorem 4(a), (b) | constructor (identity (4.2) for the cut) |
| Theorem 4(c) | blind reader |
| remark on spherical parts, ⟨x,v⟩ ≥ (d−1)β_d/d | hostile auditor, 7.4 |

The two new variants were derived again in two independent paper audits (30 December 2026) and are correct. The older proofs are in this folder.

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | b837fbd374aa1eab6beca6daab2be2e1 | the audited text (03:36 PT) |
| `ERRATA.md` | cd9a111725725de844bb877bfd8dfa76 | corrections required by the audits (both texts) |
| `constructor_A2.md` | 9a4303f6282060001a975897736a12bc | the second text (04:22 PT), Theorems 5 and 6 |
| `blind_statements_A2.md` | 88032f3187fc75c8b6603c163a49c753 | its statements, input of the blind reader |
| `../centres-all-dimensions/audit_hostile_T67_BO2.md` | d894bbbf31c43b56016d7a54c06831f0 | hostile audit of the second text (Sections 1, 2) |
| `../centres-all-dimensions/blind_reconstruction_T67_BO2.md` | 3d3afa4d5621e20ecebc5a8ecbe69fdf | blind reconstruction of the second text (Sections 1 to 3) |
| `blind_statements_A.md` | 6178ec9e8d8e888d17021a6bc404a8e1 | statements, input of the blind reader |
| `code/` | | numerical experiments of the constructor for Section 5 (no part of a proof) |
| `audit_hostile.md` | 82cd8898491835493e5c67d3ca0bbb5d | hostile audit; programs with outputs in `code_audit/` |
| `blind_reconstruction.md` | 55385d002e00db2e26bec0f8b7401b79 | blind reconstruction; program in `code_blind/` |

## Where it is used

Sheet N121, versions 3 and 4: Theorem I, Table 2 (row c(∂K), o), and the list of open entries. No entry of the table is closed by this target; the bounds for three entries are better, and the constants for R and the diameter are known up to lower order terms.

## Credits

Yu. G. Dutkevich 1976, P. R. Scott 1989, H. G. Eggleston 1969 (centroid and circumcentre in the plane); Minkowski and Radon (the analogue of d/(d+1) for the centroid); Jung; R. Schneider's book (support measures). The auditor found no earlier result on b and o for d ≥ 3 (short search, 30 December 2026).

## Recorded

30 December 2026, 04:58 PT. Published in commit 9614eba4a (04:54 PT). Entered: `problems.yaml` (N121; its target stays `centres-all-dimensions`), `catalog/openness/D_convex.md` (P139-Q3), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N121 stays **partial**; no count changed.

30 December 2026, 06:41 PT. Version 4 of the sheet, part 1, was published in commit 588de7cc8 (06:35 PT). Entered: `problems.yaml` (N121, `our_status`), `catalog/openness/D_convex.md` (P139-Q3), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N121 stays **partial**; no count changed.
