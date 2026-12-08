#!/usr/bin/env python3
"""Independent numerical spot checks for paper audit 2 of version 2 (Section 7 of main.tex).

Written from the statements in main.tex; it does not reuse code/check_v2.py.
Run:  timeout 600 nice -n 10 python3 spot_checks.py > spot_checks_output.txt
Standard library and mpmath only, single-threaded.
"""
import math
import random
from fractions import Fraction as Fr
from itertools import combinations

import mpmath as mp

mp.mp.dps = 40
E = math.e
ZETA = float(mp.zeta(1.5))
COUNT = {"ok": 0, "fail": 0}


def check(name, ok, detail=""):
    COUNT["ok" if ok else "fail"] += 1
    print(("ok    " if ok else "FAIL  ") + name + (f"  [{detail}]" if detail else ""))


def info(text):
    print("info  " + text)


def compositions(j, l):
    for cuts in combinations(range(1, j), l - 1):
        prev, a = 0, []
        for c in cuts:
            a.append(c - prev)
            prev = c
        a.append(j - prev)
        yield a


def istar(a):
    return a.index(max(a))


def from_ratios(ratio, n):
    """m_0 = 1, m_{k+1} = ratio(k) m_k; log-convex iff ratio nondecreasing; m_1 = ratio(0)."""
    m = [Fr(1)]
    for k in range(n):
        m.append(m[-1] * ratio(k))
    return m


# ---------------------------------------------------------------- Lemma 7.2 (Lemma W)
print("== Lemma 7.2: exhaustive over compositions, exact arithmetic where possible")
J_W = 15
seqs = {}
seqs["l! (m_k = 1)"] = from_ratios(lambda k: Fr(1), J_W + 1)
seqs["Gevrey s=2 (m_k = k!)"] = from_ratios(lambda k: Fr(k + 1) if k >= 1 else Fr(1), J_W + 1)
seqs["geometric tail (lambda_k = 5, k>=1)"] = from_ratios(lambda k: Fr(5) if k >= 1 else Fr(1), J_W + 1)
seqs["quadratic (lambda_k = 2^k)"] = from_ratios(lambda k: Fr(2) ** k, J_W + 1)
seqs["late kink (lambda = 1 up to 4, then 7)"] = from_ratios(lambda k: Fr(7) if k >= 5 else Fr(1), J_W + 1)
seqs["early kink (lambda_k = 9 + k/3, k>=1)"] = from_ratios(lambda k: Fr(9) + Fr(k, 3) if k >= 1 else Fr(1), J_W + 1)
for seed in (11, 23, 37):
    rnd = random.Random(seed)
    lam = [Fr(1)]
    for k in range(1, J_W + 1):
        lam.append(lam[-1] + Fr(rnd.randint(0, 40), 10))
    seqs[f"random nondecreasing ratios (seed {seed})"] = from_ratios(lambda k, lam=lam: lam[k], J_W + 1)
M1_LOG = mp.log(1 + mp.e)
seqs["Example 7.11 normalized (mpmath)"] = [(mp.log(l + mp.e) / M1_LOG) ** l for l in range(J_W + 2)]

