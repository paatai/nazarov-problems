# Curated by Paata Ivanisvili
"""Search of own multipliers for the second program (verify2.py) in the dimensions 77 to 123, and rigorous check of each of them by that program.
usage: python3 search2.py n rows_file out.json workers      rows_file: a certificate of the first program, only its numbers "rows" (proved again) and its first division of (0,a_n] are used.
The solver works in floating point and only proposes numbers; what counts is V.bound2 (ball arithmetic)."""
import sys, json, time, math, multiprocessing as mp
import numpy as np, scipy.sparse as sp, clarabel
import verify2 as V, model2 as M2
from consts import *
UNIT = 1e-8
def solve(S, obj):
    """max obj subject to all blocks >=0, scaled; returns the multipliers in the certificate format"""
    ix = {k: i for i, k in enumerate(S.bd)}; K = len(ix); bd = np.array([float(S.bd[k]) for k in ix]); q0 = np.zeros(K)
    for k, c in obj.items(): q0[ix[k]] -= float(c)*bd[ix[k]]
    I, J, X, b, cones, order = [], [], [], [], [], []; row = 0
    scal = [i for i, (l, B) in enumerate(S.bl) if len(B) == 1]; big = [i for i, (l, B) in enumerate(S.bl) if len(B) > 1]
    def put(form, fac):
        nonlocal row
        c0 = 0.
        for k, c in form.items():
            if k == 1: c0 += float(c)*fac
            else: I.append(row); J.append(ix[k]); X.append(-float(c)*fac*bd[ix[k]])
        b.append(c0); row += 1
    sc = {}
    for i in scal+big:
        B = S.bl[i][1]; s = []
        for r_ in range(len(B)):
            t = max([1e-300]+[abs(float(c))*(1. if k == 1 else float(S.bd[k])) for k, c in B[r_][r_].items()]); s.append(2.0**(-round(math.log2(math.sqrt(t)))))
        sc[i] = s
    for i in scal: put(S.bl[i][1][0][0], sc[i][0]**2)
    cones.append(clarabel.NonnegativeConeT(len(scal)))
    for i in big:
        B = S.bl[i][1]; R = len(B)
        for y in range(R):
            for x in range(y+1): put(B[x][y], sc[i][x]*sc[i][y]*(1. if x == y else math.sqrt(2)))
        cones.append(clarabel.PSDTriangleConeT(R))
    A = sp.csc_matrix((X, (I, J)), shape=(row, K)); st = clarabel.DefaultSettings(); st.verbose = False; st.max_threads = 1
    st.tol_gap_abs = st.tol_gap_rel = st.tol_feas = 1e-10; st.max_iter = 200
    sol = clarabel.DefaultSolver(sp.csc_matrix((K, K)), q0, A, np.array(b), cones, st).solve(); z = np.array(sol.z); out = []; p = 0
    for i in scal:
        v = int(round(max(z[p], 0)/UNIT)); p += 1
        if v: out.append([i, v])
    for i in big:
        R = len(S.bl[i][1]); Y = np.zeros((R, R))
        for y in range(R):
            for x in range(y+1): Y[x, y] = Y[y, x] = z[p]/(1. if x == y else math.sqrt(2)); p += 1
        out.append([i]+[int(round(Y[x, y]/UNIT)) for x in range(R) for y in range(x, R)])
    return -sol.obj_val, out, str(sol.status)
def one(n, Q, P, rows, fl):
    S = M2.System(M2.Num(n, Q, P, fl), False, None); V.add_rows(S, rows, range(len(rows))); val, du, stat = solve(S, S.obj); best = None
    for var in 'ABC':
        V.VAR[0] = var; u = V.bound2(S, UNIT, du, S.obj, lambda x: bool(V.score(n, S.d.Q, x) < 1)); s = V.score(n, S.d.Q, u)
        if best is None or bool(s < best[1]): best = (u, s, var)
        if bool(best[1] < 1): break
    return val, best, du, stat
def job(a):
    n, Q, P, f = a; t = time.time(); rows = json.load(open(f))['rows']; fl = V.Flow(n); st = [(Q, P, 0)]; res = []
    while st:
        Q, P, d = st.pop()
        try: val, (u, s, var), du, stat = one(n, Q, P, rows, fl); ok = bool(s < 1)
        except (AssertionError, ZeroDivisionError) as z: ok = False; val, u, s, var, du, stat = 9., arb(9), arb(9), '-', None, 'assertion %s' % (z,)
        print('  n=%d [%s,%s] solver %.5f proved p/a<=%.5f score %.5f (%s, %s) %s %.0fs' % (n, Q, P, val, float(u.upper()), float(s.upper()), var, stat, 'ok' if ok else '-', time.time()-t), flush=True)
        if ok: res.append([Q, P, [['vol', UNIT, list(range(len(rows))), du]]]); continue
        if d >= 5: return res, False
        m = str((q(Q)+q(P))/2); st += [(m, P, d+1), (Q, m, d+1)]
    return res, True
if __name__ == '__main__':
    n = int(sys.argv[1]); C = json.load(open(sys.argv[2])); L = [(n, x[0], x[1], sys.argv[2]) for x in C['intervals']]
    with mp.Pool(int(sys.argv[4])) as p: R = list(p.imap(job, L))
    assert len(R) == len(L); iv = sorted([x for r_ in R for x in r_[0]], key=lambda x: float(arb(q(x[0])))); ok = all(r_[1] for r_ in R)
    json.dump(dict(curated='Curated by Paata Ivanisvili', n=n, format='as in SYSTEM.md 14.2; block numbers of the second program', rows=C['rows'], intervals=iv, open=[]), open(sys.argv[3], 'w'), separators=(',', ':')); print('n=%d search: %s, %d intervals' % (n, 'COMPLETE' if ok else 'NOT COMPLETE', len(iv)))
