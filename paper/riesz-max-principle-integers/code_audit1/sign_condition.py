# Curated by Paata Ivanisvili
# Paper audit 1 of riesz-max-principle-integers (N047): independent test of the sign condition,
# Lemmas 3.1 and 3.2 and the first remark of Section 8. Written from (3.1) only.
import numpy as np
from scipy.special import loggamma, digamma


def gam(z, T):
    # arg Gamma(z+iT), continuous in T, 0 at T=0 for z>0; for -1<z<=0: gam(z+1)-arg(z+iT), 0<arg<pi
    if z > 0:
        return loggamma(z + 1j * T).imag
    return loggamma(z + 1 + 1j * T).imag - np.arctan2(T, z)


def Theta(k, T, a, s, d):
    st = d - s
    return (gam((k + s + a) / 2, T) + gam((k + st - a) / 2, T)
            - gam((k - 1 + a) / 2, T) - gam((k + d + 1 - a) / 2, T))


def good(n, d):
    m = min(n, d - n)
    return d <= 11 or m <= 3 or (m == 4 and d <= 15) or (m == 5 and d == 12)


T = np.concatenate([np.logspace(-4, 0, 60), np.linspace(1.05, 40, 140), np.logspace(np.log10(41), 3, 30)])
bad = []
for d in range(4, 31):
    for n in range(2, d - 1):
        vals = []
        for a in (0.0, 0.05, 0.3, 0.6, 0.9, 0.99):
            for k in range(0, 13):
                th = Theta(k, T, a, n, d)
                vals.append((th.max() - np.pi, th.min(), k, a))
        hi = max(vals)
        lo = min(v[1] for v in vals)
        slope0 = 0.5 * (digamma(1.5) + digamma((d + 1) / 2) - digamma(n / 2) - digamma((d - n) / 2)) * 2
        num = (np.pi - Theta(0, np.array([1e-5]), 0.0, n, d)[0]) / 1e-5
        ok = hi[0] < 0 and lo > 0
        assert abs(num - slope0) < 1e-4 * (1 + abs(slope0)), (n, d, num, slope0)
        assert ok == good(n, d) == (slope0 > 0), (n, d, hi, lo, slope0)
        assert lo > 0
        if not ok:
            bad.append((n, d))
print("4<=d<=30, 2<=n<=d-2, k<=12, six values of a, 230 values of T:")
print("0<Theta_k<pi holds exactly for the pairs in (1.2); Theta_k>0 for all pairs;")
print("lim (pi-Theta_0)/T = Psi(3/2)+Psi((d+1)/2)-Psi(n/2)-Psi((d-n)/2), positive exactly for the pairs in (1.2)")
print("number of pairs outside (1.2):", len(bad), " first ones:", bad[:8])
for (n, p) in [(3, 40), (3, 400), (4, 11), (5, 7), (4, 12), (5, 8), (6, 6)]:
    d = n + p
    c = digamma(1.5) + digamma((d + 1) / 2) - digamma(n / 2) - digamma((d - n) / 2)
    m = max(Theta(k, T, 0.0, n, d).max() - np.pi for k in range(13))
    print("(n,d-n)=(%d,%d): slope %.5f, max(Theta_k-pi) = %.2e" % (n, p, c, m))

# the decimals in Step 3 of Lemma 3.1
print("(5,7), k=0:", 2 / 7 + 2 / 9 + 2 / 11, "> 2/3")
w = {(7, 4.5): 1 / 7, (6, 4.5): 0.0795, (6, 3.5): 0.0871, (5, 3.5): 0.1987, (5, 2.5): 0.0013,
     (4, 2.5): 1 / 4, (3, 2.5): 0.1487, (3, 1.5): 0.1846, (2, 1.5): 1 / 2}
for y in range(2, 8):
    assert sum(v for (yy, x), v in w.items() if yy == y) <= 1 / y + 1e-12
for x in (1.5, 2.5, 3.5, 4.5):
    c = sum(v for (yy, xx), v in w.items() if xx == x)
    print("(4,11), k=0, x=%.1f: covered %.6f, needed %.6f" % (x, c, 1 / x))
    assert c >= 1 / x and all(yy >= x for (yy, xx) in w if xx == x)
z = np.linspace(0, 200, 4001)
deficit = sum((1 / (z + i) - 1 / (z + i + .5)) for i in range(2, 6)) * (z + 7.5)
assert np.all(np.diff(deficit) < 0)
print("(4,11), k>=1: deficit*(z+15/2) at z=0:", deficit[0], "(decreasing), supply > 2")

# Lemma 3.2: s near n, a slightly negative or up to a_1
for (n, d) in [(2, 4), (3, 6), (5, 11), (5, 12), (4, 15), (3, 30)]:
    l0 = 0.004
    r = [Theta(k, T, a, s, d) for k in range(13) for a in (-l0, -l0 / 2, 0, .5, .95) for s in (n - l0, n, n + l0)]
    q = min(((np.pi - Theta(0, np.array([1e-5]), a, s, d)) / 1e-5)[0] for a in (-l0, 0, .5, .95) for s in (n - l0, n, n + l0))
    print("(n,d)=(%d,%d), l_0=%.3f: %.3e < Theta < pi-%.3e, slope >= %.4f" % (n, d, l0, min(x.min() for x in r), np.pi - max(x.max() for x in r), q))
