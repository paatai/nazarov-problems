import sympy as sp
d, s = sp.symbols('delta sigma', positive=True)
h = d / 2
sstar = (d / 2) / (1 + d / 2)
def J(a):
    return (sp.integrate(4 * s * (1 + s) ** -3, (s, a, h))
            + sp.integrate(2 * d * (1 + s) ** -3, (s, h, d)))
r = 1 / (1 + d / 2)
X = (J(0) + J(sstar) * r / (1 - r)) / 2
print("X - delta/(1+delta) =", sp.simplify(X - d / (1 + d)))
