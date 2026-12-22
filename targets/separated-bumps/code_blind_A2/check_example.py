"""Curated by Paata Ivanisvili

Numerical check of the example in Section 8.2 of the blind reconstruction A2 (Hilbert transform on the line).
Not part of any proof.

P_k = [0,4^-k), u = 4^N on P_N, t_j = sup{t : Phi(t) <= 4^j}, L_k = 4^N/t_{N-k}, v = L_k^{1-p} on P_k minus P_{k+1}.
Computed: the largest value of ||u||_{Phi,Q}^{p-1} <v>_Q and of <u>_Q (sup_Q v)^{p'-1} over random intervals Q (claim:
at most 16^{p-1} and 16), and int |Hu|^p v, which must grow like I (bounded in N if I is finite, unbounded if I is infinite).
"""
import math
import random


def log_t(target, d):
    """log of sup{t >= 1 : t (1+log t)^d <= e^target}; Phi = 0 on [0,1), so the value is >= 0"""
    lo, hi = 0.0, max(target, 0.0)
    for _ in range(80):
        mid = (lo + hi) / 2
        if mid + d * math.log(1 + mid) <= target:
            lo = mid
        else:
            hi = mid
    return lo


def example(N, d, p, trials, rng):
    L4 = math.log(4)
    lt = [log_t(j * L4, d) for j in range(N + 1)]
    lL = [N * L4 - lt[N - k] for k in range(N + 1)]                  # log L_k
    v = [math.exp((1 - p) * x) for x in lL]
    left = [4.0 ** -(k + 1) for k in range(N)] + [0.0]               # P_k minus P_{k+1} = [left_k, 4^-k)
    k1 = k2 = 0.0
    q = p / (p - 1)
    for _ in range(trials):
        size = 4.0 ** rng.uniform(-N - 2, 2)
        a = rng.choice((0.0, -size * rng.random(), rng.random() * 4.0 ** -N))
        b = a + size
        over = min(b, 4.0 ** -N) - max(a, 0.0)
        if over <= 0:
            continue
        mv, sv = 0.0, 0.0
        for k in range(N + 1):
            w = min(b, 4.0 ** -k) - max(a, left[k])
            if w > 0:
                mv += w * v[k]
                sv = max(sv, v[k])
        log_norm = N * L4 - log_t(math.log(size / over), d)
        k1 = max(k1, math.exp((p - 1) * log_norm) * mv / size)
        k2 = max(k2, 4.0 ** N * over / size * sv ** (q - 1))
    lhs = 0.0
    for k in range(N):                                               # Hu(x) = (4^N/pi) log(x/(x-4^-N)) for x > 4^-N
        m = 400
        for i in range(m):
            x = 4.0 ** -k * (0.25 + 0.75 * (i + 0.5) / m)
            z = 4.0 ** -N / x
            lhs += (-math.log1p(-z) / z / x / math.pi) ** p * v[k] * 0.75 * 4.0 ** -k / m
    low = 0.75 * math.pi ** -p * sum(math.exp((p - 1) * (lt[j] - j * L4)) for j in range(1, N + 1))
    return k1, k2, lhs, low


if __name__ == "__main__":
    rng = random.Random(5)
    for name, d, p in (("t(1+log t)^2, p=2  (I = 1) ", 2, 2.0), ("t(1+log t),   p=2  (I = oo)", 1, 2.0),
                       ("t(1+log t),   p=3  (I = 1) ", 1, 3.0), ("t(1+log t)^2, p=1.5 (I = oo)", 2, 1.5)):
        print(name)
        for N in (4, 16, 64, 160):
            k1, k2, lhs, low = example(N, d, p, 4000, rng)
            print(f"   N={N:4d}: K_1 / 16^(p-1) >= {k1 / 16 ** (p - 1):.3f},  K_2 / 16 >= {k2 / 16:.3f} (both must be <= 1);"
                  f"  int |Hu|^p v = {lhs:.4f} >= lower bound {low:.4f}")
