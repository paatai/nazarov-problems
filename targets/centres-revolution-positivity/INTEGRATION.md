Curated by Paata Ivanisvili

# INTEGRATION — target `centres-revolution-positivity` (problems N121, N100, N084; 29 December 2026, PT)

Summary: Part A is Section 9 of `paper/centres-of-convex-bodies` (version 2) and Theorem D of the sheet N121. Part B is the new paper `paper/lin-conjecture-revolution` and the first result on the sheet N100. Part C is Theorem 3 on the sheet N084, without a paper. Verdicts, fixes and credits: `AUDIT.md`. The status of the three problems is not decided here; all three stay "partial".

## (a) Proposed fields in `problems.yaml`

### N121

`our_status` (complete new field):

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: sharp constants for the distance between two centres of a convex body K in dimension d ≥ 2. Centres: centroid g, boundary centroid c(∂K), Steiner point s, incentre i (centre of a largest inscribed ball; it need not be unique), circumcentre o. Sizes: directional width w_K(u), diameter, mean width w̄(K), circumradius R; γ_d is the mean width of a unit segment. (1) Directional width, all ten pairs, every d: D_d for g and c(∂K) (known: Nazarov, Ryabogin and Yaskin for d = 2; Myroshnychenko, Ryabogin, Tatarko and Yaskin, unrefereed 2026 preprint, for d ≥ 3; we have a complete proof by the same route); (d − 1)/d for the pairs (g, i), (c(∂K), i), (g, o), (s, g); (2d − 3)/(2d − 2) for (c(∂K), o) and (s, c(∂K)); for (i, o), (s, i), (s, o) the trivial constant 1 is sharp if d ≥ 3, and the sharp constant is 1/2 if d = 2. (2) All sizes, every d: |g − i| and |c(∂K) − i| are less than ((d − 1)/d)·diam K, ((d − 1)/(dγ_d))·w̄(K) and (2(d − 1)/d)·R; |i − o| is less than √((d − 1)/(2d))·diam K (follows from an inequality of Dekster, 1985), w̄(K)/(2γ_d) and R (elementary); for g and c(∂K) the constants are D_d, D_d/γ_d and 2D_d. (3) Centroid and circumcentre: |g − o| < c_d·R for every convex body in every dimension d ≥ 3, with an explicit constant c_d that is sharp for every d (c_3 = 0.5970…, c_4 = 0.6896…, c_d = 1 − (1 + o(1))/d); one step of the proof is a rigorous computation with one explicit function of one variable. For d = 2 the sharp constant c_2 = 0.4278… is due to Dutkevich (1976) and Scott (1989). Relative to the mean width the sharp constant is (d − 1)/(2(d + 1)γ_d) for every d ≥ 4 (for d = 4, 5, 6 the proof contains a rigorous computation). Relative to the diameter: |g − o| < (c_3/2)·diam K for every convex body in dimension 3, and c_3/2 = 0.2985… is sharp (the analogue in space of a theorem of Eggleston (1969), who found the constant c_2/2 in the plane; the last step of the proof is a rigorous computation); the best constant is (1/√2)(1 − 4/d) + O(d^(−3/2)) as d → ∞, and it is larger than c_d/2 for every d ≥ 5; bodies close to the extremal value have diameter about √2·R and at least about d/2 points on the circumscribed sphere. (4) Steiner point and centroid (29 December 2026): |s − g| < ((d − 1)/(2(d + 1)γ_d))·w̄(K) for every d ≥ 2, sharp; in the plane |s − g| < diam K/6 and |s − g| < R/3, both sharp (the last step of the proof is a rigorous computation). (5) Steiner point and other points: |s − x| < w̄(K)/(2γ_d) for every point x of K, sharp for x = i (with ≤ this is due to McMullen, 1984); in the plane |s − i| < diam K/2 and |s − i| < R, both sharp, |s − o| ≤ diam K/(2π) ≤ R/π with equality exactly for half-discs, and |s − o| ≤ 0.194512…·w̄(K), sharp, with all bodies of equality (29 December 2026). Everything except the quoted results is new as far as we can tell. Open: g and o relative to the diameter for every fixed d ≥ 4 and to the mean width for d = 2 and d = 3; c(∂K) against o and against s relative to the diameter, the mean width and R; s against g, i and o relative to the diameter and R for d ≥ 3; s and o relative to the mean width for d ≥ 3'
```

`short_title`: unchanged.

`status_refs`: keep the five entries and add

```yaml
  - label: P. McMullen, Mathematika 31 (1984) — a convex body with given mean width lies in a ball about its Steiner point; this bounds the distance of the Steiner point from every point of the body
    url: https://doi.org/10.1112/S0025579300010676
    locator: main theorem (review Zbl 0556.52006)
