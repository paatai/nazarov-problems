Curated by Paata Ivanisvili

# Addendum to paper audit 2 of `paper/skeleton-topology`, version 3

22 December 2026, 02:51 PT. The report `AUDIT_paper_2_v3.md` (md5 `3714d73e3f84f3d3efe6a456183f7bd1`, 02:33 PT) is unchanged, because `STATUS.md` cites this md5. This file contains what I did after the report had been merged.

## 1. The merged version (`main.tex` md5 `73f2d6017759727cc1a5d3f179ec8906`, 45 pp.)

I compared it with the audited file sentence by sentence and compiled it (four runs, no warnings, same text as `main.pdf`).

- All 7 fixes of my report are in. In fixes 2 and 4 the wording is combined with the other audit; both new texts are correct. The wording of `without_iva3.diff` is used, so nothing in the paper depends on the next version of [Iva3].
- **Remark 2.7 (metrics of nonpositive curvature) is new. I checked it line by line: statement correct, proof complete and correct.** So it now has three readers. Points checked: q = ¼\|ζ−s_0\|⁴p and p(0) = 4q(1); the density a²q(aω+ib) after an automorphism; 1/w+w−2 = 4/(ω²−1), and 2∂_xg = −Re 4/(ω²−1); Δ(xg) = 2∂_xg; the bounds (2.11) for \|ω−1\| ≥ ½, with \|ω\| ≤ 3\|ω−1\|; the cross terms in (2.12); η = −log\|ω−1\|+O(1) at 1; the order of the limits τ, then ε and R; q_τ decreases to q everywhere, so q(1) is the right value; strictness by Herglotz' theorem. Test: `check_curv.py`, 400 densities, no violation.
- [DJY26]: title, authors, number and the statement about complete surfaces agree with the abstract page.
- No further fix.

## 2. Optional: every finite plane multigraph is a finite *induced* subgraph (`optional.diff`)

Section 12(1) of the paper says about finite induced subgraphs of K (finite sets of vertices with all edges of K between them): "we do not know whether there is a restriction for these". **There is none.** `optional.diff`, md5 `45f1d8713922122c269b6e6cd5c41d64`, to be applied to `main.tex` md5 `73f2d601…` with `patch -p1` (48 pp., no warnings), adds Section 11.6 with

- **Theorem 11.5.** For every finite plane multigraph Γ and every k, with positive probability K has a finite induced subgraph that is equivalent to Γ and each of whose bounded faces contains at least k zeros of f. Almost surely, for all Γ and k, there are infinitely many pairwise disjoint ones.

It also changes one phrase of the abstract, two sentences in Section 1.8 and the last sentences of Section 12(1). **The proof is complete, but so far only I have checked it.** It needs a second reader before it is used.

*Idea.* Let O be a thin neighbourhood of Γ, with bulges at the vertices and one neck on every edge. Its torsion function T (ΔT = −2 in O, T = 0 on ∂O) has one maximum for every vertex and one saddle for every edge, and its critical graph is equivalent to Γ (Lemma 11.6). Put the zeros on a level curve {T = τ} near ∂O in equilibrium with the outside. Then the averaged potential is constant on this curve and larger on both sides. Between two neighbouring zeros there is exactly one saddle, and one of its two ascending separatrices leaves the neighbourhood and cannot return. So the only edges of K between the chosen maxima are those of Γ.

*What a second reader should check first.*
1. Lemma 11.6, Step 3: the third relation in (11.3) (the commutator of ∂_t and Δ, the value of ∂_tT on the sides).
2. Lemma 11.6, Step 5: ∂_xT < 0 at the mouths, by the maximum principle; and Step 7 (the trajectories stay in Q_e).
3. (11.4), the splitting of W∘Ψ with 0 < a < m_γ, and (11.5).
4. The model Λ_α(u) = log\|e^{iu}−1\|+αy with 0 < α < 1, and (R1), (R2).
5. The last paragraph: an edge of K with both end points in the graph cannot come from a saddle outside R·O* or in R·Z.

*Numerical tests* (floating point, evidence only). `check_induced.py`: Γ = one edge, O = Neumann's oval, 600 and 1200 zeros. All 268, respectively 535, saddles between neighbouring zeros have one branch that ends at one of the two maxima in O and one that leaves for good; the only edge between the two maxima is that of the neck. `check_thin.py`: Lemma 11.6 for a loop with a pendant edge inside; the torsion function has exactly two maxima, at the two vertices (up to grid artefacts of relative size below 5%).

*Remark for the coordinator.* Theorem 11.5 contains Theorem 1.13, and its proof does not use Sections 11.2–11.5. After a second check these sections could be dropped, which would bring the paper back to about 45 pages. The line "Induced subgraphs: neither a restriction nor a proof that there is none" in `targets/skeleton-configurations/AUDIT.md` would then be answered too.

## 3. New files in `code_audit2_v3/`

`ADDENDUM.md` (this file), `optional.diff`, `check_induced.py`, `check_thin.py`, `check_curv.py`, each with its output in a `.txt` file. The outputs of the three programs of the report, there called `.out` files, now also have the ending `.txt`, because the repository ignores `*.out`.
