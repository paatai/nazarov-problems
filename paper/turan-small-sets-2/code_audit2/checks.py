"""Curated by Paata Ivanisvili.  Independent numerical checks for the paper audit (evidence only).

1. Proposition 2.6: best constant in |f(0)|^2 <= K sum_{k notin J} |g(k/N)|^2 for given exponents, by exact linear algebra (50 digits):
   K = |v|^2-form: K = e^T (G^* G)^{-1} conj(e) with g(k/N) = sum_j b_j cosh(k lambda_j/N), f(0) = sum b_j.  Claim: K <= 128 beta^(4 #J).
2. Lemma 4.1: exact measures of the bad dilations for random unions of intervals X:
   E #{k in J_sigma, k>=3} <= 4 N |F|,  P(some k > N-8n+2 lies in J_sigma) <= 4 |X_{2 eps w} cap A_w| / w.
3. Remark 4.4: the elementary inequality for the exponents, g >= |E|, sum_j (|E_j|/g)^(1/2) <= 2 m |E|^(1/2) for random configurations.
Run: nice -n 10 python3 -u checks.py
"""
import random
from fractions import Fraction as Fr
import mpmath as mp

random.seed(12); mp.mp.dps = 50
beta = 128 * mp.e / mp.pi


def bestK(lams, N, J):
    n = len(lams); ks = [k for k in range(1, N + 1) if k not in J]
    A = mp.matrix(len(ks), n)
    for i, k in enumerate(ks):
        for j, l in enumerate(lams): A[i, j] = mp.cosh(mp.mpf(k) / N * l)
    G = A.H * A
    e = mp.matrix([1] * n)
    x = mp.lu_solve(G, e)
    return abs((e.T * x)[0])


worst = mp.mpf('-inf'); cnt = 0
for _ in range(160):
    n = random.randint(1, 5); N = 8 * n + random.randint(0, 20); top = N - 8 * n + 2
    kind = random.random()
    if kind < .4: lams = [mp.mpc(0, random.uniform(0, 3 * N)) for _ in range(n)]
    elif kind < .7: lams = [mp.mpc(random.uniform(-3, 3), random.uniform(0, N)) for _ in range(n)]
    else: lams = [mp.mpc(0, 5 + .3 * random.random() * (j + 1)) for j in range(n)]
    h = random.randint(0, min(top, 6)); J = set(random.sample(range(1, top + 1), h)) if random.random() < .5 else set(range(1, h + 1))
    try: K = bestK(lams, N, J)
    except ZeroDivisionError: continue
    if mp.isnan(K) or K <= 0: continue
    cnt += 1; worst = max(worst, mp.log(K / 128) - 4 * len(J) * mp.log(beta))
print(f"1. {cnt} configurations: max of log(K/128) - 4 #J log(beta) = {mp.nstr(worst, 5)}  (claim: <= 0)")


def union(iv):
    out = []
    for a, b in sorted(iv):
        if b <= a: continue
        if out and a <= out[-1][1]: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return out


def meas(iv): return sum((b - a for a, b in iv), Fr(0))


def cut(iv, lo, hi): return union([(max(a, lo), min(b, hi)) for a, b in iv if min(b, hi) > max(a, lo)])


r1 = r2 = Fr(0); used = 0
for _ in range(400):
    n = random.randint(1, 3); N = 16 * n + random.randint(0, 30); eps = Fr(8 * n, N)                 # s = 0, w = 1
    X = union([(lambda a, l: (a, a + l))(Fr(random.randint(-1100, 1000), 1000), Fr(random.randint(1, 40), 1000)) for _ in range(random.randint(1, 8))])
    F = union([(max(a, 0), min(b, 1)) for a, b in X] + [(max(-b, 0), min(-a, 1)) for a, b in X])
    m = meas(F)
    if m == 0: continue
    mean = Fr(0); bad = []
    for k in range(3, N + 1):
        S = cut([(a * N / k, b * N / k) for a, b in F], Fr(3, 4), Fr(1)); mean += 4 * meas(S)
        if k > N - 8 * n + 2: bad += [tuple(z) for z in S]
    r1 = max(r1, mean / (4 * N * m))
    nb = union([(a - 2 * eps, b + 2 * eps) for a, b in X])
    A = meas(cut(nb, Fr(3, 4), Fr(1))) + meas(cut(nb, Fr(-1), Fr(-3, 4)))
    if A > 0: r2 = max(r2, 4 * meas(union(bad)) / (4 * A)); used += 1
    elif bad: r2 = Fr(99)
print(f"2. {used} sets: max mean/(4N|F|) = {float(r1):.3f}, max P(outer hole)/(4|X_(2 eps w) cap A_w|/w) = {float(r2):.3f}  (claims: <= 1)")

w3 = 0
for _ in range(200000):
    m = random.randint(1, 8); k = random.randint(1, m); tot = random.random() / (m + 2) * random.choice([1, 1, .01])
    e = [random.random() ** random.choice([1, 6]) for _ in range(k)]; t = sum(e); e = [x * tot / t for x in e]
    gaps = [random.random() for _ in range(k + 1)]; t = sum(gaps); g = max(gaps) / t * (1 - tot)
    assert g >= tot - 1e-15
    w3 = max(w3, sum((x / g) ** .5 for x in e) / (2 * m * tot ** .5))
print(f"3. max of sum (|E_j|/g)^(1/2) / (2 m |E|^(1/2)) = {w3:.3f}  (claim: <= 1)")
