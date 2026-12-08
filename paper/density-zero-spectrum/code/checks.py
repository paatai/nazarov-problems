"""Exact checks of finite statements in the paper.

Pure Python, single-threaded, exact rational arithmetic where it matters.
Run: python3 checks.py
"""
from fractions import Fraction as Fr
from itertools import combinations, product
from math import ceil, comb, cos, floor, pi
import random

random.seed(1)


def dist_to_Z(t):
    return abs(t - round(t))


def nested_point(ks, etas, P0):
    """Lemma 3.5: nested components J_j of V(k_j, eta_j); returns the last one."""
    a, b = (1 - etas[0]) / ks[0], (1 + etas[0]) / ks[0]
    assert b <= P0
    for k, eta in zip(ks[1:], etas[1:]):
        assert b - a >= (1 + 2 * eta) / k
        n = ceil(a * k + eta)
        a2, b2 = (n - eta) / k, (n + eta) / k
        assert a <= a2 and b2 <= b
        a, b = a2, b2
    return a, b


def bounded_degree(J, d):
    """Coefficient vectors m in Z^J with sum |m_j| <= d."""
    out = {(0,) * J}
    for size in range(1, d + 1):
        for supp in combinations(range(J), size):
            for vals in product(range(-d, d + 1), repeat=size):
                if 0 not in vals and sum(map(abs, vals)) <= d:
                    m = [0] * J
                    for i, v in zip(supp, vals):
                        m[i] = v
                    out.add(tuple(m))
    return out


def check_cor_fast():
    W = Fr(1)
    P0 = 1 / (8 * W)
    d, J = 2, 12
    ks = [9 * W + Fr(1, 3)]
    for j in range(1, J):
        ks.append((4 * d + 1) * ks[-1] + Fr(random.randint(1, 1000), 7))
    etas = [Fr(1, 8 * d)] * J
    a, b = nested_point(ks, etas, P0)
    P = (a + b) / 2
    assert all(dist_to_Z(P * k) <= e for k, e in zip(ks, etas))
    worst = max(dist_to_Z(P * sum(mi * ki for mi, ki in zip(m, ks)))
                for m in bounded_degree(J, d))
    assert worst <= Fr(1, 8) and worst + P * W <= Fr(1, 4)
    print(f"Cor 3.6(a), d=2, J={J}: max ||P lambda|| = {float(worst):.4f} <= 1/8")
    A, J = 2, 7
    ks = [9 * W + Fr(2, 7)]
    for j in range(1, J):
        ks.append(9 * j * j * A * ks[-1] + Fr(random.randint(1, 1000), 11))
    etas = [Fr(1, 16 * j * j * A) for j in range(1, J + 1)]
    assert (1 + etas[0]) / P0 <= 9 * W
    for j in range(J - 1):
        assert (1 + 2 * etas[j + 1]) / (2 * etas[j]) <= 9 * (j + 1) ** 2 * A
    a, b = nested_point(ks, etas, P0)
    P = (a + b) / 2
    worst = max(dist_to_Z(P * sum(mi * ki for mi, ki in zip(m, ks)))
                for m in product(range(-A, A + 1), repeat=J))
    assert worst <= Fr(1, 8)
    print(f"Cor 3.6(b), A_j=2, J={J}: max ||P lambda|| = {float(worst):.4f} <= 1/8")


def riesz_ks(A, W, c):
    """Lemma 4.1(c): k_J = c(floor(4(r_J+W)/c) + 1 + J C_J)."""
    ks, r, C = [], Fr(0), 1
    for j, a in enumerate(A, start=1):
        k = c * (floor(4 * (r + W) / c) + 1 + j * C)
        assert k > 4 * (r + W) and Fr(C, k) <= Fr(1, c * j)
        ks.append(k)
        r += a * k
        C *= 2 * a + 1
    return ks


def measure_union(intervals):
    total, cur_a, cur_b = Fr(0), None, None
    for a, b in sorted(intervals):
        if cur_b is None or a > cur_b:
            if cur_b is not None:
                total += cur_b - cur_a
            cur_a, cur_b = a, b
        else:
            cur_b = max(cur_b, b)
    if cur_b is not None:
        total += cur_b - cur_a
    return total


def check_lemma_S():
    W, c = Fr(1, 4), 1
    A = [1, 2, 1, 2, 1, 1]
    ks = riesz_ks(A, W, c)
    J = len(A) - 1
    lam = sorted({sum(m * k for m, k in zip(ms, ks))
                  for ms in product(*[range(-a, a + 1) for a in A[:J]])})
    sums = sorted({x + y for x in lam for y in lam})
    gap = min(y - x for x, y in zip(sums, sums[1:]))
    assert gap > 4 * W and set(lam) <= set(sums)
    print(f"Lemma 4.1(a): k = {ks[:J]}; min gap of Lambda+Lambda = {gap} > 4W")
    r = [sum(A[i] * ks[i] for i in range(j)) for j in range(J + 2)]
    C = [1]
    for a in A:
        C.append(C[-1] * (2 * a + 1))
    worst = 0.0
    for _ in range(300):
        ell = random.randint(ks[0], 3 * ks[J - 2])
        Jl = max(j for j in range(1, J + 1) if ks[j - 1] <= ell)
        x0 = Fr(random.randint(-r[J], r[J] - ell))
        assert max(abs(x0), abs(x0 + ell)) + W < ks[J] - r[J]
        pieces = [(max(l - W, x0), min(l + W, x0 + ell)) for l in lam
                  if l + W > x0 and l - W < x0 + ell]
        meas = measure_union(pieces)
        bound = 8 * W * Fr(C[Jl - 1], ks[Jl - 1]) * ell
        assert meas <= bound
        worst = max(worst, float(meas / bound))
    print(f"Lemma 4.1(b): max of measure/bound over 300 random intervals = {worst:.3f} <= 1")


