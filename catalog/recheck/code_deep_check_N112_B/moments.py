# Curated by Paata Ivanisvili
"""Marginal moments of order 6, 8, 10 (Section 26.6 of the text): X,xi independent with law mu, x=X.xi, M=E_X x^4, m4=E_X U_4 x^4<=M,
C=E_X U_2 x^2, U=E U_0, D=C-1-.18(U-1), U_j(t)=t^{j+1}(1+5(t-1)/(n+4))^{-n-j}.  For every xi
   E_X U_j x^j <= (b_j(n)/b_j(90)) [a0+a1(M-3)+a2(M-3)^2+a3 D+a4 D^2-g(M-m4)].
verify_table proves this for all parameters of the extremal law (density exp(-(x-r)_+)), 1-60/2^18<=U<=1.4, 0<=C<=2.4 by subdivision
(double precision with relative allowance 1e-9 in every bound; the slack left at each accepted box is at least 1e-6 relative)."""
import numpy as np, sys
from math import factorial
TAB = {6: (19.75, 16., 4., -40., 480., 7.), 8: (229., 291., 181., -872., 6800., 85.), 10: (4750., 9420., 7850., -30880., 420000., 0.)}


UMAX, CMAX = 1.4, 2.4            # the text uses 1.29 and 1.75; the same table holds in the larger range


def bj(n, j):
    v = (n * (n + 1.)) ** (j // 2)
    for i in range(j):
        v /= n + i
    return v


def hpol(i, t):
    """(1-t)^{i+1} H_i(t/(1-t))"""
    return t ** (i + 1) / (i + 1) + sum(factorial(i) / factorial(q) * t ** q * (1 - t) ** (i + 1 - q) for q in range(i + 1))


def mstd(j, t):
    """standardized j-th moment of the extremal law, decreasing in t=r/(1+r)"""
    return hpol(j, t) * hpol(0, t) ** (j // 2 - 1) / hpol(2, t) ** (j // 2)


def verify_table(j, log=False):
    a0, a1, a2, a3, a4, g = TAB[j]; k = j // 2
    b, b4 = bj(90, j), bj(90, 4)
    U0 = 1 - 60 / 2 ** 18
    T, U, C = np.meshgrid(np.linspace(0, 1, 41), np.linspace(U0, UMAX, 9), np.linspace(0, CMAX, 41), indexing="ij")
    lo = np.stack([T[:-1, :-1, :-1].ravel(), U[:-1, :-1, :-1].ravel(), C[:-1, :-1, :-1].ravel()])
    hi = np.stack([T[1:, 1:, 1:].ravel(), U[1:, 1:, 1:].ravel(), C[1:, 1:, 1:].ravel()])
    total = 0; depth = 0; G = 1e-9
    while lo.shape[1]:
        (t1, u1, c1), (t2, u2, c2) = lo, hi
        L = b * mstd(j, t1) * c2 ** k / u1 ** (k - 1) * (1 + G)                      # upper bound of the left side
        mlo = b4 * mstd(4, t2) * c1 ** 2 / u2 * (1 - G)                              # lower bound of m4
        d1, d2 = c1 - 1 - .18 * (u2 - 1), c2 - 1 - .18 * (u1 - 1)                     # range of D
        v = -a3 / (2 * a4); d = np.clip(v, d1, d2); qD = a3 * d + a4 * d * d          # minimum of the D part (d in range, vertex or nearest end)
        # minimum over M>=m4 of a1(M-3)+a2(M-3)^2-g(M-m4) for m4=mlo (the expression increases with m4: derivative g or a1+2a2(m4-3)>0)
        Ms = 3 - (a1 - g) / (2 * a2)
        x = np.maximum(mlo, Ms)
        q = a1 * (x - 3) + a2 * (x - 3) ** 2 - g * (x - mlo)
        R = a0 + q + qD
        ok = R - L > 1e-6 * (abs(R) + L) + 1e-6
        total += ok.sum(); lo, hi = lo[:, ~ok], hi[:, ~ok]
        if log:
            print("   depth", depth, "open", lo.shape[1])
        if not lo.shape[1]:
            return int(total)
        depth += 1
        if depth > 40 or lo.shape[1] > 4 * 10 ** 6:
            return None
        # split the coordinate with the largest relative influence
        w = (hi - lo) * np.array([[6.0 * k], [1.0 * k], [2.0 * k]])
        m = np.argmax(w, 0); idx = np.arange(lo.shape[1])
        mid = (lo[m, idx] + hi[m, idx]) / 2
        l2, h2 = lo.copy(), hi.copy(); h2[m, idx] = mid; l2[m, idx] = mid
        lo, hi = np.concatenate([lo, l2], 1), np.concatenate([h2, hi], 1)


if __name__ == "__main__":
    # the derivative of the minimum in m4 is g (vertex case) or a1+2 a2 (m4-3)>=a1-(a1-g)=g>=0
    for j in TAB:
        print("order %d: table proved with %s boxes" % (j, verify_table(j)), flush=True)


def mom_data(R, L, A2, caps):
    """radial data for the marginal constraints: dict or None if the conditions of the table are not met.  R: caps.RadLP"""
    n = R.n; kap = 5.0 * (n + 2) / (n + 4); lL = float(L.log().lower()) * n
    S = caps.NodeLP(R)
    rg = {j: caps.U_range(n, kap, j, R.l, R.h) for j in (0, 2, 4, 6, 8, 10)}
    nd = {j: caps.U_nodes(n, kap, j, R.l, R.h, S.w2) + (0.0,) for j in rg}
    one = (np.ones(len(R.l)), np.ones(len(R.l)), np.zeros(len(R.l)), 1.0, 1.0)
    mean = lambda *parts: S.sup(*caps.lin_nodes(parts))
    U0lo, U0hi = -mean((-1, nd[0])), mean((1, nd[0]))
    E2hi = mean((1, nd[2])); d2 = R.sup(np.maximum((1 - rg[2][0]) ** 2, (1 - rg[2][1]) ** 2))
    if not (U0lo >= 1 - 60 / 2 ** 18 and U0hi <= UMAX and E2hi + np.sqrt(d2 * A2) <= CMAX):
        return dict(fail=(U0lo, U0hi, E2hi, d2))
    if rg[4][1].max() > 1 + 1e-9:
        return dict(fail="U4")
    Dhi = mean((1, nd[2]), (-.18, nd[0]), (-.82, one)); Dlo = -mean((-1, nd[2]), (.18, nd[0]), (.82, one))
    D2 = max(Dlo ** 2, Dhi ** 2) + A2 ** 2 * d2 / n ** 2
    e4 = max(-mean((-1, one), (1, nd[4])), 0.0)                      # lower bound of E(1-U_4)
    out = dict(Dlo=Dlo, Dhi=Dhi, D2=D2, e4=e4, E={}, J={}, U=(U0lo, U0hi))
    for j in (6, 8, 10):
        out["E"][j] = -mean((-1, nd[j]))
        dj = np.maximum((1 - rg[j][0]) ** 2, (1 - rg[j][1]) ** 2)
        out["J"][j] = [(eta, R.sup(dj / (1 + eta * np.exp(-(n - 1) * np.log(R.h) + lL) * (1 - 1e-12)))) for eta in (0.0, 1000.0)]
    return out
