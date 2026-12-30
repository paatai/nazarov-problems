Curated by Paata Ivanisvili

# STATUS: `paper/one-sided-uncertainty-distribution/` (problem N130, third paper)

Status: DRAFT, paper audit pending

**Version 0.9 (draft)**, 29 December 2026, 23:29 PT. "A one-sided uncertainty principle for decay in distribution". 12 pages, 18 references, `amsart`. Target: `targets/one-sided-distribution-4/` (record of the checks: `AUDIT.md` there).

| File | md5 |
|---|---|
| `main.tex` | cf5b91ef9244fdb29a5f2a1a73fc8198 |
| `main.pdf` (contains a time stamp, changes with every build) | c400a58fb95212b8725a6fbbd8bc5887 |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no undefined references, no overfull boxes; auxiliary files removed.

## Why a new paper

The two older papers on N130 (`paper/one-sided-morgan-distribution`, `paper/distributional-uncertainty-tail`) are final. They treat one condition in distribution and the other one pointwise or on a tail, with sharp constants. Here both conditions are in distribution, the method is different, and no proof uses the older papers. They are cited for the comparison only.

## Theorems, and where the proofs come from

| Paper | Name on the sheet | Proof taken from |
|---|---|---|
| Theorem 1.4 (removal), Sections 3 to 5 | Theorem R | the blind reconstruction (`blind_reconstruction_U.md`, md5 d6027d0065b4cc975ff23cc4fca4fcb2), Sections 1 to 4. It is shorter than the constructor's proof: vertical lines in place of sectors and triangles, the function f is not changed during the iteration, and the dense intervals need less |
| Theorem 1.2 (quantitative form), Section 6 | second part of Theorem U | `constructor_A.md` (md5 fe362b783ddf4223a02c07bb01090f82), Section 5, and the remark at the end of its Section 6; the hostile audit confirmed this form (issue I1) |
| Theorem 1.1 (uniqueness) | Theorem U | deduced from Theorem 1.2 (new order; the source goes from Theorem R to Theorem U directly) |
| Corollary 1.3 | Corollary V | (a) `constructor_A.md`, Section 6; (b) issue I2 of the audit, in the form that is invariant under dilations |
| Remark 7.2 (wave packets) | not on the sheet | new here, with proof; the example is in the audit, Section 7 |

## Points that a paper auditor should attack

1. Theorem 2.4: is the corona theorem quoted correctly for functions with values in L²([1,2]), with the bilinear pairing?
2. Proposition 3.1, Steps 3 to 5: the identity on the complement of e_L; (3.4) holds for every z, the good L depend on z; the boundary values of g, F, J; the estimate of u − A on all of the half-line.
3. Lemma 2.3 with a corner at 0, and Lemma 2.2: E sparse from the left at all scales.
4. Section 5: the good points, the choice of x_{i+1}, the number of steps for sets E with infinitely many pieces, (5.3).
5. Section 6: the depth η_k; the case in which a_k or b_k stays bounded; the change from the norm 1 to a general f.
6. Remark 7.2, and the comparison with the literature in Section 1.3.

## Checks so far

- Hostile audit of the source: VALID, no required fix. Blind reconstruction, level 1: all three claims PROVED. See `AUDIT.md`.
- The integrator read both proofs line by line and checked them again while writing. All numerical constants were recomputed.
- No paper audit yet.
