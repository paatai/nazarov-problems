"""Trapezoid (slope-tracking) greatest-fixed-point search for a self-covering family.

Same criterion as gfp2.py, but on each rho-cell Q_i = [r_i, r_{i+1}] a piece is a trapezoid
    P(rho) = [L0 + th (L1 - L0),  R0 + th (R1 - R0)],   th = (rho - r_i)/(r_{i+1} - r_i) in [0, 1],
stored by its endpoint values at the two ends of the cell.  Child images are exact affine images:
for move (n, m), kappa = b^m/a^n, word pair (u, v), a child-family piece g (values at kappa r_i and
kappa r_{i+1}) is sent to  a^n g + t_u + rho s_v,  i.e. endpoint values  a^n g_e + t_u + r_e s_v.
Inner approximations (all valid for every rho in the cell, because differences of affine functions
are affine and are checked at both ends):
  * union: chain-merge pieces that overlap at both ends; the merged right endpoint is the right
    endpoint of one member (the one largest at mid-cell);
  * intersection: [max of lefts, min of rights] taken separately at both ends (chord of a convex /
    concave function);
  * a child range kappa*Q_i that straddles two cells j, j+1 is glued at the common edge rho_b with
    a deficit shift so that the glued piece lies in F_j on the left part and in F_{j+1} on the right.

usage: python tgfp.py a b lo hi N eta iters out.npz [moves] [slack]
"""
import sys
import time
import json
from fractions import Fraction
import numpy as np
from numba import njit


@njit(cache=True)
def chain_merge(L0, L1, R0, R1, slack):
    n = L0.shape[0]
    mid = (L0 + L1) * 0.5
    o = np.argsort(mid)
    oL0 = np.empty(n); oL1 = np.empty(n); oR0 = np.empty(n); oR1 = np.empty(n)
    k = -1
    cL0 = cL1 = cR0 = cR1 = 0.0
    for t in range(n):
        q = o[t]
        a0 = L0[q] + slack; a1 = L1[q] + slack; b0 = R0[q] - slack; b1 = R1[q] - slack
        if b0 < a0 or b1 < a1:
            continue
        if k >= 0 and a0 <= cR0 and a1 <= cR1:
            if b0 + b1 > cR0 + cR1:
                cR0 = b0; cR1 = b1
        else:
            if k >= 0:
                oL0[k] = cL0; oL1[k] = cL1; oR0[k] = cR0; oR1[k] = cR1
            k += 1
            cL0 = a0; cL1 = a1; cR0 = b0; cR1 = b1
    if k >= 0:
        oL0[k] = cL0; oL1[k] = cL1; oR0[k] = cR0; oR1[k] = cR1
    k += 1
    return oL0[:k], oL1[:k], oR0[:k], oR1[:k]


@njit(cache=True)
def intersect(PL0, PL1, PR0, PR1, QL0, QL1, QR0, QR1, eta):
    """Pieces [max L, min R] (at both ends) over all overlapping pairs, then chain-merged."""
    np_, nq = PL0.shape[0], QL0.shape[0]
    cap = 4 * (np_ + nq) + 16
    oL0 = np.empty(cap); oL1 = np.empty(cap); oR0 = np.empty(cap); oR1 = np.empty(cap)
    k = 0
    # Q is chain-merged and sorted by mid-left; scan with a window on min-left / max-right
    qlo = np.minimum(QL0, QL1)
    qhi = np.maximum(QR0, QR1)
    order = np.argsort(qlo)
    qlo_s = qlo[order]
    pm = np.empty(nq)
    run = -1e300
    for t in range(nq):
        run = max(run, qhi[order[t]])
        pm[t] = run
    for p in range(np_):
        plo = min(PL0[p], PL1[p]); phi = max(PR0[p], PR1[p])
        # candidates: qlo <= phi and qhi >= plo; all t < t0 have qhi < plo
        hi_idx = np.searchsorted(qlo_s, phi, side="right")
        t0 = np.searchsorted(pm, plo, side="left")
        for t in range(t0, hi_idx):
            q = order[t]
            if qhi[q] < plo:
                continue
            a0 = max(PL0[p], QL0[q]); a1 = max(PL1[p], QL1[q])
            b0 = min(PR0[p], QR0[q]); b1 = min(PR1[p], QR1[q])
            if b0 - a0 >= eta and b1 - a1 >= eta:
                if k >= cap:
                    break
                oL0[k] = a0; oL1[k] = a1; oR0[k] = b0; oR1[k] = b1
                k += 1
    return chain_merge(oL0[:k], oL1[:k], oR0[:k], oR1[:k], 0.0)


