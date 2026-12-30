# Curated by Paata Ivanisvili
# Numerical check (evidence only) of the auditor's Lemma H' (replacement of the theorem of Halasz):
#   f(0) = - int_a^oo g(y) f(y) dy,  g = b * E on [a,oo),   int_0^oo |b|^2 e^{sigma y} dy <= n^2 sigma,   ||E|| <= exp(2 sqrt(n sigma a)).
import numpy as np
from mpmath import mp, mpf, mpc, exp, sqrt, quad, linspace, matrix
mp.dps = 40
rng = np.random.default_rng(5)
print("Curated by Paata Ivanisvili")
for n, a, s in ((1, .3, 3.), (2, .1, 7.), (3, .5, 5.), (4, .2, 12.), (5, .05, 20.)):
    om = [mpf(float(v)) for v in np.sort(rng.uniform(-15, 15, n))]; s = mpf(s); a = mpf(a); I = mpc(0, 1)
    c, d = [], []
    for k in range(n):
        p, r = -s, s
        for l in range(n):
            if l != k:
                z = I * (om[l] - om[k]); p *= (z - s) / z; r *= (z + s) / z
        c.append(p); d.append(r)                       # b = sum c_k e^{-(s+i om_k)y},  rho = sum d_k e^{-i om_k y}
    gam = [c[k] * (1 + sum(d[l] * (exp((s + I * om[k] - I * om[l]) * a) - 1) / (s + I * om[k] - I * om[l]) for l in range(n))) for k in range(n)]
    ann = [sum(gam[k] * exp(-(s + I * om[k] - I * om[m]) * a) / (s + I * om[k] - I * om[m]) for k in range(n)) for m in range(n)]
    nb = sum(c[k] * mp.conj(c[l]) / (s + I * (om[k] - om[l])) for k in range(n) for l in range(n)).real   # int |b|^2 e^{sigma y}
    ng = sum(gam[k] * mp.conj(gam[l]) * exp(-(s + I * (om[k] - om[l])) * a) / (s + I * (om[k] - om[l])) for k in range(n) for l in range(n)).real
    tv = 1 + quad(lambda y: abs(sum(d[k] * exp(-I * om[k] * y) for k in range(n))), linspace(0, a, 12))
    bd = n * sqrt(s) * exp(s * a / 2 + 2 * sqrt(n * s * a))
    print(f"n={n} a={mp.nstr(a,3)} sigma={mp.nstr(s,3)}: max |int g e^(i om y) + 1| = {mp.nstr(max(abs(z+1) for z in ann),3)};  int|b|^2e^(sy) = {mp.nstr(nb,6)} <= {mp.nstr(n*n*s,6)};"
          f"  ||E|| = {mp.nstr(tv,6)} <= {mp.nstr(exp(2*sqrt(n*s*a)),6)};  ||g e^(sy/2)|| = {mp.nstr(sqrt(ng),6)} <= {mp.nstr(bd,6)}")
