# Curated by Paata Ivanisvili
# Second paper audit: independent numerical checks of formulas in Sections 3-6 (mpmath, numpy).
#   nice -n 10 python3 check_lemmas.py > check_lemmas.txt
import random
import numpy as np
from mpmath import mp, mpf, polyroots, sqrt, log, nint, floor, e
mp.dps = 90
random.seed(3)
d = lambda x: log(2)/log(x)
s = lambda x, n=9: mp.nstr(x, n)

def pisot(P):
    """largest root, check that the others are inside the circle, Lambda by partial fractions"""
    r = polyroots(P, maxsteps=2000, extraprec=600); t = max(r, key=abs); o = [z for z in r if z != t]
    assert abs(t.imag) < mpf(10)**-50 and t.real > 1 and all(abs(z) < 1 for z in o)
    dP = lambda x: sum((len(P)-1-i)*P[i]*x**(len(P)-2-i) for i in range(len(P)-1))
    t = t.real; L = 1/dP(t).real/(t-1) + sum(abs(sum(z**n/dP(z) for z in o)) for n in range(400))
    return t, L

print("1. Lambda(theta) for the numbers of Corollary 5 and of the remarks")
for name, P in (("3+sqrt13)/2", [1,-3,-1]), ("2+sqrt5", [1,-4,-1]), ("1+sqrt2", [1,-2,-1]), ("(3+sqrt5)/2", [1,-3,1]), ("3+sqrt5", [1,-6,4])):
    t, L = pisot(P); print("   %-12s %s  Lambda %s" % (name, s(t), s(L)))
for D in (2, 3, 5, 9):
    a, b, c = pisot([1,-5]+[0]*(D-2)+[1]), pisot([1,-5]+[0]*(D-2)+[-1]), pisot([1,-4]+[0]*(D-2)+[1])
    print("   D=%d: alpha+ %s (%s), alpha- %s (%s), beta %s (%s); d sums %s %s %s" % ((D,) + tuple(s(x, 7) for x in (*a, *b, *c, d(3)+d(a[0]), d(3)+d(b[0]), d(4)+d(c[0])))))
c = (2+sqrt(5))/(2*sqrt(5)); t = 3+sqrt(5)
print("   Remark 3.4: sum over n of ||c theta^n|| = %s, 1/sqrt5 = %s" % (s(sum(abs(c*t**n-nint(c*t**n)) for n in range(-120, 60))), s(1/sqrt(5))))
print("   Remark 3.5: largest q with d(1+sqrt2)+d(q)>1:", max(q for q in range(3, 60) if d(1+sqrt(2))+d(q) > 1))

print("2. Theorem 4(i): t_k D(lambda) modulo 1 for 1/a=(3+sqrt13)/2, 1/b=2+sqrt5 at a resonance t_k lambda = s_l")
A, B = (3+sqrt(13))/2, 2+sqrt(5); a, b = 1/A, 1/B; ca, cb = 1/sqrt(13), 1/sqrt(20)
g = lambda c, t, n: c*t**n - nint(c*t**n)
def J(c, t): v = [g(c, t, n) for n in range(-60, 60)]; return -sum(-x for x in v if x < 0), sum(x for x in v if x > 0)
(l1, r1), (l2, r2) = J(ca, A), J(cb, B); print("   |J_1|+|J_2| =", s(r1-l1+r2-l2))
for k, l in ((9, 8), (18, 15), (30, 25)):
    tk = ca*A**k/(1-a); sl = cb*B**l/(1-b); lam = sl/tk; worst = mpf(-1)
    for _ in range(400):
        x = (1-a)*sum(random.getrandbits(1)*a**j for j in range(90)); y = (1-b)*sum(random.getrandbits(1)*b**j for j in range(80))
        z = tk*(x+lam*y); w = z-(l1+l2); w -= floor(w); worst = max(worst, w)
    print("   k=%d l=%d lambda=%s: 400 random points lie in J_1+J_2+Z (largest position %s <= %s)" % (k, l, s(lam, 6), s(worst, 6), s(r1-l1+r2-l2, 6)))

print("3. Remark 4.3")
rho, _ = pisot([1,-2,-1,-2]); th = (3+sqrt(17))/2
print("   1/theta = %s, 1/rho = %s, (theta-2)(rho-2) = %s" % (s(1/th, 12), s(1/rho, 12), s((th-2)*(rho-2))))
print("   1/theta_n, n=6..12:", " ".join(s(1/pisot([1,-3,-2]+[0]*(n-1)+[1])[0], 11) for n in range(6, 13)))

print("4. Section 5: constants")
h = lambda k: (1+log(5*4*mpf(5)**k)+3*log(4*mpf(5)**k+1))/(5*4*mpf(5)**k)
print("   h_1 = %s, log(2.07)/2 = %s, gamma = 625/2.07^20 = %s, 1/3000 = %s" % (s(h(1)), s(log(mpf('2.07'))/2), s(625/mpf('2.07')**20), s(mpf(1)/3000)))
print("   M < %s, b > %s" % (s(e**(log(2)/(1-d(mpf('2.17'))))), s(e**(-log(2)/(1-d(mpf('2.17'))/2)))))
bad = 0
for _ in range(3000):
    k = random.choice((1, 2, 3)); be = mpf(random.uniform(2.07, 2.17))**k; t = mpf(random.uniform(1, float(be))); n = random.randrange(0, 40)
    m = [nint(t*be**i) for i in (n, n+1, n+2)]; ep = [abs(t*be**(n+i)-m[i]) for i in range(3)]
    bad += abs(m[2]-m[1]**2/m[0]) > 4*be**2*max(ep) or abs(be-m[1]/m[0]) > mpf(3)/4*(be+1)*be**(-n) or m[1] > 2*be*m[0]
print("   (5.2) at 3000 random points, failures:", bad)

print("5. Lemma 6.1: integral over [-R,R] of |mu^|^2 against 2 r R^(1-d)")
for r in (3, 4, 5, 6):
    row = []
    for R in (1, 10, 100, 1000):
        x = np.linspace(0, R, 400001); f = np.ones_like(x)
        for j in range(60): f *= np.cos(np.pi*(1-1/r)*r**(-float(j))*x)**2
        row.append("%.3f<=%.2f" % (2*np.trapezoid(f, x), 2*r*R**(1-np.log(2)/np.log(r))))
    print("   r=%d:" % r, "  ".join(row))

print("6. Invariance of the null scalings: level sets of C_{1/3}+lambda C_{1/4}; the ratios must lie in the intervals given by the inclusions")
def meas(a, b, lam, eps):
    def pts(q, top):
        p = np.zeros(1); w = 1.0
        while w*top > eps: p = np.concatenate([p, p+(1-q)*w]); w *= q
        return p, w
    p, u = pts(a, 1.0); q, v = pts(b, lam); z = np.sort((p[:, None]+lam*q[None, :]).ravel()); L = u+lam*v
    return np.minimum(np.diff(z), L).sum()+L
for lam in (1.0, 2/3, 1.3):
    f = lambda x: meas(1/3, 1/4, x, 2e-4*max(1, x)); v = [f(lam), f(lam/4), f(3*lam), f(lam/3), f(4*lam)]
    print("   lambda=%.4f: |D|~%.3f, |D(b lam)|/|D| %.3f (1/2..1), |D(lam/a)|/|D| %.3f (3/2..3), |D(a lam)|/|D| %.3f (1/3..2/3), |D(lam/b)|/|D| %.3f (1..2)" % (lam, v[0], v[1]/v[0], v[2]/v[0], v[3]/v[0], v[4]/v[0]))
