"""Hostile audit A, check 2: interior critical points of the Neumann problem Delta V = -2 with one point
sink on the boundary, on many simply connected domains.  Finite volumes on unions of square cells (walls =
faces without flux, so slits have zero width).  No conformal map and no formula of the note is used.

Detection: V is computed at cell centres, the gradient at the grid vertices, and the winding number of the
gradient along each dual cell (4 vertices) is computed.  A nondegenerate interior critical point gives
winding +-1.  Every hit is listed with its distance to the boundary in units of the mesh size; real
critical points ON the boundary produce hits within O(1) mesh sizes of the boundary, a real interior one
stays at a fixed distance when the mesh is refined.
"""
import sys, time
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu
from scipy.ndimage import distance_transform_edt, label

def solve(mask, wallx=None, wally=None, sinks=((0, 0, 1.0),), h=1.0):
    """mask[i,j]: cell (i,j) in the domain.  wallx[i,j] True: no flux between (i,j),(i+1,j).  sinks: (i,j,weight)."""
    nx, ny = mask.shape
    idx = -np.ones(mask.shape, int); idx[mask] = np.arange(mask.sum()); N = mask.sum()
    ax = mask[:-1, :] & mask[1:, :]
    ay = mask[:, :-1] & mask[:, 1:]
    if wallx is not None: ax &= ~wallx[:-1, :]
    if wally is not None: ay &= ~wally[:, :-1]
    I = np.concatenate([idx[:-1, :][ax], idx[:, :-1][ay]])
    J = np.concatenate([idx[1:, :][ax], idx[:, 1:][ay]])
    W = sp.coo_matrix((np.ones(len(I)), (I, J)), shape=(N, N)); W = (W+W.T).tocsr()
    L = sp.diags(np.asarray(W.sum(1)).ravel())-W
    b = np.full(N, 2*h*h)
    tot = 2*h*h*N
    for (i, j, w) in sinks:
        assert mask[i, j]; b[idx[i, j]] -= tot*w
    # ground one cell
    k0 = idx[sinks[0][0], sinks[0][1]]
    keep = np.ones(N, bool); keep[k0] = False
    A = L[keep][:, keep].tocsc()
    x = np.zeros(N); x[keep] = splu(A, permc_spec='MMD_AT_PLUS_A', options=dict(SymmetricMode=True)).solve(b[keep])
    V = np.full(mask.shape, np.nan); V[mask] = x
    return V, ax, ay

def crit(V, mask, ax, ay, h=1.0):
    """list of (i,j,winding,dist to boundary in cells) of vertex plaquettes with nonzero winding"""
    # vertex (i,j) = corner common to cells (i,j),(i+1,j),(i,j+1),(i+1,j+1)
    ok = mask[:-1, :-1] & mask[1:, :-1] & mask[:-1, 1:] & mask[1:, 1:]
    ok &= ax[:, :-1] & ax[:, 1:] & ay[:-1, :] & ay[1:, :]
    with np.errstate(invalid='ignore'):
        Gx = ((V[1:, :-1]-V[:-1, :-1])+(V[1:, 1:]-V[:-1, 1:]))/2/h
        Gy = ((V[:-1, 1:]-V[:-1, :-1])+(V[1:, 1:]-V[1:, :-1]))/2/h
    G = np.where(ok, Gx+1j*Gy, np.nan)
    a, b, c, d = G[:-1, :-1], G[1:, :-1], G[1:, 1:], G[:-1, 1:]
    good = ok[:-1, :-1] & ok[1:, :-1] & ok[1:, 1:] & ok[:-1, 1:]
    with np.errstate(invalid='ignore', divide='ignore'):
        w = (np.angle(b/a)+np.angle(c/b)+np.angle(d/c)+np.angle(a/d))/(2*np.pi)
    w = np.where(good, np.rint(np.where(np.isfinite(w), w, 0)), 0)
    # distance (in cells) of the plaquette centre = centre of cell (i+1,j+1) to the boundary / to walls
    blocked = np.zeros((2*mask.shape[0]+1, 2*mask.shape[1]+1), bool)     # fine grid: cells at odd, faces at even
    cells = np.zeros_like(blocked); cells[1::2, 1::2] = mask
    openf = cells.copy()
    openf[2:-1:2, 1::2] = ax; openf[1::2, 2:-1:2] = ay
    openf[2:-1:2, 2:-1:2] = ok
    dist = distance_transform_edt(openf)/2.0
    out = []
    for i, j in zip(*np.nonzero(w)):
        out.append((i+1, j+1, int(w[i, j]), dist[2*(i+1)+1, 2*(j+1)+1]))
    # smallest |grad V| at distance >= 6 cells from the boundary
    dv = dist[2:-1:2, 2:-1:2]
    far = ok & (dv >= 6)
    gm = np.nanmin(np.abs(np.where(far, G, np.nan))) if far.any() else np.nan
    return out, gm

