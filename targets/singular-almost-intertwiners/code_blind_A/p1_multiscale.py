# Direct test of Theorem 1 on the truncated product (levels 1..J), high precision.
# x = kappa/(Z(w)-Z(w')) is computed from its definition; nothing asymptotic is used.
import itertools, sys
import numpy as np
import mpmath as mp
mp.mp.dps = 400
J = int(sys.argv[1]) if len(sys.argv) > 1 else 3
D = [-7, -1, 1, 7]
sig = lambda a: 1 if abs(a) == 7 else -1
B = {a: mp.mpf((a + 5) * sig(a)) for a in D}
G = {a: mp.mpf((a - 5) * sig(a)) for a in D}
Dl = {a: mp.mpf(5 * a) / 3 - mp.mpf(a * a) / 2 for a in D}
L = 60; m = 1
ell, eta, NN = [], [], []
for j in range(1, J + 1):
    w = mp.mpf(1) / 4 ** (j - 1)
    b1 = mp.mpf(2) ** (-j - 2) * min([mp.mpf(1)] + [mp.mpf(2) ** (-k - 1) * ell[k] / (7 * L) for k in range(j - 1)])
    c1 = w * (b1 / L) ** 2
    c2 = mp.mpf(2) ** (-j) * min([mp.mpf(1)] + [e ** 2 for e in ell]) / L
    c3 = mp.mpf(2) ** (-j - 1) * w / (12 * L ** 4)
    c4 = min([mp.mpf(1)] + [mp.mpf(4) ** (-j) * e / (4 * mp.pi * j * L ** 4) for e in ell])
    bound = min(c1, c2, c3, c4)
    N = 4 * mp.ceil(mp.pi / 24 / bound) + 0
    N = 4 * mp.ceil(N / 4)
    ell.append(mp.pi / (6 * N)); eta.append(mp.sqrt(ell[-1] / w)); NN.append(N)
print("scales:", [mp.nstr(e, 5) for e in ell])
pts = list(itertools.product(D, repeat=J)); n = len(pts)
th, be, ga, de = [], [], [], []
for w in pts:
    th.append(mp.fsum(ell[j] * w[j] for j in range(J)))
    be.append(mp.fsum(eta[j] * B[w[j]] for j in range(J)))
    ga.append(mp.fsum(eta[j] * G[w[j]] for j in range(J)))
    s, bl = mp.mpf(0), mp.mpf(0)
    for j in range(J):
        s += eta[j] ** 2 * Dl[w[j]] - eta[j] * bl * G[w[j]]
        bl += eta[j] * B[w[j]]
    de.append(s)
Z = [mp.expj(t) for t in th]
X = [[mp.mpc(0)] * n for _ in range(n)]           # X[p][q]: input p, output q
for p in range(n):
    for q in range(n):
        if p != q:
            X[p][q] = (be[p] * (ga[q] - ga[p]) + de[q] - de[p]) / (Z[p] - Z[q])
Xf = np.array([[complex(X[p][q]) for q in range(n)] for p in range(n)]) / n
print("J =", J, " ||X|| =", np.linalg.norm(Xf, 2), " (block norm 5.13523...)")
# antisymmetrised Cesaro mean, closed form of (1/N) sum_{n=1}^N 2 sin(n t)
def mean_form(N):
    tot = mp.mpc(0)
    for p in range(n):
        for q in range(n):
            if p != q:
                t = th[p] - th[q]
                s = (mp.cos(t / 2) - mp.cos((N + mp.mpf(1) / 2) * t)) / (2 * mp.sin(t / 2)) / N
                tot += X[p][q] * (-2j) * s * Z[p]
    return tot / n ** 2
print("prediction -9/(2 pi) =", mp.nstr(-9 / (2 * mp.pi), 12))
for j in range(J):
    print(" level", j + 1, " N=pi/(6 l):", mp.nstr(mean_form(NN[j]), 12), "  N=pi/(4 l):", mp.nstr(mean_form(NN[j] * 3 / 2), 8))