@njit(cache=True)
def glue(AL0, AL1, AR0, AR1, BL0, BL1, BR0, BR1, th0, th1, tb):
    """Child family on [c0, c1] straddling cells A=[.., rb] and B=[rb, ..].
    th0: position of c0 in A (0..1); th1: position of c1 in B; tb: position of rb in [c0, c1].
    Returns endpoint values at c0 and c1."""
    na, nb = AL0.shape[0], BL0.shape[0]
    cap = 2 * (na + nb) + 16
    gL0 = np.empty(cap); gL1 = np.empty(cap); gR0 = np.empty(cap); gR1 = np.empty(cap)
    k = 0
    order = np.argsort(BL0)
    bl_s = BL0[order]
    pm = np.empty(nb)
    run = -1e300
    for t in range(nb):
        run = max(run, BR0[order[t]])
        pm[t] = run
    for i in range(na):
        # A at rb is th=1: [AL1, AR1];  B at rb is th=0: [BL0, BR0]
        hi_idx = np.searchsorted(bl_s, AR1[i], side="right")
        t0 = np.searchsorted(pm, AL1[i], side="left")
        for t in range(t0, hi_idx):
            j = order[t]
            if BL0[j] > AR1[i] or AL1[i] > BR0[j]:
                continue
            l0 = AL0[i] + th0 * (AL1[i] - AL0[i])
            r0 = AR0[i] + th0 * (AR1[i] - AR0[i])
            l1 = BL0[j] + th1 * (BL1[j] - BL0[j])
            r1 = BR0[j] + th1 * (BR1[j] - BR0[j])
            lreq = max(AL1[i], BL0[j]); rreq = min(AR1[i], BR0[j])
            lb = l0 + tb * (l1 - l0); rb = r0 + tb * (r1 - r0)
            if lb < lreq:
                d = lreq - lb; l0 += d; l1 += d
            if rb > rreq:
                d = rb - rreq; r0 -= d; r1 -= d
            if l0 <= r0 and l1 <= r1:
                if k >= cap:
                    break
                gL0[k] = l0; gL1[k] = l1; gR0[k] = r0; gR1[k] = r1
                k += 1
    return gL0[:k], gL1[:k], gR0[:k], gR1[:k]


@njit(cache=True)
def images(gL0, gL1, gR0, gR1, sc, sh0, sh1):
    ng, nw = gL0.shape[0], sh0.shape[0]
    L0 = np.empty(ng * nw); L1 = np.empty(ng * nw); R0 = np.empty(ng * nw); R1 = np.empty(ng * nw)
    k = 0
    for w in range(nw):
        for g in range(ng):
            L0[k] = sc * gL0[g] + sh0[w]; L1[k] = sc * gL1[g] + sh1[w]
            R0[k] = sc * gR0[g] + sh0[w]; R1[k] = sc * gR1[g] + sh1[w]
            k += 1
    return L0, L1, R0, R1


def words(r, n):
    t = np.zeros(1)
    for j in range(n):
        t = np.concatenate([t, t + (1 - r) * r ** j])
    return t


