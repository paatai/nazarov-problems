# Independent floating-point checks of Section 2 and of the explicit constants (evidence only; the proofs were checked by hand).
from math import pi, sqrt, tan, sin, asin, e, log, ceil
import numpy as np

# --- 1. bounds (e:mu): mu_k(R) <= 3R, mu_k(R) >= R/16 for 20(k+1)/N <= R <= 1.  v^2 = c P_n^k(cos t)^2 sin t, integral over [0,pi] = 1.
def mu(n, k, G=24001):
    t = np.linspace(0, pi / 2, G)[1:]; x, s = np.cos(t), np.sin(t)
    a, b, lg = np.zeros_like(t), np.ones_like(t), k * np.log(s)
    for l in range(k, n):
        a, b = b, ((2 * l + 1) * x * b - (l + k) * a) / (l - k + 1)
        if l % 30 == 0:
            c = np.maximum(np.maximum(np.abs(a), np.abs(b)), 1e-300); a, b, lg = a / c, b / c, lg + np.log(c)
    L = 2 * (np.log(np.abs(b) + 1e-300) + lg) + np.log(s); w = np.exp(L - L.max())
    t, w = np.r_[0, t], np.r_[0, w]
    I = np.r_[0, np.cumsum((w[1:] + w[:-1]) / 2 * np.diff(t))]
    return t, I / (2 * I[-1])
lo, hi = [], []
for n in (1, 2, 3, 5, 10, 30, 100, 300, 800):
    N = n + .5
    for k in sorted({0, 1, 2, 3, n // 40, n // 20, n // 4, n // 2, n - 1, n} & set(range(n + 1))):
        t, m = mu(n, k)
        hi.append(((m[1:] / t[1:]).max(), n, k))
        R0 = 20 * (k + 1) / N
        if R0 <= 1:
            q = (t >= R0) & (t <= 1); lo.append(((m[q] / t[q]).min(), n, k))
print('mu_k(R)/R: largest value for 0 < R <= pi/2: %.3f (n=%d, k=%d), claimed <= 3 (trivial for R >= 1/3); smallest value for 20(k+1)/N <= R <= 1: %.3f (n=%d, k=%d), claimed >= 1/16' % (max(hi) + min(lo)))

# --- 2. tail in (d): 2 sum_{k>m} (n-k)!/(n+k)! P_n^k(cos t)^2 <= exp(-2m) for m >= 15 n rho, t <= 2 rho
from scipy.special import gammaln
def tail(n, m, th):
    tot = -np.inf
    for k in range(m + 1, n + 1):
        x, s = np.cos(th), np.sin(th); a, b, lg = 0., 1., k * np.log(s) + gammaln(2 * k + 1) - k * log(2) - gammaln(k + 1)
        for l in range(k, n):
            a, b = b, ((2 * l + 1) * x * b - (l + k) * a) / (l - k + 1); c = max(abs(a), abs(b)); a, b, lg = a / c, b / c, lg + log(c)
        tot = np.logaddexp(tot, log(2) + gammaln(n - k + 1) - gammaln(n + k + 1) + 2 * (lg + log(abs(b) + 1e-300)))
    return tot
print('log(tail)+2m (must be <= 0):', [(n, m, round(float(tail(n, m, 2 * m / (15 * n)) + 2 * m), 1)) for n, m in ((40, 15), (80, 15), (80, 40), (150, 60))])

# --- 3. constants in the proofs
th1 = pi / 20
print('k>=1: (4/3)tan(1) = %.3f <= 3; 1/2/(tan th1+2pi/3) = %.4f >= 0.22; 3/4(1-pi/20)-1/(20 sqrt3) = %.4f >= 0.6; 0.6*0.22/2 = %.4f >= 1/16 = %.4f' % (4 / 3 * tan(1), .5 / (tan(th1) + 2 * pi / 3), .75 * (1 - pi / 20) - 1 / (20 * sqrt(3)), .066, 1 / 16))
print('k=0: 1+pi^2/16 = %.4f <= 1.62; sqrt(1.62)/2 = %.4f <= 0.64; n=2: (pi/2-2.28/2.5)/3.24 = %.4f >= 0.2; 1-2.28/20 = %.3f >= 0.88; 0.88/(3.24 pi) = %.4f >= 1/16' % (1 + pi ** 2 / 16, sqrt(1.62) / 2, (pi / 2 - 2.28 / 2.5) / 3.24, 1 - 2.28 / 20, .88 / 3.24 / pi))
print('(d): 2e/15 = %.4f <= 1/e = %.4f; 2 e^-2/(1-e^-2) = %.3f <= 1' % (2 * e / 15, 1 / e, 2 * e ** -2 / (1 - e ** -2)))
ta = np.linspace(1.0001, 200, 400001); M = np.ceil(2 * pi * (2 * ta + 2))
print('four arcs: max m/tau = %.3f <= 26.2; max m/(30 tau) = %.4f <= 0.88; min 0.12 tau*300/(1+m) = %.3f >= 1' % ((M / ta).max(), (M / 30 / ta).max(), (36 * ta / (1 + M)).min()))
print('circuits: 7/8-1/16 = 13/16; (12/13)(13/16)-1/4 = %.3f = 1/2' % (12 / 13 * 13 / 16 - 1 / 4))

# --- 4. barrier: consecutive extrema of v (k=0) in [R/N,(R+4pi)/N] have opposite signs and P_n(cos t)^2 R >= c
worst = 1e9
from scipy.special import eval_legendre
for n in (50, 200, 1000):
    N = n + .5
    for R in np.geomspace(1, n / 20, 12):
        t = np.linspace(R / N, (R + 4 * pi) / N, 4001); p = eval_legendre(n, np.cos(t)); z = np.nonzero(p[:-1] * p[1:] < 0)[0]
        assert len(z) >= 4, (n, R, len(z))
        ext = [np.abs(p[z[i]:z[i + 1] + 1]).max() for i in range(len(z) - 1)]; worst = min(worst, R * min(ext) ** 2)
print('barrier: at least 4 zeros in each window; min of R*max|P_n|^2 between consecutive zeros = %.4f; claimed >= 1/(1.62 pi (1+4 pi)) = %.4f' % (worst, 1 / (1.62 * pi * (1 + 4 * pi))))
# --- 5. exponents in Section 1: beta + x(1-beta) at beta = x/(2+x) is 3x/(2+x)
print('exponents:', max(abs(x / (2 + x) + x * (1 - x / (2 + x)) - 3 * x / (2 + x)) for x in np.linspace(.01, 3, 50)) < 1e-12)
