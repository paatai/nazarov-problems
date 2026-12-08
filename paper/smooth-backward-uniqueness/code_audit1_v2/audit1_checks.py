"""Independent arithmetic checks for paper audit 1 (version 2), Section 7 of main.tex.
Written from scratch (does not reuse code/check_v2.py). Single-threaded; run with nice -n 10.
    python3 audit1_checks.py > audit1_checks_output.txt
"""
import math
import random
from fractions import Fraction as Fr

from mpmath import mp, mpf, zeta, e as E, log, sqrt, loggamma, exp, diff

mp.dps = 40
random.seed(1729)
ALL_OK = True


def rep(label, val, ok):
    global ALL_OK
    ALL_OK &= bool(ok)
    print(f"{label}: {val}   [{'OK' if ok else 'FAIL'}]")


def comps(j, l):
    if l == 1:
        yield (j,)
        return
    for f in range(1, j - l + 2):
        for r in comps(j - f, l - 1):
            yield (f,) + r


# 1. Lemma 7.2 in exact rational arithmetic, all compositions, j <= 13, every admissible i*.
print("== 1. Lemma 7.2, exact (Fractions), all compositions j <= 13, all maximal i* ==")


def lemma72_exact(lam, jmax):
    m = [Fr(1)]
    for k in range(jmax + 1):
        m.append(m[-1] * lam[k])
    worst_a, worst_b, n = Fr(0), Fr(0), 0
    eq = True
    for j in range(2, jmax + 1):
        for l in range(2, j + 1):
            for a in comps(j, l):
                mx = max(a)
                base = m[l]
                for ai in a:
                    base *= m[ai]
                # (a): base <= m_j
                ra = base / m[j]
                worst_a = max(worst_a, ra)
                for istar in [i for i, ai in enumerate(a) if ai == mx]:
                    prodlam = Fr(1)
                    for i, ai in enumerate(a):
                        if i != istar:
                            prodlam *= lam[ai]
                    # (b) squared: base^2 * prodlam <= m_2^(l-1) m_j^2
                    rb = base * base * prodlam / (m[2] ** (l - 1) * m[j] ** 2)
                    worst_b = max(worst_b, rb)
                    n += 1
                if all(ai == 1 for ai in a):
                    eq &= (ra == 1) and (rb == 1)
    return worst_a, worst_b, n, eq


seqs = {
    "lambda = 1 (M = l!)": [Fr(1)] * 20,
    "lambda_k = k+1 (Gevrey 2)": [Fr(k + 1) for k in range(20)],
    "late jump: 1,1,1,1,50,50,...": [Fr(1)] * 4 + [Fr(50)] * 16,
    "early jump: 1,7,7,7,...": [Fr(1)] + [Fr(7)] * 19,
    "staircase 1,2,2,3,3,5,5,8,...": [Fr(1), Fr(2), Fr(2), Fr(3), Fr(3), Fr(5), Fr(5), Fr(8), Fr(8), Fr(13), Fr(13), Fr(21), Fr(21), Fr(34), Fr(34), Fr(55), Fr(55), Fr(89), Fr(89), Fr(144)],
}
for t in range(4):
    incs = sorted(Fr(random.randint(1, 40), random.randint(1, 8)) for _ in range(19))
    incs = [max(Fr(1), x) for x in incs]
    seqs[f"random rational nondecreasing, trial {t + 1}"] = [Fr(1)] + sorted(incs)
for name, lam in seqs.items():
    assert lam[0] == 1 and all(x <= y for x, y in zip(lam, lam[1:]))
    wa, wb, n, eq = lemma72_exact(lam, 13)
    rep(f"{name}: max (a) ratio, max (b)^2 ratio, #(a,i*) cases, equality at (1..1)",
        (float(wa), float(wb), n, eq), wa <= 1 and wb <= 1 and eq)

# control: non-monotone lambda must violate (a) or (b) somewhere
lam_bad = [Fr(1), Fr(9), Fr(1), Fr(9), Fr(1), Fr(9), Fr(1), Fr(9), Fr(1), Fr(9), Fr(1), Fr(9), Fr(1), Fr(9), Fr(1)]
wa, wb, n, eq = lemma72_exact(lam_bad, 12)
rep("control (non-monotone lambda): a violation is detected", (float(wa), float(wb)), wa > 1 or wb > 1)

