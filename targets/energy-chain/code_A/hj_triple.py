"""Search for an invariant region of the triple class  R_G = { u : u_j <= G(u_{j-1}, u_{j+1}) for all j }
for the UNFORCED two-sided chain with data in [0,1].  Computes the smallest G (on a grid) that is closed under
the worst-case window dynamics (differential inclusion with self-consistent neighbour constraints), by a
semi-Lagrangian upper-envelope iteration starting from G = 1.
If G stays bounded and converges -> candidate invariant region (needs rigorous verification).
If G grows past the box -> (numerical evidence that) no region in this class exists.
"""
import numpy as np, sys
from numba import njit

B = float(sys.argv[1]) if len(sys.argv) > 1 else 2.5
n = int(sys.argv[2]) if len(sys.argv) > 2 else 101
dt = float(sys.argv[3]) if len(sys.argv) > 3 else 0.01
iters = int(sys.argv[4]) if len(sys.argv) > 4 else 3000
h = B / (n - 1)


@njit(cache=True)
def interp(G, x, y, h, n):
    # bilinear, clamped to box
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
def step(G, h, n, dt, nsamp):
    Gn = G.copy()
    # A(b) = sup_x G(x, b): max possible left-left neighbour; E(d) = sup_y G(d, y)
    A = np.empty(n); E = np.empty(n)
    for i in range(n):
        A[i] = G[:, i].max()
        E[i] = G[i, :].max()
    maxviol = 0.0
    for i in range(n):
        b = i * h
        for k in range(n):
            d = k * h
            c = G[i, k]
            # admissible a: 0<=a<=A(b), G(a,c) >= b ; admissible e: 0<=e<=E(d), G(c,e) >= d
            Ab = interp_1d(A, b, h, n); Ed = interp_1d(E, d, h, n)
            alo = 1e9; ahi = -1.0
            for s in range(nsamp + 1):
                a = Ab * s / nsamp
                if interp(G, a, c, h, n) >= b - 1e-12:
                    if a < alo: alo = a
                    if a > ahi: ahi = a
            elo = 1e9; ehi = -1.0
            for s in range(nsamp + 1):
                e = Ed * s / nsamp
                if interp(G, c, e, h, n) >= d - 1e-12:
                    if e < elo: elo = e
                    if e > ehi: ehi = e
            if ahi < 0 or ehi < 0:
                continue  # window not realisable
            cdot = b * b - c * d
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
            if best > Gn[i, k]:
                if best - G[i, k] > maxviol: maxviol = best - G[i, k]
                Gn[i, k] = best
    return Gn, maxviol


@njit(cache=True)
def interp_1d(A, x, h, n):
    fx = x / h; i = int(fx)
    if i >= n - 1: return A[n - 1]
    t = fx - i
    return A[i] * (1 - t) + A[i + 1] * t


@njit(cache=True)
def extend(G, h, n):
    # constant extension of G outside the realisable box [0,m]^2, m = current max of G
    m = 0.0
    for i in range(n):
        for k in range(n):
            if i * h <= m + 1e-12 or True:
                pass
    m = G.max()
    im = min(int(m / h) + 1, n - 1)   # first grid index beyond m
    for i in range(n):
        for k in range(n):
            if i >= im or k >= im:
                ii = min(i, im - 1); kk = min(k, im - 1)
                G[i, k] = G[ii, kk]
    return G


EXT = int(sys.argv[5]) if len(sys.argv) > 5 else 1
G = np.ones((n, n))
for it in range(iters):
    G, mv = step(G, h, n, dt, 60)
    if EXT:
        G = extend(G, h, n)
    if it % 100 == 0 or G.max() > B * 0.98:
        print(it, "t=%.2f" % (it * dt), "max G=%.4f" % G.max(), "max increase/step=%.2e" % mv, flush=True)
    if G.max() > B * 0.98:
        print("G reached box boundary: class appears to FAIL (at this resolution)")
        break
    if mv < 1e-9:
        print("converged")
        break
np.save("hj_triple_G.npy", G)
idx = np.unravel_index(np.argmax(G), G.shape)
print("argmax G at (b,d)=", idx[0] * h, idx[1] * h)