for name, m in seqs.items():
    exact = isinstance(m[2], Fr)
    tol = 0 if exact else mp.mpf(10) ** -30
    lam = [m[k + 1] / m[k] for k in range(len(m) - 1)]
    ok_convex = all(lam[k] <= lam[k + 1] * (1 + tol) for k in range(len(lam) - 1)) and m[0] == 1
    ok_m1 = abs(m[1] - 1) <= tol
    wa = wb = 0
    eq_ok = True
    wrong_istar = 0
    for j in range(2, J_W + 1):
        for l in range(2, j + 1):
            for a in compositions(j, l):
                pm = 1
                for part in a:
                    pm *= m[part]
                ra = m[l] * pm / m[j]
                i0 = istar(a)
                pl = 1
                for i, part in enumerate(a):
                    if i != i0:
                        pl *= lam[part]
                rb = (m[l] * pm) ** 2 * pl / (m[2] ** (l - 1) * m[j] ** 2)
                wa, wb = max(wa, ra), max(wb, rb)
                if l == j and (abs(ra - 1) > tol or abs(rb - 1) > tol):
                    eq_ok = False
                ismall = a.index(min(a))
                pl2 = 1
                for i, part in enumerate(a):
                    if i != ismall:
                        pl2 *= lam[part]
                wrong_istar = max(wrong_istar, (m[l] * pm) ** 2 * pl2 / (m[2] ** (l - 1) * m[j] ** 2))
    check(f"W  {name}: m_0 = m_1 = 1, log-convex", ok_convex and ok_m1)
    check(f"W  {name}: (a) max ratio <= 1 for j <= {J_W}", wa <= 1 + tol, f"max {float(wa):.6g}")
    check(f"W  {name}: (b) max ratio <= 1 for j <= {J_W}", wb <= 1 + tol, f"max {float(wb):.6g}")
    check(f"W  {name}: equality in (a), (b) at a = (1,...,1)", eq_ok)
    info(f"W  {name}: (b) with i* replaced by an index of a SMALLEST entry: max ratio {float(wrong_istar):.6g}")

# ---------------------------------------------------------------- Lemma 3.1 (Lemma S), used unchanged
print("== Lemma S (used unchanged in Lemma 7.3)")
worst = 0.0
for j in range(2, 17):
    for l in range(2, j + 1):
        s = 0.0
        for a in compositions(j, l):
            i0 = istar(a)
            t = a[i0] ** -2.0
            for i, part in enumerate(a):
                if i != i0:
                    t *= part ** -1.5
            s += t
        worst = max(worst, s / (l ** 3 * ZETA ** (l - 1) * j ** -2.0))
check("S  S(j,l) <= l^3 zeta^(l-1) j^-2 for 2 <= l <= j <= 16", worst <= 1, f"max ratio {worst:.4f}")

# ---------------------------------------------------------------- constants of Section 7.2
print("== constants of Section 7.2")
check("zeta(3/2) = 2.6123753...", abs(ZETA - 2.6123753486854883) < 1e-12, f"{ZETA:.10f}")
check("6400 zeta^2 > 43000 > 128*16/9", 6400 * ZETA ** 2 > 43000 > 128 * 16 / 9, f"{6400 * ZETA ** 2:.1f}, {128 * 16 / 9:.2f}")
check("12800 zeta^2 > 87000 (Lemma 3.4, unchanged)", 12800 * ZETA ** 2 > 87000, f"{12800 * ZETA ** 2:.1f}")
check("8 sqrt2 * 5/3 < 19 < 40", 8 * math.sqrt(2) * 5 / 3 < 19 < 40, f"{8 * math.sqrt(2) * 5 / 3:.4f}")
x = 1 / 16
closed = ((1 + 4 * x + x * x) * (1 - x) ** -4 - 1) / x
direct = sum(l ** 3 * x ** (l - 2) for l in range(2, 400))
check("sum_{l>=2} l^3 16^-(l-2): closed form = direct sum = 9.9716... <= 10",
      abs(closed - direct) < 1e-12 and closed <= 10, f"{closed:.6f}")
g, eta, Q = 0.25, 0.125, 40.0
br = E ** 2 * (2 * eta ** 2 + 32 * ((1 + g) ** 2 + eta ** 2) / Q ** 2)
check("bracket of Section 3.4 at extremes: e^2[2 eta^2 + 32((1+g)^2+eta^2)/Q^2] = 0.46412.. < 0.5625",
      abs(br - 0.46412) < 1e-5 and br < 0.4642 < 0.5625, f"{br:.6f}")
dec_ok = inc_ok = True
prev1 = prev2 = None
for k in range(2, 20001):
    lr = mp.log(mp.mpf(k) / (k - 1))
    v1, v2 = (2 * k - 1) * lr, (2 * k - 3) * lr
    if prev1 is not None:
        dec_ok &= v1 < prev1
        inc_ok &= v2 > prev2
    prev1, prev2 = v1, v2
