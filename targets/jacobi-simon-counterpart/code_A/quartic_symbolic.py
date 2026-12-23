# Curated by Paata Ivanisvili
"""Exact symbolic proof (sympy, rational functions of E = e^{i theta}) of the identity used in Lemma 9.1:

for A_1 = (x - c)^2, c = 2 cos(theta), and x_j = zeta e^{i theta j} + conj(zeta) e^{-i theta j}, theta generic, |zeta| = 1,

    (1/2) L_4 = 1 + (1/2) sum_w a(w) |b_w|^2 ,

i.e. F_{A_1}(zeta) = |zeta|^4 = (1/2) A_1''(c) |zeta|^4.  Here L_4 is the zero-frequency coefficient (per unit n) of the quartic part of
H_{A_1} = -(2+2c^2) sum log p + 2c tau_1 + (c^2/2) tau_2 - (2c/3) tau_3 + (1/4) tau_4,  tau_k = tr(T_k(J)-T_k(J_0)),
(4 sin^2 f (2cos f - c)^2 = 2+2c^2 - 4c cos f - 2c^2 cos 2f + 4c cos 3f - 2 cos 4f).
"""
import sympy as sp

E, w, e = sp.symbols("E w epsilon")
c = E + 1 / E


def x(i):
    """x_{2n+i}, w = E^{2n}"""
    return w * E ** i + 1 / (w * E ** i)


R = 6                                  # sites n-R..n+R are enough for T_4
N = 2 * R + 1
mid = R


def p(k):                              # p_{n+k-mid} = 1 + eps x_{2(n+k-mid)}/2
    return 1 + e * x(2 * (k - mid)) / 2


def q(k):
    return e * x(2 * (k - mid) + 1)


def trunc(expr):
    """keep powers of eps up to 4"""
    expr = sp.expand(expr)
    return sum(expr.coeff(e, d) * e ** d for d in range(5))


# row vectors e_n^T T_k(J)
r = [[sp.Integer(0)] * N for _ in range(5)]
r[0][mid] = sp.Integer(2)


def mul(row):
    out = [sp.Integer(0)] * N
    for k in range(N):
        s = row[k] * q(k)
        if k - 1 >= 0:
            s += row[k - 1] * p(k)      # J_{k-1,k} = p_k
        if k + 1 < N:
            s += row[k + 1] * p(k + 1)  # J_{k+1,k} = p_{k+1}
        out[k] = trunc(s) if s != 0 else sp.Integer(0)
    return out


one = [sp.Integer(0)] * N
one[mid] = sp.Integer(1)
r[1] = mul(one)
for k in range(2, 5):
    m = mul(r[k - 1])
    r[k] = [trunc(m[i] - r[k - 2][i]) for i in range(N)]
tau = [None] + [r[k][mid] for k in range(1, 5)]
d = e * x(0) / 2
logp = d - d ** 2 / 2 + d ** 3 / 3 - d ** 4 / 4
h = -(2 + 2 * c ** 2) * logp + 2 * c * tau[1] + c ** 2 / 2 * tau[2] - 2 * c / 3 * tau[3] + tau[4] / 4
h = sp.expand(h)


def zero_freq(expr):
    return sp.together(sp.expand(expr).coeff(w, 0))


print("order 1:", sp.simplify(zero_freq(h.coeff(e, 1))), " order 2:", sp.simplify(zero_freq(h.coeff(e, 2))),
      " order 3:", sp.simplify(zero_freq(h.coeff(e, 3))))
L4 = zero_freq(h.coeff(e, 4))

cot = sp.I * (E + 1) / (E - 1)
tan = 1 / cot
a = lambda z: (z + 1 / z - c) ** 2      # z = e^{i w}
S = (2 * a(E ** 2) * (cot ** 2 / 8) ** 2 + 2 * a(-E ** 2) * (tan ** 2 / 8) ** 2
     + a(sp.Integer(1)) * (cot ** 2 / 4) ** 2 + a(sp.Integer(-1)) * (tan ** 2 / 4) ** 2)
diff = sp.factor(sp.together(L4 / 2 - 1 - S / 2))
print("(1/2)L_4 =", sp.factor(L4 / 2))
print("(1/2)L_4 - 1 - (1/2) sum a|b|^2 =", diff)
assert diff == 0
print("identity proved")
