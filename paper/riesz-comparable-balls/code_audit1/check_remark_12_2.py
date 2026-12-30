# Curated by Paata Ivanisvili
# Paper audit 1 of paper/riesz-comparable-balls: check of Remark 12.2 for d = 2.
# mu = normalized Lebesgue measure on [-1,1] x [-delta,delta], s = 1+b, delta = exp(-1/b).
# The mean of |R mu|^2 stays bounded for b -> 0, the energy of the scales delta < r < 1 grows like 1/b.
import numpy as np
from scipy.integrate import quad
rng = np.random.default_rng(1)
y, w = np.polynomial.legendre.leggauss(24)
for b in (0.2, 0.1, 0.05, 0.025):
    delta, s = np.exp(-1/b), 1 + b
    X = np.c_[rng.uniform(-1, 1, 60), rng.uniform(-delta, delta, 60)]
    val = []
    for x1, x2 in X:
        tang = norm = 0.0
        for q, wq in zip(y*delta, w/4):           # density 1/(4 delta), total mass 1
            h = abs(x2 - q)
            F = lambda u: -(u*u + h*h)**((1 - s)/2)/(s - 1)
            tang += wq*(F(1 + x1) - F(1 - x1))
            norm += wq*np.sign(x2 - q)*h**(1 - s)*quad(lambda v: np.cos(v)**(s - 1), -np.arctan((1 - x1)/h), np.arctan((1 + x1)/h))[0]
        val.append(tang**2 + norm**2)
    print('b = %5.3f: mean of |R mu|^2 = %6.3f,  (delta^(-2b)-1)/(2b) = %8.3f' % (b, np.mean(val), (delta**(-2*b) - 1)/(2*b)))