check("(k/(k-1))^(2k-1) decreasing (value 8 at k=2), (k/(k-1))^(2k-3) increasing below e^2, 2 <= k <= 20000 (mpmath)",
      dec_ok and inc_ok and abs((2 / 1) ** 3 - 8) < 1e-12 and prev2 < 2)
worst = 0.0
for k in range(3, 100001):
    r = k / (k - 1)
    v1, v2 = (2 * k - 1) * math.log(r), (2 * k - 3) * math.log(r)
    exact = eta ** 2 * math.exp(v1) + 2 * ((1 + g) ** 2 + eta ** 2) * math.exp(v2) * r ** 4 / Q ** 2
    worst = max(worst, exact)
check("Section 3.4 step with exact factors (k >= 3, extremes): max < (1-gamma)^2 = 0.5625", worst < 0.5625, f"max {worst:.4f}")
for kk in (3, 7, 50):
    y = 1 / kk
    s1 = 2 + sum((n - 1) / (n * (n + 1)) * y ** n for n in range(2, 200))
    s2 = 2 - 2 * y - sum((n + 3) / (n * (n + 1)) * y ** n for n in range(2, 200))
    lr = math.log(kk / (kk - 1))
    check(f"series for (2k-1)log(k/(k-1)) and (2k-3)log(k/(k-1)) at k={kk}",
          abs(s1 - (2 * kk - 1) * lr) < 1e-12 and abs(s2 - (2 * kk - 3) * lr) < 1e-12)
check("sqrt2/(2 sqrt40) < 1 (before (7.3))", math.sqrt(2) / (2 * math.sqrt(40)) < 1, f"{math.sqrt(2) / (2 * math.sqrt(40)):.4f}")


def QM(M2, er, cr, K):
    return 40 + 6400 * ZETA ** 2 * K ** 2 * M2 * er ** 2 * (1 + cr) ** 2


ok = True
for gam in (0.0, 0.1, 0.2, 0.25):
    K = (1 + gam) / (1 - gam)
    for M2 in (2.0, 2.7912, 10.0, 1e3):
        for er in (1e-3, 0.1, 1.0, 10.0, 1e3):
            for cr in (0.0, 1e-2, 1.0, 1e2):
                Qm = QM(M2, er, cr, K)
                th = math.sqrt(M2) * ZETA * er * K / math.sqrt(Qm)
                et = 10 * th * cr
                first = 16 * K * M2 * cr ** 2 * er ** 2 * K ** 2 / (1 - gam) ** 2
                ok &= Qm >= 40 and th <= 1 / 16 and et <= 1 / 8
                ok &= first <= K * Qm / 8 * (1 + 1e-12) and math.sqrt(2) * K ** 2 <= K * Qm / 8
check("(Q1)-(Q3) and both terms of the k = 2 step <= eps K Q_M/8, grid over gamma, M_2, eps/rho, C/rho", ok)

# ---------------------------------------------------------------- Lemma 7.3: the whole remainder sum
print("== Lemma 7.3: remainder sum with the actual p_a, b_a and weights (floats)")


def chain_ratio(m, J, er, cr, K, Q=None):
    """max_j  C sum_l rho^-l sum_a w(a) b_{a*} prod p / (eta_M b_j), with rho = 1."""
    M2 = 2 * float(m[2])
    if Q is None:
        Q = QM(M2, er, cr, K)
    eps = er
    th = math.sqrt(M2) * ZETA * eps * K / math.sqrt(Q)
    eta_m = 10 * th * cr
    b = [None] + [eps * K * Q ** (a - 1) / a ** 2 for a in range(1, J + 2)]
    p = [None] + [math.sqrt(2 * (a + 1) * b[a] * b[a + 1]) for a in range(1, J + 1)]
    mf = [float(v) for v in m]
    lam = [mf[k + 1] / mf[k] for k in range(len(mf) - 1)]
    worst_eta, worst_sum = 0.0, 0.0
    for j in range(2, J + 1):
        tot = 0.0
        for l in range(2, j + 1):
            for a in compositions(j, l):
                i0 = istar(a)
                w = mf[l] / mf[j]
                for part in a:
                    w *= mf[part]
                t = b[a[i0]]
                for i, part in enumerate(a):
                    if i != i0:
                        w *= math.sqrt(lam[part])
                        t *= p[part]
                tot += w * t
        tot *= cr
        worst_eta = max(worst_eta, tot / (eta_m * b[j]))
        worst_sum = max(worst_sum, tot / (cr * b[j] * sum(l ** 3 * th ** (l - 1) for l in range(2, j + 1))))
    return worst_eta, worst_sum, th


