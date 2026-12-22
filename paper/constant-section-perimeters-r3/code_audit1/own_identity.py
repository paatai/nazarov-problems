# Curated by Paata Ivanisvili
"""Paper audit 1 (floating point, evidence only).  Written from Sections 3 and 4 without using (4.5)-(4.7) or the tests of the paper.
(1) Proposition 4.1 for two smooth even functions p without symmetry (one of them is not a norm), with the multipliers of Table 1 and with random multipliers.
    Left side: L[A_theta] from (4.3), G from (4.2) with derivatives by finite differences of the functions under the total derivatives.
    Right side: spherical harmonics (matrix of a quadrature that is exact for the degrees used).
(2) End-to-end check of Proposition 6.1 with the same function L: random (rho,v), random forms Q >= 0 of rank 0, 1, 2, and admissible functions A (random with
    jumps, and the worst one for this Q, which takes only the values l and A+): L[A] >= 2^-9 X + 0*tr Q.  Smallest values of L_0/X, L_1/X, L_2/X over such A."""
import numpy as np, os
from numpy.polynomial.legendre import leggauss
H = os.path.dirname(os.path.abspath(__file__))+'/../anc/'; rng = np.random.default_rng(11)
rows = lambda f: [l.split() for l in open(H+f) if l.strip() and l[0] != '#']
def cert():
    C = {}
    for a, v in rows('certificate.txt'):
        k, _, j = a.partition('_'); C.setdefault(k, np.zeros(5))[int(j or 0)] = int(v)/2**22
    return C
names = ['h1', 'h3', 'h01', 'h02', 'h11', 'h12', 'h31', 'h32', 'F', 'nud', 'nuq', 'phi1', 'phi2', 'phi3', 'th1', 'th2', 'th3']
val = lambda c, y: np.polyval(c[::-1], np.exp(y)-1)
def mult(C):                                                                   # Phi, Theta as functions of (y,X); u0, w0 from (4.1)
    T = lambda y: np.exp(y)-1; w0 = lambda y: .5*(np.exp(y)*T(y)-2*val(C['F'], y)*T(y)-val(C['nud'], y)*T(y)**2); u0 = lambda y: w0(y)+2*val(C['F'], y)*T(y)-.5*val(C['nuq'], y)*T(y)**2
    P = lambda X: (X/(1+X), (X/(1+X))**2, 1-(1+X)**-.5)
    return (lambda y, X: u0(y)+sum(val(C['phi%d' % (j+1)], y)*P(X)[j] for j in range(3))), (lambda y, X: w0(y)+sum(val(C['th%d' % (j+1)], y)*P(X)[j] for j in range(3)))
e = 1e-4; d1 = lambda f, z: (8*(f(z+e)-f(z-e))-(f(z+2*e)-f(z-2*e)))/(12*e); d2 = lambda f, z: (-f(z+2*e)+16*f(z+e)-30*f(z)+16*f(z-e)-f(z-2*e))/(12*e*e)
def G(C, y, a, b, qtt, qnt, qnn):
    def tot(y, a, b): s = np.sqrt(1+a*a); return a*(-np.exp(y)+val(C['h1'], y)*(1/s-1)+val(C['h3'], y)*(s**-3-1)+sum(val(C['h%d%d' % (m, j)], y)*s**-m*b**(2*j) for m in (0, 1, 3) for j in (1, 2)))
    r = np.exp(y); s = np.sqrt(1+a*a); X = a*a+b*b; det = qtt*qnn-qnt**2; tr = qtt+qnn; Qv = a*a*qtt+2*a*b*qnt+b*b*qnn
    E = r*(b*b*(2+3*a*a)/s+(1+b*b)/s**3*qtt-2*a*b*(1/s+1/s**3)*qnt-det/s**3)
    F = val(C['F'], y); F1 = d1(lambda t: val(C['F'], t), y); F2 = d2(lambda t: val(C['F'], t), y)
    return C['c2'][0]*(r*s-1)-E+d1(lambda t: tot(t, a, b), y)*a+d1(lambda t: tot(y, t, b), a)*(1+a*a-qtt)+d1(lambda t: tot(y, a, t), b)*(a*b-qnt)+(F2+3*F1)*a*a*b*b-F1*a*a-2*F-4*F1*a*b*qnt+F1*a*a*qnn+2*F*((1+X)*tr-Qv)-2*F*det
