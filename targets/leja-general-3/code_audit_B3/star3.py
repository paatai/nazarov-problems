# Curated by Paata Ivanisvili
# Three legs at 120 degrees (local model of graphs2.py), high precision, using the symmetry of the legs:
# L_same = (L0 + 2 L1)/3, L_other = (L0 - L1)/3.  Critical s = largest s with J >= 0; prediction log 4/(1.5 K log 2).
import sys
import mpmath as mp
import time
mp.mp.dps = 50
h = mp.mpf('0.35')


def blocks(K, p):
    N = int(mp.ceil(K * mp.log(2) / h))
    r = [mp.mpf(0)] + [mp.exp(-h * k) for k in range(N, -1, -1)]
    e = [x ** p for x in r]; m = len(r) - 1
    x = [(e[i] + e[i + 1]) / 2 for i in range(m)]; l = [e[i + 1] - e[i] for i in range(m)]
    # W_same(a,b) = 2 l_a l_b/(pi (x_a-x_b)^2) (two sides), W_other(a,b) = l_a l_b/(pi (x_a+x_b)^2) (one common sector)
    Ws = mp.matrix(m); Wo = mp.matrix(m)
    for a in range(m):
        for b in range(m):
            if a != b: Ws[a, b] = 2 * l[a] * l[b] / (mp.pi * (x[a] - x[b]) ** 2)
            Wo[a, b] = l[a] * l[b] / (mp.pi * (x[a] + x[b]) ** 2)
    mu = [2 * t for t in l]
    D = [sum(Ws[a, b] for b in range(m)) + 2 * sum(Wo[a, b] for b in range(m)) for a in range(m)]
    S0 = mp.matrix(m); S1 = mp.matrix(m)
    for a in range(m):
        for b in range(m):
            q = mp.sqrt(mu[a] * mu[b])
            S0[a, b] = -(Ws[a, b] + 2 * Wo[a, b]) / q; S1[a, b] = -(Ws[a, b] - Wo[a, b]) / q
        S0[a, a] += D[a] / mu[a]; S1[a, a] += D[a] / mu[a]
    return m, mp.eigsy(S0), mp.eigsy(S1)


def neg(m, E0, E1, s):
    """is there a negative off-diagonal entry of -L^{1+s}?"""
    def power(E):
        w, V = E
        lam = [mp.mpf(0) if t < mp.mpf(10) ** (-35) else t ** (1 + s) for t in w]
        U = mp.matrix(m)
        for a in range(m):
            for b in range(m): U[a, b] = V[a, b] * lam[b]
        return U * V.T
    P0, P1 = power(E0), power(E1)
    for a in range(m):
        for b in range(m):
            if a != b and (P0[a, b] + 2 * P1[a, b]) > 0: return 'same leg'
            if (P0[a, b] - P1[a, b]) > 0: return 'different legs'
    return None


for K in (4, 8, 16, 24):
    t = time.time(); m, E0, E1 = blocks(K, mp.mpf(3) / 2)
    lo, hi, why = mp.mpf('0.001'), mp.mpf('0.5'), ''
    if neg(m, E0, E1, lo): print(K, 'negative already at 0.001'); continue
    for _ in range(9):
        c = (lo + hi) / 2; f = neg(m, E0, E1, c)
        if f: hi, why = c, f
        else: lo = c
    print(f'K = {K:2d} scales, {m} cells per leg: critical s = {float(lo):.4f}, K s = {K*float(lo):.3f}; prediction {float(mp.log(4)/(mp.mpf(3)/2*K*mp.log(2))):.4f}; first negative entry: {why}; {time.time()-t:.0f} s')
    sys.stdout.flush()
