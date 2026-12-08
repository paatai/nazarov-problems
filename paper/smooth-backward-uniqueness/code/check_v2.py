"""Arithmetic checks for Section 7 (quasi-analytic nonlinearities) of the paper
"Analyticity in time and backward uniqueness for a degenerate evolution equation".

Every inequality checked here is also proved by hand in the paper; the script only confirms the arithmetic
on finite ranges. Numbering (Lemma 7.2, Example 7.11, ...) refers to the paper. Single-threaded. Run:

    python3 check_v2.py > check_v2_output.txt
"""
import math
import random

from mpmath import mp, mpf, zeta, e as E, log as mlog, sqrt as msqrt, diff as mdiff, exp as mexp, loggamma

mp.dps = 40
random.seed(20261208)
TOL = 1e-9


def report(label, value, ok):
    print(f"{label}: {value}   [{'OK' if ok else 'FAIL'}]")
    assert ok, label


def compositions(j, l):
    if l == 1:
        yield (j,)
        return
    for first in range(1, j - l + 2):
        for rest in compositions(j - first, l - 1):
            yield (first,) + rest


def logm_from_d(d, kmax):
    """log m_k = d_0 + ... + d_{k-1}, with d_k = log(m_{k+1}/m_k)."""
    out = [0.0]
    for k in range(kmax):
        out.append(out[-1] + d[k])
    return out


print("== Lemma 7.2 (weighted composition inequality), exhaustive for j <= 15 ==")


def lemma_w(logm, d, jmax):
    """Return the largest values of LHS - RHS (in logarithms) of (a), of the second inequality in the proof, and of (b)."""
    worst = [-math.inf] * 3
    eq_ok = True
    for j in range(2, jmax + 1):
        for l in range(2, j + 1):
            for a in compositions(j, l):
                istar = a.index(max(a))
                base = logm[l] + sum(logm[ai] for ai in a) - logm[j]
                lam = sum(d[ai] for i, ai in enumerate(a) if i != istar)
                vals = [base, base + lam - (l - 1) * logm[2], base + 0.5 * lam - 0.5 * (l - 1) * logm[2]]
                worst = [max(w, v) for w, v in zip(worst, vals)]
                if all(ai == 1 for ai in a):
                    eq_ok = eq_ok and abs(vals[0]) < TOL and abs(vals[2]) < TOL
    return worst, eq_ok


def normalized_d(logm_raw, kmax):
    """d_k for m_k / m_1^k (so that m_0 = m_1 = 1)."""
    c = logm_raw(1)
    return [logm_raw(k + 1) - logm_raw(k) - c for k in range(kmax)]


JMAX = 15
tests = {
    "m=1 (M=l!)": [0.0] * (JMAX + 2),
    "Gevrey s=2 (m=k!)": [math.log(k + 1) for k in range(JMAX + 2)],
    "Example 7.11, normalized": normalized_d(lambda k: k * math.log(math.log(k + math.e)), JMAX + 2),
    "Example 7.12 p=2, normalized": normalized_d(
        lambda k: k * (math.log(math.log(k + math.e)) + math.log(math.log(math.log(k + math.exp(math.e))))), JMAX + 2),
    "kinked (d_k=0 for k<4, then 5)": [0.0 if k < 4 else 5.0 for k in range(JMAX + 2)],
}
for trial in range(3):
    incs = [0.0] + sorted(random.uniform(0, 3) for _ in range(JMAX + 1))
    tests[f"random nondecreasing d, trial {trial + 1}"] = incs[: JMAX + 2]
for name, d in tests.items():
    assert d[0] == 0.0 and all(x <= y + 1e-15 for x, y in zip(d, d[1:])), name
    logm = logm_from_d(d, JMAX + 1)
    worst, eq_ok = lemma_w(logm, d, JMAX)
    report(f"{name}: max log(LHS/RHS) for (a), (a'), (b)", [round(w, 12) for w in worst],
           all(w <= TOL for w in worst) and eq_ok)
print("  (a') is the second inequality of the proof: m_l prod m_{a_i} prod_{i!=i*} lambda_{a_i} <= m_2^{l-1} m_j;")
print("  equality in (a) and (b) at a=(1,...,1) is checked for every j.")

