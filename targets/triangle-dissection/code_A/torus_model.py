"""Torus relaxation of F_bary(s, n): project to the finite group H = G / (m Lambda) acting simply transitively on the
6*2*m^2 tiles of the torus R^2 / m Lambda.  A dissection of Delta_s with grid isometries gives multisets
F_bar (n elements of H) and A_bar with  F_bar * A_bar = image of Delta_s  in Z[H].  For s = m the image of Delta_s
is a SET (Delta_m is half of a fundamental rhombus of m Lambda), and A_bar is a set; the relaxation asks for an exact
factorization  D_bar = F_bar . A_bar  in the group H (each element of D_bar uniquely as f a, and nothing outside).
usage: python3 torus_model.py m n
"""
import sys
import time
from pysat.formula import IDPool
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
import kgrid as K


def reduce_tile(t, m):
    """canonical representative of a tile mod m Lambda (scaled coords: translate so that the vertex V lies in
    [0, 6m) x [0, 6m))."""
    V = t[0]
    dx = (V[0] % (6 * m)) - V[0]
    dy = (V[1] % (6 * m)) - V[1]
    return tuple((p[0] + dx, p[1] + dy) for p in t)


def run(m, n):
    s = m
    tiles, _ = K.triangle_tiles(s)
    # torus tiles: all tiles of the rhombus [0,m) x [0,m) (up and down cells)
    torus = []
    for a in range(m):
        for b in range(m):
            torus += K.tiles_of_cell(K.up_cell(a, b))
            torus += K.tiles_of_cell(K.down_cell(a, b))
    torus = [reduce_tile(t, m) for t in torus]
    tidx = {K.tile_key(t): i for i, t in enumerate(torus)}
    assert len(tidx) == len(torus) == 12 * m * m
    D = set(tidx[K.tile_key(reduce_tile(t, m))] for t in tiles)
    assert len(D) == 6 * s * s
    Dl = sorted(D)
    # group H: (mi, lx, ly) with lx, ly in 6*{0..m-1}
    H = [(mi, 6 * lx, 6 * ly) for mi in range(12) for lx in range(m) for ly in range(m)]
    T = len(torus)
    img = []
    for h in H:
        img.append([tidx[K.tile_key(reduce_tile(K.tile_apply(h, torus[a]), m))] for a in range(T)])
    pool = IDPool()
    cl = []
    x = {a: pool.id(("x", a)) for a in Dl}
    u = [pool.id(("u", hi)) for hi in range(len(H))]
    cover = [[] for _ in range(T)]
    for hi in range(len(H)):
        for a in Dl:
            b = img[hi][a]
            if b not in D:
                cl.append([-u[hi], -x[a]])
                continue
            z = pool.id(("z", hi, a))
            cl += [[-z, u[hi]], [-z, x[a]], [z, -u[hi], -x[a]]]
            cover[b].append(z)
    for b in Dl:
        cl.append(cover[b][:])
        cl += CardEnc.atmost(lits=cover[b], bound=1, vpool=pool, encoding=EncType.seqcounter).clauses
    cl += CardEnc.equals(lits=[x[a] for a in Dl], bound=len(Dl) // n, vpool=pool, encoding=EncType.seqcounter).clauses
    cl += CardEnc.equals(lits=u, bound=n, vpool=pool, encoding=EncType.seqcounter).clauses
    cl.append([u[H.index((0, 0, 0))]])
    corner = next(i for i, t in enumerate(torus) if t[0] == (0, 0) and t[1] == (3, 0))
    cl.append([x[corner]])
    print(f"[torus] m={m} n={n} torus tiles={T} |D|={len(Dl)} |H|={len(H)} vars={pool.top} clauses={len(cl)}",
          flush=True)
    t0 = time.time()
    with Solver(name="cadical195", bootstrap_with=cl) as S:
        ok = S.solve()
        print(f"[torus] result={'SAT' if ok else 'UNSAT'} time={time.time()-t0:.1f}s", flush=True)
        if ok:
            mdl = set(l for l in S.get_model() if l > 0)
            Fs = [H[hi] for hi in range(len(H)) if u[hi] in mdl]
            print("F_bar =", Fs)
    return ok


if __name__ == "__main__":
    run(int(sys.argv[1]), int(sys.argv[2]))
