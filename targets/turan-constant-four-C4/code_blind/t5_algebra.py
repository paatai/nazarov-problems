# Curated by Paata Ivanisvili
# Exact check (sympy) of the factorisation used for S1 and numerical check of the quadratic form used for S3/S4.
import sympy as sp, random
from mpmath import mp, mpf, matrix, quad, pi, sin, inf, eigsy, eig, diag
x, lam, kap = sp.symbols('x lambda kappa')
c = sp.cos(x/2)
def A(N, g): return 4*c**2*(sp.diff(g, x, 2) + kap**2*g) - N*(N-1)*g
for N in (1, 2, 3):
    g = sp.exp(sp.I*lam*x)*c**(-(N-1))
    for j in range(N, 0, -1): g = A(j, g)
    lhs = sp.simplify(sp.expand(g*c**(-(N+1))/4**N*sp.exp(-sp.I*lam*x)).rewrite(sp.exp))
    rhs = sp.prod([-(lam - sp.Rational(2*j-N+1, 2))**2 + kap**2 for j in range(N)])
    d = sp.simplify(sp.together(lhs - rhs))
    print('N', N, 'L_kappa factorisation, difference =', sp.simplify(d))
mp.dps = 30; random.seed(4)
worst = 0; inside = 0
for tr in range(40):
    n = random.randint(2, 6); N2 = n//2; N1 = n-N2; eps = mpf(random.uniform(0.05, 0.95))
    r = [mp.exp(mpf(random.uniform(-2, 2))) for _ in range(n)]; tau = [random.randint(0, 1) for _ in range(n)]
    qp = [mp.fprod(r[i]-r[k] for k in range(n) if k != i) for i in range(n)]
    G = matrix(N2, N2); B1 = matrix(N2, N2)
    for k in range(N2):
        for l in range(N2):
            G[k, l] = sum(r[i]**(eps+k+l)/qp[i] for i in range(n)); B1[k, l] = sum(r[i]**(eps+k+l)/qp[i] for i in range(n) if tau[i])
            I = (-1)**n*sin(pi*eps)/pi*quad(lambda s: mp.exp(s)**(eps+1)*(-mp.exp(s))**(k+l)/mp.fprod(mp.exp(s)+a for a in r), list(range(-100, 1100, 50)) if eps > 0.9 else list(range(-600, 640, 40)))
            worst = max(worst, abs(I-G[k, l])/abs(G[k, l]))
    assert min(eigsy((-1)**n*G, eigvals_only=True)) > 0
    mu = [G[0,0]**-1*B1[0,0]] if N2 == 1 else eig(G**-1*B1, left=False, right=False)
    for z in mu:
        assert abs(mp.im(z)) < 1e-12*(1+abs(z))
        if 1e-12 < mp.re(z) < 1-1e-12: inside += 1
print('relative error of the integral formula for G:', mp.nstr(worst, 3), ' eigenvalues mu in (0,1):', inside)
