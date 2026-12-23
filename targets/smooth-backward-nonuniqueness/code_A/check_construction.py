# Curated by Paata Ivanisvili
"""Multi-precision check of the construction in constructor_A.md (Section 3), a few blocks.

Everything is computed from the DEFINITIONS (Gaussian derivatives, cut-offs, rank-one operators),
not from the identities that the proof derives.  Checked at sample times:
  (1) the linear equation  (A e)' = -(I - cS - R(t)) e   (relative residual; e' by a central
      difference formula of order 12 in 80-digit arithmetic),
  (2) ||R(t)|| on every block against the bound  C exp(-d_k/4),
  (3) sizes of the first derivatives of R (finite differences) against ||R^{(m)}|| <= C^{m+1} (m!)^{s'}
      mu_{k+1}^{(1-alpha)m} exp(-d_k/4),
  (4) the nonlinear equation for x_1 = (exp(-t), delta e(t)),
  (5) e(t) != 0 and the decay of |e| from block to block.
Usage: python3 check_construction.py [gamma] [d_min] [nblocks]
"""
import sys
import mpmath as mp

mp.mp.dps = 80
gamma = mp.mpf(sys.argv[1]) if len(sys.argv) > 1 else mp.mpf(1) / 4
dmin = int(sys.argv[2]) if len(sys.argv) > 2 else 24
nblocks = int(sys.argv[3]) if len(sys.argv) > 3 else 4

c = gamma / 2
q = 1 + c / 8
alpha = mp.mpf(1) / 2
k0 = int(mp.ceil(mp.log(mp.mpf(dmin)) / (alpha * mp.log(q))))
ks = list(range(k0, k0 + nblocks + 1))          # the last block is only switched on, never off
mu = {k: q ** k for k in ks}
d = {k: int(mp.ceil(mu[k] ** alpha)) for k in ks}
L = {k: 64 * d[k] for k in ks}
T = {k: L[k] / (c * mu[k]) for k in ks}
tau = {k0: mp.mpf(0)}
sigma, theta = {}, {}
sigma[k0 - 1] = -mp.mpf(3) / 8 * T[k0]
theta[k0 - 1] = T[k0] / 8
for k in ks[:-1]:
    tau[k + 1] = tau[k] + mp.mpf(3) / 8 * (T[k] + T[k + 1])
    sigma[k] = tau[k] + mp.mpf(3) / 8 * T[k]
    theta[k] = min(T[k], T[k + 1]) / 8
klast = ks[-1]
sigma[klast] = tau[klast] + mp.mpf(3) / 8 * T[klast]
theta[klast] = T[klast] / 8


def h(x):
    """smooth step: 0 for x<=0, 1 for x>=1"""
    if x <= 0:
        return mp.mpf(0)
    if x >= 1:
        return mp.mpf(1)
    a, b = mp.exp(-1 / x), mp.exp(-1 / (1 - x))
    return a / (a + b)


def dh(x):
    if x <= 0 or x >= 1:
        return mp.mpf(0)
    a, b = mp.exp(-1 / x), mp.exp(-1 / (1 - x))
    da, db = a / x ** 2, -b / (1 - x) ** 2
    return (da * b - a * db) / (a + b) ** 2


def chi_on(k, t):   # switch-on factor of block k (block k0 is on from the start)
    if k == k0:
        return mp.mpf(1)
    return h((t - sigma[k - 1] + theta[k - 1] / 2) / (theta[k - 1] / 4))


def chi_off(k, t):
    return h((sigma[k] + theta[k] / 2 - t) / (theta[k] / 4))


def dchi_on(k, t):
    if k == k0:
        return mp.mpf(0)
    return dh((t - sigma[k - 1] + theta[k - 1] / 2) / (theta[k - 1] / 4)) / (theta[k - 1] / 4)


def dchi_off(k, t):
    return -dh((sigma[k] + theta[k] / 2 - t) / (theta[k] / 4)) / (theta[k] / 4)


def eta(k, t):
    return (h((t - sigma[k - 1] + theta[k - 1]) / (theta[k - 1] / 2))
            * h((sigma[k] + theta[k] - t) / (theta[k] / 2)))


def F_derivs(k, s):
    """F_k^{(i)}(s), i=0..d_k, F_k = exp(-s^2/(2L)), from F'=-(s/L)F differentiated i times"""
    Lk = L[k]
    out = [mp.exp(-s * s / (2 * Lk))]
    out.append(-s / Lk * out[0])
    for i in range(1, d[k]):
        out.append(-(s * out[i] + i * out[i - 1]) / Lk)
    return out