def setup(a, b, lo, hi, N, moves):
    edges = np.exp(np.linspace(np.log(lo), np.log(hi), N + 1))
    plan = []
    for i in range(N):
        rl, rh = edges[i], edges[i + 1]
        items = []
        for (n, m) in moves:
            kap = b ** m / a ** n
            c0, c1 = kap * rl, kap * rh
            if c0 < lo or c1 > hi:
                continue
            j0 = int(np.searchsorted(edges, c0, side="right") - 1)
            j1 = int(np.searchsorted(edges, c1, side="left") - 1)
            j0 = min(max(j0, 0), N - 1)
            j1 = min(max(j1, j0), N - 1)
            if j1 > j0 + 1:
                raise RuntimeError("child range spans more than two cells")
            th0 = (c0 - edges[j0]) / (edges[j0 + 1] - edges[j0])
            th1 = (c1 - edges[j1]) / (edges[j1 + 1] - edges[j1])
            tb = (edges[j0 + 1] - c0) / (c1 - c0) if j1 > j0 else 1.0
            tu = words(a, n)
            sv = words(b, m)
            sh0 = (tu[:, None] + rl * sv[None, :]).ravel()
            sh1 = (tu[:, None] + rh * sv[None, :]).ravel()
            items.append((j0, j1, th0, th1, tb, a ** n, sh0, sh1))
        plan.append(items)
    return edges, plan


def child_union(F, items, slack=0.0):
    parts = []
    for (j0, j1, th0, th1, tb, sc, sh0, sh1) in items:
        A = F[j0]
        if A[0].shape[0] == 0:
            continue
        if j1 == j0:
            gL0 = A[0] + th0 * (A[1] - A[0]); gR0 = A[2] + th0 * (A[3] - A[2])
            gL1 = A[0] + th1 * (A[1] - A[0]); gR1 = A[2] + th1 * (A[3] - A[2])
        else:
            Bf = F[j1]
            if Bf[0].shape[0] == 0:
                continue
            gL0, gL1, gR0, gR1 = glue(A[0], A[1], A[2], A[3], Bf[0], Bf[1], Bf[2], Bf[3], th0, th1, tb)
        if gL0.shape[0] == 0:
            continue
        parts.append(images(gL0, gL1, gR0, gR1, sc, sh0, sh1))
    if not parts:
        e = np.zeros(0)
        return e, e, e, e
    L0 = np.concatenate([p[0] for p in parts]); L1 = np.concatenate([p[1] for p in parts])
    R0 = np.concatenate([p[2] for p in parts]); R1 = np.concatenate([p[3] for p in parts])
    return chain_merge(L0, L1, R0, R1, slack)


def total(Fi):
    return float(0.5 * ((Fi[2] - Fi[0]).sum() + (Fi[3] - Fi[1]).sum()))


def run(a, b, lo, hi, N, eta, iters, moves, verbose=True):
    edges, plan = setup(a, b, lo, hi, N, moves)
    F = [(np.array([0.0]), np.array([0.0]), np.array([1.0 + edges[i]]), np.array([1.0 + edges[i + 1]]))
         for i in range(N)]
    hist = []
    for it in range(iters):
        t0 = time.time()
        changed = 0
        removed = 0.0
        for i in range(N):
            Fi = F[i]
            if Fi[0].shape[0] == 0:
                continue
            U = child_union(F, plan[i])
            new = intersect(Fi[0], Fi[1], Fi[2], Fi[3], U[0], U[1], U[2], U[3], eta)
            d = total(Fi) - total(new)
            if d > 0 or new[0].shape[0] != Fi[0].shape[0]:
                changed += 1
            removed += d
            F[i] = new
        tot = np.array([total(Fi) for Fi in F])
        nc = np.array([Fi[0].shape[0] for Fi in F])
        rec = dict(it=it, removed=removed, changed=changed, min_total=float(tot.min()),
                   mean_total=float(tot.mean()), mean_ncomp=float(nc.mean()), max_ncomp=int(nc.max()),
                   secs=round(time.time() - t0, 2))
        hist.append(rec)
        if verbose:
            print(json.dumps(rec), flush=True)
        if changed == 0 or tot.max() == 0:
            break
    return edges, plan, F, hist


