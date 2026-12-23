Curated by Paata Ivanisvili

# Paper audit 1: `paper/flotation-homothety-symmetric/main.tex`

- Audited version: `main.tex` md5 `a62faf677aa763cea1bb422a3d2e1957` (frozen; the same at the start and at the end of the audit of this version). The first full reading was made of the earlier version `59c249617d6a59a9091ab118d3ef504c`; every changed line was read, and Sections 4 to 9 were read again in the frozen version.
- FINAL VERSION, 17:41 PT, 21 December 2026 (first version saved at 17:34 PT).
- The report of the other referee was not opened.

## Verdict: ACCEPT WITH FIXES (0 FATAL, 0 MAJOR, 8 MINOR)

All numbered statements are correct as printed, all hypotheses are there, and all proofs are complete. The eight fixes concern the title, one missing definition, four credits, one open problem and one full stop. `code_audit1/fixes.diff` contains all of them. It applies to the frozen file with `patch -p1`; the result compiles without warnings and without overfull lines, and has 15 pages as before.

## 1. Issues and exact replacements

Every old text occurs exactly once in the frozen file.

**M1 (MINOR, title).** The title promises bodies of revolution without a condition. Theorems 1.3 and 1.4 are proved for `K = -K` only, and in the plane the statement is false without symmetry.
- old: `{The homothety conjecture for symmetric planar convex bodies\\ and for bodies of revolution}`
  new: `{The homothety conjecture for symmetric planar convex bodies\\ and symmetric bodies of revolution}`
- old: `pdftitle={The homothety conjecture for symmetric planar convex bodies and for bodies of revolution}`
  new: `pdftitle={The homothety conjecture for symmetric planar convex bodies and symmetric bodies of revolution}`

**M2 (MINOR, definition).** "Homothetic" is never defined. The word is used in the Question, in Corollary 2 and in Section 9, and the proof of Corollary 2 allows a translation and a negative ratio (`B_delta(K) = lambda K + a`, `lambda != 0`).
- old: `under an invertible linear map; its centre is $0$.`
  new: `under an invertible linear map; its centre is $0$. Two convex bodies $K,L\subset\R^n$ are \emph{homothetic} if $L=\lambda K+a$ with a real number $\lambda\ne0$ and $a\in\R^n$.`

  With this definition all quoted results stay true (a negative ratio for a sequence `delta -> 0` forces `K` to be symmetric).

**M3 (MINOR, credit).** [St1] (2006) assumes a boundary of class `C^4`; `C^2_+` is the hypothesis of [St2] (2009, Corollary 3.2).
- old: `Stancu \cite{Sta06,Sta09}, for bodies with a boundary of class $C^2_+$, and Werner and Ye`
  new: `Stancu, for bodies with a boundary of class $C^4$ \cite{Sta06} and of class $C^2_+$ \cite{Sta09}, and Werner and Ye`

**M4 (MINOR, credit).** Petty only announced the planar case with `delta = |K|/2`: "It is also true that if a Minkowski circle has constant curvature then the geometry is euclidean. However, this will be shown elsewhere." ([Pe, p. 279], page seen.)
- old: `For $n=2$ the answer is positive; this goes back to Petty \cite{Pet55}, and a proof is in`
  new: `For $n=2$ the answer is positive: this was announced by Petty \cite[p.~279]{Pet55}, and a proof is in`

**M5 (MINOR, credit).** The statement on Radon curves and 4-periodic orbits is not a result of [BB]. Its introduction says "It was observed in [7]", and [7] is a paper of Bialy, Bor and Tabachnikov.
- old: `if and only if it has an invariant curve of $4$-periodic orbits \cite{BB26}, and`
  new: `if and only if it has an invariant curve of $4$-periodic orbits (an observation of Bialy, Bor and Tabachnikov, see \cite[Section~1]{BB26}), and`

