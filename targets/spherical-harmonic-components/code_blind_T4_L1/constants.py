"""Constants of the blind reconstruction: rate function Phi, theta_*, c_0(s), and the explicit
threshold n_0 for which the sufficient conditions (V1),(V4),(V5),(V6a),(V6b) of the proof hold
for a concrete parameter choice (s, eta, theta_a, theta_b)."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq


def Phi_mu(th, mu):
    """int_th^{arcsin mu} sqrt(mu^2/sin^2 t - 1) dt"""
    top = np.arcsin(mu)
    if th >= top:
        return 0.0
    return quad(lambda t: np.sqrt(max(mu * mu / np.sin(t) ** 2 - 1.0, 0.0)), th, top,
                limit=400, epsabs=1e-14, epsrel=1e-13)[0]


Phi = lambda th: Phi_mu(th, 0.5)


def theta_star(eta=0.0):
    target = -np.log(np.sin(np.pi / 6 + eta))
    return brentq(lambda th: Phi(th) - target, 1e-4, np.pi / 6 - 1e-12, xtol=1e-15)


def I(kappa, a, b):
    return quad(lambda t: np.sqrt(max(1 - kappa ** 2 / np.sin(t) ** 2, 0.0)), a, b,
                limit=400, epsabs=1e-14, epsrel=1e-13)[0]


def c0(s):
    kap = 1.0 / (4 * s)
    return I(kap, np.arcsin(kap), theta_star(0.0)) / (2 * np.pi * s)


def c_params(s, eta, ta, tb):
    kap = 1.0 / (4 * s)
    thB = np.pi / 6 + eta
    gam = np.sqrt(1 - 1 / (4 * np.sin(thB) ** 2))
    return I(kap, ta, tb) / (2 * np.pi * s) - eta * gam / np.pi


def conditions(n, s, eta, ta, tb, cprime):
    k = n // (4 * s); m = n // 2
    nu = n + 0.5
    thB = np.pi / 6 + eta
    mum = np.sqrt(m * m - 0.25) / nu; ttm = np.arcsin(mum)
    muk = np.sqrt(k * k - 0.25) / nu
    Am = 2 / np.pi * np.sqrt(mum); Ak = 2 / np.pi * np.sqrt(muk)
    cdel = Am * np.sin(np.pi / 4) * np.sin(np.pi / 8) / 4
    taus = np.sin(np.pi / 4) * np.sin(np.pi / (16 * s))
    out = {}
    g2 = 1 - mum ** 2 / np.sin(thB) ** 2
    out['V1'] = nu * np.sqrt(g2) > (2 * (m * m - 0.25) * np.cos(thB) / np.sin(thB) ** 3) / (4 * nu * nu * g2)
    ga2 = 1 - muk ** 2 / np.sin(ta) ** 2
    out['V4'] = (ga2 > 0) and nu * np.sqrt(ga2) > (2 * (k * k - 0.25) * np.cos(ta) / np.sin(ta) ** 3) / (4 * nu * nu * ga2)
    out['V5'] = tb < ttm
    # V6a in logs
    lhs = 0.5 * np.log(np.sin(ttm) / np.sin(ta)) - nu * Phi_mu(tb, mum)
    rhs = np.log(cdel * Ak * taus / 4) + n * np.log(np.sin(thB)) - 2 * np.log(nu)
    out['V6a'] = lhs < rhs
    out['V6b'] = n * np.log(np.sin(tb) / np.sin(thB)) < np.log(Ak * taus / (4 * nu))
    # explicit count lower bound
    kap = 1.0 / (4 * s)
    gam2 = 1 - 1 / (4 * np.sin(thB) ** 2)
    gak = np.sqrt(1 - kap ** 2 / np.sin(ta) ** 2)
    Nlow = (n * n / 4 + (2 * k * nu / np.pi) * I(kap, ta, tb)
            - (n * nu / np.pi) * (eta + 1.16 / n) * np.sqrt(gam2 + 2.0 / n)
            - 2.5 * n - (k / np.pi) * np.log(1 / gak) - 6 * k)
    out['count'] = Nlow >= (0.25 + cprime) * n * n
    out['Nlow/n^2-1/4'] = Nlow / n ** 2 - 0.25
    return out


if __name__ == "__main__":
    ts = theta_star(0.0)
    print("theta_* =", repr(ts), " (deg %.6f)" % np.degrees(ts), " Phi(theta_*) - log2 =", Phi(ts) - np.log(2))
    for s in [3, 5, 7, 9, 11]:
        print("s=%d  c0(s)=%.10f" % (s, c0(s)))
    s = 7
    eta = 1e-3
    tse = theta_star(eta)
    ta = np.arcsin(1 / 28) + 2e-3
    tb = tse - 1e-3
    print("eta=%g theta_*(eta)=%.8f theta_a=%.6f theta_b=%.6f  c(params)=%.10f" % (eta, tse, ta, tb, c_params(s, eta, ta, tb)))
    cprime = 0.001
    # find threshold where all conditions hold (scan multiples of 28)
    first = None
    for n in list(range(28, 200000, 28 * 50)) + list(range(200000, 3000001, 28 * 2000)):
        c = conditions(n, s, eta, ta, tb, cprime)
        allok = all(c[key] for key in ['V1', 'V4', 'V5', 'V6a', 'V6b', 'count'])
        if allok and first is None:
            first = n
            print("first n (coarse scan) with all sufficient conditions:", n, c)
        if n in (28 * 1000, 28 * 10000, 28 * 100000):
            print(n, c)
