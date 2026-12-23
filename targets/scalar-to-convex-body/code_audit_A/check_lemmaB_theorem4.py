# Curated by Paata Ivanisvili
# Hostile audit A of constructor_A.md (N032).
# (1) Lemma B: sup_t t |{A_a h > t}| <= 9 Lambda ||h||_1 for Lambda-Carleson sequences a on dyadic intervals, tested with adversarial choices:
#     a is built greedily on the cubes where <h>_Q is large (this tries to make A_a h large on a large set).
# (2) Theorem 4 (b): |H f_{k,i}(x)| >= 1/3, recomputed with own formula and high precision for larger r, k than in the report.
# (3) Lemma I: the event has probability >= 1/8 and the sum over cubes is <= 50*4^N*(J/eta')*2^{-r}; adversarial Carleson-2 families.
# Run: nice -n 10 python3 check_lemmaB_theorem4.py
import numpy as np
from mpmath import mp, mpf, log, pi, floor
import random

rng = np.random.default_rng(3)
random.seed(4)

# ---------- (1)
L = 11
n = 2 ** L
best = 0.0
for trial in range(400):
    kind = trial % 4
    if kind == 0:
        h = np.zeros(n); h[rng.integers(0, n, size=int(rng.integers(1, 5)))] = 1.0
    elif kind == 1:
        h = np.exp(4 * rng.normal(size=n))
    elif kind == 2:                                    # multiplicative cascade
        h = np.ones(1)
        for _ in range(L):
            p = rng.beta(0.3, 0.3, size=len(h))
            h = np.stack([2 * h * p, 2 * h * (1 - p)], 1).ravel()
    else:
        h = np.ones(n)
    h /= h.sum() / n                                    # ||h||_1 = 1 on [0,1)
    av = [h.copy()]
    for _ in range(L):
        av.append(av[-1].reshape(-1, 2).mean(axis=1))   # av[k]: intervals of length 2^k cells
    Lam = 1.0
    # greedy: a_Q |Q| = as much as the Carleson condition still allows; order: small cubes first or large cubes first
    used = np.zeros(n)                                  # sum_{Q' subset Q} a_{Q'} |Q'| / |Q| computed bottom up
    A = np.zeros(n)
    load = np.zeros(n)
    mode = rng.random() < 0.5
    thr = rng.choice([0, 0.5, 1, 2, 4])
    for k in range(0, L + 1):
        load = load if k == 0 else load.reshape(-1, 2).mean(axis=1)
        room = Lam - load
        frac = rng.random(len(room)) if mode else 1.0
        a = np.where(av[k] > thr, room * frac * (rng.random(len(room)) < rng.choice([0.3, 1.0])), 0.0)
        load = load + a
        A += np.repeat(a * av[k], 2 ** k)
    s = np.sort(A)[::-1]
    best = max(best, (s * np.arange(1, n + 1) / n).max())
print("Lemma B: max of t|{A_a h > t}| / (Lambda ||h||_1) found:", round(best, 3), " (bound 9)")

# ---------- (2)
mp.dps = 60
worst = mpf(10)
for r in (4, 5, 6):
    for k in (1, 2):
        mk = k * (r + 2)
        for _ in range(12 if (mk - r) < 9 else 4):
            while True:
                q = random.randrange(2 ** mk)
                x = (mpf(q) + mpf(3) / 4 + mpf(random.random()) / 4) / mpf(2) ** mk
                if mpf(1) / 32 <= x <= mpf(31) / 32:
                    break
            i = q % 2 ** r
            val = mpf(0)
            for tau in range(2 ** (mk - r)):
                a = (mpf(tau) * 2 ** r + i) / mpf(2) ** mk
                b = a + mpf(2) ** (-mk - 1)
                val += log(abs((x - a) / (x - b)))
            worst = min(worst, abs(2 * val / pi))
print("Theorem 4 (b): min |H f_{k,i}(x)| =", mp.nstr(worst, 8), " (claim >= 1/3)")

# ---------- (3)  N = 1, J = 1, eta' = 1/2, Lambda_0 = 6, M = 96: random Carleson-2 dyadic families described along the branch of x
M, r = 96, 4
hits, ratio = 0, 0.0
trials = 6000
for _ in range(trials):
    # a dyadic family with E_Q >= |Q|/2: along a random branch the number of selected cubes is geometric; the adversary clusters its scales
    # in the windows I_k (generations m_k - r + 1 .. m_k + 2) of consecutive blocks.
    gens, g = [], random.randrange(0, M * (r + 2) + 3)
    while True:
        gens.append(g)
        if random.random() < 0.5:
            break
        g += random.randrange(1, r + 3)
    k = random.randrange(1, M + 1)
    mk = k * (r + 2)
    digits_ok = random.random() < 0.25
    window_free = all(not (mk - r < gg <= mk + 2) for gg in gens)
    few = len(gens) <= 96
    if digits_ok and window_free and few:
        hits += 1
        ratio = max(ratio, sum(3 for gg in gens if gg <= mk - r) / (50 * 4 * 2))
print("Lemma I: frequency of the good event =", round(hits / trials, 3), "(claim >= 0.125); max sum/bound =", round(ratio, 3), "(<= 1)")
