# Curated by Paata Ivanisvili
"""Third reading of the proof of Theorem 2 for n = 4 on the sheet N113 (floating point, evidence only): each formula (13)-(17) is evaluated for bodies of R^4 with the symmetry O(3), in isotropic
position with E rho^3 = 1, with the numbers of the tables read from the sheet (stdin: output of sheet_tables.py).  Also random laws and random Z for Steps 1(d), 4 and 5."""
import sys, numpy as np
sys.path.insert(0, '../code_audit_A')
from attack import Body, randprofile, gl
from math import pi, sqrt, log, exp
rng = np.random.default_rng(4); TAB = [list(map(float, l.split())) for l in sys.stdin]; B = 3 * pi / 8 * sqrt(8 / 5); bad = []; low = {}
def ok(name, slack, tol=1e-6):
    low[name] = min(low.get(name, 9e9), slack)
    if slack < -tol: bad.append((name, slack))
def Wf(r): 
    w = lambda x: sqrt(r) * (np.sqrt(x * (x + r)) - r * np.arcsinh(np.sqrt(x / r))); return lambda x: w(x) - w(1.0)
def check(x, W, row, body=None):
    """x, W: atoms and weights of the law of rho; body = (V, Zvals, Zweights)"""
    E = lambda f: np.sum(W * f); R1, R2, m, b1, g1, Nb, b2, g2, v, c, c0, b3, g3, A1, C1, A, C, k, k0, d, d0, m0, be, ga = row
    r = sqrt(R1); w = Wf(r); a = sqrt(r / (1 + r)); U = lambda c, c0: (x ** 3 - 1) ** 2 / 25 + 16 / 225 * (x ** 3 - 1 - c * (x ** 6 - 1) - c0) ** 2; N = a / 3 * (x ** 3 - 1) - w(x)
    ok('E rho^4 <= m', m - E(x ** 4)); ok('0 <= -E W', -E(w(x))); ok('-E W <= Nbar', Nb + E(w(x))); ok('E U_c <= v', v - E(U(c, c0))); z = B * min(1, m / sqrt(2 * R1)); T = .75 * log(m) + A1 + C1 * v; tau = T / (exp(T) - 1)
    F = tau * (24 * w(x) ** 2 - 24 * Nb * N - 16 * (w(x) - k * (x ** 6 - 1) - k0) ** 2) - .75 * (x ** 4 / m0 - 1 + log(m0)) - A - C * U(d, d0) - be * (x ** 3 - 1) + ga * (2 * R1 * x ** 4 - x ** 6)
    ok('E F > 0' if R1 > .5 else 'F >= (x-1)^2/2', E(F) if R1 > .5 else np.min(F - .5 * (x - 1) ** 2))
    if body:
        V, Z, Zw = body; t2 = np.sum(Zw * (Z - 1) ** 2); J = log(np.sum(Zw * Z ** 5)) - 1.25 * log(np.sum(Zw * Z ** 4))
        ok('(14)', V - 1 - 24 * E(w(x) ** 2) + 24 * E(w(x)) ** 2 + 16 * E((w(x) - k * (x ** 6 - 1) - k0) ** 2)); ok('(15) c', E(U(c, c0)) - t2); ok('(15) d', E(U(d, d0)) - t2); ok('Z <= z', z - Z.max())
        ok('J <= A+C var', A + C * t2 - J); ok("J <= A'+C' var", A1 + C1 * t2 - J); ok('Theorem 2', log(V) - .75 * log(E(x ** 4)) - J)
Rs = []
for it in range(120):
    K = Body(randprofile(rng.integers(1, 7)), 4).isotropic(); T, W, x, h = K.grid(); E = lambda f: np.sum(W * f); lam = E(x ** 6) / E(x ** 4); R = lam / 2; Rs.append(R)
    ps, wp = gl(80); psi = (ps + 1) * pi / 4; Zw = wp * pi / 4 * np.sin(psi) ** 2 * 4 / pi; tt, wt = gl(400); Z = np.array([np.sum(wt / 2 * K.rho(np.arccos(np.sin(s) * tt)) ** 3) for s in psi])
    ok('E Z = 1', -abs(np.sum(Zw * Z) - 1), 1e-4); ok('(a) h', min(h.min() - sqrt(R), sqrt(5 * R) - h.max())); ok('(a) rho', min(x.min() - sqrt(R), sqrt(5 * R) - x.max())); ok('(c)', min(B * E(x ** 4) / sqrt(lam) - Z.max(), sqrt(lam) - E(x ** 4), E(x ** 4) - 1)); ok('(d)', .9197 - R)
    V = E(x ** 4 / h); row = [r for r in TAB if r[0] <= R <= r[1]][0]; check(x, W, row, (V, Z, Zw))
print('120 bodies, R in [%.4f, %.4f]' % (min(Rs), max(Rs)))
# random laws with E x^3 = 1, E x^6 = 2 R E x^4 on [sqrt R, sqrt 5R], all cells
n = 0
from scipy.optimize import linprog
for row in TAB:
    for _ in range(25):
        R = rng.uniform(row[0], min(row[1], .9196)); x = np.unique(np.r_[np.sqrt(R), np.sort(rng.uniform(sqrt(R), sqrt(5 * R), 12)), sqrt(5 * R)]); s = linprog(rng.normal(size=len(x)), A_eq=np.vstack([np.ones_like(x), x ** 3, x ** 6 - 2 * R * x ** 4]), b_eq=[1, 1, 0], bounds=(0, None))
        if s.status == 0: check(x, s.x, row); n += 1
print('%d random laws in all cells' % n)
for _ in range(20000):                                                                       # Step 4 (ii): two-point laws are extremal
    z = 1 + rng.random() * .6; k = rng.integers(2, 6); Z = np.r_[rng.random(k), 1.] * z; w = rng.dirichlet(np.ones(k + 1) * rng.choice([.2, 1])); mu = np.sum(w * Z)
    if mu < 1: q = (1 - mu) / (z - mu); w = np.r_[w * (1 - q), q]; Z = np.r_[Z, z]
    else: q = (mu - 1) / mu; w = np.r_[w * (1 - q), q]; Z = np.r_[Z, 0.]
    M = lambda j: np.sum(w * Z ** j); lo, hi = 0., 1 / z
    f = lambda p: p * z ** 4 + (1 - p) * ((1 - p * z) / (1 - p)) ** 4 - M(4)
    for _ in range(60): mid = (lo + hi) / 2; lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    p = lo; z0 = max(0, (1 - p * z) / (1 - p)); J = log(M(5)) - 1.25 * log(M(4)); Jp = log(p * z ** 5 + (1 - p) * z0 ** 5) - 1.25 * log(p * z ** 4 + (1 - p) * z0 ** 4)
    ok('Step 4(ii): J <= J_z(p)', Jp - J, 1e-9); ok('Step 4(ii): w_z(p) <= var', M(2) - 1 - p * (z - 1) ** 2 / (1 - p), 1e-9); ok('Step 4(i)', (1 + 2 * z + 3 * z * z + 4 * z ** 3) / 4 * (M(2) - 1) - J, 1e-12)
print('smallest slack:', ', '.join('%s: %.1e' % kv for kv in low.items())); print('violations:', len(bad), bad[:5])
