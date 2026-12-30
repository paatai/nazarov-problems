# Curated by Paata Ivanisvili
# N213, P2, blind reconstruction: numerical tests of S3, S4, S5 (attempts to refute).
#  S5: derivatives of M_f at 0 by high precision maximisation (60 digits) and central differences.
#  S4: convexity of M_f for f >= 0 on random reversible chains.
#  S3: the pointwise inequality used for the second claim; the asymptotic slope -d of M_f on small cubes.
import mpmath as mp, numpy as np, random, itertools
from scipy.optimize import linprog
mp.mp.dps = 60
rng = np.random.default_rng(11)


def expm_sym(N, pi, sigma):
    """e^{-sigma N} for N symmetric in L^2(pi), high precision"""
    n = len(pi)
    S = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            S[i, j] = mp.sqrt(pi[i]) * N[i, j] / mp.sqrt(pi[j])
    E, Q = mp.eigsy(S)
    D = mp.diag([mp.exp(-sigma * E[i]) for i in range(n)])
    P = Q * D * Q.T
    for i in range(n):
        for j in range(n):
            P[i, j] = P[i, j] / mp.sqrt(pi[i]) * mp.sqrt(pi[j])
    return P


def Mf(f, N, pi, al, sigma, it=700):
    n = len(pi)
    P = expm_sym(N, pi, sigma)
    p = 2 / (1 - al)
    nr = lambda w: mp.sqrt(sum(pi[i] * w[i] ** 2 for i in range(n)))
    u = mp.matrix([abs(f[i]) ** (p / 2) for i in range(n)])
    u = u / nr(u)
    old = None
    for k in range(it):
        w = P * u
        v = P * mp.matrix([f[i] * w[i] ** al for i in range(n)])
        val = nr(v)
        v = v / val
        y = P * v
        g = P * mp.matrix([f[i] * w[i] ** (al - 1) * y[i] for i in range(n)])
        # damped update keeps u positive and converges
        g = g / nr(g)
        u2 = (u + g) / 2
        u2 = u2 / nr(u2)
        if old is not None and abs(val - old) < mp.mpf(10) ** (-55):
            break
        old, u = val, u2
    return mp.log(val), k


def gen(J, pi):
    n = len(pi)
    N = mp.matrix(n, n)
    for x in range(n):
        for y in range(n):
            if x != y:
                N[x, y] = -J[x][y]
                N[x, x] += J[x][y]
    return N


def formulas(f, J, N, pi, al):
    n = len(pi); p = 2 / (1 - al)
    r = mp.matrix([abs(f[i]) ** (p / 2) for i in range(n)]); s = [mp.sign(f[i]) for i in range(n)]
    Nr = N * r; Nsr = N * mp.matrix([s[i] * r[i] for i in range(n)])
    e = [(al * Nr[i] + s[i] * Nsr[i]) / r[i] for i in range(n)]
    m1 = sum(pi[i] * r[i] ** 2 * e[i] for i in range(n)); m2 = sum(pi[i] * r[i] ** 2 * e[i] ** 2 for i in range(n))
    A = [Nr[i] / r[i] for i in range(n)]
    d3 = al * sum(pi[x] * J[x][y] * r[x] * r[y] * (1 + al * s[x] * s[y]) * (A[x] - A[y]) ** 2 for x in range(n) for y in range(n))
    return -m1, 2 / (1 - al) * (m2 - m1 ** 2), d3, max(e) - min(e)


def derivs(f, N, pi, al, h):
    v = {k: Mf(f, N, pi, al, k * h)[0] for k in (-3, -2, -1, 0, 1, 2, 3)}
    d1 = (v[3] - 9 * v[2] + 45 * v[1] - 45 * v[-1] + 9 * v[-2] - v[-3]) / (60 * h)
    d2 = (2 * v[3] - 27 * v[2] + 270 * v[1] - 490 * v[0] + 270 * v[-1] - 27 * v[-2] + 2 * v[-3]) / (180 * h ** 2)
    d3 = (-v[3] + 8 * v[2] - 13 * v[1] + 13 * v[-1] - 8 * v[-2] + v[-3]) / (8 * h ** 3)
    return v[0], d1, d2, d3


