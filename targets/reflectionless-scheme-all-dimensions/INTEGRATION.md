Curated by Paata Ivanisvili

# INTEGRATION — N051, target `reflectionless-scheme-all-dimensions`

29 December 2026, 21:26 PT, by the integrator (the hostile auditor of this target). All files are in the shared folder `integration/n051/` with the same relative paths as in the repository. Nothing was committed or pushed. Starting point: commit 6803ee8d2.

The sheet has the header **partial**. The alternative header is in `integration/n051/header_solved.tex`. A status panel decides between (a1) and (a2). The neutral reasons for both labels and the printed sentence of the source are in `integration/n051/SHEET_READY.txt`.

## (a1) `problems.yaml`: complete new entry N051, version "partial"

Changed fields: `our_status` (new part (1); old text as part (2); "Open" now speaks about the classification), `status_refs` (one label extended, two items added), `papers` (one more), `short_title`, `keywords` (two more), `recorded`, `recorded_commit`. All other fields are copied from the present entry.

```yaml
- id: N051
  slug: flatness-of-ad-regular-reflectionless-measures-f
  title: Flatness of AD-regular reflectionless measures for the \(n\)-Riesz transform (higher-dimensional Jaye–Nazarov scheme)
  area: Nonhomogeneous harmonic analysis, Riesz transforms and rectifiability
  catalog_ids:
  - P091-Q1
  source: 'Jaye–Nazarov, Reflectionless measures and the Mattila-Melnikov-Verdera uniform rectifiability theorem, Klartag, Bo''az (ed.) et al., Geometric aspects of functional analysis. Proceedings of the Israel seminar (GAFA) 2011--2013. Cham: Springer (ISBN 978-3, arXiv:1307.1156'
  source_short: Jaye–Nazarov
  year: 2013
  literature_status: STILL OPEN
  solution_citation: ''
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: (1) The proof scheme. The proof of Jaye and Nazarov is carried over to all integers 1 ≤ n < d. In place of the classification of the reflectionless measures it uses two weaker properties of the n-AD-regular reflectionless measures: such a measure is almost flat somewhere in every ball, at a comparable scale; and it is flat if it is almost flat at all large scales around one point. The result is a new proof that every n-AD-regular measure with bounded n-Riesz transform is uniformly n-rectifiable. This theorem was known (problem N046; for 2 ≤ n ≤ d − 2 from an unrefereed preprint of 2026), and the plan of the proof is that of Tolsa’s theorem on uniform measures (2015). (2) The classification, the key step of the original proof: the answer is yes for n = d − 1, for every d ≥ 3. Every (d − 1)-AD-regular measure on ℝᵈ that is reflectionless for the (d − 1)-Riesz transform is c·ℋᵈ⁻¹ on a hyperplane; the L²(μ) bound in the definition of a good measure is not needed. This answers Question 1.2(b) of Jaye and Nazarov (2019) for s = d − 1 and the Ahlfors regular case of Question 4.10 in Tolsa’s ICM 2026 survey for n = d − 1; by Proposition 3.1 of Jaye and Nazarov (2019) it gives another proof of the theorem of Nazarov, Tolsa and Volberg. For 2 ≤ n ≤ d − 2 let μ be an n-AD-regular reflectionless measure with support G, and let S be the singular set of G (the points near which G is not a C¹ submanifold). We call μ flat if it is c·ℋⁿ on an n-plane. For all these pairs (n, d) μ is flat in each of these cases: one of its blow-downs is close to an n-plane; G lies in an (n+1)-plane; μ(B(x, r))/rⁿ is almost constant on G, in particular if μ is n-uniform; ℋⁿ on G is a stationary varifold (a generalized minimal submanifold), or one connected component of G ∖ S is a closed C² minimal submanifold; G is a locally finite union of n-dimensional convex polyhedra, or a closed C² submanifold with mean curvature in Lⁿ. In general the first variation of the area of G has total variation at least c·rⁿ⁻¹ in every ball B(x, r) with x ∈ S, and if it is finite in an open set U, then ℋⁿ⁻¹(S ∩ U) = 0. Call (n, d) good if d ≤ 11, or min(n, d − n) ≤ 3, or min(n, d − n) = 4 and d ≤ 15, or min(n, d − n) = 5 and d = 12. For good pairs μ is also flat if it is conical, if its potential is bounded below on G by an affine function, or if the boundary modulo 2 of G has locally finite mass; in particular if G is a Lipschitz graph (with any constant), a bi-Lipschitz image of ℝⁿ or a C¹ submanifold. If (n, d) is good and μ is not flat, then S is not empty, S ∩ B has Hausdorff dimension at least n − 1 + α for every ball B centred at a point of S (α > 0 depends only on d, n and the regularity constants), S is not invariant under an (n − 1)-dimensional space of translations along which the potential is affine, and all connected components of G and of S are unbounded. If (n − 1, d − 1) is good, then a conical μ that is not flat is singular exactly at its vertex; this covers the pairs n = 4, d ≥ 16, and (5, 13), (5, 14), (5, 15), (5, 16), (6, 12), (6, 13), (8, 13), (12, 16), which are not good. For all n < d, G has no nonempty compact relatively open piece Z with ℋⁿ⁻¹(Z ∩ S) = 0. For all 2 ≤ n < d, a bounded piece A of G ∖ S has at most C times the measure of any n-chain modulo 2 with the same boundary; in a sharp form, b·μ(A) ≤ ∫_Y |∇u| dℋⁿ for all such chains Y whose support meets G in a null set (u the potential, b the integral of (1 + |y|²)^(−(n+1)/2) over ℝⁿ). For all these pairs μ is also flat if, for some affine function q and some (n+1)-plane, the set {u + q > 0} on this plane is not connected (u the potential); for d = n + 2 it is flat if G is asymptotically contained in a half-space. Tools: improvement of flatness; in codimension one the subharmonic function |∇u|², where u is the potential of μ; in higher codimension a maximum principle for u on (n+1)-dimensional minimal surfaces, chains modulo 2, Green’s formula on G × (0, ∞) for the potential at height s and the function s(|x|² + s²)^(−(n+1)/2), and, for good pairs, the positivity of a quadratic form (problem N041). New as far as we can tell, except that the mechanism of the statement on blow-downs is also in the unrefereed preprint of 2026 that solves problem N046, and that the identity for uniform measures is due to Engelstein and Guillén-Mola (2025). The David–Semmes theorem (N046) does not settle the classification: it gives uniform rectifiability of these measures, not flatness. Open: the classification for 2 ≤ n ≤ d − 2 in general. For good pairs only measures are left for which S ≠ ∅ and, in every ball B centred on S, dim(S ∩ B) ≥ n − 1 + α and the first variation of G is infinite. For all other pairs, that is, min(n, d − n) = 4 and d ≥ 16, min(n, d − n) = 5 and d ≥ 13, min(n, d − n) ≥ 6 (the first one is n = 6, d = 12), the question is open even for Lipschitz graphs and for conical measures.'
  openness_file: catalog/openness/B_riesz.md
  status_refs:
  - label: X. Tolsa, Proc. ICM 2026, Vol. 2 (2026); lists the classification as open for 2 ≤ n ≤ d − 1, also for Ahlfors regular measures
    url: https://doi.org/10.1137/25M1804054
    locator: Question 4.10
  - label: L. Chen, H. Liu, H. Liu, arXiv preprint (2026); special classes, all n
    url: https://arxiv.org/abs/2609.32179
    locator: Thms 1.1–1.3
  - label: 'Riesz transforms and uniform rectifiability in higher codimension, preprint (2026); proves uniform rectifiability for 2 ≤ n ≤ d − 2; implies for every n: flat at infinity ⇒ flat (not stated there)'
    url: https://doi.org/10.83295/x64v-efgw
    locator: Thm 1.3; Thm 6.4, Lemma 3.3
  - label: B. Jaye, F. Nazarov, J. Eur. Math. Soc. 21 (2019); the scheme for all n, if all AD-regular reflectionless measures are flat
    url: https://doi.org/10.4171/jems/844
    locator: Prop. 3.1, Section 7
  - label: X. Tolsa, J. London Math. Soc. 92 (2015); the same plan (flat balls, persistence, counting) for uniform measures
    url: https://doi.org/10.1112/jlms/jdv013
    locator: Sections 3 and 4
  papers:
  - flat-reflectionless-measures
  - reflectionless-higher-codimension
  - reflectionless-first-variation
  - reflectionless-scheme
  target: constant-potential-flat
  progress: partial
  result: partial
  short_title: The Jaye–Nazarov proof of uniform rectifiability works for all n < d; AD-regular reflectionless measures are flat if n = d − 1, and for n ≤ d − 2 in many cases
  keywords:
  - reflectionless measures
  - Riesz transform
  - Ahlfors–David regular measures
  - flat measures
  - codimension one
  - higher codimension
  - improvement of flatness
  - maximum principle on minimal surfaces
  - stationary varifolds
  - David–Semmes problem
  - Lipschitz graphs
  - flat chains modulo 2
  - uniform rectifiability
  - bilateral weak geometric lemma
  recorded: TO BE SET BY THE COORDINATOR
  recorded_commit: TO BE SET BY THE COORDINATOR
```

