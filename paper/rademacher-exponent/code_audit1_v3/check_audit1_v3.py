"""Independent checks for paper audit 1 of version 3 (paper/rademacher-exponent/main.tex).

Single-threaded; standard library, numpy and mpmath. Run from this directory:
    OMP_NUM_THREADS=1 nice -n 10 timeout 600 python3 check_audit1_v3.py > check_audit1_v3.txt

[1] Proposition 11.6: every elementary inequality of the proof, along the actual step function
    n(x) = ceil(B L(x)), L(x) = log(12/x), for B >= 2000, all c in (0,1], C > 0, with C_6' and K_nu at the
    smallest values the proof allows (the worst case), including the monotonicity of psi_1, psi_2 across the
    jumps of n(x).
[2] Remark 10.8(a), (b): the chain for the example of [NNS, S4] end to end, in 50-digit arithmetic.
[3] Lemma 10.2(b) / Lemma 10.3 / Remark 10.8(c) on the finite model with 4 signs: d_{Omega_1} for all
    2^16 - 1 events, with exact handling of eigenvalues equal to p/2 (informational: c_0 is not explicit).
"""
import itertools
import math
import random
import sys

import mpmath as mp
import numpy as np

FAILED = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (": " + detail if detail else ""))
    if not ok:
        FAILED.append(name)


rng = random.Random(4242)
TWO_E = 2 * math.e
LOG2 = math.log(2)

# ---------------------------------------------------------------------------
# [1] Proposition 11.6.
# ---------------------------------------------------------------------------
print("[1] Proposition 11.6 along n(x) = ceil(B L(x))")
ok_cpp = ok_g = ok_mvt = ok_dec = ok_iv = ok_phi = True
min_dec_ratio = [float("inf"), float("inf")]
min_phi_ratio = [float("inf"), float("inf")]
samples = 0
for _ in range(300000):
    B = rng.choice([2000.0, 2000.0 + rng.random(), 10.0 ** rng.uniform(3.31, 7)])
    L = TWO_E + 10.0 ** rng.uniform(-6, 3.5)
    c = 10.0 ** rng.uniform(-4, 0)
    C = 10.0 ** rng.uniform(-4, 4)
    n = math.ceil(B * L)
    Cpp = 2 * B * C * (math.log(2 * B) + 1)
    # Cn log n <= C'' L log L and Cn <= C'' L (uses BL <= n <= 2BL and 1 <= log L <= log n)
    ok_cpp &= (C * n * math.log(n) <= Cpp * L * math.log(L) * (1 + 1e-12)) and (C * n <= Cpp * L * (1 + 1e-12))
    a = (Cpp * L * math.log(L), Cpp * L)
    g = (c * math.log(n) / n, c / n)
    C6p = 4 * B * Cpp / (2.9 * c)  # the binding entry of C_6' = max{C_A', C_5, 4BC''/(2.9c)}
    for i in range(2):
        d = math.log1p(g[i])
        ok_g &= g[i] <= math.log(n) / n < 0.01 and g[i] / 2 <= d <= g[i] <= 0.016 * L
        cube = d * (3 * L * L - 3 * L * d + d * d)  # L^3 - (L - d)^3 without cancellation
        ok_mvt &= cube >= 3 * (L - d) ** 2 * d * (1 - 1e-12) and 3 * (L - d) ** 2 * d >= 2.9 * L * L * d
        dec = C6p * cube
        ok_dec &= dec >= a[i] * (1 - 1e-12)
        min_dec_ratio[i] = min(min_dec_ratio[i], dec / a[i])
    # Phi step: nu <= x <= 2 nu, i.e. L_nu - log 2 <= L(x) <= L_nu, with L(x) >= 2e
    Lnu = L + rng.uniform(0, LOG2)
    Knu = 4 * B * Cpp / c * Lnu ** 2
    for i in range(2):
        val = Knu * math.log1p(g[i])
        ok_phi &= val >= a[i] * (1 - 1e-12)
        min_phi_ratio[i] = min(min_phi_ratio[i], val / a[i])
    samples += 1
