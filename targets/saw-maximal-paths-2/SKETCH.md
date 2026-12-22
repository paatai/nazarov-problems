Curated by Paata Ivanisvili

# N210, second attack (non-directed case): SKETCH

Started 22:24 PT, 21 December 2026; interrupted by technical errors; resumed 06:00 PT, 22 December 2026.
Main problem: N210 (the only one of the task).

## Read so far
- Rules, sheet N210, audit record `targets/saw-maximal-paths/AUDIT.md`, sweep block (catalog/recheck/sweep2_F.md, N210 and lead L9).
- Source (Duminil-Copin, Kesten, Nazarov, Peres, Sidoravicius, arXiv:1801.05777): full proof.
- Jacquet, arXiv:2204.02021: Theorem 1.4 and the sketch of its proof.

## Differences from the directed and from the first-passage case
1. Fixed number of sites n: a local change of the path must keep the number of sites.
2. A sub-path of a maximal path is maximal only among paths with the same end points, the same number of sites, and avoiding the rest.
3. After a local change of the weights the new maximal path may visit a completely different region (no localisation).

## Ideas
- I1. Multi-valued map with a surgery that forces every new maximal path to be a local modification of an old one: FAILS as in the first
  attack (paths that use the raised sites in a different order).
- I2 (MAIN IDEA). **Penalised maximum + concentration + resampling of ONE box.** Fix disjoint boxes B of side K. For a path s let
  X(s) = number of boxes B in which s is flexible (another filling of B with the same outside part, the same number of sites and the same
  weight). Lemma (known, entropy or induction): if every maximal path has X >= k then there are >= 2^k maximal paths.
  For h > 0 put M^{-h} = max_s [W_s - h X(s)]. Both M and M^{-h} are Lipschitz and certified by O(n) sites, so they are concentrated on the
  scale e^{-c t^2/n} (Talagrand). If some maximal path has X < rho n, then M^{-h} > M - h rho n. So
      E[M - M^{-h}] >= 2 h rho n   ==>   P(some maximal path has X < rho n) <= e^{-cn}.
  And M - M^{-h} >= h X(s) for a penalised maximiser s. So one needs only E[X(s)] >= 2 rho n for ONE penalised maximiser, an estimate in
  expectation. It follows by resampling one box at a time: if the new weights in B raise W_s by the largest amount possible for any path (up to
  h), then EVERY new penalised maximiser must collect that gain in B, whatever it does elsewhere. No locality is needed.
  What remains is a deterministic gadget problem: given the trace of a path in B, find weights in B such that every path whose gain in B is
  at least gain(s) - h is flexible in B.
- I3. Opposite direction: laws for which the maximal path is unique with probability at least e^{-o(n)} (confined regions, frozen patterns).
- I4. High dimension or a restricted model.
