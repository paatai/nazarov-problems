"""Pathwise checks of the deterministic inequalities used in constructor_A.md (audit).

Star (Lemma 2.5(c)): while ell holds 1, every centre value c_j satisfies v1 <= c_j <= 1-(1-v1)^j.
Broom, at every hub update j (time t, K originals of which K1 in U_1, A_{j-1}=min previous hub values,
Y*_{j-1}=max(0, previous hub values)):
  (B.9-2)  y_j >= M_3(1^{K1}, 0^{K-K1+1}, A_{j-1}^{n-K})         [monotonicity lower bound]
  (B.9-3/4) y_j >= A_{j-1} / (1 + sqrt((K+1)/(n-K)))             [tail / post-T1 lower bound]
  (B.8)    for p=2: y_j <= (K1 + (n+1-K) Y*_{j-1})/(n+1)
Also Lemma 2.1(e),(f) closed forms against the numerical p-mean.
"""
import math
import numpy as np
from numba import njit
from sim_audit import pmean


def check_closed_forms():
    worst = 0.0
    rng = np.random.default_rng(1)
    for _ in range(2000):
        p = 1.05 + 10 * rng.random()
        m = int(rng.integers(2, 5000))
        v1 = 1 / (1 + (m - 1) ** (1 / (p - 1)))
        xs = np.array([1.0, 0.0])
        ws = np.array([1.0, m - 1.0])
        worst = max(worst, abs(pmean(xs, ws, 2, p) - v1))
        c = rng.random()
        xs = np.array([1.0, c])
        worst = max(worst, abs(pmean(xs, ws, 2, p) - (c + (1 - c) * v1)))
        A = rng.random()
        cc = int(rng.integers(1, 3000))
        r = int(rng.integers(1, 3000))
        xs = np.array([0.0, A])
        ws = np.array([float(cc), float(r)])
        f = A * r ** (1 / (p - 1)) / (r ** (1 / (p - 1)) + cc ** (1 / (p - 1)))
        worst = max(worst, abs(pmean(xs, ws, 2, p) - f))
    print("Lemma 2.1(e),(f): max |closed form - numerical p-mean| =", worst)


@njit(cache=True)
def star_centre_check(n, p, seed):
    np.random.seed(seed)
    N = n + 1
    v1 = 1.0 / (1.0 + (n - 1) ** (1.0 / (p - 1.0)))
    leaf = np.zeros(n)
    leaf[0] = 1.0
    c = 0.0
    j = 0
    viol = 0
    while True:
        v = np.random.randint(0, N)
        if v == n:
            j += 1
            ws = np.ones(n)
            c = pmean(leaf, ws, n, p)
            if c < v1 - 1e-12 or c > 1 - (1 - v1) ** j + 1e-12:
                viol += 1
        else:
            leaf[v] = c
            if v == 0:
                return viol, j


@njit(cache=True)
def broom_check(n, k, L, p, seed, T_end):
    np.random.seed(seed)
    N = n + L + 1
    f = np.zeros(n)
    f[:k] = 1.0
    hub = 0.0
    z = np.zeros(L + 2)
    inU1 = np.zeros(n, np.uint8)
    orig = np.ones(n, np.uint8)
    s1 = -1
    K = n
    K1 = 0
    Amin = 1e9
    Ystar = 0.0
    v2 = 0
    v34 = 0
    v8 = 0
    nup = 0
    xs3 = np.zeros(3)
    ws3 = np.zeros(3)
    wsn = np.ones(n + 1)
    buf = np.zeros(n + 1)
    for t in range(1, T_end + 1):
        v = np.random.randint(0, N)
        if v < n:
            if s1 > 0 and orig[v] == 1:
                orig[v] = 0
                K -= 1
                if inU1[v] == 1:
                    K1 -= 1
            f[v] = hub
        elif v == n:
            if s1 < 0:
                s1 = t
                for u in range(n):
                    if f[u] == 1.0:
                        inU1[u] = 1
                        K1 += 1
            for u in range(n):
                buf[u] = f[u]
            buf[n] = z[1]
            y = pmean(buf, wsn, n + 1, p)
            nup += 1
            if nup >= 2:
                if K >= 1:
                    xs3[0] = 1.0
                    ws3[0] = K1
                    xs3[1] = 0.0
                    ws3[1] = K - K1 + 1
                    xs3[2] = Amin
                    ws3[2] = n - K
                    lb = pmean(xs3, ws3, 3, p)
                    if y < lb - 1e-12:
                        v2 += 1
                lb34 = Amin / (1.0 + math.sqrt((K + 1.0) / (n - K)))
                if p == 3.0 and y < lb34 - 1e-12:
                    v34 += 1
                if p == 2.0:
                    ub = (K1 + (n + 1 - K) * Ystar) / (n + 1.0)
                    if y > ub + 1e-12:
                        v8 += 1
            hub = y
            if y < Amin:
                Amin = y
            if y > Ystar:
                Ystar = y
        else:
            j = v - n
            if j == L:
                z[j] = z[j - 1] if L > 1 else hub
            elif j == 1:
                z[1] = 0.5 * (hub + z[2])
            else:
                z[j] = 0.5 * (z[j - 1] + z[j + 1])
    return v2, v34, v8, nup


if __name__ == "__main__":
    check_closed_forms()
    tot = 0
    for n in [50, 1000]:
        for p in [2.0, 3.0, 7.2877]:
            for s in range(200):
                viol, j = star_centre_check(n, p, s)
                tot += viol
    print("Lemma 2.5(c) violations (star, n in {50,1000}, p in {2,3,7.29}, 200 runs each):", tot)
    for (n, L) in [(2000, 45), (8000, 90)]:
        k = math.ceil(0.22 * n)
        N = n + L + 1
        for p in [2.0, 3.0]:
            V = np.zeros(3, np.int64)
            ups = 0
            for s in range(20):
                v2, v34, v8, nup = broom_check(n, k, L, p, 100 + s, int(3 * N * math.log(n)))
                V += np.array([v2, v34, v8])
                ups += nup
            print(f"broom n={n} p={p}: violations (B.9-2, B.9-3/4, B.8) = {V.tolist()} over {ups} hub updates")
