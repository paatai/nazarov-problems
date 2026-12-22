# Curated by Paata Ivanisvili
# Hostile audit A, test 3: formulas of Sections 3-5 with own code, 40 digits (mpmath).
# (1) h_1 in (4.4): |Fhat - Phi_1| = O(delta^3), Phi_1 the time-delta map of H_0+delta h_1. (2) shift (4.2) from the true curves of phi_0 at real and complex x.
# (3) (3.3): the local curves of F_f near 0 and varpi for phi = (4 delta^2/N) sin(Nu) + an even perturbation (so that phi is not odd). (4) the inequalities (5.1), exact integrals.
from mpmath import mp, mpf, mpc, tan, sin, cos, atan, cosh, sinh, exp, log, pi, asinh, quad, odefun, taylor, findroot, nstr, sqrt
mp.dps = 40
def setup(N, p):
    b = pi*p/N; tb = tan(b)
    return b, tb, (lambda t, s: 2*tan(t/2)/(1-s*tb*tan(t/2))), (lambda q, s: 2*atan(q/(2+s*tb*q)))
print('(1) h_1: sup|Fhat-Phi_1|/delta^3 at a point, delta = 0.1, 0.05, 0.025 (must stay bounded)')
for N, p in ((4, 1), (8, 3), (6, 1)):
    b, tb, G, g = setup(N, p); out = []
    for s in (1, -1):
        for d in (mpf('.1'), mpf('.05'), mpf('.025')):
            y0, Q0 = mpf('.31'), mpf('-.7'); Q1 = Q0+4*d/N*sin(N*y0); F = (y0+g(d*Q1, s), Q1)
            hy = lambda y, Q: 2*Q*cos(N*y)*d-4*mpf(1)/N*sin(N*y); hQ = lambda y, Q: Q+d*(mpf(2)/N*sin(N*y)-s*tb/2*Q**2)
            y, Q = y0, Q0; n = 40; h = d/n; f = lambda y, Q: (hQ(y, Q), -hy(y, Q))
            for _ in range(n):
                k1 = f(y, Q); k2 = f(y+h/2*k1[0], Q+h/2*k1[1]); k3 = f(y+h/2*k2[0], Q+h/2*k2[1]); k4 = f(y+h*k3[0], Q+h*k3[1]); y += h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); Q += h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
            out.append(nstr(max(abs(F[0]-y), abs(F[1]-Q))/d**3, 3))
    print('   (%d,%d):' % (N, p), *out)
def koenigs(phi, G, s, lam, K=34):                       # power series of (3.2)
    TG = taylor(lambda t: G(t, s), 0, K); Tp = taylor(phi, 0, K); c = [mpf(0)]*(K+1); c[1] = mpf(1)
    mul = lambda a, e: [sum(a[i]*e[k-i] for i in range(k+1)) for k in range(K+1)]
    def comp(T, a):
        r = [mpf(0)]*(K+1)
        for t in reversed(T): r = mul(r, a); r[0] += t
        return r
    for k in range(2, K+1):
        A = [c[i]*(lam**(2*i)-lam**i) for i in range(K+1)]; B = [c[i]*(lam**i-1) for i in range(K+1)]; L = [c[i]*lam**i for i in range(K+1)]
        c[k] -= (comp(TG, A)[k]-comp(TG, B)[k]-comp(Tp, L)[k])/((1-lam**(k-1))*(1-lam**(k+1)))
    return c
ev = lambda c, z: sum(ck*z**k for k, ck in enumerate(c))
def inv(c, y):
    z = y
    for _ in range(60):
        e = ev(c, z)-y; z -= e/sum(k*ck*z**(k-1) for k, ck in enumerate(c) if k)
        if abs(e) < mpf(10)**-36*abs(y): break
    return z
print('(3) formulas (3.3) for a phi that is not odd; both graphs near both fixed points: error of the invariance under F_f')
for N, p in ((4, 1), (6, 1), (8, 3)):
    b, tb, G, g = setup(N, p); d = mpf('.2'); per = 2*pi/N; phi = lambda u: 4*d**2/N*sin(N*u)+d**2/5*sin(N*u/2)**4*(1+cos(N*u)/3+sin(N*u)/7)
    ka = 2*asinh(d); lam = exp(-ka); f = lambda u: -phi(u)/(2*cos(b)**2); gg = lambda S: 2*atan(S)-2*b
    Cm, Cp = koenigs(phi, G, -1, lam), koenigs(phi, G, 1, lam); mminv = lambda y: ev(Cm, inv(Cm, y)/lam); mpl = lambda y: ev(Cp, lam*inv(Cp, y)); e0 = e1 = 0
    R0 = lambda u: tb+G(mminv(u)-u, 1)/(2*cos(b)**2); R1 = lambda u: tb+G(mpl(u)-u, 1)/(2*cos(b)**2); mult = []
    for u in (mpf('.011'), -mpf('.011'), mpf('.019'), -mpf('.017')):
        S = R0(u)+f(u); u1 = u-gg(S); e0 = max(e0, abs(S-R0(u1))); mult.append(u1/u)
        S = R1(u)+f(u); u1 = u-gg(S); e1 = max(e1, abs(S-R1(u1))); mult.append(u1/u)
    print('   (%d,%d): at 0: %s, at varpi: %s ; u\'/u at 0: %s (contracting), at varpi: %s (expanding); lambda = %s' % (N, p, nstr(e0, 3), nstr(e1, 3), nstr(mult[0], 5), nstr(mult[1], 5), nstr(lam, 5)))
print('(4) (5.1): Im p(-i tau)*N/(4 tau) >= 1 and Im p(1-i tau)*N/(4 tau) < 0.27 for tau = 0.01, 0.05, 0.1')
pt = lambda t: atan(exp(-2*t))
for tau in (mpf('.01'), mpf('.05'), mpf('.1')): print('   ', nstr(pt(mpc(0, -tau)).imag/tau, 8), nstr(pt(mpc(1, -tau)).imag/tau, 8))
