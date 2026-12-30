# Curated by Paata Ivanisvili
"""Proposition 14.1 (fourth cumulant, 28.223 n): (i) the scalar inequality behind D+2S3+V<=.48, by exact root counting;
(ii) an own dual certificate for the moment problem, found by an SDP solver and then verified in exact rational arithmetic."""
import sys, os
os.environ["OMP_NUM_THREADS"] = "1"
from fractions import Fraction as Fr
import numpy as np
import cvxpy as cp
from flint import fmpq_poly, fmpq, fmpz_poly

# ---------- (i) ----------
rows = [(3020, 60, 50, 70, 35), (22924, 80, 50, 70, 20), (11917, 80, 50, 85, 20), (5800, 100, 50, 85, 10)]
q = lambda x: fmpq(Fr(x).numerator, Fr(x).denominator)
X = fmpq_poly([0, 1])
one = fmpq_poly([1])
t = X - 1
P70, P85 = one + t * q(Fr(7, 10)), one + t * q(Fr(85, 100))


def piece(mid):
    """numerator polynomial of .48+1.60967 t - x^2t^2 + sum lambda Q, times x (1+.7t)(1+.85t), valid on the piece containing mid"""
    tot = (fmpq_poly([q(Fr("0.48"))]) + t * q(Fr("1.60967")) - X * X * t * t) * X * P70 * P85
    for lam, b, a, c, k in rows:
        lam, b, a, c, k = Fr(lam, 10 ** 4), Fr(b, 100), Fr(a, 100), Fr(c, 100), Fr(k, 100)
        on = mid > b
        H = t * q(a) - fmpq_poly([q((1 - b) ** 2 / 2)])
        # F = int_0^x w^2,  w = a x + x (x-b)_+
        F = X ** 3 * q(a * a / 3)
        if on:
            H = H + (X - q(b)) ** 2 * q(Fr(1, 2))
            # w^2 - a^2x^2 = x^2[(x-b)^2 + 2a(x-b)];   integrate from b to x
            integrand = X * X * ((X - q(b)) ** 2 + (X - q(b)) * q(2 * a))
            prim = integrand.integral()
            F = F + prim - prim(q(b))
        K = k + a
        other = P85 if c == Fr(7, 10) else P70
        den = P70 if c == Fr(7, 10) else P85
        N = H - t * q(K)
        # lambda * x*den*other * [2H^2 - 2 N^2/den - F/x]
        tot = tot + q(lam) * (2 * H * H * X * den * other - 2 * N * N * X * other - F * den * other)
    return tot


def sturm_count(p, a, b):
    """number of distinct real roots of p in (a,b]; b=None means +infinity"""
    seq = [p, p.derivative()]
    while seq[-1].degree() > 0:
        r = seq[-2] % seq[-1]
        if r.degree() < 0 or r == 0:
            break
        seq.append(-r)
    def var(x):
        s = []
        for f in seq:
            if x is None:
                v = f[f.degree()]
            else:
                v = f(q(x))
            if v != 0:
                s.append(1 if v > 0 else -1)
        return sum(1 for i in range(len(s) - 1) if s[i] != s[i + 1])
    return var(a) - var(b)


iv = [(Fr(0), Fr(6, 10)), (Fr(6, 10), Fr(8, 10)), (Fr(8, 10), Fr(1)), (Fr(1), None)]
for a, b in iv:
    mid = (a + b) / 2 if b is not None else Fr(3, 2)
    p = piece(mid)
    if a == 0:                       # factor x (the bracket is finite at 0)
        while p[0] == 0:
            p = fmpq_poly([p[i] for i in range(1, p.degree() + 1)])
    cnt = sturm_count(p, a, b)
    assert p(q(a)) > 0 and cnt == 0 and p(q(mid)) > 0, (a, b, cnt)
print("(i) scalar inequality: no root on the four intervals, positive; degree", p.degree())

# ---------- (ii) ----------
names = ["m20", "m11", "m02", "m30", "m21", "m12", "m03", "m40", "m31", "m22", "m13", "m04", "z2"]
idx = {s: i for i, s in enumerate(names)}
nv = len(names)


