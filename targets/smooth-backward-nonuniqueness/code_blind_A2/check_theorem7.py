# Curated by Paata Ivanisvili
# Theorem 7: explicit check of the equation (Ax)' = -x + G(x) for the two solutions,
# with A not scalar on the blocks (random spectra inside (q^{-k-1}, q^{-k}]) and random subspaces F_k,
# and the size of the derivatives of rho^n.  Evidence only.
import random
from mpmath import mp, mpf, matrix, exp, log, diff, norm, qr, pi, quad

mp.dps = 30
random.seed(7)

eps = mpf(1) / 8
q = 1 + eps / 8
kc, k0 = 2, 3                       # clock block, first block
dims = {2: 2, 3: 5, 4: 6, 5: 6}     # dim H_k
n = {3: 3, 4: 4, 5: 4}              # dim F_k
tau = {k: mpf(1) / k ** 2 * 6 for k in (3, 4, 5)}
scale = 200                         # frequencies N_k = scale*q^k (A is divided by scale)
Nk = {k: scale * q ** k for k in dims}


def h(x):
    if x <= 0:
        return mpf(0)
    if x >= 1:
        return mpf(1)
    f = lambda s: exp(-1 / s)
    return f(x) / (f(x) + f(1 - x))


r = lambda s: mpf(1) / 2 - h(2 * (s - mpf(1) / 4)) / 4


def rand_orth(d):
    M = matrix(d, d)
    for i in range(d):
        for j in range(d):
            M[i, j] = mpf(random.gauss(0, 1))
    Q, R = qr(M)
    return Q


Ak, F = {}, {}
for k in dims:
    d = dims[k]
    O = rand_orth(d)
    D = matrix(d, d)
    for i in range(d):
        D[i, i] = (1 / q + (1 - 1 / q) * mpf(random.random())) / Nk[k]
    Ak[k] = O * D * O.T
    if k in n:
        F[k] = rand_orth(d)[:, 0:n[k]]
fc = rand_orth(dims[kc])[:, 0]

t0 = {3: mpf(0)}
for k in (3, 4, 5):
    t0[k + 1] = t0[k] + tau[k]
w = {k: tau[k + 1] / 16 for k in (3, 4)}

rho = lambda k, t: r((t - t0[k]) / tau[k])


def Pcirc(k, t):
    m = n[k]
    P = matrix(m, m)
    rr = rho(k, t)
    for i in range(m - 1):
        P[i, i + 1] = eps
    P[m - 1, 0] += eps * rr ** m
    dr = diff(lambda s: rho(k, s), t)
    for i in range(m):
        P[i, i] += i * dr / rr / Nk[k]
    return P


Imid = {k: quad(lambda s: 1 - eps * rho(k, s), [t0[k] + tau[k] * mpf(j) / 8 for j in range(2, 7)]) for k in (3, 4, 5)}


def expo(k, t):
    # int_{t_k}^t (1 - eps*rho_k); rho_k = 1/2 before t_k + tau_k/4 and = 1/4 after t_k + 3 tau_k/4
    s = (t - t0[k]) / tau[k]
    if s <= mpf(1) / 4:
        return (1 - eps / 2) * (t - t0[k])
    if s >= mpf(3) / 4:
        return (1 - eps / 2) * tau[k] / 4 + Imid[k] + (1 - eps / 4) * (t - t0[k] - 3 * tau[k] / 4)
    return (1 - eps / 2) * tau[k] / 4 + quad(lambda x: 1 - eps * rho(k, x), [t0[k] + tau[k] / 4, (t0[k] + tau[k] / 4 + t) / 2, t])


def u(k, t):
    rr = rho(k, t)
    return exp(-Nk[k] * expo(k, t)) * matrix([rr ** i for i in range(n[k])])


c = {3: mpf(1)}
for k in (3, 4):
    c[k + 1] = c[k] * norm(u(k, t0[k + 1])) / norm(u(k + 1, t0[k + 1]))

