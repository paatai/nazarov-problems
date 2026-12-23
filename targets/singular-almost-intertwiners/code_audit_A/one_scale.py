# Curated by Paata Ivanisvili
# Independent check of Lemma 2 (semicircle pattern) for one scale (hostile audit A).
# algebra(): exact, derived from the definitions of k and T only. main: floating point, evidence only.
import numpy as np


def algebra():
    import sympy as sp
    s, u, e, f, p, q = sp.symbols('s u e f p q', real=True)
    A = lambda y: y**2 + y
    B = lambda y: y**2 - y
    C = lambda y: -y**4/2 - y**3 + y**2/2 + 2*y
    k = lambda p, q: C(q) - C(p) + B(p)*(A(q) - A(p))
    print('(3.1):', sp.expand(k(p, q) - ((p-q)**2/2 - (p**2-q**2)**2/2 + (p+q)*(p**2-q**2) - 2*(p-q))) == 0)

    def red(x):                                            # reduce modulo e^2=f^2=1
        x = sp.Poly(sp.expand(x), e, f)
        r = 0
        for (i, j), c in x.terms():
            r += c*e**(i % 2)*f**(j % 2)
        return sp.expand(r)

    mom = [0 if n % 2 else sp.catalan(n//2) for n in range(12)]     # moments of the semicircle law on [-2,2]

    def Lam(g):
        # p.v. int g(u) rho(u)/(u-s) du = int (g(u)-g(s))/(u-s) rho + g(s)*(-s/2)
        g = sp.expand(g)
        quo = sp.Poly(sp.cancel((g - g.subs(u, s))/(u-s)), u)
        return sp.expand(sum(c*mom[n] for (n,), c in quo.terms()) - g.subs(u, s)*s/2)

    # averaging over the sign f of the summation variable (alternating sums vanish in the limit)
    avg = lambda x: sp.expand(sp.Poly(red(x), f).coeff_monomial(1))
    row = avg(k(e*s, f*u))                                 # output y=e s, input f u
    col = avg(k(f*u, e*s))                                 # transposed matrix: the output is the input variable
    # T1(s) = p.v. int k(es,fu)/(u-s) rho ;  T^t1(s) = sum_l k(y_l,y_j)/(M(s_j-s_l)) -> - p.v. int k(fu,es)/(u-s) rho
    print('row symbol:', red(Lam(row)), '   column symbol:', red(-Lam(col)))
    diag = red(k(e*s, f*u)).subs(u, s)
    print('sign average of k at u=s:', sp.Poly(avg(diag), e).coeff_monomial(1))
    print('e_0 =', sp.integrate(2*sp.pi*s**2*(4-s**2)/(4*sp.pi**2), (s, -2, 2)))


def Hinv(t):
    # solve G(s)=t for the semicircle law: s=-2cos(phi), G = (phi - sin(phi)cos(phi))/pi
    lo = np.zeros_like(t); hi = np.full_like(t, np.pi)
    for _ in range(80):
        mid = (lo+hi)/2
        v = (mid - np.sin(mid)*np.cos(mid))/np.pi
        lo = np.where(v < t, mid, lo); hi = np.where(v < t, hi, mid)
    return -2*np.cos((lo+hi)/2)


def pattern1(M):
    sj = Hinv((np.arange(1, M+1)-.5)/M)
    y = sj*(-1.0)**np.arange(1, M+1)
    a, b, c = y*y+y, y*y-y, -.5*y**4-y**3+.5*y**2+2*y
    kk = c[None, :]-c[:, None]+b[:, None]*(a[None, :]-a[:, None])
    d = sj[None, :]-sj[:, None]
    np.fill_diagonal(d, 1.)
    T = kk/(M*d); np.fill_diagonal(T, 0.)
    return sj, y, kk, T


def KR(v, R):
    x = R*v/2
    return R*np.sinc(x/np.pi)**2


if __name__ == '__main__':
    algebra()
    print('\nLemma 2:  M, |T|, |T1|/sqrt M, |T^t 1|/sqrt M, mean(R=sqrt M), mean(R=M^.75), sup of K_R sum')
    for M in (30, 100, 300, 1000, 3000):
        sj, y, kk, T = pattern1(M)
        o = np.ones(M)
        nrm = np.linalg.norm(T, 2)
        d = sj[None, :]-sj[:, None]
        m1 = (KR(d, M**.5)*kk).sum()/M**2
        m2 = (KR(d, M**.75)*kk).sum()/M**2
        print('%5d %.4f %.4f %.4f %.4f %.4f %.3f' % (M, nrm, np.linalg.norm(T@o)/M**.5, np.linalg.norm(T.T@o)/M**.5, m1, m2,
              max(KR(d, R).sum()/M**2 for R in (1, 5, M**.5, M/2, M))))
    print('limit', 64/(15*np.pi))
