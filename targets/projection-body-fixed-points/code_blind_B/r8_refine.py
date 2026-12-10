"""Refinement study: interpolate each solution found by r8_search to larger N and re-solve with undamped-then-damped
Newton (no deflation). Reports psi(0), psi(1)-psi(0)^2, sign changes, fine-grid residuals of (E) and (E'), the Chebyshev
tail, and the jet identities of R6(b).

Usage: python3 r8_refine.py file.npz [N1 N2 ...]
"""
import sys
import numpy as np
from numpy.polynomial import chebyshev as C
from r8_solver import Ops, newton, diagnostics, bary_matrix, lobatto01

fn = sys.argv[1]
Ns = [int(a) for a in sys.argv[2:]] or [48, 64, 96, 128, 192, 256]
dat = np.load(fn)
sols, t_old = dat['sols'], dat['t']
N_old = len(t_old) - 1
_, w_old = lobatto01(N_old)
print(f"file {fn}: {len(sols)} solutions at N={N_old}")
for i, p_old in enumerate(sols):
    print(f"\n=== solution #{i+1} ===")
    prev = None
    for N in Ns:
        ops = Ops(N)
        p0 = bary_matrix(t_old, w_old, ops.t) @ p_old if prev is None else bary_matrix(prev[1].t, prev[1].w, ops.t) @ prev[0]
        p, ok, it = newton(ops, p0, known=(), maxit=100, tol=1e-14)
        d = diagnostics(ops, p)
        c = d['cheb']
        f = d['f']
        # jets at 0 and 1 (R6(b)) from the Chebyshev series in xi = 2t-1
        c1 = C.chebder(c) * 2
        c2 = C.chebder(c, 2) * 4
        p0v, p1v = C.chebval(-1, c), C.chebval(1, c)
        d0, d1 = C.chebval(-1, c1), C.chebval(1, c1)
        e0, e1 = C.chebval(-1, c2), C.chebval(1, c2)
        jet1 = d1 + p0v * d0
        jet2 = e1 - (0.75 * p0v * e0 + 0.375 * d0 ** 2)
        smin = np.linalg.svd(ops.J(p), compute_uv=False)[-1]
        print(f"N={N:4d} conv={ok} it={it:3d} psi(0)={d['psi0']:.13f} psi(1)-psi(0)^2={d['psi1']-d['psi0']**2:.1e} "
              f"roots={np.array2string(np.array(d['roots']), precision=10)} min={d['min']:.10f} "
              f"resE={d['resE']:.1e} resE'={d['resEp']:.1e} tail={d['tail']:.1e} "
              f"jet1={jet1:.1e} jet2={jet2:.1e} sigma_min(J)={smin:.2e}", flush=True)
        prev = (p, ops)
    np.save(fn.replace('.npz', f'_sol{i+1}_N{Ns[-1]}.npy'), prev[0])
