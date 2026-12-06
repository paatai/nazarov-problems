"""Triple-class invariant region search for the FORCED chain (f in [0,1], data in [0,1]).
Region:  u_0 <= G0(u_1);   u_j <= G(u_{j-1}, u_{j+1})  (j >= 1).
Window j>=2 : left-left neighbour a admissible iff a <= max(A(b), G0(b)) and G(a,c) >= b.
Window j=1  : additionally a = sqrt(f) in [0,1] arbitrary, allowed when b <= G0(c).
Window j=0  : u_0' = f - u_0 u_1 (worst f=1), u_1' = u_0^2 - u_1 u_2, u_2 admissible.
usage: python3 hj_forced.py B n dt iters eta nsamp out.npz
"""
import numpy as np, sys
from numba import njit, prange

B = float(sys.argv[1]); n = int(sys.argv[2]); dt = float(sys.argv[3]); iters = int(sys.argv[4])
eta = float(sys.argv[5]); nsamp = int(sys.argv[6]); out = sys.argv[7]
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
def step(G, G0, h, n, dt, nsamp, eta):
    Gn = G.copy(); G0n = G0.copy()
    A = np.empty(n); E = np.empty(n)
    for i in range(n):
        A[i] = max(G[:, i].max(), G0[i])
        E[i] = G[i, :].max()
    incr = np.zeros(n)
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
            # boundary window j=1: a in [0,1] if b <= G0(c)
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
            cdot = b * b - c * d + eta
            best = -1e9
            for sa in range(3):
                a = alo + (ahi - alo) * sa / 2.0
                bdot = a * a - b * c
                for se in range(3):
                    e = elo + (ehi - elo) * se / 2.0
                    ddot = c * c - d * e
                    sb = b - dt * bdot; sd = d - dt * ddot
                    if sb < 0 or sd < 0 or sb > (n - 1) * h or sd > (n - 1) * h:
                        continue
                    val = interp(G, sb, sd, h, n) + dt * cdot
                    if val > best: best = val
            if best > G[i, k]:
                Gn[i, k] = best
                if best - G[i, k] > incr[i]: incr[i] = best - G[i, k]
    # G0 update: point (u1, u0) = (y, G0(y))
    incr0 = 0.0
    for k in range(n):
        y = k * h
        x = G0[k]
        # admissible u2: u2 <= E(y), G(x, u2) >= y
        Ey = interp_1d(E, y, h, n)
        elo = 1e9; ehi = -1.0
        for s in range(nsamp + 1):
            e = Ey * s / nsamp
            if interp(G, x, e, h, n) >= y - 1e-12:
                if e < elo: elo = e
                if e > ehi: ehi = e
        if ehi < 0: continue
        xdot = 1.0 - x * y + eta
        best = -1e9
        for se in range(3):
            e = elo + (ehi - elo) * se / 2.0
            ydot = x * x - y * e
            sy = y - dt * ydot
            if sy < 0 or sy > (n - 1) * h: continue
            val = interp_1d(G0, sy, h, n) + dt * xdot
            if val > best: best = val
        if best > G0[k]:
            G0n[k] = best
            if best - G0[k] > incr0: incr0 = best - G0[k]
    return Gn, G0n, max(incr.max(), incr0)


@njit(cache=True)
def extend(G, G0, h, n):
    m = max(G.max(), G0.max())
    im = min(int(m / h) + 1, n - 1)
    for i in range(n):
        for k in range(n):
            if i >= im or k >= im:
                G[i, k] = G[min(i, im - 1), min(k, im - 1)]
    for k in range(im, n):
        G0[k] = G0[im - 1]
    return G, G0


G = np.ones((n, n)); G0 = np.ones(n)
for it in range(iters):
    G, G0, mv = step(G, G0, h, n, dt, nsamp, eta)
    G, G0 = extend(G, G0, h, n)
    if it % 200 == 0:
        print(it, "t=%.2f" % (it * dt), "max G=%.4f max G0=%.4f" % (G.max(), G0.max()), "incr=%.2e" % mv, flush=True)
    if max(G.max(), G0.max()) > B * 0.98:
        print("REACHED BOX: diverging at this resolution", flush=True)
        break
    if mv < 1e-10:
        print("converged", flush=True)
        break
np.savez(out, G=G, G0=G0, h=h)
idx = np.unravel_index(np.argmax(G), G.shape)
print("final max G=%.5f at (b,d)=(%.4f,%.4f); max G0=%.5f" % (G.max(), idx[0] * h, idx[1] * h, G0.max()))
