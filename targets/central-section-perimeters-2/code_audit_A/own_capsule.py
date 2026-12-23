"""Own end-to-end check of Section 9 (evidence only): for the long bodies with spherical ends of own_asymptotics.py (c = 5),
compare  (1) the parameter w at which the determinant of the two pole conditions vanishes with
         (2) the parameter w at which the full mode 4 block, discretized directly on the (stretched) sphere without any
             condition at the poles, becomes singular (sign change of a bordered multiplier)."""
import sys
import numpy as np
import own_pair as O
import own_asymptotics as A


def gauge_grad(b, rho, z):
    z0, z = np.sign(z), np.abs(z)
    rr = np.maximum(rho, 1e-300)
    v = z / rr
    G, Gr, Gz = np.zeros_like(z), np.zeros_like(z), np.zeros_like(z)
    s = v < b.vc
    g, g1, _ = b.side(v[s])
    G[s], Gr[s], Gz[s] = rho[s] * g, g - v[s] * g1, g1
    k = ~s
    q = b.c ** 2 - b.R ** 2
    d = np.sqrt((b.c * z[k]) ** 2 - q * (rho[k] ** 2 + z[k] ** 2))
    G[k], Gr[k], Gz[k] = (b.c * z[k] - d) / q, rho[k] / d, (b.c - b.R ** 2 * z[k] / d) / q
    return G, Gr, Gz * z0


def multiplier(c, w, nb, nu, nt, phi=None):
    O.ST = c
    gr = O.Grid([4], nb, nu, nt, 1)
    b = A.Body(c, w)

    def body(_):
        G, Gr, Gz = gauge_grad(b, gr.rho, O.ST * gr.z)
        rt = np.real(np.conj(gr.q) * gr.qt) / np.where(gr.rho > 0, gr.rho, 1)
        return G, Gr * rt + Gz * O.ST * gr.zt
    gr.body = body
    M = gr.linear(0)[4]
    W = np.sqrt(gr.wu)[:, None]
    f = gr.su ** 4                                # a fixed smooth mode 4 function of the plane
    ph = np.zeros(nb); ph[0] = 1.0
    S = np.block([[W * M, W * f[:, None]], [ph[None, :], np.zeros((1, 1))]])
    return np.linalg.lstsq(S, np.r_[np.zeros(nu), 1.0], rcond=None)[0][-1], np.linalg.svd(W * M, compute_uv=False)[-1]


def zero(fun, lo, hi, it=12):
    a, b = fun(lo), fun(hi)
    for _ in range(it):
        m = lo - a * (hi - lo) / (b - a)
        c = fun(m)
        if abs(c) < 1e-13 or hi - lo < 1e-7:
            break
        if a * c <= 0:
            hi, b = m, c
            a *= 0.5
        else:
            lo, a = m, c
            b *= 0.5
    return m


def poles(c, w):
    b = A.Body(c, w)
    ed = [0, 0.5, 1, 1.5, 2, 2.5, 3]
    while ed[-1] * 1.25 < b.vc:
        ed.append(ed[-1] * 1.25)
    ed = np.r_[ed[:-1] if b.vc / ed[-1] < 1.12 else ed, b.vc]
    pw, S, res = A.solve(b.side, ed)
    x, wx = A.panels(np.r_[0, (b.B / b.vc) * (1 - np.geomspace(1, 1e-8, 26))[1:], b.B / b.vc], 12)
    D = np.zeros((2, 2))
    for xx, wt in zip(x, wx):
        P = b.B / xx
        br = [0.0] + [np.arcsin(min(1.0, e / P)) for e in ed[1:]]
        last = br[-1]
        if last > 0.7:
            br = np.unique(np.r_[br, last - np.geomspace(1e-9 + (np.pi / 2 - last) * 0.3, last * 0.8, 14)])
        ph, wp = A.panels(np.unique(br), 10)
        v = P * np.sin(ph)
        L = (1 + P * P) * (wp * A.kG(b.side, (P * np.cos(ph)) ** 2, v) * np.cos(4 * ph)) @ (pw.matrix(v) @ S)
        for i in (0, 1):
            D[i] += wt * xx ** (2 * i) * np.sqrt(1 - xx * xx) * b.B ** 2 / (xx * xx + b.B ** 2) * L
    return c ** 4 * np.linalg.det(D)


if __name__ == "__main__":
    c = 5.0
    ws = zero(lambda w: poles(c, w), 0.3, 1.0)
    print(f"c = {c}: determinant of the pole conditions at w = 0.3, 1.0: {poles(c, .3):+.5f} {poles(c, 1.):+.5f}; zero at w = {ws:.5f}", flush=True)
    for nb, nu, nt in ((24, 40, 600), (40, 64, 1000), (60, 96, 1600), (90, 140, 2400)):
        w0 = zero(lambda w: multiplier(c, w, nb, nu, nt)[0], 0.3, 1.0)
        print(f"   direct discretization nb={nb}: multipliers at 0.3, 1.0: {multiplier(c, .3, nb, nu, nt)[0]:+.3e} {multiplier(c, 1., nb, nu, nt)[0]:+.3e}; "
              f"singular at w = {w0:.5f} (smallest singular value there {multiplier(c, w0, nb, nu, nt)[1]:.1e})", flush=True)
