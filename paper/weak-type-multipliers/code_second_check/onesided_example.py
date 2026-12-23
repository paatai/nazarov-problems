# Curated by Paata Ivanisvili
# Second check of optional addition 1 (one-sided level sets, w = 1 on I_-, w = 3/2 on I_+, <phi> = 2, <psi> = -3).
# Part A: exact rational arithmetic for the function f_1 and for the two one-dimensional functions A_1, B_1.
# Part B: independent of f_1: lower bounds for U_1 by iteration on a lattice (strategies with signs), then the best first
#         step with signs and the best first step with a multiplier in [-1,1].
from fractions import Fraction as F
import numpy as np, math

def f1(p, q):
    a, b = min(p, q), max(p, q)
    if a <= 0: return 1 - (b - a)
    if b <= 1: return (1 - a) * (1 - b)
    return (b - a) * (1 / b - 1)

h = F(1, 24); bad = low = n = 0
for j in range(-48, 145):
    q = j * h; row = [f1(i * h, q) for i in range(-49, 146)]
    for k in range(1, len(row) - 1):
        n += 1; p = (k - 49) * h
        bad += row[k - 1] + row[k + 1] - 2 * row[k] > 0
        low += row[k] < (1 if p + q <= 0 else 0) - abs(q - p)
print(f'A: f_1 on a lattice of step 1/24: {n} second differences in p, violations of concavity: {bad}; violations of the lower bound: {low}')
A1 = lambda s: F(1, 2) * f1(1 + s, F(3)) + F(3, 4) * f1(1 - s, F(3))
B1 = lambda s: F(1, 2) * f1(F(1), 3 + s) + F(3, 4) * f1(F(1), 3 - s)
g = [F(i, 480) for i in range(-480 * 5, 480 * 5 + 1)]
print('A: max A_1 =', max(map(A1, g)), '; max B_1 on the grid = %.8f' % float(max(map(B1, g))), '; -9/16-3 sqrt(6)/8 = %.8f' % (-9 / 16 - 3 * math.sqrt(6) / 8), '; -59/40 =', -59 / 40)
print('A: B_1(0), B_1(1), B_1(2) =', B1(F(0)), B1(F(1)), B1(F(2)))
x = lambda P: (P[1] - P[0], 1 - P[0] - P[1])
P, Q = (F(0), F(7, 2)), (F(2), F(5, 2)); dx, dy = x(P)[0] - x(Q)[0], x(P)[1] - x(Q)[1]
print('A: midpoint', tuple(str((a + b) / 2) for a, b in zip(P, Q)), ' (<phi>,<psi>) =', tuple(str((a + b) / 2) for a, b in zip(x(P), x(Q))), ' multiplier', dy / dx)

N = 8; lo, up = -4, 12; c = np.arange(lo * N, up * N + 1) / N; m = len(c)
p, q = np.meshgrid(c, c, indexing='ij'); U = np.where(p + q <= 0, 1.0, 0.0) - np.abs(q - p)
U = np.where(np.minimum(p, q) <= 0, 1 - np.abs(q - p), U)          # value outside S, attained in the limit
def envelope(row):                                                   # least concave majorant on a lattice line
    st = []
    for i, v in enumerate(row):
        while len(st) > 1 and (row[st[-1]] - row[st[-2]]) * (i - st[-1]) <= (v - row[st[-1]]) * (st[-1] - st[-2]): st.pop()
        st.append(i)
    return np.interp(np.arange(len(row)), st, row[st])
for it in range(400):
    V = np.array([envelope(r) for r in U]); V = np.array([envelope(r) for r in V.T]).T
    if np.max(V - U) < 1e-12: break
    U = V
i0, j0 = int((1 - lo) * N), int((3 - lo) * N)
F1 = np.vectorize(lambda a, b: float(f1(a, b)))(p, q)
inside = (p >= lo + 1) & (q >= lo + 1)
print(f'B: lattice 1/{N}, {it} iterations; max(U_1 - f_1) = {np.max((U - F1)[inside]):.2e}; max(f_1 - U_1) in (0,4)^2 = {np.max((F1 - U)[(p > 0) & (p < 4) & (q > 0) & (q < 4)]):.4f}')
K = 4 * N; best = {True: -9.0, False: -9.0}; arg = {}
for s in range(-K, K + 1):
    for t in range(-K, K + 1):
        if s * t > 0: continue
        v = 0.5 * U[i0 + s, j0 + t] + 0.75 * U[i0 - s, j0 - t]; sign = s * t == 0
        if v > best[sign]: best[sign] = v; arg[sign] = (s / N, t / N)
print('B: best first step with signs: %.6f at' % best[True], arg[True], '; best first step with |eps|<1: %.6f at' % best[False], arg[False])
