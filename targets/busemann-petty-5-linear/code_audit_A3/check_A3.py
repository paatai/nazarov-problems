# Curated by Paata Ivanisvili
# Floating-point tests for part A3 (evidence only).  usage: python3 check_A3.py certs_n5.txt ...
import sys, math, copy
import numpy as np
from flint import fmpq
from scipy.optimize import brentq
import verify_certs3 as W
rng = np.random.default_rng(8); f = lambda z: int(z.p)/int(z.q)
print("# Curated by Paata Ivanisvili")
norms = {"l_1.3": lambda z, s: (abs(z)**1.3+s**1.3)**(1/1.3), "l_4": lambda z, s: (z**4+s**4)**.25, "l_12": lambda z, s: (abs(z)**12+s**12)**(1/12), "ball, 2 caps cut": lambda z, s: np.maximum(np.hypot(z, s), abs(z)/.85),
         "ellipsoid 1.4": lambda z, s: np.hypot(z/1.4, s), "12-gon": lambda z, s: np.max([abs(z*math.cos(j*math.pi/6)+s*math.sin(j*math.pi/6)) for j in range(12)], axis=0), "cone": lambda z, s: abs(z)+s, "wavy": lambda z, s: np.hypot(z, s)*(1+.012*np.cos(6*np.arctan2(s, z)))}
def profile(n, F, N):
    """angles, weights, rho, (log rho)', h, (log h)' of a body of revolution"""
    al = (np.arange(N)+.5)*math.pi/N; w = np.sin(al)**(n-2); w /= w.sum(); rho = lambda a: 1/F(np.cos(a), np.sin(a)); e = 1e-6; r = rho(al)
    g = np.linspace(0, math.pi, 40001); P = np.stack([rho(g)*np.cos(g), rho(g)*np.sin(g)]); h = np.empty(N); d = np.empty(N)
    for i in range(0, N, 200):
        V = np.stack([np.cos(al[i:i+200]), np.sin(al[i:i+200])]); M = V.T@P; j = M.argmax(1); h[i:i+200] = M[np.arange(len(j)), j]; X = P[:, j]; d[i:i+200] = (-X[0]*V[1]+X[1]*V[0])/h[i:i+200]
    return al, w, r, (np.log(rho(al+e))-np.log(rho(al-e)))/(2*e), np.maximum(h, r), d
print("1. Lemma 1 of A3, a = -10,-8,...,10, k = 1,2,3,5: smallest value of the left side divided by the sum of the absolute values of its terms (0 = equality)")
for n in (3, 5, 8):
    out = []
    for nm, F in norms.items():
        al, w, r, p, h, d = profile(n, F, 6000); D = 1-r/h; y = p*p; s = p*d; lo = 9.
        for a in range(-10, 11, 2):
            for k in (1, 2, 3, 5):
                t1 = (n-1)*r**(a-1)*D**k; t2 = r**(a-1)*((a*D**k-k*D**(k-1)*(1-D))*y+k*D**(k-1)*(1-D)*s); lo = min(lo, np.sum(w*(t1+t2))/np.sum(w*(t1+abs(t2))))
        out.append("%s %.3f" % (nm, lo))
    print("   n=%d: %s" % (n, "; ".join(out)))
print("   the equality case (ball, 2 caps cut) again, without grid points within 10^-4 of the edges of the caps (the difference quotient of log rho is wrong only there):")
for n in (3, 5, 8):
    al, w, r, p, h, d = profile(n, norms["ball, 2 caps cut"], 20000); ok = np.minimum(abs(al-math.acos(.85)), abs(math.pi-al-math.acos(.85))) > 1e-4; w = w*ok; D = 1-r/h; y = p*p; s = p*d; v = []
    for a in range(-10, 11, 2):
        for k in (1, 2, 3, 5):
            t1 = (n-1)*r**(a-1)*D**k; t2 = r**(a-1)*((a*D**k-k*D**(k-1)*(1-D))*y+k*D**(k-1)*(1-D)*s); v.append(np.sum(w*(t1+t2))/np.sum(w*(t1+abs(t2))))
    print("   n=%d: values between %.1e and %.1e" % (n, min(v), max(v)))
def parts(C, r, h, c, left):
    b = c/h; D = 1-r/h; g = [r**a-1. for a in C.a]; gd = [a*r**a for a in C.a]; k = C.k
    P = f(C.eta)*(b-1)**2-(f(C.m1)+f(C.m1p)*(c-1))*g[0]-(f(C.m2)+f(C.m2p)*(c-1))*(b-1); Ky = 0*r; Ks = 0*r
    for i in range(k):
        P = P+2*(b-1)*f(C.sig[i])*g[i]; Ks = Ks-2*b*f(C.tau[i])*gd[i]
        for j in range(k): P = P+f(C.T0[i][j])*g[i]*g[j]; Ky = Ky+f(C.T1[i][j])*gd[i]*gd[j]
    for a, ka, o in C.om: P = P+f(o)*(g[0]-f(a)*g[1]+f(ka))**2
    for t, w in C.hat: t, w = f(t), f(w); P = P+(C.n-1)/r*w*np.maximum(t-r, 0); Ky = Ky-w*((r <= t) if left else (r < t))
    for a, m, w in C.F: w = f(w); P = P+(C.n-1)*w*r**(a-1)*D**m; Ky = Ky+w*r**(a-1)*(a*D**m-m*D**(m-1)*(1-D)); Ks = Ks+w*m*r**(a-1)*D**(m-1)*(1-D)
    return b, D, P, Ky, Ks
