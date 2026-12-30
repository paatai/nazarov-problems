Curated by Paata Ivanisvili

# Programs for `leja-all-compact-sets` (evidence only; no proof uses them)

- `identities.py`, output `identities.txt`: exact chain by linear algebra (NumPy, double precision) for tau-Leja sequences (tau = 1 and 0.3, up to 49 points) on six sets, among them two Cantor dusts and a set that accumulates at a point. Tested: the signs in Lemma 2.2, (2.5), Lemma 2.3, (3.2), (3.3), Lemma 3.2, (3.6), (3.7), and Lemma 4.2 with the exact expectation. The errors of the identities are at most about 1e-13.
- `weights.py`, output `weights.txt`: the two examples of Theorem 4 (b), (c): the inequality (6.1), the smallest distance, the size of the loss, and the exact minimum over all paths by dynamic programming.

Run: `OMP_NUM_THREADS=1 python3 identities.py`, `OMP_NUM_THREADS=1 python3 weights.py` (less than one minute each).