def L(C, y, v, Q, A, psi):                                                     # vectorized over the points: y (n), v (n,2), Q (n,2,2), A (n,N)
    c, s = np.cos(psi)[None], np.sin(psi)[None]; Y = y[:, None]; a = v[:, :1]*c+v[:, 1:]*s; b = -v[:, :1]*s+v[:, 1:]*c; q = lambda p, r: p[0]*r[0]*Q[:, 0, 0, None]+(p[0]*r[1]+p[1]*r[0])*Q[:, 0, 1, None]+p[1]*r[1]*Q[:, 1, 1, None]
    t, n = (c, s), (-s, c); g = G(C, Y+0*a, a, b, q(t, t), q(n, t), q(n, n)); N = len(psi); k = np.abs(np.fft.fftfreq(N, 1/N))*2; Dg = np.real(np.fft.ifft(np.fft.fft(g, axis=1)*k, axis=1))
    r = np.exp(y); T = r-1; X = (v**2).sum(1); tr = Q[:, 0, 0]+Q[:, 1, 1]; det = Q[:, 0, 0]*Q[:, 1, 1]-Q[:, 0, 1]**2; Qv = np.einsum('ni,nij,nj->n', v, Q, v); P, Th = mult(C); F = val(C['F'], y)
    f, th = P(y, X), Th(y, X); fy, ty = d1(lambda t: P(t, X), y), d1(lambda t: Th(t, X), y); fX, tX = d1(lambda t: P(y, t), X), d1(lambda t: Th(y, t), X)
    return T*g.mean(1)+.5*(Dg*A).mean(1)-F*((2*r-1)*X-r*(X*tr-Qv))+fy*X+2*fX*(X+X*X-Qv)+f*(2+X-tr)+(2*th+ty+2*(1+X)*tX)*(X*tr-Qv)+th*tr-2*(th+X*tX)*det
def body(seed, amp):                                                           # log p = - sum c (z.a)^d
    g = np.random.default_rng(seed); a = g.normal(size=(6, 3)); a /= np.linalg.norm(a, axis=1)[:, None]; d = np.array([2, 4, 2, 4, 6, 4]); c = amp*np.array([.3, -.25, -.2, .3, .15, -.2])
    y = lambda z: ((z@a.T)**d*c).sum(-1); g1 = lambda z: (c*d*(z@a.T)**(d-1))@a; g2 = lambda z: np.einsum('...j,ja,jb->...ab', c*d*(d-1)*(z@a.T)**(d-2), a, a); return y, g1, g2
def identity(C, seed, amp, nt=48):
    y, g1, g2 = body(seed, amp); zt, wt = leggauss(nt); nf = 2*nt; ph = np.arange(nf)*2*np.pi/nf+.1; z, f = [t.ravel() for t in np.meshgrid(zt, ph, indexing='ij')]; w = np.repeat(wt, nf)*2*np.pi/nf; q = np.sqrt(1-z*z)
    U = np.stack([q*np.cos(f), q*np.sin(f), z], 1); e1 = np.stack([-np.sin(f), np.cos(f), 0*f], 1); e2 = np.cross(U, e1)
    # restriction to the sphere: gradient and covariant Hessian of y
    g = g1(U); v = np.stack([(g*e1).sum(1), (g*e2).sum(1)], 1); h = g2(U); rad = (g*U).sum(1); B = np.stack([e1, e2], 1); Hs = np.einsum('nia,nab,njb->nij', B, h, B)-rad[:, None, None]*np.eye(2); Q = np.eye(2)+v[:, :, None]*v[:, None, :]-Hs
    N = 48; psi = np.arange(N)*np.pi/N; xr, wr = leggauss(48); r = (xr+1)*np.pi/2; wr = wr*np.pi/2; A = np.zeros((len(U), N)); rho = np.exp(y(U))
    for k in range(N):
        t = np.cos(psi[k])*e1+np.sin(psi[k])*e2; A[:, k] = ((np.exp(y(np.cos(r)[None, :, None]*U[:, None]+np.sin(r)[None, :, None]*t[:, None]))-rho[:, None])/np.sin(r)*wr).sum(1)
    left = (w*L(C, y(U), v, Q, A, psi)).sum()
    m = 96; t = np.arange(m)*2*np.pi/m; pt = np.cos(t)[None, :, None]*e1[:, None]+np.sin(t)[None, :, None]*e2[:, None]; tg = -np.sin(t)[None, :, None]*e1[:, None]+np.cos(t)[None, :, None]*e2[:, None]
    per = (np.exp(y(pt))*np.sqrt(1+(g1(pt)*tg).sum(-1)**2)).sum(1)*2*np.pi/m
    x = np.clip(U@U.T, -1, 1); p0, p1 = np.ones_like(x), x.copy(); k_ = np.zeros(len(U)); Dk = k_.copy(); T = rho-1; lam = 2*np.pi; k_ += (w@T)/(4*np.pi)/lam
    for l in range(2, 45):
        p0, p1 = p1, ((2*l-1)*x*p1-(l-1)*p0)/l
        if l % 2 == 0: lam *= -(l-1)/l; cc = (2*l+1)/(4*np.pi)*(p1@(w*T))/lam; k_ += cc; Dk -= l*(l+1)*cc
    right = (w*(C['c2'][0]*k_*(per-2*np.pi)-Dk*per)).sum(); ev = np.linalg.eigvalsh(Q); return left, right, rho.min(), rho.max(), (v**2).sum(1).max(), ev.min()
