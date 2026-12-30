# Curated by Paata Ivanisvili
# N093, paper audit 1: attempts to refute Lemmas 5.1, 5.3 and 3.3 of "Nodal domains of infinite volume ...".
# Not a proof.  Run: OMP_NUM_THREADS=1 nice -n 10 python percolation_check.py
import numpy as np
from math import ceil
from scipy.ndimage import label

rng = np.random.default_rng(1093)
E4 = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]])


def surrounds(mask):
    """0 = the corner in the middle of the array (even side).  True if 0 lies in the closed union of the marked
    squares or in a bounded component of its complement (the outermost layer is unmarked)."""
    c = mask.shape[0] // 2
    if mask[c - 1:c + 1, c - 1:c + 1].any():
        return True
    lab, _ = label(~mask, E4)              # open complement: squares are joined through common edges
    return lab[c, c] != lab[0, 0]


def has_chain(bad, i, j, M):
    """simple path of M bad squares (8 neighbours) that starts at (i,j)"""
    if not bad[i, j]:
        return False
    if M == 1:
        return True
    bad[i, j] = False
    ok = any(has_chain(bad, i + a, j + b, M - 1) for a in (-1, 0, 1) for b in (-1, 0, 1)
             if (a or b) and 0 <= i + a < bad.shape[0] and 0 <= j + b < bad.shape[1])
    bad[i, j] = True
    return ok


def trial(n, L, ps, pl):
    """L x L large squares, each consisting of n x n small ones; the outer two layers of large squares are good."""
    M = ceil(n / 4)
    big = rng.random((L, L)) < pl
    small = rng.random((n * L, n * L)) < ps
    big[:2] = big[-2:] = False; big[:, :2] = big[:, -2:] = False
    m = 2 * n
    small[:m] = small[-m:] = False; small[:, :m] = small[:, -m:] = False
    S = small | np.kron(big, np.ones((n, n), bool))
    A = surrounds(S)
    if not A:
        return 0
    if surrounds(small):                   # event A* for the bad small squares
        return 1
    vb = np.zeros((L, L), bool)
    for I in range(L):
        for J in range(L):
            if big[max(I - 1, 0):I + 2, max(J - 1, 0):J + 2].any():
                vb[I, J] = True
                continue
            for i in range(max(I * n - 1, 0), min((I + 1) * n + 1, n * L)):
                if vb[I, J]:
                    break
                for j in range(max(J * n - 1, 0), min((J + 1) * n + 1, n * L)):
                    if small[i, j] and has_chain(small, i, j, M):
                        vb[I, J] = True
                        break
    return 2 if surrounds(vb) else -1


print("Proof of Lemma 5.1: 'A occurs => A* for the bad small squares, or A* for the very bad large squares'")
for n, L, ps, pl, T in [(8, 10, .10, .25, 4000), (8, 10, .25, .15, 4000), (12, 10, .30, .10, 1500), (16, 8, .33, .20, 800),
                        (5, 12, .20, .30, 4000), (4, 12, .15, .35, 4000)]:
    r = np.array([trial(n, L, ps, pl) for _ in range(T)])
    print("  n=%2d  small %.2f  large %.2f: A in %4d of %d; small %d, large %d, COUNTEREXAMPLES %d"
          % (n, ps, pl, (r != 0).sum(), T, (r == 1).sum(), (r == 2).sum(), (r == -1).sum()))

print("Lemma 5.3 with independent marks (D=1): P(A*) <= 4 pi/(1-8 pi)")
for p in (.01, .03, .05, .08, .1):
    T = 20000
    c = 0
    for _ in range(T):
        m = rng.random((40, 40)) < p
        m[0] = m[-1] = False; m[:, 0] = m[:, -1] = False
        c += surrounds(m)
    print("  pi=%.2f: simulated %.4f, bound %.4f" % (p, c / T, 4 * p / (1 - 8 * p)))

print("Lemma 3.3: largest |F-beta Phi|/beta over random data that satisfy (3.4), extreme values included")
for d in (1, 2, 3, 6):
    T = 200000
    s = rng.uniform(-1, 1, T); y = rng.uniform(-3, 3, (T, d))
    sg = lambda *a: rng.choice([-1, 1], a) * rng.choice([1, rng.random()], a)
    x0 = -(d - 1 + (d + 2) * s ** 2) + sg(T) / 16
    F = x0 + sg(T) / 16 + ((1 + sg(T, d) / (16 * d)) * np.cos(2 * np.pi * y) + sg(T, d) / (16 * d) * np.sin(2 * np.pi * y)).sum(1)
    Phi = np.cos(2 * np.pi * y).sum(1) - (d - 1) - (d + 2) * s ** 2
    print("  d=%d: %.4f (<= 0.25)" % (d, np.abs(F - Phi).max()))

# lattice form of the counterexample without reflections: omega(i,j) = eta(i-j), eta i.i.d.
eta = rng.random(4001) < .5
pairs = int((eta[:-1] & eta[1:]).sum())
print("Diagonal site percolation omega(i,j)=eta(i-j): %d of 4000 neighbouring pairs of diagonals are both occupied;"
      " each pair contains an infinite nearest-neighbour cluster" % pairs)
