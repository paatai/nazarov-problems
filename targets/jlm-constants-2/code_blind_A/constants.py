# Deterministic checks of the constants in Theorems 1 and 2.
#  (a) Z_p = int (psi(p)-psi(x))_+ dx  versus  |int_p^q x log x dx|, Z_0 = e^2/4
#  (b) Z_{1+d} < Z_{1-d} for 0<d<1, and Z_{1+-d}/d^3 -> 2/3
#  (c) S_r(N) = sum_k (log b_k^2 - log b_N^2)_+ , b_k^2 = r^{2k}/k! :
#      S_r(N)/r^{3a-2} -> (2/3) d^3 for N = r^2 +- d r^a,  S_r(N)/r^4 -> Z_p for N = p r^2
import numpy as np
from mpmath import mp, mpf, quad, log, e, lambertw, exp
from scipy.special import gammaln

mp.dps = 30


def psi(x):
    x = mpf(x)
    return mpf(1) if x == 0 else x * log(x) - x + 1


def q_of(p):
    p = mpf(p)
    if p == 0:
        return e
    if p >= e:
        return mpf(0)
    c = p * (log(p) - 1)  # solve q(log q - 1) = c : q = exp(1+W(c/e))
    return exp(1 + lambertw(c / e, 0 if p < 1 else -1).real)


def Z_int(p):
    p = mpf(p)
    q = q_of(p)
    a, b = (p, q) if p < q else (q, p)
    pts = [a, 1, b] if a < 1 < b else [a, b]
    return quad(lambda x: psi(p) - psi(x), pts)


def Z_closed(p):
    p = mpf(p)
    q = q_of(p)
    G = lambda x: mpf(0) if x == 0 else x * x / 2 * log(x) - x * x / 4
    return abs(G(q) - G(p))


print("(a)  p        q(p)          Z_p (definition)      Z_p (|int x log x|)")
for p in ["0", "0.1", "0.5", "0.9", "1.1", "1.5", "2", "2.7", "3", "5"]:
    p = mpf(p)
    print("   %5.2f  %12.8f  %20.14f  %20.14f" % (p, q_of(p), Z_int(p), Z_closed(p)))
print("   e^2/4 = %.14f" % (e**2 / 4))

print("(b)  d      Z_{1-d}        Z_{1+d}       Z_{1-d}/d^3    Z_{1+d}/d^3")
for d in ["0.001", "0.01", "0.1", "0.3", "0.5", "0.7", "0.9", "0.99", "0.999999"]:
    d = mpf(d)
    zm, zp = Z_closed(1 - d), Z_closed(1 + d)
    assert zp < zm
    print("   %8.6f  %12.8f  %12.8f  %12.8f  %12.8f" % (d, zm, zp, zm / d**3, zp / d**3))
ds = np.linspace(0.001, 0.9999, 2000)
assert all(Z_closed(1 + mpf(float(d))) < Z_closed(1 - mpf(float(d))) for d in ds)
print("   Z_{1+d} < Z_{1-d} on a grid of 2000 values of d in (0,1): True")


def S(r, N):
    R = r * r
    kmax = int(3.2 * max(R, N) + 50)
    k = np.arange(0, kmax + 1, dtype=np.float64)
    lb = k * np.log(R) - gammaln(k + 1)
    d = lb - lb[N]
    return d[d > 0].sum(), int((d > 0).sum())


print("(c)  S_r(N)/(d^3 r^{3a-2}); target 2/3 = 0.666667")
for a in [1.1, 1.2, 4 / 3, 1.5, 1.8]:
    for d in [0.5, 1.0]:
        row = []
        for r in [30, 100, 300, 1000, 3000]:
            R = r * r
            Np, Nm = int(np.floor(R + d * r**a)) + 1, int(np.ceil(R - d * r**a)) - 1
            if Nm < 0:
                row.append("   --    --  ")
                continue
            sp, sm = S(r, Np)[0], S(r, Nm)[0]
            row.append("%6.4f/%6.4f" % (sp / (d**3 * r ** (3 * a - 2)), sm / (d**3 * r ** (3 * a - 2))))
        print("   a=%.3f d=%.1f  (+/-) r=30,100,300,1000,3000: " % (a, d), "  ".join(row))
print("     S_r(N)/r^4 versus Z_p")
for p in [0.0, 0.5, 1.5, 2.0, 3.0]:
    row = ["%.6f" % (S(r, int(p * r * r))[0] / r**4) for r in [10, 30, 100, 1000]]
    print("   p=%.1f  r=10,30,100,1000: " % p, "  ".join(row), "   Z_p=%.6f" % Z_closed(p))
