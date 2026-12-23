# Curated by Paata Ivanisvili
# evidence only: size of the cross terms between two frequency sets with a gap g, in L^2(-1,2)
import mpmath as mp, random
mp.mp.dps = 80
random.seed(3)


def G(l1, l2, a=-1, b=2):
    M = mp.matrix(len(l1), len(l2))
    for i in range(len(l1)):
        for j in range(len(l2)):
            s = 1j * (l1[i] - l2[j])
            M[i, j] = (mp.exp(s * b) - mp.exp(s * a)) / s if s != 0 else mp.mpf(b - a)
    return M


def crossnorm(l1, l2):
    A = G(l1, l1); B = G(l2, l2); X = G(l1, l2)
    LA = mp.cholesky(A); LB = mp.cholesky(B)
    Y = mp.lu_solve(LA, X) if False else (LA ** -1) * X * ((LB ** -1).H)
    M = Y * Y.H
    # power iteration
    v = mp.matrix([mp.mpf(random.random()) for _ in range(M.rows)])
    for _ in range(60):
        w = M * v
        nr = mp.sqrt(sum(abs(w[i]) ** 2 for i in range(M.rows)))
        v = w / nr
    return mp.sqrt(nr)


for n in (2, 3, 4, 5, 6, 8):
    for e in (3, 4):
        g = mp.mpf(n) ** e
        l1 = [mp.mpf(-j) / 40 for j in range(n)]
        l2 = [g + mp.mpf(j) / 40 for j in range(n)]
        r1 = crossnorm(l1, l2)
        L = float(g) * 3
        m1 = sorted([-mp.mpf(random.uniform(0, L)) for _ in range(n - 1)] + [mp.mpf(0)])
        m2 = sorted([g + mp.mpf(random.uniform(0, L)) for _ in range(n - 1)] + [g])
        r2 = crossnorm(m1, m2)
        print(n, 'g=n^%d' % e, 'clusters: norm*g/n^2 =', mp.nstr(r1 * g / n ** 2, 6), ' spread sets:', mp.nstr(r2 * g / n ** 2, 6))
