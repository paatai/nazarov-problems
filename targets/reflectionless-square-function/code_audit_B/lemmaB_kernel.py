# Curated by Paata Ivanisvili
# Hostile audit B: Lemma B, Step 4(d).  First variation of U_i at the plane L = {u_3=0} in R^3 under density 1+delta*rho(y') and height delta*h(y'), at points of the sheet:
#   dU(y',t) = int_L psi(v) rho(y'+tv) dv + t^{-1} int_L d_3 psi(v) [h(y'+tv)-h(y')] dv,   psi = phi(|u|) Y(u/|u|), int phi t dt = 0.
# Claim: dU = 0 for all y',t,phi,Y forces rho = const and h affine.  Tested as the kernel of a matrix on polynomials of degree <= 6.  With the extra test at y=0 (h(0)=0) the kernel is {const} x {linear}.
import numpy as np, itertools
deg = 6; mon = [(a, b) for a in range(deg+1) for b in range(deg+1-a)]; nm = len(mon)
gr, wr = np.polynomial.legendre.leggauss(60); r = (gr+1)*1.0+.25; wr = wr*1.0; nt = 48; th = 2*np.pi*np.arange(nt)/nt; R, TH = np.meshgrid(r, th, indexing='ij'); W = np.outer(wr, np.full(nt, 2*np.pi/nt))*R
v1, v2 = R*np.cos(TH), R*np.sin(TH)
def bump(c): x = (r-c)/.9; return np.where(np.abs(x) < 1, np.exp(-1/np.maximum(1-x*x, 1e-9)), 0)
base = [bump(c) for c in (1.2, 1.35, 1.0, 1.25)]+[bump(1.2)*(r-1), bump(1.2)*(r-1)**2]; phis = []
for f in base[1:]: phis.append(f-(wr*f*r).sum()/(wr*base[0]*r).sum()*base[0])
# harmonic polynomials Y (homogeneous degree l): value on L and d_3-derivative of psi on L: psi = phi(|u|)|u|^{-l}Y(u), d_3 psi|_L = phi |v|^{-l} d_3 Y(v,0)
H = {0: [(lambda a, b: 1+0*a, lambda a, b: 0*a)],
     1: [(lambda a, b: a, lambda a, b: 0*a), (lambda a, b: b, lambda a, b: 0*a), (lambda a, b: 0*a, lambda a, b: 1+0*a)],
     2: [(lambda a, b: a*a-b*b, lambda a, b: 0*a), (lambda a, b: a*b, lambda a, b: 0*a), (lambda a, b: 0*a, lambda a, b: a), (lambda a, b: 0*a, lambda a, b: b), (lambda a, b: -a*a-b*b, lambda a, b: 0*a)],
     3: [(lambda a, b: 0*a, lambda a, b: a*a-b*b), (lambda a, b: 0*a, lambda a, b: a*b), (lambda a, b: 0*a, lambda a, b: -3*(a*a+b*b)), (lambda a, b: a**3-3*a*b*b, lambda a, b: 0*a), (lambda a, b: 3*a*a*b-b**3, lambda a, b: 0*a), (lambda a, b: a*(-a*a-b*b), lambda a, b: 0*a), (lambda a, b: b*(-a*a-b*b), lambda a, b: 0*a)]}
def rows(degs):
    out = []
    for l in degs:
        for Y, dY in H[l]:
            for ph in phis:
                f = ph[:, None]*R**(-float(l)); a0, a1 = W*f*Y(v1, v2), W*f*dY(v1, v2)
                for y1, y2 in itertools.product((-.8, -.3, .1, .6, 1.0), repeat=2):
                    for t in (.4, .8, 1.3):
                        Z = [(y1+t*v1)**a*(y2+t*v2)**b for a, b in mon]; out.append([(a0*z).sum() for z in Z]+[(a1*(z-y1**a*y2**b)).sum()/t for z, (a, b) in zip(Z, mon)])
    return np.array(out)
for degs in [(0,), (0, 1), (0, 1, 2), (0, 1, 2, 3)]:
    A = rows(degs); A = A/np.linalg.norm(A, axis=1, keepdims=True).clip(1e-9); sc = np.linalg.norm(A, axis=0).clip(1e-12); u, sv, vt = np.linalg.svd(A/sc if False else A, full_matrices=False); k = int((sv < 1e-9*sv[0]).sum())
    print(f"harmonics of degree {degs}: kernel dimension {k} of {2*nm}; singular values around the gap {sv[-k-2:-k+1] if k else sv[-3:]}")
    if degs == (0, 1, 2, 3):
        N = vt[-k:]; want = np.zeros((4, 2*nm)); want[0, mon.index((0, 0))] = 1; want[1, nm+mon.index((0, 0))] = 1; want[2, nm+mon.index((1, 0))] = 1; want[3, nm+mon.index((0, 1))] = 1
        print("  kernel = span{rho=1; h=1, y_1, y_2}:", k == 4 and np.abs(want-want@N.T@N).max() < 1e-7)
