# Curated by Paata Ivanisvili
# Hostile audit of constructor_C.md: (4.5) outside [1/2,40] and location of the maximum of ghat/g (floating point);
# the elementary bounds used in Step 5 (b),(c),(d) are evaluated one by one.
import numpy as np
from scipy.special import erf
e = np.e; sp = np.sqrt(np.pi)
def T(z):
    z = np.asarray(z, float)
    small = z < 1e-2
    with np.errstate(all='ignore'):
        big = np.where(z > 700, 1.0, (np.sinh(np.minimum(z, 700)) - z)/(np.cosh(np.minimum(z, 700)) - 1))
    return np.where(small, z/3*(1 - z**2/60*2/1), big)*1.0
def ghat(z, x):
    t = z*x; TT = T(z)
    tc = np.where(t < 1e-6, 1 - t**2/3, np.tanh(t)/np.where(t == 0, 1, t))
    lc = np.where(t < 1e-4, t/2 - t**3/12, (np.logaddexp(t, -t) - np.log(2))/np.where(t == 0, 1, t))
    with np.errstate(over='ignore'):
        ec = np.where(t < 1e-6, 1 + t, np.expm1(2*np.minimum(t, 300))/np.where(t == 0, 1, 2*t))
    c = np.sqrt(1 - x)/(1 - 1.5*x)
    ex = t/2 - z*(1 - x/2)*lc - z*(1 - x/2)*ec*np.maximum(1/TT - 1, 0)
    return (1 - np.exp(-z))**2*np.sqrt(TT)*z**-1.5*c/np.sqrt(tc)*np.exp(ex)/(e*sp)*(1 + 2/e*TT/(z*(1 - 1.5*x)*tc))/erf(np.sqrt(z*(1 - x)*tc/TT))
def g(z): return np.where(z >= 8, 0.23*z**-1.5, 0.23*8**-1.5*(2.5 - 3*z/16))
xs = np.concatenate([[0], np.logspace(-9, np.log10(.25), 400)])
for name, zs in [("(0,1/2]", np.logspace(-6, np.log10(.5), 400)), ("[1/2,40]", np.linspace(.5, 40, 4000)), ("[40,1e8]", np.logspace(np.log10(40), 8, 1500))]:
    Zg, Xg = np.meshgrid(zs, xs, indexing='ij'); R = ghat(Zg, Xg)/g(Zg)
    i = np.unravel_index(np.nanargmax(R), R.shape)
    print("max ghat/g on z in %s, x in [0,1/4]: %.5f at z=%.4g x=%.3g ; nan: %d" % (name, R[i], Zg[i], Xg[i], np.isnan(R).sum()))
# limit z->infinity, x=0 : ghat*z^{3/2} -> 1/(e sqrt(pi)) = 0.20755 < 0.23
print("limit x=0,z->inf of ghat z^{3/2}: %.6f (0.23)" % (1/(e*sp)))
# single bounds of (b)
print("(b) e^{-2.1875}=%.5f  c(1/4)=%.5f  (t/tanh t)^.5 e^{t/2} at 1/8: %.5f  bracket %.5f  erf(sqrt(2.2365))=%.5f  product %.5f  g(1/2)=%.5f" % (
    np.exp(-2.1875), np.sqrt(.75)/.625, np.sqrt(.125/np.tanh(.125))*np.exp(1/16), 1 + 2/e/(3*.625*np.tanh(.125)/.125), erf(np.sqrt(3*.75*np.tanh(.125)/.125)),
    0.2076*0.2887*0.1131*1.386*1.07*1.396/0.965, g(.5)))
print("(d) log cosh 1=%.6f, tanh 1=%.6f, exponent factor %.5f, bound/g at z=40: %.2e" % (np.log(np.cosh(1)), np.tanh(1), .125 - .875*np.log(np.cosh(1)), 0.2076*1.386*np.sqrt(40/3)*np.exp(-.254*40)*1.3/.98/.23))
# erf(1.72), erf(sqrt(29.6))
print("erf(1.72)=%.5f  erf(5.4)=%.6f" % (erf(1.72), erf(5.4)))
# convexity of c on [0,1/4] and c(x)<=1+1.55x
x = np.linspace(0, .25, 100001); c = np.sqrt(1 - x)/(1 - 1.5*x)
print("c convex:", bool((np.diff(c, 2) > -1e-15).all()), " max c-(1+1.55x): %.2e" % (c - 1 - 1.55*x).max())