```

`papers`: unchanged (`centers-mean-width`, `centres-of-convex-bodies`).

### N100

`our_status` (complete new field):

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — two partial results. (1) Domains of revolution (29 December 2026): Lin''s conjecture holds in every dimension d ≥ 3 for Lipschitz domains that are invariant under the rotations about an axis, with an arbitrary Lipschitz constant, if U is a union of orbits of the rotations and does not meet the axis. The function h need not be symmetric, and the boundary need not be nearly flat anywhere. The same holds for domains that are invariant under the rotations in two orthogonal subspaces of dimension at least 2, and for functions in cylinders G × ℝ^m that are periodic along ℝ^m. New as far as we can tell; all tools are classical. (2) Modest (an observation derived from Tolsa''s local theorem): the conjecture holds whenever σ(U ∩ K_τ0) = 0, where K_τ0 is the set of boundary points near which ∂Ω is not a Lipschitz graph of slope at most τ0(d) in any frame; hence for every Lipschitz constant when near U the boundary is C¹ off a closed null set (including non-convex polyhedra), quasiconvex (Cai''s theorem by another route), a difference of convex graphs plus a C¹ graph (e.g. exteriors of convex bodies), or a finite max or min of C¹ graphs. Open: general Lipschitz domains with a large constant in dimension d ≥ 3, that is, σ(U ∩ K_τ0) > 0 without symmetry'
```

`short_title` (proposal; the present one is "Lin's boundary uniqueness conjecture in Lipschitz domains"):

```yaml
  short_title: 'Lin''s boundary uniqueness conjecture in Lipschitz domains: true for domains of revolution with any Lipschitz constant, open in general'
```

`status_refs`: keep the five entries and add

```yaml
  - label: C. Jeznach, X. Tolsa, arXiv preprint (26 December 2026) — C¹ domains; the case of large Lipschitz constants is called open
    url: https://arxiv.org/abs/2612.42592
    locator: §1
```

`papers` (new field for this problem): `lin-conjecture-revolution`. `target`: at present `lin-boundary-uniqueness`; the new target is `centres-revolution-positivity` (Part B). `keywords`, to be added: domains of revolution; spherical harmonics; generalized analytic functions.

### N084

