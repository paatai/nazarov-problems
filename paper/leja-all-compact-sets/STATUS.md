Curated by Paata Ivanisvili

# STATUS: paper/leja-all-compact-sets

**Status: DRAFT, paper audit pending** (two paper audits to come)

*Lebesgue constants of Leja points in the plane: an upper bound for all compact sets*. Version 0.9, 30 December 2026, 11:21 PT. Problem N162 (solved, the answer is no; this paper treats the size of the growth, a question of our own; after V. Andrievskii, F. Nazarov, J. Approx. Theory 275 (2022), arXiv:2111.04607). Written by the integrator of the package n162v6.

| | |
|---|---|
| Pages | 15, 14 references, `amsart` |
| `main.tex` | md5 55bd4de6554bb777cc4ea5e9218ad6b5 |
| Build | three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or underfull boxes |
| Sources | `targets/leja-general-3/constructor_B7.md` (md5 43a177755d6ccec3049dfb1761fca4d4) and `blind_reconstruction_B7.md` (md5 77ad3e560641f3c5346b5274d932b38c); for Section 6 `constructor_B5_v2.md` and `blind_reconstruction_B5.md` |
| Checks of the sources | `targets/leja-general-3/AUDIT.md`, Sections 8 to 12 (B5) and 13 to 17 (B7) |
| Programs | `code/` (evidence only) |

## Main results

- **Theorem 1.** For every infinite compact K, every tau-Leja sequence, n >= 2, k < n: ||w_n|| <= diam K (e diam K/delta_n)^{s_n} |w_n'(x_k)|, s_n = C(tau) log^2 n log(2+log n), delta_n = smallest distance between two of x_0,...,x_n; the same bound for Lambda_n; a lower bound for |w_n(z)| at all points z of the plane.
- **Corollaries 2, 3.** Regular sets with n G(d) <= 1: Lambda_n <= exp(C log(e/d) log^2 n log(2+log n)), and the points in all windows of indices are distributed like the equilibrium measure up to the same error; uniformly perfect sets: exp(C log^3 n loglog n).
- **Theorem 4.** Weighted Leja sequences: (a) the exponent C(1+log(1/tau)) sqrt(n) for every weight; (b) no exponent smaller than c sqrt(n)/log n is possible for weights that depend on n; (c) an Ahlfors regular continuum with the loss exp(c log^2 n).
- **Corollaries 5, 6.** One fixed continuous weight: exp(C sqrt(n) log n). The quotient I_tau of the Key Lemma for separated points of the plane: log I_tau <= C(1+log(1/tau))(D/Delta)log(eD/Delta), and log I_1 >= c D/Delta occurs.

## What comes from where, and how it was checked

| Paper | Source | Checked before the paper |
|---|---|---|
| Lemma 2.1, Lemma 2.2 | B7, Lemmas 1, 2(a), with other numbers (100 and 50 in place of 22 and 20) | hostile audit |
| Lemma 2.3(a) | B7, Proposition 1(a); new short proof by reciprocity (Lemmas 2(b), 3 of B7 are not needed) | statement: hostile audit; proof: one reader |
| Lemma 2.3(b), (c) | **new** (exact formula for the sum of p_t^2 lambda_t; it replaces the energy argument of B5, Theorem 3) | one reader, numerical test |
| choice eps = delta^2/100, bounds (2.5) | **new**; it makes all self-energies comparable to log(10/delta) and gives log(2+log n) instead of log(2+L_n log n) | one reader, numerical test |
| Proposition 3.1, Lemma 3.2 | B7, Proposition 1(b), (c), Lemma 4 | hostile audit |
| Lemmas 4.2, 4.3, 4.4 | B7, (3.1), (3.2); the count of the cells follows the blind reader (his Lemmas A4, A5 and Section A.5) | both reports; this combination: one reader |
| Theorem 1(ii) for all z, (iii) without regularity | **new** (short) | one reader |
| Corollary 2(i)-(iii), Corollary 3 | B7, Theorem 2, Remark 1 of its Section 5; blind reader, Part B | both reports |
| Corollary 2(iv) | method of `leja-planar-sets`, Section 8, with the new bound | one reader |
| Theorem 4(a) | B5, Theorem 3 (greedy chains), new proof | statement in an equivalent form: both reports on B5 |
| Theorem 4(b), (c) | construction of the blind reader of B5 (Statements 3, 4); in (c) the simpler set of B5 with circles of radii 4^{-i} | both reports on B5 have this type of statement; the present set: one reader, numerical test |
| Corollary 5 | **new** | one reader |
| Corollary 6, Remark 6.4 | `constructor_B5_v2.md`, Section 7; (c) with the present set K_o | one reader |

## What a paper auditor should attack

1. Lemma 2.1: the numbers 2, 50, 100; the case that the infimum is approached at infinity.
2. Lemma 2.3: the two computations of B; the case t = j in (b).
3. (3.3) and (3.7): the signs of the omitted terms; Lemma 3.2 is used for h_a at indices i >= b > a.
4. Section 4.1: the pair (j,n) is the extremal one and the chain lives on x_0,...,x_n, while kappa and the bound 1/N belong to N.
5. Lemma 4.4: pairs in consecutive visited blocks only; the oscillation inside one block is contained in the telescoping sum (4.2).
6. The elimination of Y in Section 4.4 and the dependence on tau.
7. Theorem 1(iii): no regularity of K is used near the nodes.
8. Section 5: (5.3) and the maximum principle in the unbounded component; the area integral near the nodes.
9. Theorem 4(a) for finite K (used in Corollary 6); Corollary 5: separation for a weighted sequence.
10. Proposition 6.3 and the two applications: (6.3) with alpha = 1 and alpha = p; the points lie in the set K_o.
11. The comparison with the literature: weighted Leja sequences (references 10, 11), `leja-planar-sets`.

## Not in this paper

The criterion "no crowds" and the chain inequality with discs of natural size (text B6) and the theorem on nodes on all segments (B5, Theorem 1) belong to the question on connected sets and to `leja-graphs-cantor`. They are on the sheet N162, results (j) and (b).
