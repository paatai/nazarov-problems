Curated by Paata Ivanisvili

# STATUS: paper/square-function-sio-averages

Status: DRAFT, paper audit pending

- **Title:** From a square function to singular integrals: averages with cancellation in place of energies. Version 2.1, 29 December 2026, 23:36 PT, 22 pages, 20 references, `amsart`.
- **Problem:** N058 (question of Jaye, Nazarov and Tolsa, 2018, arXiv:1612.04754, p. 6): a proof of (iii) => (ii) or (ii) => (i) that does not go through the energies (iv). Here for all pairs 0 < s < d, by compactness.
- **Target:** `targets/riesz-implications-2/` (`AUDIT.md` there: two hostile audits VALID WITH FIXES, all fixes built in; two blind reconstructions PROVED, each with a proof of its own; the frame of no. 1 is used here).
- **main.tex:** md5 1c992c659ecf0761087f0bf0b2aa7ec9. No proof uses a computation.

## Why a new paper and not a new version of an old one
There are two final papers on N058: `square-function-direct` (0 < s <= 1, 15 pages) and `square-function-riesz-all-odd-kernels` (s > 1, positive pairs, 30 pages with certificates; three readings). Their subject is a direct proof without compactness, and the Riesz transform alone. The new result has another method (weak limits of random zooms), another main statement (averages with radial cancellation), it covers all pairs (also d = 1) in one proof, and it says nothing about the Riesz transform alone. Of the old papers it needs only five pages (Sections 8 and 9 of the second one), which are repeated here in a slightly different setting. Both old papers stay correct as they are; `INTEGRATION.md` proposes a dated note for each of them.

## Statements, sources, checks (H1, H2 = hostile audits, B1 = blind reconstruction no. 1 of the target)
| Paper | Source | Checks |
|---|---|---|
| Theorem 1.1 | statement without the term Lambda^2 nu(R^d): B1; with the term: `constructor_A.md`, Theorem 1 | H1, H2 (with the term), B1 |
| Theorem 1.4 (local inequality) | B1, Proposition 5 (there with the weights (1+abs(i))^{-2}) | B1 and the integrator |
| Section 3 | integrator, from B1 (local inequality) and the constructor (bounds at all scales) | one reader so far |
| Sections 4, 5 | `constructor_A.md`, Sections 4, 5, shortened by H1, Issue 7 | H1, H2; other proofs in B1 |
| Section 6 | `constructor_A.md`, Section 6; new: the factor 2^i in (6.2) and (6.6) | H1, H2; another proof in B1 |
| Theorem 1.2, s > 1; Sections 7, 8 | `constructor_A.md`, Section 2; text from `square-function-riesz-all-odd-kernels`, Sections 8, 9 | H1, H2, B1; the text also by the paper audits there (for positive pairs) |
| Theorem 1.2, s <= 1; Lemma 9.1 | H2, fix F2 | author of H2 (= integrator) and the three members of the status panel |
| Remark 9.2 (the older results for s <= 1 from those for s + 1) | panel, member C, remark 4 | member C and the integrator; no proof in the text, not used |
| Corollary 1.3; Lemma 9.3 | `constructor_A.md`, Corollary 3; `square-function-direct`, Lemma 2.2 | H1, H2, B1; T1 theorem quoted |
| Proposition 1.5, Section 10 | H1, Lemma A | H1 and the integrator |

## What a paper auditor should attack first
1. Section 3.1: (3.1) and the absorption, first for delta > 0 (weights (1+abs(i))^{-3}, the term with abs(i) Lambda^2 nu(R^d)), then for delta = 0.
2. Section 3.2: the bounds (3.3)-(3.6) and Lemma 3.1; nothing may depend on j. Then (6.2) with the factor 2^i, (6.6), and Step 2 of Lemma 6.4: the constants there do not depend on i, and 2^{3i/2} is small compared with 2^{2i}.
3. Section 9.1: Lemma 9.1 (integration in the additional variable preserves the radial cancellation; the boundary terms) and the limit R -> infinity.
4. Lemma 7.1 and Proposition 7.6 without a cut-off of the scales: absolute convergence, interchange of sums and integrals, the constants in l.
5. Lemma 6.2: the constant in front of Theta_j in (6.11); the choice of the points y_b.
6. Section 10: that nu is a multiple of H^k on a k-dimensional subspace in the ball of radius 2; the case s an integer.
7. Section 1: the comparison with the literature ([JNT18, Theorems 3.1, 3.2, Sections 8 and 11], [CPT16], [Tol17]); the exact form of the T1 theorems that are quoted.

## Version history
Version 1 (29 December 2026, 23:17 PT, md5 014ec3720b6d8cf2a2cc67388275aab9): random zooms, Theorem 1.1 with the additional term. Version 2: the local inequality of the blind reconstruction as Theorem 1.4, Theorem 1.1 without the additional term, no probability theory; the rest unchanged.
Version 2.1: Section 1.4 (2) sharper (what is different from (iv) for integers s; after the reports of the status panel), Remark 9.2. No theorem or proof changed.
