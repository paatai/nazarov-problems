"""N2 (evidence only): truncated Lacey-Sawyer-Uriarte-Tuero Cantor pair.

omega = middle-third Cantor measure; atoms of level k < N with mass s_k = (2/9)^k placed either at the zero of
H omega in each gap (sigma, as in the source) or at the gap centre (sigma-dot).  H mu(x) = int dmu(t)/(x-t).

Computes, for N = 2..NMAX:
  * theta0 estimate: max |z - centre| / |G| over the computed zeros (the proof needs < 1/2);
  * ||H(. sigma_N)||_{L^2(sigma_N) -> L^2(omega)}   (top eigenvalue of the Gram matrix; omega by level-M midpoints);
  * ||H(. sigma_N)||_{L^2(sigma_N) -> L^2(omega_N)}, omega_N = (3/2)^N chi_{K_N} dx (Gauss-Legendre on each I^N_i);
  * the dual testing quantity ||H omega||_{L^2(sigma_N)} (zero for the zeros, by construction);
  * the global dual pivotal sum S_N = sum_z s_z a_z^2, a_z = |G_z| int domega/(z-t)^2 (drives ||H_0|| >~ sqrt(S_N)).
Run with OMP_NUM_THREADS=2.
"""
import sys
import numpy as np
from scipy.optimize import brentq

NMOM = 40
m = np.zeros(NMOM + 1)
m[0] = 1.0
from math import comb
for n in range(1, NMOM + 1):
    if n % 2:
        continue
    s = sum(comb(n, j) * m[j] for j in range(0, n) if (n - j) % 2 == 0)
    m[n] = 3.0 ** (-n) * s / (1 - 3.0 ** (-n))
EVEN = np.arange(0, NMOM + 1, 2)


def H_omega(y, a=0.0, L=1.0, mass=1.0):
    """int_I domega_I(t)/(y-t) for the Cantor measure on I=[a,a+L] with total mass `mass`; y not in the Cantor set."""
    if y < a - L or y > a + 2 * L:
        u = y - (a + L / 2)
        return mass / u * np.sum(m[EVEN] * (L / u) ** EVEN)
    return H_omega(y, a, L / 3, mass / 2) + H_omega(y, a + 2 * L / 3, L / 3, mass / 2)


def gaps(N):
    """list of (k, left end, right end) of gaps G^k_j for k < N"""
    out = []
    ints = [(0.0, 1.0)]
    for k in range(N):
        new = []
        for (a, L) in ints:
            out.append((k, a + L / 3, a + 2 * L / 3))
            new.append((a, L / 3))
            new.append((a + 2 * L / 3, L / 3))
        ints = new
    return out


def level_intervals(M):
    a = np.array([0.0])
    L = 1.0
    for _ in range(M):
        L /= 3
        a = np.concatenate([a, a + 2 * L])
    return np.sort(a), L


def gram(nodes, wts, z, s, chunk=4096):
    n = len(z)
    G = np.zeros((n, n))
    rs = np.sqrt(s)
    for i in range(0, len(nodes), chunk):
        x = nodes[i:i + chunk]
        A = (np.sqrt(wts[i:i + chunk])[:, None]) / (x[:, None] - z[None, :]) * rs[None, :]
        G += A.T @ A
    return G


def top_eig(G):
    return np.sqrt(np.linalg.eigvalsh(G)[-1])


def main(NMAX):
    allg = gaps(NMAX)
    zeros, centres, lev, glen = [], [], [], []
    for (k, l, r) in allg:
        Lg = r - l
        eps = 1e-14 * Lg
        f = lambda x: H_omega(x)
        z = brentq(f, l + Lg * 1e-9, r - Lg * 1e-9, xtol=1e-15 * Lg, rtol=1e-15, maxiter=200)
        zeros.append(z)
        centres.append((l + r) / 2)
        lev.append(k)
        glen.append(Lg)
    zeros, centres, lev, glen = map(np.array, (zeros, centres, lev, glen))
    theta = np.abs(zeros - centres) / glen
    print(f"theta0 estimate (max |z-centre|/|G| over levels < {NMAX}): {theta.max():.6f}  -> c0 = 1/2 - theta0 = {0.5-theta.max():.6f}")
    for k in range(min(NMAX, 6)):
        print(f"   level {k}: max theta = {theta[lev==k].max():.6f}")
    print()
    hdr = f"{'N':>3} {'#atoms':>7} {'|H|_zeros,omega':>16} {'|H|_zeros,omega_N':>18} {'|H|_centres,omega':>18} {'|H om|_L2(sig) centres':>23} {'S_N':>8}"
    print(hdr)
    for N in range(2, NMAX + 1):
        sel = lev < N
        s = (2.0 / 9.0) ** lev[sel]
        M = N + 5
        a, L = level_intervals(M)
        nodes = a + L / 2
        wts = np.full(len(nodes), 2.0 ** (-M))
        nz = top_eig(gram(nodes, wts, zeros[sel], s))
        nc = top_eig(gram(nodes, wts, centres[sel], s))
        # omega_N: Gauss-Legendre on each level-N interval
        aN, LN = level_intervals(N)
        gx, gw = np.polynomial.legendre.leggauss(10)
        nodesN = (aN[:, None] + LN * (gx[None, :] + 1) / 2).ravel()
        wtsN = (np.ones_like(aN)[:, None] * (1.5 ** N) * LN * gw[None, :] / 2).ravel()
        nzN = top_eig(gram(nodesN, wtsN, zeros[sel], s))
        # dual testing ||H omega||_{L^2(sigma_N)} at centres
        Hc = np.array([H_omega(x) for x in centres[sel]])
        dt = np.sqrt(np.sum(s * Hc ** 2))
        # dual pivotal sum
        az = np.array([g * np.sum(wts / (z - nodes) ** 2) for z, g in zip(zeros[sel], glen[sel])])
        SN = np.sum(s * az ** 2)
        print(f"{N:>3} {sel.sum():>7} {nz:>16.6f} {nzN:>18.6f} {nc:>18.6f} {dt:>23.6f} {SN:>8.3f}")
        sys.stdout.flush()


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 9)
