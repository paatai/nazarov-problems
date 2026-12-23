# Independent check of Theorem 4 (Section 9.3): leading term of M_{K1}(u)-M_{K2}(u) near the axis.
# Bodies: E_2, a, b polynomials; E_1 is computed from the exact equation P_{K1}=P_{K2}
# (even part of p^{d-1}); M is computed from the volume of the sections, not from the paper's Phi.
from mpmath import mp, mpf, quad, sqrt, gamma, pi, findroot, beta, taylor, diff
import sys
mp.dps = 30

def pol(c):                       # dict power->coeff
    return lambda y: sum(mpf(v)*y**k for k, v in c.items())
def dpol(c):
    return {k-1: mpf(v)*k for k, v in c.items() if k > 0}
def nat(c):                       # g - y g'
    return {k: mpf(v)*(1-k) for k, v in c.items()}

def series_E1(E2, O1, O2, d, deg):
    """Taylor coefficients of the even function E_1 at 0 from the exact identity
       (E1n+O1n)^(d-1)+(E1n-O1n)^(d-1) = (E2n+O2n)^(d-1)+(E2n-O2n)^(d-1)."""
    E2n, O1n, O2n = pol(nat(E2)), pol(nat(O1)), pol(nat(O2))
    def E1n(y):
        rhs = (E2n(y)+O2n(y))**(d-1)+(E2n(y)-O2n(y))**(d-1)
        o = O1n(y)
        x = E2n(y)
        for _ in range(60):       # Newton
            F = (x+o)**(d-1)+(x-o)**(d-1)-rhs
            dF = (d-1)*((x+o)**(d-2)+(x-o)**(d-2))
            s = F/dF
            x -= s
            if abs(s) < mpf(10)**(-mp.dps+3): break
        return x
    return E1n

def body(E, O):
    c = dict(E)
    for k, v in O.items(): c[k] = c.get(k, mpf(0))+mpf(v)
    return c

def maxsec(p, X, Xp, d, r):
    """max over tau of the (d-1)-volume of the section orthogonal to u, <u,e>^2=1-r^2.
       p, X, X' functions of y; volume = kappa r^(1-d) int N^m q dy."""
    m = mpf(d-2)/2
    kap = pi**m/gamma(m+1)
    x = r*r
    def vol(vs):
        tau = r*vs
        N = lambda y: x*(1-y*y)*p(y)**2-(1-x)*(tau-X(y))**2
        # zeros in the scale y = r t
        rho0 = p(mpf(0)); q0 = Xp(mpf(0))
        yp = findroot(N, (r*(rho0+vs)/q0, r*(rho0+vs)/q0*mpf('1.01')), tol=mpf(10)**(-2*mp.dps+12))
        ym = findroot(N, (-r*(rho0-vs)/q0, -r*(rho0-vs)/q0*mpf('1.01')), tol=mpf(10)**(-2*mp.dps+12))
        c, h = (yp+ym)/2, (yp-ym)/2
        # y=c+h sin(phi) removes the endpoint singularity
        from mpmath import sin, cos
        f = lambda ph: max(N(c+h*sin(ph)), mpf(0))**m*Xp(c+h*sin(ph))*h*cos(ph)
        return kap*r**(1-d)*quad(f, [-pi/2, -pi/4, 0, pi/4, pi/2])
    # golden/parabolic: vol is smooth and concave near 0; Newton with differences
    vs, st = mpf(0), mpf(10)**(-6)
    for _ in range(6):
        v0, v1, v2 = vol(vs-st), vol(vs), vol(vs+st)
        g, H = (v2-v0)/(2*st), (v2-2*v1+v0)/st**2
        dv = -g/H
        vs += dv
        if abs(dv) < mpf(10)**(-13): break
    return vol(vs), vs

def run(d, E2, a, b, i, j, rs):
    O1 = {k: (mpf(b.get(k, 0))+mpf(a.get(k, 0)))/2 for k in set(a)|set(b)}
    O2 = {k: (mpf(b.get(k, 0))-mpf(a.get(k, 0)))/2 for k in set(a)|set(b)}
    m = mpf(d-2)/2
    H2 = body(E2, O2)
    p2 = pol(nat(H2)); H2p = pol(dpol(H2)); H2f = pol(H2); q2 = lambda y: p2(y)+(1-y*y)*pol(dpol(dpol(H2)))(y)
    X2 = lambda y: y*H2f(y)+(1-y*y)*H2p(y)
    # body 1: E1^nat known exactly; E1(y)=F(0)-y int_0^y (F-F(0))/t^2, expanded by Taylor polynomials
    F = series_E1(E2, O1, O2, d, 0)
    deg = 24
    tc = taylor(F, 0, deg, singular=False)
    E1 = {k: tc[k]/(1-k) for k in range(0, deg+1, 2)}      # inverse of g->g-yg' on y^k
    H1 = body(E1, O1)
    p1 = pol(nat(H1)); H1p = pol(dpol(H1)); H1f = pol(H1); q1 = lambda y: p1(y)+(1-y*y)*pol(dpol(dpol(H1)))(y)
    X1 = lambda y: y*H1f(y)+(1-y*y)*H1p(y)
    # prediction gamma of (9.13)
    al, be = mpf(a[2*i+1]), mpf(b[2*j+1])
    rho0 = mpf(E2[0]); q0 = rho0+2*mpf(E2.get(2, 0))
    kap = pi**m/gamma(m+1)
    W0 = rho0**(2*m-1)*beta(mpf(1)/2, m)
    mom = lambda k: (rho0/q0)**(2*k)*beta(k+mpf(1)/2, m)/beta(mpf(1)/2, m)
    cov = mom(i+j)-mom(i)*mom(j)
    gam = -2*kap*m*rho0/q0*W0*(2*i+1)*(2*j+1)*al*be*cov
    out = []
    for r in rs:
        r = mpf(r)
        M1, s1 = maxsec(p1, X1, q1, d, r)
        M2, s2 = maxsec(p2, X2, q2, d, r)
        ratio = (M1-M2)/(r**(2*i+2*j)*gam/2)
        out.append((r, M1-M2, ratio))
    return gam, out

tests = [
 (3, {0:'1.1', 2:'0.07', 4:'-0.03'}, {3:'0.12', 5:'0.05'}, {3:'-0.09', 5:'0.04'}, 1, 1, ['0.2','0.1','0.05']),
 (3, {0:'1.0', 2:'-0.05'},           {3:'0.10', 7:'0.02'}, {5:'0.15'},            1, 2, ['0.3','0.2','0.1']),
 (4, {0:'0.9', 2:'0.06'},            {3:'0.10'},           {3:'0.08', 5:'-0.05'}, 1, 1, ['0.2','0.1','0.05']),
 (5, {0:'1.2', 2:'0.05', 4:'0.02'},  {3:'0.11'},           {5:'0.13'},            1, 2, ['0.3','0.2','0.1']),
]
for t in tests:
    gam, out = run(*t)
    print('d=%d i=%d j=%d gamma=%s' % (t[0], t[4], t[5], mp.nstr(gam, 10)))
    for r, D, q in out:
        print('   r=%-5s M1-M2=%-18s ratio to gamma r^(2i+2j)/2: %s' % (mp.nstr(r, 3), mp.nstr(D, 10), mp.nstr(q, 10)))
    sys.stdout.flush()