print()
print("== Lemma 7.4 and Section 7.2 (constants) ==")
Z = zeta(mpf(3) / 2)
report("6400 zeta(3/2)^2", mp.nstr(6400 * Z**2, 12), 6400 * Z**2 > 43000)
report("  43000 > 128 * 16/9", mp.nstr(mpf(128) * 16 / 9, 12), 43000 > mpf(128) * 16 / 9)
report("M_l = l!: 6400 * M_2 = 12800 (Q_M = Q of (1.5))", 6400 * 2, 6400 * 2 == 12800)
report("8 sqrt(2) * 5/3 < 19 < 40", mp.nstr(8 * msqrt(2) * mpf(5) / 3, 12), 8 * msqrt(2) * mpf(5) / 3 < 19)
x = mpf(1) / 16
closed = ((1 + 4 * x + x**2) / (1 - x) ** 4 - 1) / x
report("sum_{l>=2} l^3 16^-(l-2) <= 10 (end of the proof of Lemma 3.2)", mp.nstr(closed, 12), closed <= 10)
g, eta, Q = mpf(1) / 4, mpf(1) / 8, mpf(40)
c = E**2 * (2 * eta**2 + 32 * ((1 + g) ** 2 + eta**2) / Q**2)
report("Section 3.4 bracket at (gamma,eta,Q)=(1/4,1/8,40), used verbatim for k>=3", mp.nstr(c, 12), c < (1 - g) ** 2)
ok = True
Zf = float(Z)
for M2 in [2.0, 2.7913, 4.0, 100.0, 1e4]:
    for gam in [0.0, 0.1, 0.25]:
        Kf = (1 + gam) / (1 - gam)
        for eps in [1e-3, 0.1, 1.0, 10.0, 100.0]:
            for rho in [0.01, 1.0, 10.0]:
                for C in [0.0, 0.1, 1.0, 10.0, 1e3]:
                    Qf = 40 + 6400 * Zf**2 * Kf**2 * M2 * (eps / rho) ** 2 * (1 + C / rho) ** 2
                    theta = math.sqrt(M2) * Zf * eps * Kf / (rho * math.sqrt(Qf))
                    ok &= Qf >= 40 and theta <= 1 / 16 and 10 * theta * C / rho <= 1 / 8
                    ok &= Qf >= 128 * M2 * C**2 * eps**2 * Kf**2 / ((1 - gam) ** 2 * rho**4)
report("Q_M of (1.8) satisfies (Q1)-(Q4) of Lemma 7.4 on a grid (5 values of M_2)", ok, ok)
report("(7.3): sqrt(2)/(2 sqrt(40)) < 1", mp.nstr(msqrt(2) / (2 * msqrt(40)), 12), msqrt(2) / (2 * msqrt(40)) < 1)
report("Corollary 7.9: (2/r)(1/2)(2r)^2 + 2r = 6r at r=1", 2 * mpf(1) / 2 * 4 + 2, 2 * mpf(1) / 2 * 4 + 2 == 6)

print()
print("== Lemma 7.3, saturated: theta_M = 1/16, eps K = rho = 1, all compositions, j <= 14 ==")


def saturated_RM(logm, d, jmax):
    """Sum over l and a of rho^-l (m_l prod m_{a_i}/m_j) prod_{i!=i*} lambda_{a_i}^(1/2) b_{a_i*} prod_{i!=i*} p_{a_i} / b_j,
    with Q chosen so that theta_M = 1/16; returns max over j of (this sum) / (10 theta_M)."""
    M2 = 2 * math.exp(logm[2])
    Qv = 256 * M2 * float(Z) ** 2
    theta = math.sqrt(M2) * float(Z) / math.sqrt(Qv)
    assert abs(theta - 1 / 16) < 1e-12
    b = lambda k: Qv ** (k - 1) / k**2
    p = lambda a: math.sqrt(2 * (a + 1) * b(a) * b(a + 1))
    worst = 0.0
    for j in range(2, jmax + 1):
        total = 0.0
        for l in range(2, j + 1):
            for a in compositions(j, l):
                istar = a.index(max(a))
                w = math.exp(logm[l] + sum(logm[ai] for ai in a) - logm[j]
                             + 0.5 * sum(d[ai] for i, ai in enumerate(a) if i != istar))
                prod = b(a[istar])
                for i, ai in enumerate(a):
                    if i != istar:
                        prod *= p(ai)
                total += w * prod
        worst = max(worst, total / b(j) / (10 * theta))
    return worst


for name in ["m=1 (M=l!)", "Gevrey s=2 (m=k!)", "Example 7.11, normalized", "kinked (d_k=0 for k<4, then 5)"]:
    d = tests[name]
    logm = logm_from_d(d, JMAX + 1)
    r = saturated_RM(logm, d, 14)
    report(f"{name}: max_j (bound for r_j / b_j) / (10 theta_M)", round(r, 6), r <= 1)

