# Curated by Paata Ivanisvili
# Paper audit 1 of "A one-sided uncertainty principle for decay in distribution, III" (N130, version 0.96).
# Test of the factor 1/n in Remark 9.1: prints n*exp(2*pi*n*tau)*f_1(-n+tau), computed with Mehler's kernel.
import numpy as np
from scipy.integrate import quad


def f1(x):
    s = 0.0
    for m in range(int(round(x)) - 3, int(round(x)) + 4):
        def g(u):
            t = np.exp(u)
            if t > 60:
                return 0.0
            e = -t - np.pi * (x - m) ** 2 / np.sinh(t) - np.pi * (x * x + m * m) * np.tanh(t / 2)
            return t * np.exp(e) / np.sqrt(np.sinh(t))
        c = np.log(abs(x - m) / abs(x)) if x != m else -np.log(2 * np.pi * x * x)
        s += quad(g, c - 12, c + 12, limit=400, points=[c])[0]
    return s


print("Curated by Paata Ivanisvili")
print("n, then the quotient for tau = 0, 0.02, 0.1, 0.3")
for n in (5, 20, 80):
    print(n, ["%.4f" % (f1(-n + t) * n * np.exp(2 * np.pi * n * t)) for t in (0, 0.02, 0.1, 0.3)])
