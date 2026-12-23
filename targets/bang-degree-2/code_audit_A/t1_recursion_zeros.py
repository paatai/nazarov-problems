# Curated by Paata Ivanisvili
"""Independent tests of Lemma 1, Theorem 1 and Theorem 2.

(A) Lemma 1: largest solution of the recursion phi_j = min(1, phi_j(0) + A(j+1) int phi_{j+1}) with
    guaranteed upper and lower Riemann sums; reports max_k e^k phi_0(h_{k-1}).
(B) Theorem 1 for x^N and for exp-type functions in the smallest log-convex class that contains them.
(C) Theorem 2: number of zeros against S_A(l,N) < (1+d)e and N <= 2 n_f for random polynomials with real zeros,
    in the smallest admissible weight.
"""
import numpy as np
from math import e, log, floor, factorial

rng = np.random.default_rng(5)


def recursion(A, N, case, L=1.0, grid=6000):
    """A[0..N] = A(1..N+1). returns upper bound of max_k e^k phi_0(h_{k-1})"""
    h = [sum(1 / A[j - 1] for j in range(i + 1, N + 1)) / e for i in range(N + 1)]
    xs = np.unique(np.concatenate([np.linspace(0, h[0], grid), np.array(h)]))
    dx = np.diff(xs)
    delta = 1 / (6 * L) if case == 2 else 0.0
    if case == 1:
        up = np.ones_like(xs)
    else:
        up = np.minimum(1, delta + A[N] * xs)
    for j in range(N - 1, -1, -1):
        # nondecreasing integrand: right end-point sums are upper bounds
        integ = np.concatenate([[0], np.cumsum(up[1:] * dx)])
        up = np.minimum(1, delta * e ** (j - N) + A[j] * integ)
    best = 0
    for k in range(1, N + 1):
        i = np.searchsorted(xs, h[k - 1] - 1e-15)
        i = min(i, len(xs) - 1)
        best = max(best, e ** k * up[i])
    return best


def part_A():
    for case in (1, 2):
        worst = (0, None)
        for trial in range(400):
            N = int(rng.integers(1, 14))
            typ = rng.integers(5)
            if typ == 0:
                A = np.sort(rng.random(N + 1)) + 0.05
            elif typ == 1:
                A = np.cumprod(1 + rng.exponential(1.0, N + 1) * (rng.random(N + 1) < 0.5))
            elif typ == 2:
                A = np.ones(N + 1)
            elif typ == 3:
                A = np.arange(1, N + 2) * np.log(np.arange(1, N + 2) + e) ** rng.integers(0, 3)
            else:
                A = np.cumprod(rng.choice([1.0, 1.0, 5.0, 100.0], N + 1))
            L = max(1.0, max(A[j] / A[j - 1] for j in range(1, N + 1)))
            g = recursion(A, N, case, L)
            if g > worst[0]:
                worst = (g, (N, int(typ), round(float(L), 2)))
        print("Lemma 1 case (%s): max of e^k phi_0(h_{k-1}), upper sums: %.4f at %s" % ("i" * case, *worst), flush=True)
    # refinement of the grid for the worst type: N = k = 1 gives exactly 1
    print("  N=1, case (i), grid 10^5:", recursion(np.array([1.0, 1.0]), 1, 1, 1.0, 100000))


def smallest_weight(norms, J):
    """smallest nondecreasing A with M_j >= norms[j]; norms[0] <= 1"""
    A, M = [], 1.0
    a = 1e-9
    for j in range(1, J + 1):
        nj = norms[j] if j < len(norms) else 0.0
        a = max(a, nj / M)
        A.append(a)
        M *= a
    return np.array(A)


def n_bang(A, l, thr=e):
    s, N = 0.0, floor(l)
    if N >= len(A):
        return None
    j = floor(l) + 1
    N = floor(l)
    while j <= len(A):
        s += 1 / A[j - 1]
        if s >= thr:
            return N
        N = j
        j += 1
    return None  # weight list too short


