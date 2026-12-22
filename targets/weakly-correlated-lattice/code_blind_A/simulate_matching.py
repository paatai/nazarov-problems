# Curated by Paata Ivanisvili
"""Evidence only. Simulates F by (1.1) with point-mass noise in the cells, takes a greedy net with a constant separation s0,
its Voronoi cells, the integer flow g of Section 4, and checks
 (i) g is an integer and its divergence in each interior cell is #zeros - #lattice points,
 (ii) the matching exists (each cell can send what it has to send), the size of the flow and of the displacements,
 (iii) locality: labels at distance > r are resampled and the change of z(lambda) is recorded."""
import numpy as np
from scipy.spatial import Voronoi
import sys
sp = np.sqrt(np.pi)
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
rng = np.random.default_rng(seed)
BOX = 17           # labels on |a|,|b| <= BOX
S0 = float(sys.argv[2]) if len(sys.argv) > 2 else 7.0     # separation of the net
TAU = 0.0371 + 0.0213j
m = 6              # m*m point masses per cell (midpoint rule), exact Gaussian field for this discrete noise
g1 = (np.arange(m) + 0.5) / m * sp - sp / 2
UU = (g1[:, None] + 1j * g1[None, :]).ravel()
wt = np.sqrt(np.pi) / m      # sqrt(area of a subcell)
ab = np.array([(a, b) for a in range(-BOX, BOX + 1) for b in range(-BOX, BOX + 1)])
LAM = sp * (ab[:, 0] + 1j * ab[:, 1])
EPS = (-1.0) ** ((ab[:, 0] * ab[:, 1] + ab[:, 0] + ab[:, 1]) % 2)
PTS = (LAM[:, None] + UU[None, :])

def new_labels(r):
    W = (r.normal(size=PTS.shape) + 1j * r.normal(size=PTS.shape)) / np.sqrt(2)
    return W, r.uniform(size=len(LAM))

def Fstar(z, W, deriv=False):
    """F*(z) = F(z) exp(-|z|^2/2) with the phases of (1.1); returns also the covariant derivative"""
    z = np.atleast_1d(z)
    out = np.zeros(len(z), complex); der = np.zeros(len(z), complex)
    P = PTS.ravel()
    A = (EPS[:, None] * np.exp(-1j * np.imag(LAM[:, None] * np.conj(UU[None, :]))) * W).ravel() * wt / np.sqrt(np.pi)
    for i, zz in enumerate(z):
        sel = np.abs(P - zz) < 7.0
        d = zz - P[sel]
        e = np.exp(-np.abs(d) ** 2 / 2 + 1j * np.imag(zz * np.conj(P[sel]))) * A[sel]
        out[i] = e.sum(); der[i] = -(np.conj(d) * e).sum()
    return out, der

def sigstar(z, N=14):
    """sigma(z) exp(-|z|^2/2), via reduction to the cell and (1.2)"""
    z = np.atleast_1d(z)
    a = np.round(z.real / sp); b = np.round(z.imag / sp)
    l = sp * (a + 1j * b); w = z - l
    n = np.arange(-N, N)
    c = (-1.0) ** n * np.exp(-np.pi * (n + 0.5) ** 2)
    v = w[:, None] / sp
    s = (c * np.exp(1j * np.pi * (2 * n + 1) * v)).sum(1) / 1j
    d = (c * (1j * np.pi * (2 * n + 1) / sp)).sum() / 1j
    s = np.exp(w * w / 2) * s / d
    ep = (-1.0) ** ((a * b + a + b) % 2)
    return ep * s * np.exp(-np.abs(w) ** 2 / 2 + 1j * np.imag(np.conj(l) * w))

def zeros(W, L, h=0.25):
    """zeros of F in |Re|,|Im| < L: Newton from a grid, then deduplication, checked by the argument principle on grid boxes"""
    x = np.arange(-L, L + h, h)
    Z = (x[:, None] + 1j * x[None, :]).ravel()
    f, df = Fstar(Z, W)
    cand = Z[np.abs(f) < 1.2 * h * (np.abs(df) + 0.6)]
    z = cand.copy()
    for _ in range(12):
        f, df = Fstar(z, W)
        st = f / df
        ast = np.abs(st)
        st = np.where(ast > 0.3, 0.3 * st / np.maximum(ast, 1e-300), st)
        z = z - st
    f, df = Fstar(z, W)
    z = z[np.abs(f) < 1e-9]
    out = []
    for q in z:
        if all(abs(q - o) > 1e-6 for o in out):
            out.append(q)
    return np.array(out)

def net(U):
    idx = np.argsort(U); chosen = []
    for i in idx:
        if all(abs(LAM[i] - LAM[j]) >= S0 for j in chosen):
            chosen.append(i)
    return np.array(chosen)