def v(k, t):
    s = c * mu[k] * (t - tau[k])
    Fd = F_derivs(k, s)
    pref = mp.exp(-mu[k] * (t - tau[k]))
    return [pref * Fd[d[k] - j] for j in range(1, d[k] + 1)]


def ell(k, t):
    s = c * mu[k] * (t - tau[k])
    return mp.exp(-mu[k] * (t - tau[k]) - s * s / (2 * L[k]))


a = {k0: mp.mpf(1)}
for k in ks[:-1]:
    a[k + 1] = a[k] * ell(k, sigma[k]) / ell(k + 1, sigma[k])

off = {}
N = 0
for k in ks:
    off[k] = N
    N += d[k]


def e(t):
    out = [mp.mpf(0)] * N
    for k in ks:
        x = chi_on(k, t) * chi_off(k, t)
        if x != 0:
            vk = v(k, t)
            for j in range(d[k]):
                out[off[k] + j] = a[k] * x * vk[j]
    return out


def R_terms(t):
    """list of (row vector dict {index: value}, column index): R = sum u (x) phi"""
    terms = []
    for k in ks:
        et = eta(k, t)
        if et != 0:
            s = c * mu[k] * (t - tau[k])
            Fd = F_derivs(k, s)
            terms.append(({off[k]: et * c * Fd[d[k]] / Fd[0]}, off[k] + d[k] - 1))
    for k in ks[:-1]:
        x = dchi_on(k + 1, t)
        if x != 0:
            vk = v(k + 1, t)
            fac = x * a[k + 1] / (a[k] * ell(k, t)) / mu[k + 1]
            terms.append(({off[k + 1] + j: fac * vk[j] for j in range(d[k + 1])}, off[k] + d[k] - 1))
        x = dchi_off(k, t)
        if x != 0:
            vk = v(k, t)
            fac = x * a[k] / (a[k + 1] * ell(k + 1, t)) / mu[k]
            terms.append(({off[k] + j: fac * vk[j] for j in range(d[k])}, off[k + 1] + d[k + 1] - 1))
    return terms


def norm(x):
    return mp.sqrt(mp.fsum(y * y for y in x))


def R_dense(t):
    M = {}
    for u, col in R_terms(t):
        for i, val in u.items():
            M[(i, col)] = M.get((i, col), mp.mpf(0)) + val
    return M


def hs(M):
    return mp.sqrt(mp.fsum(val * val for val in M.values()))


def lincomb(Ms, ws):
    M = {}
    for A_, w in zip(Ms, ws):
        for key, val in A_.items():
            M[key] = M.get(key, mp.mpf(0)) + w * val
    return M


# central difference weights of order 12 for the first derivative
def cd_weights(p=6):
    w = {}
    for m in range(1, p + 1):
        w[m] = mp.mpf(2) * (-1) ** (m + 1) * mp.factorial(p) ** 2 / (m * mp.factorial(p - m) * mp.factorial(p + m)) / 2
    return w


W = cd_weights()


def ddt_vec(f, t, step):
    acc = None
    for m, w in W.items():
        fp, fm = f(t + m * step), f(t - m * step)
        dv = [w * (x - y) for x, y in zip(fp, fm)]
        acc = dv if acc is None else [x + y for x, y in zip(acc, dv)]
    return [x / step for x in acc]


def residual(t):
    et = e(t)
    de = ddt_vec(e, t, mp.mpf(10) ** (-7) / mu[klast])
    rhs = [mp.mpf(0)] * N
    for k in ks:
        for j in range(d[k]):
            i = off[k] + j
            rhs[i] = -et[i] + (c * et[i - 1] if j > 0 else 0)
    for u, col in R_terms(t):
        for i, val in u.items():
            rhs[i] += val * et[col]
    res = []
    for k in ks:
        for j in range(d[k]):
            i = off[k] + j
            res.append(de[i] / mu[k] - rhs[i])
    return norm(res) / norm(et), norm(et)


print("gamma=%s c=%s q=%s alpha=%s k0=%d" % (mp.nstr(gamma, 5), mp.nstr(c, 5), mp.nstr(q, 7), mp.nstr(alpha, 3), k0))
for k in ks:
    print(" block k=%d  mu=%s d=%d L=%d T=%s tau=%s" % (k, mp.nstr(mu[k], 8), d[k], L[k], mp.nstr(T[k], 6), mp.nstr(tau[k], 8)))

