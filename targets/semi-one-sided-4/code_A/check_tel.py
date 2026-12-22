# Curated by Paata Ivanisvili
# Check of the dual construction (Theorem 1) for heads without a near block:
# v = 1 + sum_i W_i, W_i = -R_i/P(P_i)^2 * sum_{p<=P_i} conj(delta_p) z^{k_i-p}, P_i = k_i-k_{i-1}-1.
# Verifies (v delta)^(k) = 0 on K, ||v|| <= prod (1+(P(k_i)/P(P_i))^2)^{1/2} <= 2^{n/2} P(k_n)^r, and compares with the exact cost.
import sys, math
sys.path.insert(0, '.')
import numpy as np
from cost import psi_minus_nu, delta_series, cost, threshold_intervals
from flint import acb, arb

def prefix(delta):
    out = []; s = arb(0)
    for z in delta:
        s += abs(z) ** 2
        out.append(s)
    return out                                          # squared prefix norms

def construct(delta, K):
    K = sorted(K); P2 = prefix(delta)
    v = [acb(0)] * (K[-1] + 1); v[0] = acb(1)
    prev = 0; bound2 = arb(1)
    for k in K:
        Pi = k - prev - 1
        R = acb(0)
        for m in range(k + 1):
            if m < len(v) and not v[m] == 0:
                R += v[m] * delta[k - m]
        for p in range(Pi + 1):
            v[k - p] = -R * delta[p].conjugate() / P2[Pi]
        bound2 *= 1 + P2[k] / P2[Pi]
        prev = k
    res = 0.0
    for k in K:
        t = acb(0)
        for m in range(k + 1):
            t += v[m] * delta[k - m]
        res = max(res, float(abs(t).mid()))
    nv2 = sum((abs(z) ** 2 for z in v), arb(0))
    return math.sqrt(float(nv2.mid())), math.sqrt(float(bound2.mid())), res, math.sqrt(float(P2[K[-1]].mid()))

def rsep(K):
    K = sorted(K); r = 1
    while not all(K[i] - (K[i-1] if i >= 1 else 0) > (K[i-r] if i - r >= 0 else 0) for i in range(len(K))):
        r += 1
    return r

rng = np.random.default_rng(7)
bad = 0; cnt = 0
for name, K in [('2.5^j', [int(2.5 ** j) + 1 for j in range(1, 9)]), ('(3/2)^j', sorted({int(1.5 ** j) for j in range(1, 14)})),
                ('2^j-1', [2 ** j - 1 for j in range(1, 9)]), ('fib', [1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233]),
                ('rand1.3', [])]:
    for trial in range(4):
        if name == 'rand1.3':
            K = [int(rng.integers(1, 4))]
            while len(K) < 11:
                K.append(int(math.ceil(K[-1] * rng.uniform(1.3, 1.8))) + 1)
        r = rsep(K); n = len(K)
        if trial % 2:
            comp = threshold_intervals(K, rng.uniform(0, 6.3, n), 0.15)
        else:
            cen = np.sort(rng.uniform(0, 1, 25)); w = rng.dirichlet(np.ones(25)) * 0.15
            comp = [(a, a + l) for a, l in zip(cen, w)]
        for L in (10.0, 40.0):
            beta, s = psi_minus_nu(comp, max(K))
            d = delta_series(s, L, max(K))
            nv, b1, res, Pn = construct(d, K)
            ex = cost(d, K)
            b2 = 2 ** (n / 2) * Pn ** r
            cnt += 1
            ok = ex <= nv * (1 + 1e-12) and nv <= b1 * (1 + 1e-12) and b1 <= b2 * (1 + 1e-12) and res < 1e-60
            bad += not ok
            if trial == 0:
                print("%-8s r=%d n=%d |F^c|=%.2f L=%g: log cost %.3f <= log||v|| %.3f <= log prod %.3f <= log(2^{n/2}P^r) %.3f, residual %.0e" % (
                    name, r, n, beta, L, math.log(ex), math.log(nv), math.log(b1), math.log(b2), res), flush=True)
print("models %d, violations %d" % (cnt, bad))
