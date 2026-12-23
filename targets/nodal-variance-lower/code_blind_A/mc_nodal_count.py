"""
Curated by Paata Ivanisvili

Monte Carlo illustration of Theorem 1 for the number N(u) of nodal components.

f_n = sum_m Q_m(theta) (a_m cos(m phi) + b_m sin(m phi)),  a_m, b_m iid N(0,1), with
Q_0 = P_n(cos theta), Q_m = sqrt(2 (n-m)!/(n+m)!) P_n^m(cos theta), so E f_n(x) f_n(y) = P_n(x.y).
Adding Z_s = s P_n(cos theta) is the same as a_0 -> a_0 + s.

N(u) is computed as (number of sign domains on a grid) - 1; positive domains with 4-neighbours, negative
domains with 8-neighbours, periodic in phi.

Two estimators of D_n(s) = E N(f_n + Z_s) - E N(f_n):
  direct:      N(f_n + Z_s) - N(f_n) with the same sample f_n;
  covariance:  (N(f_n) - mean) * (spherical mean of psi_s(f_n)),
               psi_s(y) = exp(-s^2/2) cosh(s y) - 1 - (s^2/2)(y^2 - 1).
The second one is the identity D_F(w) = E (F - EF)(Phi_w - 1 - Psi_w) from the proof of Theorem 1, because
int_{SO(3)} cosh<gZ_s,u> dg is the spherical mean of cosh(s u(x)).  The mean square of the spherical mean of
psi_s(f_n) must be I_n(s) (for s >= 2 this average has heavy tails and converges slowly), and
D_n(s)^2/(I_n(s) Var N) is the squared correlation of the two factors, so Theorem 1 says that it is <= 1.

Output: Var N(f_n), the estimates of D_n(s) with standard errors, and the lower bound D_n(s)^2/I_n(s).
This is an illustration only; no proof depends on it.

Usage: OPENBLAS_NUM_THREADS=1 nice -n 10 python3 mc_nodal_count.py n samples seed direct(0/1)
"""
import math
import sys

import numpy as np
from scipy.ndimage import label
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

from check_denominator import composite_nodes, kernel
from scipy.special import eval_legendre

FOUR = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]])
EIGHT = np.ones((3, 3), dtype=int)


def legendre_table(n, th):
    """Q_m(theta), m = 0..n."""
    t, s = np.cos(th), np.sin(th)
    Q = np.zeros((n + 1, th.size))
    pmm = np.ones_like(th)
    for m in range(n + 1):
        if m > 0:
            pmm = pmm * s * math.sqrt((2 * m - 1) / (2 * m))
        a, b = np.zeros_like(th), pmm.copy()
        for k in range(m, n):
            a, b = b, ((2 * k + 1) * t * b - math.sqrt((k + m) * (k - m)) * a) / math.sqrt((k + 1 + m) * (k + 1 - m))
        Q[m] = b * (1.0 if m == 0 else math.sqrt(2.0))
    return Q


def count_domains(mask, struct):
    lab, k = label(mask, structure=struct)
    if k <= 1:
        return k
    L, R = lab[:, 0], lab[:, -1]
    pairs = [(L, R)]
    if struct is EIGHT:
        pairs += [(L[1:], R[:-1]), (L[:-1], R[1:])]
    i = np.concatenate([p[0] for p in pairs])
    j = np.concatenate([p[1] for p in pairs])
    ok = (i > 0) & (j > 0)
    i, j = i[ok] - 1, j[ok] - 1
    g = coo_matrix((np.ones(i.size), (i, j)), shape=(k, k))
    return connected_components(g, directed=False)[0]


def fejer_weights(nth, th):
    """Weights for the nodes cos(theta_i), theta_i = (i+1/2) pi/nth: exact for polynomials of degree < nth."""
    k = np.arange(1, nth // 2 + 1)
    return 2.0 / nth * (1 - 2 * np.sum(np.cos(2 * k[:, None] * th[None, :]) / (4 * k[:, None] ** 2 - 1), axis=0))


def nodal_components(u):
    return count_domains(u > 0, FOUR) + count_domains(u <= 0, EIGHT) - 1


def main():
    n = int(sys.argv[1])
    samples = int(sys.argv[2])
    rng = np.random.default_rng(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
    direct = len(sys.argv) <= 4 or sys.argv[4] == "1"
    svals = [0.0, 0.5, 1.0, 1.5, 2.0, 3.0]
    nth = max(60, 10 * n)
    nph = 2 * nth
    th = (np.arange(nth) + 0.5) * math.pi / nth
    Q = legendre_table(n, th)
    # self-test of the addition theorem
    chk = np.max(np.abs(np.sum(Q ** 2, axis=0) - 1.0))
    data = np.zeros((samples, len(svals)))
    psi = np.zeros((samples, len(svals)))
    fw = fejer_weights(nth, th) / 2
    for r in range(samples):
        a = rng.standard_normal(n + 1)
        b = rng.standard_normal(n + 1)
        coef = np.zeros((nth, nph // 2 + 1), dtype=complex)
        coef[:, 0] = Q[0] * a[0]
        coef[:, 1:n + 1] = (Q[1:] * ((a[1:] - 1j * b[1:]) / 2)[:, None]).T
        u = np.fft.irfft(coef, n=nph, axis=1) * nph
        for i, s in enumerate(svals):
            if s == 0 or direct:
                data[r, i] = nodal_components(u + s * Q[0][:, None])
            if s > 0:
                e = math.exp(-s * s / 2) * np.cosh(s * u) - 1 - s * s / 2 * (u * u - 1)
                psi[r, i] = float(fw @ e.mean(axis=1))
    m = data.mean(axis=0)
    var = data[:, 0].var(ddof=1)
    var_se = math.sqrt(max(np.mean((data[:, 0] - m[0]) ** 4) - var ** 2, 0) / samples)
    nodes, wt = composite_nodes(n)
    P = eval_legendre(n, np.cos(nodes))
    print(f"n={n} samples={samples} addition-theorem error {chk:.1e}: mean N = {m[0]:.4f}, Var N = {var:.4f} +- {var_se:.4f}, "
          f"Var N/(n^2) = {var/n**2:.5f}")
    for i, s in enumerate(svals[1:], start=1):
        d = data[:, i] - data[:, 0]
        D, se = d.mean(), d.std(ddof=1) / math.sqrt(samples)
        I = float(np.sum(wt * np.sin(nodes) * kernel(s * s * P)))
        c = (data[:, 0] - m[0]) * psi[:, i]
        Dc, sec = c.mean(), c.std(ddof=1) / math.sqrt(samples)
        head = f"D direct {D:8.4f} +- {se:.4f} | " if direct else ""
        print(f"   s={s:3.1f}: {head}D covariance {Dc:9.5f} +- {sec:.5f} | D/log n = {Dc/math.log(n):8.5f}"
              f" | E psi^2/I_n = {np.mean(psi[:, i]**2)/I:.3f} | bound D^2/I_n = {Dc*Dc/I:8.4f}"
              f" | ratio to Var N = {Dc*Dc/I/var if var > 0 else float('nan'):.4f}")


if __name__ == "__main__":
    main()
