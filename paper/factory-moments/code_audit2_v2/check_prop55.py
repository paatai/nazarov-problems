"""Paper audit 2, version 2: tests of Proposition 5.5 (every algorithm for the cusp has E N^alpha = oo at 1/2).

Part 1 (exact): inequality (5.1) for polynomials with nonnegative coefficients at rational e^v.
Part 2 (exact): the two inequalities of the proof for random randomized stopping rules with horizon m.
Part 3 (LP, floating point): the least possible value of E_{1/2} min(N, n)^alpha over all algorithms that
are compatible with f_0 on a grid of [1/8, 7/8]; it must grow like log n (Proposition 5.5), whereas for
a smooth target it stays bounded."""
from fractions import Fraction as Q
from math import comb, exp, tanh, log
import random, sys
import numpy as np

random.seed(7)

# ---------------------------------------------------------------- Part 1
for _ in range(300):
    m = random.randint(1, 14)
    c = [Q(random.randint(0, 9), random.randint(1, 5)) for _ in range(m + 1)]
    y = Q(random.randint(10, 30), 10)                     # y = e^v
    x = y / (1 + y)
    q = lambda p: sum(c[k] * p ** k * (1 - p) ** (m - k) for k in range(m + 1))
    # cosh(v/2)^{-2} = 4y/(1+y)^2; the first inequality in (5.1) squared
    lhs, h = q(x) + q(1 - x), q(Q(1, 2))
    assert lhs ** 2 >= 4 * (4 * y / (1 + y) ** 2) ** m * h ** 2
print('Part 1: q(x_v)+q(x_-v) >= 2 cosh(v/2)^(-m) q(1/2), exact, 300 random polynomials')


# ---------------------------------------------------------------- Part 2
def rule(m):
    """Random Markov stopping rule on (n, k): probabilities of stopping with output 1, 0 given (n, k)."""
    s1, s0 = {}, {}
    mode = random.choice(('sparse', 'dense', 'edge'))
    for n in range(1, m + 1):
        for k in range(n + 1):
            a, b = Q(random.randint(0, 6), 6), Q(random.randint(0, 6), 6)
            if mode == 'sparse' and random.random() < .7: a = b = Q(0)
            if mode == 'edge' and abs(2 * k - n) < n ** .5: a = b = Q(0)
            t = a + b
            if t > 1: a, b = a / t, b / t
            s1[n, k], s0[n, k] = a, b
    return s1, s0


def run(s1, s0, m, p):
    """P(N=n, output 1), P(N=n, output 0) for n <= m at bias p."""
    al, o1, o0 = {0: Q(1)}, [], []
    for n in range(1, m + 1):
        nx = {}
        for k, w in al.items():
            nx[k + 1] = nx.get(k + 1, 0) + w * p; nx[k] = nx.get(k, 0) + w * (1 - p)
        o1.append(sum(w * s1[n, k] for k, w in nx.items())); o0.append(sum(w * s0[n, k] for k, w in nx.items()))
        al = {k: w * (1 - s1[n, k] - s0[n, k]) for k, w in nx.items()}
    return o1, o0


worst = None
for _ in range(400):
    m = random.randint(2, 12); s1, s0 = rule(m)
    v = random.uniform(.02, 1); y = Q(exp(v)).limit_denominator(1000); v = log(y)
    x = y / (1 + y); h = Q(1, 2)
    A, B, C = run(s1, s0, m, x), run(s1, s0, m, 1 - x), run(s1, s0, m, h)
    # exact outputs: complete the rule after time m by a fair decision with any f; only what is needed:
    # f(x)+f(1-x)-2f(1/2) for every f with P(N<=n, out 0) <= 1-f, P(N<=n, out 1) <= f  is bounded as in the text
    for n in range(1, m + 1):
        EN = sum((i + 1) * (C[0][i] + C[1][i]) for i in range(n)); tail = 1 - sum(C[0][:n]) - sum(C[1][:n])
        l0 = sum(A[1][:n]) + sum(B[1][:n]) - 2 * sum(C[1][:n])
        assert l0 >= -Q(v * v / 4 + 1e-12) * sum((i + 1) * C[1][i] for i in range(n))
        # largest possible f at x, 1-x is 1-P(N<=n,out 0), least possible f at 1/2 is P(N<=n,out 1)
        big = 2 - sum(A[1][:n]) - sum(B[1][:n]) - 2 * (1 - sum(C[1][:n]) - tail)
        assert big <= 2 * tail + Q(v * v / 4 + 1e-12) * EN
        r = float(big / (2 * tail + Q(v * v / 4) * EN)); worst = r if worst is None else max(worst, r)
