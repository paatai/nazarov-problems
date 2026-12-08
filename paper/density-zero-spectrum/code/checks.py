"""Exact checks of finite statements in the paper.

Pure Python, single-threaded, exact rational arithmetic where it matters.
Run: python3 checks.py
"""
from fractions import Fraction as Fr
from itertools import product
from math import comb, cos, pi, floor
import random

random.seed(1)


def dist_to_Z(t):
    return abs(t - round(t))


def nested_point(ks, etas, P0):
    """Lemma 3.5: nested components J_j of V(k_j, eta_j); returns the last interval."""
    a, b = (1 - etas[0]) / ks[0], (1 + etas[0]) / ks[0]
    assert b <= P0
    for k, eta in zip(ks[1:], etas[1:]):
        assert b - a >= (1 + 2 * eta) / k
        n = -((-(a * k + eta)).__floor__())  # least integer >= a*k + eta
        a2, b2 = (n - eta) / k, (n + eta) / k
        assert a <= a2 and b2 <= b
        a, b = a2, b2
    return a, b


def check_cor_fast():
    W = Fr(1)
    P0 = 1 / (8 * W)
    # (a) d = 2: k_1 = 9W, k_{j+1} = (4d+1) k_j
    d, J = 2, 12
    ks = [9 * W * (4 * d + 1) ** j for j in range(J)]
    etas = [Fr(1, 8 * d)] * J
    a, b = nested_point(ks, etas, P0)
    P = (a + b) / 2
    assert all(dist_to_Z(P * k) <= e for k, e in zip(ks, etas))
    worst = Fr(0)
    for m in product(range(-d, d + 1), repeat=J):
        if sum(map(abs, m)) <= d:
            lam = sum(mi * ki for mi, ki in zip(m, ks))
            worst = max(worst, dist_to_Z(P * lam))
    assert worst <= Fr(1, 8) and worst + P * W <= Fr(1, 4)
    print(f"Cor 3.6(a), d=2, J={J}: max ||P lambda|| = {float(worst):.4f} <= 1/8")
    # (b) Riesz skeleton, A_j = 2: k_1 = 9W, k_{j+1} = 9 j^2 A_j k_j
    A, J = 2, 7
    ks = [9 * W]
    for j in range(1, J):
        ks.append(9 * j * j * A * ks[-1])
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


def riesz_ks(A, W, c, J):
    """Lemma 4.1(c): k_J = c(floor(4(r_J+W)/c) + 1 + J C_J)."""
    ks, r, C = [], Fr(0), 1
    for j in range(1, J + 1):
        k = c * (floor(4 * (r + W) / c) + 1 + j * C)
        assert k > 4 * (r + W) and Fr(C) / k <= Fr(1, c * j)
        ks.append(k)
        r += A[j - 1] * k
        C *= 2 * A[j - 1] + 1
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
    W, c, J = Fr(1, 4), 1, 5
    A = [1, 2, 1, 2, 1]
    ks = riesz_ks(A, W, c, J)
    lam = sorted({sum(m * k for m, k in zip(ms, ks))
                  for ms in product(*[range(-a, a + 1) for a in A])})
    sums = sorted({x + y for x in lam for y in lam})
    gaps = min(y - x for x, y in zip(sums, sums[1:]))
    assert gaps > 4 * W and set(lam) <= set(sums)
    print(f"Lemma 4.1(a): k = {ks}; min gap of Lambda+Lambda = {gaps} > 4W")
    r = [sum(A[i] * ks[i] for i in range(j)) for j in range(J + 1)]
    C = [1]
    for a in A:
        C.append(C[-1] * (2 * a + 1))
    worst = 0.0
    for _ in range(300):
        ell = Fr(random.randint(int(ks[0]), int(ks[J - 2]) * 3), 1)
        Jl = max(j for j in range(1, J + 1) if ks[j - 1] <= ell)
        if Jl == J:
            continue
        x0 = Fr(random.randint(-int(r[J]), int(r[J])), 1)
        pieces = [(max(l - W, x0), min(l + W, x0 + ell)) for l in lam
                  if l + W > x0 and l - W < x0 + ell]
        meas = measure_union(pieces)
        bound = 8 * W * Fr(C[Jl - 1]) / ks[Jl - 1] * ell
        assert meas <= bound
        worst = max(worst, float(meas / bound))
    print(f"Lemma 4.1(b): max ratio measure/bound over random intervals = {worst:.3f} <= 1")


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


