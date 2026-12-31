Curated by Paata Ivanisvili

# INTEGRATION — target `leja-general-2` (problem N162), 29 December 2026, PT

## 1. Which part of the printed question is answered

The question on the sheet: "Extend these bounds to compact sets K ⊂ ℂ: for Leja and τ-quasi Leja sequences on a regular K ⊂ ℂ, prove subexponential growth of Λ_n, and for uniformly perfect K ⊂ ℂ prove polynomial growth, e.g. Λ_n ≤ Cn[diam K/δ · e^{nG(δ)}]^C; in particular, find a substitute for the Key Lemma valid for complex points."

| Words of the question | State |
|---|---|
| "for Leja and τ-quasi Leja sequences on a regular K ⊂ ℂ, prove subexponential growth of Λ_n" | **answered in the literature**: Totik 2023, Theorem 1, for all sets of positive capacity and all τ. Checked on 29 December 2026 on the publisher's page. Not a result of this project; our Theorem 4 gives a rate only where nG(δ) ≤ 1 holds with a δ that is not too small, and it does not reprove this for all regular K |
| "for uniformly perfect K ⊂ ℂ prove polynomial growth" | **answered for a large class, not in general.** Yes if the outer boundary is a finite union of disjoint piecewise C^{1,1} Jordan curves with convex corners and arcs without cusps, or a uniformly perfect subset of such a union (all Leja sequences; τ-Leja sequences with x_j on the outer boundary for j ≥ 1; for polygons and polygonal arcs all τ-Leja sequences); and, from before, for all τ-Leja sequences between a circle and its disc and on convex arcs of turning ≤ π/4. For all other uniformly perfect K only Λ_n ≤ exp(C log⁴n). Simplest open cases: L-shaped polygon, letter T, cusps |
| "e.g. Λ_n ≤ Cn[diam K/δ · e^{nG(δ)}]^C" | verified only on lines (source), circles, between a circle and its disc, on convex arcs of turning ≤ π/4 (earlier results). For the new class the audited statement is Λ_n ≤ Cn^C without this explicit dependence on δ. The form with δ, for all regular K with F ⊂ Γ, is Proposition 6.3 of the new paper: a by-product of the integrator, not in the target and not audited |
| "find a substitute for the Key Lemma valid for complex points" | **answered for the class above**: comparison of log\|w_m(y)\| with the mean of log\|w_m\| over a measure (two moving points and a fixed measure built from harmonic measures); all nodes outside a gap have negative cost. For general K the substitute in Theorem 4 loses a power of log n |

## 2. `problems.yaml`, block N162 (complete new fields)

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: (1) let Γ ⊂ ℂ be a finite union of disjoint Jordan curves and arcs, each composed of finitely many C^(1,1) arcs without cusps, and let the outer boundary F of K (the boundary of the unbounded component of ℂ∖K) be Γ or a uniformly perfect subset of Γ, where the Jordan curves contained in F have only convex corners; then the Lebesgue constants of every Leja sequence of K, with any starting point in K, satisfy Λ_n ≤ C n^C, and |w_n''(x_k)| ≥ ‖w_n‖_K/(C n^C) for n ≥ 2 and k < n, where w_n is the nodal polynomial of x_0,…,x_(n−1) and C depends only on K and Γ; the same holds for τ-Leja sequences whose points after the first lie on F, and, if F consists of boundaries of convex polygons and of polygonal arcs, for all τ-Leja sequences of K, with points inside the polygons allowed. This includes the boundary of a square and the closed square, every convex polygon, every polygonal arc (all bent segments), all smooth curves and arcs and their finite disjoint unions, and Cantor sets on the sides of a square. The Key Lemma of Andrievskii and Nazarov is replaced by a comparison of the nodal polynomial at a point with its geometric mean over a measure on Γ. (2) For every uniformly perfect K ⊂ ℂ, every τ ∈ (0,1] and every τ-Leja sequence of K: Λ_n ≤ exp(C log⁴ n); for every regular compact K with diam K = 1: log Λ_n ≤ C log⁴(en/δ) whenever nG(δ) ≤ 1, with C depending only on τ, and in all windows of indices and at all scales ≥ δ the points are distributed like the equilibrium measure up to the same error. Before, exp(C√n log n) was the best bound for general uniformly perfect K. Earlier results of this project: Λ_n ≤ n^(C_τ) for all τ-Leja sequences of every compact set between a circle and its closed disc; a Key Lemma, with explicit exponents, for points on convex arcs of turning at most π/4 with any number of corners; (cap K)^m ≤ ‖w_m‖_K ≤ (cap K)^m exp(C log² m) and polynomial bounds for most fundamental Lagrange polynomials if the Green function is Hölder continuous; the bound of the source with twice the exponent on regular subsets of circles; a Key Lemma for mutually separated points fails on the closed disc for every τ. All new as far as we can tell. Known: Λ_n^(1/n) → 1 for every compact set of positive capacity (Totik 2023). Open: polynomial growth of Λ_n for general uniformly perfect K ⊂ ℂ, already for polygons with a re-entrant corner (L-shape), for outer boundaries with cusps and for the letter T; explicit exponents; polynomial growth is equivalent to |w_n''(x_k)| ≥ n^(−C)‖w_n‖_K for all k < n'
  short_title: 'Leja points in the plane: polynomial Lebesgue constants on squares, convex polygons, polygonal arcs, smooth curves and their uniformly perfect subsets; ≤ exp(C log⁴ n) on every uniformly perfect set'