K = 5 / 3
for name in ("l! (m_k = 1)", "quadratic (lambda_k = 2^k)", "Example 7.11 normalized (mpmath)"):
    m = seqs[name]
    worst = 0.0
    for er in (0.1, 1.0, 10.0):
        for cr in (0.01, 1.0, 100.0):
            we, ws, _ = chain_ratio(m, 13, er, cr, K)
            worst = max(worst, we, ws)
    check(f"L7.3  {name}: remainder <= eta_M b_j u^(-j+1/2) and <= (C/rho) b_j sum l^3 theta^(l-1), j <= 13",
          worst <= 1, f"max ratio {worst:.4f}")
    M2 = 2 * float(m[2])
    for er in (0.1, 10.0):
        Qmin = 256 * M2 * ZETA ** 2 * K ** 2 * er ** 2
        we, ws, th = chain_ratio(m, 13, er, 1.0, K, Q=Qmin)
        check(f"L7.3  {name}: at theta_M = 1/16 exactly (Q minimal), eps/rho={er}", abs(th - 1 / 16) < 1e-12 and ws <= 1 and we <= 1,
              f"ratios {we:.4f}, {ws:.4f}")

# ---------------------------------------------------------------- Lemma 7.1 on random sequences
print("== Lemma 7.1 on random strongly log-convex sequences with M_1 = 1 (exact)")
ok = True
for seed in range(20):
    rnd = random.Random(1000 + seed)
    lam = [Fr(1)]
    for k in range(1, 40):
        lam.append(lam[-1] + Fr(rnd.randint(0, 30), rnd.randint(1, 9)))
    m = from_ratios(lambda k, lam=lam: lam[k], 40)
    Mk = [math.factorial(k) * m[k] for k in range(41)]
    ok &= Mk[1] == 1 and Mk[2] >= 2
    ok &= all(Mk[k] >= math.factorial(k) for k in range(41))
    ok &= all(Mk[k] ** 2 <= Mk[k - 1] * Mk[k + 1] for k in range(1, 40))
    ok &= all(Mk[k] * Mk[k + 1] <= Mk[k - 1] * Mk[k + 2] for k in range(1, 39))  # N log-convex
    ok &= all(Mk[k + 2] >= (k + 1) ** 2 * Mk[k] for k in range(0, 39))  # N_k/k! nondecreasing
    ok &= all(Mk[k - 1] * Mk[k + 1] >= Mk[k] ** 2 for k in range(1, 40))  # N_{k-1}/N_k >= M_k/M_{k+1}
check("Lemma 7.1 (a)-(c) in squared form, 20 random sequences, k <= 40", ok)

# ---------------------------------------------------------------- Remark 7.5(b)
ok = all(s * math.log(k + 1) <= s * k * math.log(2) + 1e-12 for s in (1.01, 1.5, 2, 7) for k in range(0, 1001))
check("Remark 7.5(b): (k+1)^s <= 2^(sk), k <= 1000; M_2 = 2^s for (l!)^s", ok and abs(math.factorial(2) ** 1.5 - 2 ** 1.5) < 1e-12)

# ---------------------------------------------------------------- Lemma 7.6
print("== Lemma 7.6 (t = e^s, Stirling numbers)")
NS = 80
S = [[0] * (NS + 1) for _ in range(NS + 1)]
S[0][0] = 1
for n in range(1, NS + 1):
    for l in range(1, n + 1):
        S[n][l] = l * S[n - 1][l] + S[n - 1][l - 1]