def integral(p):
    return p.get(0, Fr(0))


def check_prop_F(nmax=4):
    F = {0: Fr(1, 4), 1: Fr(1, 8), -1: Fr(1, 8)}
    q = [1]
    ks = [None]
    I_prev = integral(polymul(F, polyadd({0: Fr(1)}, F, -1)))
    for n in range(1, nmax + 1):
        k = 4 * n * q[n - 1] + 1
        ks.append(k)
        q.append(k + 2 * q[n - 1])
        H = polymul(F, polyadd({0: Fr(1)}, F, -1))
        G = polymul(H, {k: Fr(1, 2), -k: Fr(1, 2)})
        assert all(k - 2 * q[n - 1] <= abs(i) <= k + 2 * q[n - 1] for i in G)
        assert integral(G) == 0 and integral(polymul(F, G)) == 0
        G2 = sum(v * G.get(-i, 0) for i, v in G.items())
        assert G2 == Fr(1, 2) * integral(polymul(H, H))
        F = polyadd(F, G)
        assert max(abs(i) for i in F) <= q[n]
        I_n = integral(polymul(F, polyadd({0: Fr(1)}, F, -1)))
        assert I_n == I_prev - G2
        I_prev = I_n
    print(f"Prop 7.3: identities exact for n <= {nmax}; k_n = {ks[1:]}, q_n = {q[1:]}")
    grid_min, grid_max = 1.0, 0.0
    for i in range(20000):
        x = i / 20000 + 1e-7
        f = (1 + cos(2 * pi * x)) / 4
        for n in range(1, nmax + 1):
            f = f + f * (1 - f) * cos(2 * pi * ks[n] * x)
        grid_min, grid_max = min(grid_min, f), max(grid_max, f)
    assert -1e-12 <= grid_min and grid_max <= 1 + 1e-12
    print(f"Prop 7.3: 0 <= F_{nmax} <= 1 on a grid (min {grid_min:.2e}, max {grid_max:.6f})")
    qq, kk = [1], [None]
    for n in range(1, 40):
        kk.append(4 * n * qq[n - 1] + 1)
        qq.append(kk[n] + 2 * qq[n - 1])
    for R in (1, 3, 10):
        for X in (10, 10**3, 10**6, 10**9):
            nX = max(n for n in range(1, 40) if kk[n] - 2 * qq[n - 1] < (X + 1) * R)
            blocks = set(range(-1, 1)) if R > 1 else {-1, 0, 1}
            blocks = {j for j in range(-2, 2) if j * R <= 1 and (j + 1) * R > -1}
            count = len({j for j in blocks if abs(j) <= X})
            for n in range(1, nX + 1):
                lo, hi = kk[n] - 2 * qq[n - 1], kk[n] + 2 * qq[n - 1]
                j0, j1 = lo // R, hi // R
                count += 2 * len([j for j in (j0, j1) if abs(j) <= X]) if j1 - j0 <= 1 \
                    else 2 * max(0, min(j1, X) - j0 + 1)
            bound = 3 + 4 * nX + 16 * (X + 1) / (3 * nX)
            assert count <= bound
        print(f"Prop 7.3: R={R}: block counts within 3+4n(X)+16(X+1)/(3n(X)) for X up to 1e9")


def check_moments():
    def moment(p):
        return sum(Fr(comb(p, i)) * (Fr(comb(i, i // 2), 2 ** i) if i % 2 == 0 else 0)
                   for i in range(p + 1))
    m2, m4 = moment(2), moment(4)
    assert (m2, m4) == (Fr(3, 2), Fr(35, 8)) and m4 / m2**2 == Fr(35, 18)
    print(f"Section 7.4: E(1+cos)^2 = {m2}, E(1+cos)^4 = {m4}, ratio = {m4 / m2**2}")


def check_AO_kappa():
    worst = 0.0
    for n in (1, 2, 5, 20):
        for N in (3, 10, 50):
            centers = [Fr(2 * j + 1, 2 * N) for j in range(-N * N - 1, N * N + 1)]
            half = Fr(1, n * N)
            for _ in range(200):
                ell = Fr(1, N) + Fr(random.randint(1, 4000), 1000 * N)
                x0 = Fr(random.randint(-1000 * N, 1000 * N), 1000 * N)
                pieces = [(max(cc - half, x0), min(cc + half, x0 + ell)) for cc in centers
                          if cc + half > x0 and cc - half < x0 + ell]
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
