"""Hostile audit J: independent finite-level minimisers (evidence only).

Kernel functions from Hurwitz zeta functions (mpmath), with the singular parts split off and the smooth remainders
interpolated by Chebyshev series on [0,1] (independent of code_J, which uses Euler-Maclaurin):
  Phi_1(y)  = y^{-b} - (1-y)^{-b} + [zeta(b,1+y) - zeta(b,2-y)]
  Phi_1'(y) = -b y^{-1-b} - b (1-y)^{-1-b} - b [zeta(1+b,1+y) + zeta(1+b,2-y)]
  Vt(z)     = -[z^{1-b} + (1-z)^{1-b}]/(1-b) - [zeta(b-1,1+z) + zeta(b-1,2-z) - 2 zeta(b-1)]/(1-b),   z in [0,1].
Discrete problem: K equal point masses per interval of C_L and one atom per hole, minimise
E = sum_{r>s} c_r c_s Vt(q_r - q_s) over ordered configurations (q_0 fixed) by damped Newton in my own code.
By Corollary periodic (paper) a configuration is k-reflectionless iff sum_s c_s Phi_1(q_r - q_s) = 0 at every r
(the common value is 0); this 'field' is reported.
"""
import sys
import numpy as np
import mpmath as mp
from numpy.polynomial import chebyshev as Ch

mp.mp.dps = 25


def make_kernels(b, deg=40):
    xs = np.cos(np.pi * (np.arange(deg + 1) + 0.5) / (deg + 1)) * 0.5 + 0.5  # Chebyshev nodes on [0,1]
    fP = [float(mp.zeta(b, 1 + x) - mp.zeta(b, 2 - x)) for x in xs]
    fD = [float(-b * (mp.zeta(1 + b, 1 + x) + mp.zeta(1 + b, 2 - x))) for x in xs]
    z1 = mp.zeta(b - 1)
    fV = [float(-(mp.zeta(b - 1, 1 + x) + mp.zeta(b - 1, 2 - x) - 2 * z1) / (1 - b)) for x in xs]
    u = 2 * xs - 1
    cP, cD, cV = (Ch.chebfit(u, f, deg) for f in (fP, fD, fV))

    def red(y):
        y0 = np.mod(np.asarray(y, dtype=float), 1.0)
        return y0

    def Phi(y):
        y0 = red(y)
        with np.errstate(divide="ignore", invalid="ignore"):
            out = y0 ** (-b) - (1 - y0) ** (-b) + Ch.chebval(2 * y0 - 1, cP)
        return np.where(y0 == 0, 0.0, out)

    def dPhi(y):
        y0 = red(y)
        with np.errstate(divide="ignore", invalid="ignore"):
            return -b * y0 ** (-1 - b) - b * (1 - y0) ** (-1 - b) + Ch.chebval(2 * y0 - 1, cD)

    def Vt(z):
        z0 = red(z)
        out = -(z0 ** (1 - b) + (1 - z0) ** (1 - b)) / (1 - b) + Ch.chebval(2 * z0 - 1, cV)
        return np.where(z0 == 0, 0.0, out)

    # self-checks against mpmath
    for y in (0.013, 0.31, 0.77):
        assert abs(Phi(y) - float(mp.zeta(b, y) - mp.zeta(b, 1 - y))) < 1e-11
        assert abs(Vt(y) - float(-(mp.zeta(b - 1, y) + mp.zeta(b - 1, 1 - y) - 2 * z1) / (1 - b))) < 1e-11
    return Phi, dPhi, Vt


def scheme(L, theta):
    h1 = (1 - theta) / 1.5
    ints = [(0.0, 1.0 - h1)]
    for n in range(2, L + 1):
        h = h1 * 4.0 ** (-(n - 1))
        new = []
        for (a, c) in ints:
            m = 0.5 * (a + c)
            new += [(a, m - h / 2), (m + h / 2, c)]
        ints = new
    holes = [(ints[i][1], ints[i + 1][0]) for i in range(len(ints) - 1)] + [(ints[-1][1], 1.0)]
    return ints, holes


def build(ints, holes, K):
    s, c, kind = [], [], []
    for (a, bb), (ha, hb) in zip(ints, holes):
        w = (bb - a) / K
        s += list(a + w * (np.arange(K) + 0.5)); c += [w] * K; kind += [0] * K
        s.append(0.5 * (ha + hb)); c.append(hb - ha); kind.append(1)
    return np.array(s), np.array(c), np.array(kind)


