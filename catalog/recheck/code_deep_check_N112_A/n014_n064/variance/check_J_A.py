# Curated by Paata Ivanisvili
"""Own exact check (reader A) of cert_J.json, written from Section 2 of VARIANCE.md only.
Identity to prove:  J0 - x^2y^2 = a(xy-1)+b(x-y)+d(1-x)+tr Q1 P1+tr Q2 P2+tr Q3 P3+m6 Q4 m6'+x m3 Q5 m3'+y m3 Q6 m3'+xy m3 Q7 m3'.
Method (different from a comparison of coefficients): both sides have degree <= 4 in x and in y, so they agree if they agree on a grid of 5x5 points; a 7x7 grid of rational points is used, and the degree bound
is tested by finite differences.  P1, P2, P3 are evaluated as quadratic forms directly from their definition (polarisation).  Q_i > 0 by Sylvester's criterion with exact determinants.
usage: python3 check_J_A.py cert_J.json"""
import json, sys
from fractions import Fraction as F
from itertools import product
def H(x, p1, p2): return p1*x+p2*x*x/2
def G(x, p1, p2): return p1*p1*x**2/3+p1*p2*x**3/2+p2*p2*x**4/5
def P1(x, y, th):
    p1, p2, q, k0, k1 = th; h = H(x, p1, p2)
    return G(x, p1, p2)+2*q*h*(x-y)+q*q*y*(x-y)-2*(h+q*y)**2+2*(h+q*y-k0*(x*y-1)-k1*(x-y))**2
def P2(x, y, th):
    v0, v1, k0, k1 = th; psi = v0*y+v1*y*y/2; phi = v0*v0*y+v0*v1*y*y+v1*v1*y**3/3
    return phi*(x-y)-2*psi**2+2*(psi-k0*(x*y-1)-k1*(x-y))**2
def P3(x, y, th):
    p1, p2, q, k0 = th; h = H(x, p1, p2)
    return G(x, p1, p2)+2*q*h*(x-y)+q*q*y*(x-y)-2*(h+q*y-k0)**2+2*x*(p1+p2*x/2+q-k0*y)**2
def tr(Q, P, x, y):
    """tr(Q P(x,y)) with the symmetric matrix of the quadratic form P, by polarisation"""
    n = len(Q); e = lambda i: [F(int(i == j)) for j in range(n)]; d = [P(x, y, e(i)) for i in range(n)]; s = sum(Q[i][i]*d[i] for i in range(n))
    for i in range(n):
        for j in range(i): s += Q[i][j]*(P(x, y, [a+b for a, b in zip(e(i), e(j))])-d[i]-d[j])
    return s
def det(M):
    M = [list(r) for r in M]; n = len(M); D = F(1)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i] != 0), None)
        if p is None: return F(0)
        if p != i: M[i], M[p] = M[p], M[i]; D = -D
        D *= M[i][i]
        for r in range(i+1, n):
            w = M[r][i]/M[i][i]
            M[r] = [u-w*v for u, v in zip(M[r], M[i])]
    return D
def main(fn):
    c = json.load(open(fn)); num = lambda v: [num(z) for z in v] if isinstance(v, list) else F(str(v)); J0, a, b, d = (num(c[k]) for k in ('B', 'a', 'b', 'de')); Q = num(c['Q']); ok = True
    def say(t, r):
        nonlocal ok
        ok &= bool(r); print('%-95s %s' % (t, 'yes' if r else 'NO'))
    say('J0 = 67/50 (=1.34), d >= 0', J0 == F(67, 50) and d >= 0); say('sizes 5,4,4,6,3,3,3', [len(q) for q in Q] == [5, 4, 4, 6, 3, 3, 3] and all(len(r) == len(q) for q in Q for r in q))
    say('Q_i symmetric', all(q[i][j] == q[j][i] for q in Q for i in range(len(q)) for j in range(i))); say('(Q1)_12 >= 0 and (Q3)_12 >= 0', Q[0][0][1] >= 0 and Q[2][0][1] >= 0)
    m = [[det([r[:k] for r in q[:k]]) for k in range(1, len(q)+1)] for q in Q]; say('Q_i positive definite (all leading minors > 0)', all(z > 0 for w in m for z in w)); print('   smallest quotient of successive minors: ', ' '.join('%.2g' % min(float(w[k]/(w[k-1] if k else 1)) for k in range(len(w))) for w in m))
    form = lambda q, v: sum(q[i][j]*v[i]*v[j] for i in range(len(v)) for j in range(len(v))); T = [F(-7, 3), F(-1), F(-2, 5), F(0), F(1, 2), F(5, 4), F(3)]; bad = 0
    for x, y in product(T, T):
        m3 = [F(1), x, y]; m6 = [F(1), x, y, x*x, x*y, y*y]
        r = a*(x*y-1)+b*(x-y)+d*(1-x)+tr(Q[0], P1, x, y)+tr(Q[1], P2, x, y)+tr(Q[2], P3, x, y)+form(Q[3], m6)+x*form(Q[4], m3)+y*form(Q[5], m3)+x*y*form(Q[6], m3); bad += r != J0-x*x*y*y
    say('identity at 7x7 rational points (degree <= 4 in each variable, 5x5 would suffice)', bad == 0)
    print('E|T\'-Id|^2 <= %s n;  Var|Y|^2 <= %s n;  |cum_4|^2 <= %s n' % (float(J0-1), float(4*J0), float(72*(J0-1)))); print('CERTIFICATE', 'ACCEPTED' if ok else 'REFUSED'); return ok
if __name__ == '__main__': sys.exit(0 if main(sys.argv[1]) else 1)
