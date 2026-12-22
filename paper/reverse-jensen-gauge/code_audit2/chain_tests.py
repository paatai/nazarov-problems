#!/usr/bin/env python3
"""Tests of the inequalities of reverse-jensen-gauge on finite Markov chains.

Linear algebra is exact (Fraction).  The operator norm is certified by an exact
LDL^T factorisation of rho^2 M - U^T M U.  Only powers, logarithms and
exponentials are evaluated in floating point, with 60 digits (mpmath); an
inequality counts as violated if it fails by more than 1e-45 (relative).

Usage: chain_tests.py [seed] [trials]
"""
import sys, random
from fractions import Fraction as Fr
import numpy as np
from mpmath import mp, mpf, log, exp, inf

mp.dps = 60
TOL = mpf(10) ** (-45)


def q2m(a):
    return mpf(a.numerator) / mpf(a.denominator)


def solve(A, B):
    """exact solution of A X = B (lists of Fractions), B matrix"""
    n, m = len(A), len(B[0])
    M = [list(A[i]) + list(B[i]) for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        iv = Fr(1) / M[c][c]
        M[c] = [v * iv for v in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [a - f * b for a, b in zip(M[r], M[c])]
    return [row[n:] for row in M]


def eye(n):
    return [[Fr(int(i == j)) for j in range(n)] for i in range(n)]


def psd(A):
    """exact test: symmetric A is positive definite"""
    n = len(A)
    A = [list(r) for r in A]
    for k in range(n):
        if A[k][k] <= 0:
            return False
        for i in range(k + 1, n):
            f = A[i][k] / A[k][k]
            for j in range(k, n):
                A[i][j] -= f * A[k][j]
    return True


def certified_norm(U, mu):
    """rational rho with ||Ug||_{L2(mu)} <= rho ||g||, exact certificate"""
    n = len(mu)
    s = np.sqrt([float(m) for m in mu])
    S = np.array([[s[i] * float(U[i][j]) / s[j] for j in range(n)] for i in range(n)])
    r = np.linalg.norm(S, 2)
    rho = Fr(r * (1 + 1e-7)).limit_denominator(10 ** 12)
    UMU = [[sum(U[k][i] * mu[k] * U[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    R = [[(rho * rho * mu[i] if i == j else Fr(0)) - UMU[i][j] for j in range(n)] for i in range(n)]
    assert psd(R), "norm certificate failed"
    return rho


def rnd(rg, lo, hi):
    return Fr(2) ** rg.randint(lo, hi) * Fr(rg.randint(8, 16), 8)


STAT = {}


def rec(name, slack):
    """slack = (right - left)/right >= 0 expected"""
    a = STAT.setdefault(name, [0, mpf(inf), 0])
    a[0] += 1
    a[1] = min(a[1], slack)
    if slack < -TOL:
        a[2] += 1


def leq(name, l, r):
    if r == inf:
        rec(name, mpf(1))
    else:
        rec(name, (r - l) / (abs(r) if r != 0 else 1))


def scale_lemma(U, x, E0, xi, lam, dl, psi, pi, u, tag, k=None, q=None):
    """Proposition 3.2 with given data; u = exact minimal solution of u = 1 + U u.
    E0: list of states; pi, psi, xi dictionaries on E0 (mpf)."""
    n = len(U)
    Um = [[q2m(v) for v in row] for row in U]
    # hypotheses
    for w in list(E0) + [x]:
        for z in range(n):
            if z not in E0:
                assert U[w][z] == 0
    for z in E0:
        leq(tag + ' H0', Um[x][z], pi[z])
    for w in E0:
        for z in E0:
            if xi[z] > xi[w] + dl:
                leq(tag + ' H1', Um[w][z], pi[z])
        lhs = 1 + exp(lam * dl) * sum(exp(-lam * (xi[z] - xi[w])) * psi[z] * Um[w][z] for z in E0)
        leq(tag + ' H2', lhs, psi[w])

    def Pi(s):
        return sum((psi[z] * pi[z] for z in E0 if xi[z] > s), mpf(0))

    Psi = {}
    for w in E0:
        # s -> lam*s+Pi(s) is increasing between jumps, so the infimum is attained at s=xi(w) or at a jump
        cand = [xi[w]] + [xi[z] for z in E0 if xi[z] > xi[w]]
        Psi[w] = psi[w] * min(exp(lam * (s - xi[w]) + Pi(s)) for s in cand)
    Phi = {}
    for w in range(n):
        if all(U[w][z] == 0 for z in range(n) if z not in E0):
            Phi[w] = 1 + sum(Um[w][z] * Psi[z] for z in E0)
        else:
            Phi[w] = mpf(inf)
    for w in E0:
        leq(tag + ' Phi<=Psi', Phi[w], Psi[w])
    tot = sum(psi[z] * pi[z] for z in E0)
    leq(tag + ' Phi(x)<=exp(Pi(-oo))', Phi[x], exp(tot))
    for w in range(n):
        leq(tag + ' gauge<=Phi', u[w], Phi[w])
    return Phi, Psi, tot


def metrize(d, K):
    n = len(d)
    beta = 2 * log(q2m(K)) / log(mpf(2))
    e = [[q2m(d[i][j]) ** (1 / beta) if d[i][j] != 0 else mpf(0) for j in range(n)] for i in range(n)]
    D = [list(r) for r in e]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if D[i][k] + D[k][j] < D[i][j]:
                    D[i][j] = D[i][k] + D[k][j]
    return D, beta


def quasi_K(d):
    n = len(d)
    K = Fr(2)
    for u in range(n):
        for v in range(n):
            for w in range(n):
                m = max(d[u][v], d[v][w])
                if d[u][w] > 0:
                    assert m > 0, "no finite K"
                    K = max(K, d[u][w] / m)
    return K


def gauge(U):
    n = len(U)
    A = [[(1 if i == j else 0) - U[i][j] for j in range(n)] for i in range(n)]
    return [r[0] for r in solve(A, [[Fr(1)] for _ in range(n)])]


def onesided(U, mu, d, K, rho, x, tag):
    """all steps of the proof of Theorem 3 (and of the second proof)"""
    n = len(U)
    for w in range(n):
        for z in range(n):
            if d[w][z] == 0:
                continue
            assert U[w][z] <= mu[z] / d[w][z], "upper bound for the kernel"
    u = [q2m(v) for v in gauge(U)]
    assert min(u) >= 1
    D, beta = metrize(d, K)
    Km = q2m(K)
    for a in range(n):
        for b in range(n):
            dm = q2m(d[a][b])
            leq(tag + ' D^b<=d', D[a][b] ** beta, dm)
            leq(tag + ' d<=K^2D^b', dm, Km ** 2 * D[a][b] ** beta)
    rm = q2m(rho)
    gam = 2 / (1 + rm)
    dl, lam = 2 * log(gam), mpf(1) / 2
    c = (1 - gam ** (-2 / beta)) ** (-beta)
    E0 = [z for z in range(n) if d[x][z] != 0]
    xi = {z: beta * log(D[x][z]) for z in E0}
    f = {z: exp(-xi[z] / 2) for z in E0}
    # phi = sum gamma^k U^k f: solve the linear system in mp
    from mpmath import matrix, lu_solve
    m = len(E0)
    A = matrix(m, m)
    b = matrix(m, 1)
    for i, w in enumerate(E0):
        b[i] = f[w]
        for j, z in enumerate(E0):
            A[i, j] = (1 if i == j else 0) - gam * q2m(U[w][z])
    sol = lu_solve(A, b)
    psi = {w: sol[i] / f[w] for i, w in enumerate(E0)}
    assert min(psi.values()) >= 1 - TOL
    pi = {z: c * f[z] ** 2 * q2m(mu[z]) for z in E0}
    Phi, Psi, tot = scale_lemma(U, x, E0, xi, lam, dl, psi, pi, u, tag)
    I = sum(q2m(mu[z] / d[x][z]) for z in E0)
    C0 = (1 + rm) / (1 - rm) * Km ** 2 * (1 - ((1 + rm) / 2) ** (1 / (beta / 2))) ** (-beta)
    leq(tag + ' int psi dpi<=C0*I', tot, C0 * I)
    leq(tag + ' Thm3', log(u[x]), C0 * I)
    second_proof(U, mu, d, K, rho, x, u, I, tag)
    return Phi, Psi, u


def second_proof(U, mu, d, K, rho, x, u, I, tag):
    """Section 7: Hoelder, blocks, recursion (exact gauges of A^F)"""
    n = len(U)
    gam = Fr(2) / (1 + rho)
    N = 2
    while gam * (1 - Fr(1, N)) < 1:
        N += 1
    if N > 12:
        return
    pos = [z for z in range(n) if d[x][z] != 0]
    # shell index k: K^{k-1} < d <= K^k
    sh = {}
    for z in pos:
        k = 0
        while d[x][z] > K ** k:
            k += 1
        while d[x][z] <= Fr(K) ** (k - 1):
            k -= 1
        sh[z] = k

    def th(F):
        W = [[gam * U[i][j] if j in F else Fr(0) for j in range(n)] for i in range(n)]
        g = gauge(W)
        assert min(g) >= 1
        return g
    logprod = mpf(0)
    Km, gm, rm = q2m(K), q2m(gam), q2m(rho)
    Cp = mpf(4) / 3 * gm * Km ** N / (1 - gm * rm)
    for i in range(N):
        F = [z for z in pos if (sh[z] - i) % N != 0]
        T = th(F)
        logprod += log(q2m(T[x])) / N
        leq(tag + ' 7:Theta_i<=exp(C\'u)', log(q2m(T[x])), Cp * I)
        # blocks W_j = {K^{Nj+i} < d <= K^{Nj+i+N-1}}
        bl = {}
        for z in F:
            j = (sh[z] - i - 1) // N
            assert N * j + i + 1 <= sh[z] <= N * j + i + N - 1
            bl.setdefault(j, []).append(z)
        prev, Tp = [], [Fr(1)] * n
        for j in sorted(bl):
            W = bl[j]
            sj = Fr(K) ** (N * (j + 1) + i - 1)
            for z in W:
                assert d[x][z] <= sj and d[x][z] > Fr(K) ** (1 - N) * sj
                for w in prev + [x]:
                    assert d[w][z] > 0 and 1 / d[w][z] <= K / d[x][z] <= Fr(K) ** N / sj
            Dj = prev + W
            Tj = th(Dj)
            # Lemma 7.1(c), exact identity at every state:
            # Theta_j = Theta_{j-1} + gamma * E int e^{gamma A^{D_{j-1}}} 1_W Theta_j dA
            rhs = [[gam * sum(U[a][z] * Tj[z] for z in W)] for a in range(n)]
            AA = [[(1 if a == b2 else 0) - (gam * U[a][b2] if b2 in prev else 0) for b2 in range(n)] for a in range(n)]
            add = solve(AA, rhs)
            assert all(Tj[a] == Tp[a] + add[a][0] for a in range(n)), 'Lemma 7.1(c)'
            S = max(sum(U[v][z] * Tj[z] for z in W) for v in prev + [x])
            assert Tj[x] <= Tp[x] * (1 + gam * S), 'Lemma 7.1(b)'
            muB = sum(mu[z] for z in range(n) if d[x][z] <= sj)
            leq(tag + ' 7:block', q2m(S), Km ** N / (1 - gm * rm) * q2m(muB / sj))
            leq(tag + ' 7:step', q2m(Tj[x]), q2m(Tp[x]) * (1 + gm * Km ** N / (1 - gm * rm) * q2m(muB / sj)))
            prev, Tp = Dj, Tj
    leq(tag + ' 7:Hoelder', log(u[x]), logprod)


def generator(rg, n, sym, spread):
    r = [[Fr(0)] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i < j or (not sym and i != j):
                if rg.random() < 0.75 or abs(i - j) == 1:
                    r[i][j] = rnd(rg, -spread, spread)
                    if sym:
                        r[j][i] = r[i][j]
    k = [rnd(rg, -spread, spread) if rg.random() < 0.5 else Fr(0) for _ in range(n)]
    if not any(k):
        k[rg.randrange(n)] = Fr(1)
    B = [[-r[i][j] if i != j else sum(r[i]) + k[i] for j in range(n)] for i in range(n)]
    return r, k, B


def main(seed=1, trials=60):
    rg = random.Random(seed)
    targets = [Fr(1, 10), Fr(1, 2), Fr(9, 10), Fr(99, 100), Fr(999, 1000)]
    for t in range(trials):
        n = rg.randint(3, 7)
        spread = rg.choice([1, 3, 6])
        # --- A: non-symmetric chain, one-sided bound with a random reference measure
        r, k, B = generator(rg, n, False, spread)
        G = solve(B, eye(n))
        assert min(min(row) for row in G) > 0
        q = [rnd(rg, -spread, spread) for _ in range(n)]
        mu = [rnd(rg, -spread, spread) for _ in range(n)] if rg.random() < .5 else list(q)
        U = [[G[i][j] * q[j] for j in range(n)] for i in range(n)]
        sc = rg.choice(targets) / certified_norm(U, mu)
        sc = sc.limit_denominator(10 ** 9) if sc > Fr(1, 10 ** 4) else sc
        q = [sc * v for v in q]
        U = [[sc * v for v in row] for row in U]
        rho = certified_norm(U, mu)
        if rho >= 1:
            continue
        th = (lambda: Fr(rg.randint(1, 8), 8)) if rg.random() < .5 else (lambda: Fr(1))
        d = [[mu[j] / U[i][j] * th() for j in range(n)] for i in range(n)]
        K = quasi_K(d)
        for x in range(n):
            Phi, Psi, u = onesided(U, mu, d, K, rho, x, 'A')
            # generator inequality for M: (L + q) Phi <= 0 with Phi(cemetery) = 1
            for w in range(n):
                if Phi[w] < inf and all(Phi[z] < inf for z in range(n)):
                    g = sum(q2m(r[w][z]) * (Phi[z] - Phi[w]) for z in range(n)) + q2m(k[w]) * (1 - Phi[w])
                    leq('A drift', g + q2m(q[w]) * Phi[w], mpf(0))
        # --- B: symmetric chain, Doob transform with G(.,y) and with a sum-free random m
        r, k, B = generator(rg, n, True, spread)
        G = solve(B, eye(n))
        q = [rnd(rg, -spread, spread) if rg.random() < .8 else Fr(0) for _ in range(n)]
        if not any(q):
            q[0] = Fr(1)
        m = [rnd(rg, -2, 2) for _ in range(n)]
        kap = Fr(1)
        rr = [[m[i] * m[j] / G[i][j] for j in range(n)] for i in range(n)]
        for a in range(n):
            for b in range(n):
                for c in range(n):
                    kap = max(kap, rr[a][c] / (rr[a][b] + rr[b][c]))
        S0 = [i for i in range(n) if q[i] > 0]
        T = [[G[i][j] * q[j] for j in S0] for i in S0]
        sc = rg.choice(targets) / certified_norm(T, [q[i] for i in S0])
        q = [sc * v for v in q]
        T = [[G[i][j] * q[j] for j in S0] for i in S0]
        rho = certified_norm(T, [q[i] for i in S0])
        if rho >= 1:
            continue
        for y in range(n):
            h = [G[i][y] for i in range(n)]
            d = [[h[i] * h[j] / G[i][j] for j in range(n)] for i in range(n)]
            mu = [h[i] ** 2 * q[i] for i in range(n)]
            K = 4 * kap * kap
            assert quasi_K(d) <= max(K, 2), "Ptolemy, Lemma 5.1"
            U = [[G[i][j] * h[j] * q[j] / h[i] for j in range(n)] for i in range(n)]
            assert all(U[i][j] == mu[j] / d[i][j] for i in range(n) for j in range(n))
            # (1.9): gauge of the transform = calG/G, calG = (B - q)^{-1}
            cG = solve([[B[i][j] - (q[i] if i == j else 0) for j in range(n)] for i in range(n)], eye(n))
            g = gauge(U)
            assert all(g[i] == cG[i][y] / G[i][y] for i in range(n)), "Kac formula"
            x = rg.randrange(n)
            onesided(U, mu, d, K, rho, x, 'B')
            # --- C: exit version from a random set V containing x, norm of T_V only
            V = [i for i in range(n) if i == x or rg.random() < .5]
            GV = solve([[B[i][j] for j in V] for i in V], eye(len(V)))
            big = Fr(rg.randint(1, 6))
            qV = [big * q[i] for i in V]
            S1 = [i for i in range(len(V)) if qV[i] > 0]
            if S1:
                TV = [[GV[i][j] * qV[j] for j in S1] for i in S1]
                rV = certified_norm(TV, [qV[i] for i in S1])
                if rV >= 1:
                    continue
                UV = [[GV[i][j] * h[V[j]] * qV[j] / h[V[i]] for j in range(len(V))] for i in range(len(V))]
                muV = [h[V[i]] ** 2 * qV[i] for i in range(len(V))]
                dV = [[d[i][j] for j in V] for i in V]
                if big * rho > Fr(1001, 1000):
                    rec('C cases with ||T||>1', mpf(1))
                onesided(UV, muV, dV, K, rV, V.index(x), 'C')
        # --- S: stress test of Proposition 3.2 with the smallest admissible pi and psi
        for _ in range(20):
            nn = rg.randint(2, 6)
            Us = [[rnd(rg, -8, 1) if rg.random() < .7 else Fr(0) for _ in range(nn)] for _ in range(nn)]
            x = rg.randrange(nn)
            xi = {i: mpf(rg.randint(-8, 8)) / 4 for i in range(nn)}
            lam, dl = mpf(rg.randint(0, 8)) / 4, mpf(rg.randint(0, 8)) / 4
            E0 = list(range(nn))
            W = np.array([[float(exp(lam * dl - lam * (xi[z] - xi[w]))) * float(Us[w][z]) for z in E0] for w in E0])
            sr = max(max(abs(np.linalg.eigvals(W))), max(abs(np.linalg.eigvals(np.array(Us, float)))), 1e-9)
            tgt = rg.choice([.2, .7, .95, .999])
            fac = Fr(tgt / sr).limit_denominator(10 ** 9)
            Us = [[fac * v for v in row] for row in Us]
            from mpmath import matrix, lu_solve
            A, b = matrix(nn, nn), matrix(nn, 1)
            for i in E0:
                b[i] = 1
                for j in E0:
                    A[i, j] = (1 if i == j else 0) - exp(lam * dl - lam * (xi[j] - xi[i])) * q2m(Us[i][j])
            sol = lu_solve(A, b)
            if min(sol) < 1 - TOL:
                continue
            psi = {i: sol[i] for i in E0}
            pi = {z: max([q2m(Us[x][z])] + [q2m(Us[w][z]) for w in E0 if xi[z] > xi[w] + dl]) for z in E0}
            g = gauge(Us)
            if min(g) < 1:
                continue
            scale_lemma(Us, x, E0, xi, lam, dl, psi, pi, [q2m(v) for v in g], 'S')
    print('%-28s %8s %6s  %s' % ('inequality', 'checks', 'viol.', 'smallest relative slack'))
    for kk in sorted(STAT):
        a = STAT[kk]
        print('%-28s %8d %6d  %s' % (kk, a[0], a[2], mp.nstr(a[1], 6)))
    print('seed', seed, 'trials', trials, 'total violations', sum(a[2] for a in STAT.values()))


if __name__ == '__main__':
    main(*(int(v) for v in sys.argv[1:]))
