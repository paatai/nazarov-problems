# Curated by Paata Ivanisvili
# Check of the dual construction of Theorem 1 (constructor_A.md, Section 3), ball arithmetic, 400 bits.
# v_0 = sum_{k<=L0} eps_k z^k (eps = coefficients of 1/delta), v_i = v_{i-1} + W_i,
# W_i = -(R_i/P(P_i)^2) sum_{p<=P_i} conj(delta_p) z^{k_i-p}, P_i = k_i-k_{i-1}-1, k_0 = L0.
# Verified: (v delta)^(k) = 0 for k = 1..L0 and k in K; exact cost <= ||v|| <= ||v_0|| prod_i P(k_i)/P(P_i) <= ||v_0|| P(k_n)^r;
# ||v_0|| <= 2^L0 rho^{-2(1-nu)}.  Here l = log(1/rho).
import sys, math
sys.path.insert(0, '.')
import numpy as np
from cost import psi_minus_nu, delta_series, cost, threshold_intervals
from flint import acb, arb, acb_series, ctx
ctx.prec = 1600                                     # long series lose several hundred bits by cancellation

def prefix2(delta):
    out = []; s = arb(0)
    for z in delta:
        s += abs(z) ** 2
        out.append(s)
    return out

def lead(a):
    return math.sqrt(float(a.mid()))

def construct(delta, L0, K):
    K = sorted(K); P2 = prefix2(delta)
    v = [acb(0)] * (K[-1] + 1)
    inv = acb_series(delta[:L0 + 1], L0 + 1).inv() if L0 else None
    for k in range(L0 + 1):
        v[k] = inv[k] if L0 else acb(1)
    n0 = sum((abs(z) ** 2 for z in v), arb(0))
    prev = L0; bound2 = n0
    for k in K:
        Pi = k - prev - 1
        R = sum((v[m] * delta[k - m] for m in range(prev + 1)), acb(0))
        for p in range(Pi + 1):
            v[k - p] = -R * delta[p].conjugate() / P2[Pi]
        bound2 *= P2[k] / P2[Pi]
        prev = k
    res = 0.0
    for k in list(range(1, L0 + 1)) + K:
        t = sum((v[m] * delta[k - m] for m in range(k + 1)), acb(0))
        res = max(res, float(abs(t).mid()))
    nv2 = sum((abs(z) ** 2 for z in v), arb(0))
    return lead(nv2), lead(bound2), res, lead(P2[K[-1]]), lead(n0)

def rsep(L0, K):
    kap = [L0] + sorted(K); r = 1
    while not all(kap[i] - kap[i-1] > (kap[i-r] if i - r >= 0 else 0) for i in range(1, len(kap))):
        r += 1
    return r

rng = np.random.default_rng(7)
bad = 0; cnt = 0
fam = [('2.5^j+1', 0), ('(3/2)^j', 0), ('2^j-1', 0), ('fib', 0), ('rand', 0), ('rand', 3), ('rand', 6)]
for name, L0 in fam:
    for trial in range(4):
        if name == '2.5^j+1': K = [int(2.5 ** j) + 1 for j in range(1, 9)]
        if name == '(3/2)^j': K = sorted({int(1.5 ** j) for j in range(1, 14)})
        if name == '2^j-1': K = [2 ** j - 1 for j in range(1, 9)]
        if name == 'fib': K = [1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233]
        if name == 'rand':
            K = [L0 + int(rng.integers(1, 5))]
            while K[-1] < 150:
                K.append(int(math.ceil(K[-1] * rng.uniform(1.3, 1.8))))
        r = rsep(L0, K); n = len(K)
        if trial % 2:
            comp = threshold_intervals(K, rng.uniform(0, 6.3, n), 0.15)
        else:
            cen = np.sort(rng.uniform(0, 1, 25)); w = rng.dirichlet(np.ones(25)) * 0.15
            comp = [(a, a + l) for a, l in zip(cen, w)]
        for l in (10.0, 40.0):
            beta, s = psi_minus_nu(comp, max(K))
            d = delta_series(s, l, max(K))
            nv, b1, res, Pn, n0 = construct(d, L0, K)
            ex = cost(d, list(range(1, L0 + 1)) + K)
            b2 = n0 * Pn ** r
            cnt += 1
            e = 1 + 1e-9
            tests = (ex <= nv * e, nv <= b1 * e, b1 <= b2 * e, res < 1e-60, n0 <= e * 2.0 ** L0 * math.exp(2 * beta * l))
            ok = all(tests)
            if not ok:
                print("  violation:", name, L0, trial, l, tests, "%.3e" % res, flush=True)
            bad += not ok
            if trial == 0:
                print("%-8s L=%d r=%d n=%d |F^c|=%.2f l=%g: log cost %.3f <= log||v|| %.3f <= log prod %.3f <= log(||v0|| P^r) %.3f; residual %.0e" % (
                    name, L0, r, n, beta, l, math.log(ex), math.log(nv), math.log(b1), math.log(b2), res), flush=True)
print("models %d, violations %d" % (cnt, bad))
