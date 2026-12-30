Curated by Paata Ivanisvili

# INTEGRATION — target `projection-fixed-points-3` (problem N108), second part (`constructor_A2.md`, thirteenth pass), 29 December 2026, 23:04 PT

Base of all texts: commit 2a1b7ae2d (sheet `problem.tex` md5 971cb299ece10d8384286ba10cac624d). The record of the first part follows below, unchanged.

## (a) Fields in `problems.yaml`, block N108

`progress`, `result`, `literature_status`, `status_refs`, `papers` and `target` stay as they are (partial, partial, STILL OPEN). Add the keywords `homothetic sections`, `shadow systems`, `mixed volumes`, `volume product`. Complete new fields (checked with a yaml parser; in `our_status` only the passage "Also new on 29 December 2026 … is nondegenerate)." is new, before "A sufficient condition for the complete answer"):

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: in ℝ³ every solution of Π²K = cK that is not strictly convex is a linear image of a prism C × [−1, 1], C = −C a planar convex body; every other solution K is strictly convex and smooth, and so is ΠK, and the surface area measures of both vanish on all great circles and have full support. The part that every solution that is not a prism is smooth and has a generating measure of full support is contained in an earlier text of A. Vázquez (public repository, 18 December 2026; unrefereed; proof read by two readers of this project, no gap found). For every d his text proves that each solution is a linear image of a product of segments, planar symmetric bodies and smooth solutions of dimension at least 3 whose generating measure has full support; for d ≥ 4 this was the first such reduction known to us; O. Abas has a stronger one, see below. Nothing is assumed about the number of faces or of segment summands. This covers all fixed points of the projection body operator modulo linear maps, because ΠK = TK with T ∈ GL(d) implies Π²K = |det T|·K. So in ℝ³ one question is left: is every strictly convex solution an ellipsoid? (By the later text of O. Abas named below such a solution is real-analytic with positive curvature.) This is known for bodies of revolution and for all convex bodies that are close to an ellipsoid in the Banach–Mazur distance: for such bodies K the iterates Π^mK converge to the ball, and K is an ellipsoid if Π²K = cK. Moreover, every solution close to a prism C × [−1, 1] whose base C is not a parallelogram is a prism (how close, depends on C). So if there are solutions that are neither ellipsoids nor prisms, then every limit of such solutions modulo linear maps is again one of them or a parallelepiped (if the first preprint of O. Abas named below is correct, a parallelepiped is excluded, too). No regularity is assumed in these two results (new as far as we can tell; before, near the ellipsoids, Saroglou–Zvavitch needed a curvature function close to a constant and Ivaki closeness in C²). If every strictly convex solution attracts a neighbourhood under the iteration of Π², as the ellipsoids do, then the ellipsoids are the only strictly convex solutions. At every solution in ℝ³ that is not a prism, |ΠK|/|K|² is stationary under variations of the generating measure of K. In every dimension d ≥ 3, every solution close to a direct sum of solutions, at most one of which is a segment or has a segment as a direct summand, is up to a linear map a direct sum of solutions of the same dimensions. For example, close to a direct sum of planar bodies that are not parallelograms, of three-dimensional ellipsoids and of at most two segments, every solution is up to a linear map a direct sum of planar bodies, three-dimensional ellipsoids and at most one segment. No regularity is assumed (new as far as we can tell; for polytopes this follows from Weil’s theorem). Idea for the solutions that are not strictly convex: choose the vertices of a random triangle among the facet normals of K, and the sides of another one among those of ΠK, with probability proportional to the volume that they span; in both triangles vertices and sides have the same laws, the normalised cone-volume measures of K and ΠK, so inequalities between them are equalities. One inequality counts three types of points; the other one is an entropy form of the theorem of de Bruijn and Erdős on points and lines. Two solutions K, N with constants c_K, c_N satisfy ∫log(h_N/h_K) h_K dS_K ≥ |K| log(c_N/c_K), with equality only for dilates if K is not a prism. Every fixed point ΠK = TK has a linear image K′ with ΠK′ = λVK′ and V²K′ = K′, V orthogonal; in ℝ³ it is enough to study ΠK = λK, and ΠK = λR_{π/n}K with R_{2π/n}K = K. New as far as we can tell, apart from the part named above; for polytopes the theorem is due to Weil (1971). In every dimension d ≥ 3 the solutions of revolution are exactly the centred ellipsoids of revolution and the centred circular cylinders (new as far as we can tell). Earlier results: linear images of products of segments, planar symmetric convex bodies and balls are fixed points (known in substance); for zonoids of revolution the equation is one scalar equation; the cylinder repels small strictly convex perturbations. Two later preprints of O. Abas (27 December 2026, unrefereed). (1) For every d ≥ 3 each solution is a linear image of a product of segments, planar symmetric bodies and solutions of dimension at least 3 that are real-analytic with positive curvature (proof of this theorem read by two readers of this project, no gap found, not audited); solutions with the symmetry O(k) × O(d − k) are ellipsoids or products of two balls (statement read). (2) For every d ≥ 3 the solutions close to an ellipsoid are ellipsoids (statement read, proof not checked; for d = 3 also proved here). New on 29 December 2026: for every d ≥ 3, solutions whose surface area measure has a continuous positive density have at least a fixed Banach–Mazur distance from the cube, and in ℝ³ from every prism, parallelepipeds included (new as far as we can tell; no preprint is used). Conditional on the preprints of Abas: every solution close to a cube is a linear image of a product of segments and planar bodies; the solutions that are not linear images of products of segments, planar symmetric bodies and balls, if there are any, form a compact set modulo linear maps (for d ≥ 4 with the result on direct sums above); in ℝ³ the supremum of |ΠK|/|K|² over the strictly convex solutions is less than 8. Idea: choose the vertices of a random simplex among the facet normals of K, with probability proportional to their determinant; the entropy of a facet minus the entropy of a vertex is a sum of conditional mutual informations plus a geometric term; for a solution this difference changes its sign if K is replaced by ΠK, but near a cube it is positive for both bodies. Also new on 29 December 2026: for every d ≥ 3 a solution whose surface area measure has a continuous positive density is an ellipsoid if its sections parallel to one hyperplane are homothetic to each other; and two such solutions whose sections parallel to one hyperplane are translates of each other are images of each other under a linear shear (new as far as we can tell; no preprint is used). Idea: if the sections are moved by translations, linearly in time, the normals of the body move in one fixed direction; so the volume of the projection body is a convex function of time (the classical convexity along shadow systems of Rogers and Shephard, used for bodies of revolution also by Abas), while the volume of the body is constant and at a solution the derivative is zero. Conditional on the first preprint of Abas: it is enough to know the sections in a slab, and the strictly convex solutions in ℝ³ that are not ellipsoids have a bounded number of linear symmetries. For d = 3 two inequalities for all bodies would settle large parts of the question; both are open, no counterexample is known: 𝔴(ΠL) ≤ 𝔴(L), where 𝔴(L) is the least mean width ratio among the linear images of L (it would leave only solutions K for which the ellipsoids that minimize V(K,E,E) and V(K,K,E) are different), and |ΠL||(ΠL)°| ≥ |L||L°| (it would settle all solutions at which |ΠK|/|K|² is nondegenerate). A sufficient condition for the complete answer, still open: S(ΠK) ≤ S(K) for all solutions with a density, with equality only for ellipsoids, where S(K) is the relative entropy of the cone measures of K and of its polar body minus log(|K||K°|), an invariant of Paouris and Werner. Open, one question for every d ≥ 3: is every real-analytic solution with positive curvature an ellipsoid?'
  short_title: 'Fixed points of the projection body operator: in ℝ³, solutions that are not strictly convex are prisms, and there are no other solutions near ellipsoids; solutions with a density are not close to a cube (every d ≥ 3) or to a prism (d = 3), and they are ellipsoids if their sections parallel to one hyperplane are homothetic (d ≥ 3); bodies of revolution'
