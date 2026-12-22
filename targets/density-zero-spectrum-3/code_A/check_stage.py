# Curated by Paata Ivanisvili
"""One stage of Lemma 3 with toy parameters (illustration; no proof depends on it).

G = normalized bump on (-1,1), theta = 0, so e^ = G^.  Pieces i_k = -Om..Om, rates lam_k = Lam + kap k, width w,
cut-off rho(t/T).  Everything is computed from the definitions (direct sums over the pulses).
Printed:
  in-band   max |G^ - sum P_k^| / max |G^| on |x| <= Om-1   (Lemma 3: only the time tails of the pieces remain)
  copies    max |sum P_k^ + psi^(wx) G^(y) chi(y-i_k)/psi^(wy)| over the copies m = 1 (y = x - lam_k), relative to max |G^|
  gaps      max |sum P_k^| / max |G^| on [Lam-Om-2, 2 Lam] at distance >= 1/2 from all copies
  support   total length of the pulses
"""
import numpy as np

gl_x, gl_w = np.polynomial.legendre.leggauss(300)


def bump_raw(t):
    out = np.zeros_like(t)
    ok = np.abs(t) < 1
    out[ok] = np.exp(-1 / (1 - t[ok] ** 2))
    return out


norm = (gl_w * bump_raw(gl_x)).sum()
psi_nodes = bump_raw(gl_x) / norm


def psihat(u):
    u = np.atleast_1d(np.asarray(u, float))
    return np.cos(np.multiply.outer(u, gl_x)) @ (gl_w * psi_nodes)


def S(u):                                   # smooth step, S(u) + S(1-u) = 1
    f = lambda v: np.where(v > 0, np.exp(-1 / np.maximum(v, 1e-300)), 0.0)
    return f(u) / (f(u) + f(1 - u))


chi = lambda x: S(1 - np.abs(x))
rho = lambda s: S(2 - 2 * np.abs(s))
Ghat = psihat                                # G = psi


def stage(Om, Lam, kap, T, w):
    N = 2 * Om + 1
    ks = np.arange(N)
    ik, lam = ks - Om, Lam + kap * ks
    pieces = []
    total = 0.0
    for k in ks:
        xi = ik[k] + gl_x                    # nodes on [i_k-1, i_k+1]
        gh = Ghat(xi) * chi(xi - ik[k]) / psihat(w * xi)
        n = np.arange(-int(T * lam[k] / (2 * np.pi)), int(T * lam[k] / (2 * np.pi)) + 1)
        t = 2 * np.pi * n / lam[k]
        g = (np.exp(1j * np.multiply.outer(t, xi)) @ (gl_w * gh)) / (2 * np.pi)
        pieces.append((t, 2 * np.pi / lam[k] * g * rho(t / T)))
        total += 2 * w * len(n)

    def P(x):
        x = np.atleast_1d(np.asarray(x, float))
        out = np.zeros(len(x), complex)
        for t, c in pieces:
            out += np.exp(-1j * np.multiply.outer(x, t)) @ c
        return out * psihat(w * x)

    Gmax = np.abs(Ghat(np.linspace(-Om, Om, 401))).max()
    xb = np.linspace(-(Om - 1), Om - 1, 801)
    inband = np.abs(Ghat(xb) - P(xb)).max() / Gmax
    cop = 0.0
    for k in ks:
        y = np.linspace(ik[k] - 1, ik[k] + 1, 101)
        x = y + lam[k]
        cop = max(cop, np.abs(P(x) - psihat(w * x) * Ghat(y) * chi(y - ik[k]) / psihat(w * y)).max() / Gmax)
    xs = np.arange(Lam - Om - 2, 2 * Lam, 0.05)
    c = np.array([ik[k] + lam[k] * m for k in ks for m in (1, 2)])
    dist = np.abs(xs[:, None] - c[None, :]).min(1) - 1
    gaps = np.abs(P(xs[dist >= 0.5])).max() / Gmax
    print("Om=%d Lam=%g kap=%g T=%g w=%g:  in-band %.1e  copies %.1e  gaps %.1e  support length %.4f"
          % (Om, Lam, kap, T, w, inband, cop, gaps, total), flush=True)


for T in (10, 20, 40, 80):
    stage(Om=5, Lam=300.0, kap=20.0, T=T, w=1e-4)