Ls = np.linspace(TWO_E, 1e5, 2000001)
ok_iv = bool(np.all(LOG2 * (3 * Ls ** 2 - 3 * Ls * LOG2 + LOG2 ** 2) >= 3 * LOG2 * (0.87 * Ls) ** 2)) \
    and 3 * LOG2 * 0.87 ** 2 >= 1.3 and bool(np.all(Ls - LOG2 >= 0.87 * Ls))
check("C'' = 2BC(log 2B + 1): Cn log n <= C''L log L and Cn <= C''L", ok_cpp, "%d samples, B >= 2000" % samples)
check("g_i <= log n/n < 1/100 and g_i/2 <= delta_i <= g_i <= 0.016L", ok_g)
check("L^3 - (L - delta)^3 >= 3(L - delta)^2 delta >= 2.9 L^2 delta", ok_mvt)
check("F(x) - F(psi_i(x)) >= a_i(x) with C_6' = 4BC''/(2.9c)", ok_dec,
      "min ratio %.4f (i=1), %.4f (i=2)" % tuple(min_dec_ratio))
check("F(x) - F(2x) = C_6'(L^3 - (L - log 2)^3) >= 1.3 C_6' L^2 for L >= 2e", ok_iv, "grid of 2,000,001 points up to L = 1e5")
check("Phi(x) - Phi(psi_i(x)) = K_nu log(1 + g_i) >= a_i(x) for nu <= x <= 2 nu", ok_phi,
      "min ratio %.4f (i=1), %.4f (i=2)" % tuple(min_phi_ratio))

mp.mp.dps = 50
ok_mono = True
jumps = 0
for B in [2000, 2001, 12345]:
    for k in list(range(math.ceil(B * TWO_E), math.ceil(B * TWO_E) + 300)) + [10 ** 6, 10 ** 8 + 7]:
        for c in [mp.mpf(1), mp.mpf("1e-4")]:
            xk = 12 * mp.e ** (-mp.mpf(k) / B)  # n(x) = k for x >= x_k (near x_k), n(x) = k + 1 for x < x_k
            for h in [mp.mpf("1e-30"), mp.mpf("1e-12")]:
                xm = xk * (1 - h)
                for gfun in (lambda m: c * mp.log(m) / m, lambda m: c / m):
                    psi_minus = xm * (1 + gfun(k + 1))
                    psi_k = xk * (1 + gfun(k))
                    ok_mono &= psi_k > psi_minus
                jumps += 1
check("psi_1, psi_2 increasing across the jumps of n(x) (50 digits)", ok_mono, "%d jump tests" % jumps)

# ---------------------------------------------------------------------------
# [2] Remark 10.8(a), (b): the example of [NNS, S4], end to end.
# ---------------------------------------------------------------------------
print("[2] Remark 10.8, end to end")
mp.mp.dps = 50
ok_a = ok_b = ok_norm = True
worst = mp.inf
cases = 0
for N in range(1, 11):
    m = 4 * N
    norm2 = mp.binomial(4 * N, 2 * N) / mp.mpf(16) ** N
    ok_norm &= abs(mp.quad(lambda t: mp.sin(2 * mp.pi * t) ** m, [0, 0.25, 0.5, 0.75, 1]) - norm2) < mp.mpf("1e-40")
    ok_norm &= norm2 >= 1 / (2 * mp.sqrt(2 * N))
    p = mp.mpf(2) ** (-2 * N - 1)
    for eps in [1 / (4 * mp.pi ** 2), mp.mpf("1e-2"), mp.mpf("1e-3"), mp.mpf("1e-6"), mp.mpf("1e-12"), mp.mpf("1e-30")]:
        g = 2 * eps
        intE = p * 2 * mp.quad(lambda t: mp.sin(2 * mp.pi * t) ** m, [0, eps])
        logratio = mp.log(norm2) - mp.log(intE)
        for A in [mp.mpf(2), mp.sqrt(2 / eps), 1 / eps]:
            if not (A >= 2 and eps <= min(1 / (4 * mp.pi ** 2), 1 / A)):
                continue
            rhs = mp.log(6 / p) * mp.log(2 * A / g) / 4
            ok_a &= logratio >= 2 * N * mp.log(1 / eps) >= rhs
            worst = min(worst, logratio / rhs)
            cases += 1
        ok_b &= intE <= 2 * mp.sqrt(2 * N) * mp.pi ** (4 * N) * p * g ** (4 * N + 1) * norm2