```

## (b) Line for `catalog/openness/D_convex.md`

```
- 2026-12-29 (23:04 PT), N108: status unchanged (STILL OPEN). New in this project (target `projection-fixed-points-3`, second part; hostile audit valid with fixes, all carried out, and blind reconstruction passed): for every d ≥ 3 a solution of Π²K = cK whose surface area measure has a continuous positive density is an ellipsoid if its sections parallel to one hyperplane are homothetic to each other; two such solutions with the same sections parallel to one hyperplane, up to translations, differ by a linear shear. Conditional on the preprint of O. Abas (DOI 10.5281/zenodo.25693580): the strictly convex solutions in ℝ³ that are not ellipsoids have a bounded number of linear symmetries. For d = 3 two open inequalities for all bodies are named that would settle large parts of the question (least mean width ratio under Π; volume product under Π). The question that is left is the same: is every real-analytic solution with positive curvature an ellipsoid?
```

## (c) Notes for other places

1. `paper/projection-body-entropy` (final, version 1.0; main.tex md5 ce5e127c8e400831cfe2e23a37eb5756), Section "What stays open", item (1): the question is still open, no sentence is wrong. If a new version is made for another reason, a pointer can be added: "(Added in 2026: the answer is yes if the sections of K parallel to one hyperplane are homothetic to each other; sheet N108, thirteenth pass.)" No diff is proposed.
2. The other papers on N108 (`projection-body-fixed-points`, `projection-body-fixed-points-3d`, `busemann-petty-revolution`) and the sheet N113 only refer to N108; nothing to change.
3. `README.md`, `REPORT.md` (they use `short_title`), `OPEN_STATUS.md`, `PROGRESS.md`, `STATE.md`: coordinator.

## (d) Files

Changed: `problems/N108-fixed-points-of-the-projection-body-operator/problem.tex`, `problem.pdf` (md5 in `SHEET_READY.txt`); `targets/projection-fixed-points-3/AUDIT.md` (one dated note in the first part, new second part), `INTEGRATION.md`.
New in the target folder: `audit_hostile_A2.md`, `blind_reconstruction_A2.md`, `blind_statements_A2.md` (exact copies of the files in the exchange folder), `PROPOSAL_paper.md`.
`constructor_A2.md` in the repository is already the audited version (md5 5db3b0176fa404b56ed0f73ac58f37c3).

## (e) Not done

- No paper was written; see `PROPOSAL_paper.md`.
- The programs named in `constructor_A2.md`, Section 5 (`code_A/`), were not run again; the integrator's own small test is `check_w.py` in the exchange folder integration/n108/work/code.
- The numerical statements of Section 5 of `constructor_A2.md` (except those on (W)) and the search for other solutions have been checked by nobody else.

---

# INTEGRATION — target `projection-fixed-points-3` (problem N108), 29 December 2026, 17:46 PT

Base of all texts: commit 17c220ff8 (sheet `problem.tex` md5 89763f50994241dbaca0138601cc31bb). All credits of that commit are kept.

*Corrected after the paper audits (19:24 PT, 29 December 2026):* the LaTeX blocks 1 and 3 have the text of the final sheet (S(ΠK) ≤ S(K) is open for solutions and false for general K; definition of μ_l; zonoids of revolution). Open point 2 is settled: both paper auditors derived Proposition 4.3 and Lemma 7.4 again. The md5 sums in (c) are those of the audited drafts.

## (a) Fields in `problems.yaml`, block N108

`progress`, `result`, `literature_status` and `target` stay as they are (partial, partial, STILL OPEN). Add `projection-body-entropy` to `papers`. Add the keywords `cube`, `random simplex`, `mutual information`, `cone-volume measure`, `compactness`.

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: in ℝ³ every solution of Π²K = cK that is not strictly convex is a linear image of a prism C × [−1, 1], C = −C a planar convex body; every other solution K is strictly convex and smooth, and so is ΠK, and the surface area measures of both vanish on all great circles and have full support. The part that every solution that is not a prism is smooth and has a generating measure of full support is contained in an earlier text of A. Vázquez (public repository, 18 December 2026; unrefereed; proof read by two readers of this project, no gap found). For every d his text proves that each solution is a linear image of a product of segments, planar symmetric bodies and smooth solutions of dimension at least 3 whose generating measure has full support; for d ≥ 4 this was the first such reduction known to us; O. Abas has a stronger one, see below. Nothing is assumed about the number of faces or of segment summands. This covers all fixed points of the projection body operator modulo linear maps, because ΠK = TK with T ∈ GL(d) implies Π²K = |det T|·K. So in ℝ³ one question is left: is every strictly convex solution an ellipsoid? (By the later text of O. Abas named below such a solution is real-analytic with positive curvature.) This is known for bodies of revolution and for all convex bodies that are close to an ellipsoid in the Banach–Mazur distance: for such bodies K the iterates Π^mK converge to the ball, and K is an ellipsoid if Π²K = cK. Moreover, every solution close to a prism C × [−1, 1] whose base C is not a parallelogram is a prism (how close, depends on C). So if there are solutions that are neither ellipsoids nor prisms, then every limit of such solutions modulo linear maps is again one of them or a parallelepiped (if the first preprint of O. Abas named below is correct, a parallelepiped is excluded, too). No regularity is assumed in these two results (new as far as we can tell; before, near the ellipsoids, Saroglou–Zvavitch needed a curvature function close to a constant and Ivaki closeness in C²). If every strictly convex solution attracts a neighbourhood under the iteration of Π², as the ellipsoids do, then the ellipsoids are the only strictly convex solutions. At every solution in ℝ³ that is not a prism, |ΠK|/|K|² is stationary under variations of the generating measure of K. In every dimension d ≥ 3, every solution close to a direct sum of solutions, at most one of which is a segment or has a segment as a direct summand, is up to a linear map a direct sum of solutions of the same dimensions. For example, close to a direct sum of planar bodies that are not parallelograms, of three-dimensional ellipsoids and of at most two segments, every solution is up to a linear map a direct sum of planar bodies, three-dimensional ellipsoids and at most one segment. No regularity is assumed (new as far as we can tell; for polytopes this follows from Weil’s theorem). Idea for the solutions that are not strictly convex: choose the vertices of a random triangle among the facet normals of K, and the sides of another one among those of ΠK, with probability proportional to the volume that they span; in both triangles vertices and sides have the same laws, the normalised cone-volume measures of K and ΠK, so inequalities between them are equalities. One inequality counts three types of points; the other one is an entropy form of the theorem of de Bruijn and Erdős on points and lines. Two solutions K, N with constants c_K, c_N satisfy ∫log(h_N/h_K) h_K dS_K ≥ |K| log(c_N/c_K), with equality only for dilates if K is not a prism. Every fixed point ΠK = TK has a linear image K′ with ΠK′ = λVK′ and V²K′ = K′, V orthogonal; in ℝ³ it is enough to study ΠK = λK, and ΠK = λR_{π/n}K with R_{2π/n}K = K. New as far as we can tell, apart from the part named above; for polytopes the theorem is due to Weil (1971). In every dimension d ≥ 3 the solutions of revolution are exactly the centred ellipsoids of revolution and the centred circular cylinders (new as far as we can tell). Earlier results: linear images of products of segments, planar symmetric convex bodies and balls are fixed points (known in substance); for zonoids of revolution the equation is one scalar equation; the cylinder repels small strictly convex perturbations. Two later preprints of O. Abas (27 December 2026, unrefereed). (1) For every d ≥ 3 each solution is a linear image of a product of segments, planar symmetric bodies and solutions of dimension at least 3 that are real-analytic with positive curvature (proof of this theorem read by two readers of this project, no gap found, not audited); solutions with the symmetry O(k) × O(d − k) are ellipsoids or products of two balls (statement read). (2) For every d ≥ 3 the solutions close to an ellipsoid are ellipsoids (statement read, proof not checked; for d = 3 also proved here). New on 29 December 2026: for every d ≥ 3, solutions whose surface area measure has a continuous positive density have at least a fixed Banach–Mazur distance from the cube, and in ℝ³ from every prism, parallelepipeds included (new as far as we can tell; no preprint is used). Conditional on the preprints of Abas: every solution close to a cube is a linear image of a product of segments and planar bodies; the solutions that are not linear images of products of segments, planar symmetric bodies and balls, if there are any, form a compact set modulo linear maps (for d ≥ 4 with the result on direct sums above); in ℝ³ the supremum of |ΠK|/|K|² over the strictly convex solutions is less than 8. Idea: choose the vertices of a random simplex among the facet normals of K, with probability proportional to their determinant; the entropy of a facet minus the entropy of a vertex is a sum of conditional mutual informations plus a geometric term; for a solution this difference changes its sign if K is replaced by ΠK, but near a cube it is positive for both bodies. A sufficient condition for the complete answer, still open: S(ΠK) ≤ S(K) for all solutions with a density, with equality only for ellipsoids, where S(K) is the relative entropy of the cone measures of K and of its polar body minus log(|K||K°|), an invariant of Paouris and Werner. Open, one question for every d ≥ 3: is every real-analytic solution with positive curvature an ellipsoid?'
  short_title: 'Fixed points of the projection body operator: in ℝ³, solutions that are not strictly convex are prisms, and there are no other solutions near ellipsoids; solutions with a density are not close to a cube (every d ≥ 3) or to a prism (d = 3); bodies of revolution'
  status_refs:
  - label: C. Saroglou, Adv. in Appl. Math. 67 (2015) — in ℝ³ every solution of Π²K = cK has 6|K| ≤ c ≤ 8|K|, with c = 8|K| only for centrally symmetric cylinders
    url: https://doi.org/10.1016/j.aam.2015.03.004
    locator: Thms 1.2, 1.4
  - label: P. McMullen, Monatsh. Math. 104 (1987) — the centrally symmetric polytopes with ΠP = 2P
    url: https://doi.org/10.1007/BF01294650
    locator: Thm 3
  - label: W. Weil’s question in the AIM problem list on Fourier analytic methods in convex geometry
    url: http://aimpl.org/fourierconvex/1/
    locator: Problem 1.44
  - label: S. Chen, Y. Feng, Y. Li, D. Xi, L. Xu, preprint (August 2026, unrefereed) — Petty’s inequality for n = 3; for solutions of Π²K = cK it gives c ≥ (3π²/4)|K| with equality only for ellipsoids, but no classification
    url: https://doi.org/10.5281/zenodo.21828435
    locator: Thm 1.1
  - label: A. Vázquez, public repository (18 December 2026, no longer public on 29 December 2026; unrefereed; automated assistance disclosed by the author; proof read by two readers of this project) — for every d each solution is a linear image of a product of segments, planar symmetric bodies and smooth solutions of dimension ≥ 3 whose generating measure has full support
    url: https://github.com/aadrianvv/kiwi-math-slopdrop/blob/main/results/discrete-geometry-and-tilings/s1297-second-projection-zonoid-contact/weil-second-projection-body-smooth-factor-reduction.md
    locator: statement 1
  - label: O. Abas, Fixed points of the second projection body operator are analytic or split, preprint (27 December 2026, unrefereed; automated assistance disclosed by the author; proof of Theorem 1 read by two readers of this project) — for every d ≥ 3 each solution is a linear image of a product of segments, planar symmetric bodies and real-analytic solutions of dimension ≥ 3 with positive curvature
    url: https://doi.org/10.5281/zenodo.25693580
    locator: Thm 1, Cor. 2; Thms 5, 7
  - label: 'O. Abas, Iterated projection bodies near ellipsoids: sharp convergence rate without regularity assumptions, preprint (27 December 2026, unrefereed; not checked by this project) — for every d ≥ 3 every solution close to an ellipsoid is an ellipsoid'
    url: https://doi.org/10.5281/zenodo.25693637
    locator: Thm 1, Cor. 2
  - label: G. Paouris, E. M. Werner, Proc. Lond. Math. Soc. 104 (2012) — the affine invariant S, a relative entropy of cone measures, that is used in the sufficient condition; nothing on fixed points
    url: https://doi.org/10.1112/plms/pdr030
    locator: Section 3 (arXiv:0909.4361)
  papers:
  - projection-body-fixed-points
  - busemann-petty-revolution
  - projection-body-fixed-points-3d
  - projection-body-entropy
```

