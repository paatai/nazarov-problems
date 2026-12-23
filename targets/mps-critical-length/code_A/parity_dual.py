# Curated by Paata Ivanisvili
"""Exact dual constant nu(Lambda, u) on the dyadic jump-1/2 chains for block-phase targets.

Lambda_m = union_{i=1..m} (theta_i + {2^i, ..., 2^{i+1}-2}), theta_i = 0 (i odd), 1/2 (i even)  (constructor_D.md, Section 5).
Targets u_lambda = phi_i e(lambda/2) on block i:
  'parity' : phi_i = 1 (i odd), 1j (i even)
  'parity2': phi_i = 1 (i even), 1j (i odd)
  'flip4'  : phi_i = +-1 pattern ++-- (forces endpoint germs to move every two scales)
Uses the Lawson solver of targets/mps-inequality/code_D/exact_dual_lawson.py (read only).
Usage: OPENBLAS_NUM_THREADS=1 nice -n 10 python3 parity_dual.py m kind [iters]
"""
import sys, time
import numpy as np
sys.path.insert(0, '/agent/repos/nazarov-problems/targets/mps-inequality/code_D')
from exact_dual_lawson import build, lawson


def phases(blk, kind):
    if kind == 'parity':
        return np.where(blk % 2 == 1, 1.0 + 0j, 1j)
    if kind == 'parity2':
        return np.where(blk % 2 == 0, 1.0 + 0j, 1j)
    if kind == 'flip4':
        return np.where((blk // 2) % 2 == 0, 1.0 + 0j, -1.0 + 0j)
    raise ValueError(kind)


if __name__ == '__main__':
    m = int(sys.argv[1]); kind = sys.argv[2]
    iters = int(sys.argv[3]) if len(sys.argv) > 3 else 300
    t0 = time.time()
    S = build(m, 'half', 'alt')
    lam = S['lam']
    blk = np.concatenate([np.full(2 ** i - 1, i) for i in range(1, m + 1)])
    assert len(blk) == len(lam)
    u = np.exp(1j * np.pi * lam) * phases(blk, kind)
    S['A'] = S['A'] / (S['R'] * np.conj(S['u']))[:, None] * (S['R'] * np.conj(u))[:, None]
    S['u'] = u
    low, up, it, _, _ = lawson(S, iters)
    print(f"m={m} N={len(lam)} kind={kind}: nu in [{low:.4f}, {up:.4f}]  iters={it+1} time={time.time()-t0:.0f}s",
          flush=True)
