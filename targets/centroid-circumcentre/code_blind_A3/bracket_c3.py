# Curated by Paata Ivanisvili
"""N121 A3: ball arithmetic (python-flint) for Phi_d(g) = int_h^1 (t-g) t^(d-2) sqrt(1-t^2) dt - h^d/((d-1)d(d+1)), h = (d+1)g/d; Phi_d > 0 for g < c_d and Phi_d < 0 for g > c_d.
Substitution t = sin x: int (sin x - g) sin^(d-2)x cos^2 x dx over [arcsin h, pi/2]."""
from flint import acb, arb, ctx
ctx.prec = 128


def Phi(d, num, den):
    g = arb(num) / den; h = (d + 1) * g / d; f = lambda x, _: (x.sin() - g) * x.sin() ** (d - 2) * x.cos() ** 2
    return acb.integral(f, acb(h.asin()), acb(arb.pi() / 2)).real - h ** d / ((d - 1) * d * (d + 1))


for d, a, b in ((3, 597, 5971), (4, 689, 6897)):
    u, v = Phi(d, a, 1000), Phi(d, b, 10000); print('d = %d: Phi(%.4f) = %s, Phi(%.4f) = %s, so c_%d lies between: %s' % (d, a / 1000, u.str(10), b / 10000, v.str(10), d, bool(u > 0) and bool(v < 0)))
