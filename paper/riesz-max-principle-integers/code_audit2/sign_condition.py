# Curated by Paata Ivanisvili
# N047, paper audit 2: own check of Section 3 (written without looking at the target's programs).
# (A) pairs (n,d) with 0 < Theta_k(T;0,n) < pi for all k,T, compared with condition (1.2)
# (B) the weights of Step 3 in exact arithmetic  (C) the multiplier C_k by direct quadrature
# (D) random test of 0 < Theta_k < pi for 0 <= a < 1
import numpy as np
from fractions import Fraction as F
from scipy.special import loggamma, digamma, gamma
from scipy.integrate import quad

def gam(z, T):
    if z > 0: return loggamma(z + 1j*T).imag
    return loggamma(z + 1 + 1j*T).imag - np.angle(z + 1j*T)
def cond(n, d):
    m = min(n, d-n)
    return d <= 11 or m <= 3 or (m == 4 and d <= 15) or (m == 5 and d == 12)

# (A)
T = np.logspace(-4, 4, 4001)
def scan(DMAX, KMAX):
    G = np.array([gam(m/2, T) for m in range(-1, KMAX + DMAX + 3)])
    K = np.arange(KMAX + 1); bad = []; npairs = 0; lo = 9.; ok = []
    for d in range(4, DMAX + 1):
        for n in range(2, d//2 + 1):
            Th = G[K+n+1] + G[K+d-n+1] - G[K] - G[K+d+2]
            c0 = -(digamma(n/2) + digamma((d-n)/2) - digamma(-.5) - digamma((d+1)/2))
            good = Th.max() < np.pi and c0 > 0
            lo = min(lo, Th.min()); npairs += 1
            if good: ok.append((n, d))
            if good != cond(n, d): bad.append((n, d, Th.max() - np.pi, c0))
    print(f"(A) d<={DMAX}, k<={KMAX}: pairs n<=d/2: {npairs}, positive: {len(ok)}, mismatches with (1.2): {bad}, min Theta {lo:.2e}")
scan(80, 100); scan(300, 3)
for n, p in [(4,11),(5,7),(4,12),(5,8),(6,6)]:
    print("   (n,d-n) =", (n,p), " slope of pi-Theta_0 at T=0:", round(-(digamma(n/2)+digamma(p/2)-digamma(-.5)-digamma((n+p+1)/2)), 5))

# (B)
print("(B) (5,7),k=0:", F(2,7)+F(2,9)+F(2,11) > F(2,3), float(F(2,7)+F(2,9)+F(2,11)))
f = lambda s: F(s)
print("    (4,11),k=0:", F(1,7)+f("0.0795") >= F(2,9), f("0.0795")+f("0.0871") <= F(1,6), f("0.0871")+f("0.1987") >= F(2,7),
      f("0.1987")+f("0.0013") <= F(1,5), f("0.0013")+F(1,4)+f("0.1487") >= F(2,5), F(1,3)-f("0.1487") > f("0.1846"), f("0.1846")+F(1,2) > f("0.684"), F(1,2)+F(1,3)-f("0.1487") > F(2,3))
dfc = sum(F(1,i) - F(2,2*i+1) for i in range(2,6))*F(15,2)
print("    (4,11),k>=1: deficit*15/2 at z=0:", float(dfc), dfc < f("1.46"))

# (C)
def P(k, t, d): return [1., t, (d*t*t-1)/(d-1)][k]
def lam(k, r, d, s, a):
    e = s-1+2*a; S = 2*np.pi**((d-1)/2)/gamma((d-1)/2)
    g = lambda th: ((1-r)**2 + 4*r*np.sin(th/2)**2)**(-e/2)/e*P(k, np.cos(th), d)*np.sin(th)**(d-2)
    return S*(quad(g, 0, .1, limit=400, points=[abs(1-r)] if 0 < abs(1-r) < .1 else None)[0] + quad(g, .1, np.pi, limit=400)[0])
def Ck(k, b, d, s, a):
    A = d+1-s-2*a; e = s-1+2*a
    g = np.pi**(d/2)*gamma(A/2)/(e*gamma(e/2))
    return g*gamma((k+d+b-A)/2)*gamma((k-b)/2)/(gamma((k+A-b)/2)*gamma((k+d+b)/2))
def Iquad(k, b, d, s, a, r0=.1):
    # lam_k(r) = sum_j c_j r^(k+2j) near 0 and lam_k(1/r) = r^e lam_k(r), so only (0,1) is needed;
    # the part (0,r0) is integrated from the expansion (direct quadrature there only amplifies rounding errors)
    e = s-1+2*a
    rs = np.array([r0, r0/2, r0/4]); y = np.array([lam(k, r, d, s, a) for r in rs])
    c = np.linalg.solve(np.array([[r**(k+2*j) for j in range(3)] for r in rs]), y)
    def part(q):
        return sum(c[j]*r0**(k+2*j+q)/(k+2*j+q) for j in range(3)) + sum(
            quad(lambda r: r**(q-1)*lam(k, r, d, s, a), u, v, limit=400)[0] for u, v in [(r0,.5),(.5,.9),(.9,1)])
    return part(-b) + part(b+e)
for k, b, d, s, a in [(0,-.5,5,2.,.3),(1,.7,5,2.,.3),(2,.7,5,2.,.3),(2,-.4,6,3.,.2),(1,.5,6,2.1,.5),(2,1.05,7,3.,-.05)]:
    I, C = Iquad(k,b,d,s,a), Ck(k,b,d,s,a)
    print(f"(C) k={k} beta={b} d={d} s={s} a={a}: quadrature {I:.8f}, formula {C:.8f}, relative difference {abs(I/C-1):.1e}")

# (D)
rng = np.random.default_rng(1); worst = [9., 9.]; N = 0
pairs = [(n, d) for d in range(4, 41) for n in range(2, d-1) if cond(n, d)]
for _ in range(60000):
    n, d = pairs[rng.integers(len(pairs))]; k = int(rng.integers(0, 8)); a = rng.random()*.999; t = 10**rng.uniform(-3, 3)
    th = gam((k+n+a)/2,t)+gam((k+d-n-a)/2,t)-gam((k-1+a)/2,t)-gam((k+d+1-a)/2,t)
    worst = [min(worst[0], th/min(1,t)*max(1,t)), min(worst[1], (np.pi-th)/min(1,t))]; N += 1
print(f"(D) {N} random points: min scaled Theta {worst[0]:.3e}, min scaled pi-Theta {worst[1]:.3e}")
