# Curated by Paata Ivanisvili
# constructor_A9.md, numerical, not used in the proof: the quotient R = [-l_8(N)]/(P_K-A_K)(q) and the constants of Section 3 for F_4-invariant bodies in E + F,
# dim F = k. The slices K_y have the arcs with the radius of curvature r0_y(theta), concave in |y| (so the union of the slices is convex).
import numpy as np, os, sys
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'maximal-sections-cartan', 'code_A5'); os.chdir(D); sys.argv = ['x']
src = open('supremum8.py').read(); exec(src[:src.index("if __name__")])
def all_values(fam, k, ny=24):
    gy, wy = np.polynomial.legendre.leggauss(ny); yy = (gy+1)/2; wy = wy/2*yy**(k-1)
    X = [geometry(fam(t)) for t in yy]; xi = np.concatenate([x[0] for x in X]); eta = np.concatenate([x[1] for x in X]); y = np.concatenate([x[2] for x in X])
    W = np.concatenate([x[3]*w0 for x, w0 in zip(X, wy)])
    de = np.cos(y)*W; z = xi*xi-3*eta*eta; v = eta/xi; wn = np.tan(y); Lam = eta-xi*wn; r = eta**2/z; I = lambda f: (f*de).sum()
    S, t0, t1, N = Nk(psi(z, eta, I)); Q = sum(a*b for a, b in zip(L, N)); PA = .5*I(xi**6*z**8*Lam**2*B(v, wn)); E = I(xi**6*z**8*Lam**2/(1+r))
    b1 = I(z**10)*I(z**12)/I(z**11)**2; b2 = I(z**9)*I(z**12)**2/I(z**11)**3
    return Q/PA, PA/(14*E), Q/E, abs(t0)*np.sqrt(S/E), abs(t1)*np.sqrt(S/E), t0**2*I(z**11)/I(z**12), b1, b2
th = (np.arange(40)+.5)/40*np.pi/3; rng = np.random.default_rng(5); step = np.where(th < np.pi/6, .05, 1.95); rev = step[::-1]; F = 1+.95*np.cos(3*th)
print('R <= 0.97 | (P-A)/(14E) >= 1 | -l_8/E <= 13.6 | tau0 <= 2.61 | tau1 <= 15.41 | tau0^2 int z^11/int z^12 <= 0.0331 | Borell 1.195 | Borell 1.736')
for k in (1, 2, 5, 20):
    c = lambda t: 1-t; e = lambda t: np.sqrt(max(1-t*t, 0))
    fams = [('cone, step', lambda t: c(t)*step+1e-9), ('ball-like, step', lambda t: e(t)*step+1e-9), ('step to reversed', lambda t: (1-t)*step+.6*t*rev), ('F to 1', lambda t: (1-t)*F+.7*t), ('step, small end', lambda t: np.minimum(1, 3*(1-t))*step+1e-9)]
    R = rng.exponential(1, 40); fams.append(('random', lambda t, R=R: e(t)*R+1e-9))
    for name, f in fams: print('k=%-2d %-17s' % (k, name), ' | '.join('%.4f' % q for q in all_values(f, k)), flush=True)
