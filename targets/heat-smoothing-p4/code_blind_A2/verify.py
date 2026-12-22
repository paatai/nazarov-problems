# Curated by Paata Ivanisvili
"""Independent exact verifier of the certificates (standard library only; shares no code with graphs.py, sdp.py, certify.py).
usage: python3 verify.py cert_*.json

Checks for a window (d,D) and a rational lam:
 (1) every matrix X_(K,q) is symmetric and positive definite (exact LDL^T, all pivots > 0);
 (2) coefficient by coefficient on isomorphism classes of loopless multigraphs with 4 vertices of degrees in [d,D]:
        sum_N (|E(N)|/2 - lam) prod deg! / prod n_ab! <N>  =  sum_(K,q) sum_(a,b) X_ab G_q(T_a, T_b).
 The Gram entries are computed from the closed formula (report, Lemma 2), with N = K - 2q:
        G_q(T_a,T_b) = (1/N!) sum_{k=0}^q (-1)^k/(k! (N+2)_k) (B-q+k)!/(B-q)! (B'-q+k)!/(B'-q)! [U_{q-k}(T_a), U_{q-k}(T_b)],
        [U_l(T_a), U_l(T_b)] = C(B,l) C(B',l) (K-l)! l! sum_t C(A,t) C(B-l,A'-t)/C(K-l,A') <T_a,T_b>_t ."""
import sys, json
from fractions import Fraction as Fr
from math import factorial as f, comb
from itertools import permutations, product

def c(n, k): return comb(n, k) if 0 <= k <= n else 0
def key(M):                                                     # canonical form of a symmetric 4x4 matrix
    best = None
    for p in permutations(range(4)):
        t = tuple(M[p[i]][p[j]] for i in range(4) for j in range(i))
        if best is None or t < best: best = t
    return best
def mat(n12, n13, n14, n23, n24, n34): return ((0, n12, n13, n14), (n12, 0, n23, n24), (n13, n23, 0, n34), (n14, n24, n34, 0))
memo = {}
def cls(*n):
    if n not in memo: memo[n] = key(mat(*n))
    return memo[n]

def target(d, D, lam):
    out = {}
    for j in product(range(d, D + 1), repeat=4):                # degrees, then all graphs with these degrees
        if sum(j) % 2: continue
        for a in range(min(j[0], j[1]) + 1):                    # n12
            for b in range(min(j[0] - a, j[2]) + 1):            # n13
                e = j[0] - a - b                                # n14
                if e > j[3]: continue
                # n23 + n24 = j1 - a, n23 + n34 = j2 - b, n24 + n34 = j3 - e
                s = (j[1] - a) + (j[2] - b) - (j[3] - e)
                if s % 2 or s < 0: continue
                n23 = s // 2; n24 = j[1] - a - n23; n34 = j[2] - b - n23
                if n24 < 0 or n34 < 0: continue
                w = Fr(f(j[0]) * f(j[1]) * f(j[2]) * f(j[3]), f(a) * f(b) * f(e) * f(n23) * f(n24) * f(n34)) * (Fr(sum(j), 4) - lam)
                k = cls(a, b, e, n23, n24, n34); out[k] = out.get(k, Fr(0)) + w
    return out

def gram(a, b, q):
    (i, j, r), (k, l, s) = a, b
    A, B, A1, B1 = i - r, j - r, k - s, l - s; K = A + B; N = K - 2 * q; out = {}
    assert A1 + B1 == K and N >= 0 and min(A, B, A1, B1) >= q
    for h in range(q + 1):
        poch = 1
        for z in range(h): poch *= N + 2 + z
        u = q - h
        co = Fr((-1) ** h, f(h) * poch * f(N)) * Fr(f(B - u) * f(B1 - u), f(B - q) * f(B1 - q)) * c(B, u) * c(B1, u) * f(K - u) * f(u)
        for t in range(min(A, A1) + 1):
            m = c(A, t) * c(B - u, A1 - t)
            if m: g = (r, t, A - t, A1 - t, B - A1 + t, s); out[g] = out.get(g, Fr(0)) + co * Fr(m, c(K - u, A1))
    return out

def posdef(M):
    M = [r[:] for r in M]; n = len(M)
    for k in range(n):
        if M[k][k] <= 0: return False
        for i in range(k + 1, n):
            z = M[i][k] / M[k][k]
            for j in range(n): M[i][j] -= z * M[k][j]
    return True

def verify(fn):
    J = json.load(open(fn)); d, D = J['window']; lam = Fr(J['lambda']); rest = target(d, D, lam); ncl = len(rest); pd = True; dig = 0
    for bl in J['blocks']:
        q, al, L = bl['q'], [tuple(a) for a in bl['index']], bl['X']; n = len(al)
        assert len(set(al)) == n and all(d <= a[0] <= a[1] <= D and 0 <= a[2] <= a[0] and a[0] + a[1] - 2 * a[2] == bl['K'] for a in al)
        X = [[Fr(L[max(x, y)][min(x, y)]) for y in range(n)] for x in range(n)]; pd &= posdef(X)
        dig = max(dig, max(len(z) for r in L for z in r))
        for x in range(n):
            for y in range(n):
                for g, co in gram(al[x], al[y], q).items():
                    k = cls(*g); rest[k] = rest.get(k, Fr(0)) - X[x][y] * co
    ok = all(v == 0 for v in rest.values())
    print('%-26s window (%d,%d)  lambda = %-9s = %.5f   classes %3d  blocks %2d  longest entry %3d characters   identity: %s   positive definite: %s   ==> %s' % (fn, d, D, lam, lam, ncl, len(J['blocks']), dig, ok, pd, 'VALID' if ok and pd else 'FAILS'))
    return ok and pd

if __name__ == '__main__':
    r = [verify(x) for x in sys.argv[1:]]; print('all certificates valid:', all(r), len(r))