`our_status` (complete new field):

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: part (b) is answered for real-analytic metrics. On a compact real-analytic Riemannian manifold of dimension n ≥ 3, for every eigenfunction with eigenvalue λ and every geodesic ball D whose concentric half meets {f > 0}, the set {f > 0} fills at least the fraction a(log λ)^(1−n) of D; the order is sharp on the round sphere. This theorem is new as far as we can tell (searches up to 22 December 2026). For all other smooth metrics part (b) stays open. There the fraction is at least a(log λ)^(−n) λ^(−(n−2)/4) (29 December 2026; new as far as we can tell); the best earlier bound was λ^(−(n−1)/2) (Mangoubi 2008). Part (a), on harmonic functions, is solved in the literature: Z. Wang, preprint of 22 September 2026 (unrefereed; automated assistance disclosed by the author), Theorem 1.6 and Proposition 6.6; proof checked independently twice by this project. If u is harmonic in a ball of ℝⁿ, n ≥ 3, with u(0) = 0 and doubling exponent β, the positivity set has relative volume at least c_n (log(3 + β))^(1−n), and the order is sharp. The priority for part (a) is Wang''s; our proofs of it are later (21 December 2026) and use no statement of the preprint. Open: the optimal order for smooth metrics that are not real-analytic'
```

`short_title`: unchanged.

`status_refs`: keep the two entries and add

```yaml
  - label: 'C. D. Sogge, S. Zelditch, Math. Res. Lett. 18 (2011) — lower bound for the L¹ norm of eigenfunctions from L^p bounds and Hölder''s inequality; the method behind our bound for smooth metrics'
    url: https://doi.org/10.4310/MRL.2011.v18.n1.a3
    locator: Prop. 2