def part_B():
    bad = 0
    for N in range(1, 40):
        # x^N: M_j = N^j is the smallest log-convex majorant type with constant A = N
        A = np.full(N, float(N))
        for k in range(1, N + 1):
            h = (N - k + 1) / (e * N)
            if h ** N > e ** (-k) * (1 + 1e-12):
                bad += 1
    print("Theorem 1 for x^N, A = N: violations", bad)
    # f = c x^N exp(b x): weights computed from the norms
    worst = 0
    from numpy.polynomial import polynomial as P
    xs = np.linspace(0, 1, 2001)
    for trial in range(200):
        N = int(rng.integers(1, 9))
        deg = N + int(rng.integers(0, 6))
        c = np.zeros(deg + 1)
        c[N:] = rng.normal(size=deg + 1 - N)
        f = np.abs(P.polyval(xs, c)).max()
        c = c / f * rng.choice([1.0, 0.3, 1e-3])
        norms = []
        d = c.copy()
        for j in range(deg + 1):
            norms.append(np.abs(P.polyval(xs, d)).max())
            d = P.polyder(d) if len(d) > 1 else np.zeros(1)
        A = smallest_weight(norms, max(deg, N))
        h = [sum(1 / A[j - 1] for j in range(i + 1, N + 1)) / e for i in range(N + 1)]
        v = np.abs(P.polyval(xs, c))
        for k in range(1, N + 1):
            m = v[xs <= h[k - 1]].max() * e ** k
            worst = max(worst, m)
    print("Theorem 1 for random polynomials with a zero of order N at 0: max of e^k |f| on the flat interval: %.4f" % worst)


def part_C():
    from numpy.polynomial import polynomial as P
    xs = np.linspace(0, 1, 4001)
    worst_a, worst_c, cnt, ratio = 0, 0, 0, 0
    for trial in range(1500):
        N = int(rng.integers(1, 12))
        typ = rng.integers(3)
        if typ == 0:
            z = np.sort(rng.random(N))
        elif typ == 1:
            z = np.sort((1 - np.cos((2 * np.arange(1, N + 1) - 1) * np.pi / (2 * N))) / 2)  # Chebyshev
        else:
            z = np.concatenate([np.full(N // 2, 0.0), np.full(N - N // 2, 1.0)])
        c = np.array([1.0])
        for zz in z:
            c = P.polymul(c, [-zz, 1.0])
        f = np.abs(P.polyval(xs, c)).max()
        c = c / f * e ** (-rng.choice([0.0, 0.5, 1.0, 2.7, 6.0]))
        norms, d = [], c.copy()
        for j in range(N + 1):
            norms.append(np.abs(P.polyval(xs, d)).max())
            d = P.polyder(d) if len(d) > 1 else np.zeros(1)
        J = 4000
        A = smallest_weight(norms, N)
        A = np.concatenate([A, np.full(J - N, A[-1])])
        l = log(1 / norms[0])
        i0 = np.argmax(np.abs(P.polyval(xs, c)))
        d0 = min(xs[i0], 1 - xs[i0])
        S = sum(1 / A[j - 1] for j in range(floor(l + 1e-12) + 1, N + 1))
        worst_a = max(worst_a, S / ((1 + d0) * e))
        n = n_bang(A, l)
        if n is not None:
            cnt += 1
            worst_c = max(worst_c, N / (2 * n) if n > 0 else (9 if N > 0 else 0))
            ratio = max(ratio, N / n if n > 0 else 0)
    print("Theorem 2: max S_A(l,N)/((1+d)e) = %.4f (< 1);  max N/(2 n_f) = %.4f (<= 1), max N/n_f = %.4f, %d cases" % (worst_a, worst_c, ratio, cnt))


if __name__ == "__main__":
    part_A()
    part_B()
    part_C()