## (b) Line for `catalog/openness/D_convex.md`

```
- 2026-12-29 (17:46 PT), N108: status unchanged (STILL OPEN). New in this project (target `projection-fixed-points-3`, hostile audit and blind reconstruction passed; paper `projection-body-entropy`, draft): for every d ≥ 3 no solution of Π²K = cK whose surface area measure has a continuous positive density is close to a cube, and in ℝ³ none is close to a prism, parallelepipeds included. This was the open case named on the sheet. With the two preprints of O. Abas of 27 December 2026 (unrefereed) the solutions that are still unknown form a compact set modulo linear maps. The question that is left is the same: is every real-analytic solution with positive curvature an ellipsoid? It would be enough to prove S(ΠK) ≤ S(K) for solutions, S the affine invariant of Paouris and Werner (Proc. LMS 104 (2012)); this is open.
```

## (c) Files

New:
- `paper/projection-body-entropy/main.tex` (md5 3e20cc2df676b3abc77405e4e7c9915b), `main.pdf`, `STATUS.md`, `code/test_monotone_revolution.py`
- `targets/projection-fixed-points-3/AUDIT.md`, `INTEGRATION.md`

Changed:
- `problems/N108-fixed-points-of-the-projection-body-operator/problem.tex` (md5 46b919fc77558815aa59a2a020ec76c4), `problem.pdf` (15 pages)