```

`status_refs` (complete field; only the first label is changed and a locator is added; the other entries are the present ones):

```yaml
  status_refs:
  - label: V. Totik, J. Approx. Theory 287 (2023) — subexponential growth on every compact set of positive capacity, all τ, no rate (answers the first part of the question)
    url: https://doi.org/10.1016/j.jat.2023.105863
    locator: Theorem 1
  - label: I. E. Pritsker, Ark. Mat. 49 (2011) — norms of Leja polynomials up to exp(C√n log n) for Hölder continuous Green functions
    url: https://doi.org/10.1007/s11512-010-0124-2
    locator: Thm 2.1, Cor. 2.3
  - label: M. Ounaïes, J. Approx. Theory 213 (2017) — Λ_n ≤ n on the closed disc for τ = 1 and a start on the circle
    url: https://doi.org/10.1016/j.jat.2016.10.004
  - label: J.-P. Calvi, V. M. Phung, J. Approx. Theory 163 (2011) — polynomial bound on the unit disk
    url: https://doi.org/10.1016/j.jat.2011.02.001
  - label: L. Białas-Cież, J.-P. Calvi, Ann. Mat. Pura Appl. 191 (2012) — pseudo Leja sequences (τ-Leja sequences are those of constant growth)
    url: https://doi.org/10.1007/s10231-010-0174-x
  - label: C. Pouchol, arXiv preprint (2026) — universal lower bound in ℂ; improved polynomial bounds on finite unions of intervals
    url: https://arxiv.org/abs/2607.01836
    locator: Thms 1.1–1.2
