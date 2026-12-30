Curated by Paata Ivanisvili

# STATUS: target leja-general-3 (problem N162, Lebesgue constants of Leja points in the plane)

30 December 2026, PT. N162 is **solved**, the answer is **no**: polynomial growth fails for some uniformly perfect plane sets. That theorem is in `../leja-general-2` (`constructor_A2_up.md`; paper `paper/leja-superpolynomial-uniformly-perfect`, final). This folder contains the texts of constructor B: positive results, upper bounds, and the counterexample on a connected set. All checks were made by automated readers, not by human referees.

Notation: tau-quasi Leja sequence x_0, x_1, ... of K; w_n = prod_{i<n}(z-x_i); Lambda_n = Lebesgue constant of x_0,...,x_{n-1}; delta_n = smallest distance between two of x_0,...,x_n. "Level 1": the blind reader had only the statements. "Level 2": also the statements of key lemmas, without proofs.

| Text | What it proves | Hostile audit | Blind reader | Where |
|---|---|---|---|---|
| `constructor_B.md` | polynomial growth: outer boundary in disjoint simple polygons and polygonal arcs | valid | level 1 | contained in the next one |
| `constructor_B2.md`, `constructor_B2_curved.md` | the same for finite unions of segments; graphs with C^4 edges without cusps | valid with fixes | level 2 (segments); none for curved edges, but derived again in both paper audits | sheet (b)(1); paper `leja-graphs-cantor`, final |
| `constructor_B3.md` | the same for uniformly perfect and uniformly disconnected sets | valid with fixes | level 1 | sheet (b)(3); same paper |
| `constructor_B4.md` | the same for outer boundaries in disjoint C^{1,alpha} curves and arcs | valid | level 1 | sheet (b)(2); same paper |
| `constructor_B5_v2.md` | points on all segments, constants independent of gaps; size of the quotient I_tau in the plane; weighted sequences | valid with fixes | first part level 2, the rest level 1 | sheet (b), (h); the part on I_tau: paper `leja-all-compact-sets`, final |
| `constructor_B6_v2.md` | chain inequality; criterion "no crowds" | valid with fixes | level 1 | sheet (j); not in a paper |
| `constructor_B7_v2.md` | all infinite compact sets: exponent C(tau) log^2 n loglog n of diam K/delta_n; uniformly perfect: exp(C log^3 n loglog n) | valid | level 1 | sheet, formula (U); paper `leja-all-compact-sets`, final |
| **`constructor_B8_v2.md`** | all infinite compact sets, diam K = 1: log(‖w_n‖/\|w_n'(x_k)\|) and log Lambda_n <= C(tau) L log n (log L)^7, L = 10+log n+log(1/delta_n); uniformly perfect: Lambda_n <= exp(C log^2 n (1+loglog n)^7) | valid, 5 cosmetic remarks | level 2; some constants differ, no effect on the theorems | sheet, "The best known upper bound"; not in a paper |
| **`constructor_B9_v2.md`** | tau_0 = e^{-6}: (1) one continuum and one infinite tau_0-quasi Leja sequence with min_k \|w_n'(x_k)\| <= n^{-A}‖w_n‖ and Lambda_n >= n^A/diam K for every A and infinitely many n; (2) closed Jordan domains with analytic boundary, finite sequences | valid, 5 small remarks | level 1, a second complete proof (`blind_reconstruction_B9.md`) | sheet, "Connected sets"; not in a paper |

The audited texts of B5 to B9 are kept unchanged next to the versions 2. Details of all checks, md5 sums, remarks and where they are carried out: `AUDIT.md`. What went where: `INTEGRATION.md`.

## Connected sets: what is proved and what is open

- Proved for tau <= e^{-6}: polynomial growth is **false** for tau-quasi Leja sequences of continua, and there is no polynomial bound with constants depending only on tau for all closed Jordan domains with analytic boundary.
- Proved for every tau in (0,1]: polynomial growth, with constants that depend on K, for the classes in (a), (b), (d), (e) of the sheet, among them polygons, C^{1,alpha} curves, and each single domain in B9, Theorem 1. For every continuum Lambda_n <= exp(C(tau) log^2 n (1+loglog n)^7).
- Open, as far as the checked results go: tau = 1 and e^{-6} < tau < 1 for all continua; every quasicircle, closed quasidisc, Lipschitz graph, curve with cusps, for every tau; any rate.

## Open for all uniformly perfect sets

The largest possible growth (a question of our own): between "faster than every power for infinitely many n" and exp(C log^2 n (1+loglog n)^7). A geometric condition that is equivalent to polynomial growth.
