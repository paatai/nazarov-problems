# Curated by Paata Ivanisvili
"""Exact tests (rational arithmetic) of Lemmas 2.1(d), 2.2, 2.3, 2.4 (first bound) and Theorem 1 of constructor_A.md.

delta is a random polynomial with delta(0)=1 and complex rational coefficients (no positivity, no measure behind it: the statements are for all
delta in H^2).  G(S)=(<C_s,C_t>) is a Hermitian matrix with rational entries.  Its real form [[Re,-Im],[Im,Re]] has the determinant D(S)^2, so
all inequalities between products of the numbers D(S)>0 are decided exactly by comparing squares.
Usage: check_exact.py seed cases"""
import random, sys
from flint import fmpq, fmpq_mat

random.seed(int(sys.argv[1])); CASES = int(sys.argv[2])
rq = lambda b: fmpq(random.randint(-b, b), random.randint(1, 4))


class Delta:
    def __init__(self, deg, size):
        # several shapes: dense, sparse (gaps), nearly geometric (bad condition), all real or complex
        kind = random.choice(["dense", "sparse", "geometric"])
        cplx = random.random() < .75
        co = [(fmpq(1), fmpq(0))]
        q = (fmpq(random.randint(-9, 9), 5), fmpq(random.randint(-9, 9), 5) if cplx else fmpq(0))
        for i in range(1, deg+1):
            if kind == "geometric":
                a, b = co[-1]; co.append((a*q[0]-b*q[1]+rq(1)/50, a*q[1]+b*q[0]+(rq(1)/50 if cplx else 0)))
            elif kind == "sparse" and random.random() < .7:
                co.append((fmpq(0), fmpq(0)))
            else:
                co.append((rq(size), rq(size) if cplx else fmpq(0)))
        self.c, self.n, self.memo = co, len(co), {}
        self.norm2 = sum((a*a+b*b for a, b in co), fmpq(0))

    def ip(self, s, t):                                   # <C_s,C_t> = sum_m conj(d(s-m)) d(t-m)
        re = im = fmpq(0)
        for m in range(max(0, s-self.n+1, t-self.n+1), min(s, t)+1):
            a, b = self.c[s-m]; x, y = self.c[t-m]
            re += a*x+b*y; im += a*y-b*x
        return re, im

    def D2(self, S):                                      # D(S)^2
        S = tuple(sorted(S))
        if S not in self.memo:
            n = len(S)
            if n == 0:
                self.memo[S] = fmpq(1)
            else:
                M = [[fmpq(0)]*(2*n) for _ in range(2*n)]
                for i, s in enumerate(S):
                    for j, t in enumerate(S):
                        a, b = self.ip(s, t)
                        M[i][j] = M[n+i][n+j] = a; M[i][n+j] = -b; M[n+i][j] = b
                self.memo[S] = fmpq_mat(M).det()
        return self.memo[S]


def pattern(w):
    return [0]+[t for t in range(1, w+1) if random.random() < .5]


count = dict.fromkeys(["2.2", "2.3", "2.4", "Thm1 first", "Thm1 second", "(1.1) sharp", "D([0,k])=1"], 0)
by_r, tight = {}, {}
for case in range(CASES):
    r = random.choice([1, 1, 2, 2, 3]); w = random.randint(0, 3); q = random.randint(1, 5 if r > 1 else 4); L = random.randint(0, 3)
    K, x, prev = [], [], L
    for j in range(q):
        lo = prev+1 if j < r else max(prev+1, x[j-r]+prev+1)        # (1.1): x_j-max K_{j-1}-1 >= x_{j-r}
        xj = lo+(0 if random.random() < .6 else random.randint(1, 3))
        count["(1.1) sharp"] += (j >= r and xj == lo)
        T = pattern(w); K.append([xj+t for t in T]); x.append(xj); prev = max(K[-1])
        if prev > 34:
            q = j+1; break
    de = Delta(random.randint(1, prev+w+2), random.choice([1, 3, 9]))
    D2 = de.D2
    k = random.randint(0, 6); assert D2(range(k+1)) == 1; count["D([0,k])=1"] += 1
    W = random.sample(range(0, 7), random.randint(1, 4)); T = [t for t in W if random.random() < .6]
    y1, y2 = sorted(random.randint(0, 9) for _ in range(2)); sh = lambda y, S: [y+s for s in S]
    assert D2(sh(y1, W)) <= D2(sh(y2, W)); count["2.2"] += 1
    assert D2(sh(y2, T))*D2(sh(y1, W)) <= D2(sh(y2, W))*D2(sh(y1, T)); count["2.3"] += 1
    head = list(range(1, L+1)); A = list(head); kappa = L
    for Kj in K:                                                      # one step, first bound of Lemma 2.4
        B = Kj
        lhs = D2(A+B)*D2([0]+A); rhs = D2([0]+A+B)*D2(A)
        assert lhs*D2([b-kappa-1 for b in B]) <= rhs*D2(B); count["2.4"] += 1
        A = A+B; kappa = max(B)
    s = min(q, r); E = [D2(range(xj, xj+w+1)) for xj in x]
    prod = fmpq(1)
    for e in E[q-s:]:
        prod *= e
    cost4 = D2(A)/D2([0]+A); near4 = D2(head)/D2([0]+head)            # fourth powers of the costs
    assert cost4 <= near4*prod; count["Thm1 first"] += 1
    assert prod <= de.norm2**(2*s*(w+1)); count["Thm1 second"] += 1
    by_r[(r, q > r, L > 0)] = by_r.get((r, q > r, L > 0), 0)+1
    f = float((cost4/(near4*prod)).p)/float((cost4/(near4*prod)).q) if (cost4/(near4*prod)).q.height_bits() < 900 else None
    if f is not None:
        tight[w] = max(tight.get(w, 0), f)
print("seed", sys.argv[1], "all inequalities hold exactly; number of tests:", count)
print("cases of Theorem 1 by (r, q>r, L>0):", dict(sorted(by_r.items())))
print("largest value of (cost/bound)^4 in the first inequality of Theorem 1, by w:", {k: round(v, 4) for k, v in sorted(tight.items())})
