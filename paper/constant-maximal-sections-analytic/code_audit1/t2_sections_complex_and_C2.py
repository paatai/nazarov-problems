# Curated by Paata Ivanisvili
# N110, paper audit 1. (0) (2.10) by exact quadrature for zonal Y. (1) Lemma 6.7 (b), (6.8), (6.11) for COMPLEX f with |f| <= eps on Q_r, r -> 0.
# (2) Prop. 6.15 for functions that are C^2 but not C^3, also where V_f(u) is tiny or zero. (3) Remark 6.17 symbolically (general odd w).
import numpy as np, sympy as sp
from numpy.linalg import norm
from scipy.special import roots_jacobi, gegenbauer
rng = np.random.default_rng(7)
def sph(m, k):                                               # quadrature on S^m, points in R^{m+1}
    if m == 1: a = 2*np.pi*np.arange(4*k)/(4*k); return np.c_[np.cos(a), np.sin(a)], np.full(4*k, np.pi/(2*k))
    X, W = sph(m-1, k); y, w = roots_jacobi(k, (m-2)/2, (m-2)/2); return np.vstack([np.c_[np.full(len(X), t), np.sqrt(1-t*t)*X] for t in y]), np.concatenate([v*W for v in w])
e0 = 0
for d in (3, 4, 5):
    X, W = sph(d-1, 16); W = W/W.sum()
    for k in (1, 2, 3, 6):
        C = gegenbauer(k, (d-2)/2); Pk = lambda x: C(x)/C(1.0)
        for t in (0.3, 1.0, 2.0):
            z = np.zeros(d, complex); z[0] = np.cosh(t); z[-1] = -1j*np.sinh(t)
            e0 = max(e0, abs((W*abs(Pk(X @ z))**2).sum()/(Pk(np.cosh(2*t))*(W*Pk(X[:, 0])**2).sum()) - 1))
print("(0) (2.10), zonal functions, d=3,4,5: largest relative error %.1e" % e0)

def jets(Y, c, w, ph):                                       # F = R(1+sum c_j ph_j(w_j.y/R)) and derivatives; ph returns phi, phi', phi''
    R = np.sqrt((Y*Y).sum(1)); u = Y/R[:, None]; d = Y.shape[1]; I = np.eye(d) - u[:, :, None]*u[:, None, :]; a = np.ones(len(Y), complex); val = R.astype(complex); G = u.astype(complex); H = np.zeros((len(Y), d, d), complex)
    for cj, wj in zip(c, w):
        s = u @ wj; f, f1, f2 = ph(s); v = wj - s[:, None]*u; val = val + cj*R*f; G = G + cj*(f[:, None]*u + f1[:, None]*v); a = a + cj*(f - s*f1); H = H + (cj*f2)[:, None, None]*v[:, :, None]*v[:, None, :]
    return val, G, (a[:, None, None]*I + H)/R[:, None, None]
def D(M):                                                    # sum of principal (n-1)-minors of an n x n matrix, n = 2, 3
    n = M.shape[1]
    if n == 2: return M[:, 0, 0] + M[:, 1, 1]
    return sum(np.linalg.det(np.delete(np.delete(M, i, 1), i, 2)) for i in range(n))
def section(X, W, c, w, ph, s, q0=None):                     # q(x,s), h_s, A(h_s), int q D(h_s)
    d = X.shape[1]+1; Y = np.zeros((len(X), d), complex); Y[:, :-1] = X; q = np.zeros(len(X), complex) if q0 is None else q0.copy()
    for _ in range(60):
        Y[:, -1] = q; val, G, H = jets(Y, c, w, ph); st = (G[:, -1]-s)/H[:, -1, -1]; q = q - st
        if abs(st).max() < 1e-15: break
    Y[:, -1] = q; val, G, H = jets(Y, c, w, ph); h = val - s*q; m = H[:, :-1, -1]; M = H[:, :-1, :-1] - m[:, :, None]*m[:, None, :]/H[:, -1, -1][:, None, None]; Dh = D(M)
    return q, h, (W*h*Dh).sum()/(d-1), (W*q*Dh).sum()
GX, GW = np.polynomial.legendre.leggauss(40); GX = (GX+1)/2; GW = GW/2
def diffPA(X, W, c, w, ph, s, q):                            # P-A without cancellation; also p0-h_s
    d = X.shape[1]+1; Y = np.zeros((len(X), d), complex); Y[:, :-1] = X; dif = 0
    for xi, gw in zip(GX, GW):
        Y[:, -1] = xi*q; dif = dif + gw*xi*jets(Y, c, w, ph)[2][:, -1, -1]
    dif = dif*q*q; Y[:, -1] = 0; H0 = jets(Y, c, w, ph)[2][:, :-1, :-1]; Y[:, -1] = q; val, G, H = jets(Y, c, w, ph); m = H[:, :-1, -1]; H1 = H[:, :-1, :-1] - m[:, :, None]*m[:, None, :]/H[:, -1, -1][:, None, None]
    return sum(gw*(W*dif*D((1-t)*H1 + t*H0)).sum() for t, gw in zip(GX[::5]*0+np.array([.5-np.sqrt(3)/6, .5+np.sqrt(3)/6]+[0]*6), [.5, .5]+[0]*6) if gw), dif