class Problem:
    def __init__(self, c, b):
        self.c = c
        self.Phi, self.dPhi, self.Vt = make_kernels(b)

    def energy(self, q):
        D = q[:, None] - q[None, :]
        return 0.5 * np.sum(np.outer(self.c, self.c) * self.Vt(D))

    def field(self, q):
        D = q[:, None] - q[None, :]
        F = self.Phi(D)
        np.fill_diagonal(F, 0.0)
        return F @ self.c

    def grad_hess(self, q):
        c = self.c
        f = self.field(q)
        g = -c * f
        D = q[:, None] - q[None, :]
        np.fill_diagonal(D, 0.5)
        H1 = -self.dPhi(D)              # Vt'' = -Phi_1' > 0
        np.fill_diagonal(H1, 0.0)
        H = -np.outer(c, c) * H1
        H[np.diag_indices_from(H)] = c * (H1 @ c)
        return g, H

    def minimise(self, q, fixed=None, tol=1e-11, maxit=300):
        """damped Newton; 'fixed' = list of index groups forced to coincide (unplanned atoms)."""
        n = len(q)
        # reduce: variables = representatives; group members follow their representative
        rep = np.arange(n)
        if fixed:
            for grp in fixed:
                rep[list(grp)] = grp[0]
        reps = np.unique(rep)
        P = np.zeros((n, len(reps)))
        for j, r in enumerate(reps):
            P[rep == r, j] = 1.0
        x = P.T @ q / P.sum(axis=0)
        x = x - x[0]
        def ok(xx):
            qq = P @ xx
            return np.all(np.diff(qq) >= 0) and qq[-1] - qq[0] < 1
        E = self.energy(P @ x)
        for it in range(maxit):
            g, H = self.grad_hess(P @ x)
            gr, Hr = P.T @ g, P.T @ H @ P
            if np.max(np.abs(gr)) < tol:
                break
            d = np.zeros_like(x)
            d[1:] = np.linalg.solve(Hr[1:, 1:], -gr[1:])
            t = 1.0
            while t > 1e-12:
                xn = x + t * d
                if ok(xn):
                    En = self.energy(P @ xn)
                    if En <= E + 1e-4 * t * (gr @ d) or abs(En - E) < 1e-14:
                        break
                t *= 0.5
            if t <= 1e-12:
                break
            x, E = xn, En
        q = P @ x
        return q, E, np.max(np.abs(gr))


def analyse(q, c, kind, K, pr):
    nI = len(q) // (K + 1)
    Qm = q.reshape(nI, K + 1)
    first, last = Qm[:, 0], Qm[:, K - 1]
    spf, spl = Qm[:, 1] - Qm[:, 0], Qm[:, K - 1] - Qm[:, K - 2]
    S_len = np.sum(last - first + 0.5 * (spf + spl))
    w = c[kind == 0].reshape(nI, K)[:, 0]
    dens = w[:, None] / (0.5 * (Qm[:, 2:K] - Qm[:, 0:K - 2]))
    mids = 0.5 * (Qm[:, 1:K - 2] + Qm[:, 2:K - 1]).ravel()   # interior midpoints (one particle away from edges)
    Fm = np.array([np.sum(c * pr.Phi(x - q)) for x in mids])
    return S_len, dens.max(), np.max(np.abs(Fm))


if __name__ == "__main__":
    b = float(sys.argv[1]); theta = float(sys.argv[2]); Lmax = int(sys.argv[3]); K = int(sys.argv[4])
    print(f"beta={b} theta={theta} K={K}")
    for L in range(1, Lmax + 1):
        ints, holes = scheme(L, theta)
        s, c, kind = build(ints, holes, K)
        pr = Problem(c, b)
        q, E, gn = pr.minimise(s.copy())
        fld = np.max(np.abs(pr.field(q)))
        S_len, rmax, Fm = analyse(q, c, kind, K, pr)
        print(f"L={L} n={len(q)} E={E:.12f} max|field at particles|={fld:.1e} len(S_L)={S_len:.4f} "
              f"rho_max={rmax:.4f} max|field at interior midpoints|={Fm:.1e}", flush=True)