ok_sur = all(math.factorial(l) * S[n][l] <= l ** n for n in range(1, NS + 1) for l in range(1, n + 1))
ok_sum = all(sum(math.factorial(l) * S[n][l] for l in range(1, n + 1)) <= n ** (n + 1) for n in range(1, NS + 1))
ok_2e = all((n + 1) * math.log(n) - math.lgamma(n + 1) <= n * math.log(2 * E) + 1e-12 for n in range(1, 2001))
check("l! S(n,l) <= l^n and sum_l l! S(n,l) <= n^(n+1), n <= 80 (exact)", ok_sur and ok_sum)
check("n^(n+1)/n! <= (2e)^n, n <= 2000", ok_2e)
f = lambda t: 1 / (1 + t)
fd = lambda l, t: (-1) ** l * mp.factorial(l) / (1 + t) ** (l + 1)
s0 = mp.mpf("0.3")
worst = 0
for n in range(1, 11):
    lhs = mp.diff(lambda s: f(mp.e ** s), s0, n)
    rhs = sum(S[n][l] * mp.e ** (l * s0) * fd(l, mp.e ** s0) for l in range(1, n + 1))
    worst = max(worst, abs(lhs - rhs) / abs(rhs))
check("g^(n)(s) = sum_l S(n,l) e^(ls) f^(l)(e^s) for f = 1/(1+t), n <= 10", worst < 1e-20, f"max rel. err {float(worst):.1e}")

# ---------------------------------------------------------------- Example 7.11
print("== Example 7.11: M_l = l!(log(l+e))^l")
F = lambda y: y * mp.log(mp.log(y + mp.e))
Fpp = lambda y: ((y + 2 * mp.e) * mp.log(y + mp.e) - y) / ((y + mp.e) * mp.log(y + mp.e)) ** 2
worst = max(abs(mp.diff(F, mp.mpf(y), 2) - Fpp(mp.mpf(y))) for y in (0.5, 1, 3, 10, 100))
check("F'' closed form agrees with numerical F''", worst < 1e-25)
check("F'' > 0 on [0, 500] (step 0.25)", all(Fpp(mp.mpf(i) / 4) > 0 for i in range(0, 2001)))
logM = lambda l: math.lgamma(l + 1) + l * math.log(math.log(l + E))
ok_b = all(logM(l - 1) - logM(l) >= -1 - math.log(l + E) - math.log(math.log(l + E)) - 1e-9 for l in range(1, 20001))
ok_c = all(logM(l + 1) - logM(l) <= 1 + math.log(l + 1) + math.log(math.log(l + 1 + E)) + 1e-9 for l in range(0, 20001))
check("(b) M_{l-1}/M_l >= 1/(e(l+e)log(l+e)), l <= 20000", ok_b)
check("(c) M_{l+1}/M_l <= e(l+1)log(l+1+e), l <= 20000", ok_c)
M1 = float(M1_LOG)
M2h = 2 * (math.log(2 + E) / math.log(1 + E)) ** 2
check("(d) M_1 = 1.3132..., hat M_2 = 2.7912... (printed digits)",
      math.floor(M1 * 1e4) == 13132 and math.floor(M2h * 1e4) == 27912, f"{M1:.7f}, {M2h:.7f}")
Mmp = [mp.factorial(l) * mp.log(l + mp.e) ** l for l in range(200)]
rho_ = [None] + [Mmp[k] / Mmp[k - 1] for k in range(1, 200)]
ok = all(rho_[k + 1] ** (n - k) <= Mmp[n] / Mmp[k] * (1 + mp.mpf(10) ** -30) for n in range(0, 100) for k in range(0, 100))
check("(e) varrho nondecreasing and varrho_{k+1}^(n-k) <= M_n/M_k for 0 <= n, k < 100",
      ok and all(rho_[k] <= rho_[k + 1] for k in range(1, 199)))


def bang_deriv(n, y, kmax):
    tot = mp.mpc(0)
    for k in range(kmax):
        tot += Mmp[k] * (2 * rho_[k + 1]) ** (n - k) * (1j) ** n * mp.e ** (2j * rho_[k + 1] * y)
    return tot.real