a = lambda k, t: mpf(1) if k == k0 else h((t - t0[k] + 2 * w[k - 1]) / w[k - 1])
b = lambda k, t: mpf(1) if k == 5 else 1 - h((t - t0[k + 1] - w[k]) / w[k])
chi = lambda k, t: a(k, t) * b(k, t)
ident = lambda d: matrix([[1 if i == j else 0 for j in range(d)] for i in range(d)])

order = [2, 3, 4, 5]
off, s = {}, 0
for k in order:
    off[k] = s
    s += dims[k]
DIM = s


def put(R, k, l, M):
    for i in range(M.rows):
        for j in range(M.cols):
            R[off[k] + i, off[l] + j] += M[i, j]


A = matrix(DIM, DIM)
for k in order:
    put(A, k, k, Ak[k])


def e(t):
    v = matrix(DIM, 1)
    for k in (3, 4, 5):
        x = chi(k, t)
        if x != 0:
            z = x * c[k] * (F[k] * u(k, t))
            for i in range(dims[k]):
                v[off[k] + i] = z[i]
    return v


def P(t):
    R = matrix(DIM, DIM)
    for k in (3, 4, 5):
        NA = Nk[k] * Ak[k]
        put(R, k, k, (ident(dims[k]) - NA) * F[k] * F[k].T + NA * F[k] * Pcirc(k, t) * F[k].T)
    for k in (3, 4):
        s = t - t0[k + 1]
        sig = Nk[k] * (1 - eps / 4) - Nk[k + 1] * (1 - eps / 2)
        up = F[k] * u(k, t0[k + 1])
        up = up / norm(up)
        un = F[k + 1] * u(k + 1, t0[k + 1])
        un = un / norm(un)
        if -2 * w[k] < s < -w[k]:
            put(R, k + 1, k, diff(lambda x: a(k + 1, x), t) * exp(sig * s) * (Ak[k + 1] * un) * up.T)
        if w[k] < s < 2 * w[k]:
            put(R, k, k + 1, diff(lambda x: b(k, x), t) * exp(-sig * s) * (Ak[k] * up) * un.T)
    return R


worst = mpf(0)
pts = [t0[3] + tau[3] * mpf('0.4'), t0[4] - mpf('1.5') * w[3], t0[4] - mpf('1.3') * w[3], t0[4], t0[4] + mpf('1.4') * w[3], t0[4] + tau[4] * mpf('0.55'),
       t0[5] - mpf('1.6') * w[4], t0[5] + mpf('1.7') * w[4], t0[5] + tau[5] * mpf('0.6')]
om = Nk[kc]
for t in pts:
    # x2 = exp(-om t) f_c , x1 = x2 + e ; G(x) = <x,f_c>(I - om A) f_c + P(t(<x,f_c>)) x_b
    fcv = matrix(DIM, 1)
    for i in range(dims[kc]):
        fcv[off[kc] + i] = fc[i]
    x1 = lambda s: exp(-om * s) * fcv + e(s)
    dAx = matrix([diff(lambda s: (A[i, :] * x1(s))[0], t) for i in range(DIM)])
    eta = (fcv.T * x1(t))[0]
    tt = -log(eta) / om
    G = eta * (fcv - om * (A * fcv)) + P(tt) * e(t)
    res = norm(dAx + x1(t) - G)
    dAe = matrix([diff(lambda s: (A[i, :] * e(s))[0], t) for i in range(DIM)])
    res_e = norm(dAe + e(t) - P(t) * e(t)) / norm(dAe)
    worst = max(worst, res_e, res / norm(dAx))
print('equation for e and for x1 (clock inside H, A not scalar): worst relative residual', mp.nstr(worst, 5))

# derivatives of rho^n: sup |d^l/ds^l r(s)^n| * 2^n / n^l should stay bounded in n
for l in (1, 2, 3):
    row = []
    for nn in (5, 10, 20, 40):
        g = lambda s: r(s) ** nn
        row.append(max(abs(diff(g, mpf(j) / 40, l)) for j in range(10, 31)) * mpf(2) ** nn / mpf(nn) ** l)
    print('l =', l, [mp.nstr(x, 4) for x in row])
