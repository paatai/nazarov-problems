"""Triple-class invariant region for the FORCED chain, monotone upwind finite-difference scheme for
    G_t = max(0, max_{a,e admissible} [ cdot - Gb*bdot - Gd*ddot ] + eta )
(bdot = a^2 - bG, cdot = b^2 - G d, ddot = G^2 - d e), plus the 1D boundary function G0.
Unrealisable nodes get constant extension from the realisable part (rows and columns) to avoid cliffs.
usage: python3 hj_up.py B n cfl iters eta nsamp out.npz [init.npz]
"""
import numpy as np, sys
from numba import njit, prange

B = float(sys.argv[1]); n = int(sys.argv[2]); cfl = float(sys.argv[3]); iters = int(sys.argv[4])
eta = float(sys.argv[5]); nsamp = int(sys.argv[6]); out = sys.argv[7]
init = sys.argv[8] if len(sys.argv) > 8 else None
h = B / (n - 1)


@njit(cache=True)
def interp(G, x, y, h, n):
    if x < 0: x = 0.0
    if y < 0: y = 0.0
    fx = x / h; fy = y / h
    i = int(fx); k = int(fy)
    if i >= n - 1: i = n - 2; fx = n - 1.0
    if k >= n - 1: k = n - 2; fy = n - 1.0
    tx = fx - i; ty = fy - k
    return (G[i, k] * (1 - tx) * (1 - ty) + G[i + 1, k] * tx * (1 - ty) + G[i, k + 1] * (1 - tx) * ty
            + G[i + 1, k + 1] * tx * ty)


@njit(cache=True)
def interp_1d(A, x, h, n):
    if x < 0: x = 0.0
    fx = x / h; i = int(fx)
    if i >= n - 1: return A[n - 1]
    t = fx - i
    return A[i] * (1 - t) + A[i + 1] * t


@njit(cache=True, parallel=True)
def sweep(G, G0, h, n, cfl, nsamp, eta):
    A = np.empty(n); E = np.empty(n)
    for i in range(n):
        A[i] = max(G[:, i].max(), G0[i])
        E[i] = G[i, :].max()
    Hn = np.full((n, n), -1e9)      # -1e9 marks unrealisable
    vmax = np.zeros(n)
    for i in prange(n):
        b = i * h
        for k in range(n):
            d = k * h
            c = G[i, k]
            Ab = interp_1d(A, b, h, n); Ed = interp_1d(E, d, h, n)
            alo = 1e9; ahi = -1.0
            for s in range(nsamp + 1):
                a = Ab * s / nsamp
                if interp(G, a, c, h, n) >= b - 1e-12:
                    if a < alo: alo = a
                    if a > ahi: ahi = a
            if b <= interp_1d(G0, c, h, n) + 1e-12:
                if 0.0 < alo: alo = 0.0
                if 1.0 > ahi: ahi = 1.0
            if ahi < 0: continue
            elo = 1e9; ehi = -1.0
            for s in range(nsamp + 1):
                e = Ed * s / nsamp
                if interp(G, c, e, h, n) >= d - 1e-12:
                    if e < elo: elo = e
                    if e > ehi: ehi = e
            if ehi < 0: continue
            cdot = b * b - c * d
            # one-sided differences
            Gbm = (G[i, k] - G[i - 1, k]) / h if i > 0 else 0.0
            Gbp = (G[i + 1, k] - G[i, k]) / h if i < n - 1 else 0.0
            Gdm = (G[i, k] - G[i, k - 1]) / h if k > 0 else 0.0
            Gdp = (G[i, k + 1] - G[i, k]) / h if k < n - 1 else 0.0
            best = -1e9
            for sa in range(2):
                a = alo if sa == 0 else ahi
                bdot = a * a - b * c
                for se in range(2):
                    e = elo if se == 0 else ehi
                    ddot = c * c - d * e
                    if i == 0 and bdot > 1e-14: continue
                    if k == 0 and ddot > 1e-14: continue
                    if i == 0 and bdot < 0: bdot = 0.0
                    if k == 0 and ddot < 0: ddot = 0.0
                    Gb = Gbm if bdot > 0 else Gbp
                    Gd = Gdm if ddot > 0 else Gdp
                    val = cdot - Gb * bdot - Gd * ddot
                    if val > best: best = val
                    sp = abs(bdot) + abs(ddot)
                    if sp > vmax[i]: vmax[i] = sp
            Hn[i, k] = best
    # G0: point (u1,u0)=(y,G0(y)); u0dot = 1 - x y, u1dot = x^2 - y u2
    H0 = np.full(n, -1e9)
    for k in range(n):
        y = k * h; x = G0[k]
        Ey = interp_1d(E, y, h, n)
        elo = 1e9; ehi = -1.0
        for s in range(nsamp + 1):
            e = Ey * s / nsamp
            if interp(G, x, e, h, n) >= y - 1e-12:
                if e < elo: elo = e
                if e > ehi: ehi = e
        if ehi < 0: continue
        xdot = 1.0 - x * y
        Gm = (G0[k] - G0[k - 1]) / h if k > 0 else 0.0
        Gp = (G0[k + 1] - G0[k]) / h if k < n - 1 else 0.0
        best = -1e9
        for se in range(2):
            e = elo if se == 0 else ehi
            ydot = x * x - y * e
            if k == 0 and ydot > 1e-14: continue
            if k == 0 and ydot < 0: ydot = 0.0
            g = Gm if ydot > 0 else Gp
            val = xdot - g * ydot
            if val > best: best = val
        H0[k] = best
    return Hn, H0, vmax.max()