ok_low, ok_up = True, True
for n in range(0, 21, 2):
    v = bang_deriv(n, 0, n + 90)
    ok_low &= abs(v) >= Mmp[n]
rnd = random.Random(5)
for n in range(0, 13):
    for _ in range(8):
        y = mp.mpf(rnd.uniform(-3, 3))
        ok_up &= abs(bang_deriv(n, y, n + 90)) <= 2 ** (n + 1) * Mmp[n]
check("(e) Bang's g: |g^(n)(0)| >= M_n for even n <= 20", ok_low)
check("(e) Bang's g: |g^(n)(y)| <= 2^(n+1) M_n at random y, n <= 12", ok_up)
sup1 = max(abs(bang_deriv(1, mp.mpf(i) / 50, 90)) for i in range(-150, 151))
info(f"Example 7.11(e): max |g'| on a grid of [-3,3] = {float(sup1):.4f} (bound 4 M_1 = {4 * M1:.4f}), so delta > 0 is well defined")

# ---------------------------------------------------------------- Example 7.12
print("== Example 7.12: Denjoy's sequences, p = 2, 3, and beta > 1")


def logi(i, y):
    for _ in range(i):
        y = mp.log(y)
    return y


c = [mp.mpf(1)]
for _ in range(3):
    c.append(mp.e ** c[-1])
for i in range(1, 4):
    def Fi(y, i=i):
        return y * mp.log(logi(i, y + c[i]))

    def Fi_closed(y, i=i):
        L = [logi(r, y + c[i]) for r in range(i + 1)]
        u = 1 / mp.fprod(L)
        ssum = sum(1 / mp.fprod(L[1:r + 1]) if r >= 1 else mp.mpf(1) for r in range(i + 1))
        return u * (2 - y / L[0] * ssum), ssum

    pts = [mp.mpf(v) for v in (0.01, 0.1, 0.5, 1, 2, 5, 10, 50, 100, 1000)]
    err = max(abs(mp.diff(Fi, y, 2) - Fi_closed(y)[0]) / abs(Fi_closed(y)[0]) for y in pts)
    grid = [mp.mpf(v) / 8 for v in range(0, 8001)]
    pos = all(Fi_closed(y)[0] > 0 for y in grid)
    smax = max(Fi_closed(y)[1] for y in grid)
    bound = 2 if i == 1 else 1.951
    check(f"F_{i}'' = u_i(2 - (y/L_0) sum) matches numerics; F_{i}'' > 0 on [0,1000]; sum <= {bound}",
          err < 1e-20 and pos and smax <= bound, f"max sum {float(smax):.4f}")
info(f"Example 7.12: the uniform bound sum_(r<i) e^-r + e^-(i-1) <= 1/(1-1/e) + 1/e = {1 / (1 - 1 / E) + 1 / E:.5f} < 1.951")
for p in (2, 3):
    psi = lambda i, y: logi(i, y + c[i])
    logMp = lambda l: mp.loggamma(l + 1) + l * sum(mp.log(psi(i, l)) for i in range(1, p + 1))
    Phi = lambda y: 1 / ((y + c[p]) * mp.fprod(logi(i, y + c[p]) for i in range(1, p + 1)))
    ok1 = all(mp.e ** (logMp(l - 1) - logMp(l)) >= mp.e ** -p * Phi(l) * (1 - mp.mpf(10) ** -25) for l in range(1, 1501))
    ok2 = all(mp.e ** (logMp(l + 1) - logMp(l)) <= mp.e ** p * (l + 1) * mp.fprod(psi(i, l + 1) for i in range(1, p + 1))
              for l in range(0, 1501))
    anti = max(abs(mp.diff(lambda y: logi(p + 1, y + c[p]), mp.mpf(y)) - Phi(mp.mpf(y))) for y in (0, 1, 10, 1000))
    check(f"p={p}: M_(l-1)/M_l >= e^-p Phi_p(l) and M_(l+1)/M_l <= e^p (l+1) prod psi_i(l+1), l <= 1500", ok1 and ok2)
    check(f"p={p}: (log_(p+1)(y+c_p))' = Phi_p(y), log_(p+1)(c_p) = 0", anti < 1e-25 and abs(logi(p + 1, c[p])) < 1e-30)
