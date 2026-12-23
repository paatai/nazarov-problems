# Lemmas 5.2 and 5.3 in the local limit of (K) (kernel e^{-|x-y|^2/2}, q = 2), m = 2: high precision determinants.
# Checks that log det Gamma >= -4(m+1) sum omega_r - C k r^q with a constant that does not grow under clustering,
# and that separated balls of very different sizes only multiply. Evidence only.
import mpmath as mp
import random

mp.mp.dps = 120
random.seed(3)
m = 2


def cov(pts):
    k = len(pts)
    N = (m + 1) * k
    G = mp.matrix(N, N)
    for a in range(k):
        for b in range(k):
            d = [pts[a][i] - pts[b][i] for i in range(m)]
            K = mp.e ** (-(d[0] ** 2 + d[1] ** 2) / 2)
            I, J = (m + 1) * a, (m + 1) * b
            G[I, J] = K
            for i in range(m):
                G[I + 1 + i, J] = -d[i] * K
                G[I, J + 1 + i] = d[i] * K
                for j in range(m):
                    G[I + 1 + i, J + 1 + j] = ((1 if i == j else 0) - d[i] * d[j]) * K
    return G


def omega(pts, r):
    s = mp.mpf(0)
    for a in range(len(pts)):
        for b in range(a):
            s += mp.log(2 * r / mp.sqrt(sum((pts[a][i] - pts[b][i]) ** 2 for i in range(m))))
    return s


def cloud(r, k, delta, c=(0, 0)):
    out = []
    while len(out) < k:
        p = [mp.mpf(random.uniform(-1, 1)) * delta for _ in range(m)]
        if p[0] ** 2 + p[1] ** 2 <= delta ** 2:
            out.append([p[0] + c[0], p[1] + c[1]])
    return out


print("one ball: C needed in Lemma 5.2 = -(log det + 4(m+1) sum omega)/(k r^2)")
for r in (1, 2):
    k = r * r + (1 if r == 1 else 0)
    for delta in (mp.mpf(r), mp.mpf(r) / 10, mp.mpf(r) / 10 ** 3, mp.mpf(r) / 10 ** 6):
        w = -mp.inf
        for _ in range(12):
            P = cloud(r, k, delta)
            w = max(w, -(mp.log(mp.det(cov(P))) + 4 * (m + 1) * omega(P, r)) / (k * r * r))
        print("  r=%d k=%d cluster size %s: C >= %s" % (r, k, mp.nstr(delta, 3), mp.nstr(w, 5)))

print("two balls (r=1 and r=2) at distance D: log det(whole) - sum log det(parts)")
for D in (4, 6, 10, 20):
    A, B = cloud(1, 2, mp.mpf(1) / 1000), cloud(2, 4, mp.mpf(2) / 1000, (D, 0))
    print("  D=%d: %s" % (D, mp.nstr(mp.log(mp.det(cov(A + B))) - mp.log(mp.det(cov(A))) - mp.log(mp.det(cov(B))), 8)))
