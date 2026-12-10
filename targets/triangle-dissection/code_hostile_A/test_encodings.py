"""Unit tests for the hand-written encodings in my_model.py (exhaustive over small sizes), and comparison of the
candidate isometry sets with code_A (|G'| and the set itself, converted to the same normal form)."""
import itertools
import sys
from pysat.solvers import Solver
import my_model as MM

sys.path.insert(0, "../code_A")


def sat_under(clauses, assum):
    with Solver(name="minisat22", bootstrap_with=clauses) as S:
        return S.solve(assumptions=assum)


def test_equals():
    bad = 0
    for m in range(1, 8):
        for k in range(0, m + 1):
            W = MM.CNFW()
            xs = [W.new() for _ in range(m)]
            W.equals(xs, k)
            for bits in itertools.product([0, 1], repeat=m):
                assum = [v if b else -v for v, b in zip(xs, bits)]
                if sat_under(W.cl, assum) != (sum(bits) == k):
                    bad += 1
    print("totalizer equals: exhaustive m<=7, all k:", "OK" if bad == 0 else f"{bad} FAILURES")
    return bad == 0


def test_amo():
    bad = 0
    for m in range(1, 13):
        W = MM.CNFW()
        xs = [W.new() for _ in range(m)]
        W.amo(xs)
        for bits in itertools.product([0, 1], repeat=m):
            assum = [v if b else -v for v, b in zip(xs, bits)]
            if sat_under(W.cl, assum) != (sum(bits) <= 1):
                bad += 1
    print("product AMO: exhaustive m<=12:", "OK" if bad == 0 else f"{bad} FAILURES")
    return bad == 0


def compare_G(s, mode):
    import kgrid as K
    from sat_model import Model
    I = MM.Inst(s, 1, mode)
    M = Model(s, 1, mode, verbose=False)
    # convert code_A's group elements (mi, lx, ly) acting on (x, y) (point = (x e1 + y e2)/6) to my (2L, t) on (u, v):
    # u = 2x + y, v = y  (since 12a+6b = 2*(6a)+6b with x = 6a, y = 6b)
    def conv(g):
        p0 = (0, 0); p1 = (6, 0); p2 = (0, 6)
        def to_uv(p):
            return (2 * p[0] + p[1], p[1])
        src = [to_uv(p) for p in (p0, p1, p2)]
        dst = [to_uv(K.gapply(g, p)) for p in (p0, p1, p2)]
        return MM.affine_from(MM.inv_frame(src), dst)
    theirs = set(conv(g) for g in M.G)
    mine = set(I.G)
    print(f"G' comparison s={s} mode={mode}: mine {len(mine)}, code_A {len(theirs)}, equal sets: {mine == theirs}")
    return mine == theirs


if __name__ == "__main__":
    ok = test_amo() and test_equals()
    for s, mode in ((5, "bary"), (7, "bary"), (7, "unit"), (11, "unit")):
        ok = compare_G(s, mode) and ok
    print("ALL OK" if ok else "SOME TEST FAILED")