ok = True
for beta in (1.01, 1.5, 3.0):
    for l in range(2, 5001):
        r = math.lgamma(l) - math.lgamma(l + 1) + beta * ((l - 1) * math.log(math.log(l - 1 + E)) - l * math.log(math.log(l + E)))
        ok &= r <= -math.log(l) - beta * math.log(math.log(l - 1 + E)) + 1e-9
check("beta > 1: M_(l-1)/M_l <= 1/(l (log(l-1+e))^beta), l <= 5000", ok)

# ---------------------------------------------------------------- Remark 7.13, Proposition 7.14
print("== Remark 7.13 and Proposition 7.14")
ok = all(math.log(l + cc) <= max(1, math.log(cc)) * math.log(l + E) + 1e-12
         for cc in (1e-3, 0.5, 1, E, 3, 10, 1e3, 1e9) for l in range(0, 3001))
check("log(l+c) <= max{1, log c} log(l+e), l <= 3000, eight values of c", ok)
KM = 4096
logm = [0.0, 0.0] + [l * math.log(math.log(l)) for l in range(2, KM + 1)]  # M_l = l!(log l)^l, M_0 = M_1 = 1
logG = [None]
run = 0.0
for k in range(1, KM + 1):
    run = max(run, logm[k] / k)
    logG.append(run)
