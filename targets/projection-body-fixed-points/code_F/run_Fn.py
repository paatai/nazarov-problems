"""(P_n) certificate search with free thetas, masses 1, S_N symmetry (canonical forms, lpFn.py), any N = n - 1.
Usage: python3 run_Fn.py N H BT DQ DC [solver] [seed] [time]
Writes cert_P{n}_free.json (masses 1) in the current directory if an exact certificate is found.
"""
import sys
import json
import time
import lpFn

N, H, BT, DQ, DC = (int(t) for t in sys.argv[1:6])
solver = sys.argv[6] if len(sys.argv) > 6 else 'simplex'
seed = int(sys.argv[7]) if len(sys.argv) > 7 else 0
tlim = float(sys.argv[8]) if len(sys.argv) > 8 else 600
tag = f'n{N+1}_H{H}_BT{BT}_{DQ}{DC}'
pb = lpFn.NProblem(N, H, BT, DQ, DC)
print(f'[{tag}] column orbits {len(pb.colrep)} (generation {pb.gen_time:.1f}s)', flush=True)
shape = pb.build()
print(f'[{tag}] rows {shape[0]}, columns {shape[1]}, nnz {pb.M.nnz}, build {pb.build_time:.1f}s', flush=True)
st = pb.solve(solver=solver, seed=seed, time_limit=tlim)
print(f'[{tag}] LP: {st}, {pb.solve_time:.1f}s, primal infeasibility {pb.pinf:.1e}', flush=True)
if 'ptimal' in st:
    res = pb.exact_vertex()
    if res:
        lam, Q = res
        neg = sum(1 for q in Q if q < 0)
        print(f'[{tag}] exact: zero {sum(1 for q in Q if q == 0)}, positive {sum(1 for q in Q if q > 0)}, negative {neg}',
              flush=True)
        if neg == 0:
            t0 = time.time()
            desc = (f'(P_n) certificate, n = {N+1} ({N} lines on E_3), theta_lm independent variables, masses equal to 1; '
                    f'S_{N}-orbit form')
            out = lpFn.orbit_certificate(pb, lam, desc)
            fn = f'cert_P{N+1}_orbit.json'
            json.dump(out, open(fn, 'w'), separators=(',', ':'))
            mx = max(abs(e[2]) for e in out['orbit_multipliers'])
            print(f'[{tag}] EXACT CERTIFICATE -> {fn}: {len(out["orbit_multipliers"])} orbit multipliers, '
                  f'max |coef| {mx} ({time.time()-t0:.1f}s)')
