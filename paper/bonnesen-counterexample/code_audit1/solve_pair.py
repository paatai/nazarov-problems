# Curated by Paata Ivanisvili
"""Newton iteration for zeta with M_{K_2} = M_{K_1} (see pair_r3.py); zeta is a continuous piecewise polynomial of degree n-1.
usage: solve_pair.py y0 b eps n nq amplitude out.npz [h0 h1 h2 h3]"""
import os; os.environ.setdefault('OMP_NUM_THREADS', '1')
from pair_r3 import *
y0, b, eps = [float(v) for v in sys.argv[1:4]]; n, nq = [int(v) for v in sys.argv[4:6]]; amp = float(sys.argv[6]); out = sys.argv[7]; t0 = time.time(); L = 1 - y0
# zeta ~ exp(-kap/(y-y0)) near y0, E = I^{3/2} zeta ~ zeta (delta^2/kap)^{3/2}, delta = y-y0; panels: halving down to kap/delta = 8, then steps of 8 in kap/delta
sig = b * (-1 + 12 / 5 - 15 / 11) + (6 / 5 - 30 / 11 + 140 / 93); kap = 0.5 * sig * y0 / (2 * (1 - b)); rd = lambda v: round(v * 2 ** 22) / 2 ** 22
de = [L]
while kap / (de[-1] / 2) < 8: de.append(de[-1] / 2)
r = kap / de[-1]
while r < 30: r += 8; de.append(rd(kap / r))
de = de[::-1]; S = Setup(y0, [y0 + v for v in de], n, nq); K = S.K; print('kappa', kap, ' panels', K, flush=True)
if len(sys.argv) > 8: B1 = Body(S, [float(v) for v in sys.argv[8:12]]); mu = lam = np.nan
else: B1, mu, lam = first_body(S, eps, b, False)
print('K_1: h =', [repr(float(v)) for v in B1.h], flush=True)
# Lobatto nodes cos(pi i/(n-1)), i = n-1..0 (increasing); transformation of nodal values to Chebyshev coefficients (double-double)
N1 = n - 1; ln = [mp.cos(mp.pi * (N1 - i) / N1) for i in range(n)]; w_ = lambda i: mp.mpf(1) / 2 if i in (0, N1) else mp.mpf(1)
FL = [[mp.mpf(2) / N1 * w_(j) * w_(i) * mp.cos(mp.pi * j * (N1 - i) / N1) for i in range(n)] for j in range(n)]
FLd = DD(np.array([[float(v) for v in r] for r in FL]), np.array([[float(v - mp.mpf(float(v))) for v in r] for r in FL])); lx = np.array([float(v) for v in ln])
def coefL(U):            # U: K(n-1) values (without the left end point, where zeta = 0) -> coefficients
    h = np.zeros((K, n)); l = np.zeros((K, n)); h[:, 1:] = U.h.reshape(K, N1); l[:, 1:] = U.l.reshape(K, N1); h[1:, 0] = h[:-1, -1]; l[1:, 0] = l[:-1, -1]; r = None
    for i in range(n): t = DD(FLd.h[None, :, i], FLd.l[None, :, i]) * DD(h[:, i, None], l[:, i, None]); r = t if r is None else r + t
    return r
IL = np.cos(np.outer(np.arccos(S.cx.h), np.arange(n))) @ FLd.h        # Lobatto values -> values at the first-kind nodes used by jac
PM = np.zeros((K * n, K * N1))
for k in range(K):
    PM[k * n:(k + 1) * n, k * N1:(k + 1) * N1] = IL[:, 1:]
    if k: PM[k * n:(k + 1) * n, k * N1 - 1] += IL[:, 0]
z = (S.mid[:, None] + S.hw[:, None] * lx[None, 1:]).ravel(); z[-1] = 1.0; x = np.minimum(x_of_z(B1, z), 1.0); x[-1] = 1.0; tau1, s1 = section(B1, x, True); nr = norm_row(S) @ PM; print('S(K_1) done', round(time.time() - t0), 's', flush=True)
dr = np.repeat(np.array(de[1:]), N1); om = np.exp(-kap / dr); rs = 1 / (om * np.minimum(1, dr ** 2 / kap) ** 1.5) / np.maximum(1 - x, 1e-3) ** 0.5        # scaling, constant on the panels
U = DD(np.zeros(K * N1)); B2 = B1; c = None; tau2, s2 = tau1, s1
for it in range(9):
    res = s2 - s1; J = jac(B2, x, tau2, B2) @ PM; A = J * rs[:, None]; A[-1] = nr; A = A * om; rhs = -res.h * rs; rhs[-1] = 1.0 if c is None else c - float((nr * U.h).sum() + (nr * U.l).sum())
    w = np.linalg.solve(A, rhs) * om
    if c is None: c = amp / np.max(np.abs(w)); w = w * c; print('  condition number', np.linalg.cond(A), ' kernel: zeta on the panels', [float('%.2g' % np.max(np.abs(v))) for v in w.reshape(K, N1)], flush=True)
    U = U + DD(w); zc = coefL(U); B2 = Body(S, B1.h, zc); tau2, s2 = section(B2, x, True); r = np.max(np.abs((s2 - s1).h))
    print(f'it {it}: max|zeta| {np.max(np.abs(U.h)):.6g}, change {np.max(np.abs(w)):.3g}, max |S_2-S_1| at the nodes {r:.3g}  [{time.time()-t0:.0f} s]', flush=True)
    np.savez(out, y0=y0, edges=S.e, h=B1.h, zh=zc.h, zl=zc.l, eps=eps, mu=mu, lam=lam, b=b, c=c, n=n, nq=nq)
    if r < 3e-29 or (it > 3 and r > 0.3 * rp): break
    rp = r