The files `constructor_A.md`, `audit_hostile_A.md`, `blind_statements_A.md`, `blind_reconstruction_A.md` of the target are in `EX/targets/projection-fixed-points-3/`; they are not copied here.

## LaTeX blocks for the sheet N108

The complete new sheet is in this folder. The changes against commit 17c220ff8 are the following.

**1. New subsection**, before `\subsection*{Earlier results}`:

```latex
\subsection*{Solutions close to a cube; an entropy identity (twelfth pass)}
\begin{theorem*}
For every $d\ge3$ there is $\varepsilon_d>0$ such that every convex body $K\subset\R^d$ with $\Pi^2K=cK$, $c>0$, whose surface area measure has a continuous positive density has Banach--Mazur distance at least $1+\varepsilon_d$ from the cube $[-1,1]^d$. For $d=3$ the number
$\varepsilon_3$ can be chosen such that these bodies have distance at least $1+\varepsilon_3$ from every prism, parallelepipeds included.
\end{theorem*}
\noindent The theorem uses no preprint. The density cannot be omitted: products of segments with planar bodies close to a square are solutions close to the cube, and their surface area measures are singular. For a given prism whose base is not a parallelogram the result of the tenth pass above is stronger, since it needs no density.

\smallskip
\noindent\emph{Consequences, conditional on \cite[Theorem~1]{Aba26a}} (a solution is a linear image of a product of two solutions of lower dimension, or it is real-analytic with positive curvature). (a) Every solution close to $[-1,1]^d$, $d\ge3$, is a linear image of a product of segments and planar bodies, and there is $\varepsilon>0$ such
that every solution in $\R^3$ whose distance to some prism is less than $1+\varepsilon$ is a prism. (b) In $\R^3$ the strictly convex solutions form a compact set modulo linear maps, and $\sup|\Pi K|\,|K|^{-2}<8$ over this set. (c) For every $d\ge3$ the solutions that are not linear images of products of segments,
origin-symmetric planar bodies and balls, if there are any, form a compact set modulo linear maps; for $d\ge4$ this also uses the result on direct sums (eleventh pass) and \cite[Corollary~2]{Aba26b}.

\smallskip
\noindent\emph{Main steps.} Let $f>0$ be a continuous even function on $S^{d-1}$. Choose random points $X_1,\dots,X_d\in S^{d-1}$ with a joint density proportional to $|\det(X_1,\dots,X_d)|\prod_if(X_i)$, and let $a_i$ be the unit normal of the span of all $X_j$ with $j\ne i$. So the $X_i$ are the vertices and the $a_i$ the facets of a random
simplex. Let $\mathrm{Ent}$ be the differential entropy with respect to the surface measure. Then
\begin{equation}\label{eq:simplex}
\mathrm{Ent}(a_1)-\mathrm{Ent}(X_1)=\sum_{m=0}^{d-3}\E\,I_m+\E\log|\det(a_1,\dots,a_d)|-\E\log|\det(X_1,\dots,X_d)|,
\end{equation}
where $I_0=I(X_1\vee X_2;\,a_1\,|\,X_1)\ge0$ is a conditional mutual information and $I_m$ is the same quantity after the projection along $X_{d-m+1},\dots,X_d$. (For $d=3$ and discrete laws this is \eqref{eq:entropy}, without the last two terms.) Let $f$ be the density of $S_K$ for a solution $K$. By Cauchy's formula
$X_1$ and $a_1$ have the laws $\bar V_K$ and $\bar V_{\Pi K}$, the normalised cone-volume measures; for $S_{\Pi K}$ in place of $S_K$ these two laws are exchanged. So the left side of \eqref{eq:simplex} changes its sign if $K$ is replaced by $\Pi K$. We show that near a cube the right side is positive for both bodies, a contradiction.

Let $\mathcal A$ be the mean distance of $S_K$ from the axes. By a linear map we make the medians of the coordinates of the deviations from the axes zero; up to $o(\mathcal A)$ this is then true for $\Pi K$ as well. The difference of the last two terms of \eqref{eq:simplex} is at least $-C\mathcal A$, and it is at least $-o(\mathcal A)$ if, up to $o(\mathcal A)$, all
deviations are parallel to coordinate planes. If they are not, then $I_0\ge c\mathcal A\log\frac1{\mathcal A}$: there is an event of probability at least $c\mathcal A$ in which both $X_1\vee X_2$ and $a_1$ are in an unusual position, and each of them is in an unusual position only with probability $O(\mathcal A)$. If they are, we project to dimension
three. Let $X$ and $Y$ be two vertices close to the plane $x_3=0$, let $Z$ be the third one, close to $e_3$, and let $a=Y\vee Z$, $b=X\vee Z$. If the information were much smaller than the probability of such triangles, then an observer at $X$ would see the same picture of the vertices on the line $a$ and of those on a random line close
to $e_2\vee e_3$; and so would an observer at a second random point $X'$ of $b$. But if the observer goes from $X$ to $X'$, these two pictures are shifted against each other by about the difference of the heights $x_3$ of $X$ and $X'$. So the law of the heights on $a$ is almost invariant under this shift. Hence the heights of two independent vertices on
$a$ differ, with high probability, by much more than those of $X$ and $X'$. As $a$ and $b$ can be exchanged, the converse is true as well, a contradiction. For prisms all heights are zero; here the density is used. The proof for the other prisms is the same argument, with a positive probability in place of $\mathcal A$.

\smallskip
\noindent\emph{A sufficient inequality (twelfth pass).} For $K=-K\subset\R^d$ with a continuous positive density $f_K$ of $S_K$ let
\[
S(K)=\int\log\bigl(f_Kh_K^{\,d+1}\bigr)\,d\bar V_K-2\log|K| .
\]
Up to the normalisation this is an invariant of Paouris and Werner \cite{PW12}; it is the relative entropy of the cone measures of $K$ and of its polar body $K^\circ$, minus $\log(|K||K^\circ|)$. It is invariant under $GL(d)$ and minimal exactly for ellipsoids. \emph{If $S(\Pi K)\le S(K)$ for all solutions $K$ with such a density, with
equality only for ellipsoids, then all these solutions are ellipsoids}, because $S(K)\ge S(\Pi K)\ge S(\Pi^2K)=S(cK)=S(K)$. If moreover \cite{Aba26a} is correct and the inequality holds in this sense for every $d\ge3$, the solutions in every dimension are exactly the linear images of products of segments, origin-symmetric planar bodies and balls. \emph{For solutions the inequality is open. For general $K$ it is false}, in every dimension $d\ge3$ and arbitrarily close to every $K_0$ with such a density that is not a solution: the functions $h_{K_0}/|K_0|$ and $h_{\Pi^2K_0}/|\Pi K_0|$ have the same integral with respect to $S_{K_0}$, so the second one is larger at some point $x_1$; if one adds to the density of $S_{K_0}$ two bumps of a small fixed mass at $\pm x_1$ and lets their width $\varepsilon$ tend to $0$, then $S(K)-S(\Pi K)$ tends to $-\infty$ like $-c\log\frac1\varepsilon$, $c>0$. At the
ball the inequality holds to second order: if $h_{K_t}=1+t\psi$ with an even smooth function $\psi=\sum_{l\ge2}\psi_l$ (spherical harmonics), then $S(K_t)-S(\Pi K_t)=\frac{t^2}2\sum_{l\ge4}(\lambda_l-d)(\lambda_l-2d)(1-\mu_l^2)\|\psi_l\|^2+O(t^3)$ with $\lambda_l=l(l+d-2)>2d$, the $L^2$ norm for the uniform probability measure, and $\mu_l=(d-1)r_l$, where $r_l$ is the eigenvalue on the harmonics of degree $l$ of the operator that takes means over great subspheres; here $|\mu_l|<1$. (A numerical test with about $1500$ zonoids of
revolution, $3\le d\le8$, had shown no violation; it contained no densities with very narrow bumps.) For $d=3$ and solutions the inequality says that $4\,I(X_1\vee X_2;X_2\vee X_3\,|\,X_1)\ge D(P_1\|P_2)$, where $P_1$ is the law of the random triangle above for $f_K$, $P_2$ is the law of the random triangle whose \emph{sides} are chosen in the same way with $f_{\Pi K}$,
and $D$ is the relative entropy. Every solution $K\subset\R^3$ with such a density satisfies, for every ellipsoid $E$ with centre $0$ and $\Pi^2E=c_EE$,
\[
\int\log\frac{f_K}{f_E}\,d\bar V_E\ \le\ \frac23\log\frac c{c_E}\ \le\ 2\int\log\frac{h_K}{h_E}\,d\bar V_E ,
\]
with strict inequalities unless $K$ is a dilate of $E$; the second inequality is a case of the comparison of two solutions above.
```

