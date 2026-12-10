"""SAT model: dissect Delta_s into n congruent pieces made of grid units, isometries in G (p6m).

The piece P_1 = S (a set of units of Delta_s) and the set F of isometries are both variables:
  x_a  (unit a in S),  u_g (g(S) is one of the pieces),  z_{g,a} <-> u_g & x_a.
Constraints: u_g & x_a -> g(a) in Delta_s;  every unit b of Delta_s is covered exactly once by the z's;
|S| = N/n;  sum u_g = n;  u_id = 1 (P_1 = S, WLOG);  x_{a0} = 1 for a fixed corner unit a0 (WLOG: P_1 is the piece
containing a0).
Units: 'bary' = barycentric 30-60-90 tiles (6 per unit cell); 'unit' = whole unit cells.
"""
import sys
import time
import json
from pysat.formula import IDPool, CNF
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver

import kgrid as K


class Model:
    def __init__(self, s, n, mode="bary", allowed=None, corner=True, verbose=True):
        self.s, self.n, self.mode = s, n, mode
        tiles, cell_of = K.triangle_tiles(s)
        self.tiles = tiles
        cells = K.cells_of_triangle(s)
        self.cells = cells
        tkey = {K.tile_key(t): i for i, t in enumerate(tiles)}
        frames = [K.tile_frame(t) for t in tiles]
        finv = [K.ginv(f) for f in frames]
        # all group elements carrying some tile of Delta into Delta
        G = {}
        for i in range(len(tiles)):
            for j in range(len(tiles)):
                g = K.gmul(frames[j], finv[i])
                G.setdefault(g, None)
        G = list(G.keys())
        if allowed is not None:
            G = [g for g in G if allowed(g)]
            if K.IDENT not in G:
                G.append(K.IDENT)
        self.G = G
        if mode == "bary":
            units = list(range(len(tiles)))
            self.unit_tiles = [[i] for i in units]

            def img(g, a):
                return tkey.get(K.tile_key(K.tile_apply(g, tiles[a])))
        elif mode == "unit":
            ckey = {}
            for ci, c in enumerate(cells):
                ckey[frozenset(c[3])] = ci
            units = list(range(len(cells)))
            self.unit_tiles = [[] for _ in units]
            for ti, ci in enumerate(cell_of):
                self.unit_tiles[ci].append(ti)

            def img(g, a):
                return ckey.get(frozenset(K.gapply(g, p) for p in cells[a][3]))
        else:
            raise ValueError(mode)
        self.units = units
        N = len(units)
        self.N = N
        if N % n:
            raise ValueError("n does not divide the number of units")
        self.size = N // n
        t0 = time.time()
        self.img = {}
        for gi, g in enumerate(G):
            self.img[gi] = [img(g, a) for a in units]
        if verbose:
            print(f"[model] s={s} n={n} mode={mode} units={N} piece size={self.size} |G'|={len(G)} "
                  f"({time.time()-t0:.1f}s)", flush=True)
        self.corner = corner

    def build(self, extra_clauses=None, card_enc=EncType.seqcounter):
        pool = IDPool()
        cnf = CNF()
        N, G = self.N, self.G
        x = [pool.id(("x", a)) for a in range(N)]
        u = [pool.id(("u", gi)) for gi in range(len(G))]
        cover = [[] for _ in range(N)]
        for gi in range(len(G)):
            im = self.img[gi]
            for a in range(N):
                b = im[a]
                if b is None:
                    cnf.append([-u[gi], -x[a]])
                else:
                    if G[gi] == K.IDENT:
                        z = x[a]
                    else:
                        z = pool.id(("z", gi, a))
                        cnf.append([-z, u[gi]])
                        cnf.append([-z, x[a]])
                        cnf.append([z, -u[gi], -x[a]])
                    cover[b].append(z)
        for b in range(N):
            lits = cover[b]
            cnf.append(lits[:])
            enc = CardEnc.atmost(lits=lits, bound=1, vpool=pool, encoding=EncType.seqcounter)
            cnf.extend(enc.clauses)
        enc = CardEnc.equals(lits=x, bound=self.size, vpool=pool, encoding=card_enc)
        cnf.extend(enc.clauses)
        enc = CardEnc.equals(lits=u, bound=self.n, vpool=pool, encoding=card_enc)
        cnf.extend(enc.clauses)
        gid = G.index(K.IDENT)
        cnf.append([u[gid]])
        if self.corner:
            # a tile at the vertex 0 of Delta (WLOG in P_1); in 'unit' mode the corner cell
            a0 = self.corner_unit()
            cnf.append([x[a0]])
        if extra_clauses:
            for cl in extra_clauses(self, x, u, pool):
                cnf.append(cl)
        self.pool, self.cnf, self.x, self.u = pool, cnf, x, u
        return cnf

    def corner_unit(self):
        if self.mode == "bary":
            for i, t in enumerate(self.tiles):
                if t[0] == (0, 0) and t[1] == (3, 0):
                    return i
        else:
            for ci, c in enumerate(self.cells):
                if c[0] == "U" and c[1] == 0 and c[2] == 0:
                    return ci
        raise RuntimeError

    def solve(self, solver="cadical195", time_limit=None, verbose=True):
        t0 = time.time()
        with Solver(name=solver, bootstrap_with=self.cnf.clauses) as S:
            if verbose:
                print(f"[solve] vars={self.pool.top} clauses={len(self.cnf.clauses)} solver={solver}", flush=True)
            if time_limit is None:
                ok = S.solve()
            else:
                import threading
                timer = threading.Timer(time_limit, lambda: S.interrupt())
                timer.start()
                ok = S.solve_limited(expect_interrupt=True)
                timer.cancel()
            dt = time.time() - t0
            if verbose:
                print(f"[solve] result={ok} time={dt:.1f}s", flush=True)
            if ok:
                model = set(l for l in S.get_model() if l > 0)
                Sset = [a for a in range(self.N) if self.x[a] in model]
                Fset = [self.G[gi] for gi in range(len(self.G)) if self.u[gi] in model]
                return ok, (Sset, Fset), dt
            return ok, None, dt

    def pieces(self, sol):
        """list of pieces, each a list of tile indices of Delta_s, plus the isometries."""
        Sset, Fset = sol
        tkey = {K.tile_key(t): i for i, t in enumerate(self.tiles)}
        base_tiles = [ti for a in Sset for ti in self.unit_tiles[a]]
        out = []
        for g in Fset:
            out.append([tkey[K.tile_key(K.tile_apply(g, self.tiles[ti]))] for ti in base_tiles])
        return out, Fset


