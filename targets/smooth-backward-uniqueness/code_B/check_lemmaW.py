"""Exhaustive check of Lemma W (weighted Faa di Bruno inequality) on partitions.

Lemma W. Let m_0 = m_1 = 1, m log-convex, lambda_k = m_{k+1}/m_k (so 1 = lambda_0 <= lambda_1 <= ...).
For j >= 2, 2 <= l <= j, a composition a of j into l parts and an index i* of a maximal part:
    m_l * prod_i m_{a_i} * prod_{i != i*} lambda_{a_i}^{1/2} <= m_2^{l-1} * m_j .
The left side depends only on the multiset of parts (one maximal part excluded from the lambda product),
so it suffices to run over partitions.  We report max over all (j, partition) of
    log(LHS) - log(RHS)   (must be <= 0).
All arithmetic in log scale (float64); evidence only.
"""
import math
import random
import sys


def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield []
        return
    for p in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - p, p):
            yield [p] + rest


def check(logm, J, name):
    """logm[k] = log m_k for k = 0..J+1, with logm[0] = logm[1] = 0."""
    d = [logm[k + 1] - logm[k] for k in range(J + 1)]
    assert abs(logm[0]) < 1e-12 and abs(logm[1]) < 1e-12, name
    for k in range(1, J + 1):
        assert d[k] >= d[k - 1] - 1e-12, (name, k)
    worst = -1e300
    worst_arg = None
    for j in range(2, J + 1):
        for p in partitions(j):
            l = len(p)
            if l < 2:
                continue
            # p is nonincreasing; p[0] is a maximal part (excluded from the lambda product)
            lhs = logm[l] + sum(logm[a] for a in p) + 0.5 * sum(d[a] for a in p[1:])
            rhs = (l - 1) * logm[2] + logm[j]
            if lhs - rhs > worst:
                worst = lhs - rhs
                worst_arg = (j, tuple(p))
    print(f"{name:45s} J={J:3d}  max[log LHS - log RHS] = {worst:+.6f}  at {worst_arg}")
    return worst


def normalized(logm_raw):
    """Divide m_k by m_1^k so that m_1 = 1 (keeps log-convexity)."""
    c = logm_raw[1] - logm_raw[0]
    return [logm_raw[k] - logm_raw[0] - c * k for k in range(len(logm_raw))]


def main():
    J = int(sys.argv[1]) if len(sys.argv) > 1 else 36
    results = []
    # S1: m_k = (log(k+e))^k
    results.append(check(normalized([k * math.log(math.log(k + math.e)) for k in range(J + 2)]), J,
                         "S1 (log(k+e))^k"))
    # S2: Gevrey m_k = (k!)^{s-1}
    for s in (1.5, 2.0, 3.0):
        results.append(check(normalized([(s - 1) * math.lgamma(k + 1) for k in range(J + 2)]), J,
                             f"S2 Gevrey s={s}"))
    # S3: kinked increments d_k = 0 for k < K, D for k >= K
    for K in (1, 2, 3, 5, 8):
        for D in (0.1, 1.0, 5.0, 30.0):
            d = [0.0 if k < K else D for k in range(J + 2)]
            logm = [0.0]
            for k in range(J + 1):
                logm.append(logm[-1] + d[k])
            results.append(check(logm, J, f"S3 kink K={K} D={D}"))
    # S3b: two kinks
    for (K1, K2, D1, D2) in ((1, 4, 0.5, 6.0), (2, 3, 0.01, 10.0), (1, 2, 3.0, 3.5)):
        d = [0.0 if k < K1 else (D1 if k < K2 else D2) for k in range(J + 2)]
        logm = [0.0]
        for k in range(J + 1):
            logm.append(logm[-1] + d[k])
        results.append(check(logm, J, f"S3b kinks {K1},{K2},{D1},{D2}"))
    # S4: random nondecreasing increments, d_0 = 0
    rng = random.Random(12345)
    for trial in range(12):
        incs = sorted(rng.expovariate(1.0) * rng.choice([0.1, 1, 10]) for _ in range(J + 1))
        incs[0] = 0.0
        logm = [0.0]
        for k in range(J + 1):
            logm.append(logm[-1] + incs[k])
        results.append(check(logm, J, f"S4 random #{trial}"))
    print("overall max =", max(results), "(Lemma W predicts <= 0)")


if __name__ == "__main__":
    main()