## (a2) Version "solved": the fields that differ from (a1)

`progress: full`, `result: solved`, `target: reflectionless-scheme-all-dimensions`, and

```yaml
our_status: 'verified (passed hostile audit and blind reconstruction) — solved for all integers 1 ≤ n < d: the source asks for a generalization of its proof to higher dimensions, which would answer the problem of David and Semmes. Such a generalization is given. In place of the classification of the reflectionless measures it uses two weaker properties of the n-AD-regular reflectionless measures: such a measure is almost flat somewhere in every ball, at a comparable scale; and it is flat if it is almost flat at all large scales around one point. The result is a new proof that every n-AD-regular measure with bounded n-Riesz transform is uniformly n-rectifiable. This theorem was known (problem N046; for 2 ≤ n ≤ d − 2 from an unrefereed preprint of 2026), and the plan of the proof is that of Tolsa’s theorem on uniform measures (2015). The classification, the key step of the original proof, is a stronger statement and is not needed for this. It is open in general for 2 ≤ n ≤ d − 2 (problem N052). What this project knows about it: the answer is yes for n = d − 1, for every d ≥ 3. Every (d − 1)-AD-regular measure on ℝᵈ that is reflectionless for the (d − 1)-Riesz transform is c·ℋᵈ⁻¹ on a hyperplane; the L²(μ) bound in the definition of a good measure is not needed. This answers Question 1.2(b) of Jaye and Nazarov (2019) for s = d − 1 and the Ahlfors regular case of Question 4.10 in Tolsa’s ICM 2026 survey for n = d − 1; by Proposition 3.1 of Jaye and Nazarov (2019) it gives another proof of the theorem of Nazarov, Tolsa and Volberg. For 2 ≤ n ≤ d − 2 let μ be an n-AD-regular reflectionless measure with support G, and let S be the singular set of G (the points near which G is not a C¹ submanifold). We call μ flat if it is c·ℋⁿ on an n-plane. For all these pairs (n, d) μ is flat in each of these cases: one of its blow-downs is close to an n-plane; G lies in an (n+1)-plane; μ(B(x, r))/rⁿ is almost constant on G, in particular if μ is n-uniform; ℋⁿ on G is a stationary varifold (a generalized minimal submanifold), or one connected component of G ∖ S is a closed C² minimal submanifold; G is a locally finite union of n-dimensional convex polyhedra, or a closed C² submanifold with mean curvature in Lⁿ. In general the first variation of the area of G has total variation at least c·rⁿ⁻¹ in every ball B(x, r) with x ∈ S, and if it is finite in an open set U, then ℋⁿ⁻¹(S ∩ U) = 0. Call (n, d) good if d ≤ 11, or min(n, d − n) ≤ 3, or min(n, d − n) = 4 and d ≤ 15, or min(n, d − n) = 5 and d = 12. For good pairs μ is also flat if it is conical, if its potential is bounded below on G by an affine function, or if the boundary modulo 2 of G has locally finite mass; in particular if G is a Lipschitz graph (with any constant), a bi-Lipschitz image of ℝⁿ or a C¹ submanifold. If (n, d) is good and μ is not flat, then S is not empty, S ∩ B has Hausdorff dimension at least n − 1 + α for every ball B centred at a point of S (α > 0 depends only on d, n and the regularity constants), S is not invariant under an (n − 1)-dimensional space of translations along which the potential is affine, and all connected components of G and of S are unbounded. If (n − 1, d − 1) is good, then a conical μ that is not flat is singular exactly at its vertex; this covers the pairs n = 4, d ≥ 16, and (5, 13), (5, 14), (5, 15), (5, 16), (6, 12), (6, 13), (8, 13), (12, 16), which are not good. For all n < d, G has no nonempty compact relatively open piece Z with ℋⁿ⁻¹(Z ∩ S) = 0. For all 2 ≤ n < d, a bounded piece A of G ∖ S has at most C times the measure of any n-chain modulo 2 with the same boundary; in a sharp form, b·μ(A) ≤ ∫_Y |∇u| dℋⁿ for all such chains Y whose support meets G in a null set (u the potential, b the integral of (1 + |y|²)^(−(n+1)/2) over ℝⁿ). For all these pairs μ is also flat if, for some affine function q and some (n+1)-plane, the set {u + q > 0} on this plane is not connected (u the potential); for d = n + 2 it is flat if G is asymptotically contained in a half-space. Tools: improvement of flatness; in codimension one the subharmonic function |∇u|², where u is the potential of μ; in higher codimension a maximum principle for u on (n+1)-dimensional minimal surfaces, chains modulo 2, Green’s formula on G × (0, ∞) for the potential at height s and the function s(|x|² + s²)^(−(n+1)/2), and, for good pairs, the positivity of a quadratic form (problem N041). New as far as we can tell, except that the mechanism of the statement on blow-downs is also in the unrefereed preprint of 2026 that solves problem N046, and that the identity for uniform measures is due to Engelstein and Guillén-Mola (2025). The David–Semmes theorem (N046) does not settle the classification: it gives uniform rectifiability of these measures, not flatness. Open: the classification for 2 ≤ n ≤ d − 2 in general. For good pairs only measures are left for which S ≠ ∅ and, in every ball B centred on S, dim(S ∩ B) ≥ n − 1 + α and the first variation of G is infinite. For all other pairs, that is, min(n, d − n) = 4 and d ≥ 16, min(n, d − n) = 5 and d ≥ 13, min(n, d − n) ≥ 6 (the first one is n = 6, d = 12), the question is open even for Lipschitz graphs and for conical measures.'
short_title: The Jaye–Nazarov proof that a bounded Riesz transform implies uniform rectifiability, generalized to all dimensions n < d
progress: full
result: solved
target: reflectionless-scheme-all-dimensions
```