@njit(cache=True)
def contained(PL0, PL1, PR0, PR1, QL0, QL1, QR0, QR1):
    """Number of pieces P not contained (at both cell ends) in a single piece Q."""
    nq = QL0.shape[0]
    qlo = np.maximum(QL0, QL1)
    order = np.argsort(qlo)
    qlo_s = qlo[order]
    pm = np.empty(nq)
    run = -1e300
    for t in range(nq):
        run = max(run, min(QR0[order[t]], QR1[order[t]]))
        pm[t] = run
    nbad = 0
    for p in range(PL0.shape[0]):
        # necessary: max(QL0, QL1) <= max(PL0, PL1) and min(QR0, QR1) >= min(PR0, PR1)
        hi_idx = np.searchsorted(qlo_s, max(PL0[p], PL1[p]), side="right")
        t0 = np.searchsorted(pm, min(PR0[p], PR1[p]), side="left")
        ok = False
        for t in range(t0, hi_idx):
            q = order[t]
            if QL0[q] <= PL0[p] and QL1[q] <= PL1[p] and QR0[q] >= PR0[p] and QR1[q] >= PR1[p]:
                ok = True
                break
        if not ok:
            nbad += 1
    return nbad


def verify(F, plan, slack):
    """(V) with child images shrunk by `slack`: every piece of F_i inside one merged child piece."""
    bad = []
    for i, Fi in enumerate(F):
        if Fi[0].shape[0] == 0:
            continue
        U = child_union(F, plan[i], slack)
        if U[0].shape[0] == 0 or contained(Fi[0], Fi[1], Fi[2], Fi[3], U[0], U[1], U[2], U[3]) > 0:
            bad.append(i)
    return bad


if __name__ == "__main__":
    a = float(Fraction(sys.argv[1])); b = float(Fraction(sys.argv[2]))
    lo = float(Fraction(sys.argv[3])); hi = float(Fraction(sys.argv[4]))
    N = int(sys.argv[5]); eta = float(sys.argv[6]); iters = int(sys.argv[7]); out = sys.argv[8]
    mv = sys.argv[9] if len(sys.argv) > 9 else "1,1;2,2;2,3;3,4"
    slack = float(sys.argv[10]) if len(sys.argv) > 10 else 1e-12
    moves = [tuple(int(z) for z in p.split(",")) for p in mv.split(";")]
    edges, plan, F, hist = run(a, b, lo, hi, N, eta, iters, moves)
    nonempty = sum(1 for Fi in F if Fi[0].shape[0])
    bad = verify(F, plan, slack) if nonempty else []
    print("cells nonempty:", nonempty, "of", N, "; cells failing (V) with slack", slack, ":", len(bad))
    lens = np.array([Fi[0].shape[0] for Fi in F])
    np.savez_compressed(out, edges=edges, lens=lens, moves=np.array(moves),
                        L0=np.concatenate([Fi[0] for Fi in F]), L1=np.concatenate([Fi[1] for Fi in F]),
                        R0=np.concatenate([Fi[2] for Fi in F]), R1=np.concatenate([Fi[3] for Fi in F]))
    i1 = int(np.searchsorted(edges, 1.0, side="right") - 1)
    Fi = F[i1]
    print("cell containing rho=1:", i1, edges[i1], edges[i1 + 1], "ncomp", Fi[0].shape[0], "total", total(Fi))
    if Fi[0].shape[0]:
        w = np.minimum(Fi[2] - Fi[0], Fi[3] - Fi[1])
        for p in np.argsort(-w)[:8]:
            print("   piece at r_i: [%.12f, %.12f]  at r_i+1: [%.12f, %.12f]  min len %.3e"
                  % (Fi[0][p], Fi[2][p], Fi[1][p], Fi[3][p], w[p]))
