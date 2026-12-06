"""Direct simulation of f_{r,N}(x) = prod_{i=1}^r (1 + e^{i N^i x} + e^{i(2N^i+1)x})  (constructor_A, Theorem 1).

Compares the finite-N mass ratio int_J |f|^p / int_T |f|^p (Riemann sum on a uniform grid of K points, K >> max frequency)
with the predicted N -> infinity limit int_J phi_g^r / int_T phi_g^r, phi_g(x) = h_p(cos(x/2)).
Also checks the separation of the spectrum. Evidence only.
"""
import itertools
import sys
import numpy as np

w = np.linspace(0, 2 * np.pi, 20001)[:-1]
cw = np.cos(w)


def phi_g(p, x):
    c = np.cos(np.asarray(x) / 2)
    return np.array([np.mean((1 + 4 * cw ** 2 + 4 * ci * cw) ** (p / 2)) for ci in np.atleast_1d(c)])


def spectrum(r, N):
    lam = sorted(sum(e * N ** (i + 1) for i, e in enumerate(eta)) + sum(1 for e in eta if e == 2)
                 for eta in itertools.product(range(3), repeat=r))
    gaps = np.diff(lam)
    return lam, gaps.min()


def mass_ratio(r, N, p, arcs, K, chunk=1 << 20):
    tot = 0.0
    parts = np.zeros(len(arcs))
    for s in range(0, K, chunk):
        x = 2 * np.pi * (np.arange(s, min(K, s + chunk)) / K) - np.pi  # x in [-pi, pi)
        f = np.ones_like(x, dtype=complex)
        for i in range(1, r + 1):
            Ni = N ** i
            f *= 1 + np.exp(1j * Ni * x) + np.exp(1j * (2 * Ni + 1) * x)
        a = np.abs(f) ** p
        tot += a.sum()
        for k, (lo, hi) in enumerate(arcs):
            parts[k] += a[(x >= lo) & (x <= hi)].sum()
    return parts / tot


def limit_ratio(r, p, arcs, M=20001):
    x = np.linspace(-np.pi, np.pi, M)[:-1]
    ph = phi_g(p, x) ** r
    return np.array([ph[(x >= lo) & (x <= hi)].sum() / ph.sum() for lo, hi in arcs])


if __name__ == "__main__":
    # arcs (subsets of [-pi, pi)): around 0 and around +-pi (the latter split as [pi - d/2, pi) U [-pi, -pi + d/2])
    cases = [(1, 200), (2, 60), (3, 30), (4, 14)]
    ps = [0.5, 1.0, 1.5, 3.0]
    for r, N in cases:
        lam, mingap = spectrum(r, N)
        maxfreq = lam[-1]
        K = 1 << int(np.ceil(np.log2(24 * maxfreq)))
        print(f"r={r} N={N}: #freq={len(lam)} min gap={mingap} (N/2={N/2}) max freq={maxfreq} grid K={K}")
        sys.stdout.flush()
        for p in ps:
            for d in [2.0, 1.0]:
                arcs_pi = [(np.pi - d / 2, np.pi), (-np.pi, -np.pi + d / 2)]
                arcs_0 = [(-d / 2, d / 2)]
                fin = mass_ratio(r, N, p, arcs_pi + arcs_0, K)
                lim = limit_ratio(r, p, arcs_pi + arcs_0)
                print(f"   p={p} delta={d}:  arc@pi finite={fin[0]+fin[1]:.4f} limit={lim[0]+lim[1]:.4f} | "
                      f"arc@0 finite={fin[2]:.4f} limit={lim[2]:.4f} | uniform={d/(2*np.pi):.4f}")
                sys.stdout.flush()