def lin(const=0, **kw):
    v = [Fr(0)] * (nv + 1)
    v[nv] = Fr(const)
    for s, c in kw.items():
        v[idx[s]] += Fr(c)
    return v


def mom(i, j):
    if i + j == 0:
        return lin(1)
    if i + j == 1:
        return lin(0)
    return lin(0, **{"m%d%d" % (i, j): 1})


mons = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]
Hm = [[mom(a[0] + b[0], a[1] + b[1]) for b in mons] for a in mons]
Am = [[lin(Fr(1, 3), m20=Fr(1, 3) - 2), lin(0, m20=1, m11=-3)], [lin(0, m20=1, m11=-3), lin(0, m11=1, m02=-3)]]
Bm = [[lin(0, z2=1), lin(0, m11=1)], [lin(0, m11=1), lin(1)]]
Cm = [[lin(0, m11=1, m02=-3), lin(0, m12=1, m03=-3)], [lin(0, m12=1, m03=-3), lin(0, m13=Fr(4, 3), m04=-Fr(10, 3), z2=Fr(2, 9))]]
s1 = [[lin(Fr("0.48"), m40=-1, m30=-2, m20=-1)]]


def R(l):
    # (1+6V+4S+D)/5 + l(1+3V+S)/2 + l^2(1+V)/3 - 2((1+l)^2 V+(1+l)S)
    return [[lin(Fr(1, 5) + Fr(l, 2) + Fr(l * l, 3), m20=Fr(6, 5) + Fr(3 * l, 2) + Fr(l * l, 3) - 2 * (1 + l) ** 2, m30=Fr(4, 5) + Fr(l, 2) - 2 * (1 + l), m40=Fr(1, 5))]]


blocks = [Hm, Am, Bm, Cm, s1, R(1), R(2)]
k, c = Fr("0.23"), Fr("0.06")
g = 2 * k * c / (k + 2 * (1 + k) * c)
den = k + 2 * (1 + k) * c
gp = 2 * k * k / den ** 2                 # derivative of 2kt/(k+2(1+k)t)
obj = lin(Fr(16, 3) * c * c * gp, m20=1, m11=2 - Fr(16, 3) * (g + c * gp), m02=1, m21=2, m12=2, m22=1 + k, z2=-(1 + k))

u = cp.Variable(nv)
cons, duals = [], []
for M in blocks:
    n = len(M)
    E = cp.bmat([[sum(float(M[i][j][r]) * u[r] for r in range(nv)) + float(M[i][j][nv]) for j in range(n)] for i in range(n)])
    Y = cp.Variable((n, n), symmetric=True)
    con = (E - Y == 0)
    cons += [con, Y >> 0]
    duals.append(cons[-1])
cons += [u <= 1, u >= -1]
prob = cp.Problem(cp.Maximize(sum(float(obj[r]) * u[r] for r in range(nv)) + float(obj[nv])), cons)
prob.solve(solver=cp.CLARABEL)
print("(ii) SDP optimum J* =", prob.value, " 72 J* =", 72 * prob.value)
print("     moments:", dict(zip(names, np.round(u.value, 5))))
# exact verification: Y_j = L L^T with rational L
tot = [Fr(x) for x in obj]
for M, dcon in zip(blocks, duals):
    n = len(M)
    Z = np.array(dcon.dual_value).reshape(n, n)
    Z = (Z + Z.T) / 2
    w, V = np.linalg.eigh(Z)
    Lf = V @ np.diag(np.sqrt(np.clip(w, 0, None)))
    L = [[Fr(round(Lf[i, j] * 10 ** 9), 10 ** 9) for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):
            yij = sum(L[i][r] * L[j][r] for r in range(n))
            for r in range(nv + 1):
                tot[r] += yij * M[i][j][r]
bound = tot[nv] + sum(abs(v) for v in tot[:nv])
print("     certified: J <=", float(bound), " residual", float(sum(abs(v) for v in tot[:nv])), " 72J <=", float(72 * bound))
assert 72 * bound < Fr("28.223")
print("     so ||kappa_4||^2 <= 72 J n < 28.223 n: reproduced with an own certificate")
print("     text value 72*12280503740131517070967/31329e18 =", float(72 * Fr(12280503740131517070967, 31329 * 10 ** 18)))
