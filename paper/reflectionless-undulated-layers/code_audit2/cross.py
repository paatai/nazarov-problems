# Curated by Paata Ivanisvili
# T(a) of Section 7: sign change, value T(0), tail coefficient, and the known case m = 2, s = 1.42505... (a = s-1).
from mpmath import *
mp.dps = 20
def k(l, m, s, t):
    c = cos(pi*l/m)
    if l == 0: return sign(1-t)*abs(1-t)**(-s)
    return (1-t*c)*(1-2*t*c+t*t)**(-(s+1)/2)
def T(a, s, m):
    # principal value at 1 in the variable v = |1-tau|; [0,1/2], [1/2,3/2] (PV), [3/2,inf)
    g = lambda t: sum(k(l, m, s, t)+k(l, m, s, -t) for l in range(m))
    g1 = lambda t: sum(k(l, m, s, t) for l in range(1, m))+sum(k(l, m, s, -t) for l in range(m))
    pv = quad(lambda v: v**(-s)*((1-v)**a-(1+v)**a), [0, mpf('0.01'), mpf('0.5')])
    A = quad(lambda t: g(t)*t**a, [0, mpf('0.05'), mpf('0.5')]) + quad(lambda t: g1(t)*t**a, [mpf('0.5'), 1, mpf('1.5')])
    B = quad(lambda x: g(1/x)*x**(-a-2), [0, mpf('0.01'), mpf('0.2'), mpf(2)/3])
    return pv + A + B
if __name__ == '__main__':
    for m, s in [(2, mpf('1.42505')), (2, mpf('1.2')), (2, mpf('1.8')), (3, mpf('1.5')), (4, mpf('1.1')), (7, mpf('1.9'))]:
        c1 = quad(lambda u: (1+u*u)**(-(s+1)/2), [-inf, 0, inf])
        T0 = c1*sum(sin(pi*l/m)**(2-s) for l in range(1, m))
        t = [T(a, s, m) for a in (mpf('1e-6'), s/2, s-mpf('0.05'))]
        a = findroot(lambda a: T(a, s, m), (s*mpf('0.2'), s*mpf('0.6')), solver='anderson', tol=1e-12)
        print(m, nstr(s, 6), 'T(0) formula', nstr(T0, 8), 'num', nstr(t[0], 8), '| T(s/2)', nstr(t[1], 6), '| T(s-0.05)', nstr(t[2], 6), 'tail', nstr(-m*(s-1)/mpf('0.05'), 6), '| zero a =', nstr(a, 8))
