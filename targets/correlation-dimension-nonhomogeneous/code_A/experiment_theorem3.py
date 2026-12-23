# Curated by Paata Ivanisvili
# Numerical experiment (evidence only) for Theorem 3: C_nu(24^{-n/2}) for nu = mu * S_lam mu',
# computed from the sorted list of all sums of cylinder positions at contraction <= 24^{-6}.
import numpy as np, math
from scipy.optimize import brentq
from experiment_C_nu import atoms

def C_direct(m1, m2, lamb, delta, radii):
    X, W = atoms(m1, delta); Y, V = atoms(m2, delta)
    z = (X[:, None] + lamb * Y[None, :]).ravel(); w = (W[:, None] * V[None, :]).ravel()
    o = np.argsort(z, kind="stable"); z = z[o]; w = w[o]
    cum = np.concatenate([[0.0], np.cumsum(w)])
    out = []
    for r in radii:
        hi = np.searchsorted(z, z + r * (1 + 1e-9), side="right"); lo = np.searchsorted(z, z - r * (1 + 1e-9), side="left")
        out.append(float(np.dot(w, cum[hi] - cum[lo])))
    return z.size, out

if __name__ == "__main__":
    s = brentq(lambda t: 16.0 ** (-t) + 36.0 ** (-t) - 1, .1, .5)
    sn = brentq(lambda t: 2 * 16.0 ** (-t) + 2 * 36.0 ** (-t) - 1, .1, .9)
    M2 = [(1/24, 0, .5), (1/24, .5, .5)]
    def M1(pa, pb): return [(1/16, 0, pa), (1/16, .5, pa), (1/36, .25, pb), (1/36, .75, pb)]
    radii = [24.0 ** (-n / 2) for n in range(1, 12)]
    for name, pa, pb, full, bd in [("Theorem 3", .5 * 16 ** -s, .5 * 36 ** -s, 0.656799, 0.638268), ("Theorem 3', natural weights", 16 ** -sn, 36 ** -sn, 0.659321, 0.645799)]:
        print(f"--- {name}: D(mu)+D(mu') = {full}, proved bound for D_+ at lambda = 1: {bd}")
        for lamb in [1.0, 2/3, 0.7613, 0.8911, math.sqrt(2) / 2]:
            size, c = C_direct(M1(pa, pb), M2, lamb, 24.0 ** (-6), radii)
            L = [math.log(x) for x in c]; R = [math.log(x) for x in radii]
            two = [(L[i] - L[i + 4]) / (R[i] - R[i + 4]) for i in range(0, len(L) - 4)]   # slope over a factor 24^2
            fit = np.polyfit(R[4:], L[4:], 1)[0]
            print(f" lambda={lamb:.5f} ({size} sums): slopes over 24^2: " + " ".join(f"{x:.3f}" for x in two) + f" | fit {fit:.4f}")
