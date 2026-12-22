"""Random plane wave (covariance J_0) in the half-plane H={x_2>=0}: Monte Carlo for the two probabilities of Theorem 4.
lambda_R: mean number, per unit length of the boundary, of boundary zeros whose nodal line in H leaves the disc of radius R about the zero (9.1).
arm_R: probability that the component of {F != 0} in H at a boundary point leaves the disc of radius R about it (9.2).
Also counted: nodal lines in H that separate the two signs over a boundary interval (the claim behind (9.3))."""
import sys, numpy as np, contourpy
from scipy import ndimage as ndi
A, B, h = 240.0, 170.0, 0.25; Rs = [5, 10, 20, 40, 80, 160]; nsim = int(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2]))
x = np.arange(-A, A+h, h); y = np.arange(0, B+h, h); W = int(2*np.hypot(A, B)+120); th = 2*np.pi*np.arange(W)/W
Ex = np.exp(1j*np.outer(np.cos(th), x)).astype(np.complex64); Ey = np.exp(1j*np.outer(y, np.sin(th))).astype(np.complex64)
four = ndi.generate_binary_structure(2, 1); eight = np.ones((3, 3), bool); S = np.arange(-70, 71, 10.0)
lam = np.zeros(len(Rs)); arm = np.zeros(len(Rs)); zeros = 0; per = []
YY, XX = np.meshgrid(y, x, indexing="ij")
for s in range(nsim):
    z = ((rng.standard_normal(W)+1j*rng.standard_normal(W))/np.sqrt(W)).astype(np.complex64)
    F = ((Ey*z)@Ex).real
    c = np.zeros(len(Rs))
    for ln in contourpy.contour_generator(x, y, F).lines(0.0):
        for p in (ln[0], ln[-1]):
            if p[1] == 0 and abs(p[0]) <= 70:                    # a zero on the boundary line, away from the lateral sides
                r = np.hypot(ln[:, 0]-p[0], ln[:, 1]).max(); zeros += 1; c += [r > R for R in Rs]
    lam += c; per.append(c)
    lp, n1 = ndi.label(F > 0, structure=four); lm, _ = ndi.label(F < 0, structure=eight); lab = lp-lm
    b = np.zeros_like(lab, bool); d = lab[1:] != lab[:-1]; b[1:] |= d; b[:-1] |= d; d = lab[:, 1:] != lab[:, :-1]; b[:, 1:] |= d; b[:, :-1] |= d
    b[-1] = b[:, 0] = b[:, -1] = True; i, j = np.nonzero(b); L = lab[i, j]; X = x[j]; Y = y[i]
    for t in S:
        l0 = lab[0, int(round((t+A)/h))]; m = L == l0; r = np.hypot(X[m]-t, Y[m]).max() if m.any() else 0
        arm += [r > R for R in Rs]
per = np.array(per)/140; lam /= nsim*140; arm /= nsim*len(S)
print("samples %d seed %s   boundary zeros per unit length %.4f (exact 1/(pi sqrt 2)=%.4f)" % (nsim, sys.argv[2], zeros/(nsim*140), 1/(np.pi*2**.5)))
for k, R in enumerate(Rs):
    print("R=%4d  lambda_R=%.5f +- %.5f   R*lambda_R=%.3f     arm_R=%.4f   R^(1/3)*arm_R=%.3f" % (R, lam[k], per[:, k].std()/np.sqrt(nsim), R*lam[k], arm[k], R**(1/3)*arm[k]))
