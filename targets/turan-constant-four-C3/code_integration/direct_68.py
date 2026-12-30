# Curated by Paata Ivanisvili
# Integrator's test of inequality (6.8) of constructor_C3.md by direct quadrature (no upper bounds by concavity).
# T(s,e) = int_0^1 log( (4 mu^2/t^2 + s^2)^(1/2) + B ) dt, mu = 1 + 3s/(4 pi) - e, B = (2.7 + mu)/5 + 3.98 e + 1.15 s, v <= log 21.
# Claim: T - (1/2) log(1 + s^2/4) <= log 9 - 0.005 = 2.19222... for all s >= 0, 0 <= e <= 1 + 3s/(4 pi). This is a test, not a proof.
import numpy as np
x, w = np.polynomial.legendre.leggauss(80); t = (x+1)/2; w = w/2
def T(s, e):
    mu = 1+3*s/(4*np.pi)-e; B = (2.7+mu)/5+3.98*e+1.15*s
    # log(sqrt(4 mu^2/t^2+s^2)+B) = -log t + log(sqrt(4 mu^2+s^2 t^2)+B t); int_0^1 -log t dt = 1
    return 1+np.sum(w*np.log(np.sqrt(4*mu**2+s**2*t**2)+B*t))
best = (-9, 0, 0)
for s in np.concatenate([np.linspace(0, 12, 1201), np.linspace(12, 400, 600)]):
    for r in np.linspace(0, 1, 101):
        e = r*(1+3*s/(4*np.pi)); v = T(s, e)-0.5*np.log(1+s*s/4)
        if v > best[0]: best = (v, s, e)
print('largest value of T - (1/2)log(1+s^2/4): %.5f at s = %.3f, e = %.4f; allowed: %.5f' % (*best, np.log(9)-0.005))
print('constant that this value would give (exp): %.4f' % np.exp(best[0]))
