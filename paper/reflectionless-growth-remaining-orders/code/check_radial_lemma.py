# Curated by Paata Ivanisvili
# Numerical checks for Section 12 (kernels, table of zeta, constants of the radial lemma), m = 1/4.
import numpy as np
from mpmath import mp, mpf, quad, nsum, inf, sqrt, log
mp.dps = 20
m = mpf(1)/4
phi = lambda t: t**4*(3-2*t)/(1-t)**2/2
k = lambda t: t**2*(3-2*t)/(1-t)**2+t**3*(2-t)/(1-t)**3/2
def S(a, b):
    t = a/b
    if b >= 1+a: return a**-6*phi(t)
    t0 = a/(1+a); return a**-6*(phi(t0)+k(t0)*(t*t-t0*t0))
N0p = lambda b: m*(m+2)*b**(m+1)
zeta_num = lambda a: a*a*(quad(lambda b: S(a, b)*N0p(b), [1, 1+a])+quad(lambda b: S(a, b)*N0p(b), [1+a, 2*(1+a), 10, 100, inf]))
def zeta_f(a):
    u = 1+a
    s = nsum(lambda l: (l+1)*a**(l-2)*u**(m-l)/(l-m), [2, inf])
    return mpf(9)/32*(s+4*(u+2+3/u)*(u**m-1)-mpf(4)/9*(1/u+1/u**2+1/u**3)*(u**(mpf(9)/4)-1))
tab = [.5262, .5745, .6255, .6782, .7323, .7874, .8435, .9006, .9586, 1.0175]
for i in range(1, 11):
    a = mpf(i)/10; z = zeta_num(a)
    assert abs(z-zeta_f(a)) < mpf('1e-12') and z < tab[i-1] < z+mpf('1.01e-4')
    assert tab[i-1] <= 0.6+0.9*(float(a)-0.1)**2
A = lambda n: mpf('1.2')+mpf('1.5')*n+mpf(37)/16*(m-n)*(2+n)+mpf('1.02')*(mpf(5)/8-n)+mpf(53)/32*(m-n)**2
for n, b in (('0.2', 2.193), ('0.15', 2.424), ('0.1', 2.652), ('0', 3.098)): assert A(mpf(n)) < b
for n0, b in (('0.2', 1.006), ('0.15', 1.641), ('0.1', 2.984)):
    n0 = mpf(n0); r0 = sqrt(3*n0/(2+n0)); assert 4*(n0/r0**3-1)**2/log(1/r0) >= b
c1 = 8*(1-m)**2-m*(m+2)+(4-m)*(2-m)-mpf(37)/16*m*(m+2)*(2-m)-mpf(11)/2*m*(m+2); assert c1 > 5
# Lemma 12.4(b) on a grid
worst = -1
for a in np.linspace(0.02, 1, 50):
    for b in np.concatenate([np.linspace(1.0001, 2.2, 40), np.linspace(2.3, 9, 20)]):
        c = np.linspace(-1, 1, 2001); q = a*a+b*b-2*a*b*c
        lhs = (0.5*np.minimum(1, 1/q)-0.5/b**2-a*b*c/b**4)/a**4
        worst = max(worst, float(lhs.max()-float(S(mpf(a), mpf(b)))))
assert worst < 1e-9
print("table, constants and kernel inequality confirmed; max of (left side) - S(a,b):", worst)
