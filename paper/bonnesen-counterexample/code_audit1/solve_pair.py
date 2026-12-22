# Curated by Paata Ivanisvili
"""Newton iteration for zeta with M_{K_2} = M_{K_1} (see pair_r3.py).
usage: solve_pair.py y0 b eps n nq amplitude out.npz"""
import os; os.environ.setdefault('OMP_NUM_THREADS', '1')
from pair_r3 import *
y0, b, eps = [float(v) for v in sys.argv[1:4]]; n, nq = [int(v) for v in sys.argv[4:6]]; amp = float(sys.argv[6]); out = sys.argv[7]; t0 = time.time(); L = 1 - y0
# zeta ~ exp(-kap/(y-y0)) near y0, E = I^{3/2} zeta ~ zeta (delta^2/kap)^{3/2}, delta = y-y0; panels: halving down to kap/delta = 8, then steps of 8 in kap/delta
sig = b * (-1 + 12 / 5 - 15 / 11) + (6 / 5 - 30 / 11 + 140 / 93); kap = 0.5 * sig * y0 / (2 * (1 - b)); rd = lambda v: round(v * 2 ** 22) / 2 ** 22
de = [L]
while kap / (de[-1] / 2) < 8: de.append(de[-1] / 2)
r = kap / de[-1]
while r < 62: r += 8; de.append(rd(kap / r))
de = de[::-1]; S = Setup(y0, [y0 + v for v in de], n, nq); print('kappa', kap, ' panels', S.K, ' delta', [round(v, 6) for v in de], flush=True)
B1, mu, lam = first_body(S, eps, b, False); print('K_1: h =', [repr(float(v)) for v in B1.h], flush=True); yy = np.linspace(0, 1, 2001)
for sg in (1, -1): p = B1.p1(sg * yy); q = p - (1 - yy * yy) * B1.dd1(sg * yy); print('  range of p, q for sign %+d:' % sg, p.min(), p.max(), q.min(), q.max())
z = S.nodes.h.ravel(); x = np.minimum(x_of_z(B1, z), 1.0); tau1, s1 = section(B1, x, True); nr = norm_row(S); print('S(K_1) done', round(time.time() - t0), 's', flush=True)
dr = np.repeat(np.array(de[1:]), n); om = np.exp(-kap / dr); rs = 1 / (om * np.minimum(1, dr ** 2 / kap) ** 1.5) / np.maximum(1 - x, 1e-3) ** 0.5        # scaling, constant on the panels
v = DD(np.zeros((S.K, n))); B2 = B1; c = None; tau2, s2 = tau1, s1
for it in range(9):
    res = s2 - s1; J = jac(B2, x, tau2, B2); A = np.vstack([J * rs[:, None], nr[None]]) * om
    if c is None:           # first step: kernel of J, scaled such that max|zeta| = amp
        u, _, rk, sv = np.linalg.lstsq(A, np.r_[np.zeros(len(x)), 1.0], rcond=1e-15); w = u * om; c = amp / np.max(np.abs(w)); dv = w * c; print('  singular values: largest, smallest', sv[0], sv[-3:], ' residual of the kernel equation', np.max(np.abs(J @ w)), flush=True)
    else:
        rhs = np.r_[-res.h * rs, c - float((nr * v.h.ravel()).sum() + (nr * v.l.ravel()).sum())]; dv = np.linalg.lstsq(A, rhs, rcond=1e-15)[0] * om
    v = v + DD(dv.reshape(S.K, n)); zc = coef(S, v); B2 = Body(S, B1.h, zc); tau2, s2 = section(B2, x, True); r = np.max(np.abs((s2 - s1).h))
    print(f'it {it}: max|zeta| {np.max(np.abs(v.h)):.6g}, change {np.max(np.abs(dv)):.3g}, max |S_2-S_1| at the nodes {r:.3g}  [{time.time()-t0:.0f} s]', flush=True)
    np.savez(out, y0=y0, edges=S.e, h=B1.h, zh=zc.h, zl=zc.l, eps=eps, mu=mu, lam=lam, b=b, c=c, n=n, nq=nq)
    if r < 3e-29 or (it > 3 and r > 0.3 * rp): break
    rp = r
