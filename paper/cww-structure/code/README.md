Curated by Paata Ivanisvili

# Programs for the paper "The Bellman function of the Chang-Wilson-Wolff problem between 1 and sqrt 3"

Requirements: Python 3 with `python-flint` (ball arithmetic of the library Arb); `sympy` for `identities.py`; `numpy` for the programs in `second/`.

| label in the paper | statement | program | exact output | second, independent program |
|---|---|---|---|---|
| (C1) | Lemma 3.3 (four points) | `four_points.py` | `four_points_output.txt` | `second/four_point.py` (same inequalities) |
| (C2) | Propositions 4.1, 4.2 (contact chain, value of c) | `chain.py` | `chain_output.txt` | `second/chain.py` (shooting method, same digits) |
| (C3) | Proposition 4.4 (functions H_i) | `zone_graph.py` (part (b) for ½ ≤ ζ ≤ ζ_c: `zone_far.py`) | `zones_output.txt` | `second/leftfun.py`, `second/zone.py` (`graph`) |
| (C4) | Theorem 5.4 (tree) | `zone_tree.py` | `zones_output.txt` | `second/zone.py` (`levels`) |
| (C5) | Proposition 6.3 (ends of the gap) | `zone_ends.py` | `zones_output.txt` | `second/zone.py` (`ends`, same numbers Lambda) |
| (C6a)-(C6e) | Lemma 7.3 (pairs in different zones) | `zone_far.py` | `zones_output.txt` | `second/zone.py` (`far`, other inequalities, same purpose) |
| (C6f) | Lemma 7.3, Case IV | `global_g.py` | `global_g_output.txt` | `second/zone.py` (`far`) |
| (C7) | Theorem 8.1, inequalities (8.2), (8.3) | `left.py` | `left_output.txt` | `second/left_region.py` (other inequalities, same purpose) |
| - | algebraic identities | `identities.py` | `identities_output.txt` | - |
| - | numerical values of Section 11, not a certificate | `evaluate.py`, `run_eval.sh` | `evaluate_output.txt` | - |

How to run: `python3 four_points.py`, `python3 chain.py`, `python3 run_zones.py` (it runs (C3)-(C6e) for the zones 0,...,9 and for all zones i>=10 together, about half a minute),
`python3 global_g.py`, `python3 left.py`, `python3 identities.py`. `scaled.py` contains the enclosures of the scaled functions. To compute B(x): `python3 evaluate.py 1.2 4`.

Order in `second/`: `chain.py`, `leftfun.py`, `run_zones.py`, `left_region.py`, `four_point.py` (the first two write json files which the next ones read). The logs are the exact outputs.

Changes after the paper audits (29 December 2026): two assertions were added, in `chain.py` (z_j lies in [0.799, 0.8001] also for 20 <= j < 26) and in `zone_ends.py`, function `X1` (its argument is larger than 0.02, and so larger than the value of lambda_{i+1}/T^4 at the end e_{i+1}). All programs of the first set were run again with `python-flint` 0.9.0; the outputs did not change, apart from the times. The line "Curated by Paata Ivanisvili" at the top of the output files is not part of the output.
