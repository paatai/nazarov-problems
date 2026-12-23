# Curated by Paata Ivanisvili
# Tests of the formulas in Sections 11 and 12 of version 4, as printed. Evidence only: no proof in the paper uses them.
# A: exact rational arithmetic (R(eta), the example floor((3/2)^j), Step 2 of the proof of Theorem I).
# B: ball arithmetic (python-flint): Propositions 11.2 and 11.4, Remark 11.3, Remark 12.1(b), Lemma 11.5, Proposition 11.6.
import math, random
from fractions import Fraction as Fr
from flint import acb, arb, acb_series, acb_mat, ctx

random.seed(20261222)
bad = []
def check(name, ok):
    if not ok:
        bad.append(name)

# ------------------------------------------------------------------ A
def R(eta):                                   # least r >= 1 with eta^r < 1 - eta
    r = 1
    while eta ** r >= 1 - eta:
        r += 1
    return r

def separated(k, r):                          # (11.4): k_i - k_{i-1} > k_{i-r} for r < i <= n   (k = [k_1, ..., k_n])
    return all(k[i] - k[i - 1] > k[i - r] for i in range(r, len(k)))

check("values of R", (R(Fr(2, 5)), R(Fr(1, 2)), R(Fr(2, 3)), R(Fr(5, 7))) == (1, 2, 3, 4))
seq = [3 ** j // 2 ** j for j in range(1, 1001)]
check("k_j <= 5/7 k_{j+1}", all(7 * seq[j] <= 5 * seq[j + 1] for j in range(999)))
check("first terms", seq[:6] == [1, 2, 3, 5, 7, 11])
cnt = 0
for _ in range(4000):
    eta = Fr(random.randint(20, 95), 100); k = [random.randint(1, 6)]
    for _ in range(random.randint(0, 14)):
        k.append(math.ceil(k[-1] / eta) + random.choice([0, 0, 0, 1, 2, random.randint(0, k[-1])]))
    check("Theorem H: k_j <= eta k_{j+1} implies (11.4) with r = R(eta)", separated(k, R(eta))); cnt += 1
print("A1: R(eta), floor((3/2)^j) for j <= 1000, %d lacunary sequences" % cnt)

sets = heads = longest = 0
while sets < 4000:
    eta = Fr(random.randint(20, 90), 100); r = R(eta); M = r + 3
    lo, hi = eta, Fr(1)                       # eta' in (eta,1) with eta'^r < 1 - eta'
    e1 = (lo + hi) / 2
    while e1 ** r >= 1 - e1:
        hi = e1; e1 = (lo + hi) / 2
    ak = Fr(random.randint(5, 60)); c = Fr(999, 1000) / (4 * M); lam = Fr(random.randint(-30, 30), 10)
    Lk = max(Fr(random.randint(20, 300), 10), (1 - eta) * abs(lam) / (e1 - eta))          # "k sufficiently large"
    a = M * ak; La = Lk + abs(lam); om = Fr(random.randint(1000, 2000), 1000) / (4 * a); L = math.floor(4 * a * La)
    t = Fr(random.randint(0, 900), 10); k = []
    for _ in range(random.randint(1, 14)):
        l = c / ak * Fr(random.choice([100, 100, random.randint(0, 100)]), 100)
        m0, m1 = math.ceil((t + lam) / om), math.floor((t + l + lam) / om)                # t <= m omega - lambda <= t + l
        check("at most one lattice point", m1 <= m0)
        k += [m for m in range(m0, m1 + 1) if m >= L + 1]                                 # M in Lemma 2.6: |m| >= L+1
        t = (t + l) / eta + Fr(random.choice([0, 0, random.randint(0, 200)]), 100)
    check("k_j omega > Lambda", all(m * om > La for m in k))
    check("k_j <= eta' k_{j+1}", all(k[j] <= e1 * k[j + 1] for j in range(len(k) - 1)))
    check("(11.4) with r = R", separated(k, r))
    sets += 1; heads += len(k); longest = max(longest, len(k))
print("A2: Theorem I, Step 2: %d spectral sets, %d head terms (at most %d in one head)" % (sets, heads, longest))

# ------------------------------------------------------------------ B
def coeffs(arcs, l, Q):
    # Taylor coefficients of Omega/Omega(0) = exp(l (H[chi_F] - |F|)), l = log(1/rho), T\F = union of the arcs (a,b)
    pi = arb.pi(); s = [acb(0)] * (Q + 1)
    for m in range(1, Q + 1):
        z = acb(0)
        for x, y in arcs:
            z += (acb(0, -2 * m) * pi * arb(x)).exp() - (acb(0, -2 * m) * pi * arb(y)).exp()
        s[m] = -2 * z / (acb(0, 2 * m) * pi)
    old = ctx.cap; ctx.cap = Q + 1
    e = acb_series([acb(l) * u for u in s], Q + 1).exp(); out = [e[i] for i in range(Q + 1)]
    ctx.cap = old
    return out

def random_arcs(m, beta):
    cuts = sorted(random.random() for _ in range(m)); w = [random.random() for _ in range(m)]; S = sum(w); out = []
    for i, x in enumerate(cuts):
        nxt = cuts[i + 1] if i + 1 < m else 1 + cuts[0]
        out.append((x, min(x + beta * w[i] / S, nxt - 1e-9)))
    return out

def n2(v):
    return sum((abs(u) ** 2 for u in v), arb(0))
def f(x):
    return float(x.mid())
def gram_det(vs):
    n = len(vs)
    if n == 0:
        return arb(1)
    G = acb_mat(n, n)
    for i in range(n):
        for j in range(n):
            G[i, j] = sum((x * y.conjugate() for x, y in zip(vs[i], vs[j])), acb(0))
    return G.det().real

ctx.prec = 1600
models = 0; ratio = 0.0
for trial in range(30):
    L = random.choice([0, 0, 2, 5]); q = random.choice([1.4, 1.5, 1.8, 2.2, 3.0]); k = [L + random.randint(1, 3)]
    while k[-1] < 80:
        k.append(math.ceil(max(q * k[-1], k[-1] + 1)))
    arcs = random_arcs(random.randint(1, 12), random.choice([0.05, 0.15, 0.3])); beta = sum(y - x for x, y in arcs); nu = 1 - beta
    l = random.choice([5.0, 20.0, 60.0]); d = coeffs(arcs, l, k[-1]); G2 = []; acc = arb(0)
    for u in d:
        acc += abs(u) ** 2; G2.append(acc)
    check("(11.2)", f(G2[-1]) <= math.exp(2 * beta * l) * (1 + 1e-9))
    old = ctx.cap; ctx.cap = L + 1
    inv = acb_series(d[:L + 1], L + 1).inv() if L else None
    ctx.cap = old
    v = [acb(0)] * (k[-1] + 1)
    for j in range(L + 1):
        v[j] = inv[j] if L else acb(1)
    S2 = n2(v); prod = S2; prev = L
    check("S_L", f(S2) <= (2.0 ** L * math.exp(2 * beta * l)) ** 2 * (1 + 1e-9))
    for ki in k:
        p = ki - prev - 1; Ri = sum((v[m] * d[ki - m] for m in range(prev + 1)), acb(0))
        for qq in range(p + 1):
            v[ki - qq] = -Ri * d[qq].conjugate() / G2[p]
        prod *= G2[ki] / G2[p]; prev = ki
        check("(c) in Prop. 11.2", f(n2(v) / prod) <= 1 + 1e-9)
    J = list(range(1, L + 1)) + k
    check("(b) in Prop. 11.2", max(f(abs(sum((v[m] * d[j - m] for m in range(j + 1)), acb(0)))) for j in J) < 1e-60)
    C = {j: [d[j - m].conjugate() if m <= j else acb(0) for m in range(k[-1] + 1)] for j in [0] + J}
    mu2 = gram_det([C[j] for j in J]) / gram_det([C[j] for j in [0] + J])                 # Remark 11.3
    check("mu_J <= ||v_n||", f(mu2 / n2(v)) <= 1 + 1e-9); check("mu_J >= 1", f(mu2) >= 1 - 1e-9)
    check("D(C_1..C_L) = ||v_0||^2", abs(f(gram_det([C[j] for j in range(1, L + 1)]) / S2) - 1) < 1e-9)
    r = 1
    while not separated(k, r):
        r += 1
    top = arb(1)
    for ki in k[-min(r, len(k)):]:
        top *= G2[ki]
    check("proof of Prop. 11.4", f(prod / (S2 * top)) <= 1 + 1e-9); models += 1
print("B1: (11.2), Propositions 11.2 and 11.4, Remark 11.3: %d models" % models)

# Remark 12.1(b): sup_y Gamma_y(A+s)/Gamma_y(A+s-kappa-1) = largest generalized eigenvalue; least-norm w from the Gram matrix
models = 0
for trial in range(25):
    kap = random.randint(0, 8); A = kap + random.randint(0, 25); s = random.randint(1, 4)
    arcs = random_arcs(random.randint(1, 8), random.choice([0.1, 0.3])); l = random.choice([3.0, 8.0]); d = coeffs(arcs, l, A + s)
    get = lambda q: d[q] if q >= 0 else acb(0)
    v = [acb(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(kap + 1)]
    rows = lambda lo, hi: [[get(A + j - m) for m in range(lo, hi + 1)] for j in range(1, s + 1)]   # functional g -> (psi g)^(A+j)
    T, V = rows(kap + 1, A + s), rows(0, kap)
    b = [sum((x * y for x, y in zip(V[j], v)), acb(0)) for j in range(s)]
    GT = acb_mat(s, s); GA = acb_mat(s, s)
    for i in range(s):
        for j in range(s):
            GT[i, j] = sum((x * y.conjugate() for x, y in zip(T[i], T[j])), acb(0))
            GA[i, j] = GT[i, j] + sum((x * y.conjugate() for x, y in zip(V[i], V[j])), acb(0))
    y = GT.solve(acb_mat(s, 1, [-u for u in b]))
    w = [sum((T[j][m].conjugate() * y[j, 0] for j in range(s)), acb(0)) for m in range(len(T[0]))]
    check("equations for w", max(f(abs(sum((x * z for x, z in zip(T[j], w)), acb(0)) + b[j])) for j in range(s)) < 1e-60)
    X = GT.solve(GA); lam = max(abs(complex(e)) for e in X.eig(tol=1e-20, multiple=True)) if s > 1 else abs(complex(X[0, 0]))
    val = f((n2(v) + n2(w)) / n2(v))
    check("(12.1)", val <= lam * (1 + 1e-8)); models += 1
print("B2: (12.1): %d models" % models)

# Lemma 11.5: saturation (11.5) of Gamma for k >= A_eps log(1/rho), and the bound for the product in (11.3)
ctx.prec = 1200
models = 0; worst = 0.0
for eta in (0.35, 0.5, 2 / 3):
    r = R(Fr(eta).limit_denominator(100))
    for narc, nu0 in ((1, 0.3), (1, 0.6), (3, 0.45), (6, 0.5)):
        arcs = random_arcs(narc, 1 - nu0); nu = 1 - sum(y - x for x, y in arcs); eps = nu / (2 * r)
        def PF(t, x):                         # Poisson integral of chi_F at t e(x)
            val = 1.0
            for a, b in arcs:
                g = lambda y: math.floor(y - x + 0.5) + math.atan((1 + t) / (1 - t) * math.tan(math.pi * (y - x))) / math.pi
                val -= g(b) - g(a)
            return val
        t = 0.3
        while sum(PF(t, (q + 0.5) / 4000) >= 1 - eps for q in range(4000)) / 4000 < nu / 2 + 0.001:
            t = 1 - (1 - t) / 1.15
        Ae = 2 * eps / math.log(1 / t); Ye = math.log(4 / nu) / (2 * eps); A = (Ae + 1) / (1 - eta); Y0 = max(1.0, Ye)
        for Y in (Y0, 2 * Y0):
            k = [math.ceil(A * Y)]
            for _ in range(random.randint(0, 5)):
                nxt = math.ceil(k[-1] / eta) + random.choice([0, 0, 1, 5])
                if nxt > 1600:
                    break
                k.append(nxt)
            if k[0] > 1600:
                continue
            d = coeffs(arcs, Y, k[-1]); G2 = []; acc = arb(0)
            for u in d:
                acc += abs(u) ** 2; G2.append(acc)
            lgG = lambda q: 0.5 * math.log(f(G2[q])); low = math.log(0.5 * math.sqrt(nu)) + (1 - nu - eps) * Y
            check("(11.5)", all(lgG(q) >= low - 1e-9 for q in range(math.ceil(Ae * Y), k[-1] + 1)))
            P = [k[0] - 1] + [k[q] - k[q - 1] - 1 for q in range(1, len(k))]; m = min(r, len(k))
            check("p_i >= A_eps log(1/rho)", all(p >= Ae * Y - 1e-9 for p in P))
            lp = sum(lgG(x) - lgG(p) for x, p in zip(k, P))
            check("product in Lemma 11.5", lp <= m * (math.log(2 / math.sqrt(nu)) + eps * Y) + 1e-9)
            worst = max(worst, lp / Y); models += 1
print("B3: Lemma 11.5: %d models; largest log(product)/log(1/rho) = %.3f" % (models, worst))
# Proposition 11.6, (11.6) and Step 2: random sequences tau_n satisfying the two bounds of Step 1; the index argument gives exponential decay
for _ in range(2000):
    nu = random.uniform(0.05, 0.95); eta = random.uniform(0.3, 0.9); Y = [random.uniform(0, 2)]
    while len(Y) < 40:
        Y.append(Y[-1] + random.choice([0.0, random.uniform(0, (Y[-1] + 1) / nu - Y[-1])]))           # (11.6)
    q = [random.randint(1, 4)]
    while len(q) < 40:
        q.append(math.ceil(q[-1] / eta) + random.choice([0, 0, 1]))
    Ap = random.uniform(0.5, 30)
    for i in range(1, 30):
        n = next((n for n in range(i - 1, 40) if Ap * Y[n] > q[i - 1]), None)
        if n is None or n == i - 1:
            continue
        check("Step 2 of Prop. 11.6", Ap * Y[n - 1] <= q[i - 1] and Y[n - 1] > nu * q[i - 1] / Ap - 1 - 1e-9)
print("B4: (11.6) and the choice of the index in Step 2 of Proposition 11.6: 2000 random sequences")
print("FAILED: %s" % sorted(set(bad)) if bad else "all checks passed")
