# Curated by Paata Ivanisvili
# Blind reconstruction A4.  Numerical checks of the facts on the hard sphere gain term that the report uses (evidence only).
# Pair (v1,v2): c = (v1+v2)/2, R = |v1-v2|/2, v' uniform on the sphere S(c,R); mu = |v1-v2| * law(v').  First coordinate = xi.
# (1) Archimedes: mu{xi' in I} = |I n [c_xi-R, c_xi+R]|.   (2) mu(B(0,u)) <= C u^2/R, and mu(B(0,u)) = 0 unless ||c|-R| < u.
# (3) Lam(t) = int_{|xi|<=th|v|} exp(-a|v|t/|xi|) dmu/|xi| <= C (1+log_+(1/t))^2 exp(-a t/(2 th)), uniformly over all pairs; Lam' = int_{|xi|>th|v|} dmu/|xi| <= C(th).
# (4) Povzner: |v1-v2| (E[|v'|^q+|v'_*|^q] - |v1|^q - |v2|^q) <= -g_q (|v1|+|v2|)^(q+1) + C (|v1|+|v2|)^(q) min(|v1|,|v2|)-type terms.
# usage: python3 collision_kernels.py
import numpy as np
rng = np.random.default_rng(1)
def sphere(N): z = rng.uniform(-1, 1, N); p = rng.uniform(0, 2*np.pi, N); r = np.sqrt(1-z*z); return np.stack([z, r*np.cos(p), r*np.sin(p)], 1)
def grid(nx, npn):
    """nodes for int dxi dphi/(2 pi) over the sphere, refined later through the substitution xi = c_xi + R x"""
    x, w = np.polynomial.legendre.leggauss(nx); p = 2*np.pi*(np.arange(npn)+.5)/npn; return x, w, p
S = sphere(400000); e = 0
for _ in range(20):
    v1, v2 = rng.normal(size=(2, 3))*np.exp(rng.normal(size=(2, 1))); c, R = (v1+v2)/2, np.linalg.norm(v1-v2)/2; a = c[0]+R*rng.uniform(-1.3, .5); b = a+R*rng.uniform(.1, 1.5); x = c[0]+R*S[:, 0]
    e = max(e, abs(2*R*np.mean((x > a)&(x < b))-max(0, min(b, c[0]+R)-max(a, c[0]-R)))/R)
print("(1) largest relative error of Archimedes' formula (Monte Carlo, 4e5 points): %.4f" % e)
m = 0
for _ in range(4000):
    k = rng.normal(size=3); k /= np.linalg.norm(k); R = 1.0; d = 1+rng.normal()*10**rng.uniform(-3, 0); c = abs(d); u = 10**rng.uniform(-3, .5)
    lo = abs(c-R); area = 0 if u <= lo else min(np.pi*(u*u-(c-R)**2)*R/max(c, 1e-12), 4*np.pi*R*R); m = max(m, area/(2*np.pi*R)/(u*u/R))         # exact area of S(c,R) n B(0,u)
print("(2) sup of mu(B(0,u)) R/u^2 over 4000 pairs: %.3f" % m)
def Lam(v1, v2, t, a, th, cone=True):
    c, R = (v1+v2)/2, np.linalg.norm(v1-v2)/2; cp = np.hypot(c[1], c[2]); lo, hi = c[0]-R, c[0]+R; tot = 0.0; p = np.pi*(np.arange(400)+.5)/400
    for s in (1, -1):                                                        # xi = s e^y : dxi/|xi| = dy
        L, H = (max(lo, 0), hi) if s == 1 else (max(-hi, 0), -lo)
        if H <= 0 or H <= L: continue
        y0 = np.log(max(L, H*1e-9)); y = y0+(np.log(H)-y0)*(np.arange(1500)+.5)/1500; xi = s*np.exp(y); r = np.sqrt(np.maximum(R*R-(xi-c[0])**2, 0)); V = np.sqrt(xi[:, None]**2+cp*cp+r[:, None]**2+2*cp*r[:, None]*np.cos(p)[None]); q = np.abs(xi)[:, None]/V
        f = np.where(q <= th, np.exp(-a*t/np.maximum(q, 1e-300)), 0) if cone else (q > th)*1.0; tot += np.mean(f, 1).sum()*(np.log(H)-y0)/1500
    return tot
a = .4; print("(3) sup over 300 random pairs (including tangent spheres through 0 and very different speeds) of Lam(t)/((1+log+(1/t))^2 e^{-at/(2th)})")
pairs = []
for i in range(300):
    v1, v2 = rng.normal(size=(2, 3))*10**rng.uniform(-3, 2, size=(2, 1))
    if i % 3 == 0: v1[0] = abs(v1[0]); n = rng.normal(size=3)*np.array([1, 10**rng.uniform(-3, 0), 10**rng.uniform(-3, 0)]); v2 = v1-2*np.dot(v1, n)/np.dot(n, n)*n*(1+rng.normal()*1e-3) if i % 2 else 1e-3*v2-v1*0   # pole near 0
    pairs.append((v1, v2))
for th in (.1, .01):
    print("   theta = %.2f :" % th, "  ".join("t=%.0e: %.3f" % (t, max(Lam(v1, v2, t, a, th) for v1, v2 in pairs)/((1+max(np.log(1/t), 0))**2*np.exp(-a*t/(2*th)))) for t in (1e-6, 1e-4, 1e-2, .1, .5)), "| sup Lam' = %.2f" % max(Lam(v1, v2, 0, a, th, False) for v1, v2 in pairs))
print("(4) Povzner constants: sup of [E(|v'|^q+|v'_*|^q) - |v1|^q-|v2|^q]/(|v1|^2+|v2|^2)^(q/2) when |v2| <= lam |v1|")
for q in (2.5, 3., 4.):
    row = []
    for lam in (0., .01, .05, .1, .2):
        g = -np.inf
        for _ in range(200):
            v1 = sphere(1)[0]; v2 = lam*sphere(1)[0]*rng.uniform(0, 1); c, R = (v1+v2)/2, np.linalg.norm(v1-v2)/2; T = S[:40000]; A = np.linalg.norm(c+R*T, axis=1); B = np.linalg.norm(c-R*T, axis=1); g = max(g, (np.mean(A**q+B**q)-1-np.linalg.norm(v2)**q)/(1+np.dot(v2, v2))**(q/2))
        row.append("lam=%.2f: %+.4f" % (lam, g))
    print("   q = %.1f :" % q, "  ".join(row))
