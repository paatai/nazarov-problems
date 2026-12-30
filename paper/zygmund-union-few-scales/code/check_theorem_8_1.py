# Curated by Paata Ivanisvili
# Theorem 8.1 of paper/zygmund-union-few-scales: exact check (integers, fractions) of the sets of Steps 2 and 3 and of ||g||^2, max |g^(k)|.
from collections import Counter
from fractions import Fraction
import numpy as np
def R1(S):
    S = sorted(S); seen = set()
    for i, x in enumerate(S):
        for y in S[:i]:
            if x - y in seen: return False
            seen.add(x - y)
    return True
print("Curated by Paata Ivanisvili")
for p in (3, 5, 7, 11, 13, 17):
    psi = lambda z: z[0] + 4 * p * z[1] + 16 * p * p * z[2]
    w = (p - 1) * (1 + 4 * p + 16 * p * p); T = 5 * w; Z = 2 ** (p + 3) * T; N = p - 1
    A = [[Z + 2 ** i * T + psi((s, i * s % p, i * s * s % p)) for s in range(p)] for i in range(1, p)]
    B = [[2 ** i * T + psi((-t % p, i * t % p, i * t * t % p)) for t in range(p)] for i in range(1, p)]
    L1 = [a for x in A for a in x]; L2 = [b for x in B for b in x]
    c = Counter(a - b for x, y in zip(A, B) for a in x for b in y)          # g^(k) = c_k/(2pN)
    n2 = Fraction(sum(v * v for v in c.values()), (2 * p * N) ** 2); mx = Fraction(max(c.values()), 2 * p * N)
    ok = len(set(L1)) == len(set(L2)) == p * (p - 1) and min(L1) > max(L2)
    line = "p = %2d: sizes and order ok: %s, R(L1) = R(L2) = 1: %s, ||g||^2 = %.4f >= 1/32: %s, max g^ <= 1/(2p): %s" % (
        p, ok, R1(L1) and R1(L2), float(n2), n2 >= Fraction(1, 32), mx <= Fraction(1, 2 * p))
    # the multiplier Phi_0 = 1/2 + Re T(g) evaluated on the group level: g is a function of (psi-phase) only, so sample x uniformly
    rng = np.random.default_rng(1); k = np.array([int(v) for v in c]); co = np.array([v / (2 * p * N) for v in c.values()])
    print(line)
print("Fan's inequality and (8.2): see the proof; numerical size of the numbers tau = 2 int Phi_0 g for a random model:")
for p in (31, 61, 127):
    # g as a random variable: (x1,x2,x3) uniform in T^3 (psi is injective on Q, frequencies independent in the limit), x -> sum over blocks
    rng = np.random.default_rng(2); N = p - 1; m = 400
    X = rng.random((m, 3)); g = np.zeros(m, complex)
    s = np.arange(p)
    for i in range(1, p):
        V = np.stack([s, i * s % p, i * s * s % p], 1); U = np.stack([-s % p, i * s % p, i * s * s % p], 1)
        a = np.exp(2j * np.pi * X @ V.T).sum(1); b = np.exp(2j * np.pi * X @ U.T).sum(1)
        g += a * b.conj() / (2 * p * N)
    th = np.exp(2j * np.pi * rng.random(m)); g = g * th                      # the phase of e_Z is equidistributed
    Tg = g * np.minimum(1, 1 / (2 * np.maximum(np.abs(g), 1e-12)))
    print("p = %3d: mean |g|^2 = %.3f, mean 2 Phi_0 g = %.3f, share of |g| > 1/2: %.3f" % (p, (np.abs(g) ** 2).mean(), (2 * (.5 + Tg.real) * g).mean().real, (np.abs(g) > .5).mean()))
