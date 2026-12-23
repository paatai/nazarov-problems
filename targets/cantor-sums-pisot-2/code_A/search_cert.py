# Curated by Paata Ivanisvili
#
# Floating-point search for a recurrent set (not part of any proof; the proof is the
# separate verifier).  Notation of targets/cantor-sums-2, Section 2:
#   C_a attractor of ax, ax+1-a;  C_b attractor of by, by+1-b;  t in C_a - s C_b iff
#   C_a meets s C_b + t.  A word made of m moves on C_a (bits eps) and n moves on C_b
#   (bits delta) acts (in any order, the two kinds commute) by
#       (s, t) -> (s a^{-m} b^n,  a^{-m} (t + s v - u)),
#   u = (1-a) sum_{i<=m} eps_i a^{i-1},  v = (1-b) sum_{j<=n} delta_j b^{j-1}.
#   Coordinates x = (t+s)/(1+s).  Cells: log-uniform in s on [S0, S0*R], uniform in x on
#   [X0, X1].  Iterate: a cell survives if it, or each of its 4 (then 16) sub-boxes, has a
#   word whose image box (bounding box of the 4 corner images, Lemma 2 of cantor-sums-2)
#   lies in the union of surviving cells.  Output: surviving cells and words.
# Run: OPENBLAS_NUM_THREADS=1 nice -n 10 python3 search_cert.py a b S0 R X0 X1 Ns Nx W out.npz
import sys, math, itertools, time
import numpy as np

a = float(eval(sys.argv[1])); b = float(eval(sys.argv[2]))
S0 = float(sys.argv[3]); R = float(sys.argv[4]); X0 = float(sys.argv[5]); X1 = float(sys.argv[6])
Ns = int(sys.argv[7]); Nx = int(sys.argv[8]); W = int(sys.argv[9]); out = sys.argv[10]
S = S0 * R ** (np.arange(Ns + 1) / Ns); Xg = X0 + (X1 - X0) * np.arange(Nx + 1) / Nx
lr = math.log(R) / Ns

def ends(r, k):
    pts = np.zeros(1)
    for j in range(k):
        pts = np.concatenate([pts, pts + (1 - r) * r ** j])
    return pts

words = []   # (m, n, U array, V array) with all bit choices
for m in range(0, W + 1):
    for n in range(0, W + 1 - m):
        if m + n == 0:
            continue
        U = ends(a, m); V = ends(b, n)
        UU, VV = np.meshgrid(U, V, indexing='ij')
        words.append((m, n, UU.ravel(), VV.ravel()))

alive = np.ones((Ns, Nx), dtype=bool)
INIT = len(sys.argv) > 11
if INIT:
    nA, nB = int(sys.argv[11]), int(sys.argv[12])
    EA = ends(a, nA); EB = ends(b, nB)
    def comps(sv):
        L_ = (EA[:, None] + sv * EB[None, :]).ravel(); L_.sort()
        R_ = L_ + a ** nA + sv * b ** nB
        Rm = np.maximum.accumulate(R_)
        br = np.where(L_[1:] > Rm[:-1])[0]
        st = np.concatenate([[L_[0]], L_[br + 1]]); en = np.concatenate([Rm[br], [Rm[-1]]])
        return st, en
    for i in range(Ns):
        ok = np.ones(Nx, dtype=bool)
        for sv in (S[i], math.sqrt(S[i] * S[i + 1]), S[i + 1]):
            st, en = comps(sv)
            z1 = Xg[:-1] * (1 + sv); z2 = Xg[1:] * (1 + sv)
            k = np.searchsorted(st, z1, side='right') - 1
            inside = (k >= 0) & (z2 <= en[np.clip(k, 0, len(en) - 1)])
            ok &= inside
        alive[i] = ok
    print("initial alive cells %d/%d, empty rows %d" % (alive.sum(), Ns * Nx, (~alive.any(axis=1)).sum()), flush=True)