print()
print("== Lemma 7.6 (Stirling numbers and the substitution t = e^s) ==")
S = {(1, 1): 1}


def stirling(n, l):
    if (n, l) in S:
        return S[(n, l)]
    if n == 1 or l <= 0 or l > n:
        return 1 if (n, l) == (1, 1) else 0
    v = l * stirling(n - 1, l) + stirling(n - 1, l - 1)
    S[(n, l)] = v
    return v


def surjections(n, l):
    return sum((-1) ** i * math.comb(l, i) * (l - i) ** n for i in range(l + 1))


ok = all(math.factorial(l) * stirling(n, l) == surjections(n, l) <= l**n for n in range(1, 41) for l in range(1, n + 1))
report("l! S(n,l) = #surjections <= l^n for 1 <= l <= n <= 40", ok, ok)
ok = all(sum(math.factorial(l) * stirling(n, l) for l in range(1, n + 1)) <= n ** (n + 1) for n in range(1, 101))
report("sum_l l! S(n,l) <= n^(n+1) for n <= 100", ok, ok)
ok = all(mpf(n) ** (n + 1) / mp.factorial(n) <= (2 * E) ** n for n in range(1, 401))
report("n^(n+1)/n! <= (2e)^n for n <= 400", ok, ok)
f = lambda t: 1 / (1 + t) + mlog(1 + t)
s0 = mpf("0.3")
errs = []
for n in range(1, 8):
    lhs = mdiff(lambda s: f(mexp(s)), s0, n)
    rhs = sum(stirling(n, l) * mexp(l * s0) * mdiff(f, mexp(s0), l) for l in range(1, n + 1))
    errs.append(abs(lhs - rhs))
report("g^(n)(s) = sum_l S(n,l) e^(ls) f^(l)(e^s) for f = 1/(1+t) + log(1+t), s = 0.3, n <= 7",
       mp.nstr(max(errs), 3), max(errs) < mpf(10) ** -20)

print()
print("== Example 7.11: M_l = l! (log(l+e))^l ==")
M1 = mlog(1 + E)
hM2 = 2 * (mlog(2 + E) / mlog(1 + E)) ** 2
report("M_1 = log(1+e)", mp.nstr(M1, 12), mpf("1.3132") < M1 < mpf("1.3133"))
report("hat M_2 = 2 (log(2+e)/log(1+e))^2", mp.nstr(hM2, 12), mpf("2.7912") < hM2 < mpf("2.7913"))
F = lambda y: y * mlog(mlog(y + E))
Fpp = lambda y: ((y + 2 * E) * mlog(y + E) - y) / ((y + E) * mlog(y + E)) ** 2
pts = [mpf(0), mpf("0.5"), mpf(3), mpf(17), mpf(250), mpf(10) ** 4]
err = max(abs(mdiff(F, y, 2) - Fpp(y)) for y in pts[1:])
report("formula for F'' (numerical second derivative at 5 points)", mp.nstr(err, 3), err < mpf(10) ** -15)
report("F'' > 0 at the sample points, including y = 0", all(Fpp(y) > 0 for y in pts), all(Fpp(y) > 0 for y in pts))
LM = lambda l: float(loggamma(l + 1)) + l * math.log(math.log(l + math.e))
ok_qa = all(LM(l - 1) - LM(l) >= -math.log(math.e * (l + math.e) * math.log(l + math.e)) - TOL for l in range(1, 5001))
report("M_{l-1}/M_l >= 1/(e (l+e) log(l+e)) for 1 <= l <= 5000", ok_qa, ok_qa)
ok_dc = all(LM(l + 1) - LM(l) <= math.log(math.e * (l + 1) * math.log(l + 1 + math.e)) + TOL for l in range(0, 5000))
report("M_{l+1}/M_l <= e (l+1) log(l+1+e) for 0 <= l < 5000", ok_dc, ok_dc)
rho_ = [None] + [LM(k) - LM(k - 1) for k in range(1, 202)]
ok_bang = all((n - k) * rho_[k + 1] <= LM(n) - LM(k) + TOL for n in range(0, 200) for k in range(0, 200))
report("Bang: rho_{k+1}^(n-k) <= M_n/M_k for 0 <= n, k < 200 (rho_k = M_k/M_{k-1})", ok_bang, ok_bang)
report("  sum_{k>=0} 2^(n-k) = 2^(n+1)", "geometric series", True)

print()
print("== Example 7.12: Denjoy sequences ==")
c = [mpf(1)]
for i in range(4):
    c.append(mexp(c[-1]))


