"""I5, evidence only: the conversion lemma from logistic numbers to e_n(f;p).

Conversion lemma (proved in blind_reconstruction_B.md, Lemma 5.1): let m = min(p,1-p), pi = p(1-p),
n >= 1/pi, sigma >= (n pi)^{-1/2}, and |F(v) - a v| <= eps (1 + v^2/sigma^2) for all v.  Then for every
q >= 1, M >= 2:   e_n(f;p) <= 16 eps + (4 + 8|a|)/(m^2 n).
Dyadic use: l >= m_p := ceil(log2(1/pi)), j = l - m_p, sigma_j = 2^{-j/2}:
   e_{2^l}(f;p) <= 16 eps_j + (4 + 8|a_j|)/(m^2 2^l).
e_n(f;p) is computed by an LP (q = 1, M = 2: the largest e_n among q >= 1, M >= 2) on a fine grid.
"""
import numpy as np
from scipy.optimize import linprog
from scipy.special import expit, logit
from factories import MarkovFactory
from elog import e_from_F


def e_local(g, p, n, q=1, M=2.0, slope0=0.0):
    """min_{deg P <= q} sup_y |f(y) - P(y)| (1 + |y-p|/Delta)^{-M}; g(d) = f(p+d) - f(p)."""
    pi = p * (1 - p)
    D = max(np.sqrt(pi / n), 1.0 / n)
    zmin, zmax = -p / D, (1 - p) / D
    z = np.concatenate([np.linspace(-60, 60, 6001), np.geomspace(60, 1e9, 300), -np.geomspace(60, 1e9, 300)])
    z = z[(z >= zmin) & (z <= zmax)]
    z = np.concatenate([z, [zmin, zmax]])
    d = D * z
    r = g(d) - slope0 * d  # subtracting a linear function does not change e_n (q >= 1)
    w = (1 + np.abs(z)) ** (-M)
    s = float(np.max(np.abs(r) * w))
    if s == 0:
        return 0.0
    rr = r / s
    # variables: c_0..c_q (basis z^k), t ; minimise t
    V = np.vstack([z**k for k in range(q + 1)]).T
    A1 = np.hstack([-(w[:, None] * V), -np.ones((len(z), 1))])   #  w(rr - Vc) <= t
    A2 = np.hstack([(w[:, None] * V), -np.ones((len(z), 1))])    # -w(rr - Vc) <= t
    A = np.vstack([A1, A2])
    b = np.concatenate([-w * rr, w * rr])
    cost = np.zeros(q + 2); cost[-1] = 1
    res = linprog(cost, A_ub=A, b_ub=b, bounds=[(None, None)] * (q + 2), method="highs")
    return s * res.x[-1]


def run(name, g, p, alpha, lmax):
    pi = p * (1 - p); m = min(p, 1 - p)
    mp = int(np.ceil(np.log2(1 / pi)))
    def dx(v):  # x_v - p, accurate for small |v| and overflow-free for large |v|
        em = np.expm1(np.clip(v, -1.0, 1.0))
        return np.where(np.abs(v) <= 1.0, pi * em / (1 + p * em), expit(logit(p) + v) - p)
    F = lambda v: g(dx(np.asarray(v, dtype=float)))
    eps, avals = [], []
    for j in range(lmax - mp + 1):
        e, a = e_from_F(F, 2.0 ** (-j / 2), return_a=True)
        eps.append(e); avals.append(a)
    worst, S_loc, S_log = 0.0, 0.0, 0.0
    print(f"{name}, p={p}, alpha={alpha}, m_p={mp}")
    for l in range(mp, lmax + 1):
        j = l - mp
        n = 2.0 ** l
        en = e_local(g, p, n, slope0=avals[j] / pi)
        bound = 16 * eps[j] + (4 + 8 * abs(avals[j])) / (m * m * n)
        worst = max(worst, en / bound)
        S_loc += 2 ** (l * alpha) * en
        S_log += 2 ** (j * alpha) * eps[j]
        if l % 4 == 0 or l == lmax:
            print(f"  l={l:2d}: e_n={en:.3e}  bound={bound:.3e}  2^(l a) e_n={2**(l*alpha)*en:.4f}"
                  f"  2^(j a) eps_j={2**(j*alpha)*eps[j]:.4f}")
    print(f"  max e_n/bound = {worst:.4f} (lemma: <= 1);  partial sums: local {S_loc:.3f}, logistic {S_log:.3f}")


def main():
    for alpha in [0.4, 0.8]:
        c = 0.9 * 2 ** (2 * alpha - 1)
        run("even cusp at 1/2", lambda d, c=c, a=alpha: c * np.abs(d) ** (2 * a), 0.5, alpha, 36)
        c3 = 0.5 * 2 ** (2 * alpha - 1)
        run("cusp at 0.3 (f = 1/2 + c|x-0.3|^{2a})", lambda d, c=c3, a=alpha: c * np.abs(d) ** (2 * a), 0.3, alpha, 36)
    rng = np.random.default_rng(3)
    fac = MarkovFactory(4, rng, fair_stop=True)
    for p in [0.2, 0.5, 0.85]:
        fp = fac.f(p)[0]
        run("random fair-stop Markov factory", lambda d, p=p, fp=fp: fac.f(p + d) - fp, p, 0.6, 22)


if __name__ == "__main__":
    main()
