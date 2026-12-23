# Curated by Paata Ivanisvili
# Hostile audit A2: Lemma 3.  (1) symbolic check of every algebraic step for n=2..6; (2) random test of Phi >= g(alpha) with own formulas, including a control where (C) fails.
import sympy as sp, numpy as np
print('Curated by Paata Ivanisvili\n'); eta, k, de, x, S = sp.symbols('eta k delta x S', positive=True)      # S stands for t^{n/2}
for n in range(2, 7):
    q = 1-eta; Q = q**(-n); ka = k+de; al = 2*k/(1+k); a = 2*ka/(1+ka); b = 2/(1+ka); m = 1/(1+eta*k); t = 1+ka**2*x; W = 1+sp.Rational(n+1, n)*ka*x-q*a/2*(1+sp.Rational(n+1, n)*x); ok = []
    ok.append(sp.simplify(m-(2-al)/(2-q*al)) == 0); g = Q*al+(2-al)**(n+1)/(2-q*al)**n
    lin = 2*Q*S-Q*b+(n+1)*m**n*b*t-2*n*m**(n+1)*W                                                         # t^{n/2} Phi >= lin (tangent plane of u^{n+1}/w^n)
    Z = (1+ka)/(1+k)*(Q-m**n)*S-Q+(n+1)*m**n*t-n*m**(n+1)*(1+eta*ka+sp.Rational(n+1, n)*ka*(ka+eta)*x); ok.append(sp.simplify((1+ka)/2*(lin-S*g)-Z) == 0)
    s = eta*(1+k)/(1-eta); M = sum((1+s)**j for j in range(1, n+1)); ok.append(sp.simplify((Q-m**n)/((1+k)*m**(n+1)*eta)-M) == 0)
    Z1 = Z.subs(S, 1+sp.Rational(n, 2)*ka**2*x); ok.append(sp.simplify(Z1/(m**(n+1)*eta)-((M-n)*de+x*(sp.Rational(n, 2)*M*(1+ka)*ka**2-(n+1)*ka*(1-k*ka)))) == 0)
    ok.append(sp.simplify(a/al-1-de/(k*(1+ka))) == 0); P = (M-n)*k*(1+ka)/ka+M*ka*(1+ka)+sp.Rational(2*(n+1), n)*k*ka
    ok.append(sp.simplify((M-n)*sp.Rational(n, 2)*k*(1+ka)*x+x*(sp.Rational(n, 2)*M*(1+ka)*ka**2-(n+1)*ka*(1-k*ka))-sp.Rational(n, 2)*ka*x*(P-sp.Rational(2*(n+1), n))) == 0); print('(1) n=%d:' % n, ok)
u, w, u0, w0 = sp.symbols('u w u0 w0', positive=True); print('(1) exponents: u^{n+1}/w^n with u=b t^{1-n/2}, w=2W t^{-n/2} has t-exponent', sp.simplify((sp.Symbol('n')+1)*(1-sp.Symbol('n')/2)+sp.Symbol('n')**2/2))
from mpmath import mp, mpf
mp.dps = 60
def exact(n, e, k, kap):                                                                               # the same quotient with 60 digits at one point
    e, k, kap = mpf(float(e)), mpf(float(k)), mpf(float(kap)); kap = max(kap, k); q = 1-e; Q = q**(-n); a = 2*kap/(1+kap); al = 2*k/(1+k); x = (a/al)**(mpf(2)/n)-1; b = 2-a; t = 1+kap**2*x
    A = 2-b*t**(-mpf(n)/2); W = 1+mpf(n+1)/n*kap*x-q*a/2*(1+mpf(n+1)/n*x); g = Q*al+(2-al)**(n+1)/(2-q*al)**n; return float((Q*A+b**(n+1)*t**(mpf(n+2)/2)/(2*W)**n-g)/g)
rng = np.random.default_rng(5); N = 1500000
def test(n, need):
    et = rng.uniform(1e-4, .97, N)**rng.choice([1, 2], N); k = rng.uniform(0, 1, N)**rng.choice([1, 3], N); kap = k+(1-k)*rng.uniform(0, 1, N)**rng.choice([1, 4], N); q = 1-et; Q = q**(-n)
    s = et*(1+k)/q; M = sum((1+s)**j for j in range(1, n+1)); be = 2*(n+1)/n; mi = 2*np.sqrt(M*(M-n)*k)
    grid = [k*(1/k)**(i/60) for i in range(61)]; C = np.min([(M-n)*k*(1+z)/z+M*z*(1+z)+be*k*z for z in grid], axis=0) >= be; a = 2*kap/(1+kap); al = 2*k/(1+k); x = (a/al)**(2/n)-1; b = 2-a; t = 1+kap**2*x
    A = 2-b*t**(-n/2); W = 1+(n+1)/n*kap*x-q*a/2*(1+(n+1)/n*x); Phi = Q*A+b**(n+1)*t**((n+2)/2)/(2*W)**n; g = Q*al+(2-al)**(n+1)/(2-q*al)**n; sel = (A < 1) & (W > 0) & (C if need else ~C); r = ((Phi-g)/(g+1e-300))[sel]
    i = np.flatnonzero(sel)[np.argsort(r)[:40]]; return sel.sum(), r.min(), min(exact(n, et[j], k[j], kap[j]) for j in i)
for n in (2, 3, 4, 5, 6, 8, 12): a, b = test(n, True), test(n, False); print('(2) n=%d: (C) true: %d points, min (Phi-g)/g = %.2e in double precision, %.2e with 60 digits at the 40 worst points;   control, (C) false: %d points, min = %.2e' % (n, a[0], a[1], a[2], b[0], b[1]))
