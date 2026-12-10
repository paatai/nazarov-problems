"""Deflated-Newton search for solutions of (E) (no sign condition) from random starts.

Usage: python3 r8_search.py N nstarts seed
Known solutions psi = 0 and psi = 1 are deflated from the start; every new solution found is added to the deflation list.
Writes r8_search_N{N}_seed{seed}.npz and prints a summary of all distinct solutions.
"""
import sys
import time
import numpy as np
from numpy.polynomial import chebyshev as C
from r8_solver import Ops, newton, diagnostics

N = int(sys.argv[1]) if len(sys.argv) > 1 else 40
nstarts = int(sys.argv[2]) if len(sys.argv) > 2 else 500
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
rng = np.random.default_rng(seed)
ops = Ops(N)
known = [np.zeros(N + 1), np.ones(N + 1)]
found = []
t0 = time.time()
xi = 2 * ops.t - 1


def random_start():
    kind = rng.integers(0, 4)
    K = int(rng.integers(2, 12))
    A = float(rng.choice([0.5, 1.0, 3.0, 10.0, 30.0]))
    c = rng.normal(size=K + 1) * A / (1 + np.arange(K + 1)) ** 1.5
    if kind == 0:  # arbitrary signed polynomial
        return C.chebval(xi, c), kind
    if kind == 1:  # positive start
        return np.exp(C.chebval(xi, c / max(1.0, A / 2))), kind
    if kind == 2:  # perturbation of 1
        return 1 + C.chebval(xi, c / A), kind
    # large positive at t=1, signed in the middle
    return C.chebval(xi, c) + A * ops.t ** int(rng.integers(1, 6)), kind


stats = dict(conv=0, fail=0, conv_known=0)
for k in range(nstarts):
    p0, kind = random_start()
    defl = known + [f[0] for f in found]
    p, ok, it = newton(ops, p0, known=defl, maxit=150)
    if not ok:
        stats['fail'] += 1
        continue
    stats['conv'] += 1
    dmin = min(np.max(np.abs(p - q)) for q in defl)
    if dmin < 1e-6 * max(1, np.max(np.abs(p))):
        stats['conv_known'] += 1
        continue
    d = diagnostics(ops, p)
    found.append((p, d, kind, k))
    print(f"[start {k}, kind {kind}, it {it}] NEW solution #{len(found)}: psi(0)={d['psi0']:.12f} psi(1)={d['psi1']:.10f} "
          f"psi(1)-psi(0)^2={d['psi1']-d['psi0']**2:.2e} min={d['min']:.4f} max={d['max']:.4f} roots={np.round(d['roots'], 6)} "
          f"resE={d['resE']:.1e} resE'={d['resEp']:.1e} cheb tail={d['tail']:.1e}", flush=True)

print(f"\nN={N} seed={seed}: {nstarts} starts, {stats}, distinct nonconstant solutions: {len(found)}, time {time.time()-t0:.1f}s")
for i, (p, d, kind, k) in enumerate(found):
    pos = d['min'] > 0
    print(f"#{i+1}: psi(0)={d['psi0']:.12f}, psi(1)={d['psi1']:.8f}, min={d['min']:.6f}, positive={pos}, "
          f"roots={np.round(d['roots'], 6)}, resE={d['resE']:.1e}, tail={d['tail']:.1e}")
np.savez(f"r8_search_N{N}_seed{seed}.npz", sols=np.array([f[0] for f in found]) if found else np.zeros((0, N + 1)),
         t=ops.t)