def polymul(p, q):
    out = {}
    for i, a in p.items():
        for j, b in q.items():
            out[i + j] = out.get(i + j, 0) + a * b
    return {k: v for k, v in out.items() if v != 0}


def polyadd(p, q, s=1):
    out = dict(p)
    for k, v in q.items():
        out[k] = out.get(k, 0) + s * v
    return {k: v for k, v in out.items() if v != 0}


def inner(p, q):
    """Integral over the circle of the product of two trigonometric polynomials."""
    return sum(v * q.get(-i, 0) for i, v in p.items())


def merged_count(ranges, X):
    clipped = sorted((max(lo, -X), min(hi, X)) for lo, hi in ranges if lo <= X and hi >= -X)
    total, cur = 0, None
    for lo, hi in clipped:
        if cur is None or lo > cur[1] + 1:
            if cur is not None:
                total += cur[1] - cur[0] + 1
            cur = [lo, hi]
        else:
            cur[1] = max(cur[1], hi)
    if cur is not None:
        total += cur[1] - cur[0] + 1
    return total


def check_prop_F(nmax=4):
    one = {0: Fr(1)}
    F = {0: Fr(1, 4), 1: Fr(1, 8), -1: Fr(1, 8)}
    q, ks = [1], [None]
    I_prev = F[0] - inner(F, F)
    for n in range(1, nmax + 1):
        k = 4 * n * q[n - 1] + 1
        ks.append(k)
        q.append(k + 2 * q[n - 1])
        H = polymul(F, polyadd(one, F, -1))
        G = polymul(H, {k: Fr(1, 2), -k: Fr(1, 2)})
        assert all(k - 2 * q[n - 1] <= abs(i) <= k + 2 * q[n - 1] for i in G)
        assert G.get(0, 0) == 0 and inner(F, G) == 0
        G2 = inner(G, G)
        assert G2 == Fr(1, 2) * inner(H, H)
        F = polyadd(F, G)
        assert max(abs(i) for i in F) <= q[n]
        I_n = F.get(0, 0) - inner(F, F)
        assert I_n == I_prev - G2
        I_prev = I_n
    print(f"Prop 7.3: identities exact for n <= {nmax}; k_n = {ks[1:]}, q_n = {q[1:]}")
    lo_v, hi_v = 1.0, 0.0
    for i in range(20000):
        x = (i + 0.5) / 20000
        f = (1 + cos(2 * pi * x)) / 4
        for n in range(1, nmax + 1):
            f = f + f * (1 - f) * cos(2 * pi * ks[n] * x)
        lo_v, hi_v = min(lo_v, f), max(hi_v, f)
    assert -1e-12 <= lo_v and hi_v <= 1 + 1e-12
    print(f"Prop 7.3: 0 <= F_{nmax} <= 1 on a grid (min {lo_v:.2e}, max {hi_v:.6f})")
    qq, kk = [1], [None]
    for n in range(1, 30):
        kk.append(4 * n * qq[n - 1] + 1)
        qq.append(kk[n] + 2 * qq[n - 1])
    for R in (1, 3, 10):
        ratios = []
        for X in (10, 10**3, 10**6, 10**9, 10**12):
            ranges = [(floor(Fr(-1, R)), floor(Fr(1, R)))]
            for n in range(1, 30):
                lo, hi = kk[n] - 2 * qq[n - 1], kk[n] + 2 * qq[n - 1]
                ranges += [(lo // R, hi // R), ((-hi) // R, (-lo) // R)]
            count = merged_count(ranges, X)
            nX = max(n for n in range(1, 30) if kk[n] - 2 * qq[n - 1] < (X + 1) * R)
            assert count <= 3 + 4 * nX + Fr(16 * (X + 1), 3 * nX)
            ratios.append(f"{count / (2 * X + 1):.2e}")
        print(f"Prop 7.3: R={R}: count/(2X+1) for X=1e1,1e3,1e6,1e9,1e12: {ratios}")


def check_moments():
    def moment(p):
        return sum(comb(p, i) * Fr(comb(i, i // 2), 2 ** i) for i in range(0, p + 1, 2))
    m2, m4 = moment(2), moment(4)
    assert (m2, m4) == (Fr(3, 2), Fr(35, 8)) and m4 / m2**2 == Fr(35, 18)
    print(f"Section 7.4: E(1+cos)^2 = {m2}, E(1+cos)^4 = {m4}, ratio = {m4 / m2**2}")


def check_AO_kappa():
    worst = 0.0
    for n in (1, 2, 5, 20):
        for N in (3, 10, 50):
            half = Fr(1, n * N)
            for _ in range(200):
                ell = Fr(1, N) + Fr(random.randint(1, 4000), 1000 * N)
                x0 = Fr(random.randint(-1000 * N, 1000 * N), 1000 * N)
                j_lo = floor(N * (x0 - half)) - 2
                j_hi = ceil(N * (x0 + ell + half)) + 2
                pieces = []
                for j in range(j_lo, j_hi + 1):
                    cc = Fr(2 * j + 1, 2 * N)
                    if cc + half > x0 and cc - half < x0 + ell:
                        pieces.append((max(cc - half, x0), min(cc + half, x0 + ell)))
                ratio = n * measure_union(pieces) / ell
                assert ratio <= 6
                worst = max(worst, float(ratio))
    print(f"Section 7.1: max n|Q_n cap I|/|I| over sampled I with |I| > 1/N: {worst:.3f} <= 6")


if __name__ == "__main__":
    check_cor_fast()
    check_lemma_S()
    check_prop_F()
    check_moments()
    check_AO_kappa()
    print("all checks passed")
