# Curated by Paata Ivanisvili
"""Strict convexity cannot be dropped in Theorem 2 (audit, sections 9 and 13).

K = [0,1] x (-inf,0], density e^t, C = [0,1] x (-inf,-a]: equality holds in the sharp inequality for
A_0 = {t <= -delta a}.  Needles from X(q)=(q-(1-delta)V(q), -a) to Y(q)=(q+delta V(q), 0), V(0)=V(1)=0.
At height lambda (t=-a+lambda a) the abscissa is q+tau V(q), tau=lambda-(1-delta).
With m = g(1-delta) dq, g(l)=a exp(-a(1-l)), a sharp decomposition exists iff
   1+tau V'(q) <= exp(-a tau) for -(1-delta)<=tau<=0   and   1+tau V'(q) >= exp(-a tau) for 0<=tau<=delta.
Both follow from V' >= -(1-exp(-a delta))/delta (and V' < 1/(1-delta), so that X is increasing).
We check the inequalities on a grid, the value of the decomposition, and with a linear program that the
closed sets A with (1) on these tilted needles and their initial pieces have mu(A) >= u^delta.
"""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix


def main(a=1.0, delta=0.5, v0=0.2):
    V = lambda q: v0 * np.sin(np.pi * q)
    dV = lambda q: v0 * np.pi * np.cos(np.pi * q)
    q = np.linspace(0, 1, 2001)
    lim = (1 - np.exp(-a * delta)) / delta
    print(f"a={a}, delta={delta}, V=v0 sin(pi q), v0={v0}: min V'={dV(q).min():.4f} >= {-lim:.4f}, "
          f"max V'={dV(q).max():.4f} < {1/(1-delta):.4f}, max tilt V={V(q).max():.3f}")
    lam = np.linspace(0, 1, 2001)
    tau = lam - (1 - delta)
    det = 1 + tau[None, :] * dV(q)[:, None]
    e = np.exp(-a * tau)[None, :]
    lo = tau <= 0
    print("  max(det - e^{-a tau}) for tau<=0:", f"{(det - e)[:, lo].max():.2e}",
          "  min(det - e^{-a tau}) for tau>=0:", f"{(det - e)[:, ~lo].min():.2e}")
    # value: delta*g(1-delta) + int_{tau>0} (g - g(1-delta)/det) >=0, computed in the coordinates (q,lambda)
    g = lambda l: a * np.exp(-a * (1 - l))
    g0 = g(1 - delta)
    L = np.linspace(1 - delta, 1, 20001)
    w = np.full(L.size, L[1] - L[0]); w[[0, -1]] *= 0.5
    # nu0 = int over (abscissa, lambda) of g - g0/det(q(abscissa)); integral of g0/det over abscissa = g0
    nu0 = ((g(L) - g0) * w).sum()
    u = np.exp(-a)
    print(f"  value of the tilted decomposition = {nu0 + delta*g0:.8f}, 1-u^delta = {1-u**delta:.8f}")

    # linear program: abscissa cells x height cells; tilted needles and initial pieces
    nx, nl, nq = 60, 30, 240
    levels = np.linspace(0, 1, nl + 1)
    muc = (np.exp(-a * (1 - levels[1:])) - np.exp(-a * (1 - levels[:-1]))) / nx
    rows, cols, vals, rhs = [], [], [], []
    k = 0
    sub = 6
    for iq in range(nq):
        qq = (iq + 0.5) / nq
        cells = []
        for j in range(nl):
            for s_ in range(sub):
                l_ = (j + (s_ + 0.5) / sub) / nl
                xx = qq + (l_ - (1 - delta)) * V(qq)
                cells.append((j, min(nx - 1, max(0, int(xx * nx)))))
        for piece in range(1, nl + 1):
            for (j, ix) in cells[: piece * sub]:
                rows.append(k); cols.append(ix * nl + j); vals.append(1 / (nl * sub))
            rhs.append(delta * piece / nl)
            k += 1
    A = coo_matrix((vals, (rows, cols)), shape=(k, nx * nl)).tocsr()
    res = linprog(-np.tile(muc, nx), A_ub=A, b_ub=np.array(rhs), bounds=(0, 1))
    print(f"  linear program with the tilted needles only: 1-P = {1+res.fun:.5f}, u^delta = {u**delta:.5f} "
          f"(grid {nx}x{nl}, {nq} needles)")


if __name__ == "__main__":
    main()
    main(a=2.0, delta=0.4, v0=0.3)
