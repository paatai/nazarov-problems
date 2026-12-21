# Literature re-check log (continuation run, Dec 20-21, 2026)

Resume point for the literature part of the continuation run. Instructions and batch lists: `catalog/recheck/INSTRUCTIONS.md`.
Each batch report is saved verbatim as `catalog/recheck/<batch>.md` when it arrives. A proposed SOLVED verdict changes
`literature_status` in `problems.yaml` (yellow disk) only after a second, independent check of the cited theorem against the
problem as stated; the outcome of that check is recorded below. Times are Pacific (PST).

## Batches
| Batch | Area | Problems | Worker | Status |
|---|---|--:|---|---|
| A | Weighted inequalities, Bellman functions | 18 | bc-1da8b6d1-7f16-5432-a4d8-1c25e9195439 | launched 19:20 |
| B | Nonhomogeneous harmonic analysis, Riesz transforms | 18 | bc-d7ea033b-a730-52df-84de-54a7c4695ee9 | done 19:47 → `B.md`: 1 SOLVED (preprint) proposal (N044), 3 CLAIMED (N038 new; N040, N046 unchanged), 14 NO CHANGE |
| C | Random zeros; attributed problems; Nazarov's own page | 20 | bc-6cafdab9-0941-5db8-a53d-1c2a643a097e | launched 19:20 |
| D | Nodal sets, eigenfunctions, unique continuation | 18 | bc-244e38ba-8b4c-5acd-a605-76d99b4a3b7f | launched 19:20 |
| E | Convex and geometric analysis | 16 | bc-33c564f9-5fbb-5e51-877f-416f1e42e274 | launched 19:20 |
| F | Uncertainty principles, exponential sums | 18 | bc-a717dea2-7b53-59b5-81b0-9fe9dc2d752b | launched 19:20 |
| G | Approximation theory; operators and PDE | 20 | bc-596916fd-a88a-5c37-90dd-f2ae85b0bf0e | launched 19:20 |
| H1 | Probability and combinatorics (part 1) | 12 | bc-b118d386-9ded-5ef5-b487-b2a496a441ae | launched 19:20 |
| H2 | Probability, combinatorics, Hamming cube (part 2) | 12 | bc-22147e24-5af9-5962-b39e-46c80572d694 | launched 19:20 |

## Second checks of proposed SOLVED verdicts
- N044 (batch B: SOLVED (preprint), Grigoriadis–Paparizos–Psaromiligkos, arXiv:2610.32922, direct proof A₂ ⇒ Helson–Szegő):
  second check commissioned 19:50 (bc-e02a7e3a, `second_check_N044.md`: full reading of the proof, provenance, reception).
  Status unchanged (UNCLEAR) until it reports.
- N038 (batch B: CLAIMED): coordinator check 19:55. The Hexagon record 2612.01998v2 (Peng–Tang–Zheng, 14 Dec 2026) exists (HTTP
  200), states Theorem 1.1 (Fav(K_n) ~ C log n/n; c log n/n ≤ Fav(K_n) ≤ B log n/n), and declares "a mix of human-written and
  AI-generated" text with AI tools used for derivations, certificates and the Lean formalization. Under the policy: UNCLEAR.

## Status changes applied
- N038: STILL OPEN → UNCLEAR (19:55; disk stays red). Sheet (claim paragraph, bibliography), `problems.yaml` (status_refs),
  `catalog/openness/B_riesz.md` (P052-Q1 block and summary table). N040 (already UNCLEAR): the same preprint recorded as a second claim.

## Other sheet updates from the re-check (no status change)
- N046: reception of the claimed solution (Hoffman, arXiv:2610.32534v2; Cao, arXiv:2612.21895); no independent check exists.
- N047: new confirmation of openness (Eiderman, St. Petersburg seminar abstract, 7 Dec 2026).
- N196 (from the hostile audit of our own claim, not from a batch): literature correction citing Weilacher (Israel J. Math. 2024,
  Thm 2: all abelian groups settled) and Bencs–Hrušková–Tóth (2024); the triangular lattice was wrongly listed as open.
