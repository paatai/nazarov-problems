"""R3 evidence: rank-2 sets E = {x : (D_1 x, D_2 x) in B} with B a box [-h,h)^2 or a 'cross'
T^2 minus [h,1-h)^2 (both 2-grid sets), for random D and for D aligned with 2-cubes
{a, a+D1, a+D2, a+D1+D2} or 3-term progressions contained in A_n.  Reports lambda_min(T_E^{A_n})
and mu(E).  Evidence only: sampling D cannot find the worst D.
usage: python3 r3_bohr.py n samples nD
"""
import sys
import numpy as np
from common import uniform_subset, toeplitz_from_breaks, grid_bohr_set, lam_min

p = 0.6


def two_cubes(A, rng, count):
    """pairs (D1, D2) with {a, a+D1, a+D2, a+D1+D2} in A."""
    S = set(A.tolist())
    out = []
    Al = A.tolist()
    tries = 0
    while len(out) < count and tries < 200000:
        tries += 1
        a, b = rng.choice(len(Al), 2, replace=False)
        a, b = Al[a], Al[b]
        if b <= a:
            continue
        D2 = b - a
        # D1 with a + D1 in A and b + D1 in A
        cand = [c - a for c in Al if c > a and c != b and (c - a + b) in S]
        if cand:
            out.append((int(rng.choice(cand)), int(D2)))
    return out


def three_aps(A, rng, count):
    S = set(A.tolist())
    Al = A.tolist()
    out = []
    tries = 0
    while len(out) < count and tries < 200000:
        tries += 1
        i, j = sorted(rng.choice(len(Al), 2, replace=False))
        d = Al[j] - Al[i]
        if Al[j] + d in S:
            out.append(int(d))
    return out


def eval_set(A, D, kind, h):
    if kind == "box":
        parts = [np.array([0.0, h, 1.0 - h])] * 2   # arcs [0,h), [h,1-h), [1-h,1): box = [-h,h)^2
        cs = np.zeros((3, 3), bool)
        for i in (0, 2):
            for j in (0, 2):
                cs[i, j] = True
    else:  # cross = complement of [h,1-h)^2
        parts = [np.array([0.0, h, 1.0 - h])] * 2
        cs = np.ones((3, 3), bool)
        cs[1, 1] = False
    x, v = grid_bohr_set(D, parts, cs)
    T, mu = toeplitz_from_breaks(A, x, v)
    return lam_min(T), mu


def main():
    n = int(sys.argv[1]); samples = int(sys.argv[2]); nD = int(sys.argv[3])
    N = int(np.floor(n ** p))
    rng = np.random.default_rng(100 + n)
    shapes = {"box_m1/4": ("box", 0.25), "cross_m1/4": ("cross", (1 - np.sqrt(0.75)) / 2),
              "cross_m1/2": ("cross", (1 - np.sqrt(0.5)) / 2)}
    print(f"# p={p} n={n} N={N} samples={samples} nD={nD}")
    for smp in range(samples):
        A = uniform_subset(n, N, rng)
        Ds = {"random": [tuple(int(t) for t in rng.integers(1, n + 1, 2)) for _ in range(nD)],
              "2cube": two_cubes(A, rng, nD),
              "3ap+rand": [(d, int(rng.integers(1, n + 1))) for d in three_aps(A, rng, nD)]}
        for sname, (kind, h) in shapes.items():
            for dname, Dl in Ds.items():
                res = [eval_set(A, D, kind, h) for D in Dl]
                if not res:
                    continue
                lm = np.array([r[0] for r in res]); mus = np.array([r[1] for r in res])
                k = int(np.argmin(lm))
                print(f"  sample {smp} {sname:11s} D:{dname:8s} #D={len(res):3d} lam_min min={lm.min():.3e} "
                      f"(mu={mus[k]:.3f}, D={Dl[k]}) med={np.median(lm):.3e}  mu range [{mus.min():.3f},{mus.max():.3f}]")
                sys.stdout.flush()


if __name__ == "__main__":
    main()
