"""Evidence only: exact value of the lower bound of Lemma 5.1 (blind_reconstruction_A.md, section 5) for the
event {exists lambda != 0 : lambda f satisfies the hypothesis of G4}, with the smallest admissible K.

  -log P <= log 2 + 4(K+1) - 2 sum_{k<=K} log delta_k,  delta_k = min(1, beta / (2(K+1) rho_k)),
  rho_k = S^k / sqrt(k!),  S = R + 1/2,  beta = (R/2)^N / (100 N sqrt(N!)),
  K >= N minimal with sum_{k>K} rho_k <= beta / (2 sqrt(pi)).

Prints -log P / N^2 for R = sqrt(N)/3 and (-log P - N^2 log(N)/2) / N^2 for R = 1/2.
Run: nice -n 10 python3 g5_cost.py
"""
import numpy as np
from scipy.special import gammaln, logsumexp


def cost(N, R):
    S = R + 0.5
    logbeta = N * np.log(R / 2) - np.log(100 * N) - 0.5 * gammaln(N + 1)
    kmax = int(max(4 * np.e * S**2, 4 * N)) + 200
    k = np.arange(kmax + 1)
    logrho = k * np.log(S) - 0.5 * gammaln(k + 1)
    # tail sums T[K] = log sum_{k>K} rho_k, computed backwards; terms beyond kmax are negligible here
    rev = np.logaddexp.accumulate(logrho[::-1])[::-1]  # rev[j] = log sum_{k>=j} rho_k
    target = logbeta - np.log(2 * np.sqrt(np.pi))
    K = N
    while rev[K + 1] > target:
        K += 1
    logdelta = np.minimum(0.0, logbeta - np.log(2 * (K + 1)) - logrho[: K + 1])
    return np.log(2) + 4 * (K + 1) - 2 * logdelta.sum(), K


if __name__ == "__main__":
    print(f"{'N':>7} {'K/N(a)':>7} {'-logP/N^2 (R=sqrt(N)/3)':>25} {'K/N(b)':>7} {'(-logP - N^2 logN/2)/N^2 (R=1/2)':>34}")
    for N in (10, 30, 100, 300, 1000, 3000, 10000, 30000):
        ca, Ka = cost(N, np.sqrt(N) / 3)
        cb, Kb = cost(N, 0.5)
        print(f"{N:7d} {Ka / N:7.3f} {ca / N**2:25.4f} {Kb / N:7.3f} {(cb - 0.5 * N**2 * np.log(N)) / N**2:34.4f}")
