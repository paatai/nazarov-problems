# Curated by Paata Ivanisvili
"""Hostile audit A of N129 (measurable sets).  Lemma 7(a), the step

   "an interval on which arg Xi has total variation v contains at most 1 + v/2pi points with Xi = 1".

Explicit exponential sums for which this step is false, inside the situation of Lemma 7:
   y = 0, d = 2 pi,  B_0(s) = s + i h,  B_d(s) = c (s - i h), |c| = 1, h > 0 small,
   Xi(x) = e^{ixd} B_0(x)/B_d(x),   Lambda = N+1 consecutive real solutions of Xi = 1,
   f(t) = sum_lambda B_0(lambda) e^{i lambda t}/omega'(lambda).
Then f has zeros of multiplicity N-1 at t = 0 and at t = d (both are centres, K = 1 zero of B_0 and of B_d near R).
We show two points of Lambda in an interval on which arg Xi has variation < 0.05.
"""
import mpmath as mp

mp.mp.dps = 60


def phase(x, d, h, gam):
    # a continuous branch of arg Xi: x d + 2 arg(x + i h) + gam, decreasing by 2 pi through x = 0
    return x * d + 2 * mp.arg(mp.mpc(x, h)) + gam


def solutions(d, h, gam, lo, hi, steps=40000):
    """all real x in [lo,hi] with phase = 0 mod 2 pi (bisection on a grid refined near 0)."""
    pts = set()
    for k in range(steps + 1):
        pts.add(lo + (hi - lo) * mp.mpf(k) / steps)
    e = mp.mpf(10) ** (-12)
    while e < 1:
        for s in (-1, 1):
            pts.add(s * e)
        e *= mp.mpf('1.02')
    pts = sorted(p for p in pts if lo <= p <= hi)
    val = [phase(p, d, h, gam) / (2 * mp.pi) for p in pts]
    out = []
    for a, b, u, v in zip(pts, pts[1:], val, val[1:]):
        n0, n1 = mp.floor(min(u, v)), mp.floor(max(u, v))
        for n in range(int(n0) + 1, int(n1) + 1):
            g = lambda x: phase(x, d, h, gam) / (2 * mp.pi) - n
            A, B = a, b
            ga = g(A)
            for _ in range(190):
                m = (A + B) / 2
                gm = g(m)
                if (gm > 0) == (ga > 0):
                    A, ga = m, gm
                else:
                    B = m
            out.append((A + B) / 2)
    return out


def main():
    d = 2 * mp.pi
    h = mp.mpf('1e-6')
    gam = mp.mpf('0.01')
    sol = solutions(d, h, gam, mp.mpf(-6), mp.mpf(6))
    print('solutions of Xi = 1 in [-6,6]:', len(sol))
    print([mp.nstr(s, 8) for s in sol])
    # the two solutions with smallest distance
    gaps = [(sol[i + 1] - sol[i], i) for i in range(len(sol) - 1)]
    g, i = min(gaps)
    x1, x2 = sol[i], sol[i + 1]
    # total variation of arg Xi on [x1,x2]: up to the maximum and down again
    grid = [x1 + (x2 - x1) * mp.mpf(k) / 4000 for k in range(4001)]
    ph = [phase(x, d, h, gam) for x in grid]
    tv = sum(abs(ph[k + 1] - ph[k]) for k in range(4000))
    print('two consecutive points of Lambda:', mp.nstr(x1, 12), mp.nstr(x2, 12))
    print('total variation of arg Xi between them:', mp.nstr(tv, 8), '  1 + v/2pi =', mp.nstr(1 + tv / (2 * mp.pi), 8), '< 2')
    # the exponential sum: N + 1 consecutive solutions around the pair
    N = 8
    lam = sol[i - 3:i - 3 + N + 1]
    assert len(lam) == N + 1

    def om1(j):
        r = mp.mpf(1)
        for k, l in enumerate(lam):
            if k != j:
                r *= lam[j] - l
        return r
    c = [(l + 1j * h) / om1(j) for j, l in enumerate(lam)]
    for t0 in (mp.mpf(0), d):
        der = [abs(sum(cj * (1j * l) ** k * mp.exp(1j * l * t0) for cj, l in zip(c, lam))) for k in range(N + 1)]
        print('t0 =', mp.nstr(t0, 6), ' |f^(k)(t0)|, k = 0..N:', [mp.nstr(v, 3) for v in der])
    print('coefficients all nonzero:', all(abs(cj) > 0 for cj in c))
    # count in a short interval J around the pair: exact number against |J| d/2pi
    J = (x1 - mp.mpf('1e-5'), x2 + mp.mpf('1e-5'))
    cnt = sum(1 for l in lam if J[0] <= l <= J[1])
    print('J length', mp.nstr(J[1] - J[0], 5), ' # Lambda in J =', cnt, '  |J|d/2pi =', mp.nstr((J[1] - J[0]) * d / (2 * mp.pi), 5))


if __name__ == '__main__':
    main()
