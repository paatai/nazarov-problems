"""Lemma 8.4 of main.tex on random data (double precision, dynamic program; validated against brute force).

For random w = (0, w_1..w_N), w_t pairwise distinct on T, and b >= 3:
  (a) all mutual distances of Y = Y_{L,b}(w) are >= Delta_Y = b^{1-L} min{d(w), 1 - 1/b};
  (8.2) I_1(w^{(M)}) >= 2^{-(N-1-M)} I_1(w) for 0 <= M <= N-1;
  (b) I_1(Y) >= (1 - 1/b)^{L-1} I_1(w)^L.
Also reports, for information only, the worst ratio for 1 < b < 3 (Remark 8.5 says some lower bound on b is needed).
"""
import math
import random

import numpy as np

from lib4 import log_I_brute

random.seed(20261220)


def logI1(y):
    y = np.asarray(y, dtype=complex)
    q = len(y) - 1
    F = np.full(q + 1, np.inf)
    F[0] = 0.0
    for t in range(1, q + 1):
        lg = np.log(np.abs(y[t] - y[:t]))
        F[t] = np.min(F[:t] + np.cumsum(lg[::-1])[::-1])
    return F[q] - np.sum(np.log(np.abs(y[1:] - y[0])))


def make_stack(w, L, b):
    N = len(w) - 1
    return [0j] + [b ** (k - L) * w[t] for k in range(1, L + 1) for t in range(1, N + 1)]


def rand_w(N, mode):
    if mode == "uniform":
        ang = [random.uniform(0, 2 * math.pi) for _ in range(N)]
    elif mode == "clustered":  # several points close together
        c = random.uniform(0, 2 * math.pi)
        ang = [c + random.gauss(0, 0.05) for _ in range(N)]
    else:  # perturbed roots of unity in random order
        ang = [2 * math.pi * j / N + random.gauss(0, 0.02) for j in range(N)]
        random.shuffle(ang)
    return [0j] + [complex(math.cos(a), math.sin(a)) for a in ang]


# validate the DP against brute force
for _ in range(200):
    N, L, b = random.randint(2, 4), random.randint(1, 3), random.choice([3.0, 1.5, 7.0])
    Y = make_stack(rand_w(N, random.choice(["uniform", "clustered", "roots"])), L, b)
    if len(Y) - 1 <= 12:
        assert abs(logI1(Y) - log_I_brute(Y, 0.0, "float")) < 1e-9
print("DP agrees with brute force on 200 random stacks (q <= 12)")

viol_a = viol_trunc = viol_b = 0
worst_b = -np.inf
trials = 0
for _ in range(3000):
    N = random.randint(2, 7)
    L = random.randint(1, 4)
    b = random.choice([3.0, 3.0, 3.2, 4.0, 6.0, 10.0, 50.0])
    w = rand_w(N, random.choice(["uniform", "clustered", "roots"]))
    W = np.array(w[1:])
    d = np.min(np.abs(W[:, None] - W[None, :])[np.triu_indices(N, 1)])
    Y = np.array(make_stack(w, L, b))
    q = len(Y) - 1
    DeltaY = b ** (1 - L) * min(d, 1 - 1 / b)
    if np.min(np.abs(Y[:, None] - Y[None, :])[np.triu_indices(q + 1, 1)]) < DeltaY * (1 - 1e-12):
        viol_a += 1
    lw = logI1(w)
    for M in range(0, N):
        if logI1(w[: M + 2]) < -(N - 1 - M) * math.log(2) + lw - 1e-9:
            viol_trunc += 1
    gap = logI1(Y) - ((L - 1) * math.log(1 - 1 / b) + L * lw)
    worst_b = max(worst_b, -gap)
    if gap < -1e-9:
        viol_b += 1
    trials += 1
print(f"b >= 3: {trials} random (w, L, b): violations of (a): {viol_a}, of (8.2): {viol_trunc}, of (b): {viol_b};"
      f" smallest log-margin in (b): {-worst_b:.3e}")

print("information only, 1 < b < 3 (worst log I_1(Y) - log[(1-1/b)^(L-1) I_1(w)^L] over 1500 random trials each):")
for b in [1.2, 1.5, 2.0, 2.5, 2.9]:
    worst = np.inf
    for _ in range(1500):
        N, L = random.randint(2, 6), random.randint(2, 4)
        w = rand_w(N, random.choice(["uniform", "clustered", "roots"]))
        gap = logI1(make_stack(w, L, b)) - ((L - 1) * math.log(1 - 1 / b) + L * logI1(w))
        worst = min(worst, gap)
    print(f"  b={b}: worst log-margin {worst:+.3f}")