**2. "Our progress" line**, after "No regularity is assumed.":

```latex
For every $d\ge3$ no solution whose surface area measure has a continuous positive density is close to a cube, and in $\R^3$ no such solution is close to a prism (twelfth pass).
```

and at its end:

```latex
If \cite{Aba26a,Aba26b} are correct, the solutions that remain unknown form a compact set modulo linear maps.
```

**3. "Still open"**: "it cannot be close to a prism" without the restriction on the base; the last sentence ("We do not know whether …") is replaced by

```latex
No real-analytic solution with positive
curvature is close to a cube of dimension at least $3$ (twelfth pass). So, if \cite{Aba26a,Aba26b} are correct, the unknown solutions, if there are any, form a compact set modulo linear maps, away from all products of segments, planar bodies and balls. Apart from the special cases just named, nothing is known about solutions far from these bodies. It would be enough to prove the inequality $S(\Pi K)\le S(K)$ of the twelfth pass for all solutions, with
equality only for ellipsoids; for general $K$ it is false.
```

**4. Small additions:** after the theorem in dimension three and at the end of the tenth pass (reference to the twelfth pass); credits (Paouris–Werner; the expectation of Saroglou and Zvavitch); audit record and paper in the lists; `\bibitem[PW12]{PW12}`.

## (d) Open points, and what I could not do

