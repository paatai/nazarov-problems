# Curated by Paata Ivanisvili
"""Check of the two facts behind 'u(t,x) != 0 for ALL x' for a general measure (constructor_A3.md, Part VIII, addition).

Discrete measure dn(u) ~ du/log(u)^2 on [2,infinity) (nearly critical, not a power).  r0 = saddle point, N0 = N(r0),
W(tau,y) = const * int exp(N0*Psi(w)) dw,  Psi(w) = phi(w) + xi(1+w) + i z sqrt(1+w),  z = sqrt(r0) y/N0,
on the contour w = w_* + i s exp(i pi/8 sgn s) through the critical point w_* of Psi (found by Newton's method).
The lemma is asymptotic: |z| must be small; hence the large r0.
(1) two-sided estimate WITHOUT additive constant: max over pairs y,y' of |log|W(y)/W(y')| + sqrt(r0) Im(y-y')| / (sqrt(r0)|y-y'|),
    compared with |xi|+max|z| (must be at most a constant multiple of it);
(2) for s=|x|-pi/2 in (0,pi/3]: max of log|W(Y(x))/W(Y(x^b))| / (sqrt(r0) s)  (must be negative, uniformly as s->0), x^b = pi-x mod 2 pi;
(3) min over the circle of |u| / max(|zeta(x) W(Y(x))|, |zeta(x^b) W(Y(x^b))|)  (must be bounded below)."""
import numpy as np
rho = 1.15
us = 2 * rho ** np.arange(0, 270)
wt = us * np.log(rho) / np.log(us) ** 2
dl = np.pi / 8


class Dat:
    def __init__(self, r0):
        self.r0 = r0
        self.a = r0 / (r0 + us)
        self.N0 = (wt * self.a ** 2).sum()
        S = 14 / np.sqrt(self.N0)
        s = np.linspace(-S, S, 561)
        self.dw = 1j * s * np.exp(1j * dl * np.sign(s))
        self.d = 1j * np.exp(1j * dl * np.sign(s)) * (s[1] - s[0])

    def logW(self, xi, y):
        a, N0 = self.a, self.N0
        z = np.sqrt(self.r0) * y / N0
        w = 0j
        for _ in range(30):
            f = (wt * a ** 2 * w / (1 + a * w)).sum() / N0 + xi + 0.5j * z / np.sqrt(1 + w)
            fp = (wt * a ** 2 / (1 + a * w) ** 2).sum() / N0 - 0.25j * z / (1 + w) ** 1.5
            w -= f / fp
        ws = w + self.dw
        # Psi(ws)-Psi(w), written without cancellation
        q = np.outer(self.dw, a / (1 + a * w))
        lg = np.where(np.abs(q) < 1e-2, q ** 2 / 2 - q ** 3 / 3 + q ** 4 / 4 - q ** 5 / 5 + q ** 6 / 6, q - np.log1p(q))
        lin = np.outer(self.dw, a) - q
        D = (lg + lin) @ wt / N0 + xi * self.dw + 1j * z * self.dw / (np.sqrt(1 + ws) + np.sqrt(1 + w))
        J = (np.exp(N0 * D) * self.d).sum()
        aw = a * w
        phi = np.where(np.abs(aw) < 1e-3, aw ** 2 / 2 - aw ** 3 / 3 + aw ** 4 / 4, aw - np.log1p(aw))
        return N0 * ((phi * wt).sum() / N0 + xi * (1 + w) + 1j * z * np.sqrt(1 + w)) + np.log(J), abs(z)


step = lambda x: 1 / (1 + np.exp(np.clip(1 / max(x, 1e-9) - 1 / max(1 - x, 1e-9), -700, 700)))
zeta = lambda x: 1.0 if abs(x) <= 2 * np.pi / 3 else (0.0 if abs(x) >= 5 * np.pi / 6 else step((5 * np.pi / 6 - abs(x)) / (np.pi / 6)))
rng = np.random.default_rng(1)
for r0 in (1e8, 1e10):
    d = Dat(r0)
    worst = 0
    for _ in range(40):
        y = rng.uniform(-5, 5) + 1j * rng.uniform(-1, 3)
        yp = y + 10 ** rng.uniform(-4, 0.3) * np.exp(1j * rng.uniform(0, 2 * np.pi))
        xi = 0.003 * rng.uniform() * np.exp(1j * rng.uniform(0, 2 * np.pi))
        (l, z), (lp, zp) = d.logW(xi, y), d.logW(xi, yp)
        v = abs((l - lp).real + np.sqrt(r0) * (y - yp).imag) / (np.sqrt(r0) * abs(y - yp))
        worst = max(worst, v / (abs(xi) + max(z, zp)))
    out = "r0=%.0e N0=%.0f sqrt(r0)/N0=%.4f: (1) quotient/(|xi|+max|z|) <= %.3f" % (r0, d.N0, np.sqrt(r0) / d.N0, worst)
    for kappa in (0.9, 0.3):
        Y = lambda x: x + 1j * kappa * (1 - np.cos(x))
        q = [(d.logW(0, Y(g * (np.pi / 2 + s)))[0] - d.logW(0, Y(g * (np.pi / 2 - s)))[0]).real / (np.sqrt(r0) * s)
             for g in (1, -1) for s in (1e-4, 1e-2, 0.2, 0.5, 0.8, np.pi / 3)]
        mn = 9
        c = 3 / np.sqrt(r0)
        for x in np.concatenate([np.linspace(-np.pi, np.pi, 31), np.pi / 2 + np.linspace(-c, c, 11), -np.pi / 2 + np.linspace(-c, c, 11)]):
            xb = np.sign(x) * (np.pi - abs(x)) if x != 0 else np.pi
            l1, l2 = d.logW(0, Y(x))[0], d.logW(0, Y(xb))[0]
            z1, z2 = zeta(x), zeta(xb)
            M = max(l1.real + np.log(max(z1, 1e-300)), l2.real + np.log(max(z2, 1e-300)))
            mn = min(mn, abs(z1 * np.exp(l1 - M) + z2 * np.exp(l2 - M)))
        out += " | kappa=%.1f: (2) max %.3f (leading term in [-%.2f,-%.2f]), (3) %.3f" % (kappa, max(q), 2 * kappa, 2 * kappa * np.sin(np.pi / 3) / (np.pi / 3), mn)
    print(out, flush=True)
