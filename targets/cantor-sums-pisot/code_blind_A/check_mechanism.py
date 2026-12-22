# Curated by Paata Ivanisvili
# Numerical checks (evidence only, not proof) for the blind reconstruction A:
#   1. main step of P1/P1': for lambda with xi_1 theta_1^n lambda = sigma xi_2 theta_2^m + delta, all sampled points of
#      T(K_1+lambda K_2), T = xi_1 theta_1^n, lie modulo 1 in the predicted interval of length
#      w_1 Lambda(P_1)+w_2 Lambda(P_2)+2R|delta| (random digits and the extremal digit sequences).
#   2. P5: for random lambda and random t in the predicted union of intervals, the descent of Lemma 7 finds
#      x in C_a, y in lambda C_b with x+y = t.
#   3. refined criterion with a numerator T: ||(z-1)/(z^2-3z+1)|| = 2/sqrt5.
# Run: nice -n 10 python3 check_mechanism.py
import random
import numpy as np
from mpmath import mp, mpf, polyroots, sqrt, floor, log

mp.dps = 90
random.seed(7)


class Pisot:
    def __init__(self, c):
        self.c, self.D = c, len(c) - 1
        r = polyroots([mpf(x) for x in c], maxsteps=2000, extraprec=600)
        self.th = [x for x in r if abs(x) > 1][0].real
        self.small = [x for x in r if abs(x) < 1]
        self.xi = 1 / self.dP(self.th)
        self.cf = [1 / self.dP(x) for x in self.small]

    def dP(self, x):
        n = self.D
        return sum(mpf(a) * (n - i) * x ** (n - i - 1) for i, a in enumerate(self.c[:-1]))

    def p(self, n):
        """Laurent coefficient p_n of 1/P on |z| = 1"""
        if n >= 0:
            return -self.xi * self.th ** (-n - 1)
        s = sum(cf * x ** (-n - 1) for cf, x in zip(self.cf, self.small)) if self.small else mpf(0)
        return s.real if hasattr(s, "real") else s


def sample(P, digits, n, J, mode):
    """returns x = sum_{0<=j<J} d_j theta^{-j} and the predicted interval I_n (lemma 2)"""
    mu, w = min(digits), max(digits) - min(digits)
    q = [P.p(j - n - 1) for j in range(J)]
    if mode == "rand":
        d = [random.choice(digits) for _ in range(J)]
    elif mode == "max":
        d = [max(digits) if x < 0 else mu for x in q]
    else:
        d = [mu if x < 0 else max(digits) for x in q]
    x = sum(dj * P.th ** (-j) for j, dj in enumerate(d))
    lo = -mu * sum(q) - w * sum(x for x in q if x > 0)
    hi = -mu * sum(q) - w * sum(x for x in q if x < 0)
    return x, lo, hi


print("1. localization modulo 1 (tolerance 1e-25)")
J = 170
tol = mpf(10) ** (-25)
cases = [([1, -3, -1], [1, -4, -1], [0, 1], [0, 1]), ([1, -3], [1, -5, 0, 0, 1], [0, 1], [0, 1]),
         ([1, -4], [1, -4, 0, 1], [0, 1], [0, 1]), ([1, -3, -1], [1, -5, 1], [0, 1], [0, 1]),
         ([1, -9, 0, 2], [1, -11, -1, 1], [-2, 1], [4, 5, 7]), ([1, -2, -1], [1, -8], [0, 1], [0, 1])]