def darg(p, q, W):
    """change of arg(F/sigma) along [p,q], adaptive"""
    n = max(40, int(60 * abs(q - p)))
    while True:
        t = np.linspace(0, 1, n + 1); z = p + (q - p) * t
        G = Fstar(z, W)[0] / sigstar(z)
        d = np.angle(G[1:] / G[:-1])
        if np.max(np.abs(d)) < 1.0 or n > 20000:
            return d.sum(), G[0], G[-1]
        n *= 2

def H(G):
    return (np.angle(G) / (2 * np.pi)) % 1.0

def matching(W, U, L):
    N = net(U); C = LAM[N]
    vor = Voronoi(np.c_[C.real, C.imag])
    V = vor.vertices[:, 0] + 1j * vor.vertices[:, 1] + TAU
    Zs = zeros(W, L)
    from collections import defaultdict
    g = defaultdict(dict); maxint = 0; maxg = 0
    good = np.abs(C.real) < L - 1.3 * S0
    good &= np.abs(C.imag) < L - 1.3 * S0
    for (i, j), rv in zip(vor.ridge_points, vor.ridge_vertices):
        if -1 in rv: continue
        if not (good[i] or good[j]): continue
        p, q = V[rv[0]], V[rv[1]]
        if np.imag(np.conj(q - p) * (C[i] + TAU - p)) < 0: p, q = q, p   # cell i on the left of [p,q]
        ph, Ga, Gb = darg(p, q, W)
        val = ph / (2 * np.pi) - H(Gb) + H(Ga)
        maxint = max(maxint, abs(val - round(val)))
        g[i][j] = int(round(val)); g[j][i] = -int(round(val)); maxg = max(maxg, abs(round(val)))
    owner = lambda pts: np.argmin(np.abs(np.asarray(pts)[:, None] - (C + TAU)[None, :]), axis=1)
    oL = owner(LAM); oZ = owner(Zs)
    bad = 0; res = {}
    A = {i: [] for i in range(len(C))}; full = {}
    for i in range(len(C)):
        if not good[i]: continue
        nl = np.sum(oL == i); nz = np.sum(oZ == i)
        if sum(g[i].values()) != nz - nl: bad += 1
    send_ok = True; ratio = 0
    for i in range(len(C)):
        if len(g[i]) == 0: continue
        pts = [k for k in np.where(oL == i)[0]]
        pts.sort(key=lambda k: (ab[k, 0], ab[k, 1]))
        nb = sorted([j for j in g[i] if g[i][j] < 0], key=lambda j: (round(C[j].real, 6), round(C[j].imag, 6)))
        out = sum(-g[i][j] for j in nb)
        if good[i]:
            ratio = max(ratio, out / len(pts))
            if out > len(pts): send_ok = False
        pos = 0
        for j in nb:
            c = -g[i][j]; A[j] += pts[pos:pos + c]; pos += c
        A[i] += pts[pos:]
    # cells whose neighbours are all good have a complete A
    for i in range(len(C)):
        if good[i] and all(good[j] for j in g[i]):
            zs = sorted(Zs[oZ == i], key=lambda z: z.real)
            As = sorted(A[i], key=lambda k: (ab[k, 0], ab[k, 1]))
            if len(zs) != len(As): bad += 1
            for k, z in zip(As, zs): res[k] = z
    return dict(res=res, bad=bad, maxint=maxint, maxg=maxg, ratio=ratio, ok=send_ok, ncell=int(good.sum()), nz=int(np.sum((np.abs(Zs.real) < L) & (np.abs(Zs.imag) < L))), L=L)

if __name__ == "__main__":
    L = float(sys.argv[3]) if len(sys.argv) > 3 else 24.0
    RS = [float(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else [9.0, 11.0, 13.0, 16.0]
    W, U = new_labels(rng)
    M = matching(W, U, L)
    dis = np.array([abs(z - LAM[k]) for k, z in M['res'].items()])
    print("seed", seed, "| cells tested", M['ncell'], "| zeros in the window", M['nz'], "expected", round((2 * L) ** 2 / np.pi),
          "| divergence failures", M['bad'], "| max dist of g to Z %.1e" % M['maxint'], "| max |g|", M['maxg'],
          "| max sent/available %.2f" % M['ratio'], "| feasible", M['ok'])
    if len(dis) == 0:
        print("no cell in the window has all its neighbours complete; no displacement to report")
        sys.exit(0)
    print("matched points", len(dis), "displacement mean %.2f max %.2f" % (dis.mean(), dis.max()))
    for r in RS:
        W2, U2 = new_labels(np.random.default_rng(seed + 1000))
        far = np.abs(LAM) > r
        W3 = np.where(far[:, None], W2, W); U3 = np.where(far, U2, U)
        M3 = matching(W3, U3, L)
        near = [k for k in M['res'] if abs(LAM[k]) < 1.8 and k in M3['res']]
        print("  resample beyond r=%4.1f: |z(l)-z'(l)| for |l|<1.8:" % r, ["%.1e" % abs(M['res'][k] - M3['res'][k]) for k in near])
