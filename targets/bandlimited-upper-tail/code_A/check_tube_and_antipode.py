"""Evidence only (not used in any proof).

(1) Gegenbauer tube bound: G_l(cosh s) <= exp(l*s), G_l = C_l^{(lam)}/C_l^{(lam)}(1),
    lam = (m-1)/2, and the tube entry ratio
    R_l = int_{|b|<=tau} G_l(1+2|b|^2) db / (exp(2 l tau) * omega_m * tau^m) <= 1
    (b in R^m), which is the entry bound used in Lemma Q_S (Q3).
(2) Zonal kernel on S^2 near the antipode: k_T(theta) = sum_l w_l (2l+1) P_l(cos theta) / sum_l w_l (2l+1)
    with smooth weights w_l = phi((l+1/2)/T)^2 versus the sharp annulus weights w_l = 1[alpha T <= l+1/2 <= T].
    Smooth weights should give rapid decay in T*d(x,y) up to theta = pi; sharp weights give |k_T(pi)| ~ 1/T.

Run: nice -n 10 python3 -B check_tube_and_antipode.py > results.txt
"""
import math

import numpy as np
from scipy.special import eval_gegenbauer, eval_legendre, gammaln


def G(l, lam, t):
    norm = math.exp(gammaln(l + 2 * lam) - gammaln(2 * lam) - gammaln(l + 1))
    return eval_gegenbauer(l, lam, t) / norm


def check_gegenbauer():
    print("(1a) max over l<=150, s in (0,3] of log G_l(cosh s) - l*s  (should be <= 0)")
    s = np.linspace(1e-3, 3.0, 400)
    for m in (2, 3, 4, 5):
        lam = (m - 1) / 2
        worst = -np.inf
        for l in range(0, 151):
            vals = np.log(np.maximum(G(l, lam, np.cosh(s)), 1e-300)) - l * s
            worst = max(worst, vals.max())
        print(f"  m={m}: max = {worst:.3e}")


def check_tube_entries():
    print("(1b) tube entry ratio R_l (should be <= 1), tau = beta/T with T = l_max")
    for m in (2, 3, 4):
        lam = (m - 1) / 2
        omega_m = math.pi ** (m / 2) / math.gamma(m / 2 + 1)
        area_sphere_m1 = 2 * math.pi ** (m / 2) / math.gamma(m / 2)
        worst = 0.0
        for T in (20, 80):
            for beta in (0.5, 2.0, 4 * math.sqrt(m)):
                tau = beta / T
                r = np.linspace(0, tau, 2001)
                for l in (1, T // 4, T // 2, T):
                    f = G(l, lam, 1 + 2 * r ** 2) * area_sphere_m1 * r ** (m - 1)
                    integral = np.trapezoid(f, r)
                    ratio = integral / (math.exp(2 * l * tau) * omega_m * tau ** m)
                    worst = max(worst, ratio)
        print(f"  m={m}: max ratio = {worst:.4f}")


def bump(x, a, b):
    """C^infty function equal to 1 on [a+(b-a)/4... ] built from smooth steps; support (a, b)."""
    def h(t):
        return np.where(t > 0, np.exp(-1.0 / np.maximum(t, 1e-300)), 0.0)

    def step(t):
        return h(t) / (h(t) + h(1 - t))

    return step((x - a) / ((b - a) / 4)) * step((b - x) / ((b - a) / 4))


def check_antipode(alpha=0.3):
    print(f"(2) zonal kernels on S^2, alpha = {alpha}; columns: T, |k(pi)| smooth, |k(pi)| sharp,"
          " max_{theta>=pi/2} |k| smooth, T*|k(pi)| sharp")
    for T in (25, 50, 100, 200, 400):
        ls = np.arange(0, int(1.2 * T) + 2)
        nu = (ls + 0.5) / T
        om = (1 - alpha) / 8
        w_s = bump(nu, alpha + om, 1 - om) ** 2
        w_h = ((nu >= alpha) & (nu <= 1)).astype(float)
        thetas = np.linspace(math.pi / 2, math.pi, 200)
        c = np.cos(thetas)
        Pl = np.array([eval_legendre(l, c) for l in ls])
        ks = (w_s * (2 * ls + 1)) @ Pl / np.sum(w_s * (2 * ls + 1))
        kh = (w_h * (2 * ls + 1)) @ Pl / np.sum(w_h * (2 * ls + 1))
        print(f"  T={T:4d}  {abs(ks[-1]):.2e}  {abs(kh[-1]):.2e}  {np.abs(ks).max():.2e}  {T * abs(kh[-1]):.3f}")


if __name__ == "__main__":
    check_gegenbauer()
    check_tube_entries()
    check_antipode()
