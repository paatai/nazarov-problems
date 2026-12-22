# Curated by Paata Ivanisvili
# Checks for the new Sections 11 and 12 of version 4 (formulas as printed). Evidence only; no proof uses them.
# Part A: exact integer/rational arithmetic (separation condition, the example floor((3/2)^j), the combinatorics of Theorem I).
# Part B: ball arithmetic (python-flint): the certificate of Proposition 11.2, and the certificate of Proposition 11.6.
import math, random
from fractions import Fraction as Fr
import flint
from flint import acb, arb, acb_series, ctx

random.seed(20261222)
bad = []
def check(name, ok):
    if not ok:
        bad.append(name)

# ---------------------------------------------------------------- Part A
def R(theta):
    r = 1
    while (theta - 1) * theta ** (r - 1) <= 1:
        r += 1
    return r

def separated(k, r, L=0):
    # k_0 = L, k_j = 0 for j < 0; condition k_i - k_{i-1} > k_{i-r}, 1 <= i <= n
    kk = [L] + list(k)
    return all(kk[i] - kk[i - 1] > (kk[i - r] if i >= r else 0) for i in range(1, len(kk)))

check("R values", (R(Fr(2)), R(Fr(3, 2)), R(Fr(7, 5)), R(Fr(21, 10))) == (2, 3, 4, 1))
seq = [(3 ** j) // (2 ** j) for j in range(1, 1001)]
check("floor((3/2)^j): ratio >= 7/5, j <= 1000", all(5 * seq[j + 1] >= 7 * seq[j] for j in range(999)))
check("floor((3/2)^j): first terms", seq[:7] == [1, 2, 3, 5, 7, 11, 17])
check("floor((3/2)^j): 3/2-(2/3)^j > 7/5 for j >= 6", Fr(3, 2) - Fr(2, 3) ** 6 > Fr(7, 5))
check("floor((3/2)^j): r = 4 works, r = 3 does not", separated(seq, 4) and not separated(seq, 3))
cnt = 0
for _ in range(3000):
    th = Fr(random.randint(105, 320), 100); k = [random.randint(1, 6)]
    for _ in range(random.randint(1, 14)):
        k.append(math.ceil(th * k[-1]) + random.choice([0, 0, 0, 1, 2, random.randint(0, k[-1])]))
    check("lacunary => separated with R(theta)", separated(k, R(th))); cnt += 1
print("A1: R(theta), floor((3/2)^j) and %d random lacunary sequences checked" % cnt)

# Theorem I: random spectral sets, exact rational arithmetic; Steps 1 and 3 of the proof.
tested = pts = 0
while tested < 1500:
    th = Fr(random.randint(110, 350), 100); th1 = (1 + th) / 2
    r = 2
    while (th1 - 1) * th1 ** (r - 1) <= 2:
        r += 1
    a = Fr(random.randint(5, 60)); c = Fr(1, 8 * (r + 3)); a1 = (r + 3) * a
    lam = Fr(random.randint(-30, 30), 10); Lam = Fr(random.randint(60, 300), 10)          # Lambda_k >= 2|lambda|
    t = Fr(random.randint(0, 900), 10); iv = []
    for _ in range(random.randint(1, 12)):
        l = c / a * Fr(random.randint(0, 100), 100); iv.append((t, l)); t = th * (t + l) + Fr(random.choice([0, 0, random.randint(0, 200)]), 100)
    s = [(t + lam, l) for t, l in iv]; W = Lam + abs(lam)
    i0 = next((i for i, (x, l) in enumerate(s) if x >= th1 * W), None)
    near = s if i0 is None else s[:i0]
    Lp = max([W] + [x + l for x, l in near if x + l > 0])
    check("Lambda' <= theta' W + 1", Lp <= th1 * W + 1)
    if i0 is None:
        continue
    for i in range(max(i0, 1), len(s)):
        check("(a)", s[i][0] >= th1 * (s[i - 1][0] + s[i - 1][1]))
    check("(b)", s[i0][0] >= th1 * Lp)
    om = 1 / (4 * a1) * Fr(random.randint(1000, 2000), 1000); L = math.floor(4 * a1 * Lp); k = []
    for x, l in s[i0:]:
        lo, hi = math.ceil(x / om), math.floor((x + l) / om)
        check("one lattice point per interval", hi - lo <= 0)
        k += [m for m in range(lo, hi + 1) if m >= L + 1]
    if k:
        check("k_1 >= theta' L/2", k[0] >= th1 * L / 2)
        check("separated with r", separated(k, r, L)); pts += len(k)
    tested += 1
print("A2: Theorem I, Steps 1 and 3: %d spectral sets, %d head terms" % (tested, pts))

# ---------------------------------------------------------------- Part B
def coeffs(arcs, l, Q):
    # Taylor coefficients of exp(l*(H[chi_F]-H[chi_F](0))), F^c = union of arcs (a,b) in R/Z; H[chi_F] = nu + 2 sum_m chi_F^(m) z^m
    pi = arb.pi(); s = [acb(0)] * (Q + 1)
    for m in range(1, Q + 1):
        z = acb(0)
        for a, b in arcs:
            z += (acb(0, -2 * m) * pi * arb(a)).exp() - (acb(0, -2 * m) * pi * arb(b)).exp()
        s[m] = -2 * z / (acb(0, 2 * m) * pi)
    old = ctx.cap; ctx.cap = Q + 1
    e = acb_series([acb(l) * c for c in s], Q + 1).exp(); out = [e[i] for i in range(Q + 1)]
    ctx.cap = old
    return out

def random_arcs(m, beta):
    cuts = sorted(random.random() for _ in range(m)); w = [random.random() for _ in range(m)]; S = sum(w); out = []
    for i, x in enumerate(cuts):
        nxt = cuts[i + 1] if i + 1 < m else 1 + cuts[0]
        out.append((x, min(x + beta * w[i] / S, nxt - 1e-9)))
    return out

def n2(v):
    return sum((abs(c) ** 2 for c in v), arb(0))
def f(x):
    return float(x.mid())

ctx.prec = 1400
models = 0; worst = 0.0
for trial in range(24):
    L0 = random.choice([0, 0, 2, 5]); th = random.choice([1.4, 1.5, 1.8, 2.2, 3.0])
    k = [L0 + random.randint(1, 3)]
    while k[-1] < 90:
        k.append(math.ceil(max(th * k[-1], k[-1] + 1)))
    arcs = random_arcs(random.randint(1, 12), random.choice([0.05, 0.15, 0.3])); beta = sum(b - a for a, b in arcs); nu = 1 - beta
    l = random.choice([5.0, 20.0, 60.0]); d = coeffs(arcs, l, k[-1])
    G2 = []; acc = arb(0)
    for c in d:
        acc += abs(c) ** 2; G2.append(acc)
    check("Gamma <= rho^-(1-nu)", f(G2[-1]) <= math.exp(2 * beta * l) * (1 + 1e-9))
    ctx.cap = L0 + 1; inv = acb_series(d[:L0 + 1], L0 + 1).inv() if L0 else None
    v = [acb(0)] * (k[-1] + 1)
    for j in range(L0 + 1):
        v[j] = inv[j] if L0 else acb(1)
    ctx.cap = 10
    S2 = n2(v); check("S_L", f(S2) <= (2.0 ** L0 * math.exp(2 * beta * l)) ** 2 * (1 + 1e-9)); prod = S2; prev = L0
    for ki in k:
        p = ki - prev - 1; Ri = sum((v[m] * d[ki - m] for m in range(prev + 1)), acb(0))
        for q in range(p + 1):
            v[ki - q] = -Ri * d[q].conjugate() / G2[p]
        prod *= G2[ki] / G2[p]; prev = ki
        check("norm step", f(n2(v)) <= f(prod) * (1 + 1e-9))
    for kk in list(range(1, L0 + 1)) + k:
        check("coefficient of psi v", f(abs(sum((v[m] * d[kk - m] for m in range(kk + 1)), acb(0)))) < 1e-60)
    r = 1
    while not separated(k, r, L0):
        r += 1
    check("product <= S Gamma^r", f(prod) <= f(S2 * G2[k[-1]] ** r) * (1 + 1e-9)); models += 1
print("B1: Proposition 11.2: %d models" % models)

ctx.prec = 2600
models = 0
for theta, F_arc in ((2.0, 0.35), (2.5, 0.3), (3.0, 0.4), (1.7, 0.5)):
    # F = arc around the point 1 of length F_arc with some small holes; z_0 = s in (0,1) real
    h = F_arc / 2; holes = [(0.3 * h, 0.3 * h + 0.002), (-0.5 * h - 0.001, -0.5 * h)]
    arcs = [(h, 1 - h)] + holes; r = 1
    while (theta - 1) * theta ** (r - 1) < 3:
        r += 1
    k0 = min(theta - 1, (theta - 1) ** 2)
    def eps(s):
        # harmonic measure of F^c at the point s: int_a^b (1-s^2)/|1-s e(-x)|^2 dx = [arctan((1+s)/(1-s) tan(pi x))/pi] with the branch on (-1/2,1/2]
        g = lambda x: math.atan((1 + s) / (1 - s) * math.tan(math.pi * x)) / math.pi if abs(x) < 0.5 else 0.5 * (1 if x > 0 else -1)
        return 1 - (2 * g(h) - sum(g(b) - g(a) for a, b in holes))
    s = 0.5
    while eps(s) > min(1 / (2 * (r + 1)), k0 / 2) and s < 0.9999:
        s = 1 - (1 - s) / 1.3
    e = eps(s)
    if e > min(1 / (2 * (r + 1)), k0 / 2):
        continue
    al = 0.5 * math.sqrt(1 - s * s)
    q = [random.randint(1, 3)]
    while len(q) < 40:
        q.append(math.ceil(theta * q[-1]))
    for ql in [x for x in q if s ** (k0 * x - 1) < al]:
        l = (math.log(al) - (k0 * ql - 1) * math.log(s)) / e                             # log(1/rho): s^(k0 ql -1) rho^-eps = alpha
        k = [x - ql for x in q if x > ql][:4]
        if 2 * k[-1] > 1500 or l > 400:
            break
        d0 = coeffs(arcs, l, 2 * k[-1]); beta = sum(b - a for a, b in arcs)
        Om0 = arb(l * (1 - beta)).exp(); Omz = arb(l * (1 - e)).exp()                    # Omega(0), Omega(z_0)
        d = [c * Om0 / Omz for c in d0]; A2 = []; acc = arb(0)
        for c in d:
            acc += abs(c) ** 2; A2.append(acc)
        check("A <= rho^-eps", math.log(f(A2[-1])) / 2 <= e * l * (1 + 1e-6) + 1e-6)
        P = [k[0] - 1] + [k[i] - k[i - 1] - 1 for i in range(1, len(k))]
        check("A(p_i) >= alpha", all(f(A2[p]) >= al * al * (1 - 1e-9) for p in P))
        neg = 2 * k[-1]                                                                   # frequencies -neg..k_J of v (tail s^neg neglected)
        v = {-m: arb(s) ** m / Omz for m in range(neg + 1)}; nv0 = sum((abs(c) ** 2 for c in v.values()), arb(0)); bound = nv0; pk = 0
        for ki, p in zip(k, P):
            Ri = sum((acb(c) * d[ki - m] for m, c in v.items() if ki - m < len(d)), acb(0))
            for qq in range(p + 1):
                v[ki - qq] = -Ri * d[qq].conjugate() / A2[p]
            bound *= (A2[2 * ki].sqrt() + arb(s) ** ki * arb(e * l).exp()) ** 2 / A2[p]
            check("norm (11.9)", f(sum((abs(c) ** 2 for c in v.values()), arb(0)) / bound) <= 1 + 1e-6)
        num = 1.0
        for ki, p in zip(k, P):
            num *= math.sqrt(f(A2[2 * ki] / A2[p]))
        check("telescoping", num <= (math.exp(e * l) / al) ** r * (1 + 1e-6)); models += 1
print("B2: Proposition 11.6: %d models" % models)
print("FAILED: %s" % sorted(set(bad)) if bad else "all checks passed")