If this version is chosen, the classification for 2 ≤ n ≤ d-2 must stay visible as an open problem: N052 contains it. `literature_status` stays STILL OPEN in both versions. (The theorem itself is solved in the literature, see N046; the generalization of the proof was not found there.)

## (b) `catalog/openness/B_riesz.md`, block P091-Q1 (N051): one new line at the end

- 2026-12-29, 21:26 PT: status unchanged (STILL OPEN). **The proof scheme of the source works for all \(1\le n<d\) without the classification, by this project** (hostile audit and blind reconstruction VALID; sheet N051, Theorem S, `targets/reflectionless-scheme-all-dimensions/AUDIT.md`). Two properties of the \(n\)-AD-regular reflectionless measures are enough: they are almost flat somewhere in every ball at a comparable scale, and they are flat if they are almost flat at all large scales around one point. With them the scheme gives a new proof that every \(n\)-AD-regular measure with bounded \(n\)-Riesz transform is uniformly rectifiable. That theorem was known (P082-Q1, N046). Jaye and Nazarov (2019, Prop. 3.1, Section 7) had carried out the scheme for all \(n\) under the assumption that all these measures are flat. Open: this classification for \(2\le n\le d-2\).

## (c) Files, new or changed (all in `integration/n051/`)

| File | New or changed |
|---|---|
| `problems/N051-flatness-of-ad-regular-reflectionless-measures-f/problem.tex`, `problem.pdf` | changed (header, Section 1 one sentence, Section 3: new first subsection with Theorem S, "What remains open", audit records, papers, two references) |
| `paper/reflectionless-scheme/main.tex`, `main.pdf`, `STATUS.md` | new, DRAFT, paper audit pending |
| `targets/reflectionless-scheme-all-dimensions/AUDIT.md`, `INTEGRATION.md` | new |
| `targets/reflectionless-scheme-all-dimensions/constructor_S.md`, `constructor_S_v1.md`, `blind_statements_S.md` | new, unchanged copies from the exchange folder |
| `targets/reflectionless-scheme-all-dimensions/audit_hostile_S.md`, `blind_reconstruction_S.md` | new, unchanged copies of `n051_audit_hostile.md` and `n051_blind_reconstruction.md` |

