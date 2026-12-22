# Curated by Paata Ivanisvili
# Theorem 5, algebraic part: the equation (Ae)' = -(I-P)e for the glued solution,
# with all tensor products written out as explicit matrices (3 blocks, small n_k).
# Evidence only (the proof is in the report).
from mpmath import mp, mpf, matrix, cos, sin, exp, sqrt, pi, sinh, cosh, erfc, diff, quad, sech, norm

mp.dps = 40
J = matrix([[0, -2], [mpf(1) / 2, 0]])
I2 = matrix([[1, 0], [0, 1]])


def kron(a, b):
    r = matrix(a.rows * b.rows, a.cols * b.cols)
    for i in range(a.rows):
        for j in range(a.cols):
            for k in range(b.rows):
                for l in range(b.cols):
                    r[i * b.rows + k, j * b.cols + l] = a[i, j] * b[k, l]
    return r


def tens(v, n):
    r = matrix([[1]])
    for _ in range(n):
        r = kron(r, v)
    return r


def sumop(M, n):
    d = 2 ** n
    r = matrix(d, d)
    for i in range(n):
        t = matrix([[1]])
        for j in range(n):
            t = kron(t, M if j == i else I2)
        r += t
    return r


def ident(d):
    r = matrix(d, d)
    for i in range(d):
        r[i, i] = 1
    return r


# parameters: q, beta, T(w) as in the report but with moderate sizes
q = mpf('1.2')
beta = mpf('0.05')
T0 = [mpf('0.9'), mpf('0.7'), mpf('0.65'), mpf('0.5')]
T = lambda w: sum(T0[k] * sech(beta * (w - k)) for k in range(4))
tt = lambda w: quad(T, [0, w])
N = [mpf(9) * q ** k for k in range(3)]
n = [2, 3, 2]
tk = [tt(mpf(k)) for k in range(4)]
tau = [tk[k + 1] - tk[k] for k in range(3)]
al = [pi / (2 * tau[k]) for k in range(3)]
eps = [al[k] * n[k] / N[k] for k in range(3)]
delta0 = mpf('0.1')
Lam = [mpf(6), mpf(7), mpf(8), mpf(9)]

ErfE = lambda W: erfc(-W) / 2
E = lambda w, p, L: ErfE(sqrt(L) * sinh(w - p))

a = lambda k, w: mpf(1) if k == 0 else E(w, k - delta0, Lam[k])
b = lambda k, w: 1 - E(w, k + 1 + delta0, Lam[k + 1])
G = lambda k, w: mpf(1) if k == 0 else E(w, mpf(k), Lam[k])
H = lambda k, w: E(w, k + mpf(1) / 2, Lam[k])
chi = lambda k, w: a(k, w) * b(k, w)

y = lambda s: matrix([[cos(s)], [sin(s) / 2]])
yp, ym = y(pi / 4), y(-pi / 4)


def expJT(s, v):
    # exp(-s J^T) v,  J^T = [[0,1/2],[-2,0]],  (J^T)^2 = -I
    JT = J.T
    return cos(s) * v - sin(s) * (JT * v)


def u(k, t):
    return exp(-N[k] * (t - tk[k])) * tens(y(-pi / 4 + al[k] * (t - tk[k])), n[k])


def vm(k, t):
    nn = (ym.T * ym)[0]
    return exp(N[k] * (t - tk[k])) * tens(expJT(al[k] * (t - tk[k]), ym) / nn, n[k])


def vp(k, t):
    nn = (yp.T * yp)[0]
    return exp(N[k] * (t - tk[k])) * tens(expJT(al[k] * (t - tk[k + 1]), yp) / nn, n[k])


P0 = [eps[k] / n[k] * sumop(J, n[k]) for k in range(3)]
c = [mpf(1)]
for k in range(2):
    c.append(c[k] * norm(u(k, tk[k + 1])) / norm(u(k + 1, tk[k + 1])))

worst = mpf(0)
for k in range(3):
    for t in [mpf('0.1'), mpf('0.77'), mpf('2.3')]:
        d = 2 ** n[k]
        du = matrix([diff(lambda s: u(k, s)[i], t) for i in range(d)])
        r = du + N[k] * (ident(d) - P0[k]) * u(k, t)
        worst = max(worst, norm(r) / norm(du))
        for v in (vm, vp):
            dv = matrix([diff(lambda s: v(k, s)[i], t) for i in range(d)])
            r = dv - N[k] * (ident(d) - P0[k].T) * v(k, t)
            worst = max(worst, norm(r) / norm(dv))
            worst = max(worst, abs((v(k, t).T * u(k, t))[0] - 1))
print('block solutions, adjoint solutions, pairing <v,u>=1: worst residual', mp.nstr(worst, 5))

# glued solution
dims = [2 ** m for m in n]
off = [0, dims[0], dims[0] + dims[1]]
D = sum(dims)


def assemble(parts):
    r = matrix(D, 1)
    for k in range(3):
        for i in range(dims[k]):
            r[off[k] + i] = parts[k][i]
    return r


def e_w(w):
    t = tt(w)
    return assemble([chi(k, w) * c[k] * N[k] * u(k, t) for k in range(3)])


def Ae_w(w):
    t = tt(w)
    return assemble([chi(k, w) * c[k] * u(k, t) for k in range(3)])


def f_w(w):
    t = tt(w)
    return assemble([diff(lambda s: chi(k, s), w) / T(w) * c[k] * u(k, t) for k in range(3)])


def ell_w(w):
    t = tt(w)
    parts = []
    for k in range(3):
        gm = G(k, w) - H(k, w)
        gp = H(k, w) - (G(k + 1, w) if k < 2 else 0)
        parts.append((gm * vm(k, t) + gp * vp(k, t)) / (c[k] * N[k]))
    return assemble(parts)


P0full = matrix(D, D)
for k in range(3):
    for i in range(dims[k]):
        for j in range(dims[k]):
            P0full[off[k] + i, off[k] + j] = P0[k][i, j]

worst = mpf(0)
for w in [mpf('0.3'), mpf('0.85'), mpf('0.98'), mpf('1.04'), mpf('1.5'), mpf('2.02')]:
    e, f, l = e_w(w), f_w(w), ell_w(w)
    S = (l.T * e)[0]
    Q = f * l.T / S
    dAe = matrix([diff(lambda s: Ae_w(s)[i], w) for i in range(D)]) / T(w)
    r = dAe + e - (P0full + Q) * e
    Ssum = sum(((G(k, w) - (G(k + 1, w) if k < 2 else 0)) * chi(k, w)) for k in range(3))
    worst = max(worst, norm(r) / norm(dAe), abs(S - Ssum))
print("glued solution: (Ae)' = -(I-P0-Q)e and S = sum g_k chi_k: worst residual", mp.nstr(worst, 5))
