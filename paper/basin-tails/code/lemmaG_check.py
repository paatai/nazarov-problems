"""Evaluates the exact right-hand side of the bound (4.1) in the proof of Lemma 4.1 of the paper:
  -log P <= log 2 + 4(K+1) + 2(K+1)*Lam - sum_{k<=K} log k!,
with eps' = 2^{-(N+1)} / (100 N sqrt((N+1)!)), K = least integer >= N+1 with (K+1)! >= 16 pi / eps'^2,
Lam = log(2(K+1)/eps'). Also checks the intermediate inequalities used in the proof. Evidence only."""
from math import lgamma, log, pi


def lfact(m):
    return lgamma(m + 1)


def bound(N):
    leps = -(N + 1) * log(2) - log(100 * N) - 0.5 * lfact(N + 1)
    target = log(16 * pi) - 2 * leps
    K = N + 1
    while lfact(K + 1) < target:
        K += 1
    Lam = log(2 * (K + 1)) - leps
    s = sum(lfact(k) for k in range(K + 1))
    rhs = log(2) + 4 * (K + 1) + 2 * (K + 1) * Lam - s
    Delta = target - lfact(N + 1)
    return K, Lam, rhs, Delta


if __name__ == '__main__':
    worst = -1e9
    for N in list(range(100, 2001)) + [5000, 10**4, 3 * 10**4]:
        K, Lam, rhs, Delta = bound(N)
        assert K + 1 <= 1.4 * N, N
        assert Delta <= 1.7 * N, N
        assert Lam <= 0.5 * N * log(N) + 0.44 * N, N
        c = (rhs - 0.5 * N * N * log(N)) / N ** 2
        worst = max(worst, c)
        if N in (100, 200, 500, 1000, 2000, 5000, 10**4, 3 * 10**4):
            print(f"N={N:6d} K={K:6d} (K-N)/(N/logN)={(K - N) / (N / log(N)):.3f} "
                  f"[-log P - N^2 logN/2]/N^2 <= {c:.4f}")
    print(f"max over tested N of [-log P - N^2 log N/2]/N^2: {worst:.4f} (proof uses 4)")
