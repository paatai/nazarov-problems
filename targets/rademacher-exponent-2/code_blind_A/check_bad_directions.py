"""Number of bad directions (Lemma 1 of the report) against log(2/mu(E')).

Omega = {+1,-1}^K, frequencies 0..K-1.  E' = union of (pattern) x (arc).  The form g -> int_{E'} |g|^2
on span{phi_0..phi_{K-1}} is diagonalised and the eigenvalues below mu(E')/2 are counted.
"""
import itertools
import numpy as np

rng = np.random.default_rng(11)


def arc_coeff(d, s, ln):
    """int_s^{s+ln} e(d x) dx"""
    if d == 0:
        return ln
    return (np.exp(2j * np.pi * d * (s + ln)) - np.exp(2j * np.pi * d * s)) / (2j * np.pi * d)


def count(K, patterns, arcs):
    B = np.zeros((K, K), dtype=complex)
    mu = 0.0
    for xi, (s, ln) in zip(patterns, arcs):
        A = np.array([[arc_coeff(k - l, s, ln) for l in range(K)] for k in range(K)])
        B += np.outer(xi, xi) * A / 2 ** K
        mu += ln / 2 ** K
    ev = np.linalg.eigvalsh(B)
    return int(np.sum(ev < mu / 2)), mu


if __name__ == "__main__":
    print("one pattern x short arc:  K, bad directions, log(2/mu)")
    for K in (4, 6, 8, 10, 12):
        n, mu = count(K, [np.ones(K)], [(0.0, 0.1 / K ** 2)])
        print(f"   {K:2d}  {n:2d}  {np.log(2/mu):6.2f}   ratio {n/np.log(2/mu):.3f}")
    worst = 0.0
    for _ in range(400):
        K = int(rng.integers(4, 9))
        allp = list(itertools.product([1, -1], repeat=K))
        m = int(rng.integers(1, 2 ** (K - 1)))
        free = int(rng.integers(0, K))
        pats = [np.array(p) for p in allp if all(p[j] == 1 for j in range(K - free))][:m]
        ln = 10 ** rng.uniform(-3, 0)
        same = rng.random() < 0.7
        arcs = [(0.0 if same else rng.random(), ln) for _ in pats]
        n, mu = count(K, pats, arcs)
        worst = max(worst, n / np.log(2 / mu))
    print(f"random unions of patterns x arcs: largest ratio (bad directions)/log(2/mu) = {worst:.3f}")