**M6 (MINOR, typography).** Display (7.9) (`eq:polar`) ends a sentence without a full stop.
- old: `\bigl((\varrho^-)^n-(\varrho^+)^n\bigr)\,d\omega` + line break + `\end{equation}`
  new: `\bigl((\varrho^-)^n-(\varrho^+)^n\bigr)\,d\omega .` + line break + `\end{equation}`

**M7 (MINOR, novelty claim).** The sentence on the known case `delta = |K|/2` names Theorems 1.2 and 1.4 only. The second case of Corollary 2 is exactly `delta = |K|/2` and is known for the same reason (then `B_delta(K)` and `K` are symmetric, and `B_delta(K)` is the centroid body).
- old: `and then Theorems~\ref{thm:buoyplane} and~\ref{thm:buoy} are statements on centroid bodies that were known; see the next subsection.`
  new: `and then Theorems~\ref{thm:buoyplane} and~\ref{thm:buoy} and Corollary~\ref{cor:buoy} are statements on centroid bodies that were known; see the next subsection.`

**M8 (MINOR, open problem).** The first open problem contains the centroid body case `delta = |K|/2`. According to the entry [Ch] of the bibliography this case is claimed for all convex bodies in an unrefereed preprint, so it should not be listed as open.
- old: `or to $B_\delta(K)$ for one $\delta\in(0,|K|)$. Must $K$ be an ellipsoid? Our proofs`
  new: `or to $B_\delta(K)$ for one $\delta\in(0,|K|)$, $\delta\ne\frac12|K|$. Must $K$ be an ellipsoid? Our proofs`

## 2. Statement by statement

| Statement | Verdict | What was checked |
|---|---|---|
| Section 1.1, (1.1) | OK | substitution; the quotation from [ANRSY, p. 94] is word for word; [ANRSY, Theorems 1.1 and 1.2] have the stated hypotheses |
| Theorem 1.1 | OK | Section 3 |
| Corollary 1 | OK | (a) <=> (b) <=> (c), (c) => (d) => (b); also for tables with corners; equivalent to Theorem 1.1 by Lemma 2.2 |
| Theorem 1.2, Corollary 2 | OK | also `lambda < 0`, `delta > \|K\|/2` and `delta = \|K\|/2` |
| Theorems 1.3, 1.4 | OK | Sections 7 and 8 re-derived line by line |
| Theorem 2.1 | OK | [MR2, Theorem 3(a), (b), (d)] read in the source: `K = -K`, `0 < delta < \|K\|/2`, no smoothness, "for every support hyperplane"; the remarks on Dupin and K. Ball are correct |
| Lemma 2.2 | OK | |
| Lemma 2.3 | OK | `<y,e(phi+eps)> = s' cos eps + tau sin eps`; the remainder is uniform for bounded `tau`; dominated convergence is justified |
| Lemma 3.1, Proposition 3.2 | OK | Section 3 |
| Lemmas 4.1, 4.2, 4.3 | OK | Section 3 |
| Remark 4.4 | OK | for the regular hexagon `h_K(theta) \|K n theta^perp\|` is constant (by hand) |
| (6.1), Lemmas 6.1 to 6.3, Section 6.4 | OK | Section 3 |
| Lemmas 7.1, 7.2 | OK | signs of `\|x_p\|^2`, `tan(beta-phi) = h'/h`; spot check on a sample body |
| Lemma 7.3 | OK | (i), (ii), the reduction to `F_phi`, both bounds; for `n = 3`, `p = 1` and `q = 1` |
| Normalization, Lemma 7.4 | OK | `x_1(psi_j)/cos phi_j` bounded; limits at both ends of the interval; upper semicontinuity of the normals at `beta_*` |
| Lemmas 7.5, 7.6, end of Section 7 | OK | all cases for `a` and `b` |
| Section 8 | OK | `t(phi) = 0` included; Lemmas 7.3 and 7.4 carry over as claimed |
| Section 9 | OK after M8 | |

## 3. The planar proofs in detail