def data(X, W, c, w, ph):
    d = X.shape[1]+1; Y = np.zeros((len(X), d), complex); Y[:, :-1] = X; val, G, H = jets(Y, c, w, ph); be = G[:, -1]; P = (W*val*D(H[:, :-1, :-1])).sum()/(d-1)
    return be, P, (W*be**2).sum() - (W*be).sum()**2/W.sum()
chk = 0
print("(1) d   r      eps/r^2    |E(s_f)-V/2| / (eps r^-2 int|beta|^2)   |nu|/(|s|^2+eps r^-2) at random s    |s_f|/(eps/r)")
for d in (3, 4):
    X, W = sph(d-2, 40 if d == 3 else 26)
    for r in (1.0, 0.3, 0.1):
        k = 2.0/r if d == 3 or r > .2 else 1.0/r; Rm = [0, 0, 0]
        for c1 in (1e-2, 1e-4):
            eps = c1*r*r
            for _ in range(12):
                w = rng.normal(size=(4, d)); w /= norm(w, axis=1)[:, None]; c = rng.normal(size=4) + 1j*rng.normal(size=4); c *= eps/abs(c).sum()*np.exp(-k*np.sinh(r))
                ph = lambda s: (np.exp(1j*k*s), 1j*k*np.exp(1j*k*s), -k*k*np.exp(1j*k*s)); be, P, V = data(X, W, c, w, ph); s = be.mean(); ds = 1
                for it in range(60):
                    q, h, A, B = section(X, W, c, w, ph, s); ds = B/W.sum(); s = s - ds
                    if abs(ds) < 1e-17: break
                q, h, A, B = section(X, W, c, w, ph, s); I2 = (W*abs(be)**2).sum(); dPA, _ = diffPA(X, W, c, w, ph, s, q); chk = max(chk, abs(dPA-(P-A))); Rm[0] = max(Rm[0], abs(dPA-V/2)/(eps/r**2*I2)); Rm[2] = max(Rm[2], abs(s)/(eps/r))
                s1 = .02*r*np.exp(2j*np.pi*rng.random()); q, h, A, B = section(X, W, c, w, ph, s1); _, dif = diffPA(X, W, c, w, ph, s1, q); nu1 = 2*dif/(s1-be)**2 - 1; Rm[1] = max(Rm[1], abs(nu1).max()/(abs(s1)**2+eps/r**2))
        print("    %d  %.2f  1e-2,1e-4   %10.4f                              %10.4f                         %.4f" % (d, r, *Rm))
print("    largest |(P-A computed directly) - (cancellation-free formula)|: %.1e" % chk)
print("(2) f = eps(sgn(y)|y|^{2+a}+y^2), y = v.e, plus small terms (C^2, not C^3): largest |(P-M)/(V/2)-1|/eps ; directions with small V")
for d in (3, 4):
    X, W = sph(d-2, 800 if d == 3 else 40)
    for a in (0.1, 0.5):
        ph = lambda s: (np.sign(s.real)*abs(s)**(2+a)+s*s+0j, (2+a)*abs(s)**(1+a)+2*s+0j, (2+a)*(1+a)*np.sign(s.real)*abs(s)**a+2+0j)   # C^2, not C^3; second derivative 2 at s = 0
        for eps in (2e-2, 5e-3):
            m = 0; mv = 9
            for j in range(24):
                e = np.zeros(d); e[-1] = 1.0; t = 10**(-j/8.); e = e*np.cos(t); e[0] = np.sin(t); w = np.array([e]+[v/norm(v) for v in rng.normal(size=(2, d))]); c = np.array([eps/6, 1e-4*eps, 1e-4*eps])
                be, P, V = data(X, W, c, w, ph); s = be.mean()
                for it in range(80):
                    q, h, A, B = section(X, W, c, w, ph, s); ds = B/W.sum(); s = s - ds
                    if abs(ds) < 1e-17: break
                q = section(X, W, c, w, ph, s)[0]; dPA, _ = diffPA(X, W, c, w, ph, s, q); Vs = (W*(be-be.mean()*0-(W*be).sum()/W.sum())**2).sum().real
                if Vs > 1e-24: m = max(m, abs(dPA.real/(Vs/2)-1)/eps); mv = min(mv, Vs/eps**2)
            print("    d=%d  exponent 2+%.1f  eps=%.0e : %.3f   (smallest V/eps^2 used %.1e)" % (d, a, eps, m, mv))
y, E = sp.symbols('y epsilon'); ok = True
for n in (2, 3, 4, 5):
    for wf in (y**3, y**5-2*y**3, y**7+y**3/3):
        pi = (1+E*wf)**sp.Rational(1, n); det = pi**(n-1)*(pi-(1-y**2)*sp.diff(pi, y)/y); br = sp.simplify(sp.expand(sp.simplify(det) - 1 - E*(wf-(1-y**2)*sp.diff(wf, y)/(n*y)))); ok &= br == 0 and sp.simplify((wf-(1-y**2)*sp.diff(wf, y)/(n*y)).subs(y, -y) + wf-(1-y**2)*sp.diff(wf, y)/(n*y)) == 0
print("(3) Remark 6.17: det = 1+eps(w-(1-y^2)w'/(n y)), odd bracket, n=2..5, three w:", ok)
