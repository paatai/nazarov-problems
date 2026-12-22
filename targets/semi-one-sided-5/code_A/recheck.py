# Curated by Paata Ivanisvili
# High-precision recheck (ball arithmetic, 400 bits, python-flint) of the double-precision statements quoted in constructor_A.md, Section 7:
# the counterexamples of structure_test.py and gap_test.py, and random nontrivial cases of Conjecture X and of inequality (S).
import math, random
from flint import arb, acb, ctx
from model import log_coeffs, delta_from_log, gram, cost_of, Head, mid
from random_test import logD
from ode_test import Ecoef, Psi
ctx.prec = 400

def cost_hp(atoms, K):
    Q = max(K); d = delta_from_log(log_coeffs(Q, atoms=atoms), Q); return cost_of(d, gram(d, Q), K), d

def gap_hp(d, K):
    N = max(K); v = [acb(0)] * (N + 1); v[0] = acb(1); prev = 0; P2 = [arb(0)] * (N + 2)
    for q in range(N + 1): P2[q + 1] = P2[q] + abs(d[q]) ** 2
    for k in sorted(K):
        p = k - prev - 1; r = sum((d[k - m] * v[m] for m in range(prev + 1)), acb(0))
        for q in range(p + 1): v[k - q] = mid(v[k - q] - r / P2[p + 1] * d[q].conjugate())
        prev = k
    return 0.5 * math.log(float(sum((abs(c) ** 2 for c in v), arb(0))))

def minimizer_hp(atoms, K):
    # returns (|v|^2, int |v|^2 dmubar) for the minimizer v, mubar = atoms normalized
    Q = max(K); M = sum(m for m, _ in atoms); d = delta_from_log(log_coeffs(Q, atoms=atoms), Q); G = gram(d, Q); H = Head(d, G)
    for k in K: H.add(k)
    # v = 1 + w, w(0) = 0, w of least norm with sum_{m>=1} w_m d_{k-m} = -d_k (k in K): w_m = -sum_k y_k conj(d_{k-m}), y = B[K-1]^{-1} d (stored in H._y)
    n = len(H.K); y = H._y; v = [acb(0)] * (Q + 1); v[0] = acb(1)
    for i in range(n):
        k = H.K[i]
        for m in range(1, k + 1): v[m] = v[m] - y[i] * d[k - m].conjugate()
    for k in K: assert abs(sum((v[m] * d[k - m] for m in range(k + 1)), acb(0))) < 1e-40
    pi = arb.pi(); I = arb(0)
    for m, x in atoms:
        z = (acb(0, 2) * pi * arb(x)).exp(); val = acb(0)
        for c in reversed(v): val = val * z + c
        I += arb(m) / arb(M) * abs(val) ** 2
    return float(sum((abs(c) ** 2 for c in v), arb(0))), float(I)

if __name__ == "__main__":
    # (i) structure_test: a fixed head for which a point mass is not the worst measure
    K = [4, 6, 8, 24, 27, 40]; atoms = [(3.601, 0.5626), (0.19, 0.9595), (3.727, 0.0672), (0.192, 0.641)]; M = sum(m for m, _ in atoms)
    a, _ = cost_hp(atoms, K); b, _ = cost_hp([(M, 0.0)], K)
    print("(i) K = %s, M = %.3f: log cost two groups %.5f, one atom %.5f, difference %.5f, log D(M,6) %.5f" % (K, M, a, b, a - b, logD(M, 6)))
    # (iii) gap_test: the certificate of semi-one-sided-4 exceeds D(M,n)
    K = [6, 8, 9, 13, 15, 17, 19, 20]; atoms = [(9.882, 0.4592)]; c, d = cost_hp(atoms, K)
    print("(iii) K = %s, one atom of mass 9.882: log|v_gap| %.5f, log cost %.5f, log D(M,8) %.5f" % (K, gap_hp(d, K), c, logD(9.882, 8)))
    # random cases of Conjecture X and (S), 400 bits
    random.seed(5); worstX = -1e9; worstS = 0
    for _ in range(60):
        n = random.randint(1, 6); Q = random.randint(n, 40); K = sorted(random.sample(range(1, Q + 1), n)); J = random.randint(1, 4)
        ms = [random.random() for _ in range(J)]; M = random.uniform(0.2, 8); s = sum(ms); atoms = [(M * m / s, random.random()) for m in ms]
        lc, _ = cost_hp(atoms, K); worstX = max(worstX, lc - logD(M, n)); c2, I = minimizer_hp(atoms, K)
        assert abs(0.5 * math.log(c2) - lc) < 1e-9; worstS = max(worstS, I / Psi(n, c2))
    print("60 random cases, 400 bits: largest log cost - log D = %.4f, largest int|v|^2 dmubar / Psi_n(|v|^2) = %.5f" % (worstX, worstS))
