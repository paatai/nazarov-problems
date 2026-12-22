# Curated by Paata Ivanisvili
# Hostile audit A, Theorem 3: leading term of M_1 - M_2 at the equator for pairs with EXACTLY equal projections.
# H_2 = e + o_2, H_1 = e_1 + o_1, o_1 = (a+b)/2, o_2 = (b-a)/2, a = y^(2i+1)(al + ...), b = y^(2j+1)(be + ...), general e, R = e(0) != 1;
# e_1 is the even power series for which p_1(y)^(d-1) + p_1(-y)^(d-1) = p_2(y)^(d-1) + p_2(-y)^(d-1) (Newton's method for power series).
# Sections: volume of the slice computed from the meridian (X(y), rho(y)) with y = r t; critical point by the secant method; 50 digits.
# Claim: (M_1 - M_2)/r^(2i+2j) -> -kappa m W0 (R/Q)^(2i+2j+1) (2i+1)(2j+1) al be (c_(i+j) - c_i c_j), W0 = R^(2m-1) B(1/2,m).
from mpmath import mp, mpf, quad, beta, gamma, pi, sqrt, sin, cos, findroot, matrix
from mpmath.calculus.quadrature import GaussLegendre
mp.dps = 50; NS = 64
def mul(u, v):
    w = [mpf(0)]*NS
    for i, x in enumerate(u):
        if x:
            for j in range(NS-i):
                if v[j]: w[i+j] += x*v[j]
    return w
def add(u, v, s=1): return [x+s*y for x, y in zip(u, v)]
def powr(u, n):
    r = [mpf(1)]+[mpf(0)]*(NS-1)
    for _ in range(n): r = mul(r, u)
    return r
def inv(u):
    r = [1/u[0]]
    for n in range(1, NS): r.append(-sum(u[k]*r[n-k] for k in range(1, n+1))/u[0])
    return r
pad = lambda c: [mpf(x) for x in c]+[mpf(0)]*(NS-len(c))
varpi = lambda H: [(1-n)*c for n, c in enumerate(H)]                       # H - yH'
flip = lambda P: [c*(-1)**n for n, c in enumerate(P)]
def even_part_from_projection(e, o2, o1, d):                               # solves (1.3) for e_1
    p2 = varpi(add(e, o2)); rhs = add(powr(p2, d-1), powr(flip(p2), d-1)); w = varpi(o1); P = varpi(e)
    for _ in range(8):
        pl, mi = add(P, w), add(P, w, -1)
        F = add(add(powr(pl, d-1), powr(mi, d-1)), rhs, -1); D = [(d-1)*c for c in add(powr(pl, d-2), powr(mi, d-2))]
        P = add(P, mul(F, inv(D)), -1)
    assert max(abs(c) for c in P[1::2]) < mpf(10)**-40
    return [c/(1-n) if n % 2 == 0 else mpf(0) for n, c in enumerate(P)]
G = [(mpf(x), mpf(w)) for x, w in GaussLegendre(mp).calc_nodes(5, 190)]     # nodes on [-1,1]
def horner(c, y):
    s = mpf(0)
    for x in reversed(c): s = s*y+x
    return s
def Mmax(H, r, d):
    m = mpf(d-2)/2; H1 = [n*c for n, c in enumerate(H)][1:]+[mpf(0)]; H2 = [n*c for n, c in enumerate(H1)][1:]+[mpf(0)]
    p = lambda y: horner(H, y)-y*horner(H1, y); q = lambda y: p(y)+(1-y*y)*horner(H2, y); X = lambda y: y*horner(H, y)+(1-y*y)*horner(H1, y)
    x = r*r; Q = H[0]+2*H[2]; R = H[0]
    Nf = lambda y, tau: x*(1-y*y)*p(y)**2-(1-x)*(tau-X(y))**2
    def F(tau, kind):
        yp = findroot(lambda y: Nf(y, tau), (r*R/Q, r*R/Q*mpf('1.001')), solver='secant', tol=mpf(10)**-90, verify=False)
        ym = findroot(lambda y: Nf(y, tau), (-r*R/Q, -r*R/Q*mpf('1.001')), solver='secant', tol=mpf(10)**-90, verify=False)
        c, h, s = (yp+ym)/2, (yp-ym)/2, mpf(0)
        for g, w in G:
            ph = pi/2*g; sn, cs = sin(ph), cos(ph); y = c+h*sn; val = Nf(y, tau)/cs**2          # smooth and positive
            if kind == 0: s += w*cs**(d-1)*val**m*q(y)
            else: s += w*cs**(d-3)*val**(m-1)*(tau-X(y))*q(y)
        return s*h*pi/2
    tau = findroot(lambda t: F(t, 1), (mpf(0), r/1000), solver='secant', tol=mpf(10)**-70, verify=False)
    return pi**m/gamma(m+1)*x**(mpf(1-d)/2)*F(tau, 0)
def run(d, i, j, al, be, e):
    m = mpf(d-2)/2; c = lambda n: beta(n+mpf(1)/2, m)/beta(mpf(1)/2, m); kap = pi**m/gamma(m+1)
    a = [mpf(0)]*(2*i+1)+[mpf(al), 0, mpf('0.07'), 0, mpf('-0.05')]; b = [mpf(0)]*(2*j+1)+[mpf(be), 0, mpf('-0.06'), 0, mpf('0.04')]
    a, b, e = pad(a), pad(b), pad(e); o1 = [x/2 for x in add(a, b)]; o2 = [x/2 for x in add(b, a, -1)]
    e1 = even_part_from_projection(e, o2, o1, d); H1, H2 = add(e1, o1), add(e, o2); D = add(e1, e, -1)
    lead = next(n for n, t in enumerate(D) if abs(t) > mpf(10)**-40)
    R, Q = e[0], e[0]+2*e[2]; W0 = R**(2*m-1)*beta(mpf(1)/2, m)
    pred = -kap*m*W0*(R/Q)**(2*i+2*j+1)*(2*i+1)*(2*j+1)*al*be*(c(i+j)-c(i)*c(j))
    v = [(Mmax(H1, r, d)-Mmax(H2, r, d))/r**(2*i+2*j) for r in (mpf('0.08'), mpf('0.04'), mpf('0.02'))]
    ex1 = [(4*v[k+1]-v[k])/3 for k in range(2)]; ex2 = (16*ex1[1]-ex1[0])/15                    # Richardson, error O(r^2), O(r^4)
    print('d=%d i=%d j=%d  e_1-e_2 starts at y^%d (claimed y^%d)  quotients %s  extrapolated %s  predicted %s  rel.err %.1e' %
          (d, i, j, lead, 2*i+2*j+2, ' '.join(mp.nstr(t, 8) for t in v), mp.nstr(ex2, 11), mp.nstr(pred, 11), float(abs(ex2/pred-1))), flush=True)
if __name__ == '__main__':
    print('Curated by Paata Ivanisvili\n'); al, be = mpf('0.11'), mpf('0.17')
    e = ['1.3', 0, '0.12', 0, '-0.08', 0, '0.03']
    for d, i, j in ((3, 1, 1), (3, 1, 2), (3, 2, 2), (4, 1, 1), (4, 2, 1), (5, 1, 1), (5, 2, 3), (6, 1, 2), (7, 1, 1)): run(d, i, j, al, be, e)
    run(3, 1, 1, al, -be, ['0.8', 0, '-0.1', 0, '0.05']); run(5, 1, 3, -al, be, ['0.8', 0, '-0.1', 0, '0.05'])