```

`papers`, `target`: unchanged for now. The field should be replaced when the result of `targets/positivity-volume-smooth` is checked.

## (b) Dated lines for `catalog/openness/`

`D_convex.md`, block P139-Q3 (N121):

- 2026-12-29 (16:10 PT): status unchanged (PARTIALLY SOLVED in the literature). New own results on sheet N121 (Theorem D; `targets/centres-revolution-positivity/AUDIT.md`, Part A; `paper/centres-of-convex-bodies`, version 2, Section 9): for the Steiner point s and the centroid g the sharp constant relative to the mean width is (d − 1)/(2(d + 1)γ_d) for every d ≥ 2; in the plane the sharp constants relative to the diameter and the circumradius are 1/6 and 1/3 (one step is a rigorous computation); for s and the circumcentre o in the plane the sharp constant relative to the mean width is 0.194512…. Nothing on these was found in the literature. Credit added: P. McMullen, Mathematika 31 (1984), 76–82, proved |s − x| ≤ w̄(K)/(2γ_d) for every point x of K (Theorem C(b) of the sheet without the strict sign). So "s and g relative to the mean width" and, for d = 2, "s and g relative to the diameter and R" and "s and o relative to the mean width" are no longer open. Still open for the Steiner point: against g, i and o relative to the diameter and R for d ≥ 3, against o relative to the mean width for d ≥ 3, and against the boundary centroid relative to the diameter, the mean width and R.

`C2_nodal.md`, block P132-Q2 (N100):

- 2026-12-29 (16:10 PT): status unchanged (PARTIALLY SOLVED in the literature). New own result on sheet N100 (`targets/centres-revolution-positivity/AUDIT.md`, Part B; `paper/lin-conjecture-revolution`): the conjecture is true for Lipschitz domains of revolution, d ≥ 3, with an arbitrary Lipschitz constant, if the zero set U is a union of orbits away from the axis; h need not be symmetric. No earlier result was found for functions that change sign in domains whose boundary is nowhere nearly flat. Newest confirmation that the general case is open: C. Jeznach, X. Tolsa, arXiv:2612.42592 (26 December 2026), Section 1: "The corresponding result for large-constant Lipschitz graphs remains open".

`C2_nodal.md`, block P034-Q4 (N084):

- 2026-12-29 (16:10 PT): status unchanged (PARTIALLY SOLVED (preprint)). New own result on sheet N084 (Theorem 3; `targets/centres-revolution-positivity/AUDIT.md`, Part C): for smooth metrics, n ≥ 3, the fraction of a ball filled by the positivity set is at least a(log λ)^(−n)·λ^(−(n−2)/4); the best earlier bound was λ^(−(n−1)/2) (Mangoubi 2008). The optimal order for smooth metrics stays open. Related: C. D. Sogge, S. Zelditch, Math. Res. Lett. 18 (2011), Proposition 2 (lower bound of the L¹ norm by the same L^p bounds).

## (c) Files changed or created

| File | Change |
|---|---|
| `targets/centres-revolution-positivity/AUDIT.md`, `INTEGRATION.md` | new |
| `paper/centres-of-convex-bodies/main.tex`, `main.pdf` | version 2 (32 pages) |
| `paper/centres-of-convex-bodies/STATUS.md` | new head for version 2, old record kept |
| `paper/centres-of-convex-bodies/REVISIONS.md` | new |
| `paper/centres-of-convex-bodies/code/cert_N121_diam.py`, `cert_N121_diam.txt`, `check_A3_laststep.cpp`, `check_A3_laststep.txt` | new (programs of the target; only head comments changed; outputs) |
| `paper/centers-mean-width/main.tex`, `main.pdf`, `STATUS.md`, `REVISIONS.md` | one dated sentence in open problem 3 (answered in part), with its record |
| `paper/lin-conjecture-revolution/main.tex`, `main.pdf`, `STATUS.md` | new paper (8 pages) |
| `problems/N121-other-size-functionals-and-other-pairs-of-center/problem.tex`, `problem.pdf` | Theorem D, table, credit to McMullen, open list, one sentence in "Related questions" |
| `problems/N100-boundary-uniqueness-conjecture-lin-for-harmonic/problem.tex`, `problem.pdf` | first result (domains of revolution) |
| `problems/N084-optimal-lower-bound-for-vol-u-0-in-terms-of-doub/problem.tex`, `problem.pdf` | Theorem 3 (smooth metrics), in a block marked BEGIN/END |

## (d) Not done, and points for the coordinator

1. **Paper audits.** Two are needed: the new parts of `paper/centres-of-convex-bodies` (Section 1.6, Section 9, the item on the Steiner point in Section 10) and the whole of `paper/lin-conjecture-revolution` (8 pages). Lists of what to attack first are in the two files `STATUS.md`.
2. **Lists of papers** (`REPORT.md`, `README.md`): "Sharp bounds for the distances between five centres of a convex body" now has 32 pages (version 2, paper audit of the new part pending); new entry "Boundary unique continuation in Lipschitz domains of revolution", N100, 8 pages, paper audit pending.
3. **Part C has no paper**, as ordered. Theorem 3 on the sheet N084 is between the comment lines "BEGIN: smooth metrics, Theorem 3" and "END: smooth metrics, Theorem 3". If the stronger result of `targets/positivity-volume-smooth` passes its checks, replace this block, the half sentence on Theorem 3 in the header and in the first line of the section "Our progress", the paragraph "Still open", the audit record and the two references [Sog88], [SZ11]. That folder was not touched.
4. **Further entries of the table N121.** `catalog/recheck/sweep_2026_12_29_older/notes_F.md`, Results 1d to 1g, claims the rows s, c(∂K) (mean width: d ≥ 6 and d = 2; diameter and R: d = 2) and c(∂K), o (all sizes, d = 2). They have had no hostile audit and no blind reconstruction and are not mentioned on the sheet or in the paper. They need a target of their own.
5. **Literature added on the way** (sheet N121, "Related questions"): Meyer, Schütt and Werner, Adv. Math. 228 (2011); Mordhorst, Israel J. Math. 219 (2017); Safronenko, Studia Math. 259 (2021) (affine invariant points, another size). Not seen: R. C. Bose, S. N. Roy, Bull. Calcutta Math. Soc. 27 (1935), 119–146.
6. **Additions that are not in the audited texts** (all are listed in the STATUS files): Remark 9.2 of the five centres paper, in particular |s−c(∂K)| < ((d−1)/(2dγ_d))·w̄(K); the shorter proof for D ≥ 3; the statement of Theorem 1 of the new paper for every planar domain G with a Lipschitz part Γ of its boundary; the text of its Section 7; the example of a nowhere flat boundary. The bound 1.2017… for s, i and R if d ≥ 4 is Durocher's; the auditor of this target had checked it.
7. No git command that writes was used. The files listed in (c) are not committed.

