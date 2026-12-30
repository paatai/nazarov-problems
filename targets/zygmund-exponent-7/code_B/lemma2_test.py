# Curated by Paata Ivanisvili
# Sanity check of Lemma 2 (linear Remez inequality): Christoffel function on J \ B for random frequencies on many scales.
import random, math
from mpmath import mp, mpf, matrix, lu_solve, exp, pi, mpc, log
mp.dps = 80
def integ(d, comps):
    s = mpc(0)
    for a, b in comps:
        if d == 0: s += b - a
        else: s += (exp(2j*pi*d*b) - exp(2j*pi*d*a))/(2j*pi*d)
    return s
def growth(lams, comps, x):
    q = len(lams)
    M = matrix(q, q); v = matrix(q, 1)
    for i in range(q):
        v[i] = exp(-2j*pi*lams[i]*x)
        for j in range(q):
            M[i, j] = integ(lams[j]-lams[i], comps)
    w = lu_solve(M, v)
    return float(log(abs(sum(v[i].conjugate()*w[i] for i in range(q))))/2)
random.seed(1)
worst = 0
for q in (4, 8, 12, 16):
    for beta in (mpf(2)**-6, mpf(2)**-10, mpf(2)**-14):
        for v in (mpf(1)/16, mpf(1)/8, mpf(1)/4):
            best = -9e9
            for trial in range(6):
                kind = trial % 3
                N = int(1/beta); m = max(1, int(v/beta))
                if kind == 0:                       # one solid hole in the middle
                    cells = set(range(N//2 - m//2, N//2 - m//2 + m))
                elif kind == 1:                     # clustered holes at several scales
                    cells = set(); L = m
                    c = N//2; w = 1
                    while len(cells) < min(m, 40):
                        cells.add(c); cells.add(min(N-1, c + w)); w = 2*w if w < N//4 else 1; c = min(N-1, c+1)
                else:
                    cells = set(random.sample(range(N//4, 3*N//4), min(m, 40)))
                comps = []; prev = mpf(0)
                for c in sorted(cells):
                    a = c*beta
                    if a > prev: comps.append((prev, a))
                    prev = (c+1)*beta
                comps.append((prev, mpf(1)))
                logmax = float(log(1/beta))
                lams = [mpf(math.exp(random.uniform(-3, logmax)))*random.choice([1, -1]) for _ in range(q)] if trial >= 3 else [mpf(random.uniform(-1, 1)) for _ in range(q)]
                if len(set(lams)) < q: continue
                x = (sorted(cells)[len(cells)//2] + mpf(1)/2)*beta
                best = max(best, growth(lams, comps, x))
            rhs = (q*float(v)*math.log(math.e*q) + 1)*math.log(q/float(beta))
            worst = max(worst, best/rhs)
            print(q, float(beta), float(v), 'log growth %.2f' % best, 'bound without constant %.2f' % rhs, 'ratio %.3f' % (best/rhs))
print('largest ratio', worst)