def supPsi(C, r, h, c, left):
    """exact supremum of Psi over s >= D, s^2 <= y z, 0 <= y <= A^2, 0 <= z <= B^2 (y is scanned; best z = s^2/y; best s explicit)"""
    b, D, P, Ky, Ks = parts(C, r, h, c, left); A2 = np.maximum((r/C.fl[2])**2-1, 0); B2 = np.maximum((C.fl[3]/h)**2-1, 0); zb = f(C.Z)*b*b; best = np.where(D <= 0, P, -np.inf)
    for u in np.concatenate([np.geomspace(1e-9, 1, 60), np.linspace(.02, 1, 50)]):
        y = np.maximum(u*A2, 1e-300); top = np.sqrt(y*B2); s = np.minimum(np.maximum(D, Ks*y/(2*zb)), top); best = np.maximum(best, np.where(top >= D, P+Ky*y+Ks*s-zb*s*s/y, -np.inf))
    return best, (r-1)**2+(b-1)**2+(c-1)**2
def bodyb(n, F):
    """isotropic normalized body of revolution: angles, weights, rho, (log rho)', h, (log h)', b = R rho^{n-1}, b'"""
    N = 1500; al = (np.arange(N)+.5)*math.pi/N; w = np.sin(al)**(n-2); w /= w.sum()
    k = brentq(lambda k: np.sum(w*F(np.cos(al)/k, np.sin(al))**(-n-2)*(n*np.cos(al)**2-1)), .05, 20); m = np.sum(w*F(np.cos(al)/k, np.sin(al))**(1-n))**(1/(n-1)); G = lambda z, s: m*F(z/k, s)
    al, w, r, p, h, d = profile(n, G, N); x, u = np.polynomial.legendre.leggauss(300); th = (x+1)*math.pi/2; U = u*np.sin(th)**(n-3); U /= U.sum(); q = lambda T: (1/G(T, np.sqrt(np.maximum(1-T*T, 0))))**(n-1)
    b = lambda a: q(np.sin(a)[:, None]*np.cos(th)[None, :])@U; e = 1e-4; return al, w, r, p, h, d, b(al), (b(al+e)-b(al-e))/(2*e)
for fn in sys.argv[1:]:
    certs = W.read3(fn); n = certs[0].n; top = near = -9.; N = 5000
    for C in certs:
        c1, c2, r0, R0 = C.fl; r = rng.uniform(r0, R0, N); T = np.array([f(t) for t, _ in C.hat if r0 < f(t) < R0]); r[:150] = r0; r[150:300] = R0
        if len(T): r[300:1200] = rng.choice(T, 900)
        if C.near: r[1500:3500] = 1+10**rng.uniform(-5, -1.3, 2000)*rng.choice([-1, 1], 2000)
        H = r0*r0/r+np.sqrt(np.maximum((1-r0*r0/r**2)*(R0*R0-r0*r0), 0)); x = rng.random(N)**2; x[rng.random(N) < .2] = 0; x[rng.random(N) < .1] = 1
        if C.near: x[1500:3500] *= 10**rng.uniform(-5, 0, 2000)
        h = r+x*np.maximum(H-r, 0); c = rng.uniform(c1, c2, N); c[::7] = c1; c[1::7] = c2
        if C.near: c[1500:3500] = 1+(c2-1)*10**rng.uniform(-4, 0, 2000); c[1500:1800] = 1
        for left in (True, False):
            v, dq = supPsi(C, r, h, c, left)
            if C.near: near = max(near, np.max(v/np.maximum(dq, 1e-14)))
            else: top = max(top, v.max())
    print("2. n=%d, %d certificates: largest sup Psi at %d random points each, c1 > 1: %.2e; c1 = 1: largest sup Psi/((rho-1)^2+(b-1)^2+(c-1)^2): %.2e" % (n, len(certs), 2*N, top, near))
    lo = 9.
    for nm, F in norms.items():
        if nm.startswith("ellipsoid"): continue
        al, w, r, p, h, d, b, b1 = bodyb(n, F); D = 1-r/h; y = p*p; s = p*d; E = lambda z: float(np.sum(w*z)); vals = []
        for C in certs:
            g = [r**a-1. for a in C.a]; gd = [a*r**a*p for a in C.a]; k = C.k; t = f(C.eta)*E((b-1)**2)-f(C.Z)*E(b1**2)
            for i in range(k):
                t += 2*f(C.sig[i])*E((b-1)*g[i])+2*f(C.tau[i])*E(b1*gd[i])+sum(f(C.T0[i][j])*E(g[i]*g[j])+f(C.T1[i][j])*E(gd[i]*gd[j]) for j in range(k))
            t += sum(f(o)*E((g[0]-f(a)*g[1]+f(ka))**2) for a, ka, o in C.om)+sum(f(w_)*E((n-1)*np.maximum(f(x)-r, 0)/r-y*(r < f(x))) for x, w_ in C.hat)
            t += sum(f(w_)*E((n-1)*r**(a-1)*D**m+r**(a-1)*((a*D**m-m*D**(m-1)*(1-D))*y+m*D**(m-1)*(1-D)*s)) for a, m, w_ in C.F); vals.append(t)
        lo = min(lo, min(vals))
    print("   E Psi >= 0 for %d isotropic bodies of revolution that are not solutions, all certificates: smallest value %.2e" % (len(norms)-1, lo))
