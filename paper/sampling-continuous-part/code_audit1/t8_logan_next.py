# Curated by Paata Ivanisvili
# Next version, sentence on Logan after Corollary 1.2: for functions F with spectrum in an
# interval of length b centred at 0,
#   int_{|x|>a} F(x) sgn S(x) / |x| dx = 2 log coth(pi a b/2) F(0),
# S(x) = sin(pi b sqrt(x^2-a^2))/sqrt(x^2-a^2).  Hence int_{|x|>a} |F(x)/x| dx is at least
# 2 log coth(pi a b/2) |F(0)|, with equality for F = S.
from mpmath import mp, mpf, sin, cos, pi, sqrt, quad, log, coth, sinh, nstr

mp.dps = 20


def lhs(F, a, b, alternating, K=400):
    # sum over the intervals between consecutive zeros x_k of S, tail by averaging of partial sums
    x = [sqrt(a * a + mpf(k * k) / b ** 2) for k in range(K + 1)]
    s = mpf(0); parts = []
    for k in range(K):
        t = quad(lambda y: (F(y) + F(-y)) / y, [x[k], x[k + 1]])
        s += (-1) ** k * t
        parts.append(s)
    if not alternating:
        # terms of one sign, error = c1/K + c2/K^2 + ... : Richardson extrapolation
        T = [parts[K // 16 - 1], parts[K // 8 - 1], parts[K // 4 - 1], parts[K // 2 - 1], parts[K - 1]]
        m = 1
        while len(T) > 1:
            T = [(2 ** m * v - u) / (2 ** m - 1) for u, v in zip(T, T[1:])]
            m += 1
        return T[0]
    # repeated averaging (Euler)
    tail = parts[-40:]
    while len(tail) > 1:
        tail = [(u + v) / 2 for u, v in zip(tail, tail[1:])]
    return tail[0]


def sinc(u):
    return mpf(1) if u == 0 else sin(u) / u


for a, b in ((mpf('0.7'), mpf(1)), (mpf('0.4'), mpf(2))):
    c0 = 2 * log(coth(pi * a * b / 2))
    tests = {
        "sinc^2, centre 0": lambda x: sinc(pi * b * x / 2) ** 2,
        "sinc^2, centre 0.3": lambda x: sinc(pi * b * (x - mpf('0.3')) / 2) ** 2,
        "sinc, centre -0.8": lambda x: sinc(pi * b * (x + mpf('0.8'))),
        "S": lambda x: (sin(pi * b * sqrt(x * x - a * a)) / sqrt(x * x - a * a)) if abs(x) > a else pi * b,
    }
    for name, F in tests.items():
        F0 = F(mpf(0)) if name != "S" else sinh(pi * a * b) / a
        print("a, b =", nstr(a, 3), nstr(b, 3), " F =", name, "  left/F(0) =", nstr(lhs(F, a, b, name.startswith('sinc^2')) / F0, 12), "  2 log coth(pi a b/2) =", nstr(c0, 12), flush=True)
