"""Curated by Paata Ivanisvili.
Evidence only: the inequality used in Lemma 3.2(d) for e >= 2,
  int_0^oo min(1, 4x (A/s)^e) ds = (4x)^(1/e) A e/(e-1),
and its failure (divergence like log) for e = 1, plus a small simulation of the selection step:
n points of a square, some of them in tight clusters; Psi_p = max_r (nu_p(r) n)^(1/2) log(R/r);
we compare the mean interaction (1/n) sum_q log(R/|p-q|) (over q not among the few nearest points)
with Psi_p / sqrt(n).  Lemma 3.2 says that the quotient is bounded by an absolute constant.
"""
import math, random
def integral(x, A, e, S):
    N = 200000; h = S/N
    return sum(min(1.0, 4*x*(A/((i+.5)*h))**e) for i in range(N))*h
for e in (2, 3):
    print("e=%d  numeric %.4f  exact %.4f" % (e, integral(1.0, 3.0, e, 4e4), 4**(1/e)*3*e/(e-1)))
print("e=1  S=1e2: %.2f   S=1e4: %.2f (diverges)" % (integral(1.0, 3.0, 1, 1e2), integral(1.0, 3.0, 1, 1e4)))
rng = random.Random(1); R = 8.0
def pts(kind, n):
    if kind == 'uniform': return [(rng.random(), rng.random()) for _ in range(n)]
    if kind == 'line': return [(rng.random(), 1e-9*rng.random()) for _ in range(n)]
    if kind == 'clusters':
        out = []
        while len(out) < n:
            c = (rng.random(), rng.random()); s = 10**(-rng.randint(1, 9)); m = rng.randint(5, 60)
            out += [(c[0]+s*rng.random(), c[1]+s*rng.random()) for _ in range(m)]
        return out[:n]
    if kind == 'nested':
        return [(2.0**(-40*rng.random())*rng.random(), 2.0**(-40*rng.random())*rng.random()) for _ in range(n)]
for kind in ('uniform', 'line', 'clusters', 'nested'):
    n = 600; P = pts(kind, n); worst = 0
    for p in P[:200]:
        d = sorted(max(abs(p[0]-q[0]), abs(p[1]-q[1]), 1e-300) for q in P)
        psi = max(math.sqrt(j+1)*math.log(R/d[j]) for j in range(4, n))
        inter = sum(math.log(R/d[j]) for j in range(4, n))/n
        worst = max(worst, inter*math.sqrt(n)/psi)
    print("%-9s max over p of [mean interaction]*sqrt(n)/Psi_p = %.3f" % (kind, worst))
