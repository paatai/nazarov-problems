# Independent numerical checks for audit_hostile_A.md (evidence only; m = 2 unless stated).
# A: Lemma 3.1 and the weighted covariance bound in Lemma 3.2(b)   B: Lemma 6.2, exact rational arithmetic
# C: Proposition 6.5 as an operator inequality UU^T >= DD^T/8      D: Lemma 5.1 by linear programming
# E: explicit scenario "plant q^m components in one unit ball" for the Bargmann-Fock limit, m = 2, 3: upper bound for -log P
# F: decoupling of great 2-spheres of one pencil in S^3 (sketch S1): joint covariance against the direct sum of the one-sphere covariances
# usage: python3 check_audit.py A B C D E F
import itertools, math, sys
from fractions import Fraction as Fr
import numpy as np

rng = np.random.default_rng(20261221)


def part_A(trials=400000):
    # adversarial sampling: delta near pi/3, rho near sqrt(n)/10
    worst31, worst32 = -1e9, -1e9
    for _ in range(trials // 1000):
        n = float(rng.integers(100, 20000))
        d = np.where(rng.random(1000) < .5, np.minimum(np.abs(rng.normal(size=1000)) * 10 ** rng.uniform(-1, 2, 1000) / math.sqrt(n), math.pi / 2),
                     np.clip(math.pi / 3 + rng.normal(size=1000) * .02, 0, math.pi / 2))
        r1, r2 = [np.where(rng.random(1000) < .3, 1, rng.random(1000)) * math.sqrt(n) / 10 for _ in range(2)]
        q = np.cos(d) + (r1 + r2) * np.sin(d) / math.sqrt(n) + r1 * r2 / n
        worst31 = max(worst31, float(np.max(n * np.log(np.maximum(q, 1e-300)) - 3 * (r1 ** 2 + r2 ** 2) + n * d ** 2 / 8)))
    for _ in range(40000):
        m = int(rng.integers(2, 5)); n = int(rng.integers(100, 4000))
        x = rng.normal(size=m + 1); x /= np.linalg.norm(x)
        y = rng.normal(size=m + 1); y -= (y @ x) * x; y /= np.linalg.norm(y)
        delta = min(math.pi / 2, abs(rng.normal()) * 10 ** rng.uniform(-1, 1.5) / math.sqrt(n))
        xp = math.cos(delta) * x + math.sin(delta) * y
        vs = []
        for p in (x, xp):
            v = rng.normal(size=m + 1) + 1j * rng.normal(size=m + 1)
            if rng.random() < .5:
                v = (y if p is x else -math.sin(delta) * x + math.cos(delta) * y) * (1 if rng.random() < .5 else 1j) + .1 * v
            v = v - (v @ p) * p
            v *= min(10 ** rng.uniform(-1.5, 1), math.sqrt(n) / 20) / np.linalg.norm(v)
            vs.append(v)
        z, zp = x + vs[0] / math.sqrt(n), xp + vs[1] / math.sqrt(n)
        s = max(abs(z @ np.conj(zp)), abs(z @ zp))
        lhs = n * math.log(max(s, 1e-300)) - 4 * sum(np.linalg.norm(v) ** 2 for v in vs)
        worst32 = max(worst32, lhs + n * delta ** 2 / 8)
    print("A: max log(LHS/RHS): Lemma 3.1: %.4f; weighted covariance in 3.2(b): %.4f (both must be <= 0)" % (worst31, worst32))


# ---------- B: Kergin-Micchelli operator with doubled nodes, exact ----------
def padd(p, q, c=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + c * v
    return {k: v for k, v in r.items() if v}


def pmul(p, q):
    r = {}
    for (a, b), u in p.items():
        for (c, d), v in q.items():
            r[(a + c, b + d)] = r.get((a + c, b + d), 0) + u * v
    return {k: v for k, v in r.items() if v}


def deriv(p, l):
    return {((a - 1, b) if l == 0 else (a, b - 1)): v * (a if l == 0 else b) for (a, b), v in p.items() if (a if l == 0 else b)}


def simplex_int(F, nodes):
    # int over {sigma_1+..+sigma_{j+1}=1} of F(sum sigma_i a_i), total mass 1/j!:
    # Dirichlet moments: int prod sigma^e = prod e! / (|e| + j)!
    j = len(nodes) - 1
    tot = Fr(0)
    for (a, b), v in F.items():
        lin = {tuple([0] * (j + 1)): Fr(1)}
        for t in [0] * a + [1] * b:
            new = {}
            for e, u in lin.items():
                for i in range(j + 1):
                    if nodes[i][t]:
                        e2 = e[:i] + (e[i] + 1,) + e[i + 1:]
                        new[e2] = new.get(e2, 0) + u * nodes[i][t]
            lin = new
        for e, u in lin.items():
            tot += v * u * Fr(math.prod(math.factorial(x) for x in e), math.factorial(a + b + j))
    return tot


def kergin(g, xs):
    ys = [x for x in xs for _ in range(2)]
    res = {}
    for j in range(len(ys)):
        for ls in itertools.product((0, 1), repeat=j):
            h = g
            for l in ls:
                h = deriv(h, l)
            if not h:
                continue
            c = simplex_int(h, ys[:j + 1])
            pr = {(0, 0): Fr(1)}
            for i, l in enumerate(ls):
                pr = pmul(pr, {((1, 0) if l == 0 else (0, 1)): Fr(1), (0, 0): -ys[i][l]})
            res = padd(res, pr, c)
    return res


def ev(p, x):
    return sum(v * x[0] ** a * x[1] ** b for (a, b), v in p.items())


def part_B():
    ok, worst = True, 0.0
    for trial in range(14):
        k = 2 if trial % 2 else 3
        deg = 8 if k == 2 else 7
        eps = Fr(1, 10 ** int(rng.integers(0, 7)))
        base = [Fr(int(rng.integers(-50, 51)), 100) for _ in range(2)]
        xs = [[base[t] + eps * Fr(int(rng.integers(-50, 51)), 100) for t in range(2)] for _ in range(k)]
        if trial >= 10:
            xs[1] = list(xs[0])                       # repeated node (allowed in Lemma 6.2: "any positions")
        g = {(a, b): Fr(int(rng.integers(-9, 10))) for a in range(deg + 1) for b in range(deg + 1 - a)}
        g = {k_: v for k_, v in g.items() if v}
        L = kergin(g, xs)
        D = padd(L, g, -1)
        ok &= max(a + b for a, b in L) <= 2 * k - 1
        for x in xs:
            ok &= ev(D, x) == 0 and ev(deriv(D, 0), x) == 0 and ev(deriv(D, 1), x) == 0
        r = 1.0
        rho = float(rng.uniform(0, 2))
        fl = {k_: float(v) for k_, v in L.items()}
        gf = {k_: float(v) for k_, v in g.items()}
        R = r + 2 * math.e * (rho + r)
        w = rng.normal(size=(4000, 2)) + 1j * rng.normal(size=(4000, 2))
        w /= np.linalg.norm(w, axis=1)[:, None]
        f_ = lambda p, W: abs(sum(v * W[:, 0] ** a * W[:, 1] ** b for (a, b), v in p.items())).max()
        worst = max(worst, f_(fl, rho * w) / (2 * f_(gf, R * w)))
    print("B: Lemma 6.2 exact: degree <= 2k-1 and value+gradient interpolation at all nodes (also repeated ones):", ok,
          "; max sup|Lg|/(2 sup|g|) on samples: %.2e (must be <= 1)" % worst)


# ---------- C: UU^T >= DD^T / 8 ----------
def part_C():
    import mpmath as mp
    mp.mp.dps = 90

    def frame(c):
        q, _ = np.linalg.qr(np.column_stack([c, rng.normal(size=(3, 2))]))
        return q[:, 1:]

    def orth(c, O):   # re-orthonormalise in high precision
        v = [mp.matrix([mp.mpf(float(t)) for t in c])] + [mp.matrix([mp.mpf(float(t)) for t in O[:, l]]) for l in range(2)]
        out = []
        for a in v:
            for b in out:
                a = a - b * (b.T * a)[0]
            out.append(a / mp.sqrt((a.T * a)[0]))
        return out

    def exact_cov(n, fr, pts):
        sq = mp.sqrt(n); items = []
        for f, P in zip(fr, pts):
            for x in P:
                items.append((f[0] + (f[1] * x[0] + f[2] * x[1]) / sq, f[1], f[2]))
        N = 3 * len(items); A = mp.matrix(N, N)
        dot = lambda u, v: (u.T * v)[0]
        for p, a in enumerate(items):
            for q, b in enumerate(items):
                s = dot(a[0], b[0])
                sx = [dot(a[l], b[0]) / sq for l in (1, 2)]; sy = [dot(a[0], b[l]) / sq for l in (1, 2)]
                A[3 * p, 3 * q] = s ** n
                for l in range(2):
                    A[3 * p + 1 + l, 3 * q] = n * s ** (n - 1) * sx[l]; A[3 * p, 3 * q + 1 + l] = n * s ** (n - 1) * sy[l]
                    for k in range(2):
                        A[3 * p + 1 + l, 3 * q + 1 + k] = n * (n - 1) * s ** (n - 2) * sx[l] * sy[k] + s ** (n - 1) * dot(a[1 + l], b[1 + k])
        return A

    def DDt(n, P, d):   # one ball, only |beta| <= d, chart coordinates
        idx = [(i, j) for i in range(d + 1) for j in range(d + 1 - i)]
        M = mp.matrix(3 * len(P), len(idx))
        for q, (i, j) in enumerate(idx):
            co = mp.sqrt(mp.factorial(n) / (mp.factorial(n - i - j) * mp.factorial(i) * mp.factorial(j)) / mp.mpf(n) ** (i + j))
            for p, x in enumerate(P):
                M[3 * p, q] = co * x[0] ** i * x[1] ** j
                M[3 * p + 1, q] = co * i * x[0] ** (i - 1) * x[1] ** j if i else 0
                M[3 * p + 2, q] = co * j * x[0] ** i * x[1] ** (j - 1) if j else 0
        return M * M.T

    n = 2500
    for ks in ((4, 1), (9, 1, 1), (4, 4)):
        for L in (1.0, 1.5, 2.0):
            worst = 1e9
            for rep in range(6):
                e = 3 * (rep % 2)
                rs = [math.sqrt(k) for k in ks]
                c0 = np.array([1.0, 0, 0]); cs = [c0]
                for t, r in enumerate(rs[1:]):
                    a = L * (rs[0] + r) / math.sqrt(n); ax = np.array([0, math.cos(2.1 * t), math.sin(2.1 * t)])
                    cs.append(math.cos(a) * c0 + math.sin(a) * ax)
                fr = [orth(c, frame(c)) for c in cs]
                pts = []
                for k, r in zip(ks, rs):
                    b = rng.uniform(-.5, .5, 2) * r
                    pts.append([[mp.mpf(float(v)) for v in b + 10.0 ** (-e) * r * rng.uniform(-.3, .3, 2)] for _ in range(k)])
                A = exact_cov(n, fr, pts)
                N = A.rows; B = mp.matrix(N, N); o = 0
                for k, P in zip(ks, pts):
                    X = DDt(n, P, 2 * k - 1)
                    for i in range(3 * k):
                        for j in range(3 * k):
                            B[o + i, o + j] = X[i, j]
                    o += 3 * k
                Ci = mp.cholesky(B) ** -1
                worst = min(worst, min(mp.eigsy(Ci * A * Ci.T, eigvals_only=True)))
            print("C: k=%s, separation %.1f(r_i+r_i'), 6 random configurations (spread 1 or 1e-3): min eigenvalue of (DD^T)^{-1/2} UU^T (DD^T)^{-1/2} = %s (claim >= 0.125 for large L)"
                  % (ks, L, mp.nstr(worst, 5)), flush=True)


# ---------- D: Lemma 5.1 by LP ----------
def part_D():
    from scipy.optimize import linprog
    from scipy.sparse import lil_matrix
    m, C1, c1 = 2, 1.0, 1.0
    # minimise avg G subject to the averaged consequence of (H): for all x in Y' and dyadic rho,
    # sum_{B(x,rho)} G >= (q/2) c1 q^{1/m} lambda if q >= 2, lambda >= 1
    out = {}
    for K in (300, 900):
        for kind in ("uniform", "one cluster", "power clusters", "hierarchical", "many pairs"):
            worst = 0
            for rep in range(3):
                P = rng.uniform(-.7, .7, (K, 2))
                if kind == "one cluster":
                    f = rng.uniform(.05, .9); a = int(f * K); P[:a] = P[0] + 10.0 ** (-rng.uniform(1, 12)) * rng.uniform(-1, 1, (a, 2))
                elif kind == "power clusters":     # nested clusters: fraction ~ t^{-m/(m+1)} inside scale 2^{-t}: the extremal profile of (5.4)
                    t = np.floor((np.arange(1, K + 1) / K) ** (-(m + 1) / m) * rng.uniform(1, 6))
                    P = P[0] * .3 + (2.0 ** (-np.minimum(t, 45)))[:, None] * rng.uniform(-.7, .7, (K, 2))
                elif kind == "hierarchical":
                    lab = np.zeros(K); P = np.zeros((K, 2)); s = .6
                    for lev in range(6):
                        g = rng.integers(0, 3, K); lab = lab * 3 + g
                        _, inv = np.unique(lab, return_inverse=True)
                        P += s * rng.uniform(-1, 1, (inv.max() + 1, 2))[inv]; s *= 10.0 ** (-rng.uniform(.3, 1.8))
                    P += s * rng.uniform(-1, 1, (K, 2)); P *= .7 / np.abs(P).max()
                elif kind == "many pairs":
                    P[1::2] = P[0:K - 1:2] + 1e-9 * rng.uniform(-1, 1, (len(P[1::2]), 2))
                D = np.sqrt(((P[:, None] - P[None]) ** 2).sum(-1)); np.fill_diagonal(D, 0)
                off = ~np.eye(K, dtype=bool)
                ell = np.log(2 / np.maximum(D[off], 1e-15)).mean()
                rows, rhs = [], []
                for t in range(0, 46):
                    rho = 2.0 ** (1 - t); W = D <= rho; q = W.sum(1)
                    lam = np.log(q ** (1 / m) / (C1 * rho ** 2))
                    for x in np.nonzero((q >= 2) & (lam >= 1))[0]:
                        rows.append(W[x]); rhs.append(.5 * c1 * q[x] ** (1 + 1 / m) * lam[x])
                A = np.array(rows, float); b = np.array(rhs)
                key = np.unique(np.column_stack([A.dot(rng.random(K)), b]).round(9), axis=0, return_index=True)[1]
                A, b = A[key], b[key]
                sol = linprog(np.ones(K) / K, A_ub=-A, b_ub=-b, bounds=(0, None), method="highs")
                lam0 = math.log(K) / (2 * m)
                worst = max(worst, K ** (1 / m) * max(ell, lam0) / sol.fun)
            print("D: K=%4d, r=1, %-15s: max of K^{1/m} max(lambda_0, avg ell)/min avg G over 3 samples = %.3f" % (K, kind, worst), flush=True)


# ---------- E: cost of a planted pattern ----------
def part_E():
    from math import lgamma, log, sqrt
    from numpy.polynomial import chebyshev as Ch
    # P(w) = sum xi_b w^b / sqrt(b!), pattern S(u) = sum_l T_q(sqrt(m) u_l)^2 - 1/2 (q^m components in the unit ball if |P/A - S| <= 1/4).
    # Sufficient: |xi_b - A sqrt(b!) S_b| <= eps_b with sum_b eps_b sup|w^b| / (A sqrt(b!)) <= 1/4; independent coordinates; minimise over A.
    def logphi_int(a, e):      # -log P(|xi - a| <= e), xi ~ N(0,1), lower bound for P by the density at the farthest point
        return -min(0.0, log(2 * e) - 0.5 * log(2 * math.pi) - 0.5 * (abs(a) + e) ** 2) if e < 1 or a else (0.0 if e > 8 else -log(math.erf(e / sqrt(2))))
    for m in (2, 3):
        for q in range(1, 13 if m == 2 else 9):
            t = Ch.cheb2poly([0] * q + [1]); one = np.polymul(t[::-1], t[::-1])[::-1] * np.array([sqrt(m) ** j for j in range(2 * q + 1)])
            idx = [b for b in itertools.product(range(0, 90 if m == 2 else 40), repeat=m) if sum(b) < (90 if m == 2 else 40)]
            deg = np.array([sum(b) for b in idx]); lf = np.array([sum(lgamma(x + 1) for x in b) for b in idx]) / 2
            lsup = np.array([sum(0.5 * x * log(x / sum(b)) for x in b if x) if sum(b) else 0.0 for b in idx])
            coef = np.zeros(len(idx))
            for i, b in enumerate(idx):
                nz = [x for x in b if x]
                if len(nz) == 1: coef[i] = one[nz[0]] if nz[0] <= 2 * q else 0
                if not nz: coef[i] = m * one[0] - .5
            wt = 1.0 / (1 + np.abs(deg - 2 * q)) ** 2 / (1 + deg) ** (m - 1); wt /= wt.sum()
            best = 1e99
            for la in np.arange(-60, 6, .5):
                e = np.exp(np.minimum(la + lf - lsup + np.log(wt / 4), 5)); a = np.where(coef != 0, np.sign(coef) * np.exp(np.minimum(la + lf + np.log(np.abs(coef) + 1e-300), 50)), 0)
                if np.abs(a).max() > 60: continue
                best = min(best, sum(logphi_int(float(x), float(y)) for x, y in zip(a, e)))
            K = q ** m
            print("E: m=%d q=%2d components K=%4d: -log P <= %9.1f ; per component %7.2f ; divided by q^{m+1}log(q+1): %6.2f" % (m, q, K, best, best / K, best / (q ** (m + 1) * log(q + 1))), flush=True)


# ---------- F: spheres of a pencil ----------
def part_F():
    import mpmath as mp
    mp.mp.dps = 90
    for n in (400, 2500):
        for D in (1.0, 2.0, 3.0):
            for e in (0, 3):
                sq = mp.sqrt(n); items = []; blocks = []
                k = 6; r = math.sqrt(k); base = rng.uniform(-.5, .5, 2) * r
                for z in range(3):          # Sigma_z = S^3 meets span(e_z, e_2, e_3), e_z proportional to (1, z D/sqrt n, 0, 0); clusters above each other
                    t = mp.mpf(z) * D / sq; nr = mp.sqrt(1 + t * t); ez = [1 / nr, t / nr, mp.mpf(0), mp.mpf(0)]
                    a = len(items)
                    for _ in range(k):
                        x = [mp.mpf(float(v)) for v in base + 10.0 ** (-e) * r * rng.uniform(-.3, .3, 2)]
                        items.append((z, [ez[0], ez[1], x[0] / sq, x[1] / sq]))
                    blocks.append((a, len(items)))
                N = 3 * len(items); A = mp.matrix(N, N)
                for p, (_, u) in enumerate(items):
                    for q, (_, v) in enumerate(items):
                        s0 = sum(a * b for a, b in zip(u, v)); sx = [v[2] / sq, v[3] / sq]; sy = [u[2] / sq, u[3] / sq]
                        A[3 * p, 3 * q] = s0 ** n
                        for l in range(2):
                            A[3 * p + 1 + l, 3 * q] = n * s0 ** (n - 1) * sx[l]; A[3 * p, 3 * q + 1 + l] = n * s0 ** (n - 1) * sy[l]
                            for j in range(2):
                                A[3 * p + 1 + l, 3 * q + 1 + j] = n * (n - 1) * s0 ** (n - 2) * sx[l] * sy[j] + (s0 ** (n - 1) if l == j else 0)
                B = mp.matrix(N, N)
                for a, b in blocks:
                    for i in range(3 * a, 3 * b):
                        for j in range(3 * a, 3 * b):
                            B[i, j] = A[i, j]
                Ci = mp.cholesky(B) ** -1
                lam = mp.eigsy(Ci * A * Ci.T, eigvals_only=True)
                print("F: n=%4d, 3 great 2-spheres of S^3 at distance %.0f/sqrt(n), 6 points on each, all in one ball, cluster size 1e-%d: min eigenvalue relative to the direct sum = %s"
                      % (n, D, e, mp.nstr(min(lam), 6)), flush=True)


if __name__ == "__main__":
    for a in sys.argv[1:] or "ABCDEF":
        {"A": part_A, "B": part_B, "C": part_C, "D": part_D, "E": part_E, "F": part_F}[a]()
