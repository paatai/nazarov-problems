"""Symbolic checks of the matrix identities used in the proof (sympy, exact)."""
import sympy as sp

p, b, px, py, bx, by = sp.symbols('p b p_x p_y b_x b_y', positive=True)


def M(t):
    return sp.Matrix([[1, 0, 0], [-t, 1, 0], [t ** 2 / 2, -t, 1]])


def W(p, b):
    return M(b).T * sp.diag(1 / p, 1, p) * M(b)


def V(p, b):
    return M(-b) * sp.diag(p, 1, 1 / p) * M(-b).T


z = sp.Matrix(sp.symbols('z1 z2 z3'))
print("V = W^-1:", sp.simplify(W(p, b) * V(p, b) - sp.eye(3)) == sp.zeros(3))
print("det W = 1:", sp.simplify(W(p, b).det()) == 1)
qf = (z.T * W(p, b) * z)[0]
target = z[0] ** 2 / p + (z[1] - b * z[0]) ** 2 + p * (z[2] - b * z[1] + b ** 2 * z[0] / 2) ** 2
print("quadratic form:", sp.expand(qf - target) == 0)
e1, e3 = sp.Matrix([1, 0, 0]), sp.Matrix([0, 0, 1])
print("V e1 = p(1,b,b^2/2):", sp.simplify(V(p, b) * e1 - p * sp.Matrix([1, b, b ** 2 / 2])) == sp.zeros(3, 1))
print("W e3 = p(b^2/2,-b,1):", sp.simplify(W(p, b) * e3 - p * sp.Matrix([b ** 2 / 2, -b, 1])) == sp.zeros(3, 1))
print("V11 = p, W33 = p:", sp.simplify(V(p, b)[0, 0] - p) == 0, sp.simplify(W(p, b)[2, 2] - p) == 0)
d = bx - by
tr = sp.simplify((W(px, bx) * V(py, by)).trace())
formula = 1 + px / py + py / px + (px + py) * d ** 2 + sp.Rational(1, 4) * px * py * d ** 4
print("trace formula:", sp.simplify(tr - formula) == 0)
# positivity identity with symbolic averages a0=<p>, a1=<pb>, a2=<pb^2>
a0, a1, a2 = sp.symbols('a0 a1 a2')
fav = sp.Matrix([a0, a1, a2 / 2])
gav = sp.Matrix([a2 / 2, -a1, a0])
print("<f>.<g> = a0 a2 - a1^2:", sp.expand((fav.T * gav)[0] - (a0 * a2 - a1 ** 2)) == 0)
# scaling similarity used in recursion.py: W(2p, t/sqrt2) = (1/2) K^-1 W(p,t) K^-1
t = sp.symbols('t', real=True)
K = sp.diag(1, 1 / sp.sqrt(2), sp.Rational(1, 2))
print("scaling identity:", sp.simplify(W(2 * p, t / sp.sqrt(2)) - K.inv() * W(p, t) * K.inv() / 2) == sp.zeros(3))
print("shift identity:", sp.simplify(W(p, 1 + t) - M(1).T * W(p, t) * M(1)) == sp.zeros(3))
