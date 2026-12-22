# Curated by Paata Ivanisvili
# Numerical search for solutions of (1.5) that are NOT symmetric (open question 3 of Section 10.3); evidence only.
# v_+(t) = v(t), v_-(t) = v(-t), t > 0; psi(0) = 0 gives
#   u(x)   =  x + (1/pi) int_0^oo [ v_-'(t) log(1+x/t) - v_+'(t) log|1-x/t| ] dt ,
#  -u(-x)  =  x + (1/pi) int_0^oo [ v_+'(t) log(1+x/t) - v_-'(t) log|1-x/t| ] dt      (x > 0).
# For v -> 0 at both ends, psi(z) = z + beta + o(1) with a real number beta; beta is prescribed (beta = 0: symmetric).
import sys
sys.dont_write_bytecode = True
import numpy as np
from scipy.special import sici
from solve_eq import Solver

p, h = 1.0, float(sys.argv[1]) if len(sys.argv) > 1 else 0.08
Ltarget = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
S = Solver(p, h, 10 ** (-9.0), 17.0)
x, s, N = S.x, S.s, S.N
q = p / 2
a = np.sqrt(2 / 6.0) * np.sin(np.pi * p / 4)
v0 = lambda t: 1 / (1 / (a * t ** q) + 6.0 * np.sinh(t) / t ** p)
g = (v0(np.exp(s + 1e-4)) - v0(np.exp(s - 1e-4))) / 2e-4
for L in [6, 3, 1.5, 1.0, 0.8, 0.7]:
    if L < Ltarget:
        break
    g, l, nr = S.solve(g, np.log(L), +1)
print("symmetric start: L=%.3f residual %.1e" % (np.exp(l), nr))
# the part t < x_min is included with g(s) = g(s_0) exp(q (s - s_0)), s < s_0
M = int(50 / h)
B = N + M
n = np.arange(-(B - 1), B)
with np.errstate(divide="ignore"):
    k1 = np.logaddexp(0, n * h)
    k2 = np.where(n == 0, np.log(h / (2 * np.pi)), np.log(np.abs(np.expm1(np.where(n == 0, 1, n) * h))))
c0 = h * (0.5 + sici(np.pi * n)[0] / np.pi)
idx = np.arange(B)[:, None] - np.arange(B)[None, :] + B - 1
w0 = np.exp(q * h * np.arange(-M, 0))


def fold(k):
    A = k[idx][M:]
    R = A[:, M:].copy()
    R[:, 0] += A[:, :M] @ w0
    return R


K1, K2, C = h / np.pi * fold(k1), h / np.pi * fold(k2), fold(c0)
tot = np.full(N, h)
tot[0] += h * w0.sum()
D = tot[None, :] - C
logL = np.log(Ltarget)


def fields(gp, gm):
    return x + K1 @ gm - K2 @ gp, x + K1 @ gp - K2 @ gm


def side(g):
    V, T = C @ g, D @ g
    up = np.arange(N) > np.argmax(V)
    sn = np.where(up, np.sin(-T), np.sin(V))
    ct = np.where(up, np.cos(T) / np.sin(-T), np.cos(V) / np.sin(V))
    dV = np.where(up[:, None], -D, C)
    return V, sn, ct, dV


def residual(gp, gm, beta):
    up_, um_ = fields(gp, gm)
    Vp, sp, cp, dp = side(gp)
    Vm, sm, cm, dm = side(gm)
    with np.errstate(all="ignore"):
        rp = np.log(sp) + np.log(np.sinh(up_)) + logL - p * s
        rm = np.log(sm) + np.log(np.sinh(um_)) + logL - p * s
    rb = h / np.pi * np.sum((gp - gm) * s) - beta
    return rp, rm, rb, up_, um_, cp, cm, dp, dm, Vp, Vm


gp, gm = g.copy(), g.copy()
for beta in (0.0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5):
    for it in range(40):
        rp, rm, rb, up_, um_, cp, cm, dp, dm, Vp, Vm = residual(gp, gm, beta)
        A = np.zeros((2 * N + 3, 2 * N))
        ch = 1 / np.tanh(up_)
        cg = 1 / np.tanh(um_)
        A[:N, :N] = cp[:, None] * dp - ch[:, None] * K2
        A[:N, N:] = ch[:, None] * K1
        A[N:2 * N, N:] = cm[:, None] * dm - cg[:, None] * K2
        A[N:2 * N, :N] = cg[:, None] * K1
        A[2 * N, :N] = h / np.pi * s
        A[2 * N, N:] = -h / np.pi * s
        A[2 * N + 1, :N] = tot
        A[2 * N + 2, N:] = tot
        b = -np.concatenate([rp, rm, [rb, tot @ gp, tot @ gm]])
        d = np.linalg.lstsq(A, b, rcond=1e-13)[0]
        lam, r0 = 1.0, np.linalg.norm(b)
        while lam > 1e-5:
            q1, q2 = gp + lam * d[:N], gm + lam * d[N:]
            t = residual(q1, q2, beta)
            nr = np.sqrt(np.sum(t[0] ** 2) + np.sum(t[1] ** 2) + t[2] ** 2 + (tot @ q1) ** 2 + (tot @ q2) ** 2)
            if np.isfinite(nr) and nr < (1 - 0.1 * lam) * r0:
                break
            lam /= 2
        if lam <= 1e-5:
            break
        gp, gm = q1, q2
        if nr < 1e-8:
            break
    rp, rm, rb, up_, um_, cp, cm, dp, dm, Vp, Vm = residual(gp, gm, beta)
    j = np.argmin(abs(x - 15))
    w = (x > 1e-6) & (x < 13)
    print("L=%.2f beta=%.2f residual=%.1e (1e-6<x<13: %.1e)  max v on x>0: %.5f, on x<0: %.5f;  u(x)-x at x=15: %.5f, u(-x)+x: %.5f; min u(x)=%.1e, min -u(-x)=%.1e"
          % (Ltarget, beta, np.sqrt(np.sum(rp ** 2) + np.sum(rm ** 2) + rb ** 2), max(np.abs(rp[w]).max(), np.abs(rm[w]).max()), Vp.max(), Vm.max(), up_[j] - x[j], -um_[j] + x[j], up_.min(), um_.min()))