def rect_ok(P, i0, i1, j0, j1):
    # all cells [i0,i1) x [j0,j1) alive; P prefix sums of alive; vectorized
    tot = P[i1, j1] - P[i0, j1] - P[i1, j0] + P[i0, j0]
    return (tot == (i1 - i0) * (j1 - j0)) & (i0 >= 0) & (j0 >= 0) & (i1 <= Ns) & (j1 <= Nx) & (i1 > i0) & (j1 > j0)

def box_word(P, s1, s2, x1, x2):
    # find a word mapping the box into alive cells; return (m, n, k) or None
    cs = np.array([s1, s1, s2, s2]); cx = np.array([x1, x2, x1, x2])
    ct = cx * (1 + cs) - cs
    for (m, n, UU, VV) in words:
        f = a ** (-m) * b ** n
        sp = cs * f
        if sp.min() < S[0] or sp.max() > S[-1]:
            continue
        # image t' for each corner and each (u,v)
        tp = a ** (-m) * (ct[None, :] + cs[None, :] * VV[:, None] - UU[:, None])
        xp = (tp + sp[None, :]) / (1 + sp[None, :])
        xmin = xp.min(axis=1); xmax = xp.max(axis=1)
        i0 = int(math.floor(math.log(sp.min() / S0) / lr + 1e-12)); i1 = int(math.ceil(math.log(sp.max() / S0) / lr - 1e-12))
        j0 = np.floor((xmin - X0) / (X1 - X0) * Nx + 1e-12).astype(int)
        j1 = np.ceil((xmax - X0) / (X1 - X0) * Nx - 1e-12).astype(int)
        if i0 < 0 or i1 > Ns or i1 <= i0:
            continue
        jj0 = np.clip(j0, 0, Nx); jj1 = np.clip(j1, 0, Nx)
        tot = P[i1, jj1] - P[i0, jj1] - P[i1, jj0] + P[i0, jj0]
        good = (j0 >= 0) & (j1 <= Nx) & (j1 > j0) & (tot == (i1 - i0) * (j1 - j0)) & (i0 >= 0) & (i1 <= Ns) & (i1 > i0)
        k = np.flatnonzero(good)
        if len(k):
            return (m, n, int(k[0]))
    return None

def cell_ok(P, i, j, depth):
    s1, s2, x1, x2 = S[i], S[i + 1], Xg[j], Xg[j + 1]
    boxes = [(s1, s2, x1, x2)]
    for d in range(depth + 1):
        nb = []; fail = False
        for (p, q_, r_, w_) in boxes:
            if box_word(P, p, q_, r_, w_) is None:
                fail = True; break
        if not fail:
            return True
        # subdivide all boxes
        newb = []
        for (p, q_, r_, w_) in boxes:
            sm = math.sqrt(p * q_); xm = (r_ + w_) / 2
            newb += [(p, sm, r_, xm), (p, sm, xm, w_), (sm, q_, r_, xm), (sm, q_, xm, w_)]
        boxes = newb
    return False

t0 = time.time()
it = 0
while True:
    it += 1
    P = np.zeros((Ns + 1, Nx + 1), dtype=np.int64)
    P[1:, 1:] = np.cumsum(np.cumsum(alive, axis=0), axis=1)
    dele = []
    for i in range(Ns):
        for j in range(Nx):
            if alive[i, j] and not cell_ok(P, i, j, 2):
                dele.append((i, j))
    for (i, j) in dele:
        alive[i, j] = False
    rows = alive.any(axis=1).sum()
    print("iteration %d: deleted %d, alive %d/%d, nonempty rows %d/%d (%.0fs)" %
          (it, len(dele), alive.sum(), Ns * Nx, rows, Ns, time.time() - t0), flush=True)
    if not dele or rows < Ns:
        break
np.savez_compressed(out, alive=alive, S=S, X=Xg, a=a, b=b)
print("done; stable" if not dele else "done; FAILED (empty row)")
