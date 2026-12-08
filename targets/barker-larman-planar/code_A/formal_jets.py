"""All-orders test (up to a given odd order) of the formal solution of Q(v,w) = P(v+w) - P(v-w) = 0 at beta = pi/4,
with w = delta*w1 exactly (w3 = w5 = ... = 0) and v = sum_k delta^(2k) v_(2k), each v_(2k) a differential polynomial in w1.

Jet calculus: W_j stands for the j-th derivative of w1; D is the total derivative.  At order 2k+1 the unknown v_(2k)
enters only through 2*kappa*w1*v_(2k); solvability with a differential polynomial v_(2k) <=> the rest is divisible by W_0.
Prints, for each order, whether the remainder of the division by W_0 vanishes identically (i.e. for every w1).
Usage: python formal_jets.py ORDER   (ORDER odd, e.g. 9)
"""
import sys
import sympy as sp

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 9
NJ = ORDER + 3
W = sp.symbols(f'W0:{NJ + 1}')
d, t = sp.symbols('delta t')


def D(expr):
    return sp.expand(sum(sp.diff(expr, W[j]) * W[j + 1] for j in range(NJ)))


def Dn(expr, n):
    for _ in range(n):
        expr = D(expr)
    return expr


A = sp.series(2 * sp.atan(1 + t) - sp.pi / 2, t, 0, ORDER + 1).removeO()
kap = A.coeff(t, 1)
B = {}
for n in range(1, ORDER + 1):
    An = sp.expand(sp.series(A ** n, t, 0, ORDER + 1).removeO())
    Bn = sp.integrate(An, (t, 0, t))
    B[n] = sp.Poly(sp.expand(Bn), t)


def trunc(expr, order):
    expr = sp.expand(expr)
    return sum(expr.coeff(d, j) * d ** j for j in range(order + 1))


def P(u):
    """P(u) = sum_n (1/n!) D^(n-1) B_n(u), truncated at delta^ORDER (u = O(delta))."""
    tot = 0
    upow = {0: sp.Integer(1)}
    for j in range(1, ORDER + 2):
        upow[j] = trunc(upow[j - 1] * u, ORDER)
    for n in range(1, ORDER + 1):
        Bn = 0
        for (j,), c in B[n].terms():
            if j <= ORDER:
                Bn += c * upow[j]
        Bn = trunc(Bn, ORDER)
        if Bn == 0:
            continue
        tot += sp.Rational(1, sp.factorial(n)) * sum(Dn(Bn.coeff(d, j), n - 1) * d ** j for j in range(ORDER + 1))
    return sp.expand(tot)


vparts = {}
w = d * W[0]
for k in range(1, (ORDER - 1) // 2 + 1):
    v = sum(vparts[j] * d ** (2 * j) for j in vparts)
    Q = sp.expand(P(v + w) - P(v - w))
    Qk = sp.expand(Q.coeff(d, 2 * k + 1))
    q, r = sp.div(sp.Poly(Qk, *W), sp.Poly(W[0], *W))
    rem = r.as_expr()
    print(f"order delta^{2*k+1}: remainder mod W0 = {sp.simplify(rem)}", flush=True)
    if sp.simplify(rem) != 0:
        print("  obstruction found; stopping")
        break
    vparts[k] = sp.expand(-q.as_expr() / (2 * kap))
    nterms = len(sp.Add.make_args(vparts[k]))
    print(f"  v_{2*k} = differential polynomial with {nterms} terms; "
          f"max derivative order {max([j for j in range(NJ + 1) if vparts[k].has(W[j])] + [0])}", flush=True)
    if k <= 2:
        print("   ", sp.factor(vparts[k]))
    # size of v_(2k) for w1 = sin(2 theta): sup over a grid
    import numpy as np
    f = sp.lambdify(W[:NJ + 1], vparts[k], 'numpy')
    xs = np.linspace(0, np.pi, 721)
    jets = [np.real((2j) ** j * np.exp(2j * xs) / 1j) for j in range(NJ + 1)]
    vals = f(*jets)
    print(f"   sup|v_{2*k}| for w1 = sin(2 theta): {np.max(np.abs(vals)):.4e}", flush=True)
