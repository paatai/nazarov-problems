"""Cross-validation on small instances: brute force (enumerate every candidate piece S containing a fixed corner unit,
then exact cover of Delta_s by the images g(S), g in G'), versus code_A's SAT model (sat_model.Model) and my encoding
(my_model.py).  All three must agree on SAT/UNSAT.  Brute force shares only the geometry of my_model.py, not its CNF."""
import itertools
import sys
import time
from pysat.solvers import Solver
import my_model as MM

sys.path.insert(0, "../code_A")
from sat_model import Model


def brute(I):
    N, k = I.N, I.size
    others = [a for a in range(N) if a != I.a1]
    full = (1 << N) - 1
    nsub = 0
    for rest in itertools.combinations(others, k - 1):
        nsub += 1
        S = (I.a1,) + rest
        pl = []
        for row in I.img:
            ims = [row[a] for a in S]
            if None in ims:
                continue
            m = 0
            for b in ims:
                m |= 1 << b
            pl.append(m)
        pl = list(set(pl))
        by_low = {}
        for m in pl:
            low = (m & -m).bit_length() - 1
            by_low.setdefault(low, []).append(m)
        # exact cover: cover the lowest uncovered unit
        cand = {b: [m for m in pl if (m >> b) & 1] for b in range(N)}

        def dfs(cov):
            if cov == full:
                return True
            free = ~cov & full
            b = (free & -free).bit_length() - 1
            for m in cand[b]:
                if m & cov == 0:
                    if dfs(cov | m):
                        return True
            return False
        if dfs(0):
            return True, nsub
    return False, nsub


def mine_sat(I):
    W, x, u = MM.encode(I)
    with Solver(name="minisat22", bootstrap_with=W.cl) as S:
        ok = S.solve()
        if ok:
            mdl = {abs(l): l > 0 for l in S.get_model()}
            MM.decode_and_check(I, x, u, mdl)
    return ok


def theirs_sat(s, n, mode):
    M = Model(s, n, mode, verbose=False)
    M.build()
    ok, sol, dt = M.solve(verbose=False)
    if ok:
        pcs, F = M.pieces(sol)
        cnt = {}
        for p in pcs:
            for t in p:
                cnt[t] = cnt.get(t, 0) + 1
        assert len(cnt) == 6 * s * s and all(v == 1 for v in cnt.values())
    return ok


if __name__ == "__main__":
    cases = [("unit", 2, n) for n in (1, 2, 4)] + [("unit", 3, n) for n in (1, 3, 9)] + \
            [("unit", 4, n) for n in (2, 4, 8, 16)] + [("unit", 5, n) for n in (5, 25)] + \
            [("unit", 6, n) for n in (9, 12, 18, 36)] + \
            [("bary", 1, n) for n in (1, 2, 3, 6)] + [("bary", 2, n) for n in (4, 6, 8, 12, 24)] + \
            [("bary", 3, n) for n in (18, 27, 54)]
    allok = True
    for mode, s, n in cases:
        t0 = time.time()
        I = MM.Inst(s, n, mode)
        b, nsub = brute(I)
        m = mine_sat(I)
        t = theirs_sat(s, n, mode)
        agree = (b == m == t)
        allok &= agree
        print(f"{mode} s={s} n={n}: brute={'SAT' if b else 'UNSAT'} ({nsub} pieces tried) mine={'SAT' if m else 'UNSAT'} "
              f"code_A={'SAT' if t else 'UNSAT'} {'agree' if agree else 'DISAGREE'} ({time.time()-t0:.1f}s)", flush=True)
    print("ALL AGREE" if allok else "DISAGREEMENT FOUND")
