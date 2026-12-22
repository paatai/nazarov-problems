# Curated by Paata Ivanisvili
"""Certified table for the planar upper bound (PLANAR_UPPER.md, Section 3). Ball arithmetic: python-flint (Arb).

Theorem U (a):  a(S) <= u(lam; rho0, x) = lam*pi - 2*rho0*log(Sigma(lam,x))   if   D(lam,x) = Sigma - 2|x|exp(lam*xh) > 0.
Nodes rho_i = 0.56 + i/100 (i=0..66), x_k = k/40 (k=0..80). T = bilinear interpolation (in rho0 and x) of the printed node values.
For every cell that meets the admissible set  {0.56 <= rho0 <= M, 0 <= x <= sqrt(rho0^2/0.56^2-1)},  M = sqrt(pi^2/4-1),
one number lam is chosen and it is proved in ball arithmetic that
   (1) D(lam, .) > 0 on the admissible part of the cell (D decreases in x: one evaluation),
   (2) u(lam; rho0, x) <= T(rho0,x) + delta on the whole cell
       (u - T is affine in rho0; in x: values at the two ends plus h^2/8 * sup(-second derivative)).
Output: upper_table.txt (node values, rational numbers with 5 decimals), upper_lambda.txt (lam of the cells), planar_upper.out."""
import os, sys, numpy as np
from flint import arb, fmpq, ctx
from scipy.optimize import minimize_scalar, brentq
ctx.prec = 110
HERE = os.path.dirname(os.path.abspath(__file__))
Q = lambda a, b=1: arb(fmpq(a, b))
PI = arb.pi(); MU = Q(56, 100); MST = (PI * PI / 4 - 1).sqrt()
NR, NX = 66, 80

_B = [arb(2), PI / 2]
for k in range(2, 90): _B.append(_B[k - 2] * k / (k + 1))          # int_0^pi sin^(k+1)

def ball(r): return arb(0, r)                                       # [-r, r]

def sigma0(lam, K=60):
    s = arb(0); t = arb(1)
    for k in range(K + 1):
        s += t * _B[k]; t = t * lam / (k + 1)                        # t = lam^(k+1)/(k+1)!
    tail = 2 * t * lam.exp()                                        # B_k <= 2
    return lam * (s + ball(tail.upper()))

def sigma1(lam, x, J=30):
    """2 int_0^x sinh(lam t/sqrt(1+t^2)) dt = 2 sum lam^(2j+1)/(2j+1)! A_j,  A_j = int_1^P (1-p^-2)^j dp, P = sqrt(1+x^2)"""
    P = (1 + x * x).sqrt(); q = x * x / (P * P); A = P - 1; s = lam * A; t = lam; qj = arb(1)
    for j in range(1, J + 1):
        qj = qj * q; A = (2 * j * A - P * qj) / (2 * j - 1); t = t * lam * lam / ((2 * j) * (2 * j + 1)); s += t * A
    t = t * lam * lam / ((2 * J + 2) * (2 * J + 3)); tail = (P - 1) * t * lam.exp()     # A_j <= P-1
    return 2 * (s + ball(tail.upper()))

def sigma(lam, x): return sigma0(lam) + sigma1(lam, x)
def hat(x): return x / (1 + x * x).sqrt()
def D(lam, x): return sigma(lam, x) - 2 * x * (lam * hat(x)).exp()

# floating point versions, only to choose lam and the node values
_Bf = [float(b) for b in _B]
def sigf(l, x):
    s = 0.; t = 1.
    for k in range(50): s += t * _Bf[k]; t *= l / (k + 1)
    P = np.hypot(1, x); q = x * x / P / P; A = P - 1; r = l * A; t = l; qj = 1.
    for j in range(1, 25): qj *= q; A = (2 * j * A - P * qj) / (2 * j - 1); t *= l * l / (2 * j) / (2 * j + 1); r += t * A
    return l * s + 2 * r
