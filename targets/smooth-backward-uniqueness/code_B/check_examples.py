"""Checks of the example weight sequences in constructor_B.md (evidence only; the proofs are analytic).

(a) Denjoy-type sequences m_k = prod_{i=1}^p (log_i(k + c_i))^k, c_i = exp_i(1): second differences of log m_k >= 0
    (log-convexity of m = M/k!) for k <= 2*10^5, p = 1, 2, 3.
(b) The sequence of Remark 6.3: M_0 = 1, M_k/M_{k-1} = 4 for 1 <= k <= 4 and = k_{n+1} for k_n < k <= k_{n+1},
    k_n = 2^(2^n).  Partial sums of sum M_{k-1}/M_k (diverges: ~ number of blocks) and of sum 1/(k g_k),
    g_k = max_{i<=k} (M_i/i!)^(1/i) (converges); also the bound m_{2k_n}^{1/(2k_n)} >= sqrt(k_n/(4e)) used in the
    text, and the resulting analytic bound sum_{n>=1} (1 + log k_n) sqrt(4e/k_n) for the blocks [2k_n, 2k_{n+1}).
"""
import math

import mpmath as mp


def iterlog(x, i):
    for _ in range(i):
        x = mp.log(x)
    return x


def iterexp1(i):
    x = mp.mpf(1)
    for _ in range(i):
        x = mp.e ** x
    return x


def part_a():
    mp.mp.dps = 40
    for p in (1, 2, 3):
        cs = [iterexp1(i) for i in range(1, p + 1)]

        def F(k):
            k = mp.mpf(k)
            return k * sum(mp.log(iterlog(k + cs[i - 1], i)) for i in range(1, p + 1))

        worst = mp.inf
        ks = list(range(1, 2000)) + list(range(2000, 200001, 997))
        for k in ks:
            sd = F(k + 1) - 2 * F(k) + F(k - 1)
            worst = min(worst, sd)
        print(f"(a) p={p}: min second difference of log m_k over sampled k in [1, 2e5] = {mp.nstr(worst, 6)} (>= 0 expected)")


def part_b(KMAX=3_000_000):
    kn = [2, 4, 16, 256, 65536, 2 ** 32]

    def ratio(k):
        if k <= 4:
            return 4.0
        for n in range(1, len(kn) - 1):
            if kn[n] < k <= kn[n + 1]:
                return float(kn[n + 1])
        raise ValueError

    logM = 0.0
    S_ratio = 0.0
    S_g = 0.0
    g = 0.0
    report = {16, 256, 512, 65536, 131072, 1_000_000, KMAX}
    checks = {2 * 16, 2 * 256, 2 * 65536}
    for k in range(1, KMAX + 1):
        r = ratio(k)
        logM += math.log(r)
        S_ratio += 1.0 / r
        logm = logM - math.lgamma(k + 1)
        g = max(g, math.exp(logm / k))
        S_g += 1.0 / (k * g)
        if k in checks:
            lb = math.sqrt((k // 2) / (4 * math.e))
            print(f"(b) k=2k_n={k}: m_k^(1/k) = {math.exp(logm / k):.4f} >= sqrt(k_n/(4e)) = {lb:.4f}")
        if k == 7:
            S_g_head = S_g
        if k in report:
            print(f"(b) k={k:8d}: sum_(i<=k) M_(i-1)/M_i = {S_ratio:9.4f}   sum_(i<=k) 1/(i g_i) = {S_g:.6f}   g_k = {g:.3f}")
    # analytic bound used in the text: the block [2k_n, 2k_{n+1}) contributes <= (1 + log k_n) sqrt(4e/k_n), n >= 1
    tail = 0.0
    for n in range(1, 40):
        logkn = (2 ** n) * math.log(2)
        tail += math.exp(math.log(1 + logkn) + 0.5 * (math.log(4 * math.e) - logkn))
    print(f"(b) sum_(k<8) 1/(k g_k) = {S_g_head:.6f};  analytic bound for sum_(k>=8) 1/(k g_k): <= {tail:.4f}")


if __name__ == "__main__":
    part_a()
    part_b()
