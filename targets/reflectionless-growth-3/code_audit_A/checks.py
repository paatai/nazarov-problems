# Curated by Paata Ivanisvili
"""Small independent tests (evidence only; nothing in the audits depends on them).
 1. formula (4) of [A], Lemma 6, against difference quotients, for random configurations and random velocities;
 2. signs in [A], Lemma 6(i), Lemma 7, and in [A2], Lemma 1: monotone solutions of the two linear systems, for matrices Q of random configurations;
 3. fields of t_+^sigma for the kernel sign(t)|t|^(-1-beta): difference of the renormalized fields at two points; it vanishes at sigma=(1+beta)/2;
 4. N(R)/R^(1+beta/2) at R=p_(j+1)/2 for the weights w_j=2^(2^j)."""
import warnings; warnings.filterwarnings("ignore")
import numpy as np
from math import gamma
from gaps import solve
rng = np.random.default_rng(11)

def force(z, w, b):
    D = z[:, None]-z[None, :]; np.fill_diagonal(D, 1.0); K = np.sign(D)*np.abs(D)**(-b); np.fill_diagonal(K, 0.0)
    return K@w
def Qmat(z, w, b):
    m = len(z)-1; g = np.diff(z); a = lambda t: b*t**(-1-b); A = np.zeros((m, m+1)); Q = np.zeros((m, m))
    for i in range(m):
        for j in range(m+1):
            if j > i+1: A[i, j] = (a(z[j]-z[i+1])-a(z[j]-z[i]))/g[i]
            if j < i: A[i, j] = (a(z[i]-z[j])-a(z[i+1]-z[j]))/g[i]
        for l in range(m):
            if l > i: Q[i, l] = g[l]*np.sum(w[l+1:]*A[i, l+1:])
            if l < i: Q[i, l] = g[l]*np.sum(w[:l+1]*A[i, :l+1])
    return Q, g

err = 0.0; bad6 = bad7 = bad1 = 0
for t in range(200):
    b = rng.uniform(.05, .95); m = rng.integers(4, 12); w = np.exp(rng.uniform(-3, 3, m+1)); g = np.exp(rng.uniform(-1.5, 1.5, m))
    z = np.r_[0, np.cumsum(g)]; Q, g = Qmat(z, w, b); rho = rng.normal(size=m); h = 1e-6
    f = lambda s: np.diff(force(np.r_[0, np.cumsum(g*(1+s*rho))], w, b))
    num = (f(h)-f(-h))/(2*h); F = np.diff(force(z, w, b))
    ex = -g*(Q.sum(1)*rho-Q@rho)-b*F*rho
    err = max(err, np.max(np.abs(num-ex))/np.max(np.abs(ex)))
    for i in range(m-1):
        bad6 += np.sum(Q[i, i+2:] > Q[i+1, i+2:]*(1+1e-12))+np.sum(Q[i, :i] < Q[i+1, :i]*(1-1e-12))
    n = rng.integers(2, m); R = Q[:n, n:].sum(1); Q1 = Q[:n, :n]
    phi = np.linalg.solve(np.diag(Q1.sum(1)+R+rng.exponential())-Q1, np.ones(n)); bad7 += np.any(np.diff(phi) > 1e-12) or phi[-1] <= 0
    a = rng.integers(1, m-1); c = rng.integers(a+1, m); I = slice(a, c); Lam = Q[I, :a].sum(1); R = Q[I, c:].sum(1); Q2 = Q[I, I]
    r = np.linalg.solve(np.diag(Q2.sum(1)+Lam+R)-Q2, Lam); bad1 += np.any(np.diff(r) > 1e-12) or r[0] > 1+1e-12 or r[-1] < -1e-12
print("1. formula (4): largest relative error of 200 tests %.1e" % err)
print("2. violations: Lemma 6(i) %d, Lemma 7 %d, [A2] Lemma 1 %d" % (bad6, bad7, bad1))

print("3. (field at x) - (field at 1) = (x^(sigma-beta)-1) C(sigma), C = Gamma(-beta)[Gamma(sigma+1)/Gamma(sigma+1-beta)-Gamma(beta-sigma)/Gamma(-sigma)]")
def fd(b, s, x, n=400000):
    """difference of principal values at x and 1, midpoint rule after the substitutions u = x(1 -+ v) near the singular points"""
    def near(y):                               # p.v. over (y/2,3y/2): odd part, substitution v = r^(1/(1-b))
        r = (np.arange(n)+.5)/n*(.5*y)**(1-b); v = r**(1/(1-b)); return np.mean(((y-v)**s-(y+v)**s)*v**(-1-b)*v**b/(1-b))*(.5*y)**(1-b)
    lx = lambda u, y: np.where(np.abs(u-y) > .5*y, np.sign(y-u)*np.abs(y-u)**(-1-b), 0.0)
    L = 1e9; brk = sorted({0., .5, 1.5, .5*x, 1.5*x}); tot = near(x)-near(1.0)
    for p, q in zip(brk[:-1], brk[1:]):
        u = p+(np.arange(n//4)+.5)/(n//4)*(q-p); tot += np.mean(u**s*(lx(u, x)-lx(u, 1.0)))*(q-p)
    p = brk[-1]; e = np.log(p)+(np.arange(n)+.5)/n*(np.log(L)-np.log(p)); u = np.exp(e)
    d = -(u-x)**(-1-b)*(-np.expm1((-1-b)*(np.log1p(-1/u)-np.log1p(-x/u))))
    return tot+np.mean(u**(1+s)*d)*(np.log(L)-np.log(p))
for b in (.3, .6):
    for s in ((1+b)/2-.1, (1+b)/2, (1+b)/2+.1):
        x = 2.5; C = gamma(-b)*(gamma(s+1)/gamma(s+1-b)-gamma(b-s)/gamma(-s))
        print("   beta=%.1f sigma=%.2f  numerical %+.5f   formula %+.5f" % (b, s, fd(b, s, x), (x**(s-b)-1)*C))

print("4. w_j=2^(2^j): N(R)/R^(1+beta/2) at R=p_(j+1)/2, j=0..5 (first two points at 0 and 1)")
for b in (.3, .6, .9):
    w = 2.0**(2.0**np.arange(8)); g, r = solve(w, b, tol=1e-10); p = np.r_[0, np.cumsum(g)]/g[0]
    print("   beta=%.1f  " % b, " ".join("%.2e" % (np.sum(w[:j+1])/(p[j+1]/2)**(1+b/2)) for j in range(6)), "  residual %.0e" % r)
