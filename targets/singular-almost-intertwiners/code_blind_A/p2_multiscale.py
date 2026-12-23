# Direct test of Theorem 2 on a truncated product of two levels, high precision.
import itertools, sys
import numpy as np
import mpmath as mp
mp.mp.dps = 220
ns = [int(s) for s in sys.argv[1].split(',')]
J = len(ns)
blocks = []
for n in ns:
    b = [-mp.cot(mp.pi * (k - mp.mpf(1) / 2) / n) for k in range(1, n + 1)]
    v = [(t + 1j) / (t - 1j) for t in b]
    blocks.append(dict(b=b, B=[[t * mp.conj(s) for t, s in zip(b, v)], [-mp.conj(s) for s in v]],
                       G=[v, [t * s for t, s in zip(b, v)]], Dl=[-t / (n - 1) for t in b], L=mp.mpf(n) ** 1))
m = 2
ell, eta, NN = [], [], []
w = mp.mpf(1)
for j in range(1, J + 1):
    L = blocks[j - 1]['L']
    b1 = mp.mpf(2) ** (-j - 2) * min([mp.mpf(1)] + [mp.mpf(2) ** (-k - 1) * ell[k] / (12 * blocks[k]['L']) for k in range(j - 1)])
    bound = min([w * (b1 / L) ** 2, mp.mpf(2) ** (-j) * min([mp.mpf(1)] + [e ** 2 for e in ell]) / L, mp.mpf(2) ** (-j - 1) * w / (12 * L ** 4)])
    N = mp.ceil(1 / bound)
    ell.append(1 / N); eta.append(mp.sqrt(ell[-1] / w)); NN.append(N)
    w /= ns[j - 1]
print("levels", ns, "scales", [mp.nstr(e, 4) for e in ell])
idx = list(itertools.product(*[range(n) for n in ns])); n = len(idx)
th, be, ga, de = [], [], [], []
for w_ in idx:
    th.append(mp.fsum(ell[j] * blocks[j]['b'][w_[j]] for j in range(J)))
    be.append([mp.fsum(eta[j] * blocks[j]['B'][i][w_[j]] for j in range(J)) for i in range(m)])
    ga.append([mp.fsum(eta[j] * blocks[j]['G'][i][w_[j]] for j in range(J)) for i in range(m)])
    s, bl = mp.mpc(0), [mp.mpc(0)] * m
    for j in range(J):
        s += eta[j] ** 2 * blocks[j]['Dl'][w_[j]] - eta[j] * mp.fsum(bl[i] * blocks[j]['G'][i][w_[j]] for i in range(m))
        bl = [bl[i] + eta[j] * blocks[j]['B'][i][w_[j]] for i in range(m)]
    de.append(s)
Z = [mp.expj(t) for t in th]
Ns = {}
for j in range(J):
    for r in (0.3, 1, 2, 5, 40):
        Ns[(j + 1, r)] = mp.floor(NN[j] * r)
acc = {k: [mp.mpc(0), mp.mpc(0)] for k in Ns}
Xf = np.zeros((n, n), complex)
for p in range(n):
    for q in range(n):
        if p == q: continue
        x = (be[p][0] * (ga[q][0] - ga[p][0]) + be[p][1] * (ga[q][1] - ga[p][1]) + de[q] - de[p]) / (Z[p] - Z[q])
        Xf[p, q] = complex(x)
        t = th[p] - th[q]; e1 = mp.expj(t)
        for k, N in Ns.items():
            D = (mp.expj(N * t) - 1) / (e1 - 1) / N              # (1/N) sum_{0}^{N-1} e^{int}
            acc[k][0] += x * D * Z[p]                             # U^{-n} X U^n
            acc[k][1] += x * mp.conj(D) * mp.expj(-t) * Z[p]      # U^{n} X U^{-n}, n=1..N
print("||X|| =", np.linalg.norm(Xf / n, 2))
F = lambda r: (1 - (2 * r * r + 2 * r + 1) * np.exp(-2 * r)) / r
for k in Ns:
    a, b = acc[k][0] / n ** 2, acc[k][1] / n ** 2
    print(f"level {k[0]} rho={k[1]:>4}: (A+ z,1) = {complex(a):.5f}   (A- z,1) = {complex(b):.5f}   -iF = {-1j*F(k[1]):.5f}")
