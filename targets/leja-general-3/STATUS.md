Curated by Paata Ivanisvili

# STATUS: target leja-general-3 (problem N162, Lebesgue constants of Leja points in the plane)

30 December 2026, PT. N162 is **solved**, the answer is **no**: polynomial growth fails for some uniformly perfect plane sets. That theorem is in `../leja-general-2` (`constructor_A2_up.md`; paper `paper/leja-superpolynomial-uniformly-perfect`, final). This folder contains the texts of constructor B: positive results, upper bounds, and the counterexamples on connected sets. All checks were made by automated readers, not by human referees.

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
| **`constructor_B9_v2.md`** | tau_0 = e^{-6}: (1) one continuum and one infinite tau_0-quasi Leja sequence with min_k \|w_n'(x_k)\| <= n^{-A}‖w_n‖ and Lambda_n >= n^A/diam K for every A and infinitely many n; (2) closed Jordan domains with analytic boundary, finite sequences | valid, 5 small remarks | level 1, a second complete proof (`blind_reconstruction_B9.md`) | sheet, "Connected sets", part (3); its result (1) is contained in B10; not in a paper |
| **`constructor_B10_v2.md`** | Leja sequences, tau = 1: (1) one continuum K with connected complement and one point x_0 such that every Leja sequence of K which starts at x_0 has min_k \|w_n'(x_k)\| <= n^{-A}‖w_n‖ and Lambda_n >= n^A/diam K for every A and infinitely many n; (2) finite version: a closed Jordan domain with analytic boundary and finitely many analytic arcs attached to it. Uses B9 | valid, 6 cosmetic remarks; one inequality is **computer-assisted**, certified with ball arithmetic | level 1, a second complete proof (`blind_reconstruction_B10.md`) | sheet, "Connected sets", parts (1), (2); not in a paper |
| **`constructor_B12_v2.md`** with `constructor_B11_lemmas.md` | tau = 1, a rate: one continuum K with connected complement and one point x_0 such that every Leja sequence of K which starts at x_0 has min_k \|w_n'(x_k)\| <= exp(-c (log n)^{5/4} (loglog n)^{-1/2})‖w_n‖ for infinitely many n. Uses B9, B10 | valid with two fixes, carried out; the same computer-assisted inequality | level 1, a second complete proof (`blind_reconstruction_B12.md`) without the computer-assisted inequality; it quotes Lemma 1 of B11 | sheet, "Connected sets", "A rate"; not in a paper |
| **`constructor_B13_v2.md`** | tau = 1, bounded turning: an absolute c > 0 such that for every A >= 1 there are a continuum K with connected complement and bounded turning with a constant C_b <= A^2/c, and a point x_0, such that every Leja sequence of K which starts at x_0 has min_k \|w_n'(x_k)\| <= n^{-A}‖w_n‖ for infinitely many n. Uses B9, B10, `constructor_B11_lemmas.md`, `constructor_B12_v2.md` | valid, cosmetic remarks; the same computer-assisted inequality | level 1, as for B12 (same report) | sheet, "Connected sets", "Bounded turning"; not in a paper |

The audited texts of B5 to B10 are kept unchanged next to the versions 2. `constructor_B9_v2.md` has a dated correction of 30 December 2026 on the range of its Lemma 11; no theorem changes. Details of all checks, md5 sums, remarks and where they are carried out: `AUDIT.md`. What went where: `INTEGRATION.md`.

## Connected sets: what is proved and what is open

- Proved for every tau in (0,1]: polynomial growth is **false** for tau-quasi Leja sequences of continua. For tau = 1: one continuum and one first point, every Leja sequence with this first point (B10). Nothing is proved for other first points of this set.
- Proved for tau <= e^{-6}: there is no polynomial bound with constants depending only on tau for all closed Jordan domains with analytic boundary (B9, no computation).
- Proved for every tau in (0,1]: polynomial growth, with constants that depend on K, for the classes in (a), (b), (d), (e) of the sheet, among them polygons, C^{1,alpha} curves, each single domain in B9, Theorem 1, and each single set in B10, Theorem 1. For every continuum Lambda_n <= exp(C(tau) log^2 n (1+loglog n)^7).
- Open, as far as the checked results go: a continuum for which every first point is bad; polynomial growth for every continuum of bounded turning (then with an exponent that depends on the constant, `constructor_B13_v2.md`), for every quasicircle, closed quasidisc, Lipschitz graph, curve with cusps, for every tau. A lower bound with a rate for tau = 1: `constructor_B12_v2.md`.

## Open for all uniformly perfect sets

The largest possible growth (a question of our own): between exp(c (log n)^{5/4} (loglog n)^{-1/2}), for a continuum and infinitely many n, and exp(C log^2 n (1+loglog n)^7). A geometric condition that is equivalent to polynomial growth.