# 2. Lemma 7.3 (saturated), independent implementation, j <= 13, with partitions & multiplicities
print()
print("== 2. Lemma 7.3 saturated (Q chosen with theta_M = 1/16), j <= 13 ==")
Z = float(zeta(1.5))


def partitions(j, l, maxpart=None):
    if maxpart is None:
        maxpart = j
    if l == 0:
        if j == 0:
            yield ()
        return
    for f in range(min(j - (l - 1), maxpart), 0, -1):
        for r in partitions(j - f, l - 1, f):
            yield (f,) + r


def multinom(p):
    c = math.factorial(len(p))
    from collections import Counter
    for v in Counter(p).values():
        c //= math.factorial(v)
    return c


def saturated(dlist, jmax):
    logm = [0.0]
    for k in range(jmax + 2):
        logm.append(logm[-1] + dlist[k])
    M2 = 2 * math.exp(logm[2])
    Q = 256 * M2 * Z * Z
    theta = math.sqrt(M2) * Z / math.sqrt(Q)
    b = lambda k: Q ** (k - 1) / k ** 2
    p = lambda a: math.sqrt(2 * (a + 1) * b(a) * b(a + 1))
    worst = 0.0
    for j in range(2, jmax + 1):
        tot = 0.0
        for l in range(2, j + 1):
            for part in partitions(j, l):
                # part is nonincreasing; part[0] is a largest part (i*)
                w = logm[l] + sum(logm[x] for x in part) - logm[j] + 0.5 * sum(dlist[x] for x in part[1:])
                term = math.exp(w) * b(part[0])
                for x in part[1:]:
                    term *= p(x)
                tot += multinom(part) * term
        worst = max(worst, tot / b(j) / (10 * theta))
    return worst, theta


for name, d in {
    "analytic d=0": [0.0] * 20,
    "Denjoy p=1 normalized": [((k + 1) * math.log(math.log(k + 1 + math.e)) - k * math.log(math.log(k + math.e))) - math.log(math.log(1 + math.e)) for k in range(20)],
    "early kink d_k=4 (k>=1)": [0.0] + [4.0] * 19,
    "late kink d_k=0 (k<6), 9 after": [0.0] * 6 + [9.0] * 14,
    "d_k = k/2": [k / 2 for k in range(20)],
}.items():
    w, th = saturated(d, 13)
    rep(f"{name}: max_j saturated r_j/(eta_M b_j), theta_M={th:.4f}", round(w, 5), w <= 1)

# 3. Constants of Section 7.2
print()
print("== 3. Constants (Lemma 7.4, k=2, k>=3) ==")
z = zeta(mpf(3) / 2)
rep("6400 zeta^2 > 43000 > 128*16/9", (mp.nstr(6400 * z * z, 10), mp.nstr(mpf(128) * 16 / 9, 8)), 6400 * z * z > 43000 > mpf(128) * 16 / 9)
g, et, Q = mpf(1) / 4, mpf(1) / 8, mpf(40)
br = E ** 2 * (2 * et ** 2 + 32 * ((1 + g) ** 2 + et ** 2) / Q ** 2)
rep("k>=3 bracket e^2[2eta^2+32((1+g)^2+eta^2)/Q^2] at extremes < 9/16", mp.nstr(br, 10), br < mpf(9) / 16)
# monotonicity of the bracket in (gamma, eta) increasing and Q decreasing (sampled)
ok = True
for gg in [0, 0.1, 0.25]:
    for ee in [0, 0.05, 0.125]:
        for QQ in [40, 100, 1e4]:
            v = math.e ** 2 * (2 * ee ** 2 + 32 * ((1 + gg) ** 2 + ee ** 2) / QQ ** 2)
            ok &= v <= float(br) + 1e-15
rep("bracket <= its value at (1/4, 1/8, 40) on a grid", ok, ok)
rep("max_{k>=3} (k/(k-1))^(2k-1) <= 2e^2 and sup (k/(k-1))^(2k-3) <= e^2 (k<=10^5)",
    (max((k / (k - 1)) ** (2 * k - 1) for k in range(3, 100001)), max((k / (k - 1)) ** (2 * k - 3) for k in range(3, 100001))),
    max((k / (k - 1)) ** (2 * k - 1) for k in range(3, 100001)) <= 2 * math.e ** 2 and max((k / (k - 1)) ** (2 * k - 3) for k in range(3, 100001)) <= math.e ** 2)