for c1, c2, D1, D2 in cases:
    P1, P2 = Pisot(c1), Pisot(c2)
    total, best = None, mpf(0)
    for sigma in (1, -1):
        for n, m in ((0, 0), (3, 2), (7, 9), (20, 15), (40, 41)):
            delta = mpf(random.uniform(-1, 1)) / 1000
            lam = (sigma * P2.xi * P2.th ** m + delta) / (P1.xi * P1.th ** n)
            T = P1.xi * P1.th ** n
            R = max(abs(min(D2)), abs(max(D2))) * P2.th / (P2.th - 1)
            for trial in range(60):
                mode1 = mode2 = "rand"
                if trial == 0:
                    mode1, mode2 = "max", "max" if sigma > 0 else "min"
                if trial == 1:
                    mode1, mode2 = "min", "min" if sigma > 0 else "max"
                x, lo1, hi1 = sample(P1, D1, n, J, mode1)
                y, lo2, hi2 = sample(P2, D2, m, J, mode2)
                if sigma < 0:
                    lo2, hi2 = -hi2, -lo2
                lo, hi = lo1 + lo2 - R * abs(delta), hi1 + hi2 + R * abs(delta)
                v = T * (x + lam * y) - lo
                v -= floor(v)
                if v > 1 - tol:
                    v = mpf(0)
                assert v <= hi - lo + tol, (c1, c2, n, m, float(v), float(hi - lo))
                total, best = hi - lo if total is None else max(total, hi - lo), max(best, v)
    print("   ", c1, c2, D1, D2, "predicted length %.5f, largest value seen %.5f" % (float(total), float(best)))

print("2. P5: descent of Lemma 7")
mp.dps = 40


def descent(a, b, I, Jp):
    (p, L), (q, M) = I, Jp
    for _ in range(400):
        if (1 - 2 * b) * M <= a * L:
            ch = [(p, a * L), (p + (1 - a) * L, a * L)]
            ok = [c for c in ch if max(c[0], q) <= min(c[0] + c[1], q + M)]
            assert ok
            p, L = random.choice(ok)
        else:
            assert (1 - 2 * a) * L <= b * M * (1 + mpf(10) ** (-30))
            ch = [(q, b * M), (q + (1 - b) * M, b * M)]
            ok = [c for c in ch if max(c[0], p) <= min(c[0] + c[1], p + L)]
            assert ok
            q, M = random.choice(ok)
        if L < mpf(10) ** (-20) and M < mpf(10) ** (-20):
            return abs(p - q)
    raise AssertionError("no convergence")


def pieces(r, L, g):
    s = [mpf(0)]
    for i in range(g):
        s = [x for t in s for x in (t, t + (1 - r) * L * r ** i)]
    return [(x, L * r ** g) for x in s]


tests = 0
for a, b in ((1 / (1 + sqrt(2)), 2 / (3 + sqrt(5))), (mpf(1) / 3, mpf(1) / 3), (mpf("0.45"), mpf(1) / 5), (mpf("0.4"), mpf(1) / 4)):
    assert a * b >= (1 - 2 * a) * (1 - 2 * b) * (1 - mpf(10) ** (-35))
    for _ in range(150):
        l = mpf(10) ** random.uniform(-2.5, 2.5)
        i = j = 0
        while (1 - 2 * a) * a ** i > l * (1 + mpf(10) ** (-30)):
            i += 1
        while (1 - 2 * b) * b ** j * l > 1 + mpf(10) ** (-30):
            j += 1
        assert min(i, j) == 0
        I = random.choice(pieces(a, mpf(1), i))
        K = random.choice(pieces(b, l, j))
        t = I[0] + K[0] + mpf(random.random()) * (I[1] + K[1])
        assert descent(a, b, I, (t - K[0] - K[1], K[1])) < mpf(10) ** (-18)
        tests += 1
print("    %d random (lambda, t): representation t = x+lambda*y found every time" % tests)

print("3. refined criterion")
N = 1 << 14
z = np.exp(2j * np.pi * np.arange(N) / N)
nrm = float(np.sum(np.abs(np.fft.fft((z - 1) / (z * z - 3 * z + 1)) / N)))
print("    ||(z-1)/(z^2-3z+1)|| = %.10f, 2/sqrt5 = %.10f" % (nrm, float(2 / sqrt(5))))
print("    1/a=(3+sqrt5)/2, 1/b=11: 2/sqrt5+1/10 = %.5f, d_a+d_b = %.5f" % (
    float(2 / sqrt(5) + mpf(1) / 10), float(log(2) / log((3 + sqrt(5)) / 2) + log(2) / log(11))))
print("    1/a=1+sqrt2, 1/b=8: Lambda-sum = %.5f, d_a+d_b = %.5f" % (
    float(2 / (8 - 2 * sqrt(8)) + mpf(1) / 7), float(log(2) / log(1 + sqrt(2)) + mpf(1) / 3)))
