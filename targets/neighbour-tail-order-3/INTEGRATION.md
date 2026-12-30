Curated by Paata Ivanisvili

# INTEGRATION: target `neighbour-tail-order-3` (problem N066), 30 December 2026

State of the checks: hostile audit VALID WITH FIXES (I1, I2; both built in), blind reconstruction PROVED at level 1. N066 stays **partial**; `literature_status` stays STILL OPEN; no count changes. New paper, a draft: its two paper audits should be made by readers other than the hostile auditor of this target.

## The missing estimate (five lines)

1. Missing for the full answer N^{7/5}: P*{the basin of 0 has at least m boundary saddles that form a T-thin pair} ≤ C·exp(−c·m·T) for C ≤ T ≤ m; the case m = ⌈3N/4⌉, T = c_0N^{2/5} is enough. With (U) it gives P{N_z ≥ N} ≤ C·exp(−cN^{7/5}), the order of the known lower bound.
2. Proved (Theorem A): exactly this, even with e^{−2T} per saddle, for saddles in (D,K)-regular cells with a near-connection inside D(s,D), for fixed D and K.
3. Not proved: near-connections of unbounded length. The constant of Theorem A comes from compactness and is not controlled as D → ∞; one needs a lower bound for the speed with which local perturbations separate a long near-connection from its saddle, and the small influence of the other cells, both uniformly in the length.
4. Also not proved at the rate N^{7/5}: short near-connections in cells of low regularity (there only C_A·e^{−AN} for every A, Theorem C).
5. Weaker estimates help, too: exp(−c·m·T^γ) with any γ > 0 gives the exponent 1 + 2γ/(3+2γ) > 1; for the long near-connections alone it would give, with Theorem C, −log P{N_z ≥ N}/N → ∞, which is not known either.

## (a) `problems.yaml`, entry N066 (the same text is in `N066_fields.yaml` in the package)

Unchanged: all fields that are not listed here. `target` stays `neighbour-tail-lower`, because the audit record of the lower bound is there.

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — partial: exp(−C N^(7/5)) ≤ P(N_z ≥ N) ≤ C exp(−cN) for all N ≥ 1, with absolute constants C, c > 0 that are not explicit. Both bounds are new (December 2026), each with two independent proofs. Lower bound (before: exp(−½N² log N − 4N²) for N ≥ 100, which is explicit but weaker for large N): the basin of a zero a follows a binary tree of crests of U = log|f| − ½|z|²; at each of the N forks sits a zero, and in front of it a saddle whose two descending separatrices end at this zero and at a. The basin is exponentially thin far from a, so the N forks have to be placed with precision exp(−C N^(2/5)); that this is possible for all of them at once follows from the theorem of Poincaré–Miranda, and the picture is stable under small perturbations. The slope N^(1/10) of the longest crests balances the precision and the depth and gives the exponent 7/5. Upper bound: the gradient curves from the N boundary saddles to the zeros form a connected set in which every point is joined to one zero by at most two gradient curves, and the probability that such a set contains N zeros is at most C exp(−cN). New as far as we can tell, with credit to the source: the long gradient curve theorem for the upper bound, and the single crest with a small slope (Section 9.2, exponent 8/5 for the distance to the sink) for the lower bound. Complement: put one independent random point into each unit square, and let X_z be the number of these points in the basin of z; then −log P(X_z ≥ N) is of order N^(7/5), so for this sampled version of N_z the exponent 7/5 is exact. This proves nothing about N_z, because the saddles that count the neighbours are not independent of the basins. It rests on a formula: the part of a basin outside the disc of radius R around its zero has area at least exp(−T) with probability exp(−Θ(R⁴ T^(−3/2))), 1 ≤ T ≤ R²/log R; a large part of it is in the source (Theorem 4.3, Sections 8.2 and 9.2), and the analogue for Poisson points in dimension d ≥ 3 is due to Chatterjee, Peled, Peres and Romik (2010). New on 30 December 2026, without a change of the two bounds: what N neighbours force. Outside an event of probability at most C exp(−N^(7/5)), at least 3N/4 of the N saddles that separate the basin from its neighbours are thin: one of the two basins at the saddle fills at most the area π·exp(−2T), T = cN^(2/5), of the unit disc around the saddle. A thin saddle comes with near-connections, gradient curves that pass it at an exponentially small distance and end at other saddles. If a near-connection stays in a disc of fixed radius D and the function is regular in the cell in a quantitative sense, it costs a factor C exp(−2T), jointly for all cells at mutual distances of at least R(D,K); so the number of neighbours that come from short near-connections in regular cells has a tail of at most C exp(−cN^(7/5)). Without any regularity, a fixed proportion of N thin saddles with short near-connections has a probability of at most C(A)·exp(−AN), for every A. So if exp(−cN) were the right order, this would be due to long near-connections. New as far as we can tell. Papers: allocation-tails with the two bounds and the sampled version (final), basin-tails with the earlier bounds (final), near-saddle-connections with the results of 30 December (draft, paper audits pending). Open: the order of decay; the power of N in the exponent is only known to lie between 1 and 7/5. One estimate is missing for the order exp(−cN^(7/5)): the probability that a basin has m T-thin boundary saddles is at most C exp(−cmT); it is known only for short near-connections in regular cells'
  papers:
  - basin-tails
  - allocation-tails
  - near-saddle-connections
  target: neighbour-tail-lower
  progress: partial
  result: partial
  short_title: 'Number of neighbouring basins in the gradient-flow partition of the plane by zeros of the Gaussian entire function: the tail lies between exp(−C N^(7/5)) and C exp(−cN); N neighbours force about N exponentially thin saddles, and short near-connections of saddles cannot be cheap'
  keywords:
  - Gaussian entire function
  - gradient flow
  - basins of attraction
  - random zeros
  - tail estimates
  - large deviations
  - saddle connections
  - lattice animals
  - near-connections of saddles
