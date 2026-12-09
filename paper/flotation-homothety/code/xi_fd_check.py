"""Constructor C: Richardson-type check that the symbolic Xi_theta, Xi_theta_theta, Xi_uu
formulas of constants_C.py are exact (FD error must decay like step^2)."""
import math
import sympy as sp
from mpmath import mp, mpf, findroot, cos, sin, pi

mp.dps = 40
P, P1, P2, S, C, B, E = sp.symbols('P P1 P2 S C B E', real=True)
bth = 1 + B / (P * S)
bu = -1 / (P * S)


def Dth(ex):
    return (sp.diff(ex, P) * P1 * bth + sp.diff(ex, P1) * P2 * bth + sp.diff(ex, S) * C * (bth - 1)
            + sp.diff(ex, C) * (-S * (bth - 1)) + sp.diff(ex, B) * (E - P1 * bth * S))


def Du(ex):
    return (sp.diff(ex, P) * P1 * bu + sp.diff(ex, P1) * P2 * bu + sp.diff(ex, S) * C * bu
            + sp.diff(ex, C) * (-S * bu))


Xi = -1 / (P * S ** 3)
fs = {n: sp.lambdify((P, P1, P2, S, C, B, E), ex, 'mpmath')
      for n, ex in (('t', Dth(Xi)), ('tt', Dth(Dth(Xi))), ('uu', Du(Du(Xi))))}
cs = {4: mpf('0.004'), 6: mpf('-0.003'), 8: mpf('0.002')}


def hf(t, d=0):
    v = mpf(0)
    for k, a in cs.items():
        v += a * k ** d * cos(k * t + d * pi / 2)
    return (1 if d == 0 else 0) + v


def rr(t, d=0):
    return hf(t, d) + hf(t, d + 2)


def bp(th, u):
    g = lambda b: hf(b) * cos(b - th) - hf(b, 1) * sin(b - th) - u
    return findroot(g, th + mp.acos(u))


def Xn(th, u):
    b = bp(th, u)
    return -1 / (rr(b) * sin(b - th) ** 3)


lines = []
for th, u in ((mpf('0.3'), mpf('-0.3')), (mpf('1.1'), mpf('0.1')), (mpf('2.0'), mpf('0.35'))):
    b = bp(th, u)
    Sv, Cv = sin(b - th), cos(b - th)
    args = (rr(b), rr(b, 1), rr(b, 2), Sv, Cv, hf(b, 1) * Cv - hf(b, 2) * Sv, hf(b, 2) * Cv + hf(b, 1) * Sv)
    ex = {n: f(*args) for n, f in fs.items()}
    for hh in (mpf('1e-2'), mpf('5e-3'), mpf('2.5e-3')):
        fd = {'t': (Xn(th + hh, u) - Xn(th - hh, u)) / (2 * hh),
              'tt': (Xn(th + hh, u) - 2 * Xn(th, u) + Xn(th - hh, u)) / hh ** 2,
              'uu': (Xn(th, u + hh) - 2 * Xn(th, u) + Xn(th, u - hh)) / hh ** 2}
        lines.append("theta=%.1f u=%+.2f step=%.4f  err_t=%.3e err_tt=%.3e err_uu=%.3e   (values %.4f %.4f %.4f)"
                     % (th, u, hh, abs(fd['t'] - ex['t']), abs(fd['tt'] - ex['tt']), abs(fd['uu'] - ex['uu']),
                        ex['t'], ex['tt'], ex['uu']))
txt = "\n".join(lines) + "\n(errors must drop by ~4 per halving of the step: formulas exact)\n"
print(txt)
open(__file__.replace('.py', '_output.txt'), 'w').write(txt)