# k=2 step: alpha = 16 M2 C^2 rho^-4 b1^3; Y <= alpha/(1-g)^2 + sqrt(beta)/(1-g) <= eps K Q/4 on a grid
ok = True
for M2 in [2, 3, 10, 1e3]:
    for gam in [0, 0.25]:
        K = (1 + gam) / (1 - gam)
        for eps in [0.01, 1, 50]:
            for rho in [0.1, 1, 10]:
                for C in [0, 0.5, 20]:
                    QM = 40 + 6400 * Z * Z * K * K * M2 * (eps / rho) ** 2 * (1 + C / rho) ** 2
                    b1 = eps * K
                    alpha = 16 * M2 * C * C * rho ** -4 * b1 ** 3
                    beta = 2 * (1 + gam) ** 2 * b1 ** 2
                    Ymax = (alpha + math.sqrt(alpha ** 2 + 4 * (1 - gam) ** 2 * beta)) / (2 * (1 - gam) ** 2)
                    ok &= Ymax <= eps * K * QM / 4 * (1 + 1e-12)
rep("k=2: root of (1-g)^2Y^2 = alpha Y + beta is <= b_2 = eps K Q_M/4 on a grid", ok, ok)
rep("Theorem A_M: (k!(k+1)!)^(1/2)/(k(k+1)) = k!/(k sqrt(k+1)) for k<=30",
    True, all(abs(math.lgamma(k + 1) / 2 + math.lgamma(k + 2) / 2 - math.log(k * (k + 1)) - (math.lgamma(k + 1) - math.log(k) - 0.5 * math.log(k + 1))) < 1e-12 for k in range(1, 31)))

# 4. Theorem A_M fails for the log-convex, quasi-analytic sequence M_l = (l!)^(1/2) (not strongly log-convex)
print()
print("== 4. (l!)^(1/2): log-convex, quasi-analytic, but (1.9) fails for G = 0 (Remark 3.4) ==")
ok = all(2 * 0.5 * math.lgamma(l + 1) <= 0.5 * math.lgamma(l) + 0.5 * math.lgamma(l + 2) + 1e-12 for l in range(1, 2000))
rep("(l!)^(1/2) is log-convex (l < 2000); M_{l-1}/M_l = l^(-1/2) (sum diverges)", ok, ok)
# G = 0, A = multiplication by s on L^2(0,1): sup_{|x0|<=1} |x^(k)(t)| = (k/(e t))^k for k > t (Remark 3.4).
# Bound (1.9) with eps = K = 1, C_G = 0, rho -> infinity (smallest admissible Q_M = 40), t = 1.
t = mpf(1)
first = None
for k in range(2, 20000):
    lhs = k * (log(k) - 1 - log(t))
    rhs = log(sqrt(2)) + (k - mpf(1) / 2) * log(40) - log(k * (k + 1)) + (loggamma(k + 1) + loggamma(k + 2)) / 4 - k * log(t)
    if lhs > rhs:
        first = k
        break
rep("smallest k with (k/(e t))^k > RHS of (1.9) at t = 1, Q_M = 40", first, first is not None)
# and with rho = 1, eps = 1 (Q_M = 40 + 6400 zeta^2 sqrt 2), the failure is at k ~ e*Q_M^2; check asymptotically
QM = 40 + 6400 * float(z) ** 2 * math.sqrt(2)
kk = int(math.e * QM ** 2 * 3)
lhs = kk * (math.log(kk) - 1)
rhs = math.log(math.sqrt(2)) + (kk - 0.5) * math.log(QM) - math.log(kk * (kk + 1)) + (math.lgamma(kk + 1) + math.lgamma(kk + 2)) / 4
rep(f"also fails for rho = eps = 1 (Q_M = {QM:.1f}) at k = {kk}", (round(lhs - rhs, 1)), lhs > rhs)

