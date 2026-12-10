"""Main LP: the (P_5) system with the six theta_lm as independent positive variables and all masses equal to 1
(by Lemma 5.0 with rho_l = s_l and the dilation diag(1, 1, 1/s_q), every (P_5) body gives a positive solution of it;
no Ptolemy relation is imposed).  Group S_4 (indices; thetas permuted as the edges of K_4).

Target: Q homogeneous of multidegree D = (BA, BT; r, r, r, r) in the Z^6 grading after re-inserting the masses, i.e.
  h-degree H = (BA - 4r)/2  (h = 1 on k_l, a0, d0, x_l, y_l, e_l, t_lm; 0 on k0, z3, a_l, w_l, v_l),
  e3-degree w2 <= BT, rho-weights w_{2+l} <= r (mass exponents k_l = r - w_{2+l} >= 0).
Column (residual, body monomial m of degree <= DQ (DC for D-residuals), theta monomial t of the degree fixed by H).
Usage: python3 run_F1.py H BT R DQ DC [solver] [seed] [time] [sizeonly]
R = -99 means no rho-constraint.
"""
import sys
import time
import pickle
import itertools
import sysF
import lpF

H, BT, RR, DQ, DC = (int(t) for t in sys.argv[1:6])
solver = sys.argv[6] if len(sys.argv) > 6 else 'simplex'
seed = int(sys.argv[7]) if len(sys.argv) > 7 else 0
tlim = float(sys.argv[8]) if len(sys.argv) > 8 else 600
sizeonly = len(sys.argv) > 9 and sys.argv[9] == 'sizeonly'
N = 4
P, ring = sysF.build(N, 'vars', (1, 1, 1, 1, 1))
Pv, ringv = sysF.build(N, 'vars', 'vars')
names = ring.names
nv = len(names)
Wv = [lpF.weight(nm) for nm in ringv.names]
RW = {}
for nm, p in Pv.items():
    ws = {lpF.mono_weight(m, Wv) for m in p}
    assert len(ws) == 1
    RW[nm] = ws.pop()
W = [lpF.weight(nm) for nm in names]
body_idx = [i for i, nm in enumerate(names) if not (nm[0] == 't' and len(nm) == 3)]
th_idx = [i for i, nm in enumerate(names) if nm[0] == 't' and len(nm) == 3]
th_pairs = {i: (int(names[i][1]) - 1, int(names[i][2]) - 1) for i in th_idx}
prob = lpF.Problem(P, names, N, sysF.S4)
mon = {d: lpF.monomials(nv, d, body_idx) for d in {DQ, DC}}
th_mon = {}


def theta_monos(d):
    if d not in th_mon:
        th_mon[d] = lpF.monomials_exact(nv, d, th_idx)
    return th_mon[d]


def degl(t):
    out = [0] * N
    for i in th_idx:
        if t[i]:
            l, m = th_pairs[i]
            out[l] += t[i]
            out[m] += t[i]
    return out


mult = []
for nm in prob.rnames:
    deg = DC if nm.startswith('D') else DQ
    lst = []
    for m in mon[deg]:
        wb = [a + b for a, b in zip(lpF.mono_weight(m, W), RW[nm])]
        if wb[1] > BT:
            continue
        hm = wb[0] - sum(wb[2:])
        assert hm % 2 == 0
        d = H - hm // 2
        if d < 0:
            continue
        for t in theta_monos(d):
            if RR != -99:
                dl = degl(t)
                if any(RR - wb[2 + l] + dl[l] < 0 for l in range(N)):
                    continue
            lst.append(tuple(a + b for a, b in zip(m, t)))
    mult.append(lst)
print(f'raw multiplier monomials: {sum(len(x) for x in mult)}', flush=True)
shape = prob.build(mult)
tag = f'F1_H{H}_BT{BT}_R{RR}_{DQ}{DC}'
print(f'[{tag}] columns {shape[1]}, rows {shape[0]}, nnz {prob.M.nnz}, build {prob.build_time:.1f}s', flush=True)
if sizeonly:
    sys.exit(0)
pickle.dump(dict(names=names, rnames=prob.rnames, cols=prob.cols, rows=prob.rows), open(f'/tmp/F_{tag}_lp.pkl', 'wb'))
st = prob.solve(solver=solver, seed=seed, time_limit=tlim, threads=1)
print(f'[{tag}] LP: {st}, {prob.solve_time:.1f}s, primal infeasibility {prob.pinf:.1e}', flush=True)
if 'ptimal' in st:
    res = prob.exact_vertex()
    if res:
        lam, Q = res
        neg = sum(1 for q in Q if q < 0)
        print(f'[{tag}] exact: zero {sum(1 for q in Q if q == 0)}, positive {sum(1 for q in Q if q > 0)}, negative {neg}',
              flush=True)
        pickle.dump(dict(names=names, rnames=prob.rnames, cols=prob.cols, lam=lam), open(f'/tmp/F_{tag}.pkl', 'wb'))
        if neg == 0:
            print(f'[{tag}] EXACT CERTIFICATE -> /tmp/F_{tag}.pkl')