check("Remark 10.8(a): ||f_N||^2 = binom(4N,2N)16^{-N} >= 1/(2 sqrt(2N)) (quadrature)", ok_norm, "N <= 10")
check("Remark 10.8(a): log(||f_N||^2 / int_E |f_N|^2) >= 2N log(1/eps) >= (1/4) log(6/p) log(2A/g)", ok_a,
      "%d cases (N <= 10, eps down to 1e-30, 2 <= A <= 1/eps), min ratio to the right side %.3f" % (cases, float(worst)))
check("Remark 10.8(b): int_E |f_N|^2 <= 2 sqrt(2N) pi^{4N} p g^{4N+1} ||f_N||^2", ok_b, "N <= 10")

# ---------------------------------------------------------------------------
# [3] Lemma 10.2(b), Lemma 10.3, Remark 10.8(c) on 4 signs (all events).
# ---------------------------------------------------------------------------
print("[3] d_{Omega_1} for all events of the model with 4 signs")
n = 4
pats = np.array(list(itertools.product([1, -1], repeat=n)), dtype=np.int64)  # 16 patterns
outer = np.einsum("pi,pj->pij", pats, pats)  # 16 x 4 x 4
maxd = {}
ties = 0
ok_atoms = True
for mask in range(1, 1 << 16):
    idx = [i for i in range(16) if mask >> i & 1]
    k = len(idx)
    M32 = 2 * outer[idx].sum(axis=0)  # 32 S, an integer matrix; p/2 corresponds to k
    ev = np.linalg.eigvalsh(M32.astype(float))
    d = int(np.sum(ev < k - 1e-9))
    if np.any(np.abs(ev - k) <= 1e-9):
        ties += 1
        nullity = n - np.linalg.matrix_rank(M32 - k * np.eye(n, dtype=np.int64))
        assert int(np.sum(np.abs(ev - k) <= 1e-9)) == nullity
    maxd[k] = max(maxd.get(k, 0), d)
# atoms and the whole space
for s in range(0, n + 1):
    for J in itertools.combinations(range(n), s):
        for epsv in itertools.product([1, -1], repeat=s):
            idx = [i for i in range(16) if all(pats[i, j] == e for j, e in zip(J, epsv))]
            k = len(idx)
            ev = np.linalg.eigvalsh((2 * outer[idx].sum(axis=0)).astype(float))
            ok_atoms &= int(np.sum(ev < k - 1e-9)) == max(s - 1, 0)
table = ", ".join("p=%d/16: %d" % (k, maxd[k]) for k in sorted(maxd))
check("Lemma 10.3 on 4 signs: d_X = s - 1 for every atom, d_Omega = 0", ok_atoms)
excess = max(maxd[k] - math.log2(16 / k) for k in maxd)
print("INFO max d_{Omega_1} by p (all 65535 events; %d events with an eigenvalue exactly p/2, handled exactly): %s"
      % (ties, table))
print("INFO max over p of (max d) - log2(1/p) = %.3f; Remark 10.8(c) attains d = log2(1/p) (p = 1/4: d = %d)"
      % (excess, maxd[4]))
check("Remark 10.8(c) on 4 signs: some event with p = 1/4 has d = 2", maxd[4] >= 2)

print()
if FAILED:
    print("FAILED: " + ", ".join(FAILED))
    sys.exit(1)
print("ALL PASS")
