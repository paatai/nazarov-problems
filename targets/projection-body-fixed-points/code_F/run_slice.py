"""Slice LP: Klein form with fixed integers (A, B, C) (not necessarily satisfying Ptolemy B^2 = A^2 + C^2), all masses 1.
Columns as in constructor E's slice mode: body monomial m of degree <= DQ (DC for D0, D_l) with bideg(m) + bideg(P_r) <= (BA, BT).
Usage: python3 run_slice.py A B C BA BT DQ DC [solver] [seed] [time]
"""
import sys
import time
import pickle
import sysF
import lpF

A, B, C, BA, BT, DQ, DC = (int(t) for t in sys.argv[1:8])
solver = sys.argv[8] if len(sys.argv) > 8 else 'simplex'
seed = int(sys.argv[9]) if len(sys.argv) > 9 else 0
tlim = float(sys.argv[10]) if len(sys.argv) > 10 else 600
N = 4
Th = [[0, A, B, C], [A, 0, C, B], [B, C, 0, A], [C, B, A, 0]]
P, ring = sysF.build(N, Th, (1, 1, 1, 1, 1))
Pv, ringv = sysF.build(N, Th, 'vars')
names = ring.names
# group: index permutations preserving Theta
G = [pi for pi in sysF.S4 if all(Th[pi[l]][pi[m]] == Th[l][m] for l in range(N) for m in range(N) if l != m)]
W = [lpF.weight(nm) for nm in ringv.names]
rb = {}
for nm, p in Pv.items():
    ws = {lpF.mono_weight(m, W)[:2] for m in p}
    assert len(ws) == 1, (nm, ws)
    rb[nm] = ws.pop()
prob = lpF.Problem(P, names, N, G)
Wb = [lpF.weight(nm) for nm in names]
nb = len(names)
mon = {d: lpF.monomials(nb, d, range(nb)) for d in {DQ, DC}}
mult = []
for nm in prob.rnames:
    deg = DC if nm.startswith('D') else DQ
    lst = []
    for m in mon[deg]:
        w = lpF.mono_weight(m, Wb)
        if w[0] + rb[nm][0] <= BA and w[1] + rb[nm][1] <= BT:
            lst.append(m)
    mult.append(lst)
shape = prob.build(mult)
tag = f'slice_{A}_{B}_{C}_{BA}{BT}_{DQ}{DC}'
print(f'[{tag}] group order {len(G)}; columns {shape[1]}, rows {shape[0]}, build {prob.build_time:.1f}s', flush=True)
st = prob.solve(solver=solver, seed=seed, time_limit=tlim)
print(f'[{tag}] LP: {st}, {prob.solve_time:.1f}s, primal infeasibility {prob.pinf:.1e}', flush=True)
if 'ptimal' in st:
    res = prob.exact_vertex()
    if res:
        lam, Q = res
        neg = sum(1 for q in Q if q < 0)
        print(f'[{tag}] exact: zero {sum(1 for q in Q if q == 0)}, positive {sum(1 for q in Q if q > 0)}, negative {neg}',
              flush=True)
        if neg == 0:
            print(f'[{tag}] EXACT CERTIFICATE')
            pickle.dump(dict(names=names, rnames=prob.rnames, cols=prob.cols, lam=lam, theta=Th),
                        open(f'/tmp/F_{tag}.pkl', 'wb'))
