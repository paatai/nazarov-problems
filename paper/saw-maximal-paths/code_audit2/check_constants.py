"""Auditor 2: numerical verification of every explicit constant in main.tex (Sections 2, 4, 5, 6, 8, 9)."""
import math
from mpmath import mp, mpf, log, exp, e, sqrt, findroot

mp.dps = 30
ok = True


def check(c, msg):
    global ok
    print(("OK   " if c else "FAIL ") + msg)
    ok = ok and bool(c)


lam = mpf("0.08") * e                     # lambda at p = 0.01 (worst case)
check(lam < mpf("0.2175") and lam < mpf("0.21747"), f"lambda(p=0.01) = {lam}")
check(log(1 / lam) > mpf("1.525") and log(1 / lam) >= mpf("1.5257"), f"ln(1/lambda) = {log(1/lam)}")

# Lemma 2.7: a(s) <= binom(8s, s-1) <= e (8e)^(s-1); check the second inequality for s = 2..400
check(all(math.comb(8 * s, s - 1) <= mpf(e) * (8 * e) ** (s - 1) for s in range(2, 400)),
      "Lemma 2.7: binom(8s,s-1) <= e(8e)^(s-1), s = 2..399")

# Lemma 4.2
p = mpf("0.01")
val = e * p * lam**3 * (2 - lam) / (1 - lam) ** 2
series = sum((l - 2) * e * (8 * e) ** (l - 1) * p**l for l in range(4, 400))
check(abs(series - val) < mpf("1e-25"), f"Lemma 4.2: closed form of the series = {val}")
check(val < mpf("0.000814") and p + val <= mpf("0.010814") and p + val < mpf(1) / 92,
      f"Lemma 4.2: 1 - theta <= {p + val} < 1/92 = {mpf(1)/92}")
check(mpf(92) ** -1 <= exp(-mpf("4.52")), f"Theorem A: 92^(-1) = {1/mpf(92)} <= e^(-4.52) = {exp(-mpf('4.52'))}")

# Lemma 5.4
th = log(mpf("1.5"))
le = lam * mpf("1.5")
G = mpf("0.01") * mpf("1.5") + le**2 / (1 - le)
check(le <= mpf("0.326194") and G <= mpf("0.17292"), f"Lemma 5.4: lambda e^theta = {le}, G <= {G}")
check(log(1 + G) <= mpf("0.1595") and th / 2 >= mpf("0.20273") and th / 2 - log(1 + G) >= mpf("0.0432"),
      f"Lemma 5.4: ln(1+G) = {log(1+G)}, theta/2 = {th/2}, difference = {th/2 - log(1+G)}")
# exact G (not the bound) with a(s) <= binom(8s, s-1), for a sanity check
Gex = sum(math.comb(8 * s, s - 1) * mpf("0.01") ** s * mpf("1.5") ** s for s in range(1, 300))
print(f"     (Lemma 5.4: G with a(s) <= binom(8s,s-1) at p = 0.01 is {Gex})")
# Lemma 5.5
check((log(5) - 1) / 20 > mpf("0.03047"), f"Lemma 5.5: (ln 5 - 1)/20 = {(log(5)-1)/20}")
check(20 * e * mpf("0.01") < 1, "Lemma 5.5: 20ep < 1")

# Corollary 2.10: sum_{l>=r} l lam^l = lam^r (r(1-lam)+lam)/(1-lam)^2
for r in (1, 4, 10, 50):
    s = sum(l * lam**l for l in range(r, 2000))
    check(abs(s - lam**r * (r * (1 - lam) + lam) / (1 - lam) ** 2) < mpf("1e-25"), f"Cor 2.10 identity, r = {r}")
# Cor 2.10 last claim: (2 sqrt(n+1)+1) lam^(2 sqrt(n+1)) (1-lam)^(-2) <= e^(-3 sqrt n) for large n; find threshold
def cor210(nn):
    t = 2 * sqrt(nn + 1)
    return (t + 1) * lam**t / (1 - lam) ** 2
thr = None
for k in range(1, 400):
    nn = k * k
    if all(cor210(m) <= exp(-3 * sqrt(m)) for m in range(nn, nn + 2 * k + 2)):
        if thr is None:
            thr = nn
    else:
        thr = None
print(f"     (Cor 2.10: bound <= e^(-3 sqrt n) holds for all tested n >= {thr}, tested up to 160000)")

