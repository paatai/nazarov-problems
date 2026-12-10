"""Targeted search for further sign-changing solutions of (E) (more sign changes, larger amplitude):
deflated Newton from oscillatory starts psi(t) = A exp(lam t) cos(om t + ph), deflating 0, 1 and the three known solutions.

Usage: python3 r8_search_osc.py N nstarts seed [first]
(with `first`, the random draws of starts 0..first-1 are consumed without solving, so a given start can be reproduced)
"""
import sys
import time
import numpy as np
from r8_solver import Ops, newton, diagnostics, bary_matrix, lobatto01

N, nstarts, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
first = int(sys.argv[4]) if len(sys.argv) > 4 else 0
ops = Ops(N)
rng = np.random.default_rng(seed)
known = [np.zeros(N + 1), np.ones(N + 1)]
for k in (1, 2, 3):
    p = np.load(f"r8_search_N32_seed0_sol{k}_N256.npy")
    t_src, w_src = lobatto01(len(p) - 1)
    known.append(bary_matrix(t_src, w_src, ops.t) @ p)
n_known0 = len(known)
t0 = time.time()
stats = dict(conv=0, fail=0)
for i in range(nstarts):
    A, lam = 10 ** rng.uniform(0, 1.7), rng.uniform(0, 4)
    om, ph = rng.uniform(np.pi, 7 * np.pi), rng.uniform(0, 2 * np.pi)
    p0 = A * np.exp(lam * (ops.t - 1)) * np.cos(om * ops.t + ph) + rng.normal(0, 1)
    if i < first:
        continue
    p, ok, it = newton(ops, p0, known=known, maxit=150, tol=1e-12)
    if not ok:
        stats['fail'] += 1
        continue
    stats['conv'] += 1
    if all(np.max(np.abs(p - q)) > 1e-6 * max(1, np.max(np.abs(q))) for q in known):
        known.append(p)
        np.savez(f"r8_search_osc_N{N}_seed{seed}.npz", sols=np.array(known[n_known0:]), t=ops.t)
        d = diagnostics(ops, p)
        print(f"[start {i}] NEW solution: psi(0)={d['psi0']:.12f} psi(1)-psi(0)^2={d['psi1']-d['psi0']**2:.1e} "
              f"min={d['min']:.4f} max={d['max']:.4f} roots={np.round(d['roots'], 6)} resE={d['resE']:.1e} "
              f"tail={d['tail']:.1e}", flush=True)
print(f"N={N} seed={seed}: {nstarts} oscillatory starts, {stats}, new solutions beyond the known three: "
      f"{len(known) - n_known0}, time {time.time() - t0:.1f}s")
np.savez(f"r8_search_osc_N{N}_seed{seed}.npz", sols=np.array(known[n_known0:]), t=ops.t)
