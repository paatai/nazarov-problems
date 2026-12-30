Curated by Paata Ivanisvili

# INTEGRATION of N060, version 2 (R4: symmetric measures; R5: minimizers; R6: no symmetry)

Integrator's record, 30 December 2026 (PT). Base: the working branch, commit ef30cee9b; sheet md5 e42e949d7ea23245e6203898e20e97c0. Nothing was committed. The label of N060 stays **partial** here; see part (f).

## (a) `problems.yaml`, entry N060: fields that change

Written against the entry at commit 2638daa35 (md5 of the block from "id: N060" to the line before "id: N061": 4e399e78e59a81f379b90ff91e9de030), in which the changes of the two merges are already made. The new `our_status` replaces the old one completely.

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: the reflectionless measures for R^s, s ∈ (d−1, d), are much richer than the three examples of the source (Lebesgue measure, one hyperplane, equally spaced hyperplanes), which the source lists without conjecturing that the list is complete. Described completely: the measures with a (d−1)-dimensional symmetry group, by their ordered masses (1), (2), and the local minimizers of the energy (3). Not described: all other measures; they form an infinite-dimensional set (4). (1) Hyperplanes: the measures that are invariant under all translations parallel to a hyperplane are the products m_{d−1} ⊗ ν, and ν is reflectionless on the line for the kernel sign(t)|t|^(−β), β = s − d + 1. Up to increasing affine maps the nonzero ν are the single atoms and exactly one measure for each mass structure on each of the mass axes (0, ∞), (−∞, 0), ℝ. The mass structure says which masses are atoms, in which order, and how much non-atomic mass lies between them; every mass structure occurs, also with accumulating atoms. Periodic masses force periodic positions; with equal weights there are, up to similarity, exactly three locally finite families of hyperplanes. (2) Spheres and cylinders: the rotation-invariant reflectionless measures on ℝ^d, d ≥ 2, are described in the same way: for every mass structure on (0, ∞) there is exactly one, up to dilations, and none has finite mass. In particular, positive masses w_0, w_1, … on concentric spheres can be put in equilibrium if and only if their sum is infinite, and the radii are unique up to a common factor. Every reflectionless measure that is invariant under a connected Lie group of isometries with an orbit of dimension d−1 is, up to a rigid motion, of the form (1) or a product of a measure on ℝ^m as in (2), 2 ≤ m ≤ d, with m_{d−m}. (3) Reflectionless measures are the critical points of a renormalized Riesz energy under displacements. Its only nonzero diffuse local minimizers with restricted growth are, up to rigid motions and positive factors, m_d and (x_d)_+^(β/2) m_d. (4) Measures without a (d−1)-dimensional symmetry group, for every s: measures on infinitely many undulated layers that are invariant under no one-parameter group of rigid motions, in every dimension d ≥ 2, with infinitely many free masses; no countable list of families that depend in a locally Lipschitz way on finitely many parameters contains them, and the ordered masses do not determine them; undulated layers near the equally spaced hyperplanes; for every m ≥ 2 a measure dist(x, E)^a on m hyperplanes through a common (d−2)-plane E with equal angles; for two orthogonal hyperplanes one can take a < 1, and a = s − d + 1 for exactly one s. (5) Structure of every reflectionless ν in (1): each atom is an isolated point of the support, the non-atomic part has a density, every bounded gap of the support has an atom at an endpoint; full support forces ν = c dt; on a half-line mass o(R^(1+β/2)) in [0, R] forces a single atom. (6) Continuous fields, for all measures: if the field of a reflectionless μ ≠ 0 is continuous and bounded, then μ = c m_d; if it satisfies a growth condition, or if μ is homogeneous, then μ is c m_d or the half-space measure in (3). (7) Every nonzero reflectionless measure has infinite Wolff energy. New as far as we can tell. Classical ingredients: the uniform boundary Harnack principle (Bogdan, Kulczycki, Kwaśnicki 2008); convexity in obstacle problems by the extension to ℝ^(d+1) (Caffarelli, Salsa, Silvestre 2008); one-dimensional energies are convex along monotone maps (McCann); comparison of forces at an extremal gap (Georgakopoulos–Kolountzakis 2017); hypersurfaces with constant principal curvatures (Levi-Civita, Segre); bifurcation from a simple eigenvalue for nonlocal equations (Cabré, Fall, Solà-Morales, Weth 2018). Open: a description of the measures in (4); whether the measures with given ordered masses can form an infinite-dimensional set; whether full support forces Lebesgue measure without symmetry and with a discontinuous field; whether a measure supported in a slab lives on one hyperplane; formulas for the positions in (1), (2). Item (1) is in the paper reflectionless-mass-structures, undulated layers with finitely many parameters and crossing hyperplanes are in reflectionless-undulated-layers (both final, passed two independent paper audits), items (2), (3) and the first family of (4) are in reflectionless-symmetry (draft, paper audits pending); the case a = s − d + 1 and item (7) are in reflectionless-all-dimensions'
  short_title: 'Reflectionless measures, Riesz transform of codimension below one: those with a (d−1)-dimensional symmetry group are described by ordered masses, the energy minimizers are two; the others are an infinite-dimensional set'
  papers:
  - reflectionless-products
  - reflectionless-all-dimensions
  - reflectionless-mass-structures
  - reflectionless-undulated-layers
  - reflectionless-symmetry
