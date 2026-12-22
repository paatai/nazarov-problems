# Curated by Paata Ivanisvili
"""Check of the two facts behind 'u(t,x) != 0 for ALL x' for a general measure (constructor_A3.md, Part VIII, addition).

Discrete measure dn(u) ~ du/log(u)^2 on [2,infinity) (nearly critical, not a power); W(tau,y) by the contour through the saddle point:
W = const * int exp(N0*[phi(w) + xi(1+w) + i z sqrt(1+w)]) dw,  w = i s exp(i pi/8 sgn s),  z = sqrt(r0) y/N0,  N0 = N(r0).
(1) two-sided estimate WITHOUT additive constant: max over pairs y,y' of | log|W(y)/W(y')| + sqrt(r0) Im(y-y') | / (sqrt(r0)|y-y'|)  (must tend to 0);
(2) for s=|x|-pi/2 in (0,pi/3]: log|W(Y(x))/W(Y(x^b))| / (sqrt(r0) s)  (must be negative, uniformly also as s->0), x^b = pi-x mod 2 pi;
(3) min over the circle of |u| / max(|zeta(x) W(Y(x))|, |zeta(x^b) W(Y(x^b))|)  (must be bounded below)."""
import numpy as np
rho = 1.05
us = 2 * rho ** np.arange(0, 1500)
wt = us * np.log(rho) / np.log(us) ** 2
dl = np.pi / 8


def setup(r0):
    a = r0 / (r0 + us)
    N0 = (wt * a ** 2).sum()
    S = 40 / np.sqrt(N0)
    s = np.linspace(-S, S, 40001)
    w = 1j * s * np.exp(1j * dl * np.sign(s))
    ph = np.zeros_like(w)
    for ak, wk in zip(a, wt):
        aw = ak * w
        small = np.abs(aw) < 1e-3
        val = np.where(small, aw ** 2 / 2 - aw ** 3 / 3 + aw ** 4 / 4, aw - np.log1p(aw))
        ph += wk * val
    return N0, w, ph, 1j * np.exp(1j * dl * np.sign(s)) * (s[1] - s[0])


def logW(dat, r0, xi, y):
    N0, w, ph, dw = dat
    E = ph + N0 * xi * (1 + w) + 1j * np.sqrt(r0) * y * np.sqrt(1 + w)
    m = E.real.max()
    I = (np.exp(E - m) * dw).sum()
    return m + np.log(I)          # complex logarithm up to 2 pi i


def step(x):
    x = np.clip(x, 1e-9, 1 - 1e-9)
    return 1 / (1 + np.exp(1 / x - 1 / (1 - x)))


zeta = lambda x: 1.0 if abs(x) <= 2 * np.pi / 3 else (0.0 if abs(x) >= 5 * np.pi / 6 else step((5 * np.pi / 6 - abs(x)) / (np.pi / 6)))
rng = np.random.default_rng(1)
for r0 in (1e5, 1e6, 1e7):
    dat = setup(r0)
    N0 = dat[0]
    worst = 0
    for _ in range(300):
        y = rng.uniform(-5, 5) + 1j * rng.uniform(-1, 3)
        yp = y + 10 ** rng.uniform(-6, 0.3) * np.exp(1j * rng.uniform(0, 2 * np.pi))
        xi = 0.01 * rng.uniform() * np.exp(1j * rng.uniform(0, 2 * np.pi))
        v = (logW(dat, r0, xi, y) - logW(dat, r0, xi, yp)).real + np.sqrt(r0) * (y - yp).imag
        worst = max(worst, abs(v) / (np.sqrt(r0) * abs(y - yp)))
    out = "r0=%.0e N0=%.0f sqrt(r0)/N0=%.3f: (1) %.4f" % (r0, N0, np.sqrt(r0) / N0, worst)
    for kappa in (0.9, 0.3):
        Y = lambda x: x + 1j * kappa * (1 - np.cos(x))
        q = []
        for sgn in (1, -1):
            for s in (1e-5, 1e-3, 0.03, 0.2, 0.5, 0.8, np.pi / 3):
                x, xb = sgn * (np.pi / 2 + s), sgn * (np.pi / 2 - s)
                q.append((logW(dat, r0, 0, Y(x)) - logW(dat, r0, 0, Y(xb))).real / (np.sqrt(r0) * s))
        mn = 9
        for x in np.concatenate([np.linspace(-np.pi, np.pi, 241), np.pi / 2 + np.linspace(-0.02, 0.02, 81), -np.pi / 2 + np.linspace(-0.02, 0.02, 81)]):
            xb = np.sign(x) * (np.pi - abs(x)) if x != 0 else np.pi
            l1, l2 = logW(dat, r0, 0, Y(x)), logW(dat, r0, 0, Y(xb))
            z1, z2 = zeta(x), zeta(xb)
            M = max(l1.real + np.log(max(z1, 1e-300)), l2.real + np.log(max(z2, 1e-300)))
            mn = min(mn, abs(z1 * np.exp(l1 - M) + z2 * np.exp(l2 - M)))
        out += " | kappa=%.1f: (2) max %.3f (theory near -%.2f..-%.2f), (3) %.3f" % (kappa, max(q), 2 * kappa * np.sin(np.pi / 3) / (np.pi / 3), 2 * kappa, mn)
    print(out)
