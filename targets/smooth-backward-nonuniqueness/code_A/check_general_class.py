# Curated by Paata Ivanisvili
"""End-to-end check of the hypotheses (W1), (W2), (W4) of Proposition 4.1 of paper/smooth-backward-nonuniqueness for actual classes C{M},
with exactly the constants of the paper: eta = kappa/80, c = kappa/6, L(sigma) = sup{mu: omega(mu) <= kappa sigma/6},
dnu(u) = 9 u^{1/2}/L(sqrt(u/2)) du on [2,infinity) (discretized), V(r) = int (r/(r+u))^2 dnu.
Classes: lambda_l = M_l/M_{l-1} = min(lambda_1 l^{3/2}, l log(l+2)^2) (nearly critical) and lambda_l = l^{3/2} (Gevrey order 3/2)."""
import numpy as np
from math import lgamma
rng = np.random.default_rng(5)
dl = np.pi / 8
N1 = 4000000


def make(name):
    l = np.arange(1, N1 + 1, dtype=float)
    lam = np.minimum(np.log(3) ** 2 * l ** 1.5, l * np.log(l + 2) ** 2) if name == "crit" else l ** 1.5
    assert (np.diff(lam / l) >= -1e-9).all()
    return lam, np.concatenate([[0.0], np.cumsum(np.log(lam))])      # lambda_l, log M_l


def run(name, kappa, r0s):
    lam, logM = make(name)

    def omega(mu):
        n = np.searchsorted(lam, mu, side="right")
        return n * np.log(mu) - logM[n]
    mumax = lam[-1]
    grid = np.exp(np.linspace(np.log(lam[0]), np.log(mumax), 6000))
    om = np.array([omega(m) for m in grid])
    smax = om[-1] * 6 / kappa

    def L(s):                                      # omega(mu) <= kappa s/6, omega nondecreasing and continuous
        t = kappa * np.asarray(s) / 6
        lo = np.interp(t, om, np.log(grid))        # beyond the table: extrapolate by the last slope (only the far tail of nu)
        far = t > om[-1]
        lo = np.where(far, np.log(mumax) + (np.log(np.maximum(t, 1e-300)) - np.log(om[-1])) * 1.02, lo)
        return np.exp(lo)
    rho = 1.05
    out = []
    for r0 in r0s:
        us = 2 * rho ** (np.arange(0, int(np.log(r0 * 1e5) / np.log(rho))) + 0.5)
        w = 9 * np.sqrt(us) / L(np.sqrt(us / 2)) * us * np.log(rho)
        a = r0 / (r0 + us)
        V0 = (w * a ** 2).sum()
        tau0 = (w / (r0 + us)).sum()
        sr = np.sqrt(r0)
        eta = kappa / 80
        c46 = V0 / (r0 ** 1.5 / L(np.array([sr]))[0])
        S = 13 / np.sqrt(V0)
        s = np.linspace(-S, S, 521)
        dw = 1j * s * np.exp(1j * dl * np.sign(s))
        d = 1j * np.exp(1j * dl * np.sign(s)) * (s[1] - s[0])

        def logW(xi, y):
            z = sr * y / V0
            q = 0j
            for _ in range(25):
                f = (w * a ** 2 * q / (1 + a * q)).sum() / V0 + xi + 0.5j * z / np.sqrt(1 + q)
                fp = (w * a ** 2 / (1 + a * q) ** 2).sum() / V0 - 0.25j * z / (1 + q) ** 1.5
                q -= f / fp
            ws = q + dw
            Q = np.outer(dw, a / (1 + a * q))
            lg = np.where(np.abs(Q) < 1e-2, Q ** 2 / 2 - Q ** 3 / 3 + Q ** 4 / 4 - Q ** 5 / 5 + Q ** 6 / 6, Q - np.log1p(Q))
            D = (lg + np.outer(dw, a) - Q) @ w / V0 + xi * dw + 1j * z * dw / (np.sqrt(1 + ws) + np.sqrt(1 + q))
            aw = a * q
            phi = np.where(np.abs(aw) < 1e-3, aw ** 2 / 2 - aw ** 3 / 3 + aw ** 4 / 4, aw - np.log1p(aw))
            return V0 * ((phi * w).sum() / V0 + xi * (1 + q) + 1j * z * np.sqrt(1 + q)) + np.log((np.exp(V0 * D) * d).sum())
        Y = lambda x: x + 1j * kappa * (1 - np.cos(x))
        w1 = 0
        for _ in range(25):
            y = 6 * rng.uniform() * np.exp(2j * np.pi * rng.uniform())
            yp = y + rng.uniform() / sr * np.exp(2j * np.pi * rng.uniform())
            xi = eta * np.exp(2j * np.pi * rng.uniform())
            w1 = max(w1, abs((logW(xi, yp) - logW(xi, y)).real))
        w2 = -9e9
        for ph in np.arange(8) * np.pi / 4:
            xi = eta * np.exp(1j * ph)
            for g in (1, -1):
                for ss in (1e-3, 0.1, np.pi / 6, np.pi / 3):
                    r = (logW(xi, Y(g * (np.pi / 2 + ss))) - logW(xi, Y(g * (np.pi / 2 - ss)))).real
                    w2 = max(w2, r / (sr * ss))
        R0 = 7 * sr / V0
        rad = eta * V0 / r0
        m = np.unique(np.concatenate([np.arange(0, 200), np.exp(np.linspace(5, np.log(N1), 3000)).astype(int)]))
        lf = np.array([lgamma(k + 1.0) for k in m])
        w4 = (lf - m * np.log(rad) - kappa / 6 * sr - m * np.log(2 * np.exp(kappa / 6) / eta) - logM[m]).max()
        print("%5s kappa=%.1f r0=%.0e tau0=%.4f: V(r0)/(r0^{3/2}/L)=%.2f (>=1) | 1/tau0=%.1f<=R=%.0f | 7 sqrt(r0)/V0=%.1e | (W1) max|log|=%.2f (<=3) | (W2) max log ratio/(sqrt(r0)s)=%.3f (<=-kappa=%.1f) | (W4) max log(lhs/rhs)=%.1f (<=0)"
              % (name, kappa, r0, tau0, c46, 1 / tau0, sr, R0, w1, w2, -kappa, w4), flush=True)


for name in ("crit", "gevrey"):
    for kappa in (0.9, 0.3):
        run(name, kappa, (1e8, 1e10))
