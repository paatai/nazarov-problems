# Curated by Paata Ivanisvili
"""Theorem 1, Theorem 2 and Corollary 3 of constructor_A.md in exact rational arithmetic (a and M rational).
Coordinates L_i(u) <-> z^i: L_j(a+u) = sum_{i<=j} d_{j-i} L_i(u), sum d_i w^i = exp(-aw/(1-w)), so <L_m,L_n>_a = sum_q d_{m-q} d_{n-q}, L_m(a) = sum_{i<=m} d_i.
(1) Theorem 1 for random and structured J: r(a)^2 <= |r|_a^2, strict if a>0 and J != {0..k-1}; |r|^2 nondecreasing in a.
(2) Theorem 2: the matrix Delta_{mn}=H_{m-1,n-1}-H_{mn}, 1<=m,n<=N, is positive definite (LDL^T, exact); then it is positive definite on every index set.
(3) Corollary 3: cost_{M delta_1}(K)^2 <= D(M,|K|)^2, computed directly from the definition of the cost (minimal norm with linear constraints)."""
import random, sys
from flint import fmpq, fmpq_mat, fmpz
random.seed(11)
Q = lambda p, q=1: fmpq(p, q)
from fractions import Fraction
fl = lambda x: float(Fraction(int(x.p), int(x.q)))


def coef(a, N, sign):                                 # coefficients of exp(sign*a w/(1-w)) up to w^N, exact
    b = [Q(1)]
    for j in range(1, N+1):
        s = Q(0); c = Q(1); x = Q(1)
        for i in range(1, j+1):                        # C(j-1,i-1) x^i / i!
            x = x*Q(sign)*a/i; s += c*x; c = c*(j-i)/i
        b.append(s)
    return b


def gram(d, idx): return fmpq_mat([[sum((d[m-q]*d[n-q] for q in range(min(m, n)+1)), Q(0)) for n in idx] for m in idx])


def resid(d, J, k):                                    # |r|^2 and r(a) for the residual of L_k with respect to L_j, j in J
    v = lambda m: sum(d[:m+1], Q(0)); A = gram(d, J+[k])
    if not J: return A[0, 0], v(k)
    n = len(J); AJ = fmpq_mat([[A[i, j] for j in range(n)] for i in range(n)]); bk = fmpq_mat([[A[i, n]] for i in range(n)]); c = AJ.solve(bk)
    nr = A[n, n]-sum((c[i, 0]*A[i, n] for i in range(n)), Q(0)); return nr, v(k)-sum((c[i, 0]*v(J[i]) for i in range(n)), Q(0))


