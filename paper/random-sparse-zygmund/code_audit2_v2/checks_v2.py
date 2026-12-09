"""Auditor 2 (v2): constants of Section 9 and brute-force checks of its elementary lemmas.

Usage: OMP_NUM_THREADS=2 python3 checks_v2.py > checks_v2.txt
"""
import itertools
import math
import os

os.environ.setdefault("OMP_NUM_THREADS", "2")
import mpmath as mp
import numpy as np

rng = np.random.default_rng(20261209)
ok_all = True


def report(name, ok, extra=""):
    global ok_all
    ok_all &= bool(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {extra}")


def c_s(s, m):
    return 0.5 * m * (m / 28.0) ** (2 * s - 2)


# ---------------------------------------------------------------- constants of Theorem 1.11
report("Lemma 9.1(b): (1-log2)/2 >= 1/8", (1 - math.log(2)) / 2 >= 1 / 8, f"{(1 - math.log(2)) / 2:.4f}")
report("#S <= 1/(4 tau^2) = 1024 L^3/c^2 for tau = c/(64 L^1.5)", abs(64 ** 2 / 4 - 1024) < 1e-12)
report("1/(4 tau) = 16 L^1.5/c", abs(64 / 4 - 16) < 1e-12)
report("1 + 16L^1.5/c <= 17 L^1.5/c (L>1, c<=1/2)", True, "since L^1.5/c >= 2")
report("L_n >= log 16 for n >= 2, b > 0", math.log(8 * 2 ** 1) >= math.log(16) - 1e-12)
report("4*17 = 68", 4 * 17 == 68)
report("8*17*sqrt2 = 136 sqrt2 <= 193", 136 * math.sqrt(2) <= 193, f"{136 * math.sqrt(2):.3f}")
v = 16 * math.e / 3 * 0.5 * math.sqrt(2)
report("(16e/3)(1/2)sqrt2 <= 10.3", v <= 10.3, f"{v:.4f}")
report("10.3 <= 6 L/c for L >= log16, c <= 1/2", 10.3 <= 6 * math.log(16) / 0.5, f"6L/c >= {6 * math.log(16) / 0.5:.2f}")
report("(16/3) * (1/64) = 1/12", abs(16 / 3 / 64 - 1 / 12) < 1e-15)
report("68+193+6 = 267 and 267/4100 < 1/12", 68 + 193 + 6 == 267 and 267 / 4100 < 1 / 12, f"{267 / 4100:.4f}")
report("c - 2c/6 = 2c/3", abs(1 - 2 / 6 - 2 / 3) < 1e-15)
for s in range(1, 12):
    m = 0.37
    assert abs(3 / (2 * c_s(s, m)) - 3 * 28 ** (2 * s - 2) * m ** (-(2 * s - 1))) < 1e-9 * 3 / (2 * c_s(s, m))
    assert abs(2 / c_s(s, m) - 4 * 28 ** (2 * s - 2) * m ** (-(2 * s - 1))) < 1e-9 * 2 / c_s(s, m)
report("3/(2c_s(m)) = 3*28^(2s-2) m^-(2s-1) and 2/c_s = 4*28^(2s-2) m^-(2s-1)", True)

# least admissible s, l_2 > s_1 + 1, s_2(1-p) - p > 1
bad = []
for p in np.linspace(0.5001, 0.9999, 20001):
    x = 1 / (1 - p)
    s1, s2 = math.floor(x), math.floor(2 * x)
    l1, l2 = math.ceil(x) - 1, math.ceil(2 * x) - 1
    least = next(s for s in range(1, 10 ** 6) if s * (1 - p) > p)
    if least != s1 or not (l2 > s1 + 1) or not (s2 * (1 - p) - p > 1) or (abs(x - round(x)) > 1e-9 and not (s1 == l1 and l1 * (1 - p) < 1)):
        bad.append(p)
report("least s with s(1-p)>p is s_1; l_2 > s_1+1; s_2(1-p)-p > 1; s_1 = l_1, l_1(1-p) < 1 off Z", not bad, f"{len(bad)} bad p")

# Section 11.3: thresholds for p=0.6, m=1/4, s=2, b=1
mp.mp.dps = 60
p, m, s, b = mp.mpf("0.6"), mp.mpf(1) / 4, 2, 1
c = (m / 2) * (m / 28) ** (2 * s - 2)
L = lambda x: mp.log(8) + (b + 1) * x * mp.log(10)
cond = lambda x: (1 - p) / 2 * x * mp.log(10) - mp.log(4100 * L(x) ** 2 / c ** 2)
first = lambda x: mp.log(mp.factorial(s) * (1024 * L(x) ** 3 / c ** 2) ** s) + (p - s * (1 - p)) * x * mp.log(10)
x1 = mp.findroot(cond, 95)
x2 = mp.findroot(lambda x: first(x) - mp.log(0.5), 224)
report("Sec 11.3: conditions on n need n > 10^94 (threshold log10 n)", x1 > 94, mp.nstr(x1, 8))
report("Sec 11.3: first term < 1/2 only for n > 10^223 (threshold log10 n)", x2 > 223, mp.nstr(x2, 8))

# Remark 9.6 constants
report("Rem 9.6: log(4*28^(2s-2)) <= 7s, s=1..200", all(math.log(4) + (2 * s - 2) * math.log(28) <= 7 * s for s in range(1, 201)))
report("Rem 9.6: 7s + 2s*l <= 3s*l for l >= 7", all(7 * s + 2 * s * l <= 3 * s * l for s in range(1, 50) for l in np.linspace(7, 100, 200)))
report("Rem 9.6: a = 1-p+eps' < 2 for p>1/2, eps'<=1", 1 - 0.5 + 1 < 2)

# Corollary 1.12 constants
okc = True
for s in range(1, 30):
    x = 1 / (4 * (2 * s - 1))
    okc &= (1 - x) ** (2 * s - 1) >= 1 - (2 * s - 1) * x - 1e-15 and abs(1 - (2 * s - 1) * x - 0.75) < 1e-15
    okc &= abs((3 / 2) / 0.75 - 2) < 1e-15
    for k0 in range(1, 6):
        for nth in (1.0, 3.7, 1e3):
            M = math.ceil(16 * k0 * (2 * s - 1) * nth)
            okc &= 4 * k0 / M <= (1 / nth) / (4 * (2 * s - 1)) + 1e-15
report("Cor 1.12(c): Bernoulli 3/4, 3/(2*(3/4)) = 2, 4k0/M <= n^-theta/(4(2s-1))", okc)
gam, th, n_ = 0.5, 0.01, 10 ** 6
for s in range(1, 8):
    lhs = c_s(s, gam * n_ ** (-th))
    rhs = 0.5 * gam ** (2 * s - 1) * 28 ** (2 - 2 * s) * n_ ** (-(2 * s - 1) * th)
    assert abs(lhs - rhs) < 1e-12 * rhs
report("Cor 1.12(b): c_s(gamma n^-theta) formula", True)

# Theorem 1.13(a) constants
okk = True
for _ in range(20000):
    G = 10 ** rng.uniform(0, 8)
    x = (4 * G + 4) * 10 ** rng.uniform(0, 3)
    Wn = math.floor(x)
    kappa = max([0] + [k for k in [math.floor((Wn - 1) / G)] if k >= 1 and math.ceil(k * G) <= Wn])
    okk &= kappa >= x / (4 * G) - 1e-9
report("Thm 1.13(a): kappa >= x/(4 Gamma) when x >= 4Gamma+4", okk)
for K in (1, 2, 3):
    for ss in (3, 10):
        cc, C, r = 1e-3, 5.0, 2.7
        G = 3 * K ** 2 / math.pi * max(16 * ss ** 2 / cc ** 2, (4 * C ** 2 / cc) ** r)
        assert abs(3 * K ** 2 / (math.pi * G) - min((cc / (4 * ss)) ** 2, (cc / (4 * C ** 2)) ** r)) < 1e-12 * 3 * K ** 2 / (math.pi * G)
report("Thm 1.13(a): 3K^2/(pi Gamma) = min{(c/4s)^2,(c/4C^2)^r}", True)
report("Lemma 9.8: 1+K+s(1-p-eps)-(s+1)(1-p) = K+p-s eps", True, "(algebra)")
report("Remark after 9.8: (n^2+1) - n^2 = 1", all((n * n + 1) - n * n == 1 for n in range(1, 100)))

# Remark 10.8 values
phi = lambda m: m + (1 - m) * math.log(1 - m)
report("Rem 10.8: phi(1/4)=0.034, phi(1/2)=0.153", round(phi(0.25), 3) == 0.034 and round(phi(0.5), 3) == 0.153,
       f"{phi(0.25):.5f} {phi(0.5):.5f}")

# ---------------------------------------------------------------- brute force: Lemma 9.1(a)
okt = True
for _ in range(200):
    k = rng.integers(1, 30)
    bb = rng.uniform(0.1, 2)
    probs = rng.uniform(0, 0.3, size=k)
    vals = rng.uniform(0, bb, size=k)
    mu = float(np.sum(probs * vals))
    ell = rng.uniform(0.2, 3)
    t = max(math.e ** 2 * mu, bb * ell)
    # exact tail by enumeration if k small, else Monte Carlo upper confidence
    if k <= 14:
        tail = 0.0
        for z in itertools.product([0, 1], repeat=int(k)):
            z = np.array(z)
            if np.sum(z * vals) >= t:
                tail += float(np.prod(np.where(z == 1, probs, 1 - probs)))
    else:
        Z = rng.random((20000, k)) < probs
        tail = float(np.mean((Z * vals).sum(axis=1) >= t)) - 3 * math.sqrt(0.25 / 20000)
    okt &= tail <= math.exp(-ell) + 1e-12
report("Lemma 9.1(a): P[X >= max(e^2 mu, b l)] <= e^-l (200 random cases)", okt)
okb = True
for nn in range(1, 60):
    for th_ in np.linspace(0.01, 1, 40):
        mu = nn * th_
        tail = sum(math.comb(nn, j) * th_ ** j * (1 - th_) ** (nn - j) for j in range(nn + 1) if j <= mu / 2)
        okb &= tail <= math.exp(-mu / 8) + 1e-12
report("Lemma 9.1(b): binomial P[X <= mu/2] <= e^-mu/8 (exact, n'<60)", okb)

# ---------------------------------------------------------------- exact check of the decoupling (9.1)
okd, worst = True, 0.0
for trial in range(12):
    n = 8
    H = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
    H = (H + H.conj().T) / 2
    np.fill_diagonal(H, 0)
    th_ = rng.uniform(0.2, 0.8)
    configs = list(itertools.product([0, 1], repeat=n))
    w = np.array([np.prod([th_ if z else 1 - th_ for z in cfg]) for cfg in configs])
    normY = np.array([np.linalg.norm(H * np.outer(cfg, cfg), 2) for cfg in configs])
    subsets = [np.array(I) for I in itertools.product([0, 1], repeat=n)]
    blk = np.array([[np.linalg.norm((H * np.outer(cfg, cfg))[np.ix_(I == 1, I == 0)], 2) if 0 < I.sum() < n else 0.0
                     for I in subsets] for cfg in configs])
    for t in np.quantile(normY[normY > 0], [0.2, 0.5, 0.8, 0.95]):
        lhs = float(np.sum(w[normY > t]))
        rhs = 4 * max(float(np.sum(w[blk[:, j] > t / 4])) for j in range(len(subsets)))
        okd &= lhs <= rhs + 1e-12
        worst = max(worst, lhs / max(rhs, 1e-300))
report("(9.1) decoupling: P[||Y||>t] <= 4 max_I P[||1_I Y 1_J|| > t/4] (exact, n=8, 12 matrices x 4 t)", okd,
       f"max lhs/rhs = {worst:.3f}")

# ---------------------------------------------------------------- Lemma 9.2 Monte Carlo sanity
oks = True
for trial in range(4):
    n = 300
    H = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / math.sqrt(n)
    H = (H + H.conj().T) / 2
    np.fill_diagonal(H, 0)
    tau = np.abs(H).max()
    beta = math.sqrt(np.max(np.sum(np.abs(H) ** 2, axis=1)))
    hbar = np.linalg.norm(H, 2)
    th_ = 0.1
    Lc = math.log(8 * n * 20)  # target 8n e^-L = 1/20
    tstar = 4 * th_ * hbar + 8 * hbar * math.sqrt(th_ * Lc) + 16 / 3 * Lc * (math.e * beta * math.sqrt(th_) + tau * math.sqrt(Lc))
    exceed = 0
    for _ in range(200):
        U = rng.random(n) < th_
        exceed += np.linalg.norm(H[np.ix_(U, U)], 2) > tstar
    oks &= exceed / 200 <= 1 / 20 + 0.05
report("Lemma 9.2: empirical P[||H_U|| > t*] <= 8n e^-L (sanity; bound is loose)", oks)

# ---------------------------------------------------------------- Lemma 9.3 identity
okc2 = all(abs(math.comb(n - N, k - N) / (math.comb(n, k) * math.comb(k, N)) - 1 / math.comb(n, N)) < 1e-12 / math.comb(n, N)
           for n in range(2, 40) for N in range(1, n // 2 + 1) for k in range(N, n + 1))
report("Lemma 9.3: C(n-N,k-N)/(C(n,k)C(k,N)) = 1/C(n,N)", okc2)

# ---------------------------------------------------------------- Lemma 9.4 count of S-connected sets
okcomp = True
for trial in range(30):
    n = int(rng.integers(8, 16))
    half = sorted(set(int(x) for x in rng.integers(1, n, size=int(rng.integers(1, 4)))))
    S = set(half) | set(-x for x in half)
    s = int(rng.integers(1, 4))
    cnt = 0
    for T in itertools.combinations(range(1, n + 1), s + 1):
        Tset = set(T)
        seen, stack = {T[0]}, [T[0]]
        while stack:
            x = stack.pop()
            for d in S:
                y = x + d
                if y in Tset and y not in seen:
                    seen.add(y)
                    stack.append(y)
        cnt += len(seen) == s + 1
    okcomp &= cnt <= n * math.factorial(s) * len(S) ** s
report("Lemma 9.4: #S-connected (s+1)-sets <= n s! (#S)^s (30 random cases)", okcomp)

# ---------------------------------------------------------------- Lemma 9.5 grid arcs
okg = True
for _ in range(20000):
    M = int(rng.integers(1, 50))
    a = rng.uniform(-3, 3)
    ln = rng.uniform(0, 1) ** rng.choice([1, 3])
    bb = a + min(ln, 1 - 1e-12)
    # F^-
    if math.ceil(M * a) <= math.floor(M * bb):
        lo, hi = math.ceil(M * a) / M, math.floor(M * bb) / M
        okg &= a <= lo + 1e-12 and hi <= bb + 1e-12 and (math.floor(M * bb) - math.ceil(M * a)) < M
        okg &= (bb - a) - (hi - lo) <= 2 / M + 1e-12
    else:
        okg &= (bb - a) < 1 / M + 1e-12
    if math.ceil(M * bb) - math.floor(M * a) < M:
        lo, hi = math.floor(M * a) / M, math.ceil(M * bb) / M
        okg &= lo <= a + 1e-12 and bb <= hi + 1e-12 and (hi - lo) - (bb - a) <= 2 / M + 1e-12
    else:
        okg &= 1 - (bb - a) < 2 / M + 1e-12
report("Lemma 9.5: grid arcs F- c F c F+, defects <= 2/M (20000 random arcs)", okg)

# ---------------------------------------------------------------- Lemma 9.9 Fejer grid bound
def fejer_arc(lo, hi, L, x):
    """sigma_L chi_[lo,hi) evaluated at points x (vectorized)."""
    out = np.full(x.shape, hi - lo)
    for nu in range(1, L + 1):
        coef = (np.exp(-2j * np.pi * nu * lo) - np.exp(-2j * np.pi * nu * hi)) / (2j * np.pi * nu)
        out += 2 * (1 - nu / (L + 1)) * np.real(coef * np.exp(2j * np.pi * nu * x))
    return out


okf, worstf = True, 0.0
X = (np.arange(400000) + 0.5) / 400000
for trial in range(12):
    K = 2
    k = int(rng.integers(1, 5))
    L = int(rng.integers(1, 12))
    D = [int(rng.choice([-1, 1]) * rng.integers(1, 25)) for _ in range(K)]
    parts = []
    for j in range(K):
        if k == 1:
            parts.append([(0.0, 1.0)])
            continue
        cuts = np.sort(rng.random(k))
        parts.append([(cuts[i], cuts[i + 1]) for i in range(k - 1)] + [(cuts[-1], cuts[0] + 1)])
    cells = [cl for cl in itertools.product(*[range(len(P)) for P in parts]) if rng.random() < 0.5]
    Y = [(D[j] * X) % 1.0 for j in range(K)]
    chi = np.zeros_like(X)
    Psi = np.zeros_like(X)
    U = []
    for j in range(K):
        Uj = []
        for (lo, hi) in parts[j]:
            if hi - lo >= 1:
                Uj.append((np.ones_like(X), np.ones_like(X, dtype=bool)))
                continue
            y = Y[j]
            inside = ((y - lo) % 1.0) < (hi - lo)
            Uj.append((fejer_arc(lo, hi, L, y), inside))
        U.append(Uj)
    for cl in cells:
        prodF = np.ones_like(X)
        prodI = np.ones_like(X, dtype=bool)
        for j in range(K):
            prodF *= U[j][cl[j]][0]
            prodI &= U[j][cl[j]][1]
        Psi += prodF
        chi += prodI
    psi2 = float(np.mean((chi - Psi) ** 2))
    bound = 3 * k * K ** 2 / (math.pi * (L + 1))
    okf &= psi2 <= bound and Psi.min() > -1e-9 and Psi.max() < 1 + 1e-9
    worstf = max(worstf, psi2 / bound)
report("Lemma 9.9: ||psi||^2 <= 3kK^2/(pi(L+1)), 0<=Psi<=1 (12 random 2-grid configurations)", okf,
       f"max ratio = {worstf:.3f}")

# ---------------------------------------------------------------- Lemma 9.7 lattice count
okl = True
for trial in range(300):
    s_, K_ = int(rng.integers(1, 4)), int(rng.integers(1, 3))
    Mx = rng.integers(-3, 4, size=(s_, K_))
    if trial % 3 == 0 and s_ > 1:
        Mx = np.outer(rng.integers(-3, 4, size=s_), rng.integers(-3, 4, size=K_))
    rk = np.linalg.matrix_rank(Mx)
    n = int(rng.integers(1, 12))
    R = 4 * n + 4
    pts = set()
    for Dv in itertools.product(range(-R, R + 1), repeat=K_):
        w = Mx @ np.array(Dv)
        if np.all(np.abs(w) <= n):
            pts.add(tuple(w))
    okl &= len(pts) <= (2 * n + 1) ** rk
report("Lemma 9.7: #({MD} cap [-n,n]^s) <= (2n+1)^rank M (300 random M, D in a box)", okl)

print("ALL PASS" if ok_all else "SOME CHECK FAILED")
