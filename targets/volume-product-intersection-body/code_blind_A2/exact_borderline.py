"""Curated by Paata Ivanisvili
Exact fourth order expansion for zonal functions, in rational arithmetic, for each dimension n (report, Section 10).
K_eps: log rho = eps*p, p = G4 + eps*(t6*G6 + t8*G8), as polynomials in x = <u,e>; G_l harmonic of degree l with G_l(1) = 1.
Formulas used (exact for smooth bodies of revolution, for small eps):
  <x^{2k}> = 1*3*...*(2k-1)/(n(n+2)...(n+2k-2));
  <h^{-n}> = < e^{-n a} (1+x a_x)^{n-2} (1 + x a_x - (1-x^2) a_xx + (1-x^2) a_x^2) >,   a_x = da/dx   (substitution of the normal angle);
  R(x^{2k}) = (1-x^2)^k * 1*3*...*(2k-1)/((n-1)(n+1)...(n+2k-3)).
Result: D(IK) - mu^2 D(K) = eps^4 (Q0 + B6 t6 - A6 t6^2 + B8 t8 - A8 t8^2) + O(eps^5), mu = 3/(n+1); the orders 2 and 3 vanish."""
from fractions import Fraction as Fr
from math import comb, factorial
ORD = 4
def padd(*ds):
    r = {}
    for d in ds:
        for k, v in d.items(): r[k] = r.get(k, 0)+v
    return {k: v for k, v in r.items() if v}
def pmul(a, b):
    r = {}
    for i, u in a.items():
        for j, v in b.items(): r[i+j] = r.get(i+j, 0)+u*v
    return {k: v for k, v in r.items() if v}
def pscal(c, a): return {k: c*v for k, v in a.items()} if c else {}
def der(a): return {k-1: k*v for k, v in a.items() if k}
def sadd(*s): return [padd(*[q[i] for q in s]) for i in range(ORD+1)]
def smul(a, b): return [padd(*[pmul(a[j], b[i-j]) for j in range(i+1)]) for i in range(ORD+1)]
def sscal(c, a): return [pscal(c, q) for q in a]
one = [{0: Fr(1)}]+[{} for _ in range(ORD)]
def series(coef, y):
    r, p = sscal(coef[0], one), one
    for k in range(1, ORD+1): p = smul(p, y); r = sadd(r, sscal(coef[k], p))
    return r
exp_c = [Fr(1, factorial(k)) for k in range(ORD+1)]; log_c = [Fr(0)]+[Fr((-1)**(k+1), k) for k in range(1, ORD+1)]
X1, X2 = {1: Fr(1)}, {0: Fr(1), 2: Fr(-1)}
def data(n):
    def prod(k, s):
        r = Fr(1)
        for i in range(k): r *= Fr(2*i+1, s+2*i)
        return r
    mean = lambda s: [sum((v*prod(k//2, n) for k, v in q.items()), Fr(0)) for q in s]
    def G(l):
        c = {l: Fr(1)}
        for j in range(l-2, -1, -2): c[j] = -c[j+2]*(j+2)*(j+1)/Fr(l*(l+n-2)-j*(j+n-2))
        s = sum(c.values()); return {j: v/s for j, v in c.items()}
    def slog(c): return [q.get(0, Fr(0)) for q in series(log_c, [{}]+[{0: v} if v else {} for v in c[1:]])]
    def DD(a):
        ax = [der(q) for q in a]; axx = [der(q) for q in ax]; xax = [pmul(X1, q) for q in ax]
        first = slog(mean(series(exp_c, sscal(Fr(n), a)))); bc = [Fr(comb(n-2, k)) for k in range(ORD+1)]
        fac = sadd(one, xax, [pscal(Fr(-1), pmul(X2, q)) for q in axx], [pmul(X2, q) for q in smul(ax, ax)])
        second = slog(mean(smul(smul(series(exp_c, sscal(Fr(-n), a)), series(bc, xax)), fac)))
        return [-first[i]-second[i] for i in range(ORD+1)]
    def radon(q):
        r = {}
        for k, v in q.items():
            for j in range(k//2+1): r[2*j] = r.get(2*j, 0)+v*prod(k//2, n-1)*comb(k//2, j)*(-1)**j
        return {k: v for k, v in r.items() if v}
    G4, G6, G8 = G(4), G(6), G(8); mu2 = Fr(3, n+1)**2
    def diff(t6, t8):
        a = [{}, G4, padd(pscal(Fr(t6), G6), pscal(Fr(t8), G8)), {}, {}]; dk = DD(a)
        F = [radon(q) for q in series(exp_c, sscal(Fr(n-1), a))]; di = DD(series(log_c, [{}]+F[1:]))
        d = [di[i]-mu2*dk[i] for i in range(ORD+1)]; assert d[0] == d[1] == d[2] == d[3] == 0; return d[4], dk[2]
    q0, w = diff(0, 0); p, m = diff(1, 0)[0], diff(-1, 0)[0]; r, s = diff(0, 1)[0], diff(0, -1)[0]
    assert diff(1, 1)[0] == p+r-q0      # no mixed term
    return dict(Q0=q0, B6=(p-m)/2, A6=q0-(p+m)/2, B8=(r-s)/2, A8=q0-(r+s)/2, w=w, mu2=mu2)
if __name__ == "__main__":
    for n in range(3, 31):
        d = data(n); m6 = d['Q0']+d['B6']**2/(4*d['A6']); m68 = m6+d['B8']**2/(4*d['A8']); N = d['mu2']*d['w']
        print(f"n={n:2d}: divided by mu^2*(order 2 of D(K)):  z=0: {float(d['Q0']/N):+.4f}   max over t6: {float(m6/N):+.4f} at t6 = {float(d['B6']/(2*d['A6'])):+.3f}"
              f"   max over t6,t8: {float(m68/N):+.4f}" + (f"   exact (t6 only): {m6/N}" if n <= 5 else ""), flush=True)