if __name__ == '__main__':
    import sys; C = cert(); R = {n: (np.append(rng.normal(size=3), [0, 0]) if n not in ('nud', 'nuq') else np.append(rng.normal(size=2), [0, 0, 0])) for n in names}; R['c2'] = np.array([.7, 0, 0, 0, 0])
    for nm, c in ((("Table 1", C), ("random", R)) if len(sys.argv) < 2 else ()):
        for seed, amp in ((3, 1.), (4, .6)):
            l, r, a, b, X, q = identity(c, seed, amp); print('(1) multipliers %-8s rho in [%.3f,%.3f], max X %.2f, min eigenvalue of Q %.2f: left %.10f right %.10f  difference %.1e' % (nm, a, b, X, q, l, r, l-r))

    T = np.array([[float(t) for t in r] for r in rows('lower_table.txt')]); MU = np.array([float(r[0]) for r in rows('mu_table.txt')]); M0 = np.sqrt(np.pi**2/4-1); gx, gw = leggauss(40)
    def logD(mu, a): t = (gx+1)*np.pi/4; z = np.outer(a, (gx+1)/2); return np.log(2*mu*(np.exp(mu*np.cos(t))*np.cos(t)*gw).sum()*np.pi/4+(np.sinh(mu*z/np.sqrt(1+z*z))*gw).sum(1)*a)
    def xmax(r):
        if r <= 1: return np.sqrt(r*r/.577**2-1)
        h = np.sqrt(np.pi**2/4-r*r); lo, hi = 0, np.pi/2
        for _ in range(50): m = (lo+hi)/2; lo, hi = (m, hi) if m+np.cos(m) < np.pi/2/h else (lo, m)
        return np.sqrt(r*r/max(.577, (r**-2+(h*np.sin(lo))**-2)**-.5)**2-1)
    N = 128; psi = np.arange(N)*np.pi/N; k = np.abs(np.fft.fftfreq(N, 1/N))*2; mn = [9.]*3; mr = 9.; O = np.zeros((1, 2, 2))
    def Lq(y, v, Q, A): return L(C, np.array([y]), v[None], Q, A[None], psi)[0]
    def Gq(y, v, Q): c, s = np.cos(psi), np.sin(psi); a, b = v[0]*c+v[1]*s, -v[0]*s+v[1]*c; q = lambda p, r: p[0]*r[0]*Q[0, 0]+(p[0]*r[1]+p[1]*r[0])*Q[0, 1]+p[1]*r[1]*Q[1, 1]; t, n = (c, s), (-s, c); g = G(C, y+0*a, a, b, q(t, t), q(n, t), q(n, n)); return np.real(np.fft.ifft(np.fft.fft(g)*k))
    for it in range(1500):
        r = rng.uniform(.578, M0); i = min(np.searchsorted(T[:, 1], r), len(T)-1); x = xmax(r)*(1 if it % 3 == 0 else rng.uniform(.05, 1)); w = rng.uniform(0, 2*np.pi); v = x*np.array([np.cos(w), np.sin(w)]); y = np.log(r)
        lo = T[i, 3]+T[i, 4]*(r-T[i, 2]); hi = np.maximum(MU[i]*np.pi-2*r*logD(MU[i], np.abs(v[0]*np.cos(psi)+v[1]*np.sin(psi))), lo); worst = lambda f: np.where(f > 0, lo, hi)
        f0 = Gq(y, v, O[0]); A = worst(f0); mn[0] = min(mn[0], Lq(y, v, O, A)/x**2)
        u = rng.uniform(0, np.pi); ew = np.array([np.cos(u), np.sin(u)]); Q1 = np.outer(ew, ew); A = worst(Gq(y, v, Q1)-f0); mn[1] = min(mn[1], (Lq(y, v, Q1[None], A)-Lq(y, v, O, A))/x**2)
        I = np.eye(2); A = worst(Gq(y, v, I)-Gq(y, v, np.diag([1., 0]))-Gq(y, v, np.diag([0, 1.]))+f0); mn[2] = min(mn[2], (Lq(y, v, I[None], A)-Lq(y, v, np.diag([1., 0])[None], A)-Lq(y, v, np.diag([0, 1.])[None], A)+Lq(y, v, O, A))/x**2)
        B = rng.normal(size=(2, 2))*rng.choice([0, .3, 1, 3]); Q = B@B.T; A = worst(Gq(y, v, Q)) if it % 2 else np.where(np.repeat(rng.random(16) < .5, 8), lo, hi); mr = min(mr, (Lq(y, v, Q[None], A)-x*x/512)/(x*x*(1+np.trace(Q)+np.linalg.det(Q))))
    print('(2) 1500 random (rho,v): smallest L_0/X %.4f, L_1/X %.4f, L_2/X %.4f; smallest (L[A]-2^-9 X)/(X(1+tr Q+det Q)) %.4f' % (*mn, mr))
