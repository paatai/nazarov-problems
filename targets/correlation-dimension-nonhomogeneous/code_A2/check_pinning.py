# Curated by Paata Ivanisvili
# Brute-force check of the machinery of Theorem B (pinning) in a small commensurable example, q=2.
# Phi: x/9, x/27+26/27 (weights .6,.4);  Psi: y/9, y/9+8/9 (weights .5,.5). In base 3 the log-ratios are 2,3 and 2,2.
# Resonant pairs: words u of Phi with A(u)=2*(number of 1's)+3*(number of 2's) even, v of length A(u)/2.
# Doubled resonance: u1=22, u2=111 (ratio 3^-6), v1=111, v2=112. Stopping set: first meeting with value >= 6.
from collections import defaultdict
from fractions import Fraction as F
from scipy.optimize import brentq
import math
q = 2
p = {1: 0.6, 2: 0.4}; a = {1: 2, 2: 3}; t = {1: F(0), 2: F(26, 27)}
pp = {1: 0.5, 2: 0.5}; tp = {1: F(0), 2: F(8, 9)}
tau = brentq(lambda T: sum(p[i] ** q * 3.0 ** (a[i] * T) for i in p) - 1, 0, 2)
taup = brentq(lambda T: sum(pp[j] ** q * 3.0 ** (2 * T) for j in pp) - 1, 0, 2)
P = {i: p[i] ** q * 3.0 ** (a[i] * tau) for i in p}
assert abs(sum(P.values()) - 1) < 1e-12
def f(u):   # f_u(0), exact
    x, s = F(0), F(1)
    for i in u: x += s * t[i]; s *= F(1, 3 ** a[i])
    return x
def g(v):
    x, s = F(0), F(1)
    for j in v: x += s * tp[j]; s *= F(1, 9)
    return x
u1, u2, v1, v2 = (2, 2), (1, 1, 1), (1, 1, 1), (1, 1, 2)
lam = (f(u1) - f(u2)) / (g(v2) - g(v1)); print("lambda_* =", float(lam))
VMAX = 14                                   # truncate the stopping set at value A(u) <= VMAX
stop = []
def rec(u, A):
    if A > VMAX: return
    if A % 2 == 0 and A >= 6 and u: stop.append((u, A)); return
    for i in p: rec(u + (i,), A + a[i])
rec((), 0)
mass = sum(math.prod(P[i] for i in u) for u, A in stop)
print(f"stopping words: {len(stop)}, tilted mass up to value {VMAX}: {mass:.6f} (tends to 1)")
from itertools import product
W = defaultdict(float)
for u, A in stop:
    pu = math.prod(p[i] for i in u); fu = f(u)
    for v in product((1, 2), repeat=A // 2):
        W[(A, fu + lam * g(v))] += pu * 0.5 ** (A // 2)
S = tau + taup
val = sum(w ** q * 3.0 ** (A * S) for (A, _), w in W.items())
T = brentq(lambda T: sum(w ** q * 3.0 ** (A * T) for (A, _), w in W.items()) - 1, 0, 2)
print(f"D(mu)={tau:.6f}, D(mu')={taup:.6f}, sum={S:.6f}; merged sum at T=tau+tau': {val:.6f}; T = {T:.6f} < sum: {T < S}")
# without the coincidence (generic lambda) the sum must equal the tilted mass
W2 = defaultdict(float); lam2 = F(7, 5)
for u, A in stop:
    pu = math.prod(p[i] for i in u); fu = f(u)
    for v in product((1, 2), repeat=A // 2): W2[(A, fu + lam2 * g(v))] += pu * 0.5 ** (A // 2)
print(f"generic lambda=7/5: merged sum = {sum(w ** q * 3.0 ** (A * S) for (A, _), w in W2.items()):.6f} (equals the tilted mass)")
