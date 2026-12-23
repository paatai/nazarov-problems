# Curated by Paata Ivanisvili
# Floating-point tests for part A6 (evidence only; no proof depends on them).  usage: python3 check_A6.py ../code_A6/certs_n13.txt
import sys, os, math, copy
import numpy as np
from scipy.optimize import brentq
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verify_certs6 as VC
W = VC.W; fmpq = W.fmpq; rng = np.random.default_rng(4); f = lambda z: int(z.p)/int(z.q)
print("# Curated by Paata Ivanisvili")
norms = {"l_1.3": lambda z, s: (abs(z)**1.3+s**1.3)**(1/1.3), "l_3": lambda z, s: (abs(z)**3+s**3)**(1/3), "l_8": lambda z, s: (abs(z)**8+s**8)**.125, "ball, 2 caps cut": lambda z, s: np.maximum(np.hypot(z, s), abs(z)/.93), "ellipsoid 1.1": lambda z, s: np.hypot(z/1.1, s),
         "wavy": lambda z, s: np.hypot(z, s)*(1+.006*np.cos(6*np.arctan2(s, z))), "12-gon": lambda z, s: np.max([abs(z*math.cos(j*math.pi/6)+s*math.sin(j*math.pi/6)) for j in range(12)], axis=0)}
def quad(n, N):                                # nodes and weights for the angle to the axis on S^(n-1)
    x, w = np.polynomial.legendre.leggauss(N); a = (x+1)*math.pi/2; w = w*np.sin(a)**(n-2); return a, w/w.sum()
def gegen(n, t, L):
    P = [np.ones_like(t), t]
    for l in range(1, L): P.append(((2*l+n-2)*t*P[l]-l*P[l-1])/(l+n-2))
    return P
def dim(n, l): return math.comb(n+l-1, l)-(math.comb(n+l-3, l-2) if l > 1 else 0)
print("1. Lemma 2 on bodies of revolution (Rp and T_theta by direct integration): the mean of (rho^a-r^a) T_theta(p-r^(n-1)) is >= 0 and equals (1-r^(n-1)) E[rho^a-r^a]+sum_l P_l(cos theta) E[g_l p_l]")
for n in (5, 13):
    al, w = quad(n, 500); co = np.cos(al); x, v = quad(n-1, 160); xx = np.cos(x); lo = 9.; er = 0.; frac = 9.
    for nm, F in norms.items():
        m = np.sum(w*F(np.cos(al), np.sin(al))**(1.-n))**(1/(n-1)); rho = lambda c: 1/F(c, np.sqrt(np.maximum(1-c*c, 0)))/m; r = rho(co).min(); p = lambda c: rho(c)**(n-1); PL = gegen(n, co, 160)
        for th in (.3, .7, .9, 1.1, 1.5):
            T = p(np.clip(co[:, None]*math.cos(th)+np.sin(al)[:, None]*math.sin(th)*xx[None, :], -1, 1))@v
            for a in (6, n-1, 21):
                g = rho(co)**a; A = np.sum(w*(g-r**a)*(T-r**(n-1))); pt = gegen(n, np.array([math.cos(th)]), 160); B = (1-r**(n-1))*np.sum(w*(g-r**a))+sum(pt[l][0]*np.sum(w*g*PL[l])*np.sum(w*p(co)*PL[l])*dim(n, l) for l in range(2, 160, 2))
                lo = min(lo, A); er = max(er, abs(A-B)/(1+abs(A)))
    print("   n=%d: smallest mean %.2e, largest difference between the two sides %.1e" % (n, lo, er))
def parts(C, r, h, c, left):
    b = c/h; D = 1-r/h; g = [r**a-1. for a in C.a]; gd = [a*r**a for a in C.a]; k = C.k; n = C.n
    P = f(C.eta)*(b-1)**2-(f(C.m1)+f(C.m1p)*(c-1))*g[0]-(f(C.m2)+f(C.m2p)*(c-1))*(b-1); Ky = 0*r; Ks = 0*r
    for i in range(k):
        P = P+2*(b-1)*f(C.sig[i])*g[i]; Ks = Ks-2*b*f(C.tau[i])*gd[i]
        for j in range(k): P = P+f(C.T0[i][j])*g[i]*g[j]; Ky = Ky+f(C.T1[i][j])*gd[i]*gd[j]
    for a, ka, o in C.om: P = P+f(o)*(g[0]-f(a)*g[1]+f(ka))**2
    for t, w in C.hat: t, w = f(t), f(w); P = P+(n-1)/r*w*np.maximum(t-r, 0); Ky = Ky-w*((r <= t) if left else (r < t))
    for a, m, w in C.F: w = f(w); P = P+(n-1)*w*r**(a-1)*D**m; Ky = Ky+w*r**(a-1)*(a*D**m-m*D**(m-1)*(1-D)); Ks = Ks+w*m*r**(a-1)*D**(m-1)*(1-D)
    r0 = C.fl[2]; P = P+C.ex[2]-C.ex[0]*r**n-C.ex[1]*r**(n+2)
    for i, t, w in C.tr: P = P+f(w)*(1-r0**(n-1))*(r**C.a[i]-r0**C.a[i])
    return b, D, P, Ky, Ks
def supPsi(C, r, h, c, left):
    b, D, P, Ky, Ks = parts(C, r, h, c, left); A2 = np.maximum((r/C.fl[2])**2-1, 0); B2 = np.maximum((C.fl[3]/h)**2-1, 0); zb = f(C.Z)*b*b; best = np.where(D <= 0, P, -np.inf)
    for u in np.concatenate([np.geomspace(1e-9, 1, 60), np.linspace(.02, 1, 50)]):
        y = np.maximum(u*A2, 1e-300); top = np.sqrt(y*B2); s = np.minimum(np.maximum(D, Ks*y/(2*zb)), top); best = np.maximum(best, np.where(top >= D, P+Ky*y+Ks*s-zb*s*s/y, -np.inf))
    return best, (r-1)**2+(b-1)**2+(c-1)**2
