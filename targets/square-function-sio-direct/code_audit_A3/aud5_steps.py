# Curated by Paata Ivanisvili
# Audit of constructor_A3.md. Own programs.
# (i)  symbolic: the flow u -> u + s u' behind Step 3; the formulas at the vertex y in Step 6; (4.1) on power functions.
# (ii) numerical: (4.2) and Taylor's formula (Step 2) for a random point measure and unrelated profiles.
import sympy as sp, numpy as np
X, Y, Z, vs, S, T = sp.symbols('X Y Z varsigma sigma tau', positive=True)
print('(i) div D =', sp.diff(2*Z, X)+sp.diff(Y, Z), '  D(XY-Z^2) =', sp.expand(2*Z*sp.diff(X*Y-Z**2, X)+Y*sp.diff(X*Y-Z**2, Z)))
p, r, c, t, m = sp.symbols('p r c t mu', positive=True)
x = sp.Matrix([p, 0]); y = sp.Matrix([0, 0]); z = r*sp.Matrix([c, sp.sqrt(1-c**2)]); u = (x-y)/t; v = (z-x)/(t*sp.exp(-m))
print('    vertex y:', [sp.simplify(e) for e in (u.dot(u)-p**2/t**2, v.dot(v)-sp.exp(2*m)*(p**2+r**2-2*p*r*c)/t**2, u.dot(v)-sp.exp(m)*(p*r*c-p**2)/t**2)])
s, al, be = sp.symbols('s alpha beta', positive=True); res = []
for n in (1, 3):
    for k in (1, 2, 3):
        w = sp.sqrt(X+2*vs*Z+vs**2*Y); cs = (Z+vs*Y)/(w*sp.sqrt(Y)); G = w**al*sp.sqrt(Y)**be*sp.legendre(n, cs)
        Gk = sp.diff(G, vs, k).subs(vs, 0)
        F = (T*S)**(-s)*Gk.subs({X: X/T**2, Y: Y/S**2, Z: Z/(T*S)}, simultaneous=True)
        num = {X: sp.Rational(7, 5), Y: sp.Rational(9, 4), Z: sp.Rational(-11, 10), T: sp.Rational(6, 5), S: sp.Rational(5, 7), s: sp.Rational(5, 2), al: sp.Rational(13, 10), be: sp.Rational(17, 10)}
        res += [abs(sp.N((T*sp.diff(F, T)/F-(k-s-al)).subs(num), 30)), abs(sp.N((S*sp.diff(F, S)/F-(-(k+s)-be)).subs(num), 30))]
print('    (4.1) on a = rho^alpha, b = rho^beta, n = 1, 3, k = 1, 2, 3: largest error', max(res))
# ---- (ii) truncated power series in varsigma with numpy arrays
K = 6
def smul(a, b): return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(K+1)]
def slog(a):
    b = [np.log(a[0])]
    for k in range(1, K+1): b.append((a[k]-sum(i*b[i]*a[k-i] for i in range(1, k))/k)/a[0])
    return b
def sexp(a):
    b = [np.exp(a[0])]
    for k in range(1, K+1): b.append(sum(i*a[i]*b[k-i] for i in range(1, k+1))/k)
    return b
class Prof:                                   # exp(-(A(L-B))^2) q(L), L = log rho ; closed under rho d/drho
    def __init__(self, A, B, q): self.A, self.B, self.q = A, B, np.poly1d(q)
    def val(self, L): return np.exp(-(self.A*(L-self.B))**2)*self.q(L)
    def ser(self, L):
        M = [L[0]-self.B]+L[1:]; g = sexp([-self.A**2*e for e in smul(M, M)]); one = [np.ones_like(L[0])]+[np.zeros_like(L[0])]*K
        h = [e*0 for e in one]
        for co in self.q.coeffs: h = [e+co*o for e, o in zip(smul(h, L), one)]
        return smul(g, h)
    def euler(self): return Prof(self.A, self.B, (self.q.deriv()-2*self.A**2*np.poly1d([1, -self.B])*self.q).coeffs)
    def lin(self, a, b):                      # a*self + b*(rho d/drho) self
        return Prof(self.A, self.B, (a*self.q+b*self.euler().q).coeffs)
