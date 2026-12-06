"""Numerical evidence for Theorem B (floating point at 60 digits with mpmath; not part of any proof).

J = [-1, 1], nodes y_j = -cos(j pi/(n-1)), x > 1. For centred frequencies lambda = sigma * mu/|mu|:
  S(lambda; x) = sum_j |w_j|, where sum_j w_j f(y_j) = f(x) for all f in span{e^{i lambda_k t}}  (upper bound for V),
  L(lambda; x) = |f(x)| / sup_J |f| for the interpolant f of T_{n-1} at the nodes (lower bound for V; the sup is
                 taken over a grid of 4001 points, so L is only approximately a lower bound).
Theorem B predicts T_{n-1}(x) - V = gamma_n(x) sigma^2 + O(sigma^4), gamma_n(x) = x (x^2 - 1) U_{n-2}(x) / (2 n (n + 1)).

Run: python3 -B check_theorem_B.py > check_theorem_B.txt
"""
import mpmath as mp

mp.mp.dps = 60


def weights(lam, x, nodes):
    n = len(lam)
    E = mp.matrix(n, n)
    rhs = mp.matrix(n, 1)
    for k in range(n):
        for j in range(n):
            E[k, j] = mp.expj(lam[k] * nodes[j])
        rhs[k] = mp.expj(lam[k] * x)
    return mp.lu_solve(E, rhs)


def run(n, mu, xs, sigmas):
    nodes = [-mp.cos(j * mp.pi / (n - 1)) for j in range(n)]
    mbar = mp.fsum(mu) / n
    mu = [m - mbar for m in mu]
    norm = mp.sqrt(mp.fsum(m * m for m in mu))
    T = lambda t: mp.chebyt(n - 1, t)
    grid = [mp.mpf(-1) + 2 * mp.mpf(i) / 4000 for i in range(4001)]
    print(f"n = {n}, mu proportional to {[mp.nstr(m, 4) for m in mu]}")
    for x in xs:
        x = mp.mpf(x)
        gam = x * (x * x - 1) * mp.chebyu(n - 2, x) / (2 * n * (n + 1))
        print(f"   x = {mp.nstr(x, 4)}: gamma_n(x) = {mp.nstr(gam, 10)}")
        for sg in sigmas:
            sg = mp.mpf(sg)
            lam = [sg * m / norm for m in mu]
            w = weights(lam, x, nodes)
            S = mp.fsum(abs(w[j]) for j in range(n))
            c = [T(y) for y in nodes]
            f = lambda t: mp.fsum(weights(lam, t, nodes)[j] * c[j] for j in range(n))
            supJ = max(abs(f(t)) for t in grid[::8])
            ts = [t for t in grid if abs(abs(f(t)) - supJ) < 1e-3] if False else grid[::8]
            L = abs(f(x)) / supJ
            print(f"      sigma = {mp.nstr(sg, 3)}: (T - S)/sigma^2 = {mp.nstr((T(x) - S) / sg**2, 10)},"
                  f"  (T - S - gamma sigma^2)/sigma^4 = {mp.nstr((T(x) - S - gam * sg**2) / sg**4, 6)},"
                  f"  (T - L)/sigma^2 = {mp.nstr((T(x) - L) / sg**2, 8)}")


if __name__ == "__main__":
    run(3, [-3, 1, 2], [1.5, 3], [0.2, 0.1, 0.05])
    run(4, [-3, -1, 0, 4], [1.5, 3], [0.2, 0.1, 0.05])
    run(5, [-4, -1, 0, 2, 3], [1.5, 3], [0.2, 0.1, 0.05])