worst = mp.mpf(0)
print("\n(1),(2),(5): relative residual of the ODE, ||R(t)||_HS, bound, log|e(t)|")
for k in ks[:-1]:
    pts = {
        "tau_k": tau[k] if k > k0 else tau[k] + T[k] / 50,
        "before switch": sigma[k] - theta[k] * mp.mpf("0.75"),
        "switch-on(k+1)": sigma[k] - theta[k] * mp.mpf("0.40"),
        "switch-on late": sigma[k] - theta[k] * mp.mpf("0.27"),
        "sigma_k": sigma[k],
        "switch-off early": sigma[k] + theta[k] * mp.mpf("0.27"),
        "switch-off(k)": sigma[k] + theta[k] * mp.mpf("0.40"),
        "after": sigma[k] + theta[k] * mp.mpf("0.75"),
    }
    for name, t in pts.items():
        r, ne = residual(t)
        worst = max(worst, r)
        Rn = hs(R_dense(t))
        print("  k=%d %-17s t=%-12s res=%-10s |R|=%-11s exp(-d/4)=%-10s log|e|=%s"
              % (k, name, mp.nstr(t, 9), mp.nstr(r, 3), mp.nstr(Rn, 4), mp.nstr(mp.exp(-mp.mpf(d[k]) / 4), 3), mp.nstr(mp.log(ne), 9)))
print("worst relative residual: %s" % mp.nstr(worst, 5))

print("\n(2'),(3): sup over a grid of ||R||, ||R'||, ||R''||, ||R'''|| on block k (HS norm), and the same divided by")
print("          (mu_{k+1}^{1-alpha})^m exp(-d_k/4)   [should stay below C^{m+1} (m!)^{s'}, uniformly in k]")
for k in ks[:-1]:
    sup = [mp.mpf(0)] * 4
    lo, hi = (sigma[k - 1] + theta[k - 1] if k > k0 else mp.mpf(0)), sigma[k] + theta[k]
    grid = [lo + (hi - lo) * mp.mpf(i) / 24 for i in range(25)] + \
           [sigma[k] + theta[k] * (mp.mpf(i) / 48) for i in list(range(-24, -11)) + list(range(12, 25))]
    for t in grid:
        st = theta[k] / 2000
        Ms = [R_dense(t + m * st) for m in (-2, -1, 0, 1, 2)]
        vals = [hs(Ms[2]),
                hs(lincomb(Ms, [mp.mpf(1) / 12, -mp.mpf(2) / 3, 0, mp.mpf(2) / 3, -mp.mpf(1) / 12])) / st,
                hs(lincomb(Ms, [-mp.mpf(1) / 12, mp.mpf(4) / 3, -mp.mpf(5) / 2, mp.mpf(4) / 3, -mp.mpf(1) / 12])) / st ** 2,
                hs(lincomb(Ms, [-mp.mpf(1) / 2, 1, 0, -1, mp.mpf(1) / 2])) / st ** 3]
        sup = [max(x, y) for x, y in zip(sup, vals)]
    scale = [(mu[k] * q) ** ((1 - alpha) * m) * mp.exp(-mp.mpf(d[k]) / 4) for m in range(4)]
    print("  k=%d d=%d sup: %s   normalized: %s" % (k, d[k], [mp.nstr(x, 4) for x in sup], [mp.nstr(x / y, 4) for x, y in zip(sup, scale)]))

print("\n(4): nonlinear equation for x_1=(e^{-t}, delta e(t)), theta_r(u)=u*beta(|u|^2/r^2), Psi(y)=P(-log y)")
r = mp.mpf(1) / 100


def beta(z):
    return 1 - h((z - 1) / 3)


supe = max(norm(e(t)) for t in [mp.mpf(0), T[k0] / 100, T[k0] / 10])
delta = r / (4 * supe)
for t in [tau[k0] + T[k0] / 7, sigma[k0] - theta[k0] * mp.mpf("0.37"), sigma[k0] + theta[k0] * mp.mpf("0.41"), tau[k0 + 1]]:
    y = mp.exp(-t)
    et = e(t)
    u = [delta * x for x in et]
    nu2 = mp.fsum(x * x for x in u)
    th = [x * beta(nu2 / r ** 2) for x in u]
    tt = -mp.log(y)
    G = [mp.mpf(0)] * N
    for k in ks:
        for j in range(1, d[k]):
            G[off[k] + j] = c * th[off[k] + j - 1]
    for uu, col in R_terms(tt):
        for i, val in uu.items():
            G[i] += val * th[col]
    de = ddt_vec(e, t, mp.mpf(10) ** (-7) / mu[klast])
    res = []
    for k in ks:
        for j in range(d[k]):
            i = off[k] + j
            res.append(delta * de[i] / mu[k] + u[i] - G[i])
    print("  t=%s relative residual (second component) %s ; first component y'=-y exact" % (mp.nstr(t, 8), mp.nstr(norm(res) / norm(u), 3)))
