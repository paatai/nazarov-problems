"""Auditor 1 (v2): independent check of Lemma 8.1 and Remark 8.2(a). Output: check_gain.txt.

The inequality of Lemma 8.1 is proved fibrewise (for each omega), so it suffices to test one
fibre G = E_omega.  T is replaced by Z/K with K = 720, so that N runs over all divisors of 720
(odd and even).  All quantities are multiplied by K and compared exactly with Fractions.
Run: nice -n 10 timeout 600 python3 check_gain.py > check_gain.txt
"""
from fractions import Fraction as Fr
import random

import numpy as np

K = 720
DIVS = [d for d in range(1, K + 1) if K % d == 0]
rng = random.Random(20261209)
nrng = np.random.default_rng(20261209)


def terms(G, N, j, gam, bet):
    """Return K*(LHS, W\\G, G&B_gam, G&B_bet, last) for the fibre G (bool array), s = j/K."""
    L = K // N
    cnt = G.reshape(N, L).sum(axis=1)
    lhs = int(np.count_nonzero(np.roll(G, j) & ~G))
    white_g = [Fr(int(c), K) >= gam * Fr(1, N) for c in cnt]
    white_b = [Fr(int(c), K) >= bet * Fr(1, N) for c in cnt]
    w_minus = sum(L - int(c) for c, w in zip(cnt, white_g) if w)
    e_bg = sum(int(c) for c, w in zip(cnt, white_g) if not w)
    e_bb = sum(int(c) for c, w in zip(cnt, white_b) if not w)
    last = Fr(j * N, K) / bet * int(cnt.sum())
    return lhs, w_minus, e_bg, e_bb, last


def random_set():
    kind = rng.randrange(4)
    if kind == 0:
        return nrng.random(K) < rng.random()
    if kind == 1:
        G = np.zeros(K, bool)
        for _ in range(rng.randrange(1, 12)):
            a = rng.randrange(K)
            G[(a + np.arange(rng.randrange(1, K // 3))) % K] = True
        return G
    if kind == 2:
        N = rng.choice(DIVS[1:])
        L = K // N
        G = np.zeros(K, bool)
        for i in range(N):
            if rng.random() < 0.5:
                k = rng.randrange(L + 1)
                G[i * L: i * L + k] = True
        return G
    G = nrng.random(K) < 0.02
    G[: rng.randrange(K)] |= nrng.random(1)[0] < 0.5
    return G


def rnd_threshold():
    r = rng.random()
    if r < 0.1:
        return Fr(1)
    if r < 0.2:
        return Fr(1, rng.randrange(1, 9))
    return Fr(rng.randrange(1, 1000), 1000)


worst = Fr(-10 ** 9)
worst1 = Fr(-10 ** 9)
need_last = {}
trials = 0
for _ in range(12000):
    G = random_set()
    N = rng.choice(DIVS[:20]) if rng.random() < 0.7 else rng.choice(DIVS)
    j = rng.randrange(0, K // N + 1)
    gam, bet = rnd_threshold(), rnd_threshold()
    lhs, wm, ebg, ebb, last = terms(G, N, j, gam, bet)
    rhs = wm + ebg + ebb + last
    worst = max(worst, lhs - rhs)
    if lhs > wm + ebg + ebb:
        need_last[N] = need_last.get(N, 0) + 1
    if N == 1:
        worst1 = max(worst1, Fr(lhs - (wm + ebg)))
    trials += 1
for _ in range(3000):
    G = random_set()
    j = rng.randrange(0, K + 1)
    gam = rnd_threshold()
    lhs, wm, ebg, _, _ = terms(G, 1, j, gam, Fr(1))
    worst1 = max(worst1, Fr(lhs - (wm + ebg)))
    trials += 1

print(f"[1] Lemma 8.1, first inequality, {trials - 3000} random fibres, N | {K}: "
      f"max(LHS - RHS) = {worst}  -> {'PASS' if worst <= 0 else 'FAIL'}")
print(f"[2] Lemma 8.1, N = 1 inequality (all 0 <= s <= 1): max(LHS - RHS) = {worst1}  "
      f"-> {'PASS' if worst1 <= 0 else 'FAIL'}")

ok = True
G = np.zeros(K, bool)
G[: K // 2] = True
for gam in (Fr(1, 2), Fr(1, 3), Fr(1, 100)):
    lhs, wm, ebg, _, _ = terms(G, 1, K // 2, gam, Fr(1))
    ok &= (lhs == K // 2 == wm + ebg)
print(f"[3] Remark 8.2(a), N = 1 example: both sides 1/2 -> {'PASS' if ok else 'FAIL'}")

ok = True
for N in [d for d in DIVS if d % 2 == 0 and d <= 360]:
    L = K // N
    G = np.zeros(K, bool)
    for i in range(0, N, 2):
        G[i * L:(i + 1) * L] = True
    for j in range(0, L + 1):
        lhs, wm, ebg, ebb, last = terms(G, N, j, Fr(1), Fr(1))
        ok &= (wm == ebg == ebb == 0) and (lhs == last == Fr(j * N, 2))
print(f"[4] Remark 8.2(a), even N example: equality with only the last term nonzero -> {'PASS' if ok else 'FAIL'}")

ok = True
for N in [d for d in DIVS if 2 <= d <= 360]:
    L = K // N
    G = np.zeros(K, bool)
    G[:L] = True
    for j in range(0, L + 1):
        lhs, wm, ebg, ebb, last = terms(G, N, j, Fr(1), Fr(1))
        ok &= (wm == ebg == ebb == 0) and (lhs == last == j)
print(f"[5] every N >= 2 (odd too), E = Omega x J_0, gamma = beta = 1: Delta_s = s = last term, "
      f"other terms 0 -> {'PASS' if ok else 'FAIL'}")
print(f"[6] fibres where the last term was needed, by N (N >= 2 only): "
      f"{dict(sorted((k, v) for k, v in need_last.items() if k >= 2))}")
print(f"    N = 1 never needs it: {1 not in need_last}")