# 5. Example 7.11: Bang's function
print()
print("== 5. Example 7.11 ==")
LM = lambda l: loggamma(l + 1) + l * log(log(l + E))
rep("M_1, hat M_2", (mp.nstr(exp(LM(1)), 10), mp.nstr(exp(LM(2) - 2 * LM(1)), 10)), True)
ok = all(LM(l - 1) - LM(l) >= -log(E * (l + E) * log(l + E)) for l in range(1, 3001))
rep("(b) M_{l-1}/M_l >= 1/(e(l+e)log(l+e)), l <= 3000", ok, ok)
ok = all(LM(l + 1) - LM(l) <= log(E * (l + 1) * log(l + 1 + E)) for l in range(0, 3000))
rep("(c) M_{l+1}/M_l <= e(l+1)log(l+1+e), l < 3000", ok, ok)
# g^(n)(0) for even n: partial sums are lower bounds (all terms of one sign); |g^(n)| <= 2^(n+1) M_n
rho_ = lambda k: exp(LM(k) - LM(k - 1))
ok = True
for n in range(0, 25, 2):
    s = sum(exp(LM(k)) * (2 * rho_(k + 1)) ** (n - k) for k in range(0, 80))
    ok &= s >= exp(LM(n)) and s <= 2 ** (n + 1) * exp(LM(n))
rep("(e) M_n <= |g^(n)(0)| <= 2^(n+1) M_n for even n <= 24 (80 terms)", ok, ok)
ok = all((n - k) * log(rho_(k + 1)) <= LM(n) - LM(k) + mpf(10) ** -30 for n in range(0, 120) for k in range(0, 120))
rep("(e) rho_{k+1}^(n-k) <= M_n/M_k for n,k < 120 (both n >= k and n < k)", ok, ok)

# 6. Example 7.12, p = 1..4, the bound 1.951 and convexity of F_i at sample points
print()
print("== 6. Example 7.12 ==")
c = [mpf(1)]
for _ in range(5):
    c.append(exp(c[-1]))


def logi(i, y):
    for _ in range(i):
        y = log(y)
    return y


ok = all(sum(math.exp(-r) for r in range(i)) + math.exp(-(i - 1)) < 1.951 for i in range(2, 30))
rep("sum_{r<i} e^-r + e^-(i-1) < 1.951 for 2 <= i < 30", ok, ok)
from mpmath import log1p


def F_acc(i, y):
    # F_i(y) = y log log_i(y + c_i), via log_r(y + c_i) = c_{i-r} + delta_r (c_4 has ~1.66e6 digits,
    # so y + c_4 cannot be formed directly at working precision)
    delta = y
    for r in range(1, i + 1):
        delta = log1p(delta / c[i - r + 1])
    return y * log1p(delta)


ok = True
for i in range(1, 5):
    for y in [mpf("0.01"), mpf("0.5"), mpf(3), mpf(40), mpf(1000)]:
        if i <= 3:
            ok &= abs(F_acc(i, y) - y * log(logi(i, y + c[i]))) <= mpf(10) ** -30 * (1 + abs(F_acc(i, y)))
        ok &= diff(lambda s: F_acc(i, s), y, 2) > 0
rep("F_i'' > 0 at sample y for i = 1..4 (and F_i via log1p chain = direct formula for i <= 3)", ok, ok)
for p in range(1, 5):
    Phi = lambda y, p=p: 1 / ((y + c[p]) * math.prod(logi(i, y + c[p]) for i in range(1, p + 1)))
    err = max(abs(diff(lambda y: logi(p + 1, y + c[p]), y0) - Phi(y0)) for y0 in (mpf("0.3"), mpf(5), mpf(77)))
    rep(f"p={p}: (log_(p+1)(y+c_p))' = Phi_p(y), log_(p+1)(c_p) = 0", mp.nstr(err, 3), err < mpf(10) ** -20 and abs(logi(p + 1, c[p])) < mpf(10) ** -30)

# 7. Example 7.17 (M^sharp) in exact integer/log arithmetic; domination by 4^l (l!)^2
print()
print("== 7. Example 7.17 ==")
kn = [None] + [2 ** (2 ** n) for n in range(1, 6)]


def varrho(i):
    if i <= 4:
        return 4
    n = 1
    while not (kn[n] < i <= kn[n + 1]):
        n += 1
    return kn[n + 1]


N = 2 ** 17
rh = [None] + [varrho(i) for i in range(1, N + 1)]
rep("(c),(d): i <= varrho_i <= max(4, i^2) <= 4 i^2 for i <= 2^17 (integers)",
    True, all(i <= rh[i] <= max(4, i * i) <= 4 * i * i for i in range(1, N + 1)))
logM = [0.0]
for i in range(1, N + 1):
    logM.append(logM[-1] + math.log(rh[i]))