def uf(l, r, x): return l * np.pi - 2 * r * np.log(sigf(l, x))
def Df(l, x): return sigf(l, x) - 2 * x * np.exp(l * x / np.hypot(1, x))
def best(r, x):
    """minimum of u over lam under the condition D >= 0.001 (D increases with lam in the range used; checked rigorously later)"""
    l = minimize_scalar(lambda l: uf(l, r, x), bounds=(.3, 3.5), method='bounded', options=dict(xatol=1e-9)).x
    if Df(l, x) < 1e-3: l = brentq(lambda t: Df(t, x) - 1e-3, l, 4.)
    return l, uf(l, r, x)

def main():
    Mf = float(MST); mu = .56; rn = [Q(56 + i, 100) for i in range(NR + 1)]; xn = [Q(k, 40) for k in range(NX + 1)]
    rf = [.56 + .01 * i for i in range(NR + 1)]; xf = [k / 40 for k in range(NX + 1)]
    xmaxf = lambda r: np.sqrt(max(min(r, Mf) ** 2 / mu ** 2 - 1, 0))
    # node values: floating point minimum, 5 decimals; for x beyond the admissible range of the neighbouring cells: constant continuation
    T = np.zeros((NR + 1, NX + 1), dtype=object)
    for i in range(NR + 1):
        klast = int(np.floor(xmaxf(rf[min(i + 1, NR)]) * 40)) + 1
        for k in range(NX + 1): T[i, k] = int(np.ceil(1e5 * best(rf[i], xf[k])[1])) if k <= min(klast, NX) else T[i, k - 1]
    delta = arb(0); worst = None; lamtab = []; cells = 0; minD = None
    for i in range(NR):
        rhi = rn[i + 1] if float(rn[i + 1]) < Mf else MST
        xmax2 = rhi * rhi / (MU * MU) - 1; xm = xmax2.sqrt()
        for k in range(NX):
            if xn[k] > xm: break                                     # certainly outside
            xe = xn[k + 1] if xn[k + 1] < xm else xm                 # right end of the admissible part (if undecided: xm, which is >= the true end up to the ball)
            l = best(.5 * (rf[i] + min(rf[i + 1], Mf)), .5 * (xf[k] + min(xf[k + 1], float(xm))))[0]
            if Df(l, float(xe)) < 5e-4: l = brentq(lambda t: Df(t, float(xe)) - 5e-4, l, 4.)
            ln = int(np.ceil(l * 10000)); lam = Q(ln, 10000)
            d = D(lam, xe); assert d > 0, (i, k, d)
            minD = d if minD is None or d.lower() < minD.lower() else minD
            S = [sigma(lam, xn[k]), sigma(lam, xn[k + 1])]
            curv = 4 * lam * (lam * hat(xn[k + 1])).cosh() / (1 + xn[k] ** 2) ** Q(3, 2) / S[0]           # -(d/dx)^2(-2 rho log Sigma) <= rho*curv
            dc = None
            for a in (0, 1):
                f = max((lam * PI - 2 * rn[i + a] * S[b].log() - Q(int(T[i + a, k + b]), 100000)).upper() for b in (0, 1))
                v = arb(f) + rn[i + a] * curv * Q(1, 1600) / 8
                dc = v if dc is None or v.upper() > dc.upper() else dc
            if dc.upper() > delta.upper(): delta = dc; worst = (rf[i], xf[k])
            lamtab.append((i, k, ln)); cells += 1
    with open(os.path.join(HERE, 'upper_table.txt'), 'w') as f:
        f.write("# Curated by Paata Ivanisvili\n# T(rho_i,x_k): rows rho_i = 0.56+i/100 (i=0..66), columns x_k = k/40 (k=0..80); bilinear interpolation in (rho0,x)\n")
        for i in range(NR + 1): f.write(' '.join('%.5f' % (T[i, k] / 1e5) for k in range(NX + 1)) + '\n')
    with open(os.path.join(HERE, 'upper_lambda.txt'), 'w') as f:
        f.write("# Curated by Paata Ivanisvili\n# i k 10000*lambda: the number lambda used in the cell [rho_i,rho_(i+1)] x [x_k,x_(k+1)]\n")
        for c in lamtab: f.write('%d %d %d\n' % c)
    print("cells", cells, " delta <=", delta.upper().str(6, radius=False), " attained near rho0, x =", worst, " min D >=", minD.lower().str(6, radius=False))
    return delta

if __name__ == '__main__': main()
