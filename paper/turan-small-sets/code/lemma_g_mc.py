"""Monte Carlo check of Lemma G (constructor_B.md, Section 3).

X = <a, u>, Y = <b, u> with u standard complex Gaussian, ||b|| >= K ||a||.
Claim: P(|Y| < (K/10)|X|) <= 0.02.  WLOG ||a|| = 1, K = 1 (the event is
scale invariant), and the law of (X, Y) depends only on B = ||b|| >= 1 and
rho = |<b,a>|^2 / B^2 in [0, 1].  We scan a grid of (B, rho), including the
analytic worst cases, and report the largest empirical failure probability.
"""
import numpy as np

rng = np.random.default_rng(12345)
NS = 2_000_000


def cn(size, var=1.0):
    return np.sqrt(var / 2) * (rng.standard_normal(size) + 1j * rng.standard_normal(size))


def fail_prob(B, rho, c0=0.1):
    alpha = np.sqrt(rho) * B
    sigma2 = (1 - rho) * B * B
    X = cn(NS)
    V = cn(NS, sigma2) if sigma2 > 0 else 0.0
    Y = alpha * X + V
    return np.mean(np.abs(Y) < c0 * np.abs(X))


def main():
    worst = (0.0, None)
    rows = []
    for B in [1.0, 1.05, 1.2, 1.5, 2.0, 3.0]:
        for rho in [0.0, 0.25, 0.5, 0.5001, 0.6, 0.75, 0.9, 0.99, 1.0]:
            p = fail_prob(B, rho)
            rows.append((B, rho, p))
            if p > worst[0]:
                worst = (p, (B, rho))
    for B, rho, p in rows:
        print(f"B={B:5.2f} rho={rho:6.4f} fail={p:.5f}")
    print(f"max empirical failure probability {worst[0]:.5f} at (B, rho) = {worst[1]}; claimed bound 0.02")


if __name__ == "__main__":
    main()