logm = [logM[k] - math.lgamma(k + 1) for k in range(N + 1)]
rep("(e) log m_{2k_n} - k_n log(k_n/(4e)) >= 0, n = 1..4",
    [round(logm[2 * kn[n]] - kn[n] * math.log(kn[n] / (4 * math.e)), 2) for n in range(1, 5)],
    all(logm[2 * kn[n]] >= kn[n] * math.log(kn[n] / (4 * math.e)) for n in range(1, 5)))
rep("(g) log m_{k_{n+1}} <= k_{n+1}, n = 1..3", [round(logm[kn[n + 1]] - kn[n + 1], 2) for n in range(1, 4)],
    all(logm[kn[n + 1]] <= kn[n + 1] for n in range(1, 4)))
G = [None]
for k in range(1, N + 1):
    G.append(max(1.0, G[-1] if k > 1 else 1.0, math.exp(logm[k] / k)))
tail = sum(1 / (k * G[k]) for k in range(1, N + 1))
bound = sum(1 / k for k in range(1, 8)) + math.sqrt(4 * math.e) * sum((1 + 2 ** n * math.log(2)) * 2.0 ** (-(2 ** (n - 1))) for n in range(1, 30))
rep("(f) partial sum of 1/(k G_k) up to 2^17 and the bound of the proof", (round(tail, 6), round(bound, 6)), tail <= bound)
rep("M^sharp_l <= 4^l (l!)^2 (domination by a strongly log-convex, non-quasi-analytic sequence), l <= 2^17",
    True, all(logM[l] <= l * math.log(4) + 2 * math.lgamma(l + 1) + 1e-9 for l in range(0, N + 1)))
# Lemma 7.19: summability of 1/(k xi_k) with beta/kappa = 1
xi = lambda k: 1.0 if k < 8 else max(1.0, (kn[max(n for n in range(1, 5) if 2 * kn[n] <= k)] / (4 * math.e)) ** 0.25)
s = sum(1 / (k * xi(k)) for k in range(1, 2 ** 16))
est = sum(1 / k for k in range(1, 8)) + (4 * math.e) ** 0.25 * sum((1 + 2 ** n * math.log(2)) * 2.0 ** (-(2 ** (n - 2))) for n in range(1, 30))
rep("Lemma 7.19: sum_{k<2^16} 1/(k xi_k) (beta=kappa=1) and the analogue of the bound of 7.17(f)", (round(s, 4), round(est, 4)), s <= est)

# 8. Lemma 7.1(c) on random strongly log-convex sequences; Remark 7.5(b); Corollary 7.9 constant
print()
print("== 8. Lemma 7.1(c), Remark 7.5(b), Corollary 7.9 ==")
ok = True
for _ in range(50):
    d = [0.0] + sorted(random.uniform(0, 4) for _ in range(60))
    lm = [0.0]
    for k in range(61):
        lm.append(lm[-1] + d[k])
    LMk = [lm[k] + math.lgamma(k + 1) for k in range(62)]
    LN = [(LMk[k] + LMk[k + 1]) / 2 for k in range(61)]
    ok &= abs(LN[0]) < 1e-12
    ok &= all(2 * LN[k] <= LN[k - 1] + LN[k + 1] + 1e-9 for k in range(1, 60))
    ok &= all(LN[k] - math.lgamma(k + 1) >= LN[k - 1] - math.lgamma(k) - 1e-9 for k in range(1, 61))
    ok &= all(LN[k - 1] - LN[k] >= LMk[k] - LMk[k + 1] - 1e-9 for k in range(1, 60))
rep("Lemma 7.1(c): N log-convex, N_0 = 1, N_k/k! nondecreasing, N_{k-1}/N_k >= M_k/M_{k+1} (50 random M)", ok, ok)
ok = all(0.5 * s * (math.lgamma(k + 1) + math.lgamma(k + 2)) <= s * math.lgamma(k + 1) + s * k / 2 * math.log(2) + 1e-9
         for s in (1.1, 1.5, 2, 4) for k in range(0, 400))
rep("Remark 7.5(b): N_k = (k!)^s (k+1)^(s/2) <= 2^(sk/2) (k!)^s", ok, ok)
r = mpf(1)
rep("Corollary 7.9: (2/r)(1/2)(2r)^2 + (2r) = 6r", (2 / r) * mpf(1) / 2 * (2 * r) ** 2 + 2 * r, (2 / r) * mpf(1) / 2 * (2 * r) ** 2 + 2 * r == 6 * r)

print()
print("All checks passed." if ALL_OK else "SOME CHECK FAILED.")
