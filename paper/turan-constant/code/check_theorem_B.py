"""Numerical evidence for Theorem B (floating point at 60 digits with mpmath; not part of any proof).

J = [-1, 1], nodes y_j = -cos(j pi/(n-1)), x > 1. For centred frequencies lambda = sigma * mu/|mu|:
  S(lambda; x) = sum_j |w_j|, where sum_j w_j f(y_j) = f(x) for all f in span{e^{i lambda_k t}}  (upper bound for V);
  L(lambda; x) = |f(x)| / sup_J |f| for the interpolant f of T_{n-1} at the nodes (lower bound for V; sup_J |f| is
                 located by golden-section search near the nodes and at the endpoints).
Theorem B predicts T_{n-1}(x) - V = gamma_n(x) sigma^2 + O(sigma^4), gamma_n(x) = x (x^2 - 1) U_{n-2}(x) / (2 n (n + 1)).

Run: python3 -B check_theorem_B.py > check_theorem_B.txt
"""
import mpmath as mp

mp.mp.dps = 60


def golden_max(f, a, b, it=80):
    g = (mp.sqrt(5) - 1) / 2
    c, d = b - g * (b - a), a + g * (b - a)
    fc, fd = f(c), f(d)
    for _ in range(it):
        if fc > fd:
            b, d, fd = d, c, fc
            c = b - g * (b - a)
            fc = f(c)
        else:
            a, c, fc = c, d, fd
            d = a + g * (b - a)
            fd = f(d)
    return max(fc, fd, f(a), f(b))


def run(n, mu, xs, sigmas):
    nodes = [-mp.cos(j * mp.pi / (n - 1)) for j in range(n)]
    mbar = mp.fsum(mu) / n
    mu = [m - mbar for m in mu]
    norm = mp.sqrt(mp.fsum(m * m for m in mu))
    T = lambda t: mp.chebyt(n - 1, t)
    print(f"n = {n}, mu proportional to {[mp.nstr(m, 4) for m in mu]}")
    for x in xs:
        x = mp.mpf(x)
        gam = x * (x * x - 1) * mp.chebyu(n - 2, x) / (2 * n * (n + 1))
        print(f"   x = {mp.nstr(x, 4)}: gamma_n(x) = {mp.nstr(gam, 10)}")
        for sg in sigmas:
            sg = mp.mpf(sg)
            lam = [sg * m / norm for m in mu]
            E = mp.matrix([[mp.expj(lam[k] * nodes[j]) for k in range(n)] for j in range(n)])
            w = mp.lu_solve(E.T, mp.matrix([mp.expj(l * x) for l in lam]))
            S = mp.fsum(abs(w[j]) for j in range(n))
            alpha = mp.lu_solve(E, mp.matrix([T(y) for y in nodes]))
            f = lambda t: mp.fsum(alpha[k] * mp.expj(lam[k] * t) for k in range(n))
            af = lambda t: abs(f(t))
            half = (nodes[1] - nodes[0]) / 2
            supJ = max(af(mp.mpf(-1)), af(mp.mpf(1)),
                       *[golden_max(af, max(-1, y - half), min(1, y + half)) for y in nodes])
            L = abs(f(x)) / supJ
            print(f"      sigma = {mp.nstr(sg, 3)}:  (T - S)/sigma^2 = {mp.nstr((T(x) - S) / sg**2, 10)},"
                  f"  (T - L)/sigma^2 = {mp.nstr((T(x) - L) / sg**2, 10)},"
                  f"  (T - S - gamma sigma^2)/sigma^4 = {mp.nstr((T(x) - S - gam * sg**2) / sg**4, 6)}")


if __name__ == "__main__":
    run(3, [-3, 1, 2], [1.5, 3], [0.2, 0.1, 0.05])
    run(4, [-3, -1, 0, 4], [1.5, 3], [0.2, 0.1, 0.05])
    run(5, [-4, -1, 0, 2, 3], [1.5, 3], [0.2, 0.1, 0.05])
