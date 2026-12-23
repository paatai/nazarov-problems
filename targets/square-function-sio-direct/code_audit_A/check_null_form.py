# Curated by Paata Ivanisvili
# Lemmas 8.2, 8.3, independent computation of G by FFT.  eta, rho: C^infty bumps on (1/8,8) and (1/2,2).
import numpy as np
from scipy.interpolate import RectBivariateSpline
rng = np.random.default_rng(5)
def bump(x, a, b):
    y = (2*x-a-b)/(b-a); o = np.zeros_like(x); k = np.abs(y) < 1; o[k] = np.exp(-1/(1-y[k]**2)); return o
gl, wl = np.polynomial.legendre.leggauss(600)
def integ(f, a, b): x = (a+b)/2+(b-a)/2*gl; return (b-a)/2*(wl*f(x)).sum()
rho0 = integ(lambda x: bump(x, .5, 2.), .5, 2.); rho = lambda x: bump(np.abs(x), .5, 2.)/rho0
def make_eta(kind):
    if kind == 0:   f1 = lambda x: bump(np.abs(x), .3, 1.5); f2 = lambda x: bump(np.abs(x), 1., 4.)
    elif kind == 1: f1 = lambda x: bump(np.abs(x), 2., 7.5); f2 = lambda x: bump(np.abs(x), .4, 2.)
    else:           f1 = lambda x: bump(np.abs(x), .5, 2.)*np.sin(9*np.abs(x)); f2 = lambda x: bump(np.abs(x), .5, 2.)
    c = integ(f1, .125, 8)/integ(f2, .125, 8); return lambda x: f1(x)-c*f2(x)
N, Lx = 2048, 102.4; dx = Lx/N; x = (np.arange(N)-N//2)*dx; xi = np.fft.fftfreq(N, dx)
for kind in range(3):
    eta = make_eta(kind)
    E = np.fft.fft(np.fft.ifftshift(eta(x))).real*dx; R = np.fft.fft(np.fft.ifftshift(rho(x))).real*dx   # even functions: real transforms
    ex = lambda v: v     # one-dimensional transforms at the frequencies xi and at xi2+xi3 (same lattice)
    I = np.arange(N); J = (-(I[:, None]+I[None, :])) % N
    a, b = xi[:, None], xi[None, :]; c = -(a+b)
    # frequencies outside the lattice range are negligible (rapid decay); mask them
    ok = np.abs(c) < .5/dx
    E2, E3, E1 = E[:, None], E[None, :], np.where(ok, E[J], 0); R2, R3, R1 = R[:, None], R[None, :], np.where(ok, R[J], 0)
    Th = .5*(E2*R3+R2*E3)+.5*(E3*R1+R3*E1)+.5*(E1*R2+R1*E2)
    den = a*a*b*b+b*b*c*c+c*c*a*a; den[0, 0] = 1
    G = np.fft.fftshift(np.fft.ifft2(a*a*b*b/den*Th).real)/dx**2; del Th, den, J, E1, R1
    f = lambda u, v: .5*(eta(u)*rho(v)+rho(u)*eta(v))
    # (iii) on the lattice
    n = rng.integers(-150, 150, (3, 4000)); X, Y, Z = n; at = lambda i, j: G[i+N//2, j+N//2]
    lhs = at(Y-X, Z-X)+at(Z-Y, X-Y)+at(X-Z, Y-Z); rhs = f((Y-X)*dx, (Z-X)*dx)+f((Z-Y)*dx, (X-Y)*dx)+f((X-Z)*dx, (Y-Z)*dx)
    r = np.hypot(x[:, None], x[None, :]); sel = (r > 5) & (r < 35)
    print('kind %d: sup|G| %.3f ; (iii) error %.1e ; (i) sym %.1e even %.1e ; (ii) max |int G du| %.1e ; max |G|(1+|w|)^4 on 5<|w|<35: %.1f, on 20<|w|<35: %.1f' % (kind, np.abs(G).max(),
        np.abs(lhs-rhs).max(), np.abs(G-G.T).max(), np.abs(G[1:, 1:]-G[1:, 1:][::-1, ::-1]).max(), np.abs(G.sum(0)*dx).max(),
        (np.abs(G)*(1+r)**4)[sel].max(), (np.abs(G)*(1+r)**4)[(r > 20) & (r < 35)].max()))
    k = np.abs(x) <= 45; S = RectBivariateSpline(x[k], x[k], G[np.ix_(k, k)], kx=5, ky=5); g = lambda u, v: S.ev(u, v)
    ge = lambda p, q: .5*(g(p, q)+g(p, -q)); go = lambda p, q: .5*(g(p, q)-g(p, -q))
    # Lemma 8.3: random triangles; longest side M opposite to theta; theta = pi - small also with one short side
    n = 100000; M = 10**rng.uniform(-1.5, 1.4, n); th = np.concatenate([np.pi-10**rng.uniform(-3, .3, n//2), rng.uniform(np.pi/3, np.pi, n-n//2)]); lam = 10**rng.uniform(-4, 0, n)
    p = np.ones(n); q = lam; rr = np.sqrt((p-q)**2+2*p*q*(1-np.cos(th))); keep = rr >= p; s = (M/rr)[keep]; p, q, th = p[keep]*s, q[keep]*s, th[keep]; M = M[keep]
    cx = np.cos(th); sy = q*np.sin(th)/M; sz = p*np.sin(th)/M; cy = np.sqrt(1-np.minimum(sy**2, 1)); cz = np.sqrt(1-np.minimum(sz**2, 1))   # y,z are the smaller angles: cos >= 0
    D0 = lambda c1, r, c2, c3: ge(p, q)+go(p, q)*c1+ge(p, r)+go(p, r)*c2+ge(q, r)+go(q, r)*c3-f(p, q)-f(p, r)-f(q, r)
    # minus the value at the collinear triple p, q, p+q (exactly 0 by (iii); this removes the periodization error 1e-5 of the FFT)
    D = D0(cx, M, cy, cz)-D0(-1, p+q, 1, 1); s2 = np.sin(th)**2
    ratio = np.abs(D)*(1+M)**4/s2; big = s2 > 1e-5
    print('        Lemma 8.3: sup of |Sym G - Sym F|(1+M)^4/sin^2(theta): all %.2f ; sin^2 in (1e-5,1e-3): %.2f ; one side < M/100: %.2f ; M > 8: %.2f ; M < 0.3: %.3f' % (ratio[big].max(),
        ratio[big & (s2 < 1e-3)].max(), ratio[big & (q < M/100)].max(), ratio[big & (M > 8)].max(), ratio[big & (M < .3)].max()))