print("S5, general f: M'(0), M''(0): numerical / formula")
for t in range(4):
    n = 3 + t % 2; al = mp.mpf([0.5, 0.2, 0.8, 0.35][t])
    pi = [mp.mpf(float(x)) for x in rng.random(n) + 0.3]; Z = sum(pi); pi = [x / Z for x in pi]
    W = rng.random((n, n)); W = W + W.T
    J = [[mp.mpf(float(W[x, y])) / pi[x] if x != y else mp.mpf(0) for y in range(n)] for x in range(n)]
    N = gen(J, pi)
    f = mp.matrix([mp.mpf(float(a)) for a in rng.choice([-1, 1], n) * (0.5 + rng.random(n))])
    p = 2 / (1 - al); Z = sum(pi[i] * abs(f[i]) ** p for i in range(n)) ** (1 / p); f = f / Z
    a1, a2, a3, sp = formulas(f, J, N, pi, al)
    v0, d1, d2, d3 = derivs(f, N, pi, al, mp.mpf('1e-4'))
    print("  al=%s signs=%s  M' %s / %s   M'' %s / %s" % (mp.nstr(al, 3), [int(mp.sign(x)) for x in f], mp.nstr(d1, 12), mp.nstr(a1, 12), mp.nstr(d2, 12), mp.nstr(a2, 12)))

print("S5, constant E: M'', M''': numerical / formula")
cnt = 0
while cnt < 4:
    n = 4; al = [0.5, 0.25, 0.7, 0.6][cnt]
    s = rng.choice([-1, 1], n); r = 0.4 + rng.random(n)
    if cnt < 3 and abs(s.sum()) == n: continue
    pi = np.ones(n) / n; r = r / np.sqrt((pi * r * r).sum())
    # find J>=0 symmetric with sum_y J_xy [al(r_x-r_y)+(r_x-s_x s_y r_y)] = lam r_x
    prs = list(itertools.combinations(range(n), 2)); lam = 1.0
    Aeq = np.zeros((n, len(prs)))
    for k, (x, y) in enumerate(prs):
        Aeq[x, k] = al * (r[x] - r[y]) + r[x] - s[x] * s[y] * r[y]; Aeq[y, k] = al * (r[y] - r[x]) + r[y] - s[x] * s[y] * r[x]
    res = linprog(rng.random(len(prs)), A_eq=Aeq, b_eq=lam * r, bounds=[(0, None)] * len(prs), method="highs")
    if res.status != 0: continue
    # repair to high precision: solve the 4 equations for the largest 4 weights
    J0 = [mp.mpf(float(z)) for z in res.x]; idx = np.argsort(-res.x)[:n]
    alm = mp.mpf(al); R = [mp.mpf(float(z)) for z in r]; Z = mp.sqrt(sum(z * z for z in R) / n); R = [z / Z for z in R]
    B = mp.matrix(n, len(prs))
    for k, (x, y) in enumerate(prs):
        B[x, k] = alm * (R[x] - R[y]) + R[x] - int(s[x] * s[y]) * R[y]; B[y, k] = alm * (R[y] - R[x]) + R[y] - int(s[x] * s[y]) * R[x]
    M4 = mp.matrix(n, n); rhs = mp.matrix(n, 1)
    for i in range(n):
        rhs[i] = R[i] - sum(B[i, k] * J0[k] for k in range(len(prs)) if k not in idx)
        for j, k in enumerate(idx): M4[i, j] = B[i, int(k)]
    try: sol = mp.lu_solve(M4, rhs)
    except ZeroDivisionError: continue
    for j, k in enumerate(idx): J0[int(k)] = sol[j]
    if min(J0) < 0: continue
    J = [[mp.mpf(0)] * n for _ in range(n)]
    for k, (x, y) in enumerate(prs): J[x][y] = J[y][x] = J0[k]
    pim = [mp.mpf(1) / n] * n; N = gen(J, pim); p = 2 / (1 - alm)
    f = mp.matrix([int(s[i]) * R[i] ** (2 / p) for i in range(n)])
    a1, a2, a3, sp = formulas(f, J, N, pim, alm)
    v0, d1, d2, d3 = derivs(f, N, pim, alm, mp.mpf('1e-4'))
    print("  al=%s signs=%s spread of E %s  M' %s / %s  M'' %s / %s  M''' %s / %s" % (mp.nstr(alm, 3), list(map(int, s)), mp.nstr(sp, 2), mp.nstr(d1, 10), mp.nstr(a1, 10), mp.nstr(d2, 3), mp.nstr(a2, 3), mp.nstr(d3, 12), mp.nstr(a3, 12)), flush=True)
    cnt += 1
