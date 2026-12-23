"""Numerical check of Section 3 of the report (scale alpha = 1, so epsilon = 2).

1. w = -u on the real line is the minimal solution of the obstacle problem
        w >= 0,   |D| w >= pi mu - alpha        (|D| = Dirichlet-to-Neumann operator of the half-plane),
   solved on a grid with an M-matrix discretization and an active set method.
   eta = mu - |D|w / pi   (must satisfy 0 <= eta <= alpha/pi, total mass <= N).
2. G = {centred maximal function of eta > alpha/(2 pi)}:   |G| <= 6 pi N/alpha ;
   for b outside G:  h(b+it) = P[w](b+it) <= alpha t/2  for all t > 0  and  dist(b, Xi) >= pi/(e alpha).
3. Zeros s_k = centres of mass of cells of mass one of (rho + alpha/pi)dx;  W = product over Xi and the s_k
   (outside the grid: equally spaced zeros, summed by Gamma functions).
4. Switch functions S_b by the Cauchy integral of 1/W over vertical lines, for the end points b_i of the
   components of G that meet Xi;  F_i = S_{b_i} - S_{b_{i-1}}.
Printed: number of groups, |G| alpha/N, max |S_i|, max (1+alpha|x-b_i|)|S_i(x) - 1_{x<b_i}|, max sum |F_i|^2,
and max |F_i - delta_ij| on Xi (consistency of the contour integral).
"""
import sys
import numpy as np
from scipy.special import loggamma

ALPHA = 1.0
PI = np.pi


class Obstacle:
    def __init__(self, X, n):
        self.X, self.n = X, n
        self.dx = 2 * X / n
        self.x = -X + (np.arange(n) + 0.5) * self.dx
        k = np.arange(n, dtype=float)
        col = np.empty(n)
        col[0] = 4 / (PI * self.dx)
        col[1:] = -1 / (PI * self.dx * (k[1:] ** 2 - 0.25))
        self.fc = np.fft.rfft(np.concatenate([col, [0.0], col[1:][::-1]]))

    def mul(self, w):
        return np.fft.irfft(self.fc * np.fft.rfft(w, 2 * self.n), 2 * self.n)[: self.n]

    def cg(self, act, b, w0):
        w = np.where(act, w0, 0.0)
        r = np.where(act, b - self.mul(w), 0.0)
        p = r.copy()
        rs = r @ r
        tol = 1e-22 * (b[act] @ b[act]) + 1e-300
        for _ in range(4000):
            if rs < tol:
                break
            Ap = np.where(act, self.mul(p), 0.0)
            a = rs / (p @ Ap)
            w += a * p
            r -= a * Ap
            new = r @ r
            p = r + (new / rs) * p
            rs = new
        return w

    def solve(self, idx, mult):
        mu = np.zeros(self.n)
        np.add.at(mu, idx, np.asarray(mult, float) / self.dx)
        b = PI * mu - ALPHA
        act = b > 0
        w = np.zeros(self.n)
        for it in range(500):
            w = self.cg(act, b, w)
            res = self.mul(w) - b
            new = (w > 0) & act | (res < -1e-7)
            if (new == act).all():
                break
            act = new
        eta = mu - self.mul(w) / PI
        return w, eta, mu, it


def maximal_set(eta, dx):
    n = len(eta)
    c = np.concatenate([[0.0], np.cumsum(eta) * dx])
    best = np.zeros(n)
    j = np.arange(n)
    for t in range(0, n):                      # interval of 2t+1 cells centred at cell j
        lo = np.maximum(j - t, 0)
        hi = np.minimum(j + t + 1, n)
        best = np.maximum(best, (c[hi] - c[lo]) / ((2 * t + 1) * dx))
    return best > ALPHA / (2 * PI)


def components(mask):
    d = np.diff(np.concatenate([[0], mask.astype(int), [0]]))
    return list(zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]))     # [start, end)


