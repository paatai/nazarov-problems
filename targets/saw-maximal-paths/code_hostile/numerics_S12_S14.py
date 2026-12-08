"""Numerics for S12 (threshold of I(mu) < log phi for Bern(1/2)), S14 (Peierls sum), and a Monte Carlo
consistency check of the BK step of S14 in its strengthened form
    P(M_n <= n+1-m) <= P(H_n)^(m-1),  H_n = {no open path from 0 to {|x|_1 = n}}   (any q, d = 2),
with exact M_n from the enumerated SAWs. Evidence only.
"""
import numpy as np
from mpmath import mp, mpf, log, sqrt, findroot, e
from collections import deque
from saw_tools import Grid, enumerate_saws

mp.dps = 30
phi = (1 + sqrt(5)) / 2
H = lambda s: -s * log(s) - (1 - s) * log(1 - s)
f = lambda m: log(2) - H(m) - log(phi)
print("S12: threshold mu* with log2 - H(mu*) = log(phi):", findroot(f, 0.94))
print("     value at mu = 0.93:", log(2) - H(mpf('0.93')), " log(phi) =", log(phi))

x = 8 * e / 100
S = x ** 4 * (4 - 3 * x) / (1 - x) ** 2
print("S14: x = 8e/100 =", x, "; sum_{l>=4} l x^l =", S, "; < 1/40:", S < mpf(1) / 40)

# Monte Carlo check of the (strengthened) BK step
rng = np.random.default_rng(7)
n = 10
g = Grid(n + 2)
P = enumerate_saws(n, g)
for q in (0.6, 0.7, 0.8):
    T = 4000
    cnt = np.zeros(5)
    hn = 0
    for _ in range(T):
        op = (rng.random(g.L * g.L) < q)
        closed_on = (~op).astype(np.int64)[P].sum(1)
        mclosed = closed_on.min()                     # min # closed sites over SAW_n  (M_n = n+1-mclosed in {0,1})
        for m in range(1, 5):
            cnt[m] += (mclosed >= m)
        # H_n: BFS over open sites from 0 within |x|_1 <= n
        reach = False
        if op[g.idx(0, 0)]:
            seen = {(0, 0)}
            dq = deque([(0, 0)])
            while dq:
                a = dq.popleft()
                if abs(a[0]) + abs(a[1]) == n:
                    reach = True
                    break
                for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    b = (a[0] + d[0], a[1] + d[1])
                    if b not in seen and abs(b[0]) + abs(b[1]) <= n and op[g.idx(*b)]:
                        seen.add(b)
                        dq.append(b)
        hn += (not reach)
    pH = hn / T
    print(f"q = {q}: P(H_n) ~ {pH:.4f}; m: P(M_n <= n+1-m) vs P(H_n)^(m-1):",
          "; ".join(f"m={m}: {cnt[m] / T:.4f} <= {pH ** (m - 1):.4f}" for m in range(2, 5)))