**Lemma 3.1.** (i) If `f_Q = c != 0`, every ray meets `{Q/c = 1}`, so `Q/c > 0`; correct. (ii) The map `Q -> f_Q` is injective and constants are not in its image, so the dimension is 4; four evaluations form a basis of the dual space; `{f_Q > c}` contains `phi_1, phi_3` and not `phi_2, phi_4`; correct. (iii) `X(J)` lies on infinitely many lines through `0`, so each rational interval `J` belongs to at most two forms of norm 1. The complement of a countable set in a 2-sphere is path-connected by the argument in the text; the end points are not in the set. Symmetry is not used in (i) and (iii), only `0 in int K`. If `K` is an ellipse, (iii) still holds.

**Proposition 3.2.** Openness is the hypothesis. Closedness: a uniform limit of unimodal functions is unimodal (the degenerate cases `M = m`, `M = m + pi` give constants), and a form outside of the countable set is constant on no interval, so the limit is strictly unimodal. The path must avoid the countable set, and it does. Density and a second limit give unimodality for all forms, which contradicts (ii). Correct.

**Lemma 4.1.** The chord length in a fixed direction is strictly concave for a strictly convex body, also if `K` has corners. Two different chords with the midpoint `lambda p` would give four points of `bd K n (bd K + 2 lambda p)`. It is essential that `lambda p != 0`; this is where `lambda > 0` enters. Correct.

**Lemma 4.2.** The side of `E_+` and `E_-` is right (`<e'(phi), JX(phi)> = <e(phi), X(phi)> > 0`, `J` the rotation by 90 degrees). The point `E_-` determines the support line with `lambda K` on its left side. Correct.

**Lemma 4.3.** Step 1: the two cases (I), (II) are complete, because `alpha_+` lies in `(alpha_-, alpha_- + pi)`; the two sets of angles are intersections of two open intervals; one zero of each type at most, at least two zeros because `f` is not constant. Step 2 and Step 3 are correct; the zeros of the perturbed form in `U_1`, `U_2` exist by the signs at the end points and are unique by monotonicity. The identity (4.1) is applied to the perturbed form with the same chords, which is allowed.

**Corollary 1.** Each point of `bd K` is the end `z` of exactly one support line, so (b) is equivalent to `T(bd K) subset bd K` and to the same inclusion for the inverse; both together give equality. (b) => (c) uses only `t' = <y, e'>`; [MR1, Lemma 7] has the same content (read). Correct, also for tables with corners, for example `Gamma = K_delta` for the square.

**Lemma 6.1, (6.2), Lemma 6.2.** `delta g' = (2/3) l^3 e'`; `<nu, e'(phi)> d(arc length) = -dw` with the counterclockwise orientation; the boundary terms vanish because `w = 0` at the ends; the derivative under the integral is justified, `dQ` has no atoms. The third claim needs that the centroid is `0`, and only this.

**Lemma 6.3.** The definition of "at most four sign changes" and the hypothesis on constancy give at most four nodes. No node in `A`: contradiction with the first moment. One node: the line through `c` and the node meets `A` only in the node. Two nodes on each side: `L(c) < 0` for both choices of `L`, so both integrals of `dQ` are negative, but their sum is `0`. Correct. The number four is sharp (test 3).

**Section 6.4.** Step 1: openness in `C^1`, closedness by Lemma 6.3; the start form has the four simple zeros `0`, `pi` and one in each open half. Step 2: the linear system has the solution `b = -h'/h`, `a = (r - h'b)/h`, `d = 1`; `d = 0` gives `Q = 0`. A continuous map of a circle into a countable set is constant. Correct.

## 4. Tests

Scripts in `code_audit1/`; they are evidence only.

