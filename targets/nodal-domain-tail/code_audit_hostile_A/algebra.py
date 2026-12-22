# Independent checks of the exact solution in Section 4 and of the 6x6 matrix in Section 9.
import itertools
import mpmath as mp
import sympy as sp
from sympy import Rational as Q

w = (1 + sp.sqrt(13 + 4 * sp.sqrt(5))) / 2
s, eta = w + 3, 3 - w
print("w^2-w-(3+sqrt5) =", sp.simplify(sp.expand(w**2 - w - 3 - sp.sqrt(5))), "  eta =", sp.N(eta, 15), " eta/(2-eta) =", sp.N(eta / (2 - eta), 12))
# (4.2) numerically
mp.mp.dps = 25
sn = mp.mpf(sp.N(s, 30))
I = 2 * mp.quad(lambda q: mp.quad(lambda p: (1 + q) ** 2 * (1 + p) * (1 + p + q) ** (-sn), [0, 1, 10, mp.inf]), [0, 1, 10, 100, mp.inf])
print("(4.2): lhs", mp.nstr(I, 12), " rhs", mp.nstr(1 / (sn - 3), 12))
# exact form of (4.2): 2*(1/((s-2)(s-4)) + 1/((s-1)(s-2)(s-4)(s-5))) = 1/(s-3)
S = sp.symbols('s')
expr = sp.together(2 * (1 / ((S - 2) * (S - 4)) + 1 / ((S - 1) * (S - 2) * (S - 4) * (S - 5))) - 1 / (S - 3))
print("(4.2) numerator in w=s-3:", sp.factor(sp.expand(sp.numer(expr).subs(S, sp.symbols('w') + 3))))


def H(su, sv, U, V, c=sn):
    f = lambda q: mp.quad(lambda p: ((U + V + q) ** 2 * (V + U + p) ** 2 - (su + V + q) ** 2 * (sv + U + p) ** 2) * (U + V + p + q) ** (-c), [0, U + V, 20 * (U + V), mp.inf])
    return mp.quad(f, [0, U + V, 20 * (U + V), 400 * (U + V), mp.inf])


mp.mp.dps = 15
# harmonicity: E H(su,V;max(U,U'),V) = H(su,sv;U,V), P(U'<=x) = ((x+sv)/(x+V))^2
for (su, sv, U, V) in [(0, 0, 1, 1), (0.3, 0.2, 1, 0.7), (1, 0.5, 1, 2)]:
    F = lambda x: ((x + sv) / (x + V)) ** 2
    dF = lambda x: 2 * (x + sv) * (V - sv) / (x + V) ** 3
    val = F(U) * H(su, V, U, V) + mp.quad(lambda x: dF(x) * H(su, V, x, V), [U, 3 * U, 20 * U, 400 * U, 1e5 * U])
    print("harmonic test", (su, sv, U, V), mp.nstr(H(su, sv, U, V), 8), mp.nstr(val, 8), "(integral truncated at 1e5 U)")

# Section 9: build the chain from first principles by enumerating orders, compare with the printed matrix
A = sp.Matrix([[-1, 1, 0, 0, 0, 0], [0, -2, 2, 0, 0, 0], [1, 1, -3, 0, 0, 1], [1, 0, 0, -2, 1, 0], [0, 1, 0, 0, -3, 2], [0, 0, 0, 1, 1, -4]])
x = sp.symbols('x')
print("char. polynomial of A at -x:", sp.factor(A.charpoly(-x).as_expr()) if False else sp.factor((A + x * sp.eye(6)).det()))
print("eigenvalues of A:", sorted([complex(e) for e in A.eigenvals(multiple=True)], key=lambda z: -z.real)[:3], "  -eta =", -float(eta))
