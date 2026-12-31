"""Curated by Paata Ivanisvili
Independent checks for the audit of the unconditional near pairs text:
 (1) the constants of (2b), Step 1;
 (2) Lemma G for two and three intervals (Martin functions from the linear system of the periods);
 (3) Lemma 3 (second order effect) for many small pieces;
 (4) Lemma 1(a) far part: u_T <= C f' beyond distance r."""
from mpmath import mp, mpf, sqrt, log, pi, quad, matrix, lu_solve, atan
mp.dps = 30

r = mpf(1)/1000
a0 = (-1+sqrt(1+4*mpf('.47')**2))/2
x = mpf(1)/2+a0
c = mpf(1)/2+r
X = x/sqrt(x*x-c*c)
print('a0 =', a0, ' (1+2r)X =', (1+2*r)*X, ' 2x_c-2q >=', 1+2*mpf('.24')-2*mpf('.001'))
a1 = a0+mpf('.0005')
print('sqrt(a1(1+a1)) =', sqrt(a1*(1+a1)), ' |J_a1| =', 1+2*a1)
print('margin in xi for (2.2): X value at 1/2+a0-.004:', (1+2*r)*(x-mpf('.004'))/sqrt((x-mpf('.004'))**2-c*c))


def martin(S, npt=60):
    """S = list of (a,b) sorted. Returns function u(i, x) and max u. theta' = P/sqrt(prod(z-a)(z-b)), P monic deg n,
    n conditions int_{S_i} = 0. Gauss-Chebyshev in x = mid + half*cos(s)."""
    n = len(S)
    def w_other(i, y):
        v = mpf(1)
        for j, (a, b) in enumerate(S):
            if j != i:
                v *= sqrt(abs((y-a)*(y-b)))
        return v
    nodes = [mp.cos((2*k-1)*pi/(2*npt)) for k in range(1, npt+1)]
    A = matrix(n, n); B = matrix(n, 1)
    for i, (a, b) in enumerate(S):
        m, h = (a+b)/2, (b-a)/2
        for k in nodes:
            y = m+h*k
            w = 1/w_other(i, y)
            for j in range(n):
                A[i, j] += w*y**j
            B[i] -= w*y**n
    co = lu_solve(A, B)
    def P(y):
        s = mpf(1)*y**n
        for j in range(n):
            s += co[j]*y**j
        return s
    def u(i, y):
        a, b = S[i]
        m, h = (a+b)/2, (b-a)/2
        # integrate from the nearer end
        th = mp.acos((y-m)/h)
        g = lambda s: P(m+h*mp.cos(s))/w_other(i, m+h*mp.cos(s))
        if th <= pi/2:
            return abs(quad(g, [0, th]))
        return abs(quad(g, [th, pi]))
    return u


def maxu(S, npt=60, grid=60):
    u = martin(S, npt)
    best = 0
    for i, (a, b) in enumerate(S):
        m, h = (a+b)/2, (b-a)/2
        vals = [(u(i, m+h*mp.cos(pi*k/grid)), k) for k in range(1, grid)]
        v, k = max(vals)
        lo, hi = m+h*mp.cos(pi*(k+1)/grid), m+h*mp.cos(pi*(k-1)/grid)
        for _ in range(40):
            z1, z2 = lo+(hi-lo)*mpf('.382'), lo+(hi-lo)*mpf('.618')
            if u(i, z1) < u(i, z2): lo = z1
            else: hi = z2
        best = max(best, u(i, (lo+hi)/2))
    return best


if __name__ == '__main__':
    # check: one interval
    print('one interval:', maxu([(mpf(-1), mpf(1))]))
    print('Lemma G: l1, l, g, d, bound, ratio')
    for l1, l in [(1, 1), (1, mpf('.3')), (1, mpf('.05')), (3, 1)]:
        for g in ['1e-1', '1e-2', '1e-4', '1']:
            g = mpf(g)
            S = [(-mpf(l1), mpf(0)), (g, g+mpf(l))]
            npt = 60 if g > mpf('1e-3') else 400
            d = l1+l-2*maxu(S, npt, 30)
            bd = mpf(l)/log(2+l/g)/40
            print(l1, mp.nstr(l, 3), mp.nstr(g, 3), mp.nstr(d, 6), mp.nstr(bd, 6), mp.nstr(d/bd, 5))
