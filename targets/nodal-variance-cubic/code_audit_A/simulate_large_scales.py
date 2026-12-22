"""Random plane wave in a larger disc (radius 400, grid step 0.5): does m(L), the L^2 norm of the number of nodal components of size
in (L/2,2L) contained in a disc of radius 3L, level off for large L?  Also Var N(R) for R = 200, 400.
Same method and same definitions as in simulate_plane_wave.py; L = 32, 48 are repeated there with the finer grid step 0.25 (check of the step)."""
import sys, numpy as np
from scipy import ndimage as ndi
R0 = 400.0; h = 0.5; nsim = int(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2]))
x = np.arange(-R0-2, R0+2+h, h); W = int(3*R0+80); th = 2*np.pi*np.arange(W)/W
Ex = np.exp(1j*np.outer(x, np.cos(th))).astype(np.complex64); Ey = np.exp(1j*np.outer(np.sin(th), x)).astype(np.complex64)
four = ndi.generate_binary_structure(2, 1); eight = np.ones((3, 3), bool)
discs = {200: [(-200, 0), (200, 0)], 400: [(0, 0)]}
Ls = [32, 48, 64, 96, 128]; pts = {}
for L in Ls:
    k = int((R0-3*L)//(6*L)); pts[L] = [(6*L*u, 6*L*v) for u in range(-k, k+1) for v in range(-k, k+1) if 6*L*np.hypot(u, v)+3*L <= R0]
cnt = {R: [] for R in discs}; num = {L: [] for L in Ls}; cls = {L: [] for L in (8, 16, 32, 64, 128, 256)}
for s in range(nsim):
    z = ((rng.standard_normal(W)+1j*rng.standard_normal(W))/np.sqrt(W)).astype(np.complex64)
    F = ((Ex*z)@Ey).real
    lp, n1 = ndi.label(F > 0, structure=four); lm, n2 = ndi.label(F < 0, structure=eight)
    lab = lp+np.where(lm > 0, lm+n1, 0); obj = ndi.find_objects(lab, n1+n2)
    size = np.array([max(o[0].stop-1-o[0].start, o[1].stop-1-o[1].start) for o in obj])*h
    e = np.zeros_like(lab, bool); d0 = lab[1:] != lab[:-1]; d1 = lab[:, 1:] != lab[:, :-1]
    e[1:] |= d0; e[:-1] |= d0; e[:, 1:] |= d1; e[:, :-1] |= d1; e[0] = e[-1] = True; e[:, 0] = e[:, -1] = True
    i, j = np.nonzero(e); lb = lab[i, j]-1; X = x[i]; Y = x[j]
    def inside(a, b, r):
        m = np.zeros(n1+n2); np.maximum.at(m, lb, (X-a)**2+(Y-b)**2); return m < r*r
    for R in discs: cnt[R].append([inside(a, b, R).sum() for a, b in discs[R]])
    ins = inside(0, 0, R0)
    for L in cls: cls[L].append((ins & (size > L/2) & (size <= L)).sum())
    for L in Ls: num[L].append([(inside(a, b, 3*L) & (size > L/2) & (size < 2*L)).sum() for a, b in pts[L]])
print("samples", nsim, " seed", sys.argv[2], " radius", R0, " step", h)
for R in discs:
    c = np.array(cnt[R], float); v = ((c-c.mean())**2).sum()/(c.size-1)
    print("R=%4d  mean N/R^2=%.5f  Var N/R^2=%.4f  Var N/R^3=%.6f" % (R, c.mean()/R**2, v/R**2, v/R**3))
for L in Ls:
    c = np.array(num[L], float); q = (c**2).mean(axis=1)
    print("L=%4d  m(L)=%.2f (standard error %.2f)  mean %.2f  variance %.2f  (discs per sample %d)" % (L, np.sqrt(q.mean()), q.std(ddof=1)/np.sqrt(nsim)/2/np.sqrt(q.mean()), c.mean(), c.var(), c.shape[1]))
print("size class (L/2,L] in the disc of radius 400, mean number times L^2 / area: " + "  ".join("L=%d: %.3f" % (L, np.mean(cls[L])*L*L/np.pi/R0**2) for L in cls))
