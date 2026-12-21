"""Numerical evidence (not proof) for Proposition TP in the example (CP^m, O(1)) = Kostlan's ensemble on RP^m.

Covariance K(x, y) = <x, y>^n on S^m; the normalised 1-jet is U(x) = (f(x), n^{-1/2} grad f(x)) in an orthonormal
tangent frame. For x = e_0 and y = cos(t) e_0 + sin(t) e_1 (geodesic distance t <= pi/2 in RP^m, rescaled distance
rho = sqrt(n) t), print min over rho-bins of
  lam_min(Sigma)            (TP(i): bounded below away from the diagonal),
  lam_2(S) / min(rho,1)^2   (TP(iii): S = Cov(U(y) | U(x))),
  det(Sigma) / rho^(2m+6)   (TP(ii), near the diagonal).
Usage: nice -n 10 python3 tp_kostlan_check.py
"""
import numpy as np


def sigma_hat(n, m, t):
    x = np.zeros(m + 1); x[0] = 1.0
    y = np.zeros(m + 1); y[0] = np.cos(t); y[1] = np.sin(t)
    tx = [np.eye(m + 1)[i] for i in range(1, m + 1)]
    ty = [np.array([-np.sin(t), np.cos(t)] + [0.0] * (m - 1))] + [np.eye(m + 1)[i] for i in range(2, m + 1)]
    c = float(x @ y)

    def cov(p, P, q, Q):
        # Cov of (f(p), grad f(p)) and (f(q), grad f(q)) for K = <p,q>^n, frames P at p and Q at q.
        s = float(p @ q)
        k = m + 1
        M = np.zeros((k, k))
        M[0, 0] = s ** n
        for j, v in enumerate(Q):
            M[0, 1 + j] = n * s ** (n - 1) * float(p @ v)
        for i, u in enumerate(P):
            M[1 + i, 0] = n * s ** (n - 1) * float(u @ q)
            for j, v in enumerate(Q):
                M[1 + i, 1 + j] = n * s ** (n - 1) * float(u @ v) + n * (n - 1) * s ** (n - 2) * float(u @ q) * float(p @ v)
        D = np.diag([1.0] + [n ** -0.5] * m)
        return D @ M @ D

    A = cov(x, tx, x, tx)
    B = cov(x, tx, y, ty)
    C = cov(y, ty, y, ty)
    S = np.block([[A, B], [B.T, C]])
    return S, A, B, C


def main():
    rng_bins = [(0.02, 0.1), (0.1, 0.5), (0.5, 1.0), (1.0, 3.0), (3.0, 10.0), (10.0, 1e9)]
    for m in (2, 3):
        print("m = %d" % m)
        print("%7s  %-12s %10s %12s %14s" % ("n", "rho-bin", "lam_min", "lam2/min(r,1)^2", "det/rho^(2m+6)"))
        for n in (16, 100, 1000, 10000):
            for lo, hi in rng_bins:
                tmax = np.pi / 2
                rhos = np.linspace(lo, min(hi, np.sqrt(n) * tmax), 200)
                if rhos[0] >= rhos[-1]:
                    continue
                lm, l2, dt = np.inf, np.inf, np.inf
                for rho in rhos:
                    t = rho / np.sqrt(n)
                    S, A, B, C = sigma_hat(n, m, t)
                    ev = np.linalg.eigvalsh(S)
                    Sc = C - B.T @ np.linalg.solve(A, B)
                    ev2 = np.linalg.eigvalsh(Sc)
                    lm = min(lm, ev[0])
                    l2 = min(l2, ev2[1] / min(rho, 1.0) ** 2)
                    dt = min(dt, np.prod(ev) / rho ** (2 * m + 6))
                print("%7d  [%5.2f,%5.1f) %10.3e %12.3e %14.3e" % (n, lo, min(hi, np.sqrt(n) * tmax), lm, l2, dt))
        print()


if __name__ == "__main__":
    main()