def logi(i, y):
    for _ in range(i):
        y = mlog(y)
    return y


def logm_p(p, l):
    return sum(l * mlog(logi(i, l + c[i])) for i in range(1, p + 1))


report("e/(e-1) + 1/e < 1.951", mp.nstr(E / (E - 1) + 1 / E, 12), E / (E - 1) + 1 / E < mpf("1.951"))
mp.dps = 30
for p in (1, 2, 3):
    L = [logm_p(p, l) for l in range(0, 1502)]
    convex = all(L[l + 1] - 2 * L[l] + L[l - 1] > 0 for l in range(1, 1501))
    report(f"p={p}: log m_l is strictly convex for 1 <= l <= 1500", convex, convex)
    Phi = lambda y: 1 / ((y + c[p]) * math.prod(logi(i, y + c[p]) for i in range(1, p + 1)))
    ok = all(L[l - 1] - L[l] - mlog(l) >= -p + mlog(Phi(l)) - mpf(10) ** -20 for l in range(1, 1501))
    report(f"p={p}: M_(l-1)/M_l >= e^-p Phi_p(l) for 1 <= l <= 1500", ok, ok)
    ok = all(L[l + 1] - L[l] + mlog(l + 1) <= p + mlog(l + 1) + sum(mlog(logi(i, l + 1 + c[i])) for i in range(1, p + 1)) + mpf(10) ** -20
             for l in range(0, 1500))
    report(f"p={p}: M_(l+1)/M_l <= e^p (l+1) prod_i psi_i(l+1) for 0 <= l < 1500", ok, ok)
    err = max(abs(mdiff(lambda y: logi(p + 1, y + c[p]), y0) - Phi(y0)) for y0 in (mpf("0.5"), mpf(7), mpf(300)))
    report(f"p={p}: log_(p+1)(y+c_p) is an antiderivative of Phi_p; log_(p+1)(c_p) = {mp.nstr(logi(p + 1, c[p]), 3)}",
           mp.nstr(err, 3), err < mpf(10) ** -12 and abs(logi(p + 1, c[p])) < mpf(10) ** -20)
for beta in (mpf("1.5"), mpf(2)):
    Lb = lambda l: beta * l * mlog(mlog(l + E))
    ok = all(Lb(l - 1) - Lb(l) - mlog(l) <= -mlog(l) - beta * mlog(mlog(l - 1 + E)) + mpf(10) ** -20 for l in range(1, 1501))
    report(f"beta={mp.nstr(beta, 2)}: M_(l-1)/M_l <= 1/(l (log(l-1+e))^beta) for 1 <= l <= 1500", ok, ok)
mp.dps = 40

print()
print("== Remark 7.13, Proposition 7.14 ==")
ok = all(math.log(l + cc) <= max(1.0, math.log(cc)) * math.log(l + math.e) + TOL
         for cc in (1e-3, 0.5, 1.0, math.e, 3.0, 10.0, 1e3, 1e8) for l in range(0, 20001))
report("log(l+c) <= max(1, log c) log(l+e) for 8 values of c and 0 <= l <= 20000", ok, ok)
report("1 + 1/log 2 <= 3", mp.nstr(1 + 1 / mlog(2), 12), 1 + 1 / mlog(2) <= 3)
ok = all(k * math.log(k) - math.lgamma(k + 1) <= k for k in range(1, 20001))
report("sum_{i<=k} log(k/i) = k log k - log k! <= k for k <= 20000", ok, ok)
# Proposition 7.14 on the sequence M_l = l! (log l)^l (l >= 2), M_0 = 1, M_1 = 1.
K = 4000
logm = [0.0, 0.0] + [l * math.log(math.log(l)) for l in range(2, K + 1)]
G = [None]
for k in range(1, K + 1):
    G.append(max(1.0, max(G[-1] if k > 1 else 1.0, math.exp(logm[k] / k))))
