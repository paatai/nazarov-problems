# Curated by Paata Ivanisvili
# Merge of the paper audits of riesz-max-principle-integers (N047): numerical test of two bounds in step (2) of
# Lemma 4.4 (version 1.1) for the pure power w=r^{-2a}. T = symmetrized kernel T^# of (3.2), l_1<=l_2<=l_3 the lengths,
# B = l_1^{1-s} l_2^{-s-1} (w(l_1)+w(l_2)).
#   ratio 1 = |T|/B                                                         ((4.7) for w_i)
#   ratio 2 = (|v||grad_v T|+|u||grad_u T|) / (B l_3/|v-u|)                 (the gradient bound)
# Random points with |u|/|v| and |v-u|/|v| between 1e-4 and 1e4; exact gradients by complex steps (real directions).
import numpy as np

rng = np.random.default_rng(5)


def norm(x):  # analytic continuation of the Euclidean norm
    return np.sqrt((x * x).sum(-1))


def Tsharp(v, u, s, a):
    d = v - u
    rv, ru, rd = norm(v), norm(u), norm(d)
    g = 1 / (s - 1 + 2 * a)
    p = 1 - s - 2 * a
    A = -rd ** (-2 * a - s - 1) * rv ** (-s - 1) * (v * d).sum(-1)
    B = -(1 - a) * g * rv ** (-s - 1) * (rd ** p - ru ** p)
    C = -a * ru ** (-2 * a - s - 1) * rv ** (-s - 1) * (u * v).sum(-1) * (rv.real < ru.real)
    return A + B + C


def Tsym(v, u, s, a):
    return .5 * (Tsharp(v, u, s, a) + Tsharp(u, v, s, a))


for (d, s, a) in [(4, 2.0, 0.9), (4, 2.0, 0.0), (5, 3.0, 0.6), (5, 2.01, -0.01), (7, 4.0, 0.95), (12, 5.0, 0.99), (6, 2.0, -0.1)]:
    n = 200000
    v = rng.normal(size=(n, d))
    v /= np.sqrt((v ** 2).sum(1))[:, None]
    e = rng.normal(size=(n, d))
    e /= np.sqrt((e ** 2).sum(1))[:, None]
    rho = 10 ** rng.uniform(-4, 4, n)  # half of the points: u small or large; other half: v-u small or large
    u = np.where((np.arange(n) % 2 == 0)[:, None], rho[:, None] * e, v + rho[:, None] * e)
    v, u = v.astype(np.longdouble), u.astype(np.longdouble)
    rv, ru, rd = norm(v), norm(u), norm(v - u)
    l = np.sort(np.stack([rv, ru, rd], 1), axis=1)
    w = lambda r: r ** (-2 * a)
    B = l[:, 0] ** (1 - s) * l[:, 1] ** (-s - 1) * (w(l[:, 0]) + w(l[:, 1]))
    r1 = np.abs(Tsym(v, u, s, a)) / B
    gv = np.zeros(n, dtype=np.longdouble)
    gu = np.zeros(n, dtype=np.longdouble)
    for k in range(d):
        h = 1e-40
        E = np.zeros(d)
        E[k] = 1
        gv += (np.imag(Tsym(v + 1j * h * E * rv[:, None], u + 0j, s, a)) / h) ** 2
        gu += (np.imag(Tsym(v + 0j, u + 1j * h * E * ru[:, None], s, a)) / h) ** 2
    r2 = (np.sqrt(gv) + np.sqrt(gu)) / (B * l[:, 2] / rd)
    q = [float(np.max(r2[(rho > 10 ** x) & (rho <= 10 ** (x + 2))])) for x in (-4, -2, 0, 2)]
    print("d=%d s=%.2f a=%.2f: max |T|/B = %.2f, max gradient ratio = %.2f; by the size of the small or large length: %s"
          % (d, s, a, float(r1.max()), float(r2.max()), " ".join("%.2f" % x for x in q)))
