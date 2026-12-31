# Curated by Paata Ivanisvili
# cross check of martin.py with adaptive high precision quadrature (mpmath)
from mpmath import mp, mpf, quad, matrix, lu_solve, sqrt, pi, linspace
from martin import Martin
mp.dps = 30
def m_mp(c):
    N = len(c); c = [(mpf(a), mpf(b)) for a, b in c]
    def rest(x, i):
        g = mpf(1)
        for j, (a, b) in enumerate(c):
            if j != i: g /= sqrt(abs((x-a)*(x-b)))
        return g
    def I(i, f, lo=0, hi=1):
        a, b = c[i]; L = b-a
        # x = a + L sin^2(phi)
        from mpmath import sin, cos
        brk = [lo*pi/2] + [t*pi/2 for t in (mpf('1e-8'), mpf('1e-6'), mpf('1e-4'), mpf('1e-2'), mpf('.5'), 1-mpf('1e-2'), 1-mpf('1e-4'), 1-mpf('1e-6'), 1-mpf('1e-8')) if lo < t < hi] + [hi*pi/2]
        return quad(lambda ph: 2*f(a+L*sin(ph)**2)*rest(a+L*sin(ph)**2, i), brk)
    A = matrix(N, N); r = matrix(N, 1)
    for i in range(N):
        for j in range(N): A[i, j] = I(i, lambda x: x**j)
        r[i] = -I(i, lambda x: x**N)
    p = lu_solve(A, r)
    P = lambda x: x**N+sum(p[j]*x**j for j in range(N))
    out = []
    for i in range(N):
        lo, hi = mpf(0), mpf(1)
        from mpmath import sin
        a, b = c[i]; s0 = P(a)
        for _ in range(60):
            mid = (lo+hi)/2
            if P(a+(b-a)*sin(mid*pi/2)**2)*s0 > 0: lo = mid
            else: hi = mid
        out.append(abs(I(i, P, 0, lo)))
    return out
for c in ([(0, .3), (.3001, 1.0001)], [(0, .05), (.05+1e-6, .1), (.1+1e-5, 1)], [(0, .5), (.5+1e-7, 1+1e-7)]):
    print([float(v) for v in m_mp(c)], Martin(c).heights())