print(f'Part 2: both inequalities of the proof hold for 400 random rules, all n; largest ratio left/right {worst:.4f}')

# constants of the proof
assert tanh(.5) / 2 > .2
for alpha in (.1, .25, .5, .75, .9):
    for N in range(1, 3000):
        J = 40
        a = sum(2 ** (j * alpha) for j in range(J) if 2 ** j < N); b = sum(2 ** (-j * (1 - alpha)) for j in range(400) if 2 ** j >= N)
        assert a <= N ** alpha / (1 - 2 ** -alpha) + 1e-9 and b <= N ** (alpha - 1) / (1 - 2 ** (alpha - 1)) + 1e-9
print('        the two geometric sums over j are bounded as stated (N < 3000, five values of alpha)')


# ---------------------------------------------------------------- Part 3
def lp(target, alpha, n, grid):
    """Least E_{1/2} min(N,n)^alpha: unknowns s1, s0, go >= 0, conditional on (t, k), as probabilities given k heads."""
    from scipy.optimize import linprog
    from scipy.sparse import coo_matrix
    idx, c = {}, []
    for t in range(1, n + 1):
        for k in range(t + 1):
            for z in range(3): idx[t, k, z] = len(idx)
    N = len(idx); cost = np.zeros(N)
    lb = lambda t, k, p: exp(LG[t] - LG[k] - LG[t - k] + k * log(p) + (t - k) * log(1 - p))
    from math import lgamma
    LG = [lgamma(i + 1) for i in range(n + 1)]
    for t in range(1, n):                                  # alive after t rounds costs (t+1)^a - t^a
        for k in range(t + 1): cost[idx[t, k, 2]] = ((t + 1) ** alpha - t ** alpha) * lb(t, k, .5)
    r, cc, v, b = [], [], [], []
    row = 0
    for t in range(1, n + 1):                              # s1 + s0 + go = arriving mass (given k heads)
        for k in range(t + 1):
            for z in range(3): r.append(row); cc.append(idx[t, k, z]); v.append(1.0)
            if t == 1: b.append(1.0)
            else:
                if k <= t - 1: r.append(row); cc.append(idx[t - 1, k, 2]); v.append(-(t - k) / t)
                if k >= 1: r.append(row); cc.append(idx[t - 1, k - 1, 2]); v.append(-k / t)
                b.append(0.0)
            row += 1
    Aeq = coo_matrix((v, (r, cc)), shape=(row, N)).tocsr()
    r, cc, v, u = [], [], [], []; row = 0
    for p in grid:
        for z, lim in ((0, target(p)), (1, 1 - target(p))):
            for t in range(1, n + 1):
                for k in range(t + 1):
                    w = lb(t, k, p)
                    if w > 1e-13: r.append(row); cc.append(idx[t, k, z]); v.append(w)
            u.append(lim); row += 1
    Aub = coo_matrix((v, (r, cc)), shape=(row, N)).tocsr()
    s = linprog(cost, A_ub=Aub, b_ub=u, A_eq=Aeq, b_eq=b, method='highs', options={'presolve': True})
    return 1 + s.fun if s.status == 0 else float('nan')


if '--lp' in sys.argv:
    grid = sorted({.5} | {.5 + s * d for s in (-1, 1) for d in list(np.geomspace(.01, .375, 16)) + [.004, .002]})
    for alpha in (.5, .25):
        c = 2 ** (2 * alpha - 2)
        for name, f in (('cusp', lambda p: .5 + c * abs(p - .5) ** (2 * alpha)), ('smooth', lambda p: .5 + .25 * (p - .5) + .25 * (p - .5) ** 2)):
            out = [lp(f, alpha, n, grid) for n in (8, 16, 32, 64)]
            print(f'Part 3: alpha={alpha}, {name}: least E_1/2 min(N,n)^alpha for n = 8,16,32,64:', [round(x, 4) for x in out],
                  ' increments', [round(b - a, 4) for a, b in zip(out, out[1:])], flush=True)
