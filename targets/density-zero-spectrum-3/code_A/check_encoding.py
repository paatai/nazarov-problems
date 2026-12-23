# Curated by Paata Ivanisvili
"""Encoding lemma, numerical illustration (no proof depends on it).

g has spectrum in [-1/2,1/2]; P = sum_n (2 pi/lam) g(t_n) w_n^{-1} psi((t-t_n)/w_n), t_n = 2 pi n/lam,
w_n = w0/(1+(t_n/T)^2), psi a normalized C_c^infty bump on (-1,1).
P^(x) = sum_n (2 pi/lam) g(t_n) psi^(w_n x) e^{-i t_n x}.

Printed for several T: the largest |P^(lam m + xi)| / ||g^||_inf over xi at distance >= d from [-1/2,1/2] (|xi| <= lam/2),
for the copies m = 0, 1, 5, 40, and the length of the support of P.
"""
import numpy as np

# psi^ by quadrature (psi even, real transform)
_y, _q = np.polynomial.legendre.leggauss(400)
_p = np.exp(-1 / (1 - _y ** 2))
_p /= (_q * _p).sum()


def psihat(u):
    u = np.asarray(u, float)
    return np.cos(np.multiply.outer(u, _y)) @ (_q * _p)


_tab_u = np.linspace(0, 400, 400001)
_tab = psihat(_tab_u[:1]) if False else np.concatenate([psihat(_tab_u[i:i + 5000]) for i in range(0, len(_tab_u), 5000)])


def psihat_fast(u):
    u = np.abs(u)
    return np.where(u < 400, np.interp(u, _tab_u, _tab), 0.0)


def g(t):
    s = np.sinc(t / (16 * np.pi))          # sin(t/16)/(t/16)
    return s ** 8                           # spectrum [-1/2, 1/2]


def run(lam, T, w0, d=0.5):
    L = 60 * T
    n = np.arange(-int(L * lam / (2 * np.pi)), int(L * lam / (2 * np.pi)) + 1)
    t = 2 * np.pi * n / lam
    w = w0 / (1 + (t / T) ** 2)
    c = 2 * np.pi / lam * g(t)
    g0 = c.sum()                            # ~ g^(0) = max |g^|
    out = []
    for m in (0, 1, 5, 40):
        xi = np.concatenate([np.linspace(-lam / 2, -0.5 - d, 400), np.linspace(0.5 + d, lam / 2, 400)])
        x = lam * m + xi
        val = np.array([abs(np.sum(c * psihat_fast(w * xx) * np.exp(-1j * t * xx))) for xx in x])
        out.append(val.max() / g0)
    length = 2 * w.sum()
    return out, length


for T in (5, 10, 20, 40):
    out, length = run(lam=40.0, T=T, w0=0.02)
    print("T=%3d  copies m=0,1,5,40: %s   support length %.3f" % (T, "  ".join("%.1e" % v for v in out), length), flush=True)

print("uniformity in the copy number m (lam=40, w0=0.02):")
for T in (20, 40, 80):
    L = 40 * T
    lam, w0, d = 40.0, 0.02, 0.5
    n = np.arange(-int(L * lam / (2 * np.pi)), int(L * lam / (2 * np.pi)) + 1)
    t = 2 * np.pi * n / lam
    w = w0 / (1 + (t / T) ** 2)
    c = 2 * np.pi / lam * g(t)
    res = []
    for m in (1, 10, 100, 1000, 10000):
        xi = np.concatenate([np.linspace(-lam / 2, -0.5 - d, 120), np.linspace(0.5 + d, lam / 2, 120)])
        val = [abs(np.sum(c * psihat_fast(w * (lam * m + z)) * np.exp(-1j * t * (lam * m + z)))) for z in xi]
        res.append(max(val) / c.sum())
    print("T=%3d  m=1,10,100,1000,10000: %s" % (T, "  ".join("%.1e" % v for v in res)), flush=True)