@njit(cache=True)
def apply(G, G0, Hn, H0, tau, eta):
    n = G.shape[0]
    mv = 0.0
    real = Hn > -1e8
    for i in range(n):
        for k in range(n):
            if real[i, k]:
                inc = Hn[i, k] + eta
                if inc > 0:
                    G[i, k] += tau * inc
                    if tau * inc > mv: mv = tau * inc
    for k in range(n):
        if H0[k] > -1e8:
            inc = H0[k] + eta
            if inc > 0:
                G0[k] += tau * inc
                if tau * inc > mv: mv = tau * inc
    # constant extension of unrealisable nodes: along d (rows) then along b (columns)
    for i in range(n):
        last = -1
        for k in range(n):
            if real[i, k]:
                last = k
            elif last >= 0:
                G[i, k] = G[i, last]
    for k in range(n):
        last = -1
        for i in range(n):
            if real[i, k]:
                last = i
            elif last >= 0 and not real[i, k]:
                G[i, k] = max(G[i, k], G[last, k]) if False else G[last, k]
    last = -1
    for k in range(n):
        if H0[k] > -1e8:
            last = k
        elif last >= 0:
            G0[k] = G0[last]
    return mv


if init:
    dat = np.load(init); G = dat['G'].copy(); G0 = dat['G0'].copy()
else:
    G = np.ones((n, n)); G0 = np.ones(n)
t = 0.0
for it in range(iters):
    Hn, H0, vm = sweep(G, G0, h, n, cfl, nsamp, eta)
    tau = cfl * h / max(vm, 1e-9)
    mv = apply(G, G0, Hn, H0, tau, eta)
    t += tau
    if it % 100 == 0:
        print(it, "t=%.2f" % t, "max G=%.4f max G0=%.4f" % (G.max(), G0.max()), "maxinc/tau=%.2e" % (mv / tau), flush=True)
    if max(G.max(), G0.max()) > B * 0.98:
        print("REACHED BOX: diverging", flush=True)
        break
    if mv / tau < 1e-6:
        print("converged", flush=True)
        break
np.savez(out, G=G, G0=G0, h=h)
idx = np.unravel_index(np.argmax(G), G.shape)
np.savez(out.replace('.npz','_Hn.npz'), Hn=Hn, H0=H0)
print("final max G=%.5f at (b,d)=(%.4f,%.4f); max G0=%.5f; t=%.2f" % (G.max(), idx[0] * h, idx[1] * h, G0.max(), t))
