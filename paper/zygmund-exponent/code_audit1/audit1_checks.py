"""Independent numerical checks for paper audit 1 of paper/zygmund-exponent/main.tex.

Single-threaded; standard library, numpy and mpmath only. Evidence, not proof.
Run: OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 audit1_checks.py
"""
import math
import itertools
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import numpy as np
import mpmath as mp

results = []


def check(name, ok, info=""):
    results.append((name, bool(ok), info))
    print(("PASS " if ok else "FAIL ") + name + ("  [" + info + "]" if info else ""))


# 1. Constants of Theorem 3.1 / Lemma 3.4
check("1941504 = 2*632*6*8*2*16", 2 * 632 * 6 * 8 * 2 * 16 == 1941504)
check("1941504 e < 5.28e6", 1941504 * math.e < 5.28e6, "%.1f" % (1941504 * math.e))
check("384 e/pi <= 333", 384 * math.e / math.pi <= 333, "%.3f" % (384 * math.e / math.pi))
check("sqrt(4n+5) <= 3^n and 8(n+1)^2(4n+5)/632 <= 4^n, n<=2000",
      all(math.sqrt(4 * n + 5) <= 3 ** min(n, 50) and 8 * (n + 1) ** 2 * (4 * n + 5) / 632 <= 4.0 ** min(n, 500)
          for n in range(1, 2001)))
check("4(n+1)x+1 <= (4n+5)x for x=(16e/pi)^(2n)>=1", 16 * math.e / math.pi > 1)

# 2. Remark 3.3: Green function of complement of the arc |theta|<=pi*l, pole at infinity, max on T at z=-1
def green_arc(z, l):
    # s = -i (z-1)/(z+1) maps the arc to [-a,a], a=tan(pi l/2), and infinity to -i.
    a = math.tan(math.pi * l / 2)
    if abs(z + 1) < 1e-14:
        s = complex(1e300, 0)
    else:
        s = -1j * (z - 1) / (z + 1)
    # exterior map of [-a,a] to exterior of unit disc: w = (s + sqrt(s^2-a^2))/a, branch with |w|>=1
    def J(s):
        if abs(s) > 1e200:
            return complex(1e300, 0)
        r = np.sqrt(complex(s * s - a * a))
        w1 = (s + r) / a
        w2 = (s - r) / a
        return w1 if abs(w1) >= abs(w2) else w2
    w = J(s)
    w0 = J(-1j)
    if abs(w) > 1e200:
        return math.log(abs(w0))
    return math.log(abs((1 - w * w0.conjugate()) / (w - w0)))

ok = True
worst = 0.0
for l in [0.001, 0.01, 0.05, 0.1, 0.3, 0.5, 0.8]:
    thetas = np.linspace(math.pi * l + 1e-6, 2 * math.pi - math.pi * l - 1e-6, 4001)
    vals = [green_arc(complex(math.cos(t), math.sin(t)), l) for t in thetas]
    m = max(vals)
    target = math.log(1 / math.tan(math.pi * l / 4))
    worst = max(worst, abs(m - target))
    if abs(m - target) > 1e-6 or abs(thetas[int(np.argmax(vals))] - math.pi) > 2e-3:
        ok = False
check("max_T g = log cot(pi l/4) attained at z=-1", ok, "max err %.2e" % worst)
# Bernstein-Walsh sanity: random polynomials of degree d satisfy sup_T|q| <= sup_F|q| cot(pi l/4)^d
rng = np.random.default_rng(1)
ok = True
for trial in range(300):
    d = int(rng.integers(1, 8))
    l = float(rng.uniform(0.02, 0.6))
    c = rng.normal(size=d + 1) + 1j * rng.normal(size=d + 1)
    th_all = np.linspace(0, 2 * math.pi, 8001)
    th_F = np.linspace(-math.pi * l, math.pi * l, 4001)
    supT = np.max(np.abs(np.polyval(c, np.exp(1j * th_all))))
    supF = np.max(np.abs(np.polyval(c, np.exp(1j * th_F))))
    if supT > supF * (1 / math.tan(math.pi * l / 4)) ** d * (1 + 1e-6):
        ok = False
check("Bernstein-Walsh arc bound on 300 random polynomials", ok)
d = 1e-3
check("(4/pi) arctan(delta/4e) < delta", (4 / math.pi) * math.atan(d / (4 * math.e)) < d)

