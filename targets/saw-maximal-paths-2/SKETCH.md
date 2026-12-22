Curated by Paata Ivanisvili

# N210, second attack (non-directed case): SKETCH

Started 22:24 PT, 21 December 2026; interrupted by a technical error; resumed 03:15 PT, 22 December 2026.
Main problem: N210 (the only one of the task).

## Read so far
- Rules, sheet N210, audit record `targets/saw-maximal-paths/AUDIT.md`, sweep block (catalog/recheck/sweep2_F.md, N210 and lead L9).
- Source (Duminil-Copin, Kesten, Nazarov, Peres, Sidoravicius, arXiv:1801.05777): full proof. Structure: many turns; multi-valued map
  principle (Lemma 6); locality of the surgery; saturated case (all weights 1); near-saturated case; R-good turns; final surgery
  (1 on the path and at y*, 0 elsewhere in a ball of radius R).
- Jacquet, arXiv:2204.02021: Theorem 1.4 (every geodesic crosses linearly many patterns, except with exponentially small probability), the
  application to the number of geodesics (2x2 square with equal weights), the sketch of the proof (concentric annuli, B-associated geodesics,
  P(M(l)) <= c P(M(l-1))).

## Differences from the directed and from the first-passage case
1. Fixed number of sites n: a local change of the path must keep the number of sites.
2. A sub-path of a maximal path is maximal only among paths with the same end points, the same number of sites, and avoiding the rest.
3. After a local change of the weights the new maximal path may visit a completely different region (no localisation).

## Ideas to test (at least three, one in the opposite direction)
- I1. Multi-valued map with a surgery that forces every new maximal path to be a local modification of an old one ("no new path wins").
- I2. Count maximal paths through a different functional: number of maximal paths of length n+k, or paths plus local "bumps" that change the
  length by 2, and pay for the length with a reservoir.
- I3. Opposite direction: laws for which the maximal path is unique with probability at least e^{-o(n)}.
- I4. High dimension or a restricted model.
