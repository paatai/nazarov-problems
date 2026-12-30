# Curated by Paata Ivanisvili
# Own bound for Proposition 6: the sum of |h0(b1,b2)h0(b2,b3)h0(b3,b1)| over all NON-collinear 3-cycles is <= 2R/N (A a B_3-set).
# Reason: for a line L_r and b3 not in L_r at most two points of L_r lie on a common line with b3. Checked on the mixed families.
import numpy as np, random
from collections import defaultdict
from check_prop6 import randB3, Rmax, orthonormal
random.seed(31); rng = np.random.default_rng(31)
def noncoll(A, B, G):
    L = A + B; N = len(G); R = max(1, Rmax(B)); idx = {v: i for i, v in enumerate(L)}
    rho = G.T @ G.conj() / N; d = np.real(np.diag(rho)); As = set(A)
    D = {a - b: (a, b) for a in A for b in A if a != b}
    Bp = [b for b in B if d[idx[b]] > 1e-14]
    gam = lambda a, b: rho[idx[a], idx[b]] / np.sqrt(d[idx[b]])
    h0, K = {}, {}
    for b in Bp:
        for c in Bp:
            if b != c and b - c in D:
                a, a2 = D[b - c]; K[b, c] = a - b; h0[b, c] = abs(gam(a, b) * gam(a2, c))
    nb = defaultdict(list)
    for b, c in h0:
        if h0[b, c] > 1e-15: nb[b].append(c)
    tot = 0; cnt = defaultdict(set)
    for b1 in Bp:
        for b2 in nb[b1]:
            for b3 in nb[b2]:
                if (b3, b1) in K and h0[b3, b1] > 1e-15 and not (K[b1, b2] == K[b2, b3] == K[b3, b1]):
                    tot += h0[b1, b2] * h0[b2, b3] * h0[b3, b1]; cnt[K[b1, b2], b3] |= {b1, b2}
    hs = sum(v * v for v in h0.values())
    return tot / (2 * R / N), max((len(v) for v in cnt.values()), default=0), hs / R, max(h0.values(), default=0) * N
res = [0, 0, 0, 0]
for t in range(300):
    n1, n2 = random.randint(0, 8), random.randint(3, 9); A = randB3(n1 + n2, 60000); A1, A2 = A[:n1], A[n1:]
    r, q = random.randint(1, 50), random.randint(-50, 50); B = [a + r for a in A1] + [q - a for a in A2]
    if set(A) & set(B) or len(set(B)) < len(B): continue
    n = 2 * len(A); rows = []
    for i in range(n1):
        v = np.zeros(n, complex); v[i] = 1; v[len(A) + i] = -1; rows.append(v / np.sqrt(2))
    V = np.linalg.qr(rng.normal(size=(n2, n2)) + 1j * rng.normal(size=(n2, n2)))[0]; U = V @ V.T
    if t % 2: U = 2 * np.ones((n2, n2)) / n2 - np.eye(n2)
    for i in range(n2):
        v = np.zeros(n, complex); v[n1 + i] = 1; v[len(A) + n1:] = U[i]; rows.append(v / np.sqrt(2))
    G = np.array(rows)
    if t % 3 == 0: G = G[: max(1, len(G) - random.randint(0, len(G) - 1))]
    out = noncoll(A, B, G); res = [max(x, y) for x, y in zip(res, out)]
print("max of (non-collinear sum)/(2R/N) = %.4f;  max number of points of a line joined to b3 = %d;  max HS^2/R = %.3f;  max N|h0| = %.3f" % tuple(res))