# 3. Lemma 5.4 constant, Theorem 5.8, Corollary 5.9 arithmetic
val = 0.5 + (9 / 8) * (128 / 119)
check("1/2 + (9/8)(128/119) < 1.711", val < 1.711, "%.5f" % val)
check("1.711/4 < 0.428", 1.711 / 4 < 0.428)
check("2*36/35 = 72/35", abs(2 * 36 / 35 - 72 / 35) < 1e-15)
check("1 - 72/280 >= 0.742 >= 8/11", 1 - 72 / 280 >= 0.742 >= 8 / 11, "%.5f" % (1 - 72 / 280))
check("(11/8)^5 <= 5 and (11/8)^2 <= 2", (11 / 8) ** 5 <= 5 and (11 / 8) ** 2 <= 2)
check("192*64 = 12288", 192 * 64 == 12288)
check("1+n(n+1) <= 3n^2 for n>=1", all(1 + n * (n + 1) <= 3 * n * n for n in range(1, 1000)))
check("8e < 22", 8 * math.e < 22)

# 4. Lemma 5.6(b) exhaustive and Remark 5.7
ok = True
count = 0
for n in range(1, 8):
    for Q in range(2, 97):
        for rQ in range(1, Q):
            rho = rQ / Q
            if rho > 1 / (n + 1) + 1e-12:
                continue
            for s in range(rQ, Q):
                if s > (1 - rho) * Q / n + 1e-12:
                    break
                B = set(range(0, rQ))  # b=0 w.l.o.g.
                for N0 in B:
                    for j in list(range(-n, 0)) + list(range(1, n + 1)):
                        count += 1
                        if (N0 + j * s) % Q in B or abs(j * s) >= Q:
                            ok = False
check("Lemma 5.6(b) exhaustive n<=7, Q<=96", ok, "%d cases" % count)
mp.mp.dps = 40
ok = True
for n in range(1, 8):
    s = mp.mpf(1)
    x0 = mp.mpf(0)
    p = lambda x: sum(mp.e ** (2j * mp.pi * l * (x - x0) / ((n + 1) * s)) for l in range(n + 1)) / (n + 1)
    if abs(p(x0) - 1) > mp.mpf(10) ** -30:
        ok = False
    for j in list(range(-n, 0)) + list(range(1, n + 1)):
        if abs(p(x0 + j * s)) > mp.mpf(10) ** -30:
            ok = False
check("Remark 5.7 counterexample (n+1 frequencies)", ok)
# Lemma 5.6(a) random test with <= n frequencies
ok = True
for trial in range(2000):
    n = int(rng.integers(1, 7))
    k = int(rng.integers(1, n + 1))
    om = rng.uniform(-20, 20, size=k)
    c = rng.normal(size=k) + 1j * rng.normal(size=k)
    s = float(rng.uniform(0.01, 3))
    x0 = float(rng.uniform(-5, 5))
    pv = lambda x: np.sum(c * np.exp(1j * om * x))
    u0 = abs(pv(x0))
    others = [abs(pv(x0 + j * s)) for j in list(range(-n, 0)) + list(range(1, n + 1))]
    if u0 > n * max(others) * (1 + 1e-9) + 1e-12 or u0 ** 2 > n * sum(o * o for o in others) * (1 + 1e-9) + 1e-12:
        ok = False
check("Lemma 5.6(a) on 2000 random exponential polynomials", ok)

# 5. Swiss cheese: Proposition 5.3 and Lemma 5.4 exactly on the d_{L+1} grid
def swiss_cheese(M, L, Q, N1, rQ):
    """Return E_SC as a boolean array on the grid of d_{L+1}-cells of [0,1)."""
    total = N1 * Q ** L  # number of d_{L+1}-cells in [0,1)
    idx = np.arange(total)
    E = idx < M * Q ** L  # I = [0, M d1)
    for j in range(1, L + 1):
        cells_per_dj = Q ** (L + 1 - j)  # number of d_{L+1}-cells in a d_j-cell
        r = idx % cells_per_dj
        lo = (Q - rQ) // 2 * Q ** (L - j)
        hi = lo + rQ * Q ** (L - j)
        E &= ~((r >= lo) & (r < hi))
    return E

