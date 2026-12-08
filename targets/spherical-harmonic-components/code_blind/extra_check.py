"""(d) LP-extremal perturbations (h < 0 at all crossings and both poles): model and fine-grid counts.
(e) non-generic perturbations with h(N) = h(S) = 0 (pole structure governed by higher jets): fine-grid counts."""
import sys
import numpy as np
from math import pi
from scipy.optimize import linprog

sys.path.insert(0, '.')
from comb_check import Model
from num_check import basis_eval, Y_eval, nodes, model_N, grid_count

Nt, Np = 700, 1400
theta = (np.arange(Nt) + 0.5) * pi / Nt
phi = (np.arange(Np) + 0.37) * 2 * pi / Np
TH, PH = np.meshgrid(theta, phi, indexing='ij')


def setup(n, m):
    th, ph = nodes(n, m)
    THx, PHx = np.meshgrid(th, ph, indexing='ij')
    BX = basis_eval(n, THx, PHx)
    BN = basis_eval(n, np.array(0.0), np.array(0.0))
    BS = basis_eval(n, np.array(pi), np.array(0.0))
    rs0 = int(np.sign(Y_eval(n, m, np.array(th[0] / 2 if n > m else pi / 2), np.array(ph[0] + pi / (2 * m)))))
    return BX, BN, BS, rs0


print('=== (d) LP-extremal perturbations ===', flush=True)
for (n, m) in [(4, 1), (4, 2), (4, 3), (6, 3), (6, 4), (8, 2), (8, 4)]:
    BX, BN, BS, rs0 = setup(n, m)
    A = np.vstack([BX.reshape(2 * n + 1, -1).T, BN[None, :], BS[None, :]])
    res = linprog(np.r_[np.zeros(2 * n + 1), 1.0], A_ub=np.c_[A, -np.ones(len(A))], b_ub=np.zeros(len(A)),
                  bounds=[(-1, 1)] * (2 * n + 1) + [(None, None)])
    c = res.x[:-1]
    sX = np.sign(np.tensordot(c, BX, axes=1)).astype(int)
    Npred = model_N(n, m, Model(n, m), sX, int(np.sign(c @ BN)), int(np.sign(c @ BS)), rs0)
    B = basis_eval(n, TH, PH)
    Yg = Y_eval(n, m, TH, PH)
    Yg /= np.abs(Yg).max()
    h = np.tensordot(c, B, axes=1)
    h /= np.abs(h).max()
    out = []
    for eps in (3e-2, 1e-2, 3e-3):
        D, ok = grid_count(Yg + eps * h)
        out.append(f'eps={eps}: N={D-1}{"" if ok else "?"}')
    print(f'n={n} m={m} bound={m*(n-m+1)} LP t*={res.fun:.3f} model={Npred} grid: ' + ', '.join(out), flush=True)
    del B

print('=== (e) non-generic perturbations, h(N)=h(S)=0, 12 samples each ===', flush=True)
rng = np.random.default_rng(99)
for (n, m) in [(4, 3), (5, 3), (5, 4), (6, 3), (6, 4)]:
    BX, BN, BS, rs0 = setup(n, m)
    C = np.vstack([BN, BS])
    _, s, Vt = np.linalg.svd(C)
    r = int(np.sum(s > 1e-10))
    Nul = Vt[r:].T
    B = basis_eval(n, TH, PH)
    Yg = Y_eval(n, m, TH, PH)
    Yg /= np.abs(Yg).max()
    vals = {}
    for _ in range(12):
        c = Nul @ rng.standard_normal(Nul.shape[1])
        h = np.tensordot(c, B, axes=1)
        h /= np.abs(h).max()
        for eps in (3e-2, 1e-2):
            D, ok = grid_count(Yg + eps * h)
            vals.setdefault(eps, []).append(f'{D-1}{"" if ok else "?"}')
    print(f'n={n} m={m} bound={m*(n-m+1)} ' + ' '.join(f'eps={e}: [{",".join(v)}]' for e, v in vals.items()), flush=True)
    del B
print('DONE')
