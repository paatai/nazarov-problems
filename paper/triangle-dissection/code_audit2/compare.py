"""Paper audit 2: compare the paper's main encoding (code/code_A/sat_model.py, imported read-only) with the
independent enumerator indep_enum.py.

count  s n mode [cap]  : number of models of the paper's CNF projected onto (x, u) (blocking clauses), versus the
                         number of (S, F) pairs found by indep_enum (anchor at vertex 0 and, separately, at the top vertex).
status s n mode [tl]   : SAT/UNSAT of the paper's CNF (CaDiCaL via python-sat) versus existence by indep_enum.
"""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "code", "code_A"))
sys.dont_write_bytecode = True
import sat_model as SM          # noqa: E402
from pysat.solvers import Solver  # noqa: E402
import indep_enum as IE         # noqa: E402


def paper_count(s, n, mode, cap):
    M = SM.Model(s, n, mode, verbose=False)
    M.build()
    proj = M.x + M.u
    cnt = 0
    with Solver(name="cadical195", bootstrap_with=M.cnf.clauses) as S:
        while cnt < cap and S.solve():
            m = S.get_model()
            val = {abs(l): l > 0 for l in m}
            cnt += 1
            S.add_clause([-v if val.get(v, False) else v for v in proj])
    return cnt, M


def paper_status(s, n, mode, tl):
    M = SM.Model(s, n, mode, verbose=False)
    M.build()
    ok, sol, dt = M.solve(time_limit=tl, verbose=False)
    return ok, dt, M


if __name__ == "__main__":
    cmd, s, n, mode = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    if cmd == "count":
        cap = int(sys.argv[5]) if len(sys.argv) > 5 else 100000
        t0 = time.time()
        pc, M = paper_count(s, n, mode, cap)
        t1 = time.time()
        res = []
        for anchor in ("corner0", "top"):
            I = IE.Instance(s, n, mode, anchor)
            c, parts, complete, dt = I.enumerate(time_limit=600)
            res.append((anchor, c, len(parts), complete))
        same = all(c == pc for _, c, _, comp in res) and pc < cap
        print("count %s(s=%d,n=%d): paper CNF |G'|=%d projected models=%d%s (%.1fs); indep %s -> %s"
              % (mode, s, n, len(M.G), pc, "+" if pc >= cap else "", t1 - t0,
                 "; ".join("%s: pairs=%d dissections=%d complete=%s" % r for r in res),
                 "AGREE" if same else "DISAGREE"))
    else:
        tl = float(sys.argv[5]) if len(sys.argv) > 5 else 300
        ok, dt, M = paper_status(s, n, mode, tl)
        I = IE.Instance(s, n, mode, "corner0")
        c, parts, complete, dt2 = I.enumerate(limit=1, time_limit=tl)
        ind = "SAT" if c > 0 else ("UNSAT" if complete else "UNKNOWN")
        pap = {True: "SAT", False: "UNSAT", None: "UNKNOWN"}[ok]
        print("status %s(s=%d,n=%d): paper CNF %s (%.1fs); indep %s (%.1fs) -> %s"
              % (mode, s, n, pap, dt, ind, dt2, "AGREE" if pap == ind else ("DISAGREE" if "UNKNOWN" not in (pap, ind) else "INCONCLUSIVE")))