def report(name, mask, sinks, wallx=None, wally=None, h=1.0, expect=None):
    lab, n = label(mask); assert n == 1
    t = time.time()
    V, ax, ay = solve(mask, wallx, wally, sinks, h)
    pts, gm = crit(V, mask, ax, ay, h)
    far = [p for p in pts if p[3] >= 4]
    print("%-58s cells %7d  hits(all) %2d  hits(dist>=4h) %d %s  min|grad|(>=6h)/sqrt|D| = %.2e  [%.1fs]" % (
        name, mask.sum(), len(pts), len(far), far[:4] if far else '', gm/np.sqrt(mask.sum()*h*h), time.time()-t)); sys.stdout.flush()
    return far

if __name__ == "__main__":
    tot_far = 0
    print("=== positive controls (two sinks, or a hole): interior critical points must be found")
    n = 120
    m = np.ones((n, n), bool)
    report("square, two opposite sinks", m, ((0, n//2, .5), (n-1, n//2, .5)), h=1/n)
    report("square, two sinks 0.8/0.2 asymmetric", m, ((0, n//3, .8), (n-1, n//2, .2)), h=1/n)
    ring = np.ones((n, n), bool); ring[45:75, 45:75] = False
    report("square with a square hole, one sink", ring, ((0, n//2, 1.),), h=1/n)
    ring2 = np.ones((2*n, n), bool); ring2[70:90, 30:90] = False
    report("rectangle with a hole, one sink", ring2, ((0, 10, 1.),), h=1/n)
    # chamber with a corridor that leaves on the upper side and returns on the lower side, sink far away in the corridor
    ch = np.zeros((300, 260), bool); ch[180:280, 80:180] = True            # chamber
    ch[223:237, 180:240] = True; ch[223:237, 20:80] = True                  # two mouths, up and down
    ch[20:237, 226:240] = True; ch[20:237, 20:34] = True; ch[20:34, 20:240] = True
    report("chamber on a ring corridor (one hole), one sink", ch, ((20, 130, 1.),))
    print("=== simply connected domains, ONE sink")
    for (a, b) in ((400, 40), (800, 20)):
        m = np.ones((a, b), bool)
        for nm, s in (("corner", (0, 0)), ("middle of long side", (a//2, 0)), ("1/4 of long side", (a//4, 0)), ("short side", (0, b//2)), ("short side off centre", (0, b//5))):
            tot_far += len(report("rectangle %dx%d, sink %s" % (a, b, nm), m, ((s[0], s[1], 1.),)))
    # L shape
    n = 80
    m = np.ones((2*n, 2*n), bool); m[n:, n:] = False
    for nm, s in (("reentrant corner", (n-1, n-1)), ("outer corner", (0, 0)), ("end of one arm", (2*n-1, n//2)), ("inner side", (n+n//2, n-1)), ("outer side", (n//2, 0)), ("outer side 2", (n, 0))):
        tot_far += len(report("L-shape, sink %s" % nm, m, ((s[0], s[1], 1.),)))
    # square with a zero-width slit
    n = 160
    m = np.ones((n, n), bool)
    for depth in (0.5, 0.9, 0.98):
        wy = np.zeros((n, n), bool); wy[:int(depth*n), n//3] = True          # wall between (i,j),(i,j+1), i<depth n
        for nm, s in (("tip-side wall", (n//2, n//3)), ("other side of the wall", (n//2, n//3+1)), ("opposite side", (n-1, n//3)), ("mouth of slit", (0, n//3)), ("far corner", (0, n-1))):
            tot_far += len(report("slit square depth %.2f, sink %s" % (depth, nm), m, ((s[0], s[1], 1.),), wally=wy))
    # two rooms and a corridor
    def dumbbell(r1, L, w, r2, off=0):
        H = max(r1, r2)
        m = np.zeros((r1+L+r2, H), bool)
        m[:r1, :r1] = True; m[r1+L:, :r2] = True
        c = min(r1, r2)//2-w//2+off
        m[r1:r1+L, c:c+w] = True
        return m, c
    for (r1, L, w, r2, off) in ((120, 120, 12, 120, 0), (160, 200, 12, 60, 10), (160, 40, 20, 160, 30)):
        m, c = dumbbell(r1, L, w, r2, off)
        for nm, s in (("corridor middle, lower side", (r1+L//2, c)), ("corridor near room 1", (r1+4, c)), ("corridor at 1/4, upper side", (r1+L//4, c+w-1)), ("room 1 corner", (0, 0)), ("room 1 beside the mouth", (r1-1, c-3)), ("room 1 top", (r1//2, r1-1)), ("room 2 far side", (r1+L+r2-1, r2//2))):
            tot_far += len(report("rooms %d,%d corridor %dx%d, sink %s" % (r1, r2, L, w, nm), m, ((s[0], s[1], 1.),)))
    # room + long blind corridor, sink in the corridor
    R, L, w = 160, 400, 16
    m = np.zeros((R+L, R), bool); m[:R, :] = True; m[R:, 40:40+w] = True
    for nm, s in (("corridor 1/10", (R+L//10, 40)), ("corridor middle", (R+L//2, 40)), ("corridor end", (R+L-1, 40+w//2)), ("corridor mouth", (R, 40)), ("room far corner", (0, R-1))):
        tot_far += len(report("big room + corridor, sink %s" % nm, m, ((s[0], s[1], 1.),)))
    # comb and spiral
    n = 200
    m = np.ones((n, n), bool)
    for k in range(1, 5):
        a = k*40
        if k % 2: m[a:a+4, :170] = False
        else: m[a:a+4, 30:] = False
    for nm, s in (("start", (0, 0)), ("end", (n-1, 0)), ("middle channel", (100, 0)), ("bend", (60, n-1)), ("wall in channel 2", (44, 100))):
        tot_far += len(report("serpentine channel, sink %s" % nm, m, ((s[0], s[1], 1.),)))
    print("total number of hits at distance >= 4 cells on simply connected domains with one sink:", tot_far)
    # random polyominoes
    rng = np.random.default_rng(7)
    B = 10
    tot = 0; cnt = 0; cand = []
    def simply(P):
        Q = np.pad(P, 1); l1, n1 = label(Q); l2, n2 = label(~Q, structure=np.ones((3, 3)))
        # no two blocks meeting only at a corner
        d = (Q[:-1, :-1] & Q[1:, 1:] & ~Q[1:, :-1] & ~Q[:-1, 1:]) | (Q[1:, :-1] & Q[:-1, 1:] & ~Q[:-1, :-1] & ~Q[1:, 1:])
        return n1 == 1 and n2 == 1 and not d.any()
    t0 = time.time()
    while cnt < 3000:
        S = rng.integers(5, 9); P = np.zeros((S, S), bool); P[S//2, S//2] = True
        target = rng.integers(6, S*S*2//3)
        for _ in range(4000):
            if P.sum() >= target: break
            i, j = rng.integers(0, S, 2)
            if P[i, j]: continue
            nb = P[max(i-1, 0), j]+0+P[min(i+1, S-1), j]+P[i, max(j-1, 0)]+P[i, min(j+1, S-1)]
            if nb == 0: continue
            P[i, j] = True
            if not simply(P): P[i, j] = False
        m = np.kron(P, np.ones((B, B), bool))
        # random boundary cell
        Q = np.pad(m, 1)
        bd = m & ~(Q[:-2, 1:-1] & Q[2:, 1:-1] & Q[1:-1, :-2] & Q[1:-1, 2:])
        ii, jj = np.nonzero(bd); k = rng.integers(len(ii))
        V, ax, ay = solve(m, sinks=((ii[k], jj[k], 1.),))
        pts, gm = crit(V, m, ax, ay)
        far = [p for p in pts if p[3] >= 3.5]
        cnt += 1; tot += len(far)
        if far: cand.append((P.copy(), ii[k], jj[k], far))
    print("random polyominoes: %d domains, one random sink each: hits at distance >= 3.5 cells: %d  [%.0fs]" % (cnt, tot, time.time()-t0))
    for P, i, j, far in cand[:5]: print(P.astype(int), i, j, far)