```

## (b) `catalog/openness/C1_random_zeros.md`, one line at the end of the block of N066 (P037-Q4)

- **Update 2026-12-30 (__:__ PT):** status unchanged, still open; the bounds $e^{-CN^{7/5}}\le\mathbb P(N_z\ge N)\le Ce^{-cN}$ do not change. Own results (`targets/neighbour-tail-order-3/AUDIT.md`; sheet N066): outside an event of probability $Ce^{-N^{7/5}}$, $N$ neighbours force at least $\frac34N$ saddles at which one of the two basins has area at most $\pi e^{-cN^{2/5}}$ in the unit disc; near-connections of such saddles that stay in a disc of fixed radius cost a factor $Ce^{-2T}$ each, jointly, in regular cells; without regularity a fixed proportion of $N$ of them has probability at most $C_Ae^{-AN}$ for every $A$. Missing for the order $e^{-cN^{7/5}}$: the joint estimate $Ce^{-cmT}$ for $m$ $T$-thin boundary saddles without a restriction on the length of the near-connections.

## (c) `catalog/recheck/LOG.md`, one entry

- 2026-12-30, __:__ PT: **N066, new results, label unchanged (partial):** `targets/neighbour-tail-order-3` (hostile audit valid with two small fixes, blind reconstruction proved at level 1; the two facts that were allowed there as known, (U) and (V), were checked line by line by the hostile auditor and by the integrator). Short near-connections of saddles cannot be cheap; the two bounds for P{N_z ≥ N} do not change. New paper `near-saddle-connections` (14 pages), draft.

## (d) `PROGRESS.md`, one line

- 2026-12-30 __:__ PT — **N066 (stays partial): what a basin with N neighbours forces.** For the zeros of the Gaussian entire function the probability that a basin has at least N neighbours lies between exp(−CN^(7/5)) and C·exp(−cN); this does not change. New: outside an event of probability C·exp(−N^(7/5)) at least 3N/4 of the N boundary saddles are thin, that is, one of the two basins has area at most exp(−cN^(2/5)) near the saddle. Such a saddle has a near-connection to another saddle. Near-connections that stay in a disc of fixed radius cost a factor C·exp(−2T) each, jointly for many distant cells, if the function is regular there; so neighbours of this kind have a tail of at most C·exp(−cN^(7/5)). Without regularity a fixed proportion of N of them has probability at most C(A)·exp(−AN) for every A. Open: long near-connections; one estimate for them would give the order of decay. Hostile audit VALID WITH FIXES, blind reconstruction PROVED. New paper `near-saddle-connections` (14 pages, draft, paper audits pending). `targets/neighbour-tail-order-3/AUDIT.md`. The counts do not change.

## (e) `STATE.md`, one clause for the list of new partial results of the fourth run

`targets/neighbour-tail-order-3` (N066): N neighbours of a basin force about 3N/4 exponentially thin saddles, and thin saddles with near-connections of bounded length cost C·exp(−2T) each, jointly, in regular cells; the bounds for the tail do not change; paper `near-saddle-connections`, draft (two paper audits pending). The list "Partial, still open in part" does not change.

## (f) Files (all in the package `integration/n066A3`, with the relative paths of the repository)

| File | State | md5 |
|---|---|---|
| `problems/N066-tails-of-the-number-n-z-of-neighbouring-basins/problem.tex` | changed; base: commit ef30cee9b, md5 094d2d97fc62c9dd2938b98ba7270598 | 47bb98c1f3ccb009c14baddc2a91ae0f |
| `problems/N066-tails-of-the-number-n-z-of-neighbouring-basins/problem.pdf` (8 pages) | changed | 17efccfb4a28d779a2f7118518531ae9 |
| `paper/near-saddle-connections/main.tex`, `main.pdf` (14 pages) | new | 1ef49c631d3f972132b8c2e7b417586b, 656d09e343246f5e3abcaa9fbb18bf2b |
| `paper/near-saddle-connections/STATUS.md`, `code/variation_check.py`, `code/variation_check_output.txt` | new | see `DONE.txt` |
| `targets/neighbour-tail-order-3/AUDIT.md`, `INTEGRATION.md`, `constructor_A_v2.md` | new | see `DONE.txt` |
| `targets/neighbour-tail-order-3/`: `constructor_A.md`, `FIXES.md`, `blind_statements_A.md`, `audit_hostile_A.md`, `blind_reconstruction_A.md`, `log_A.md`, `MAIN_READY.txt` | copies from the shared folder | see `DONE.txt` |

Why a paper: (U) had no written home outside of a target folder, Theorem A is a joint estimate with a clean exponent, and all proofs together are complete and need only published facts and two final papers of the project. The bounds for P{N_z ≥ N} do not change, and the abstract says so.

## (g) Deviations from the audited text, open points

1. Theorem A is printed with (Ce^{−2T})^m and with the proof of the blind reconstruction. The constructor's proof (c > 0 not explicit) stays in `constructor_A_v2.md`.
2. (U) is a theorem of the paper, with proof, and contains the positions of the s_k. It was checked by the hostile auditor and by the integrator, but had no blind reconstruction; sheet, AUDIT.md and STATUS.md say so. Proposition 1.3 (the reduction) was checked by the integrator only; its proof has five lines.
3. Corollary 2 of the constructor (D may grow slowly with N) is in neither the paper nor the sheet.
4. The heuristic part of `log_A.md` (Steps 11–15) is not used anywhere.
5. The target `neighbour-tail-upper` has no AUDIT.md. If you want one, a pointer to `targets/neighbour-tail-order-3/AUDIT.md` is enough for its Theorems 1 and 4(a); its Theorem 4(b) is not checked by anybody and is not used here.
6. After the two paper audits: change "draft, paper audits pending" on the sheet (last paper line, and "State of the checks") and in `STATUS.md`.