```

Add to `status_refs` (none of them treats the question):

```yaml
  - label: 'D. Balagué, J. A. Carrillo, T. Laurent, G. Raoul, Phys. D 260 (2013) — equilibria on finitely many concentric spheres for repulsive-attractive forces (related)'
    url: https://arxiv.org/abs/1109.5258
  - label: 'B. Segre, Atti Accad. Naz. Lincei Rend. 27 (1938), and T. Levi-Civita, ibid. 26 (1937) — hypersurfaces with constant principal curvatures (used for the symmetry groups); survey: T. E. Cecil, SIGMA 4 (2008)'
    url: https://arxiv.org/abs/0809.1433
  - label: 'L. A. Caffarelli, S. Salsa, L. Silvestre, Invent. Math. 171 (2008) — convexity in the obstacle problem for the fractional Laplacian (method for the minimizers)'
    url: https://doi.org/10.1007/s00222-007-0086-6
```

Add to `keywords`: coaxial cylinders; symmetry groups; energy minimizers; obstacle problem; measures without symmetry; Hilbert cube. `target`, `progress`, `result`, `literature_status` do not change.

## (b) `catalog/openness/B_riesz.md`: one line, below the line of 2026-12-30, 00:45 PT, in the block of N060

- 2026-12-30, 02:45 PT: status unchanged (STILL OPEN). **Three more results by this project** (hostile audits and blind reconstructions VALID; `targets/reflectionless-full-description/AUDIT.md`, part 2; sheet N060, items (38)–(40)). (1) The reflectionless measures that are invariant under a connected Lie group of isometries with an orbit of dimension \(d-1\) are described by their ordered masses; new are concentric spheres and coaxial cylinders: all masses with infinite sum occur and determine the radii up to a factor. (2) Reflectionless measures are the critical points of a renormalized Riesz energy; its local minimizers are only \(c\,m_d\) and \(c\,(x_d)_+^{(s-d+1)/2}m_d\), up to rigid motions. (3) For every \(d\ge2\) and \(s\in(d-1,d)\) there are reflectionless measures without any one-parameter symmetry group. They form an infinite-dimensional set (modulo rigid motions it contains a Hilbert cube), and their ordered masses do not determine them. So the question whether the three examples of the source are all measures has the answer no in a strong sense, and a description of the measures without symmetry is open. *From the final paper `reflectionless-undulated-layers` (Remark 8.6):* on two orthogonal hyperplanes one can take \(a<1\) in \(\operatorname{dist}(x,E)^a\mathcal H^{d-1}\); so for every \(s\in(d-1,d)\) there are reflectionless measures with \(\mu(B(0,R))\) comparable to \(R^\gamma\), \(\gamma\in(d-1,d)\).

## (c) `PROGRESS.md`, `catalog/recheck/LOG.md`, `STATE.md`

`PROGRESS.md`, new last line (write the time of the commit):

- 2026-12-30 HH:MM PT — **N060 (stays partial): symmetric measures, minimizers, and measures without symmetry.** For d − 1 < s < d the reflectionless measures with a (d−1)-dimensional symmetry group are described completely by their ordered masses (hyperplanes before; now also concentric spheres and coaxial cylinders). The local minimizers of the renormalized energy are only the Lebesgue measure and one density on a half-space. For every d ≥ 2 and every s there are reflectionless measures without any continuous symmetry; they form an infinite-dimensional set, and the ordered masses do not determine them. Hostile audits and blind reconstructions VALID. Open: a description of the measures without symmetry. Sheet N060: version 2, 18 pages, items (38)–(40). New paper `reflectionless-symmetry` (24 pages), draft, paper audits pending. `targets/reflectionless-full-description/AUDIT.md`, part 2.

`catalog/recheck/LOG.md`, new line:

- 2026-12-30, HH:MM PT: **N060:** items (38)–(40) of the sheet and the paper `reflectionless-symmetry` (draft) added; both parts of the merge lists of `reflectionless-mass-structures` and `reflectionless-undulated-layers` carried out on the sheet. *Corrected:* the sentence on growth exponents in item (34). No label and no count changed. Question for a panel: see part (f) of `targets/reflectionless-full-description/INTEGRATION.md`.

`STATE.md`: N060 stays in the list "Partial, still open in part". In the list of drafts add: `reflectionless-symmetry` (N060) is a draft, paper audits pending.

## (d) Files

| Folder | Remark |
|---|---|
| `problems/N060-full-description-of-reflectionless-measures-for/` | `problem.tex`, `problem.pdf`, version 2, 18 pages. Base md5 e42e949d7ea23245e6203898e20e97c0. All changes of the two files `CHANGES.md` of the merged papers are built in (S1–S5 and S1–S4) |
| `paper/reflectionless-symmetry/` | new paper P3, 24 pages: `main.tex`, `main.pdf`, `STATUS.md` |
| `targets/reflectionless-full-description/` | new files for R4, R5, R6 (texts, statements, six reports, programs), `FINAL_FORM.md` (corrected), `AUDIT.md` (old part with the changes that the merges ask for, new part 2), this file |

The files of R, R2, R3 in the target folder on the branch are not repeated here and do not change.

## (e) What was not done, and remarks

1. The paper P3 has not been audited as a paper. Points for the auditors are listed in its `STATUS.md`. The integrator wrote the hostile audits of R2 and R6; a paper auditor of P3 should be another reader.
2. Theorem 1.10 of P3 (equal layers in every dimension) comes from the blind report of R6 (Theorem A) and has had no hostile audit. It is not used for the items (38)–(40) of the sheet and is not mentioned there.
3. The earlier papers were not touched. `reflectionless-products` (final) says that a description of the rotation-invariant measures with given masses is open; P3 supersedes this. `reflectionless-undulated-layers` and `reflectionless-mass-structures` stay correct.

## (f) Does the printed problem now count as answered? (opinion of the integrator)

The source says that "a full description of the reflectionless measures associated to the s-Riesz transform ... remains an interesting open problem". The sheet restates this as: describe all; in particular, is every such measure one of the three examples?

**For "answered".**
1. The only yes-or-no question in the restatement is answered: no, for every s and d. The counterexamples are not exotic: arbitrary masses on parallel hyperplanes, a density on a half-space, concentric spheres, undulated layers, measures without any symmetry.
2. Where the problem is one-dimensional, the description is complete and cannot be improved, except for formulas: every ordered mass datum of infinite mass occurs exactly once.
3. A list of the kind that the examples suggest does not exist: no countable list of families with finitely many parameters contains all measures (Lipschitz dependence), and masses alone do not determine them.
4. The natural rigid class, the energy minimizers, is classified: two measures.

**For "still partial".**
1. The printed request is a description of all reflectionless measures. For the measures without a (d−1)-dimensional symmetry there is none, not even a conjecture. Theorem F does not replace it. It excludes finite lists of parameters, but not a description by infinitely many: the products are also an infinite-dimensional set, and they are described completely.
2. The known examples outside the symmetric classes are of two kinds: small perturbations of flat layers, and finitely many hyperplanes through a common (d−2)-plane. Nothing is known about a general reflectionless measure beyond infinite Wolff energy and the case of a continuous field: not whether full support forces m_d, not whether a measure in a slab lives on one hyperplane, not how its support looks.
3. The purpose named in the source, a simpler proof of its Theorem 4.1, is not served.
4. The yes-or-no part was already answered by the earlier versions of the sheet, and the label was "partial" then.
5. The yes-or-no question is not in the source. The sheet says that it is our reading: the source lists the examples without conjecturing that the list is complete, and asks only for the description.

**My opinion: partial.** The word "full" in the source decides this. What has changed is the kind of the open part. The products (version 1 of the sheet) had excluded a list with finitely many parameters, but they are described by their ordered masses, and one could hope that ordered masses describe all measures. For the measures with a (d−1)-dimensional symmetry this is now proved; for the others it is false, and we have no candidate for the right data. A panel could reasonably record two answers: "Is the list of the three examples complete?" — answered (no); "Full description" — partial, complete for the measures with a symmetry group of codimension one and for the minimizers. I would not use the word "solved" for the whole problem unless the panel decides that the request should be read as "describe the measures for which the problem reduces to one variable".