def part1():
    worst = [Q(10**9), None]; cnt = 0; eq = 0; sets = []
    for _ in range(1400):
        k = random.choice([random.randint(1, 12), random.randint(2, 30), random.randint(10, 45)]); p = random.random()
        J = sorted(random.sample(range(k), random.randint(0, k)))
        if p < .2: J = [j for j in range(k) if random.random() < random.choice([.1, .5, .9])]
        if p < .05: J = list(range(k))
        a = Q(random.randint(1, 400), random.choice([1, 2, 3, 7, 10, 40, 100])) if random.random() < .8 else Q(random.randint(1, 50), 1000)
        sets.append((k, J, a))
    for k in (10, 20, 35):                             # structured sets
        for a in (Q(1, 50), Q(1, 2), Q(1), Q(5), Q(20), Q(60)):
            for J in ([], [0], list(range(k-1)), list(range(1, k)), list(range(0, k, 2)), list(range(1, k, 2)), [k-1], [0, k-1], list(range(0, k, 5)), list(range(k//2))): sets.append((k, J, a))
    D = {}
    for k, J, a in sets:
        d = D.setdefault((a.p, a.q), None) or D.__setitem__((a.p, a.q), coef(a, 46, -1)) or D[(a.p, a.q)]
        nr, ra = resid(d, J, k); cnt += 1; full = len(J) == k
        assert ra*ra <= nr and nr >= 1, (k, J, a)
        if full: assert ra*ra == 1 == nr; eq += 1
        else:
            assert ra*ra < nr, ("equality", k, J, a)
            x = nr/(ra*ra) if ra != 0 else Q(10**9)
            if x < worst[0]: worst = [x, (k, J, a)]
    print("(1) %d cases (k<=45): r(a)^2 <= |r|^2 in all, strict in all %d cases with J != {0..k-1}; smallest ratio |r|^2/r(a)^2 = 1+%.2e at k=%d, |J|=%d, a=%s" % (cnt, cnt-eq, fl(worst[0]-1), worst[1][0], len(worst[1][1]), worst[1][2]))
    bad = 0
    for _ in range(60):                                # monotone in a on a fine grid
        k = random.randint(2, 25); J = sorted(random.sample(range(k), random.randint(0, k-1))); prev = Q(1)
        for i in range(1, 80):
            a = Q(i, 8) if i < 40 else Q(5+(i-40)); nr = resid(coef(a, k, -1), J, k)[0]; bad += nr <= prev; prev = nr
    print("    distance^2 strictly increasing on a grid of 79 values of a in (0,44] for 60 random (k,J): violations %d" % bad)


def part2(N=40):
    for a in (Q(1, 1000), Q(1, 10), Q(1), Q(3), Q(10), Q(40), Q(150)):
        E = coef(a, N, 1); l = [E[0]]
        for m in range(1, N+1): l.append(l[-1]+E[m])
        M = lambda m, n: sum((E[m-q]*E[n-q] for q in range(min(m, n)+1)), Q(0)); H = [[M(m, n)/(l[m]*l[n]) for n in range(N+1)] for m in range(N+1)]
        A = [[H[m-1][n-1]-H[m][n] for n in range(1, N+1)] for m in range(1, N+1)]; piv = []
        for i in range(N):                             # exact elimination: all pivots > 0 <=> positive definite
            piv.append(A[i][i]); assert A[i][i] > 0, (a, i)
            for r in range(i+1, N):
                f = A[r][i]/A[i][i]
                if f != 0:
                    for c in range(i, N): A[r][c] -= f*A[i][c]
        # identity (3.2): -G' from exact rational differences is not needed; check it at one point by the formula of the text
        lo = min(piv); print("(2) a=%s: Delta on {1..%d} positive definite (exact), smallest pivot %.3e, largest %.3e" % (a, N, fl(lo), fl(max(piv))), flush=True)


def part3():
    cnt = 0; eq = 0; tight = Q(0)
    for _ in range(700):
        n = random.randint(1, 7); K = sorted(random.sample(range(1, random.choice([8, 15, 30, 40])), n)) if random.random() < .9 else list(range(1, n+1)); M = Q(random.randint(1, 300), random.choice([2, 7, 20, 100]))
        N = K[-1]; dl = coef(2*M, N, -1); E = coef(2*M, len(K), 1); D2 = sum((e*e for e in E), Q(0))
        B = fmpq_mat([[Q(1)]+[Q(0)]*N]+[[dl[k-i] if i <= k else Q(0) for i in range(N+1)] for k in K]); G = B*B.transpose()
        y = G.solve(fmpq_mat([[Q(1)]]+[[Q(0)] for _ in K])); c2 = y[0, 0]; cnt += 1      # cost^2 = b^T (B B^T)^{-1} b
        assert c2 <= D2, (K, M)
        if K == list(range(1, len(K)+1)): assert c2 == D2; eq += 1
        else: assert c2 < D2; tight = max(tight, c2/D2)
    print("(3) %d random (K,M), one atom: cost^2 <= D^2 always, equality exactly for K={1..n} (%d cases); largest cost^2/D^2 otherwise %.6f" % (cnt, eq, fl(tight)))


if __name__ == '__main__': part1(); part2(); part3()
