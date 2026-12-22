# Curated by Paata Ivanisvili
# Hostile audit of N069, three points: exact symbolic check of the identities. v_1+v_2+v_3 = 0 in the plane, x_i = |v_i|^2, G = sum x_i.
from sympy import symbols, simplify, expand, factor, sqrt, Rational
a, b, c, d, T = symbols('a b c d T', real=True)
v = [(a, b), (c, d), (-a - c, -b - d)]
dot = lambda p, q: p[0] * q[0] + p[1] * q[1]
x = [expand(dot(t, t)) for t in v]; G = sum(x)
W = expand(sum((t[0] + 1j * 0 + t[1] * symbols('I0')) ** 2 for t in v)).subs(symbols('I0') ** 2, -1)      # real part and coefficient of i
I0 = symbols('I0'); re, im = expand(W).coeff(I0, 0), expand(W).coeff(I0, 1)
print("|W|^2 - 2 sum (x_i-x_j)^2 =", simplify(expand(re ** 2 + im ** 2 - 2 * ((x[0] - x[1]) ** 2 + (x[0] - x[2]) ** 2 + (x[1] - x[2]) ** 2))))
# chordal distance of the points v_i/x_i of the stereographic chart
def chord2(p, q): D = (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2; return 4 * D / ((1 + dot(p, p)) * (1 + dot(q, q)))
P = [(t[0] / xi, t[1] / xi) for t, xi in zip(v, x)]; pr = (1 + x[0]) * (1 + x[1]) * (1 + x[2])
for i, j, k in ((0, 1, 2), (0, 2, 1), (1, 2, 0)): print("|a_%d-a_%d|^2 - 4(2G-3x)(1+x)/prod =" % (i + 1, j + 1), simplify(chord2(P[i], P[j]) - 4 * (2 * G - 3 * x[k]) * (1 + x[k]) / pr))
# Lemma 1, k = 3: e = v_3/|v_3|; |e-Tv_2|^2-|e-Tv_1|^2 = (x_2-x_1) T (T+2/g_3); written with g = |v_3|, g^2 = x_3
g = symbols('g', positive=True); e = (v[2][0] / g, v[2][1] / g)
q = lambda w: (e[0] - T * w[0]) ** 2 + (e[1] - T * w[1]) ** 2
r = expand((q(v[1]) - q(v[0]) - (x[1] - x[0]) * T * (T + 2 / g)) * g); print("Lemma 1, factorisation:", simplify(r))
# Lemma 3: F(2/g_3) = |v_1-v_2|^2/g_3^2
F = lambda s: s ** 2 - 1 + s * (x[0] + x[1] - 2) / g
print("Lemma 3:", simplify((F(2 / g) * g ** 2 - ((v[0][0] - v[1][0]) ** 2 + (v[0][1] - v[1][1]) ** 2)).subs(g, sqrt(x[2]))))
s1, s2, s3 = symbols('s1 s2 s3'); GG = s1 + s2 + s3; psi = lambda t: (2 * GG - 3 * t) * (1 + t)
print("(3) of Section 4:", expand(psi(s1) - psi(s2) - 3 * (s1 - s2) * (s3 - GG / 3 - 1)))
