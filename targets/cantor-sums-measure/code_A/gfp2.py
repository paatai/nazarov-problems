"""Uniform-cell greatest-fixed-point search for a self-covering family.

Family: for each rho-cell Q_i = [r_i, r_{i+1}] (log-uniform grid on [lo, hi]) a finite
union of closed intervals F_i, meant to satisfy F_i subset S(rho) for every rho in Q_i,
where S(rho) = C_a + rho*C_b.

Covering condition (V) checked for every cell i: with moves (n, m), kappa = b^m / a^n,
rho' = kappa*rho ranging over kappa*Q_i (which must lie inside [lo, hi]), let
G = intersection of the F_j over the cells j meeting kappa*Q_i.  For every word pair
(u, v) of lengths (n, m) and every component [p, q] of G the child image
    [a^n p + t_u + r_{i+1} s_v,  a^n q + t_u + r_i s_v]
is contained in a^n F_{j(rho')} + t_u + rho s_v for every rho in Q_i (s_v >= 0).
(V) asks that F_i be covered by the union of these child images.

The GFP iteration F_i <- prune(F_i  cap  union of child images) starts from
[delta0, 1 + r_i - delta0] (delta0 = 0 gives the hulls, which cannot be self-covering in the
mysterious region for non-resonant pairs) and decreases.  Child images are shrunk by `margin`
during the search.  A nonempty limit satisfying (V) is a candidate certificate for the
recurrent-family criterion (constructor_A.md, Sec. 2).  This script only searches, in floating
point; make_cert.py exports a family and verify_cert.py re-checks it in exact rationals.

usage: python gfp2.py a b lo hi N eta iters out.npz [moves] [margin] [delta0]
   moves like "1,1;2,2;2,3;3,4"
"""
import sys
import time
import json
from fractions import Fraction
import numpy as np


def merge(st, en):
    if len(st) == 0:
        return st, en
    o = np.argsort(st, kind="mergesort")
    st, en = st[o], en[o]
    run = np.maximum.accumulate(en)
    brk = st[1:] > run[:-1]
    return np.concatenate([[st[0]], st[1:][brk]]), np.concatenate([run[:-1][brk], [run[-1]]])


def intersect(s1, e1, s2, e2):
    """Intersection of two unions of disjoint sorted closed intervals."""
    if len(s1) == 0 or len(s2) == 0:
        return np.zeros(0), np.zeros(0)
    pts = np.concatenate([s1, e1, s2, e2])
    d = np.concatenate([np.ones(len(s1)), -np.ones(len(e1)), np.ones(len(s2)), -np.ones(len(e2))])
    o = np.lexsort((-d, pts))
    pts, d = pts[o], d[o]
    c = np.cumsum(d)
    idx = np.nonzero(c == 2)[0]
    st = pts[idx]
    en = pts[idx + 1]
    keep = en >= st
    return st[keep], en[keep]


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
            cl, ch = kap * rl, kap * rh
            if cl < lo or ch > hi:
                continue
            j0 = int(np.searchsorted(edges, cl, side="right") - 1)
            j1 = int(np.searchsorted(edges, ch, side="left") - 1)
            j0 = max(j0, 0)
            j1 = min(max(j1, j0), N - 1)
            tu = words(a, n)
            sv = words(b, m)
            Lsh = (tu[:, None] + rh * sv[None, :]).ravel()
            Rsh = (tu[:, None] + rl * sv[None, :]).ravel()
            items.append((n, m, j0, j1, a ** n, Lsh, Rsh))
        plan.append(items)
    return edges, plan


def children(F, items, lo_x, hi_x):
    S, E = [], []
    for (n, m, j0, j1, sc, Lsh, Rsh) in items:
        gs, ge = F[j0]
        for j in range(j0 + 1, j1 + 1):
            gs, ge = intersect(gs, ge, F[j][0], F[j][1])
        if len(gs) == 0:
            continue
        cs = (sc * gs)[:, None] + Lsh[None, :]
        ce = (sc * ge)[:, None] + Rsh[None, :]
        cs = cs.ravel()
        ce = ce.ravel()
        k = (ce > cs) & (ce >= lo_x) & (cs <= hi_x)
        S.append(cs[k])
        E.append(ce[k])
    if not S:
        return np.zeros(0), np.zeros(0)
    return merge(np.concatenate(S), np.concatenate(E))


def prune(st, en, eta):
    k = (en - st) >= eta
    return st[k], en[k]


