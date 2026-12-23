# Curated by Paata Ivanisvili
"""Hostile audit A, part 1: exact and numerical checks of the identities behind Theorems A, B, D.  Own code."""
import sympy as sp, numpy as np
print("--- exact algebra")
s5 = sp.sqrt(5); x = (3-s5)/2
print("Theorem A: sum_{n>=1} x^n(1-2x^{2n}) - 1/2 =", sp.nsimplify(sp.simplify(x/(1-x)-2*x**3/(1-x**3)-sp.Rational(1, 2))), "; x^2-3x+1 =", sp.expand(x**2-3*x+1))
# Lemma 3.1 and the permutation formula with independent symbols for z and conj z
z = sp.symbols('z1:4'); w = sp.symbols('w1:4'); K = lambda i, j: (w[i]-w[j])/(z[i]-z[j])**2; c = lambda i, j: 1/(z[i]-z[j])
Kb = lambda i, j: (z[i]-z[j])/(w[i]-w[j])**2; cb = lambda i, j: 1/(w[i]-w[j])
tri = [(0, 1, 2), (1, 0, 2), (2, 0, 1)]
print("Lemma 3.1:", sp.simplify(sum(K(i, j)*c(i, k)+K(i, k)*c(i, j) for i, j, k in tri)))
a, b, g = sp.symbols('A B C', real=True)      # angles; sides 2R sin; R = 1
pK = sum(2*sp.cos(3*t)/(4*sp.sin(p)*sp.sin(q)) for t, p, q in ((a, b, g), (b, a, g), (g, a, b)))
pc = sum(2*sp.cos(t)/(4*sp.sin(p)*sp.sin(q)) for t, p, q in ((a, b, g), (b, a, g), (g, a, b)))
f = lambda e: sp.simplify(sp.expand_trig(sp.simplify(e.subs(g, sp.pi-a-b))))
rng = np.random.default_rng(0); m1 = m2 = 0
for _ in range(200):
    A, B = sorted(rng.random(2)*np.pi); A, B = A, B-A; C = np.pi-A-B
    v = {a: A, b: B, g: C}; m1 = max(m1, abs(float(pc.subs(v))-1)); m2 = max(m2, abs(float(pK.subs(v))+1+8*np.cos(A)*np.cos(B)*np.cos(C))/(1+abs(float(pK.subs(v)))))
print("(5.4), 200 random triangles, R = 1: Cauchy %.1e, K %.1e" % (m1, m2))
t = rng.random((2000000, 2))*np.pi; A = t.min(1); B = t.max(1)-A; C = np.pi-A-B; P = np.cos(A)*np.cos(B)*np.cos(C); big = np.maximum(np.maximum(A, B), C) >= 3*np.pi/4
print("(5.5): max of cos cos cos = %.6f (1/8); max over triangles with an angle >= 135 degrees = %.6f (<= -1/2)" % (P.max(), P[big].max()))
# jump calculus: densities along an arc with tangent e^{i al}, density th, principal values U, V
th, al = sp.symbols('theta alpha', positive=True); U, V = sp.symbols('U V'); e = sp.exp(sp.I*al); n = sp.I*e; nb = sp.conjugate(n).subs(sp.conjugate(sp.exp(sp.I*al)), 1/e)
nb = -sp.I/e; ct = -sp.pi*sp.I*th/e; ut = ct/e**2            # half jumps of C and u
db = lambda F: n/2*(F(U+ut, V+ct)-F(U-ut, V-ct)); d = lambda F: nb/2*(F(U+ut, V+ct)-F(U-ut, V-ct))
print("dbar C / (pi theta) =", sp.simplify(db(lambda u, C: C)/(sp.pi*th)), "; dbar u + d C =", sp.simplify(db(lambda u, C: u)+d(lambda u, C: C)))
print("(1): [dbar(uC)+d(C^2)/2]/theta =", sp.simplify(sp.expand((db(lambda u, C: u*C)+d(lambda u, C: C**2)/2)/th)))
lam = sp.simplify(sp.expand((db(lambda u, C: u*C**2)+d(lambda u, C: C**3)/3)/th)); print("(2): [dbar(uC^2)+d(C^3)/3]/theta =", lam, "; minus (2 pi U V - (2 pi^3/3) theta^2 e^{-4 i alpha}) =", sp.simplify(lam-(2*sp.pi*U*V-2*sp.pi**3/3*th**2*sp.exp(-4*sp.I*al))))

print("--- rings, principal values by direct quadrature")
xf = float(x)
def field(z0, i, N=4001, rings=60):
    """K*mu_* at z0 on ring i: midpoint rule symmetric about z0 on its own ring, trapezoid on the others"""
    tot = 0
    for j in range(rings):
        r = xf**j; t = 2*np.pi*(np.arange(N)+(.5 if j == i else 0))/N+(np.angle(z0) if j == i else .1); ww = r*np.exp(1j*t); dz = z0-ww
        tot += np.sum(np.conj(dz)/dz**2)*2*np.pi*r/N
    return tot
print("max |p.v.| * r at 12 points on rings 0..5: %.1e" % max(abs(field(xf**i*np.exp(1j*a0), i))*1 for i in range(6) for a0 in (.3, 2.2)))