```

Other fields: `papers`: add `leja-planar-sets` as the first entry; `target: leja-general-2`; `progress: partial` and `result: partial` stay (decision by independent readers); `literature_status: PARTIALLY SOLVED` stays; `keywords`: add `piecewise smooth curves`, `sets with corners`, `Brownian motion`.

## 3. Line for `catalog/openness/E2_approx_fourier.md`, block P129-Q1

- 2026-12-29 (project result, `targets/leja-general-2/AUDIT.md`): status word unchanged, PARTIALLY SOLVED. (1) Polynomial growth of Λ_n for every Leja sequence of every compact K ⊂ ℂ whose outer boundary is a finite union of disjoint piecewise C^{1,1} Jordan curves with convex corners and piecewise C^{1,1} arcs without cusps, or a uniformly perfect subset of such a union (τ-Leja sequences: with x_j on the outer boundary for j ≥ 1; for convex polygons and polygonal arcs all τ-Leja sequences). This settles the boundary of a square, all convex polygons and all bent segments. (2) Λ_n ≤ exp(C log⁴n) for every τ-Leja sequence of every uniformly perfect K ⊂ ℂ; for every regular K with diam K = 1, log Λ_n ≤ C(τ)log⁴(en/δ) if nG(δ) ≤ 1. Hostile audit VALID (for (2) with the exponent 8), blind reconstruction (level 1) of all claims, for (2) with the exponent 4. The first part of the question, subexponential growth on regular K, is answered by Totik 2023, Theorem 1 (statement checked on the publisher's page). Open: polynomial growth for general uniformly perfect K, already for polygons with a re-entrant corner, cusps and the letter T. The lines above that call the boundary of a square, bent segments, or exp(C log^C n) without doubling open are older.

## 4. Changed places in the sheet `problems/N162-…/problem.tex`

1. Head ("Our progress"): rewritten; new results (a), (b) first; seven clauses instead of eight; "Open" names the L-shaped polygon and the letter T.
2. Section 2, "Subexponential growth in ℂ": the statement of Totik's Theorem 1 (all τ, positive capacity, uniform in the sequence) and the sentence that it answers the first part of the Problem.
3. Section 2, "Sets with corners": "in the literature" added. "What remains in the literature": rewritten, with the date and with what the new results settle.
4. Section 3, list of results: (a) piecewise smooth outer boundaries [new]; (b) all regular sets [new], with the window estimate (1); (c) convex arcs [old (a), one sentence on what is contained in (a)]; (d) discs [old (c), unchanged]; (e) norms and most fundamental polynomials [old (e) and (f) in one item, without the bound exp(C√n log n)]; (f) circles [old (g), last sentence changed]; (g) no Key Lemma for separated points [old (h), one sentence added].
5. New paragraph "Earlier results of this project that are contained in (a) and (b)": old (b) (smooth boundaries), old (d) (doubling measures), and exp(C√n log n). Their proofs were removed from the sheet; they are in `targets/leja-smooth-curves`, `paper/leja-doubling` and `paper/leja-plane`.
6. New: outline of the proof of (a); proof of (b).
7. Proof of (e): only the part on norms; the part on Λ_n was removed. "Credit for (d) and (e)" shortened.
8. "Still open": rewritten. "Audit records": new target, new paper, state of the older papers.

## 5. Suggested dated notes for older papers (not done; the coordinator decides)

- `paper/leja-doubling` (`main.tex`, lines 38, 113, 469, 494), Section 1.5: "(Note added in December 2026.) Both questions are answered in *Lebesgue constants of Leja points in the plane: sets with corners and uniformly perfect sets*: Λ_n grows at most polynomially for the Leja sequences of the boundary of a square, of every convex polygon and of every polygonal arc, and Λ_n ≤ exp(C log⁴n) for all τ-Leja sequences of all uniformly perfect K ⊂ ℂ." The same note concerns the last sentence of the abstract, Remark 7.3 (the letter T: the best bound is now exp(C log⁴n)) and the last sentence of Section 8.2.
- `paper/leja-plane` (`main.tex`, lines 159–161), open question (a): the boundary of a square and the bent segments with 0 < β < 3π/4 are settled; cusps and general uniformly perfect sets stay open. Open question (c): answered with exp(C log⁴n) under (H), without the doubling property. Question (b) is answered for the sets of Theorem 1 of the new paper.
- `paper/leja-complex` (`main.tex`, line 160), note added in version 3.5: one more item with the two results.
- `STATE.md`, `PROGRESS.md`, `README.md`, `REPORT.md`, `OPEN_STATUS.md`: not touched.

## 6. Not done, open points

1. The paper has not been audited. Points to attack are listed in its `STATUS.md`. A helper of the integrator has read the whole text line by line before it was handed over (no fatal error; 8 points to be fixed, all carried out; report `paper/leja-planar-sets/READING_0.md`); this is not a paper audit. Parts that nobody except the integrator and this helper has read: Lemmas 3.3–3.5 and 7.1 (new construction of the far references), Proposition 6.3 and Remark 7.4 (not in the target). Part that the hostile auditor has not read: Sections 8.1–8.5 (blind reconstruction, exponent 4).
2. The remark on A. Edrei, Compositio Math. 7 (1940) (sequences now called Leja sequences, 17 years before Leja), from `catalog/recheck/sweep_2026_12_29/sheet_updates.md`, was not added to the sheet, because the source was not opened.
3. The status stays "partial" in all files. The question whether the answer for a large class, together with exp(C log⁴n) in general, counts as a solution is left to independent readers.

## 7. Files (folder `EX/integration/n162/`, paths of the repository)

| File | State | md5 |
|---|---|---|
| `paper/leja-planar-sets/main.tex` | new | 34faaf8dda9f57f854094d9a16e6ccd1 |
| `paper/leja-planar-sets/main.pdf` | new, 23 pages | 8923fdf8f7d93af6f2d3d2da151766ba |
| `paper/leja-planar-sets/STATUS.md` | new, "DRAFT, paper audit pending" | f77e6ce6fbca1bcd6a16b6bda8499396 |
| `problems/N162-lebesgue-constants-of-leja-points-in-the-complex/problem.tex` | changed; made from the repository version with md5 cdc435d75b533bb33291462ccf527faa | 377a17cf1670913c3bc7db16479eb146 |
| `problems/N162-lebesgue-constants-of-leja-points-in-the-complex/problem.pdf` | changed, 14 pages | 102a5bc78995ada006d19911c361601b |
| `targets/leja-general-2/AUDIT.md` | new | 074000ef3569db0e5858c867f5fc03bd |
| `paper/leja-planar-sets/READING_0.md` | new; report of the first reader (not an audit) | f696442f4d9c8921e9240a9fb13af430 |
| `paper/leja-planar-sets/code_reading/test_lem33.py` | new, numerical test of the first reader | ad3df3094e8a5523521c458b477e0c21 |
| `paper/leja-planar-sets/code_reading/test_lem41.py` | new, numerical test of the first reader | 944d5298720d59bae6bd84a54227af53 |
| `paper/leja-planar-sets/code_reading/test_lens.py` | new, numerical test of the first reader | 5b6a3c7c92db90f96b352a52c913e6ae |
| `paper/leja-planar-sets/code_reading/test_sec34.py` | new, numerical test of the first reader | 0bdf52794399b65f44ac28950cf10361 |
| `paper/leja-planar-sets/code_reading/test_sec8.py` | new, numerical test of the first reader | 5462496bf9f27c2fa3d65c4b67a25c35 |
| `targets/leja-general-2/code_integrator/elementary_inequalities_output.txt` | new, numerical test | 3839f808ff0299d9e8b8a2338cf7a62c |
| `targets/leja-general-2/code_integrator/elementary_inequalities.py` | new, numerical test | e624547a4dd2e9be079b5f49f6eed824 |
| `targets/leja-general-2/code_integrator/far_reference_polygons_output.txt` | new, numerical test | ebdca615b272f0bbc8d3bb5af461a168 |
| `targets/leja-general-2/code_integrator/far_reference_polygons.py` | new, numerical test | 54a21522c1a71438a1dfd9491fb3af49 |
| `targets/leja-general-2/code_integrator/far_reference_square_output.txt` | new, numerical test | 328a1b3c93b0c801940845abbf87cb73 |
| `targets/leja-general-2/code_integrator/far_reference_square.py` | new, numerical test | cd9f3e76783c8da46e4630c92f47e1e2 |
| `targets/leja-general-2/code_integrator/interior_estimate_square_output.txt` | new, numerical test | 5e770944e5106f805e7ba9c356c2ab42 |
| `targets/leja-general-2/code_integrator/interior_estimate_square.py` | new, numerical test | a106733ff3e0a15c6dbb880cc735cb04 |
| `targets/leja-general-2/INTEGRATION.md` | new | this file |

To be copied from `EX/targets/leja-general-2/` as well: `constructor_A.md`, `blind_statements_A.md`, `audit_hostile_A.md`, `blind_reconstruction_A.md`, `code_A/`, `audit_code_A/`, `blind_code_A/` (md5 of the reports in `AUDIT.md`).

**29 December 2026, 20:26 PT:** the paper `leja-planar-sets` is final (version 1.0, 23 pages, `main.tex` md5 1f279f2b1aa3ce13a0a3aac8ff35bf45, two independent paper audits, commit 0a8847fd3), and the sheet N162 was corrected in the same commit (`problem.tex` md5 f03953336da0d26beb7b1bf37b708bc2). The words "draft, paper audit pending" and the md5 above describe the state at the integration. N162 stays partial.

**31 December 2026, 13:36 PT:** in `paper/leja-planar-sets/code_reading/test_sec8.py` only blanks around the sign for the matrix product were added after the table was made; its md5 is now f07d4fe0733804f51731492bb347baaa.
