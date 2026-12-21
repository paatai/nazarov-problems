Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `riesz-wolff-separated` (N041, N045, N056)

EARLY VERSION (first save, 15:45 PT, Dec 21, 2026). Files read: the rules file, `blind_statements_A.md`, `targets/ROLES.md`, the three
problem sheets. Nothing else in the target folder, no git history.

| Claim | Verdict | Status of the argument |
|---|---|---|
| P1 (main) | VALID | complete proof sketched below; write-up in progress; `3Q` can be replaced by `Q` |
| P2 | VALID | complete proof; the term `Lambda^2 mu(E)` (and the growth hypothesis) turns out to be unnecessary |
| P3 | VALID | follows from P1 plus the standard density argument; explicit example |
| P4 | in progress | literature check to be done |

Route. Write R mu = sum over cells P of T_P, where T_P(x) is the interaction of x with P minus the child containing x.
(1) |T_P| <= C D(P) (children are packed at the d-dimensional scale n^{-1/d}, and s < d). (2) Testing T_P against x - x_P and
symmetrizing gives the virial identity  int T_P.(x-x_P) dmu = (1/2) iint |x-y|^{1-s} dmu dmu  over pairs in different children, hence
||T_P||^2 >= c D(P)^2 mu(P) with c independent of n. (3) int_P T_P dmu = 0 by oddness, and T_{P'} oscillates on a cell k generations
below P' by at most C 2^{-k} n_0^{-kappa/d} D(P'), kappa = min(1,d-s)/2. So the off-diagonal terms are at most C n_0^{-kappa/d} times the
diagonal ones and are absorbed for n_0 large.
