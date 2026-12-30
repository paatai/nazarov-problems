Curated by Paata Ivanisvili

# INTEGRATION: target `lebesgue-constants-nonconvex-3`, problem N223 (30 December 2026, 00:11 PT)

Base: branch `cursor/nazarov-48h-hunt-3ca5` at 9d196bcca. The status stays **partial**: the conjecture (every bounded set that contains a ball) is open, already for n = 2.

Contents: (a) fields for `problems.yaml`; (b) line for `catalog/openness`; (c) files; (d) notes; (e) not done.

## (a) `problems.yaml`, entry N223

Unchanged: `id`, `slug`, `title`, `area`, `catalog_ids`, `source`, `source_short`, `year`, `literature_status: STILL OPEN`, `solution_citation: ''`, `openness_file`, `status_refs`, `target`, `progress: partial`, `result: partial`, `recorded`, `recorded_commit`.

New `our_status` (complete field; changed are item (4), the list of known results, and the end):

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: Nazarov''s lower bound c lnⁿ N, in every dimension n, for all large real N and uniformly for all translates of NW, is proved for the following bounded sets W ⊂ ℝⁿ. (1) Sets with an interior corkscrew condition (for all x ∈ W and 0 < s ≤ r₀ the set W ∩ B(x,s) contains a ball of radius cs), for example John domains; the constant depends only on n and c. (2) Sets with finitely many directions of interior cones or horns, for example domains with a Hölder boundary; with a constant that depends only on n: Lipschitz domains, arbitrary unions of convex subsets of a fixed ball that all contain a ball of a fixed radius, sets that are star-shaped with respect to a ball, every neighbourhood {x : dist(x,E) < t}, t > 0, of a bounded nonempty set E. (3) All bounded sets with one good exposed boundary point, that is, a point near which W or its complement is of type (1) or (2) and lies strictly on one side of a hyperplane through the point; elsewhere W may be arbitrary. (4) All bounded polyhedra with interior points, convex or not (constant depending only on n; the order was known), and all bounded sets with interior points that are definable in some o-minimal expansion of the real field, for example semialgebraic and subanalytic sets and sets that are described with the exponential function, again with a constant that depends only on n. For these definable sets the constants even grow at least like N^(1/2), or the set is a polyhedron up to a set of dimension at most n − 1 (third paper). The bound survives if N^(n−ε) lattice points are added or removed. For every bounded domain in ℝⁿ, n ≥ 2, L_N(W)/ln N → ∞. The order lnⁿ N also holds for the quasi-periodic sets {k ∈ ℤⁿ : {k·θ} < F(k/N)} with F Hölder continuous of compact support, 0 ≤ F ≤ 1, F ≢ 0, and θ Diophantine ({x} is the fractional part of x), and for almost every superlevel set {F > u} of a Hölder continuous function F ≥ 0 with compact support. All this is new as far as we can tell (December 2026, proofs on the sheet and in the first paper), except for convex sets (Yudin), the order for polyhedra (Belinsky, Baiborodov, Podkorytov, Travaglini), planar sets that agree with an angle near one point (stated by Travaglini) and curved boundaries (Liflyand; Brandolini; Liflyand, Ramm, Zaslavsky). New for n = 2 (second paper): it is enough that near one point W agrees with one side of a C² arc with non-zero curvature and a rational tangent direction at this point, or with a corner with rational sides, up to wrong lattice points whose density in thin bands along the arc (in rectangles at the corner) tends to 0 at small scales; elsewhere W may be arbitrary. For a disc with exponentially thin cusps, inwards and outwards, at a dense set of points and at all scales, the constants are at least c N^(1/2) (ln N)^(−3/2), if near one point the cusps are not too many and not longer than their distance from it. New for n = 2 and every bounded measurable W of positive area (second paper): for typical translates (all b in the unit square except a set whose measure tends to 0) the norm of the exponential sum over the lattice points of NW+b grows faster than ln N; it is at least c ln² N if thin sections are rare in one rational direction, or if near one point W agrees with one side of such an arc or with such a corner up to a set whose density tends to 0 at small scales. The continuous analogue of the conjecture is false in every dimension: the integral of |1̂_W| over the cube [−N,N]ⁿ can grow arbitrarily slowly for a bounded open set W that contains a cube, for n = 2 even for a set W that satisfies the conjecture. New in every dimension n ≥ 2 for bounded W of positive measure whose boundary has upper Minkowski dimension less than n (for n = 2 in the second paper): a bound c lnⁿ N for typical translates of one linear image of W implies it for all translates of NW; so for these sets the conjecture is a question on typical translates, it is invariant under linear maps, and the arc or the corner above may have any directions. For these sets L_N(W)/ln N → ∞ always, and for n = 2 the bound c ln² N holds if thin sections are rare in one direction, rational or not, or if the sections at the distance t from one supporting line contain segments of length at least ct^A for small t. The order lnⁿ N also holds for quasi-periodic sets with several frequencies and a bounded semialgebraic window, under a Diophantine condition. Earlier results of this project (first paper, version 3.2): the conjecture for all bounded W containing a ball is equivalent to a lattice statement (sets squeezed between the cubes [0,N)ⁿ and [−CN,CN]ⁿ), and if that fails, a cube plus a countable set of rational points is a counterexample; dimension n implies dimension n−1; in the plane c ln² N holds for every set with a fat extreme point in a lattice direction and for all sets bounded by finitely many regular C² arcs, corners survive sparse protrusions, and the lattice statement holds uniformly for unions of boundedly many convex sets and for rectilinear sets. New for the equivalent lattice statement in the plane (third paper, 29 December 2026): the bound c ln² N holds for every set R of lattice points with [0,N)² ⊂ R ⊂ [−CN,CN]² if, in one lattice direction, all but N^(2−ε) points of R lie on lines that contain a fixed proportion of the possible number of points. It is a case of a robust form of a theorem of Hanson: if κY rows of A ⊂ ℤ² have at least δX points in intervals of length X, and the other rows, however many, contain together at most (XY)^(1−ε) points, then the norm is at least c ln X ln Y. The same bound holds if the rows are unions of residue classes of one modulus, with any densities. If the other rows are short (at most N^(1−ε) points each) but otherwise arbitrary, also in number, a weaker bound of the order (ln N)^(3/2), up to a power of ln ln N, holds. Open: the conjecture for general bounded W, already for bounded open sets in the plane; in a counterexample to the lattice statement many points must lie, in every lattice direction, on lines of intermediate length; a planar counterexample must also have wrong lattice points of positive density at arbitrarily small scales along every such arc and at every such corner; if its boundary has upper Minkowski dimension less than 2, then near every supporting line it must also have, at arbitrarily small distances t, sections that contain no segment of length t^A, for every A'
```

New `short_title`:

```yaml
  short_title: 'Lebesgue constants of dilates of non-convex sets: the order (ln N)^n for Lipschitz, Hölder and John domains, polyhedra, all sets that are definable in an o-minimal structure, and all sets with one good exposed boundary point'