ok53 = True
ok54 = True
minratio = 1.0
for (n, L, s, N1, M) in [(8, 2, 1, 40, 6), (8, 3, 1, 12, 4), (9, 2, 2, 30, 8)]:
    rQ = 4 * s
    Q = 4 * (n + 1) * s
    rho = rQ / Q
    E = swiss_cheese(M, L, Q, N1, rQ)
    total = E.size
    mu = E.mean()
    d1 = 1 / N1
    # Prop 5.3 with rho = 1/(n+1): t* = d_L/(n+1) = Q^{L-1}... in grid units of d_{L+1}: d_L = Q cells
    if abs(rho - 1 / (n + 1)) < 1e-12 and Q % (n + 1) == 0:
        tstar = Q // (n + 1)
        inter = E.copy()
        for k in range(1, n + 1):
            inter &= np.roll(E, -k * tstar)
        if inter.any():
            ok53 = False
    # Lemma 5.4 (needs rho<=1/9, Q>=16, d1<mu/2)
    if rho <= 1 / 9 and Q >= 16 and d1 < mu / 2:
        for j in range(1, L + 1):
            step = Q ** (L - j)  # d_{j+1} in grid units
            dj = Q ** (L + 1 - j)
            tmax = dj / (4 * n)
            for t in range(step, int(tmax) + 1, step):
                inter = E.copy()
                for k in range(1, n + 1):
                    inter &= np.roll(E, -k * t)
                ratio = inter.mean() / mu
                minratio = min(minratio, ratio)
                if ratio < 0.572:
                    ok54 = False
check("Prop 5.3: intersection over k<=n of (E - k t*) empty (3 samples)", ok53)
check("Lemma 5.4: mu(E_t) >= 0.572 mu for lattice t (samples)", ok54, "min ratio %.4f" % minratio)

# 6. Erdos-Turan sets, Prop 6.2, Prop 6.3, Prop 6.5
def primes_upto(N):
    sieve = [True] * (N + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(N ** 0.5) + 1):
        if sieve[i]:
            for j in range(i * i, N + 1, i):
                sieve[j] = False
    return [i for i in range(N + 1) if sieve[i]]


def S(p):
    return [2 * p * k + (k * k % p) for k in range(p)]


def R_of(L):
    from collections import Counter
    c = Counter(a - b for a in L for b in L if a != b)
    return max(c.values()) if c else 0

ok = True
for p in primes_upto(80)[1:]:
    Sp = S(p)
    if R_of(Sp) != 1 or max(Sp) >= 2 * p * p or min(b - a for a, b in zip(Sp, Sp[1:])) < p + 1:
        ok = False
check("Lemma 6.1 for odd primes p<=79", ok)

# Prop 6.3 first two blocks
p1 = 3
B1 = [5 * p1 * p1 + a for a in S(p1)]
X2 = max(B1)
p2 = next(q for q in primes_upto(1000) if q > max(2 * X2 + 1, p1))
B2 = [5 * p2 * p2 + a for a in S(p2)]
check("Prop 6.3: R(B1 u B2)=1 (p1=3, p2=%d)" % p2, R_of(B1 + B2) == 1)
p1 = 5
B1 = [5 * p1 * p1 + a for a in S(p1)]
X2 = max(B1)
p2 = next(q for q in primes_upto(2000) if q > max(2 * X2 + 1, p1))
B2 = [5 * p2 * p2 + a for a in S(p2)]
check("Prop 6.3: R(B1 u B2)=1 (p1=5, p2=%d)" % p2, R_of(B1 + B2) == 1)


def gram_arc(freqs, half):
    # G_{jk} = int_{-half}^{half} e^{2 pi i (a_j - a_k) x} dx
    n = len(freqs)
    G = mp.matrix(n, n)
    for j in range(n):
        for k in range(n):
            r = freqs[j] - freqs[k]
            if r == 0:
                G[j, k] = 2 * half
            else:
                G[j, k] = mp.sin(2 * mp.pi * r * half) / (mp.pi * r)
    return G

mp.mp.dps = 80
ok62 = True
ok65 = True
info62 = []
for p in [3, 5, 7, 11]:
    Sp = S(p)
    lp = mp.mpf(2) / (3 * mp.pi * mp.e ** 2 * p)
    G = gram_arc(Sp, lp / 2)
    ev = mp.eigsy(G)[0]
    lam_min = min(ev)
    C = 1 / lam_min
    info62.append("p=%d: log C=%.2f vs 2p+log(3pi/2)=%.2f" % (p, float(mp.log(C)), 2 * p + math.log(1.5 * math.pi)))
    if C < 1.5 * mp.pi * mp.e ** (2 * p):
        ok62 = False
    muJ = mp.mpf(1) / (12 * mp.pi * mp.e * p)
    G2 = gram_arc(Sp, muJ / 2)
    ev2 = sorted(mp.eigsy(G2)[0])
    thr = muJ * p * mp.mpf(4) ** (1 - p)
    cnt = sum(1 for e in ev2 if e <= thr)
    if cnt < math.ceil(p / 2):
        ok65 = False
