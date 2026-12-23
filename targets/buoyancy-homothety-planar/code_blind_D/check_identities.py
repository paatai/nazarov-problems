# Curated by Paata Ivanisvili
# Test only (not used in the proofs): identities (3.1), (4.2), (4.3), inequality (4.5),
# Propositions I and II for random non-symmetric C^2_+ bodies with an off-centre origin.
import numpy as np

n = 256
phi = 2 * np.pi * np.arange(n) / n
gx, gw = np.polynomial.legendre.leggauss(120)


class Body:
    def __init__(self, rng, size, shift):
        self.m = np.arange(2, 8)
        while True:
            self.c = size * rng.normal(size=6) / self.m ** 2
            self.s = size * rng.normal(size=6) / self.m ** 2
            self.z = shift * rng.normal(size=2)
            f = np.linspace(0, 2 * np.pi, 4001)
            if self.h(f).min() > 0.12 and self.R(f).min() > 0.03:
                break

    def h(self, f):
        o = self.m * f[..., None]
        return 1 + (self.c * np.cos(o) + self.s * np.sin(o)).sum(-1) - self.z[0] * np.cos(f) - self.z[1] * np.sin(f)

    def dh(self, f):
        o = self.m * f[..., None]
        return (self.m * (-self.c * np.sin(o) + self.s * np.cos(o))).sum(-1) + self.z[0] * np.sin(f) - self.z[1] * np.cos(f)

    def R(self, f):
        o = self.m * f[..., None]
        return 1 + ((1 - self.m ** 2) * (self.c * np.cos(o) + self.s * np.sin(o))).sum(-1)

    def height(self, psi, f):
        return self.h(psi) * np.cos(psi - f) - self.dh(psi) * np.sin(psi - f)

    def width(self, psi, f):
        return self.h(psi) * np.sin(psi - f) + self.dh(psi) * np.cos(psi - f)

    def ends(self, t):
        out = []
        for sg in (1, -1):
            lo, hi = np.zeros(n), np.full(n, np.pi)
            for _ in range(48):
                mid = (lo + hi) / 2
                up = self.height(phi + sg * mid, phi) > t
                lo, hi = np.where(up, mid, lo), np.where(up, hi, mid)
            out.append(phi + sg * (lo + hi) / 2)
        return out

    def cap(self, t):
        b, a = self.ends(t)
        c, r = (a + b) / 2, (b - a) / 2
        psi = c[:, None] + r[:, None] * gx
        F = phi[:, None]
        tau = self.height(psi, F)
        dw = self.R(psi) * np.cos(psi - F) * gw * r[:, None]
        area = ((tau - t[:, None]) * dw).sum(1)
        mom = ((tau ** 2 - t[:, None] ** 2) / 2 * dw).sum(1)
        return area, mom, self.width(b, phi), self.width(a, phi)

    def level(self, delta):
        lo, hi = -self.h(phi + np.pi), self.h(phi)
        for _ in range(44):
            mid = (lo + hi) / 2
            big = self.cap(mid)[0] > delta
            lo, hi = np.where(big, mid, lo), np.where(big, hi, mid)
        return (lo + hi) / 2


def mstar(d, om):
    lo, hi = 0.0, np.pi / 2
    for _ in range(60):
        th = (lo + hi) / 2
        if (th - np.sin(th) * np.cos(th)) / om < d:
            lo = th
        else:
            hi = th
    return 2 / (3 * om) * np.sin(lo) ** 3


rng = np.random.default_rng(7)
worst = dict(id31=0.0, id42=0.0, id43=0.0, ineq45=9.0, propI=9.0, propII=9.0)
for trial in range(8):
    K = Body(rng, 0.25 if trial % 2 else 0.08, 0.35)
    h, dh, R = K.h(phi), K.dh(phi), K.R(phi)
    w = 2 * np.pi / n
    P, Po = (h * R).sum() * w, (h ** -2).sum() * w
    A = lambda f: (f * h * R).sum() * w / P
    Ao = lambda f: (f / h ** 2).sum() * w / Po
    area, kap = P / 2, Po / P
    om = np.sqrt(kap)
    E = np.pi / om
    for r in (0.0, 0.4, 0.8):
        _, _, wp, wm = K.cap(r * h)
        for ww in (wp, wm):
            v = h * ww - r * h * dh
            worst['id31'] = max(worst['id31'], abs(Ao(v ** 2) * kap - (1 - r * r)))
    for fr in (0.03, 0.15, 0.35, 0.5, 0.65, 0.85, 0.97):
        d = fr * area
        t = K.level(d)
        _, H, wp, wm = K.cap(t)
        M, sig, L = H / h, t / h, h * (wp - wm)
        a, da = A(M), A(sig)
        tp = (wp + wm) / 2
        worst['id42'] = max(worst['id42'], abs(a - kap / 12 * Ao(L ** 3)))
        worst['id43'] = max(worst['id43'], abs((t ** 2 - tp ** 2).sum() * w - P + Po / 4 * Ao(L ** 2)))
        worst['ineq45'] = min(worst['ineq45'], da ** 2 - 1 + (1.5 * om * a) ** (2 / 3))
        worst['propI'] = min(worst['propI'], a - mstar(min(d, area - d, E / 2), om))
        worst['propII'] = min(worst['propII'], mstar(min(d, E / 2), om) - Ao(M))
print('largest errors of the identities:', {k: float(worst[k]) for k in ('id31', 'id42', 'id43')})
print('smallest margins of the inequalities:', {k: float(worst[k]) for k in ('ineq45', 'propI', 'propII')})