1. The programs `code_A/` and `audit_code_A/` of the constructor and of the auditor are not in the shared folder. I did not repeat their tests. The paper and the sheet mention only my own test (1499 zonoids of revolution).
2. The variant of the two-observer proposition in the paper (Proposition 4.3 with the weaker (A3), Lemma 7.4) has been read only by me. It should be the first point of the paper audit; see `STATUS.md`.
3. *Proposal: a second blind reconstruction of D1(b)* of `targets/projection-fixed-points-petty` (solutions in ℝ³ close to a parallelepiped are prisms, without regularity; hostile audit VALID on 22 December, blind reconstruction incomplete). If it passes, Corollary B(a), (b) and (c) for d = 3 no longer need the preprint of Abas: the solutions in ℝ³ that are neither ellipsoids nor prisms would form a compact set unconditionally.
4. *Companion paper.* `paper/projection-body-fixed-points-3d` (version 1.2), Section 1.5, says that every solution close to a prism whose base is not a parallelogram is a prism. A note could be added there: "(Note added on 29 December 2026: solutions with a continuous positive density are not close to any prism, and for d ≥ 3 not close to a cube; see the paper on the entropy of random simplices.)" I did not change this paper.
5. If the second constructor proves S(ΠK) ≤ S(K) for solutions, Theorem 1.5(a) of the paper gives the classification at once; then the title, the abstract and Sections 1.2, 9 and 11 have to be changed.
6. Not opened: Weil 1971, Schneider 1987, Lutwak's survey of 1993 and some books (list in `STATUS.md`); their statements are quoted from papers that were opened.