def run(a, b, lo, hi, N, eta, iters, moves, margin=0.0, verbose=True, F=None, delta0=0.0):
    edges, plan = setup(a, b, lo, hi, N, moves)
    if F is None:
        F = [(np.array([delta0]), np.array([1.0 + edges[i] - delta0])) for i in range(N)]
    hist = []
    for it in range(iters):
        t0 = time.time()
        removed = 0.0
        changed = 0
        for i in range(N):
            s0, e0 = F[i]
            if len(s0) == 0:
                continue
            cs, ce = children(F, plan[i], s0[0], e0[-1])
            if margin > 0 and len(cs):
                cs, ce = cs + margin, ce - margin
                k = ce > cs
                cs, ce = cs[k], ce[k]
            s1, e1 = intersect(s0, e0, cs, ce)
            s1, e1 = prune(s1, e1, eta)
            rem = float((e0 - s0).sum() - (e1 - s1).sum())
            if len(s1) != len(s0) or not (np.array_equal(s1, s0) and np.array_equal(e1, e0)):
                changed += 1
            removed += rem
            F[i] = (s1, e1)
        tot = np.array([(e - s).sum() for s, e in F])
        mx = np.array([(e - s).max() if len(s) else 0.0 for s, e in F])
        nc = np.array([len(s) for s, e in F])
        rec = dict(it=it, removed=removed, changed=changed, min_total=float(tot.min()),
                   mean_total=float(tot.mean()), min_maxcomp=float(mx.min()),
                   mean_ncomp=float(nc.mean()), secs=time.time() - t0)
        hist.append(rec)
        if verbose:
            print(json.dumps(rec), flush=True)
        if changed == 0 or tot.max() == 0:
            break
    return edges, F, hist


def check(a, b, lo, hi, N, moves, F, slack):
    """Return number of cells i where F_i is not inside (union of child images) shrunk by slack."""
    edges, plan = setup(a, b, lo, hi, N, moves)
    bad = 0
    worst = np.inf
    for i in range(N):
        s0, e0 = F[i]
        if len(s0) == 0:
            continue
        cs, ce = children(F, plan[i], s0[0] - 1, e0[-1] + 1)
        cs, ce = cs + slack, ce - slack
        k = ce > cs
        cs, ce = cs[k], ce[k]
        # each component of F_i must lie in a single component of the (merged) child union
        idx = np.searchsorted(cs, s0, side="right") - 1
        ok = (idx >= 0)
        ok[ok] &= ce[idx[ok]] >= e0[ok]
        if not ok.all():
            bad += 1
    return bad


if __name__ == "__main__":
    a = float(Fraction(sys.argv[1]))
    b = float(Fraction(sys.argv[2]))
    lo = float(Fraction(sys.argv[3]))
    hi = float(Fraction(sys.argv[4]))
    N = int(sys.argv[5])
    eta = float(sys.argv[6])
    iters = int(sys.argv[7])
    out = sys.argv[8]
    mv = sys.argv[9] if len(sys.argv) > 9 else "1,1;2,2;2,3;3,4"
    moves = [tuple(int(z) for z in p.split(",")) for p in mv.split(";")]
    margin = float(sys.argv[10]) if len(sys.argv) > 10 else 0.0
    delta0 = float(sys.argv[11]) if len(sys.argv) > 11 else 0.0
    edges, F, hist = run(a, b, lo, hi, N, eta, iters, moves, margin=margin, delta0=delta0)
    bad = check(a, b, lo, hi, N, moves, F, 0.0)
    nonempty = sum(1 for s, e in F if len(s))
    print("cells nonempty:", nonempty, "of", N, " cells failing (V) with slack 0:", bad)
    lens = np.array([len(s) for s, e in F])
    np.savez_compressed(out, edges=edges, lens=lens,
                        st=np.concatenate([s for s, e in F]) if lens.sum() else np.zeros(0),
                        en=np.concatenate([e for s, e in F]) if lens.sum() else np.zeros(0))
    i1 = int(np.searchsorted(edges, 1.0, side="right") - 1)
    s, e = F[i1]
    print("cell containing rho=1:", i1, edges[i1], edges[i1 + 1], "ncomp", len(s), "total", (e - s).sum())
    if len(s):
        o = np.argsort(s - e)[:10]
        for k in sorted(o):
            print("   [%.12f, %.12f] len %.3e" % (s[k], e[k], e[k] - s[k]))