certs = VC.read6(sys.argv[1]); n = certs[0].n; top = near = -9.; N = 5000; e1 = e2 = 0.; cnt = 0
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
    for i in range(1300, 1308):                 # the polynomial forms of the verifier against the definitions, tiny boxes
        ri, hi, ci = map(float, (r[i], h[i], c[i])); D = 1-ri/hi; seg = sum(1 for t, _ in C.hat if f(t) <= ri-1e-9); e = 1e-11
        if any(abs(f(t)-ri) < 1e-6 for t, _ in C.hat) or D < 1e-6 or ri < r0+1e-6: continue
        s = W.Seg3(C, seg); B = (ri-e, ri+e, D-e, D+e, ci-e, ci+e); s.hw = 1e-11; vt, ze = s.choose(s.data(B[0], B[1]), D, ci); s.choose = lambda dat, D, c, v=(vt, ze): v; v2, v1, _s = s.bound(*B)
        b, _, P, Ky, Ks = (float(z) for z in parts(C, np.array(ri), hi, ci, False)); Z = f(C.Z); th, t2 = 2*b*vt, Z*b*b*ze; V2 = P-th*D+t2*((R0/hi)**2-1); V1 = V2+((ri/r0)**2-1)*(Ky+(Ks+th)**2/(4*(Z*b*b+t2))); sz = abs(P)+abs(Ky)+1e-3
        e2 = max(e2, abs(float(v2)-V2)/sz); e1 = max(e1, abs(float(v1)/ci**2-V1)/sz); cnt += 1
print("2. n=%d, %d certificates: largest sup Psi (without theta, theta_2) at %d random points each, c1 > 1: %.2e; c1 = 1: largest sup Psi/((rho-1)^2+(b-1)^2+(c-1)^2): %.2e" % (n, len(certs), 2*N, top, near))
print("   polynomial forms of verify_certs6.py against the definitions: %d points, largest relative difference %.1e (V2), %.1e (V1)" % (cnt, e2, e1))
print("3. E Psi for isotropic bodies of revolution that are not solutions, b = Rp, D and s from the true support function; only pairs with r <= min rho and m3 v0+m5 E rho^(n+2) <= k0")
al, w = quad(n, 700); x, v = quad(n-1, 200); lo = 9.; pairs = 0; lo2 = 9.
for nm, F in norms.items():
    if nm.startswith("ellipsoid"): continue
    fun = lambda k: np.sum(w*F(np.cos(al)/k, np.sin(al))**(-n-2.)*(n*np.cos(al)**2-1)); k = brentq(fun, .2, 5); m = np.sum(w*F(np.cos(al)/k, np.sin(al))**(1.-n))**(1/(n-1)); R = lambda a: 1/F(np.cos(a)/k, np.sin(a))/m; e = 1e-6
    r = R(al); r1 = (R(al+e)-R(al-e))/(2*e); G = np.linspace(0, math.pi, 60001); X = np.stack([R(G)*np.cos(G), R(G)*np.sin(G)]); h = np.empty(len(al)); q1 = np.empty(len(al))
    for i, a in enumerate(al): u = np.array([math.cos(a), math.sin(a)]); pr = u@X; j = pr.argmax(); h[i] = pr[j]; q1[i] = (-X[0, j]*u[1]+X[1, j]*u[0])/pr[j]
    pf = lambda a: R(np.arccos(np.clip(np.sin(a)[:, None]*np.cos(x)[None, :], -1, 1)))**(n-1.); b = pf(al)@v; b1 = (pf(al+1e-4)@v-pf(al-1e-4)@v)/2e-4; D = 1-r/np.maximum(h, r); y = (r1/r)**2; s = r1/r*q1; E = lambda z: float(np.sum(w*z)); p = r**(n-1); v0, EW = E(r**n), E(r**(n+2.))
    for C in certs:
        if C.fl[2] > r.min() or C.ex[0]*v0+C.ex[1]*EW > C.ex[2]: continue
        g = [r**a-1. for a in C.a]; gd = [a*r**(a-1.)*r1 for a in C.a]; K = C.k; t = f(C.eta)*E((b-1)**2)-f(C.Z)*E(b1**2)+C.ex[2]-C.ex[0]*v0-C.ex[1]*EW; pairs += 1
        for i in range(K): t += 2*f(C.sig[i])*E((b-1)*g[i])+2*f(C.tau[i])*E(b1*gd[i])+sum(f(C.T0[i][j])*E(g[i]*g[j])+f(C.T1[i][j])*E(gd[i]*gd[j]) for j in range(K))
        t += sum(f(o)*E((g[0]-f(a)*g[1]+f(ka))**2) for a, ka, o in C.om)+sum(f(w_)*E((n-1)*np.maximum(f(z)-r, 0)/r-y*(r < f(z))) for z, w_ in C.hat)
        t += sum(f(w_)*E((n-1)*r**(a-1.)*D**m_+r**(a-1.)*((a*D**m_-m_*D**(m_-1)*(1-D))*y+m_*D**(m_-1)*(1-D)*s)) for a, m_, w_ in C.F)+sum(f(w_)*(1-C.fl[2]**(n-1))*E(r**C.a[i]-C.fl[2]**C.a[i]) for i, _, w_ in C.tr)
        lo = min(lo, t); lo2 = min(lo2, t) if C.tr else lo2
print("   %d pairs (body, certificate): smallest E Psi %.2e; smallest value for certificates with terms (i,t,q): %.2e" % (pairs, lo, lo2))