def solution_record(model, sol):
    pcs, Fset = model.pieces(sol)
    return {
        "s": model.s, "n": model.n, "mode": model.mode,
        "base_piece_tiles": [list(map(list, model.tiles[t])) for t in pcs[0]],
        "isometries": [list(g) for g in Fset],
        "pieces": [[list(map(list, model.tiles[t])) for t in p] for p in pcs],
        "coords": "lattice coords scaled by 6: point (x,y) = (x*e1 + y*e2)/6, e1=(1,0), e2=(1/2,sqrt3/2)",
        "isometry_format": "(m, lx, ly): p -> D6[m] p + (lx, ly); D6[m] = R^(m%6) F^(m//6), R=[[0,-1],[1,1]], F=[[1,1],[0,-1]]",
    }


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "dimacs":
    # python3 sat_model.py dimacs s n mode out.cnf
    s, n, mode, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5]
    M = Model(s, n, mode)
    M.build()
    M.cnf.to_file(out)
    print("wrote", out, M.pool.top, len(M.cnf.clauses))
    sys.exit(0)

if __name__ == "__main__":
    s, n, mode = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    tl = float(sys.argv[4]) if len(sys.argv) > 4 else None
    solver = sys.argv[5] if len(sys.argv) > 5 else "cadical195"
    M = Model(s, n, mode)
    M.build()
    ok, sol, dt = M.solve(solver=solver, time_limit=tl)
    if ok:
        rec = solution_record(M, sol)
        fn = f"sol_s{s}_n{n}_{mode}.json"
        with open(fn, "w") as f:
            json.dump(rec, f)
        print("saved", fn)