Only for the coordinator, not for the repository: `STARTED.txt`, `SHEET_READY.txt`, `header_solved.tex`, `DONE.txt`.

The theorem numbers 1 to 7 of the old sheet did not change. The new theorem is called Theorem S.

## (d) Not done, and points to decide

1. The paper has had no independent audit. The points where an auditor should look first are listed in its `STATUS.md`. The sheet calls the paper "draft, paper audit pending"; this has to be changed after the audit (sheet, last part of Section 3).
2. The book of David and Semmes (1993) was not at hand. Its Theorem 2.4 of Part I is quoted after other sources; the statement on the dependence of the constants is quoted as it is in the literature.
3. `problems.yaml`, `catalog/openness/*`, `README.md`, `REPORT.md`, `OPEN_STATUS.md`, `PROGRESS.md`, `STATE.md` were not touched.
4. Optional, for the sheet N046 (solved in the literature), section "Our progress", one sentence at the end: "A further proof for all $1\le n<d$, by the scheme of Jaye and Nazarov, is on the sheet of problem N051 (Theorem~S); it rests on the theorem of this project that a regular reflectionless measure is flat if one of its blow-downs is close to an $n$-plane." This is not in the files of this folder.
5. N052 (classification for all measures) does not change. N050 and N037 (measures without a lower bound) are not covered, because (F1) and (F2) use the lower bound.

## Decision (29 December 2026, 9:45 PM PT)

Version "partial" of part (a1) is used (panel D, E, F: 3 to 0). Part (a2) is not used.
