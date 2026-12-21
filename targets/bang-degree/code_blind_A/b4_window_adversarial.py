#!/usr/bin/env python3
"""Evidence for B4 (window lemma).

For a weight A with A(j)/j -> oo, q > 0, c in (0,1], and any non-decreasing A' with
M'_j >= c q^j M_j (j >= 1), Section 5 proves, for integers N > L >= 0,
    excess := S_{A'}(L,N) - S_A(L,N)/q <= R_L,
    R_L = c^{-1/L} L / (e q M_L^{1/L})  (L >= 1),   R_0 = log(1/c)/(c q A(1)).
We search adversarially for A' maximizing the excess:
  * family F(x, i1): b_i = x for i <= i1 (i1 >= L+1), then the smallest admissible non-decreasing
    continuation (greedy);
  * random hill-climbing on log b from the best family member, keeping monotonicity and the
    cumulative constraint.
Printed: the largest excess/R_L found (the lemma predicts <= 1).

Usage: nice -n 10 python3 b4_window_adversarial.py
"""
import math
import random

import numpy as np

random.seed(12345)
np.random.seed(12345)


def weights(name, n):
    j = np.arange(1, n + 1, dtype=float)
    if name == "jlog(j+e)":
        return j * np.log(j + math.e)
    if name == "j^1.3":
        return j ** 1.3
    if name == "jlog^2(j+e)":
        return j * np.log(j + math.e) ** 2
    if name == "plateaus":
        # piecewise constant, jumps at j = 2^k, A(j)/j -> oo
        out = np.empty(n)
        for i in range(n):
            k = int(math.log2(i + 1))
            out[i] = 2 ** (k + 1) * (k + 1)
        return out
    if name == "random":
        h = np.cumsum(np.random.exponential(0.05, n)) + 0.5
        return np.maximum.accumulate(j * h)
    raise ValueError(name)


def R_L(A, q, c, L):
    if L == 0:
        return math.log(1 / c) / (c * q * A[0])
    logM = float(np.sum(np.log(A[:L])))
    return c ** (-1.0 / L) * L / (math.e * q * math.exp(logM / L))


def feasible(beta, alpha_cum, logc):
    if np.any(np.diff(beta) < -1e-12):
        return False
    return bool(np.all(np.cumsum(beta) >= logc + alpha_cum - 1e-9))


def greedy_from(prefix_beta, alpha, logc, N):
    """Extend prefix (log b_1..log b_k) to length N with the smallest admissible non-decreasing values."""
    beta = list(prefix_beta)
    s_beta = sum(beta)
    s_alpha = float(np.sum(alpha[: len(beta)]))
    for i in range(len(beta), N):
        s_alpha += alpha[i]
        need = logc + s_alpha - s_beta
        b = max(beta[-1], need)
        beta.append(b)
        s_beta += b
    return np.array(beta)


def excess(beta, a, L, N):
    return float(np.sum(np.exp(-beta[L:N]) - 1.0 / a[L:N]))


def search(A, q, c, L, N, climb_steps=3000):
    a = q * A[:N]
    alpha = np.log(a)
    alpha_cum = np.cumsum(alpha)
    logc = math.log(c)
    best, best_beta = -1e9, None
    x_min = max((logc + alpha_cum[j]) / (j + 1) for j in range(N))
    for i1 in sorted(set([L + 1, L + 2, L + 5, (L + N) // 2, N])):
        if i1 < L + 1 or i1 > N:
            continue
        # feasibility of the plateau up to i1
        xm = max((logc + alpha_cum[j]) / (j + 1) for j in range(i1))
        for x in np.linspace(xm, xm + 8.0, 161):
            beta = greedy_from([x] * i1, alpha, logc, N)
            if not feasible(beta, alpha_cum, logc):
                continue
            e = excess(beta, a, L, N)
            if e > best:
                best, best_beta = e, beta
    beta = best_beta.copy()
    step = 0.3
    for t in range(climb_steps):
        cand = beta.copy()
        i = random.randrange(N)
        cand[i] += random.gauss(0, step)
        # restore monotonicity locally
        cand = np.maximum.accumulate(cand) if random.random() < 0.5 else np.minimum.accumulate(cand[::-1])[::-1]
        if not feasible(cand, alpha_cum, logc):
            continue
        e = excess(cand, a, L, N)
        if e > best:
            best, beta = e, cand
        if t % 1000 == 999:
            step *= 0.6
    return best, x_min


def main():
    print("weight | q | c | L | N | max excess found | R_L | ratio")
    worst, worst_case, zero_case_max = 0.0, None, -1e9
    for name in ["jlog(j+e)", "j^1.3", "jlog^2(j+e)", "plateaus", "random"]:
        A = weights(name, 400)
        for q in (0.5, 1.0, 2.0):
            for c in (1.0, 0.1, 0.01):
                for L in (0, 1, 3, 10, 30, 100):
                    N = min(400, L + 150)
                    e, _ = search(A, q, c, L, N, climb_steps=1500)
                    R = R_L(A, q, c, L)
                    if R == 0:  # L = 0 and c = 1: the lemma says excess <= 0
                        zero_case_max = max(zero_case_max, e)
                        continue
                    ratio = e / R
                    if ratio > worst:
                        worst, worst_case = ratio, (name, q, c, L, N)
                    if L in (0, 10, 100) or ratio > 0.6:
                        print(f"{name} | {q} | {c} | {L} | {N} | {e:.4g} | {R:.4g} | {ratio:.3f}")
    print(f"\nlargest excess/R_L over all cases with R_L > 0: {worst:.3f} at {worst_case}")
    print(f"cases with R_L = 0 (L = 0, c = 1): largest excess found = {zero_case_max:.3g} (rounding level)")
    A = weights("jlog(j+e)", 4000)
    print("\nR_L for A = j log(j+e), q = 1, c = 1:", [(L, round(R_L(A, 1.0, 1.0, L), 4)) for L in (1, 10, 100, 1000, 3999)])


if __name__ == "__main__":
    main()