def leg(n, C):
    P0, P1 = [np.ones_like(C[0])]+[np.zeros_like(C[0])]*K, C
    if n == 0: return P0
    for j in range(1, n):
        q = smul(C, P1); P0, P1 = P1, [((2*j+1)*a-j*b)/(j+1) for a, b in zip(q, P0)]
    return P1
rng = np.random.default_rng(7); N = 7; pts = rng.random((N, 3))*2; ms = rng.random(N); sv = 2.4
def pair_series(a, b, n, tau, sig, x):        # sum over y,z of (tau sig)^{-s} [series in varsigma of sum_m a^m(u+vs u') b^m(u')] , d = 3
    D = pts[x]-pts; idx = np.arange(N) != x; U = D[idx]/tau; V = -D[idx]/sig; mm = ms[idx]
    X0 = (U**2).sum(1)[:, None]*np.ones((1, N-1)); Y0 = (V**2).sum(1)[None]*np.ones((N-1, 1)); Z0 = U@V.T; ze = np.zeros_like(X0)
    L = [e/2 for e in slog([X0, 2*Z0, Y0]+[ze]*(K-2))]; C = smul([Z0/np.sqrt(Y0), np.sqrt(Y0)]+[ze]*(K-1), sexp([-e for e in L]))
    H = smul(a.ser(L), leg(n, C)); W = np.outer(mm, mm)*b.val(np.log(Y0)/2)*(tau*sig)**(-sv)
    return np.array([(h*W).sum() for h in H])
from math import factorial
GL = np.polynomial.legendre.leggauss(40)
def lint(f, lo, hi): return sum(w*(hi-lo)/2*f((hi-lo)/2*g+(hi+lo)/2) for g, w in zip(*GL))
for n in (1, 3):
    a, b = Prof(1.3, .1, [.4, -.7, 1]), Prof(1.6, -.2, [-.5, .3, 1]); mu = 1.1; t = 1.2; tp = t*np.exp(-mu); lo, hi = np.log(tp), np.log(t)
    for k in (1, 2, 3):
        ash = a.lin(k-sv, -1); bfl = b.lin(-(k+sv), -1); q = lambda A, B, T1, S1: factorial(k)*pair_series(A, B, n, T1, S1, 0)[k]
        lhs = q(a, b, t, tp); I = q(a, b, tp, tp); II = lint(lambda l: q(ash, b, np.exp(l), np.exp(l)), lo, hi)
        III = lint(lambda l: lint(lambda k2: q(ash, bfl, np.exp(l), np.exp(k2)), lo, l), lo, hi)
        print('(ii) (4.2) n=%d k=%d: left %.10f  right %.10f   (I=%.4f II=%.4f III=%.4f)' % (n, k, lhs, I+II-III, I, II, III))
    # Step 2: E(t,t') = (1/2) sum_k e^{-k mu} T_k/k! + remainder, sum over all x
    mu = 3.5; tp = t*np.exp(-mu)
    dirE = 0
    for x0 in range(N):
        D = pts[x0]-pts; idx = np.arange(N) != x0; q0 = np.linalg.norm(D[idx], axis=1); om = D[idx]/q0[:, None]
        dirE += ms[x0]*(np.outer(ms[idx]*a.val(np.log(q0/t)), ms[idx]*b.val(np.log(q0/tp)))*np.polynomial.legendre.legval(om@om.T, [0]*n+[1])).sum()*(t*tp)**(-sv)
    # b is not compactly supported here, so the identity E = (1/2) sum over (x <-> z) is tested exactly instead: E = int a^m(u+e^{-mu}u') b^m(u')
    D = pts[:, None, :]-pts[None]; rr = np.linalg.norm(D, axis=2); alt = 0
    for x0 in range(N):
        for y0 in range(N):
            for z0 in range(N):
                if z0 == x0 or y0 == z0: continue
                U = (pts[z0]-pts[y0])/t; V = (pts[z0]-pts[x0])/tp; nu_, nv = np.linalg.norm(U), np.linalg.norm(V)
                alt += ms[x0]*ms[y0]*ms[z0]*a.val(np.log(nu_))*b.val(np.log(nv))*np.polynomial.legendre.legval(U@V/nu_/nv, [0]*n+[1])*(t*tp)**(-sv)
    print('     exchange of x and z (Step 2), n=%d: %.10e  %.10e' % (n, dirE, alt))
