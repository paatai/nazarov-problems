Curated by Paata Ivanisvili

# INTEGRATION: targets `centres-planar-table`, `centres-table-complete`, `centres-planar-mean-width`, `centres-all-dimensions` (problem N121), 30 December 2026

*Later (30 December 2026, version 4 of the sheet):* Theorems 6 and 7 of `constructor_A.md` are entered in the sheet as Theorem F(b) for d = 10, 11 and Theorem H(d), in Table 2 and in the list of open entries. They are in the paper `centres-circumcentre-high-dimensions` (final, version 1.0; Theorem 7 there as Theorem 4). Theorems 8 and 9 are entered as Theorem J and Theorem F(b) for all d ≥ 8 (part 2 of version 4), and as Theorems 3 and 1 of the paper.

This file replaces the INTEGRATION.md of version 1. Base of all texts: sheet `problem.tex` md5 507ef6e41a076e465c6183c1d46aa046 in the repository.

## (a) Fields in `problems.yaml`, block N121

`literature_status` (PARTIALLY SOLVED), `status_refs`, `progress: partial`, `result: partial` stay.
- `our_status`, `short_title`: from `work/yaml_v2_H.txt` (in the folder of this package). It contains all results of the sheet, with Theorem H.
- `papers`: add `centres-planar-table` (final) and `centres-higher-dimensions` (draft).
- `target`: `centres-all-dimensions` (or leave the old one).
- `keywords`: add `planar convex bodies`, `catenary`, `elastica`, `Steinhagen theorem`, `Steiner centre`.

## (b) Line for `catalog/openness/D_convex.md`, block P139-Q3

```
- 2026-12-30, N121: status unchanged (PARTIALLY SOLVED in the literature). New own results on the sheet (Theorems B(b) for d = 3, B(f), E, F, G, H; `targets/centres-planar-table/AUDIT.md`, `targets/centres-table-complete/AUDIT.md`, `targets/centres-all-dimensions/AUDIT.md`). The table for the plane is complete: ten pairs of the five centres (centroid g, boundary centroid b, Steiner point s, incentre i, circumcentre o), four sizes (directional width, diameter, mean width, R). For d ≥ 3 the mean width is complete except s, o (all d) and b, o (3 ≤ d ≤ 11); new are s, b for all d ≥ 3 with the constant (d−2)/(2dγ_d), b, o for d ≥ 12 with the same constant, and g, o for d = 3 (1/2). Relative to R and the diameter s, i is settled for 3 ≤ d ≤ 7. The sharp bound for max |s−x|/R over the points x of K is found in every dimension; for d = 3 this confirms a conjecture of S. Durocher (Ph.D. thesis, University of British Columbia 2006, Conjecture 4.23). For s, o and the mean width R² + |s−o|² < (w̄/(2γ_d))² in every dimension. Nothing on these cases was found in the literature. Still open, only for d ≥ 3: relative to the diameter g, o (d ≥ 4), s, i (d ≥ 8), and b, o; s, g; s, b; s, o; relative to R s, i (d ≥ 8), and b, o; s, g; s, b; s, o; relative to the mean width s, o and, for 3 ≤ d ≤ 11, b, o.
```

## (c) Other places

1. `targets/centroid-circumcentre-2/AUDIT.md`, line 93, says that there is no source for "Conjecture 4.23". This is not right: the full text of Durocher's thesis (DOI 10.14288/1.0051487) has after Theorem 4.22: "The lower bound from Thm. 4.22 is conjectured to be tight. Conjecture 4.23. The three-dimensional Steiner centre has eccentricity (405+51√17)/512 ≈ 1.2017." (read by the integrator, 30 December 2026). Proposed addition to that line: "(30 December 2026: withdrawn; Conjecture 4.23 is in the full text of the thesis. It is proved now, see sheet N121, Theorem G(a).)"
2. `paper/centres-of-convex-bodies` and `paper/centers-mean-width` are final. Their lists of open questions name some of the cases that are settled now. If a new version is made for another reason, add: "(Added on 30 December 2026: see the papers `centres-planar-table` and `centres-higher-dimensions`.)" No diff is proposed.
3. Sheet N119 (the two centroids) does not change.
4. `README.md`, `REPORT.md`, `OPEN_STATUS.md`, `PROGRESS.md`, `STATE.md`: coordinator. Line for `PROGRESS.md` on the planar paper: see `merge/centres-planar-table/CHANGES.md`.

## (d) Files

- Sheet: `problems/N121-other-size-functionals-and-other-pairs-of-center/problem.tex`, `problem.pdf`.
- Papers: `paper/centres-planar-table` (final, from the merge) and `paper/centres-higher-dimensions` (draft, `STATUS.md` there).
- Target folders: texts, reports, small programs and short outputs, `AUDIT.md`. Long lists of boxes and exploratory programs were left out.
- md5 sums of all files: `DONE.txt`.

## (e) Not done, points to watch

- All checks are finished; no "% CHECKS" marks are left on the sheet.
- The paper `centres-higher-dimensions` is a draft; paper audits are needed. Its Theorem 5(b) is proved as in one of the blind reconstructions (shorter than the proof in `constructor_A.md`).
- All programs of the paper were run again completely for this package, with the same results (`paper/centres-higher-dimensions/STATUS.md`).
- Version 5 of the sheet: Theorem 10 (text T10) is entered in Theorem F(b), which now holds for d ≥ 7. It is not in a paper yet.
- A later version of `constructor_A.md` (md5 124ccdd2f9cb6c589df861687881504b, 30 December 2026, 09:39 PT) is not in this folder. Its new parts have not been checked by anybody: Proposition 11.3 (better upper bounds for b, o relative to the mean width for d = 4, 5, 6), Section 12 (Lemma 12.1, Proposition 12.2 and Remark 1: bounds for b and g by projection to a plane). Also unchecked are Sections 9.6 and 10 of the version in this folder.