1. `check_planar.py`: both identities of Lemma 6.2 (with `g` in place of `lambda X`), `t' = <c,e'>` and `delta g' = (2/3) l^3 e'` for a body without symmetry, `delta/|K|` = 0.15, 0.4, 0.7: errors at most 5e-10 for the first identity and 1.1e-6 for the others (difference quotients). `int L dQ` over the closed curve is 0 for centroid 0 and not 0 after a shift.
2. `check_flot.py`, `check_billiard.py`: square, regular hexagon (a Radon curve), lens (two corners, arcs of circles), stadium (segments and arcs of circles), `l_4` and `l_1.5` balls: the contact point is the midpoint of the chord, `t + t'' >= 0` up to rounding (equal to 0 on intervals for the square, where `K_delta` has corners), and the outer billiard about `K_delta` maps `bd K` to itself. `t/h` is not constant for any of them.
3. `check_lp2.py`: Lemma 6.3 as a linear feasibility problem with random convex curves, chords and nodes: 0 of 300 cases with two nodes and 0 of 1500 cases with four nodes are feasible; with six nodes 173 of 300 are.
4. `check_corner_chords.py`: exactly one chord with a given midpoint for the lens (also below the corner) and for `l_p` balls; for the square there are infinitely many, so strict convexity is needed in Lemma 4.1.
5. `check_rigidity.py`: the linearized equation at the disc has no solution `cos(k phi)` for even `4 <= k <= 40` (flotation, all `delta`) and for `3 <= k <= 40` (buoyancy, all `delta`); for flotation and `k = 5, 9, 13` it has one, in agreement with the asymmetric solutions of [ANRSY]. For 240 symmetric bodies without second harmonic the defects `osc(t/h)` and `osc(h_B/h)` are at least 0.076 and 0.386 times `osc(h)`; for flotation the constant decreases for `delta -> |K|/2`, as it must because of the Radon curves.
6. `check_rev.py`: (7.4), (7.5) and Lemma 7.1 on a sample body, for `(p,q) = (1,2)` and `(2,1)`.

## 5. Literature

**Read and in agreement with the text** (hypotheses and numbers): [ANRSY] pp. 93-94; [MR2, Theorem 3]; [MR1, Section 1, Lemmas 3 and 7]; [WY, Theorems 1 and 2]; [FRSY, Theorems 5.1 and 5.2]; [Za, Question 2, Sections 2.3 and 3.3]; [Pe, p. 279]; [BMS, Theorem 6.2]; [Re, Theorem 1]; [Ch, Corollary 10.3] and the abstract of the second preprint; [Sh] (abstract; 30 April 2026); [JC, Section 1, Theorem 1]; [AT, Section 2]; [Bi, Theorem 1.1]; [BM, Theorem 8]; [BT, Theorem 2]; [BB, Section 1]; [HSW, Section 1]; [RMS, Section 1]; [St2, Corollary 3.2]; abstracts of [Ta1], [Ta3], [BMSh], [St1] and of the companion paper [Iv]. Bibliographic data compared with the registries for all entries with a DOI: no error.

**Not opened:** [ANRY], [BL], [BP], [Da], [MS], [Sc], [SW1], [SW2], [Ta2]; the statements quoted from them are standard, and those of [BP], [SW2] are confirmed by [Za] and [WY].

**Outer billiards.** Search for an earlier proof of Corollary 1 (a) => (d): arXiv (outer or dual billiard with homothetic, ellipse, invariant curve), web, the survey [BM], and Bialy, Bor and Tabachnikov, *Self-Baecklund curves in centroaffine geometry and Lame's equation* (2022). The last paper treats chords whose midpoints form a "middle curve", and its rigidity results are for the rotation numbers of period 3 and 4, not for a middle curve that is homothetic to the curve. [JC] states the question as open in 2015. No earlier proof found; the claim "As far as we know, these results are new" is justified.

**Flotation and buoyancy.** arXiv search for "homothety conjecture", "bodies of flotation", "body of buoyancy", "Ulam floating": nothing beyond the papers cited.

## 6. Writing

Author line, Acknowledgments, macros, labels and citations are in order: no undefined symbol, no uncited or missing entry, no overfull line. The abstract and the introduction claim nothing beyond the theorems, except for the title (M1) and the omission in M7.
