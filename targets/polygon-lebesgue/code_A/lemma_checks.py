"""Numerical sanity checks of Lemma 4 (separation for convergents) and Lemma 6(iii) (pair sum Sigma_2)
of constructor_A.md.  Evidence only.

Lemma 4:  min_{0<d<q_n} d*||d p_n/q_n||  >=  1/(A_n+2).
Lemma 6(iii): Sigma_2 = sum_{k != k' in K_q} 1/(|k||k'| ||p(k-k')/q||)  <=  (64/c) L^2 (L + log(1/c)),  L = log q + 2.
"""
import numpy as np


def convergents(a):
    p0, q0, p1, q1 = 1, 0, a[0], 1  # a[0] = a_0
    out = [(p1, q1)]
    for ai in a[1:]:
        p0, q0, p1, q1 = p1, q1, ai * p1 + p0, ai * q1 + q0
        out.append((p1, q1))
    return out


def sep_const(p, q):
    d = np.arange(1, q, dtype=np.int64)
    r = (d * p) % q
    dist = np.minimum(r, q - r) / q
    return float(np.min(d * dist))


def sigma2(p, q):
    K = np.array([k for k in range(-(q - 1) // 2 if q % 2 else -(q // 2) + 1, q // 2 + 1) if k != 0], dtype=np.int64)
    tot = 0.0
    for k in K:
        kp = K[K != k]
        r = (p * (k - kp)) % q
        dist = np.minimum(r, q - r) / q
        tot += np.sum(1.0 / (abs(k) * np.abs(kp) * dist))
    return tot


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    cases = {
        "golden": [0] + [1] * 30,
        "const10": [0] + [10] * 8,
        "liouville": [0, 1, 2, 1, 3, 1, 2, 1, 1, 2, 5000, 1, 1, 1],
        "twobig": [0, 1, 1, 1, 1, 500, 1, 1, 200, 1, 1, 1],
        "random": [0] + [max(1, int(1 / rng.random())) for _ in range(25)],
    }
    print("# Lemma 4: worst ratio  min_d d||dp/q|| * (A_n+2)  (must be >= 1)")
    for name, a in cases.items():
        worst = np.inf
        for n, (p, q) in enumerate(convergents(a)):
            if q < 2 or q > 3_000_000 or n == 0:
                continue
            A = max(a[1:n + 1])
            worst = min(worst, sep_const(p, q) * (A + 2))
        print("%-10s %.4f" % (name, worst))
    print("# Lemma 6(iii): Sigma_2 vs bound (64/c) L^2 (L+log(1/c)), c = 1/(A_n+2)")
    for name in ("golden", "const10", "random"):
        a = cases[name]
        for n, (p, q) in enumerate(convergents(a)):
            if q < 20 or q > 2500 or n == 0:
                continue
            A = max(a[1:n + 1])
            c = 1.0 / (A + 2)
            L = np.log(q) + 2
            s2 = sigma2(p, q)
            bound = 64 / c * L ** 2 * (L + np.log(1 / c))
            print("%-8s q=%5d  Sigma_2=%10.2f  bound=%12.1f  ratio=%.4f  Sigma_2/(L^3/c)=%.3f" % (name, q, s2, bound, s2 / bound, s2 * c / L ** 3))