print("--- the conservation law tested on the two-sided rings with a non-radial test function")
# between rings: C = M/z, u = (M|z|^2-2I)/z^3 with M, I = mass and second moment inside; h = theta^2 e^{-4 i alpha} = e^{-4 i phi} on |z| = r (theta = 1)
idx = np.arange(0, 46); rr = xf**idx.astype(float)          # the test function lives in |z| < 0.9, where only the rings inside act
gl, gw = np.polynomial.legendre.leggauss(400); nphi = 256; ph = 2*np.pi*np.arange(nphi)/nphi
def test(phi, dz, dzb):                                   # phi supported in |z| < rr[0]
    L1 = L2 = R = sc = 0
    for a1 in range(len(rr)-1):
        ro, ri = rr[a1], rr[a1+1]; r = ri+(ro-ri)*(gl+1)/2; wr = gw*(ro-ri)/2; Z = r[:, None]*np.exp(1j*ph); W = wr[:, None]*r[:, None]*2*np.pi/nphi
        M = 2*np.pi*ri/(1-xf); I = 2*np.pi*ri**3/(1-xf**3); C = M/Z; u = (M*abs(Z)**2-2*I)/Z**3
        L1 += -np.sum((u*C*dzb(Z)+C*C/2*dz(Z))*W); L2 += -np.sum((u*C*C*dzb(Z)+C**3/3*dz(Z))*W); sc += np.sum(abs(u*C*dzb(Z))*W)
        zc = ri*np.exp(1j*ph); R += np.sum(np.exp(-4j*ph)*phi(zc))*2*np.pi*ri/nphi
    return L1/sc, L2, -(2*np.pi**3/3)*R
R0 = rr[0]*.9; q = .3+.2j
bump = lambda Z: np.where(abs(Z) < R0, np.exp(-1/np.maximum(1e-300, 1-abs(Z)**2/R0**2)), 0)
dbump = lambda Z: np.where(abs(Z) < R0, -bump(Z)/np.maximum(1e-12, 1-abs(Z)**2/R0**2)**2/R0**2, 0)     # derivative in |z|^2
g0 = lambda Z: 1+q*Z+.7*np.conj(Z)**2+.05*Z**2*np.conj(Z)**2+.11*Z**4+.06*Z**4*np.conj(Z)-.2*Z**3; gz = lambda Z: q+.1*Z*np.conj(Z)**2+.44*Z**3+.24*Z**3*np.conj(Z)-.6*Z**2; gb = lambda Z: 1.4*np.conj(Z)+.1*Z**2*np.conj(Z)+.06*Z**4
P_ = lambda Z: g0(Z)*bump(Z); Pz = lambda Z: gz(Z)*bump(Z)+g0(Z)*dbump(Z)*np.conj(Z); Pb = lambda Z: gb(Z)*bump(Z)+g0(Z)*dbump(Z)*Z
L1, L2, R = test(P_, Pz, Pb); print("(1) tested, relative: %.1e;  (2) tested: %s, right side %s, relative difference %.1e" % (abs(L1), np.round(L2, 6), np.round(R, 6), abs(L2-R)/abs(R)))

print("--- Theorem B(c) for arbitrary periodic rows: int_P [2 pi u C - (2 pi^3/3) theta^2 e^{-4 i alpha}] dnu = -(2 pi^3/3) D^3, principal values, odd kernels")
def per(z, dens, zp, N):
    dz = z[:, None]-z[None, :]; od = ((np.arange(N)[:, None]-np.arange(N)[None, :]) % 2) == 1; Kp = np.zeros((N, N), complex); Cp = Kp.copy(); d0 = dz[od]
    Cp[od] = np.pi/np.tan(np.pi*d0); Kp[od] = np.pi/np.tan(np.pi*d0)-2j*np.pi**2*d0.imag/np.sin(np.pi*d0)**2
    ds = 1/N; m = dens*ds; C = Cp@m*2; u = Kp@m*2; th_ = dens/abs(zp); al_ = np.angle(zp); D = m.sum()
    return np.sum((2*np.pi*u*C-2*np.pi**3/3*th_**2*np.exp(-4j*al_))*m), -(2*np.pi**3/3)*D**3
N = 1200; t = np.arange(N)/N
z1 = t+1j*(.23*np.sin(2*np.pi*t)+.07*np.cos(4*np.pi*t)); zp1 = 1+1j*(.23*2*np.pi*np.cos(2*np.pi*t)-.07*4*np.pi*np.sin(4*np.pi*t)); d1 = 1.3+.4*np.cos(2*np.pi*t)+.2*np.sin(6*np.pi*t)
print("graph:         ", per(z1, d1, zp1, N))
z2 = .31*np.exp(2j*np.pi*t)+.05*np.exp(-4j*np.pi*t); zp2 = 2j*np.pi*.31*np.exp(2j*np.pi*t)-4j*np.pi*.05*np.exp(-4j*np.pi*t); d2 = .8+.3*np.cos(2*np.pi*t)
print("closed curves: ", per(z2, d2, zp2, N))
