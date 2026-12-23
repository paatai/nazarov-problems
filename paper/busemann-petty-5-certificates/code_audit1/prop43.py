# Curated by Paata Ivanisvili
# Paper audit 1, Proposition 4.3: the explicit certificate near the ball of the printed proof for several n.  Condition (S): verify.cpp (interval arithmetic).
# Condition (P'): own ball arithmetic (200 bits) for the whole box N at once, with the numbers zeta, N, theta = (n-1) zeta + eps of the proof; delta = 2^-k is the first one that works.
# Usage: python3 prop43.py DIRECTORY_WITH_verify
import sys, subprocess, numpy as np
from fractions import Fraction as F
from flint import arb, ctx
ctx.prec = 200; D = sys.argv[1]
def nu(n, l):
    v = F(1)
    for j in range(2, l + 1, 2): v *= -F(j - 1, n + j - 3)
    return v
class J:                                       # second order jets in (rho, c): value, d_rho, d_c, d_rho^2, d_rho d_c, d_c^2
    def __init__(s, *a): s.a = list(a) + [arb(0)]*(6 - len(a))
    def __add__(s, o): o = o if isinstance(o, J) else J(arb(o)); return J(*[x + y for x, y in zip(s.a, o.a)])
    __radd__ = __add__
    def __mul__(s, o):
        o = o if isinstance(o, J) else J(arb(o)); a, b = s.a, o.a
        return J(a[0]*b[0], a[1]*b[0] + a[0]*b[1], a[2]*b[0] + a[0]*b[2], a[3]*b[0] + 2*a[1]*b[1] + a[0]*b[3], a[4]*b[0] + a[1]*b[2] + a[2]*b[1] + a[0]*b[4], a[5]*b[0] + 2*a[2]*b[2] + a[0]*b[5])
    __rmul__ = __mul__
def power(x, k): return J(x**k, k*x**(k - 1), arb(0), k*(k - 1)*x**(k - 2))
def near(n, a, T0, T1, s, t, ze, dl):          # all statements of (P') on N, as one box
    x, DD, c = arb(1, dl), arb(arb(dl)/2, arb(dl)/2), 1 + arb(arb(dl)/2, arb(dl)/2); b = c*(1 - DD)/x; g = [x**k - 1 for k in a]; dg = [k*x**k for k in a]; R = range(4); Z = ze*ze; eta = arb(9)/10
    P1 = sum((T1[i][j]*dg[i]*dg[j] for i in R for j in R), arb(0)) + ze*(DD - (1 - DD)); P2 = -2*b*sum((t[i]*dg[i] for i in R), arb(0)) + ze*(1 - DD); th = (n - 1)*ze + ze*ze/4
    dP = (2*sum((s[i]*g[i] for i in R), arb(0)) + 2*eta*(b - 1) - (c - 1))*(-c/x) + (n - 1)*ze
    if not (P1 + (P2 + th)**2/(4*Z*b*b) < 0 and dP < th): return False
    G = [power(x, k) + J(arb(-1)) for k in a]; C = J(c, arb(0), arb(1)); B = C*power(x, -1) + J(arb(-1)); f = C + J(arb(-1)); m1 = arb(6)/(5*(n - 1))
    H = sum((G[i]*G[j]*T0[i][j] for i in R for j in R), J(arb(0))) + 2*(B*sum((G[i]*s[i] for i in R), J(arb(0)))) + eta*(B*B) + (-m1)*(f*G[0]) + (-1)*(f*B); h = H.a
    return h[3] < 0 and h[5] < 0 and h[3]*h[5] - h[4]*h[4] > 0
for n, a2, a3 in ((3, 1, -1), (3, -2, 6), (4, -3, 9), (5, -3, 12), (6, 1, 2), (9, -7, 22), (13, 6, 21), (30, 3, -4)):
    a = [n - 1, n + 2, a2, a3]; q = sum(k*k for k in a); m = lambda l: (n - 1)*nu(n, l); ze = F(1)
    form = lambda l: (1 + 2*m(l) + F(9, 10)*m(l)**2) + ze*l*(l + n - 2)*(F(1, 2) + n*m(l) - ze*m(l)**2)
    L = next(l for l in range(4, 4000, 2) if F(1, 2) - n*abs(m(l)) - m(l)**2 > 0)          # from L on the second bracket is positive for all zeta <= 1
    while not all(form(l) > 0 for l in range(4, L + 1, 2)): ze /= 2
    A = np.array(a, float); PP = np.eye(4) - np.outer(A, A)/q; z = float(ze); e = np.array([1, 0, 0, 0.]); s = A/q; t = n*z/2*A/q
    def M(l, N): v = float(nu(n, l)); la = l*(l + n - 2); return np.outer(A, A)/q**2 + N*PP + la*(z/2*np.outer(A, A)/q**2 + PP) + v*(np.outer(e, s) + np.outer(s, e)) + la*v*(np.outer(e, t) + np.outer(t, e)) + (.9*v*v - z*z*la*v*v)*np.outer(e, e)
    N = 1
    while min(np.linalg.eigvalsh(M(l, N))[0] for l in range(4, 401, 2)) <= 0 or np.linalg.eigvalsh(np.delete(np.delete(M(2, N), 1, 0), 1, 1))[0] <= 0: N *= 2
    N *= 2; T0 = [[F(a[i]*a[j], q*q) + N*(F(int(i == j)) - F(a[i]*a[j], q)) for j in range(4)] for i in range(4)]; T1 = [[ze/2*F(a[i]*a[j], q*q) + F(int(i == j)) - F(a[i]*a[j], q) for j in range(4)] for i in range(4)]
    S = [F(k, q) for k in a]; T = [n*ze/2*F(k, q) for k in a]; f = lambda x: ' '.join(repr(float(y)) for y in x); fl = lambda W: [w for r in W for w in r]
    txt = '%d 4 1 0 0 1\n1.0 1.001 0.999 1.001\n%d %d %d %d\n%s\n%s\n%s\n%s\n%s\n1 1 %r\n' % ((n, *a, f(fl(T0)), f(fl(T1)), f(S), f(T), f([F(9, 10), ze*ze, 0, 0, F(6, 5*(n - 1)), 1]), z)); o = subprocess.run([D + '/verify'], input=txt, capture_output=True, text=True).stdout
    okS = not any(w in o for w in ('l=', 'tail fails', 'structure fails')); r = lambda x: arb(x.numerator)/x.denominator; k = 4
    while not near(n, a, [[r(x) for x in w] for w in T0], [[r(x) for x in w] for w in T1], [r(x) for x in S], [r(x) for x in T], r(ze), 2.**-k) and k < 60: k += 1
    print('n = %2d, (a_2,a_3) = (%d,%d): zeta = 1/%d, N = %d, theta = (n-1) zeta + zeta^2/4: (S) %s, (P\') proved on N with delta = 2^-%d' % (n, a2, a3, 1/z, N, okS, k))
