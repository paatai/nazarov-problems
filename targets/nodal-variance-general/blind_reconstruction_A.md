Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): variance of the number of nodal components of Gaussian ensembles

Started 2026-12-22, 04:03 PT. Input: `blind_statements_A.md` (md5 b1dde57b9ccfb38f8c81db445f549156) and nothing else of the target folder. WORK IN PROGRESS.

## Verdict table (state 04:15 PT)

| claim | verdict | where |
|---|---|---|
| Theorem 1 | in progress (plan complete) | §1 |
| Theorem 2 | in progress | §2 |
| Theorem 3 | not yet examined | |
| Corollaries 4, 5 | not yet examined | |
| Theorems 6, 7, 8, Lemma, Corollaries 9-11 | not yet examined | |

## Plan for Theorem 1

1. N changes only when the field passes a singular zero p, by a jump j(p) in {-1,0,1}.
2. Covariance formula: Var N = int_0^1 dt iint K(p,q) E[ j(p;f1) j(q;f2) |det D^2 f1(p)| |det D^2 f2(q)| delta(U1(p)) delta(U2(q)) ] dp dq, (f1,f2) two copies with correlation t.
3. Weakly correlated pairs (|J| <= delta): the density is bounded, contribution <= C iint |K|.
4. Strongly correlated pairs of cells: Cauchy-Schwarz in the noise parameter reduces to one cell; there the integral over the cell squared is <= C (1-t)^(-1/2). Contribution <= C #(strong pairs) <= C iint |J|^2.
