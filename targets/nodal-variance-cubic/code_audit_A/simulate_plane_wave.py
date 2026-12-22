"""Monte Carlo for the random plane wave (covariance J_0): N(R)=number of nodal components contained in the disc of radius R,
and the second moment of the number of components of size about L in a disc of radius 3L (the quantity m(L) of Theorem C).
Field: W equally spaced directions with Gaussian amplitudes; its covariance is J_0 up to J_W(2R), i.e. exact in double precision.
Components in a disc <-> sign domains contained in it.  Grid step 0.25 (wavelength 2 pi).  Size of a component: longer side of its bounding box."""
import sys, numpy as np
from scipy import ndimage as ndi
R0 = 160.0; h = 0.25; nsim = int(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2]))
x = np.arange(-R0-2, R0+2+h, h); W = int(3*R0+80); th = 2*np.pi*np.arange(W)/W
Ex = np.exp(1j*np.outer(x, np.cos(th))).astype(np.complex64); Ey = np.exp(1j*np.outer(np.sin(th), x)).astype(np.complex64)
four = ndi.generate_binary_structure(2, 1); eight = np.ones((3, 3), bool)
Rs = [10, 20, 40, 80, 160]
centers = {R: ([(0, 0)] if R == 160 else [(-80, 0), (80, 0)] if R == 80 else [(a, b) for a in np.arange(-R0+R, R0-R+1, 2*R) for b in np.arange(-R0+R, R0-R+1, 2*R) if np.hypot(a, b)+R <= R0+1]) for R in Rs}
cnt = {R: [] for R in Rs}; Ls = [8, 16, 32, 48]; mom = {L: [] for L in Ls}; cls = {L: [] for L in (4, 8, 16, 32, 64, 128)}
for s in range(nsim):
    z = ((rng.standard_normal(W)+1j*rng.standard_normal(W))/np.sqrt(W)).astype(np.complex64)
    F = ((Ex*z)@Ey).real
    lp, n1 = ndi.label(F > 0, structure=four); lm, n2 = ndi.label(F < 0, structure=eight)   # complementary connectivities
    lab = lp+np.where(lm > 0, lm+n1, 0); obj = ndi.find_objects(lab, n1+n2)
    bb = np.array([[o[0].start, o[0].stop-1, o[1].start, o[1].stop-1] for o in obj])
    # extreme distance to a centre: use the boundary cells of every domain
    e = np.zeros_like(lab, bool); d0 = lab[1:] != lab[:-1]; d1 = lab[:, 1:] != lab[:, :-1]
    e[1:] |= d0; e[:-1] |= d0; e[:, 1:] |= d1; e[:, :-1] |= d1; e[0] = e[-1] = True; e[:, 0] = e[:, -1] = True
    i, j = np.nonzero(e); L_ = lab[i, j]-1; X = x[i]; Y = x[j]; size = np.maximum(bb[:, 1]-bb[:, 0], bb[:, 3]-bb[:, 2])*h
    def inside(a, b, r):
        m = np.zeros(n1+n2); np.maximum.at(m, L_, (X-a)**2+(Y-b)**2); return m < r*r
    for R in Rs: cnt[R].append([inside(a, b, R).sum() for a, b in centers[R]])
    ins = inside(0, 0, R0)
    for L in cls: cls[L].append((ins & (size > L/2) & (size <= L)).sum())
    for L in Ls:
        k = int((R0-3*L)//(6*L)); pts = [(6*L*u, 6*L*v) for u in range(-k, k+1) for v in range(-k, k+1) if 6*L*np.hypot(u, v)+3*L <= R0]
        mom[L].append(np.mean([(inside(a, b, 3*L) & (size > L/2) & (size < 2*L)).sum()**2 for a, b in pts]))
print("samples", nsim, " seed", sys.argv[2])
for R in Rs:
    c = np.array(cnt[R], float); v = ((c-c.mean())**2).sum()/(c.size-1)
    print("R=%4d  mean N/R^2=%.5f  Var N/R^2=%.4f  Var N/R^3=%.6f  (discs per sample %d)" % (R, c.mean()/R**2, v/R**2, v/R**3, c.shape[1]))
print("m(L): " + "  ".join("L=%d: %.2f" % (L, np.sqrt(np.mean(mom[L]))) for L in Ls))
print("number of components of size in (L/2,L] in the disc of radius 160, mean and variance: " + "  ".join("L=%d: %.2f, %.2f" % (L, np.mean(cls[L]), np.var(cls[L], ddof=1)) for L in cls))
