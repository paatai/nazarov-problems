# Curated by Paata Ivanisvili
# Hostile audit A, target semi-one-sided-2 (N134): checks for Section 4 (Theorem 4).
# (a) Lemma 4.1: the weights w1(x)=x sum_{x/2<m<x} m^-2 <= 2 and w2(x)=sum_{x/2<m<x} 1/m <= 1 (exact rational suprema on the
#     intervals (M,M+1), where w1 is increasing and w2 is constant on the two halves);
# (b) Lemma 4.2: the periodization g(t)=w^{-1/2} sum_k f_E((t+k)/w): hat g(m)=w^{1/2} hat f_E(m w), |{g!=0}|<=delta,
#     E||g||^2<=5/2, E X<=4 eta, E #M<=2a|Sigma|/delta, the smallness of h on F, and the final factor (20a/delta)^{1/2};
#     test function: a sum of modulated Gaussians, E and Sigma unions of intervals.
# (c) the exponent count of Theorem 4 with C_Q slightly above 16 log C/(delta theta).
import numpy as np
from fractions import Fraction as Fr
from math import erf, sqrt, pi, log

m1 = m2 = 0
for M in range(1, 400):
    for half in (0, 1):                                     # x in (M,M+1/2) or (M+1/2,M+1): the set of m with x/2<m<x is constant
        lo, hi = Fr(2*M+half, 2), Fr(2*M+half+1, 2)
        ms = [m for m in range(1, M+1) if m >= hi/2 or (m > lo/2 and m >= hi/2)]
        ms = [m for m in range(1, M+1) if 2*m >= hi]         # x/2<m for all x<hi
        # safety: the same set at the midpoint
        mid = (lo+hi)/2
        assert ms == [m for m in range(1, M+1) if mid/2 < m < mid]
        w2 = sum(Fr(1, m) for m in ms); w1 = hi*sum(Fr(1, m*m) for m in ms)
        m1 = max(m1, w1); m2 = max(m2, w2)
print('(a) sup w1 =', m1, ', sup w2 =', m2, ' over x<400')

rng = np.random.default_rng(3)
# f = c * sum_j e(l_j x) exp(-pi (x-s_j)^2 / b_j^2): f_hat explicit
def make():
    q = rng.integers(1, 4)
    return [(rng.uniform(-3, 3), rng.uniform(-3, 3), rng.uniform(.4, 1.5), rng.normal()+1j*rng.normal()) for _ in range(q)]
def f(p, x):   return sum(c*np.exp(2j*pi*l*x-pi*(x-s)**2/b**2) for l, s, b, c in p)
def fh(p, y):  return sum(c*b*np.exp(-2j*pi*(y-l)*s-pi*b*b*(y-l)**2) for l, s, b, c in p)
X = np.linspace(-14, 14, 56001); dx = X[1]-X[0]
bad = 0
for test in range(12):
    p = make(); nf = sqrt((np.abs(f(p, X))**2).sum()*dx); p = [(l, s, b, c/nf) for l, s, b, c in p]
    fx = f(p, X); fy = fh(p, X)
    # E: superlevel set of |f| of measure a0 with random holes; Sigma: superlevel set of |f_hat| on the left half-line
    a0 = rng.uniform(1, 4); thr = np.sort(np.abs(fx))[::-1][int(a0/dx)]
    E = (np.abs(fx) > thr) & ~((np.sin(37*X) > .97)); a = E.sum()*dx
    b0 = rng.uniform(.3, 2); neg = X < 0; v = np.where(neg, np.abs(fy), 0); thr2 = np.sort(v)[::-1][int(b0/dx)]
    S = neg & (v > thr2); sig = S.sum()*dx
    eta = (np.abs(fx[~E])**2).sum()*dx+(np.abs(fy[neg & ~S])**2).sum()*dx
    delta = rng.choice([.5, .2, .05])
    fE = fx*E
    def fEh(y): return np.array([(fE*np.exp(-2j*pi*t*X)).sum()*dx for t in np.atleast_1d(y)])
    eps = delta/(2*a); mmax = int(14/eps)+1
    tot = []; XX = []; NN = []
    ms = np.concatenate([np.arange(-mmax, 0), np.arange(1, mmax+1)])
    grid = np.linspace(-14, 14, 5601); FH = fEh(grid)           # tabulate |f_E^| (smooth, linear interpolation)
    A2 = np.abs(FH)**2; z0 = abs(fEh(0.)[0])**2
    for _ in range(300):
        w = eps*rng.uniform(1, 2); y = ms*w; ok = np.abs(y) < 14
        g2 = w*np.where(ok, np.interp(y, grid, A2), 0)
        inS = np.interp(y, X, S.astype(float)) > .5
        tot.append(w*z0+g2.sum()); XX.append(g2[(ms < 0) & ~inS].sum()); NN.append(((ms < 0) & inS).sum())
    r1, r2, r3 = np.mean(tot), np.mean(XX)/(4*eta), np.mean(NN)/(2*a*sig/delta)
    meas = 2*eps*a
    okk = r1 <= 2.5+.05 and r2 <= 1.02 and r3 <= 1.02 and meas <= delta+1e-9 and z0 <= a
    bad += (not okk)
    print('  a=%.2f |Sigma|=%.2f eta=%.1e delta=%.2f : E||g||^2=%.2f (<=2.5), EX/(4eta)=%.2f, E#M/(2a|S|/delta)=%.2f, |f_E^(0)|^2/a=%.2f' % (a, sig, eta, delta, r1, r2, r3, z0/a))
print('(b) failures:', bad)

# direct check of hat g(m)=w^{1/2} hat f_E(m w) for one example, by quadrature on the circle
w = .137; a = 2.; kk = np.arange(-6, 7); t = (np.arange(20000)+.5)/20000
fE1 = lambda x: np.where((x > -1) & (x < 1), np.exp(-x)*np.exp(2j*pi*1.3*x), 0)
g = sum(fE1((t+k)/w) for k in kk)/sqrt(w)
for m in (0, -3, 5):
    lhs = (g*np.exp(-2j*pi*m*t)).mean(); z = -1+2j*pi*(1.3-m*w); rhs = sqrt(w)*(np.exp(z)-np.exp(-z))/z
    print('    m=%d: hat g(m)=%.6f%+.6fi, w^(1/2) hat f_E(m w)=%.6f%+.6fi' % (m, lhs.real, lhs.imag, rhs.real, rhs.imag))
print('(c) exponent of a_k b_k for C_Q=(1+q)*16 log C/(delta theta): 8 log C/delta-(theta/2)C_Q = -8 q log C/delta < 0 for q>0')
