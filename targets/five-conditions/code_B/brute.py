"""Brute-force evaluation of the five conditions directly from the definitions in NOTE.md (exact Fractions),
for step weights on 2^N cells of [0,1). Used to cross-check tree.py.
Returns dict J -> normalized LHS of (1.1), (1.2), (1.3), (T0-1), (T0-2) (sums over I subset J, I = J included).
"""
from fractions import Fraction


def intervals(N):
    for k in range(N + 1):
        L = 2 ** (N - k)
        for i in range(2 ** k):
            yield (k, i, i * L, (i + 1) * L)  # cells [lo, hi)


def brute(v, w):
    n = len(v)
    N = n.bit_length() - 1
    cell = Fraction(1, n)

    def avg(f, lo, hi):
        return sum(f[lo:hi]) / (hi - lo)

    info = {}
    for (k, i, lo, hi) in intervals(N):
        a, b = avg(v, lo, hi), avg(w, lo, hi)
        if hi - lo >= 2:
            h = (lo + hi) // 2
            dv = avg(v, lo, h) - avg(v, h, hi)
            dw = avg(w, lo, h) - avg(w, h, hi)
        else:
            dv = dw = Fraction(0)
        info[(k, i)] = (lo, hi, a, b, dv, dw, Fraction(hi - lo, n))
    out = {}
    for (k, i, lo, hi) in intervals(N):
        _, _, aJ, bJ, _, _, lenJ = info[(k, i)]
        S12 = S13 = Fraction(0)
        F = [Fraction(0)] * n
        Gf = [Fraction(0)] * n
        for (k2, i2, lo2, hi2) in intervals(N):
            if lo2 >= lo and hi2 <= hi:
                _, _, a, b, dv, dw, lenI = info[(k2, i2)]
                S12 += dw * dw * a * lenI
                S13 += dv * dv * b * lenI
                alpha = abs(dv / a) * abs(dw / b) * lenI
                for c in range(lo2, hi2):
                    F[c] += b * alpha / lenI
                    Gf[c] += a * alpha / lenI
        t01 = sum(F[c] ** 2 * v[c] * cell for c in range(lo, hi)) / lenJ
        t02 = sum(Gf[c] ** 2 * w[c] * cell for c in range(lo, hi)) / lenJ
        out[(k, i)] = dict(c11=aJ * bJ, c12=S12 / lenJ / bJ, c13=S13 / lenJ / aJ, t01=t01 / bJ, t02=t02 / aJ)
    return out


if __name__ == "__main__":
    import random
    import sys
    sys.path.insert(0, __file__.rsplit("/", 1)[0])
    from tree import build
    rng = random.Random(7)
    for N in range(1, 6):
        for _ in range(15):
            n = 2 ** N
            v = [Fraction(rng.randint(1, 30), rng.randint(1, 30)) for _ in range(n)]
            w = [Fraction(rng.randint(1, 30), rng.randint(1, 30)) for _ in range(n)]
            br = brute(v, w)
            nodes, _ = build(v, w)
            for key, val in br.items():
                nd = nodes[key]
                assert val["c11"] == nd["s"]
                assert val["c12"] == nd["P2"], key
                assert val["c13"] == nd["P3"], key
                assert val["t01"] == nd["T1"], key
                assert val["t02"] == nd["T2"], key
    print("brute-force definitions agree exactly with tree.py potentials (75 random trees, depth <= 5)")