check("Prop 6.2(i): C(J_p,S_p) >= (3pi/2)e^{2p}, p in {3,5,7,11}", ok62, "; ".join(info62))
check("Prop 6.5: >= ceil(p/2) eigenvalues <= mu p 4^{1-p}, p in {3,5,7,11}", ok65)

# 7. Remark 6.4: |sum of k exponentials in a window of length N| >= k/2 on an arc of length 1/(3N)
ok = True
for trial in range(300):
    N = int(rng.integers(3, 200))
    k = int(rng.integers(1, min(N + 1, 30) + 1))
    lam = rng.choice(np.arange(N + 1), size=k, replace=False)
    c = (lam.min() + lam.max()) / 2
    xs = np.linspace(-1 / (6 * N), 1 / (6 * N), 401)
    g = np.abs(np.exp(2j * np.pi * np.outer(xs, lam)).sum(axis=1))
    if g.min() < k / 2 - 1e-9:
        ok = False
check("Remark 6.4: |g| >= k/2 on |x| <= 1/(6N) (centred arc of length 1/(3N))", ok)
check("Remark 6.4: log(3N) >= 2 for N >= 3", math.log(9) >= 2)

# 8. Proposition 7.1(b): worst-case recursion vs the stated bound
ok = True
worst = 0
for alpha in [0.0, 0.25, 0.5, 1.0, 2.0]:
    for (A, c, R) in [(1.0, 1.0, 1), (1.0, 0.1, 1), (3.0, 0.5, 2), (1.0, 1 / 32, 1), (10.0, 0.05, 5)]:
        mustar = 4 * R / (4 * R + 1)
        w = lambda m: A * R / m * math.log(A * R / m)
        d = lambda m: c * m * (m / R) ** alpha
        for mu in [0.3, 0.1, 0.03, 0.01]:
            if mu >= mustar:
                continue
            m = mu
            tot = 0.0
            steps = 0
            while m < mustar and steps < 10 ** 7:
                tot += w(m)
                m = m + d(m)
                steps += 1
            tot += math.log(2 / mustar)
            bound = 2 ** (2 + alpha) * A * R ** (1 + alpha) / (c * (1 + alpha)) * mu ** (-1 - alpha) * math.log(A * R / mu) + math.log(2 / mustar)
            worst = max(worst, tot / bound)
            if tot > bound:
                ok = False
check("Prop 7.1(b): sum of w_A(m_k) <= stated bound (worst-case recursion)", ok, "max ratio %.3f" % worst)

# 9. Remark 4.4: m(m-1) <= 2R(N-1) => m <= 1+sqrt(2RN)
ok = all(m <= 1 + math.sqrt(2 * R * N) for R in range(1, 6) for N in range(1, 300) for m in range(1, 400)
         if m * (m - 1) <= 2 * R * (N - 1))
check("Remark 4.4: m <= 1 + sqrt(2RN)", ok)

# 10. Remark 4.6 last sentence: with N(mu) bounded the sup of C has exponent 0, not 1.
#     Analytic bound (Turan lemma with N+1 terms + Chebyshev): log C <= 2N log(28/mu) + log(2/mu) for every E.
#     Numerical illustration: Lambda = {0,...,10} (span N = 10), centred arcs of length mu.
mp.mp.dps = 120
Nspan = 10
ok = True
info10 = []
prev = None
for mu_ in ["0.1", "0.03", "0.01", "0.003"]:
    mu_ = mp.mpf(mu_)
    G = gram_arc(list(range(Nspan + 1)), mu_ / 2)
    lam_min = min(mp.eigsy(G)[0])
    logC = -mp.log(lam_min)
    bound = 2 * Nspan * mp.log(28 / mu_) + mp.log(2 / mu_)
    info10.append("mu=%s: log C=%.1f, Turan bound %.1f, mu*log C=%.3f" % (mp.nstr(mu_, 2), float(logC), float(bound), float(mu_ * logC)))
    if logC > bound:
        ok = False
    if prev is not None and mu_ * logC >= prev:
        ok = False
    prev = mu_ * logC
check("Remark 4.6: span 10, log C(arc, {0..10}) = O(log 1/mu), mu*log C -> 0", ok, "; ".join(info10))

npass = sum(1 for r in results if r[1])
print("\n%d/%d checks pass" % (npass, len(results)))