def analyse(name, pts, X, n, verbose=True):
    ob = Obstacle(X, n)
    idx = np.array([int(round((p + X) / ob.dx - 0.5)) for p, _ in pts])
    mult = np.array([m for _, m in pts])
    uniq = np.unique(idx)
    mult = np.array([mult[idx == u].sum() for u in uniq])
    idx = uniq
    xi = ob.x[idx]
    N = int(mult.sum())
    w, eta, mu, its = ob.solve(idx, mult)
    assert eta.min() > -1e-5 and eta.max() < ALPHA / PI + 1e-5, (eta.min(), eta.max())
    mass = eta.sum() * ob.dx
    assert mass <= N * (1 + 1e-6)
    G = maximal_set(eta, ob.dx)
    comp = [(a, b) for a, b in components(G) if mu[a:b].sum() > 0]
    assert abs(sum(mu[a:b].sum() for a, b in comp) * ob.dx - N) < 1e-6
    left = ob.x[[a for a, _ in comp]] - ob.dx / 2
    right = ob.x[[b - 1 for _, b in comp]] + ob.dx / 2
    bs = np.concatenate([[left[0]], right])
    # property of the good points: sampled b outside G, and all b_i
    good = ob.x[~G]
    good = good[np.abs(good) < 0.9 * X]
    test = np.concatenate([good[:: max(1, len(good) // 150)], bs])
    ratio = 0.0
    act = w > 0
    for t in np.geomspace(2 * ob.dx, 5 * X, 45):
        P = ((t / PI) * w[act][None, :] / ((test[:, None] - ob.x[act][None, :]) ** 2 + t * t)).sum(1) * ob.dx
        ratio = max(ratio, (P / (ALPHA * t / 2)).max())
    dist = np.abs(test[:, None] - xi[None, :]).min()
    # zeros
    rho1 = 2 * ALPHA / PI - eta
    cum = np.concatenate([[0.0], np.cumsum(rho1) * ob.dx])
    edges = np.concatenate([[-X], ob.x + ob.dx / 2])
    K = int(np.floor(cum[-1]))
    e = np.interp(np.arange(K + 1), cum, edges)
    mom = np.concatenate([[0.0], np.cumsum(rho1 * ob.x) * ob.dx])
    s = np.diff(np.interp(np.arange(K + 1), cum, mom))
    hh = PI / (2 * ALPHA)
    qR, qL = e[-1] / hh + 0.5, X / hh + 0.5

    def logW(z):
        z = np.asarray(z, complex)
        out = -loggamma(qR - z / hh) - loggamma(qL + z / hh)
        for a, m in zip(xi, mult):
            out = out + m * np.log(z - a)
        for a in s:
            out = out + np.log(z - a)
        return out

    xs = np.unique(np.concatenate([np.linspace(-0.8 * X, 0.8 * X, 1500), xi + 1e-9,
                                   (bs[:, None] + np.linspace(-4, 4, 41)[None, :]).ravel()]))
    xs = xs[np.abs(xs) < 0.85 * X]
    lx = logW(xs + 0j)
    t = np.arange(-45, 45, 0.02) / ALPHA
    S = np.zeros((len(bs), len(xs)))
    maxS = maxdec = 0.0
    for i, b in enumerate(bs):
        near = s[np.abs(s - b) < 1 / (8 * ALPHA)]
        bp = b if len(near) == 0 else (b - 1 / (8 * ALPHA) if near[0] >= b else b + 1 / (8 * ALPHA))
        val = np.zeros(len(xs), complex)
        for c, sel in ((bp + 1 / (16 * ALPHA), xs < bp), (bp - 1 / (16 * ALPHA), xs >= bp)):
            z = c + 1j * t
            lz = logW(z)
            E = np.exp(lx[sel][:, None] - lz[None, :]) / (z[None, :] - xs[sel][:, None])
            val[sel] = (xs[sel] < c).astype(float) - E.sum(1) * (t[1] - t[0]) / (2 * PI)
        assert np.abs(val.imag).max() < 1e-6 * max(1, np.abs(val).max())
        S[i] = val.real
        maxS = max(maxS, np.abs(S[i]).max())
        maxdec = max(maxdec, ((1 + ALPHA * np.abs(xs - bp)) * np.abs(S[i] - (xs < bp))).max())
    F = np.diff(S, axis=0)
    sq = (F ** 2).sum(0).max()
    pos = np.searchsorted(xs, xi)
    lab = np.array([next(j for j, (a, b) in enumerate(comp) if a <= k < b) for k in idx])
    err = np.abs(F[:, pos] - (np.arange(len(comp))[:, None] == lab[None, :])).max()
    lenG = G.sum() * ob.dx
    print(f"{name:44s} N={N:4d} groups={len(comp):3d} mass(eta)/N={mass / N:5.3f} |G|a/N={lenG * ALPHA / N:5.2f} (<=18.9)"
          f" h/(at/2)<={ratio:4.2f} dist={dist:5.2f} (>=1.15) max|S|={maxS:5.2f} decay={maxdec:6.2f}"
          f" sum F^2<={sq:5.2f} err={err:.0e}", flush=True)
    return sq


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    n = 12000
    analyse("one point, multiplicity 20", [(0, 20)], 300, n)
    for D in (30, 60, 100):
        analyse(f"two points, multiplicity 20, distance {D}", [(-D / 2, 20), (D / 2, 20)], 400, n)
    analyse("multiplicities 40 and 1, distance 48", [(0, 40), (48, 1)], 400, n)
    analyse("equally spaced, distance 5", [(5 * j, 1) for j in range(-20, 21)], 400, n)
    analyse("equally spaced, distance 12", [(12 * j, 1) for j in range(-15, 16)], 500, n)
    for c in (0.05, 0.1, 0.2):
        pts = [(sg * 2.0 ** j, int(np.ceil(c * 2 ** j))) for j in range(3, 9) for sg in (-1, 1)]
        analyse(f"+-2^j, multiplicity {c}*2^j, 3<=j<=8", pts, 900, 18000)
    for trial in range(4):
        dens = (0.05, 0.1, 0.2, 0.3)[trial]
        P = np.sort(rng.uniform(-200, 200, int(400 * dens)))
        analyse(f"random points, density {dens}", [(p, 1) for p in P], 500, n)
    for trial in range(4):
        k = 14
        P = np.sort(rng.uniform(-350, 350, k))
        m = np.minimum(30, np.ceil(rng.pareto(0.9, k))).astype(int)
        analyse(f"random clusters, heavy-tailed mult. ({trial})", list(zip(P, m)), 800, 16000)