# Section 5.4 bookkeeping, exact integer arithmetic for all n in [10^4, 2*10^6]
bad = []
worst_ratio = 0
for nn in range(10**4, 2 * 10**6 + 1):
    s0 = -(-nn // 200)
    l = ((nn // 2) - 4 * s0 - 12) // 5
    l2 = l + s0 + 2
    N2 = l2 + 1
    conds = [
        l >= 0.096 * nn - 4.3,
        N2 >= 0.101 * nn - 1.3,
        5 * l + 4 * s0 + 12 <= nn // 2,
        l - 0.65 * N2 - 0.1 * (l + 1) >= 0.25 * l - 0.00325 * nn - 2.7 - 1e-9,
        (0.25 * l - 0.00325 * nn - 2.7) >= 0.02075 * nn - 3.8 - 1e-9,
        (0.02075 * nn - 3.8) / 2 >= 0.01 * nn,
        min(math.ceil(0.010375 * nn - 1.9), nn // 4) >= nn / 100,
        l2 <= nn,
    ]
    if not all(conds):
        bad.append((nn, conds))
        if len(bad) > 5:
            break
    if nn % 1000 == 0 or nn < 10100:
        lamf = float(lam)
        logs = [math.log(nn + 1) + s0 * math.log(lamf), -0.0432 * N2, -0.03047 * N2, -0.03047 * (l + 1)]
        mx = max(logs)
        logPG = mx + math.log(sum(math.exp(v - mx) for v in logs))
        worst_ratio = max(worst_ratio, math.exp(logPG + nn / 400))
check(not bad, f"Section 5.4: all integer inequalities hold for n in [10^4, 2*10^6] (first failures: {bad[:2]})")
check(worst_ratio < 1, f"Section 5.4: P(G^c) bound / e^(-n/400) <= {worst_ratio:.4g} on the tested n")
# the approximate display: check the four approximations at n = 10^4
nn = 10**4
s0 = -(-nn // 200); l = ((nn // 2) - 4 * s0 - 12) // 5; N2 = l + s0 + 3
print(f"     (n=10^4: s0={s0}, l={l}, N2={N2}, 0.096n-4.3={0.096*nn-4.3}, 0.101n-1.3={0.101*nn-1.3})")
check(float(lam) ** (1 / 200) <= math.exp(-0.00762), "Section 5.4: lambda^(n/200) <= e^(-0.00762 n)")
check(0.0432 * 0.101 >= 0.00436 and 0.0432 * 1.3 <= 0.06 and 0.03047 * 0.101 >= 0.00307 and 0.03047 * 1.3 <= 0.04
      and 0.03047 * 0.096 >= 0.00292 and 0.03047 * 3.3 <= 0.11, "Section 5.4: the four exponents of the display")

# Theorem C(c): e^(-n/400) + e^(-3 sqrt n) <= e^(-2 sqrt n): threshold
f = lambda x: math.exp(-x / 400) + math.exp(-3 * math.sqrt(x)) - math.exp(-2 * math.sqrt(x))
lo = 10**4
while f(lo) > 0:
    lo = int(lo * 1.1)
print(f"     (Theorem C(c): e^(-n/400)+e^(-3sqrt n) <= e^(-2 sqrt n) from about n = {lo}; n_2 is at least of this order)")

# Theorem A: final inequality; find n0 for c in {1, 0.5, 0.1}
for c in (1.0, 0.5, 0.1):
    def ok_at(x):
        t = c * math.sqrt(x) / math.log(x)
        m = math.ceil(t)
        exact = t * math.log(2) + (m / c) * math.log(x + 2) - 2 * math.sqrt(x)
        bound = -math.sqrt(x) + t * math.log(2) + 1 + math.log(x + 2) / c
        a1 = exact <= bound
        a2 = bound <= -4 * t
        a3 = math.exp(-4.52 * t) + math.exp(-4 * t) <= math.exp(-3 * t)
        a4 = t <= x / 1000
        return a1, a2 and a3 and a4
    allexact = all(ok_at(x)[0] for x in list(range(4, 10**5)) + [10**k for k in range(5, 13)])
    x = 10
    while not ok_at(x)[1]:
        x = int(x * 1.05) + 1
    print(f"     (Theorem A, c_Theta={c}: displayed inequality exact<=bound for all tested n>=4: {allexact}; "
          f"the remaining inequalities hold from about n = {x:.3g})")
    check(allexact, f"Theorem A display (c={c})")
# at n = 3 the step ln(n+2) <= ln n + 2/n combined with 2/(sqrt n ln n) <= 1 fails, harmless since n >= n_2
print(f"     (Theorem A: 2/(sqrt(3) ln 3) = {2/(math.sqrt(3)*math.log(3)):.4f} > 1; at n >= 4 it is <= 1)")

# Proposition 9.1(b): constant 0.00082
lam2 = mpf("0.21747")
cst = lam2**4 / 8 * (2 / (1 - lam2) + lam2 / (1 - lam2) ** 2)
check(cst <= mpf("0.00082"), f"Prop 9.1(b): constant = {cst}")
# Remark 9.2
check(log(1 / mpf("0.99")) <= mpf("0.0101"), f"Remark 9.2: ln(1/0.99) = {log(1/mpf('0.99'))}")

# Remark 8.2: ln(phi), mu = 17/32, threshold 0.94537
phi = (1 + sqrt(5)) / 2
H = lambda x: -x * log(x) - (1 - x) * log(1 - x)
I = lambda x: log(2) - H(x)
root = findroot(lambda x: I(x) - log(phi), (mpf("0.9"), mpf("0.99")), solver="bisect")
check(abs(log(phi) - mpf("0.4812")) < mpf("0.0001"), f"Remark 8.2: ln(phi) = {log(phi)}")
check(mpf(1) / 2 + (mpf(1) / 4) / 8 == mpf(17) / 32, "Remark 8.2: mu = E w + Delta/8 = 17/32 for Bernoulli(1/2)")
print(f"     (Remark 8.2: I(mu) = ln(phi) at mu* = {root})")
print(("NOTE " if root < mpf("0.94537") else "OK   ")
      + "Remark 8.2: the paper's threshold 0.94537 is ABOVE mu*, so 'I(mu) < ln(phi) for every mu < 0.94537' fails on (mu*, 0.94537)")
check(root > mpf("0.94536"), "Remark 8.2: corrected threshold: I(mu) < ln(phi) for every mu <= 0.94536")
check(I(mpf(17) / 32) < log(phi), f"Remark 8.2: I(17/32) = {I(mpf(17)/32)} < ln(phi)")

print("ALL OK" if ok else "SOME CHECK FAILED")