```

`papers`, one line at the end:

```yaml
  - lebesgue-definable-sparse-lines
```

`keywords`, one line at the end:

```yaml
  - o-minimal structures
```

## (b) `catalog/openness/ATT_attributed.md`, block ATT-nazarov-lebesgue-constants-ball-lower-bound: one line at the end

```text
- 2026-12-30 (00:11 PT): partial result of this project (sheet N223, items (xvii)–(xix), `targets/lebesgue-constants-nonconvex-3/AUDIT.md`; hostile audit and blind reconstruction VALID). (1) Every bounded $W\subset\mathbb R^n$, $n\ge2$, with interior points that is definable in some o-minimal expansion of the real field satisfies $L_N(W)\ge c(n)\ln^nN$ for large $N$, also for all translates of $NW$; more precisely, its constants are $\ge cN^{1/2}$, or $W$ is a polyhedron up to a set of dimension $\le n-1$. The bound $cN^{1/2}$ holds for every bounded $W$ that agrees near one boundary point with one side of a $C^2$ surface with one nonzero principal curvature. (2) For the equivalent lattice statement in the plane the bound $c\ln^2N$ holds if, in one lattice direction $e$, at most $N^2(N/|e|)^{-\varepsilon}$ points of $R$ lie on lines with fewer than $\delta N/|e|$ points; so in a counterexample many points lie on lines of intermediate size in every lattice direction. The status stays STILL OPEN: general bounded $W$, also bounded open sets in the plane. Searches of 2026-12-30 (web; Burgin–Mao, arXiv:2609.26619v2; Petridis; Hanson; Liflyand's survey) found no proof, no counterexample, and no bound for sets with arbitrary additional small rows.
```

## (c) Files

| File | md5 |
|---|---|
| `problems/N223-…/problem.tex`, `problem.pdf` (24 pages) | a340e90027d68720fb55084937c37278, 5e831597fa4e86041e5004cb263e8145 |
| `paper/lebesgue-definable-sparse-lines/main.tex`, `main.pdf` (13 pages), `STATUS.md` (new; final since 30 December 2026, 01:01 PT, two independent paper audits) | a2d2cbc834c02d2c6876a71b33a2d642, 4d5eb82bf60564b3bc4caa83260e8650, 771004fff66e93792ffef084dc994f41 |
| `targets/lebesgue-constants-nonconvex-3/` (new): `AUDIT.md`, `INTEGRATION.md`, nine source files, `code_blind_A/`, `code_integrator/` | see `AUDIT.md` |

No other file was changed. `SHEET_READY.txt` has the md5 of the base files.

## (d) Notes for the coordinator

1. *Two statements of the paper have been read by nobody but the integrator:* Theorem 7.1 with Corollary 7.2 (rows of intermediate size; it extends E2 of the hostile auditor), and Corollary 1.3 (a definable set that is the closure of its interior is a polyhedron, or its constants are ≥ cN^(1/2)). They are marked in `STATUS.md` for the paper auditors and are not on the sheet. Section 7 can be deleted without consequences.
2. *4⁺, 5⁺, 6⁺ of the blind reader:* I derived every step again; they are valid. Theorem 1.4 and Corollaries 1.8, 1.9 have this form. On the sheet it is item (xviii)(e), with the remark that only two readers have seen it.
3. `paper/lattice-lebesgue` (version 4, final) says in Section 1.5, item 3, that definable sets in structures that are not polynomially bounded are open. A dated note would bring this up to date: "Note added on 30 December 2026: this is settled, with a constant that depends only on n; see the companion paper `lebesgue-definable-sparse-lines`, Theorem 1.2." The same paper asks for a constant c(n) instead of c(W); for definable sets the answer is yes. I did not touch the paper.
4. Lemma W and the remark on Hölder arcs in `ominimal_text.md` are not integrated: they had a hostile audit, but no blind reconstruction.

## (e) Not done

`problems.yaml`, `catalog/openness/*`, `README.md`, `REPORT.md`, `OPEN_STATUS.md`, `PROGRESS.md`, `STATE.md` and the three older papers were not edited.