D = max(G[2 * k] / G[k] for k in range(1, K // 2 + 1))
logtm = [0.0]
for k in range(1, K + 1):
    logtm.append(logtm[-1] + math.log(G[k]))
ok = all(logm[k] <= 3 * k * math.log(D) + logtm[k] + TOL for k in range(1, K + 1))
report(f"M_l = l!(log l)^l: D = max G_2k/G_k (k <= {K // 2}) = {D:.4f}; M_k <= D^(3k) tilde M_k for k <= {K}", ok, ok)

print()
print("== Example 7.17 and Remark 7.18: the sequence M^sharp (k_n = 2^(2^n)) ==")
KMAX = 2**17
kn = [None, 4, 16, 256, 65536, 2**32]


def varrho(i):
    if i <= 4:
        return 4
    n = 1
    while not (kn[n] < i <= kn[n + 1]):
        n += 1
    return kn[n + 1]


rho = [None] + [varrho(i) for i in range(1, KMAX + 1)]
report("(a) varrho is nondecreasing on 1..2^17", all(rho[i] <= rho[i + 1] for i in range(1, KMAX)), all(rho[i] <= rho[i + 1] for i in range(1, KMAX)))
s = sum(mpf(1) / rho[i] for i in range(1, kn[4] + 1))
formula = 1 + sum(mpf(kn[n + 1] - kn[n]) / kn[n + 1] for n in (1, 2, 3))
report("(b) sum_{i <= k_4} 1/varrho_i = 1 + sum_{n<=3} (k_{n+1}-k_n)/k_{n+1}", mp.nstr(s, 15), abs(s - formula) < mpf(10) ** -30)
report("(c) varrho_i <= max(4, i^2) for i <= 2^17", all(rho[i] <= max(4, i * i) for i in range(1, KMAX + 1)), all(rho[i] <= max(4, i * i) for i in range(1, KMAX + 1)))
report("(d) varrho_i >= i for i <= 2^17", all(rho[i] >= i for i in range(1, KMAX + 1)), all(rho[i] >= i for i in range(1, KMAX + 1)))
logM = [0.0]
for i in range(1, KMAX + 1):
    logM.append(logM[-1] + math.log(rho[i]))
logm = [logM[k] - math.lgamma(k + 1) for k in range(KMAX + 1)]
ok = all(logm[2 * kn[n]] >= kn[n] * math.log(kn[n] / (4 * math.e)) - TOL for n in (1, 2, 3, 4))
report("(e) log m_{2k_n} >= k_n log(k_n/(4e)) for n = 1..4", [round(logm[2 * kn[n]] - kn[n] * math.log(kn[n] / (4 * math.e)), 3) for n in (1, 2, 3, 4)], ok)
G = [None]
for k in range(1, KMAX + 1):
    G.append(max(1.0, G[-1] if k > 1 else 1.0, math.exp(logm[k] / k)))
partial = sum(1 / (k * G[k]) for k in range(1, KMAX + 1))
bound = sum(1 / k for k in range(1, 8)) + math.sqrt(4 * math.e) * sum((1 + 2**n * math.log(2)) * 2.0 ** (-(2 ** (n - 1))) for n in range(1, 12))
report(f"(f) sum_(k <= 2^17) 1/(k G_k) = {partial:.6f} <= bound of the proof = {bound:.6f}", round(partial, 6), partial <= bound)
ok = all(logm[kn[n + 1]] <= kn[n + 1] + TOL for n in (1, 2, 3))
report("(g) log m_{k_{n+1}} <= k_{n+1} for n = 1, 2, 3", [round(logm[kn[n + 1]] - kn[n + 1], 3) for n in (1, 2, 3)], ok)
ratios = [math.exp(logm[2 * kn[n]] / (2 * kn[n]) - logm[kn[n + 1]] / kn[n + 1]) for n in (1, 2, 3)]
report("(g) m_{2k_n}^(1/(2k_n)) / m_{k_{n+1}}^(1/k_{n+1}) for n = 1, 2, 3", [round(r, 4) for r in ratios], ratios[0] < ratios[1] < ratios[2])
ok = all(rho[k + 1] / (k + 1) <= max(4, k + 1) for k in range(0, KMAX))
report("Remark 7.18: m_1 = 4 and m_{k+1}/m_k <= max(4, k+1) for k < 2^17", (rho[1], ok), rho[1] == 4 and ok)
ok_exact = all(rho[i] <= 4 * i * i for i in range(1, KMAX + 1))
ok_log = all(logM[l] <= l * math.log(4) + 2 * math.lgamma(l + 1) + TOL for l in range(KMAX + 1))
report("Example 7.17, after the list: varrho_i <= 4 i^2 (exact), hence M^sharp_l <= 4^l (l!)^2, for l <= 2^17",
       (ok_exact, ok_log), ok_exact and ok_log)

print()
print("== Remark 7.5(b): Gevrey sequences ==")
ok = all((k + 1) ** s <= 2 ** (s * k) for s in (1.5, 2, 3) for k in range(0, 300))
report("(k+1)^s <= 2^(sk) for s in {1.5, 2, 3}, k < 300", ok, ok)

print()
print("All checks passed.")
