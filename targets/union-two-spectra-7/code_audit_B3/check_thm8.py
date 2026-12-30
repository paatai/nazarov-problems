# Curated by Paata Ivanisvili
# Proposition 12: all identities and inequalities of Steps 1-6 on explicit small families (A, B in Z_R, not B_3), and the simpler kernel
# kappa2 = (rho_a rho_a')^{1/2} r^2 of the audit.
import numpy as np, random, math, itertools
from collections import Counter, defaultdict
random.seed(2); rng = np.random.default_rng(2)
def Rm(S):
    c = Counter(a - b for a in S for b in S if a != b); return max(c.values(), default=1)
def P(t, r, n=400):                                              # P_t(r) = sum r^{2n} c_n^2, c_n = e^{-t}(L_n(t)-L_{n-1}(t))
    L0, L1 = 1.0, 1 - t; s = math.exp(-2 * t); x = 1.0
    c = [math.exp(-t)] + [math.exp(-t) * (L1 - L0)]; a, b = L0, L1
    for j in range(1, n): a, b = b, ((2 * j + 1 - t) * b - j * a) / (j + 1); c.append(math.exp(-t) * (b - a))
    c = np.array(c) ** 2; return lambda r: np.polynomial.polynomial.polyval(np.minimum(r, 1 - 1e-9) ** 2, c)
worst = defaultdict(float); cnt = 0
for trial in range(160):
    n = random.randint(5, 9); A = sorted(random.sample(range(0, random.choice([20, 30, 60])), n)); r0 = random.randint(1, 9)
    B = set()
    if trial % 2: B |= {a + r0 for a in A}
    B |= {random.choice([-1, 1]) * random.randint(0, 40) for _ in range(random.randint(3, 6))}
    if trial % 3 == 0: B |= {random.randint(20, 50) - a for a in A}
    B = sorted(B - set(A))[:12]; L = A + B; R = max(Rm(A), Rm(B)); N = random.randint(1, max(1, len(L) // 2))
    if trial % 2:
        rows = []
        for a in A:
            if a + r0 in B and len(rows) < N:
                v = np.zeros(len(L), complex); v[L.index(a)] = 1; v[L.index(a + r0)] = -1; rows.append(v / 2 ** .5)
        G = np.array(rows) if rows else None
        if G is None: continue
        N = len(G); W = np.linalg.qr(rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N)))[0]; G = W @ G
    else:
        G = np.linalg.qr((rng.normal(size=(N, len(L))) + 1j * rng.normal(size=(N, len(L)))).T.conj())[0].T.conj()
    V = {x: G[:, i] for i, x in enumerate(L)}; rho = lambda x, y: np.vdot(V[y], V[x]) / N; ra = {x: np.vdot(V[x], V[x]).real / N for x in L}
    As, Bs = set(A), set(B); s = Counter(); w = defaultdict(complex)
    for a in A:
        for b in B: s[a - b] += ra[a]; w[a - b] += rho(a, b)
    for tau in (1.01, 0.3, 0.1):
        ks = [k for k in s if s[k] < tau]; kset = set(ks); eps = sum(abs(w[k]) ** 2 for k in ks); nB = len(B)
        M = np.zeros((nB * N, nB * N), complex)
        for i, b in enumerate(B):
            for j, c in enumerate(B):
                if i != j:
                    for k in ks:
                        if b + k in As and c + k in As: M[i*N:(i+1)*N, j*N:(j+1)*N] += np.outer(V[b + k], V[c + k].conj()) / N
        ev = np.linalg.eigvalsh(M); tr = (ev ** 3).sum()
        assert ev[0] >= -1 / N - 1e-9 and (ev ** 2).sum() <= R * R + 1e-9
        if eps > 1 / N: assert ev[-1] >= eps - 1 / N - 1e-9 and tr >= (eps - 1 / N) ** 3 - R * R / N - 1e-9; worst["cases eps>1/N"] += 1
        pairs = defaultdict(list)
        for b in B:
            for c in B:
                if b != c: pairs[b, c] = [k for k in ks if b + k in As and c + k in As]
        T = [(b1, b2, b3, k1, k2, k3) for b1, b2, b3 in itertools.permutations(B, 3) for k1 in pairs[b1, b2] for k2 in pairs[b2, b3] for k3 in pairs[b3, b1]]
        S0 = Sp = Sall = 0; tot = 0; ts = (1.0, 3.0); Pt = {t: P(t, 0) for t in ts}; sk = {t: 0. for t in ts}; s2 = 0.; term1 = 0.
        q = lambda x, y: (ra[x] * ra[y]) ** .5
        rr = lambda x, y: min(1., abs(rho(x, y)) / q(x, y)) if q(x, y) > 1e-14 else 0.
        for b1, b2, b3, k1, k2, k3 in T:
            a12, a21, a23, a32, a31, a13 = b1+k1, b2+k1, b2+k2, b3+k2, b3+k3, b1+k3
            Pi = q(a12, a13) * q(a23, a21) * q(a31, a32); Sall += Pi; tot += rho(a12, a13) * rho(a23, a21) * rho(a31, a32)
            if a12 == a13 or a23 == a21 or a31 == a32: S0 += Pi
            else:
                r = (rr(a12, a13), rr(a23, a21), rr(a31, a32)); term1 += Pi * r[0] * r[1] * r[2]; s2 += Pi * (r[0] * r[1] * r[2]) ** 2
                for t in ts: sk[t] += Pi * math.exp(3 * t) * np.prod(Pt[t](np.array(r)))
        assert abs(tot - tr) < 1e-8, (tot, tr)
        assert Sall <= R ** 3 + 1e-9 and S0 <= 3 * R * R * min(tau, 1.0) + 1e-9
        def cube(kap):
            F = Counter()
            for a in A:
                for c in A:
                    if a != c: F[a - c] += kap(a, c)
            return sum(F[x] * F[y] * F.get(-x - y, 0) for x in F for y in F if x + y != 0)
        for t in ts:
            I3 = cube(lambda a, c: q(a, c) * math.exp(t) * float(Pt[t](np.array(rr(a, c))))); assert sk[t] <= R * I3 + 1e-9; worst["(4.5) t=%g" % t] = max(worst["(4.5) t=%g" % t], sk[t] / (R * I3 + 1e-15))
        I2 = cube(lambda a, c: q(a, c) * rr(a, c) ** 2); assert s2 <= R * I2 + 1e-9; assert term1 <= R * R * I2 ** .5 + 1e-9
        worst["own bound"] = max(worst["own bound"], term1 / (R * R * I2 ** .5 + 1e-15)); worst["Step 3"] = max(worst["Step 3"], S0 / (3 * R * R * min(tau, 1.))); cnt += 1; worst["max R"] = max(worst["max R"], R)
print("families x tau:", cnt, {k: round(v, 3) for k, v in worst.items()})
