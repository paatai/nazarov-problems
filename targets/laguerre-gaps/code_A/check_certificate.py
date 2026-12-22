r"""Curated by Paata Ivanisvili.  Numerical checks of the formulas in constructor_A.md (laguerre-gaps, N134).  Evidence only; no proof uses them.
Lam(z;t) = L_{z-1}(-t);  U(z;t) = K(z;t) + (i pi - pi cot(pi z)) Lam(z;t),  K(z;t) = e^{-t} Gamma(z) Psi(z,1;t)  (this is the U of Section 4.2)."""
from mpmath import (mp, mpf, mpc, hyp1f1, hyperu, gamma, exp, pi, cot, quad, nstr, besselk, sqrt, diff, psi, euler, log, inf)
import random
mp.dps = 25; rnd = random.Random(5); I = mpc(0, 1)
Lam = lambda z, t: exp(-t)*hyp1f1(z, 1, t)
U = lambda z, t: exp(-t)*gamma(z)*hyperu(z, 1, t) + (I*pi - pi*cot(pi*z))*Lam(z, t)
def W(z, a): return a*diff(lambda t: U(z, t), a)/U(z, a) + Lam(z, a)/U(z, a)
def N(z, a):   # closed form equivalent to W(z)-W(z+1)
    A, B = U(z, a), U(z+1, a); return -a + (z*z*(B-A)**2 - exp(-a))/(z*A*B)
def ell(a, k):
    E = [mpf(1), a]
    for m in range(2, k+1): E.append(((2*(m-1)+a)*E[m-1]-(m-2)*E[m-2])/m)
    L = [mpf(1)]
    for m in range(1, k+1): L.append(L[-1]+E[m])
    return E, L
def H(a, k):
    E, L = ell(a, k)
    return [[sum(E[m-q]*E[n-q] for q in range(min(m, n)+1))/(L[m]*L[n]) for n in range(k+1)] for m in range(k+1)]
e = dict(c43=0, l41=0, l42=0, l51=0, f52=0, W=0, n0=0)
for _ in range(10):
    a = mpf(rnd.uniform(.1, 9)); z = mpc(rnd.uniform(-5, 5), rnd.uniform(.05, 3)); A, B = U(z, a), U(z+1, a)
    dA = diff(lambda t: U(z, t), a); dB = diff(lambda t: U(z+1, t), a); t0 = mpf('1e-9')
    e['c43'] = max(e['c43'], abs(U(z, t0) - (-log(t0) - 2*euler - psi(0, 1-z) + I*pi)))
    e['l41'] = max(e['l41'], abs(a*dA-(z*B-(z+a)*A))/abs(A), abs(dB-dA-A)/abs(A))
    J = quad(lambda t: exp(t)*U(z, t)*U(z+1, t), [0, a/1000, a/50, a/5, a/2, a])
    e['l42'] = max(e['l42'], abs(N(z, a)+J/(exp(a)*A*B))/abs(N(z, a))); e['W'] = max(e['W'], abs(W(z, a)-W(z+1, a)-N(z, a)))
    x = mpf(rnd.uniform(-6, 5.9)); dU = diff(lambda t: U(x, t), a)
    e['l51'] = max(e['l51'], abs(a*exp(a)*(U(x, a).conjugate()*dU).imag/pi-1))
    x = mpf(rnd.uniform(-6, .95))
    g = lambda s: exp(2*a*s)*s**(-x)*(1+s)**(x-1)*besselk(0, 2*a*sqrt(s*(1+s)))*2
    f = quad(lambda y: g(y**8)*8*y**7, [0, .3, .6, 1]) + quad(lambda y: g(1/y**2)*2/y**3, [mpf('0.02'), .2, 1])   # xi <= 2500
    tail = mpf('0.02')*2*sqrt(pi/a)*exp(-a)   # leading term of the integrand for large xi
    e['f52'] = max(e['f52'], abs((f+tail)/abs(U(x, a))**2-1))
    e['n0'] = max(e['n0'], abs(N(mpf('1e-9'), a).imag*abs(U(mpf(0)+mpf('1e-12'), a))**2/(pi*(exp(-a)-exp(-2*a)))-1))
print('max errors:', {k: nstr(v, 3) for k, v in e.items()})
mx = 0
for a in (mpf('.3'), mpf(2), mpf(7)):
    h = H(a, 6)
    for m in range(1, 6):
        d = mpf('1e-6'); val = (N(m+d, a)-N(m-d, a))/(2*d); mx = max(mx, abs(val-(h[m-1][m-1]-h[m][m])))
        for n in range(1, m): mx = max(mx, abs((N(m+mpf('1e-9'), a)-N(n+mpf('1e-9'), a))/(m-n)-(h[m-1][n-1]-h[m][n])))
print('(5.1), interpolation of the matrix Delta (values and derivatives), max error (step 1e-6):', nstr(mx, 3))
mn = min((mpf(1)*sqrt(mpf('1.07'))*exp(mpf('.07')*t)*abs(U(x, t*mpf('1.07')))**2/abs(U(x, t))**2-1) for x in [mpf(j)/7+mpf('.003') for j in range(-50, 40)]
         for t in (mpf('.003'), mpf('.05'), mpf('.4'), mpf(1), mpf(3), mpf(9), mpf(25)))
print('Lemma 5.3: min of V(1.07t)/V(t)-1 over 90 values of x in [-7.2,5.6] and 7 values of t:', nstr(mn, 4))
mp.dps = 45
for a in ('0.01', '0.3', '1', '4', '15', '40'):
    a = mpf(a); lo = min(N(mpf(i)/20+mpf('0.0137'), a).imag for i in range(-240, 200))
    up = min(N(mpc(mpf(x), mpf(y)), a).imag for x in range(-12, 13, 2) for y in ('0.05', '0.3', '1', '4', '12'))
    print(f'a={nstr(a,4)}: min Im N on the real grid [-12,10]: {nstr(lo,4)}; on a grid in the upper half plane: {nstr(up,4)}', flush=True)