D = max(math.exp(logG[2 * k] - logG[k]) for k in range(1, KM // 2 + 1))
tl = 0.0
ok = True
for k in range(1, KM + 1):
    tl += logG[k]
    ok &= logm[k] <= 3 * k * math.log(D) + tl + 1e-9
check("Prop 7.14 on l!(log l)^l: G_(2k) <= D G_k (D = max ratio) and M_k <= D^(3k) tilde M_k, k <= 4096", ok, f"D = {D:.4f}")

# ---------------------------------------------------------------- Example 7.17, Remark 7.18, Lemma 7.19
print("== Example 7.17 (M sharp), Remark 7.18, Lemma 7.19")
KS = 2 ** 17
kn = {n: 2 ** (2 ** n) for n in range(1, 5)}
vr = [None] + [4] * 4
n = 1
while len(vr) <= KS + 1:
    i = len(vr)
    while i > kn.get(n + 1, 2 ** 32):
        n += 1
    vr.append(2 ** (2 ** (n + 1)) if i > kn[n] else 4)
check("varrho_i = k_(n+1) on (k_n, k_(n+1)]: spot values", vr[5] == 16 and vr[16] == 16 and vr[17] == 256 and vr[256] == 256
      and vr[257] == 65536 and vr[65536] == 65536 and vr[65537] == 2 ** 32)
check("(a) varrho nondecreasing; (c) varrho_i <= max{4, i^2}; (d) varrho_i >= i  (i <= 2^17)",
      all(vr[i] <= vr[i + 1] for i in range(1, KS + 1)) and all(vr[i] <= max(4, i * i) for i in range(1, KS + 2))
      and all(vr[i] >= i for i in range(1, KS + 2)))
part = sum(1 / vr[i] for i in range(1, 65537))
check("(b) sum_(i <= k_4) 1/varrho_i = 1 + 3/4 + 15/16 + 255/256 (diverges blockwise)", abs(part - (1 + 0.75 + 0.9375 + 255 / 256)) < 1e-9,
      f"{part:.6f}")
logMs = [0.0]
for i in range(1, KS + 2):
    logMs.append(logMs[-1] + math.log(vr[i]))
logms = [logMs[k] - math.lgamma(k + 1) for k in range(KS + 2)]
logGs = [None]
run = 0.0
for k in range(1, KS + 2):
    run = max(run, logms[k] / k)
    logGs.append(run)
check("(d) m_k >= 1 for k <= 2^17", all(v >= -1e-9 for v in logms))
check("(e) m_(2k_n) >= (k_n/(4e))^(k_n), n = 1..4", all(logms[2 * kn[q]] >= kn[q] * math.log(kn[q] / (4 * E)) - 1e-9 for q in range(1, 5)))
psum = sum(1 / (k * math.exp(logGs[k])) for k in range(1, KS + 1))
bound_f = sum(1 / k for k in range(1, 8)) + math.sqrt(4 * E) * sum((1 + 2 ** q * math.log(2)) * 2 ** (-2 ** (q - 1)) for q in range(1, 12))
check("(f) partial sum of 1/(k G_k) up to 2^17 is below the bound of the proof", psum <= bound_f, f"{psum:.4f} <= {bound_f:.4f}")
check("(g) m_(k_(n+1)) <= e^(k_(n+1)), n = 1..3", all(logms[kn[q + 1]] <= kn[q + 1] + 1e-9 for q in range(1, 4)))
ratios = [math.exp(logms[2 * kn[q]] / (2 * kn[q]) - logms[kn[q + 1]] / kn[q + 1]) for q in range(1, 4)]
check("(g) m_(2k_n)^(1/2k_n) / m_(k_(n+1))^(1/k_(n+1)) >= (k_n/(4e))^(1/2)/e, n = 1..3",
      all(ratios[q - 1] >= math.sqrt(kn[q] / (4 * E)) / E - 1e-9 for q in range(1, 4)), ", ".join(f"{r:.3g}" for r in ratios))
check("Remark 7.18: m_1 = 4 and m_(k+1)/m_k <= max{4, k+1}, k <= 2^17",
      abs(logms[1] - math.log(4)) < 1e-12 and all(logms[k + 1] - logms[k] <= math.log(max(4, k + 1)) + 1e-9 for k in range(KS)))

KL = 4096
kap = 4.0
logmu = [0.0, math.log(4.0)]
for k in range(2, KL + 1):
    best = logms[k]
    for a in range(1, k // 2 + 1):
        best = max(best, logmu[a] + logmu[k - a] - math.log(kap))
    logmu.append(best)
okA = all(logms[j] + j * logmu[1] <= j * math.log(kap) + logmu[j] + 1e-9 for j in range(1, KL + 1))
okB = all(logmu[a] + logmu[b] <= math.log(kap) + logmu[a + b] + 1e-9 for a in range(1, 200) for b in range(1, 200))
beta_ = min(1.0, math.exp(logmu[1]) / kap)
okchain = all(logmu[k] / k >= math.log(beta_ / kap) + logms[a] / (2 * a) - 1e-9 for k in range(1, KL + 1) for a in range(1, k + 1))
check("Lemma 7.19, smallest weight with (A), (B) for kappa = 4, mu_1 = 4: (A), (B) hold (k <= 4096)", okA and okB)
check("Lemma 7.19 proof: mu_k^(1/k) >= (beta/kappa) m_a^(1/(2a)) for all 1 <= a <= k <= 4096", okchain)


def xi(k):
    if k < 8:
        return beta_ / kap
    q = max(qq for qq in range(1, 5) if 2 * kn[qq] <= k)
    return beta_ / kap * max(1.0, (kn[q] / (4 * E)) ** 0.25)


okxi = all(math.log(xi(k)) <= logmu[k] / k + 1e-9 for k in range(1, KL + 1))
logV = 0.0
okV = True
ssum = 0.0
for k in range(1, KL + 1):
    v = k * xi(k // 2)
    logV += math.log(v)
    ssum += 1 / v
    okV &= logV <= math.lgamma(k + 1) + logmu[k] + 1e-9
check("Lemma 7.19 proof: xi_k <= mu_k^(1/k), V_k <= k! mu_k (k <= 4096), xi nondecreasing", okxi and okV
      and all(xi(k) <= xi(k + 1) for k in range(0, KL)))
info(f"Lemma 7.19: partial sum of V_(k-1)/V_k up to 4096 = {ssum:.3f} (finite limit by the proof)")

print()
print(f"{COUNT['ok']} checks passed, {COUNT['fail']} failed.")
