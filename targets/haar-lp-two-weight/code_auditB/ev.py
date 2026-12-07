"""Independent evaluator (hostile audit of constructor B). Dyadic step weights on [0,1) at depth n
(leaf arrays of length 2^n). Level l has 2^l intervals; leaves are level n. Only intervals inside [0,1).

Conventions (constructor_B.md section 0 / NOTE section 2):
  X = <v>, Y = <w>, Delta_I u = <u>_{I-} - <u>_{I+}, p_I = Delta v / X, q_I = Delta w / Y,
  Lambda = X Y, eta = X Y^{p-1}.
"""
import numpy as np


def avgs(u):
    u = np.asarray(u, float)
    n = int(round(np.log2(len(u))))
    A = [None] * (n + 1)
    A[n] = u.copy()
    for l in range(n - 1, -1, -1):
        A[l] = 0.5 * (A[l + 1][0::2] + A[l + 1][1::2])
    return A


def dlt(A):
    return [A[l + 1][0::2] - A[l + 1][1::2] for l in range(len(A) - 1)]


def up(arr, n, l):
    """values on level-l intervals -> leaf array"""
    return np.repeat(arr, 2 ** (n - l))


def blocks(leaf, n, l):
    """integral (leaf measure 2^-n) over each level-l interval"""
    return leaf.reshape(2 ** l, -1).sum(axis=1) / 2 ** n


def test_sum(coef, s, mu, nuA, n):
    """sup_J int_J (sum_{I subseteq J, I non-leaf} coef_I 1_I)^s dmu / nu(J); coef[l] for l<n."""
    T = np.zeros(2 ** n)
    best = 0.0
    for l in range(n - 1, -1, -1):
        T = T + up(coef[l], n, l)
        val = blocks(T ** s * mu, n, l) / (nuA[l] * 2.0 ** -l)
        best = max(best, float(val.max()))
    return best


def test_max(lam, s, mu, nuA, n):
    """sup_R int_R (max_{x in Q subseteq R} lam_Q)^s dmu / nu(R); lam[l] for l<=n."""
    T = up(lam[n], n, n).astype(float)
    best = float(np.max(T ** s * mu / nuA[n]))  # R = a leaf
    for l in range(n - 1, -1, -1):
        T = np.maximum(T, up(lam[l], n, l))
        val = blocks(T ** s * mu, n, l) / (nuA[l] * 2.0 ** -l)
        best = max(best, float(val.max()))
    return best


def consts(v, w, p):
    pp = p / (p - 1)
    X, Y = avgs(v), avgs(w)
    n = len(X) - 1
    dX, dY = dlt(X), dlt(Y)
    c = {}
    c["B1"] = max(float((X[l] * Y[l] ** (p - 1)).max()) for l in range(n + 1))
    c["B2"] = test_sum([d ** 2 for d in dY], p / 2, v, Y, n)
    c["B3"] = test_sum([d ** 2 for d in dX], pp / 2, w, X, n)
    pq = [np.abs(dX[l] * dY[l]) / (X[l] * Y[l]) for l in range(n)]
    c["B4"] = test_sum([pq[l] * Y[l] for l in range(n)], p, v, Y, n)
    c["B5"] = test_sum([pq[l] * X[l] for l in range(n)], pp, w, X, n)
    c["MS"] = test_max(X, pp, w, X, n)
    if p > 2:
        rp = p / (p - 2)
        c["LT"] = test_sum([dY[l] ** 2 * X[l] / Y[l] for l in range(n)], rp, w, X, n)
        c["MT"] = test_max([X[l] * Y[l] for l in range(n + 1)], rp, w, X, n)
    return c


def thm3_rhs(c, p):
    pp = p / (p - 1); r = p / 2; rp = p / (p - 2); beta = max(p, pp) - 1
    A2 = (beta / 2 * c["B3"] ** (1 / pp) + 0.25 * c["B5"] ** (1 / pp)) ** pp
    MSb = 8 ** pp * c["B1"] ** (1 / (p - 1)) + (8 / 3) ** pp * A2
    return dict(A2bound=A2, MSbound=MSb, MTbound=c["B1"] ** (rp / (p - 1)) * MSb,
                QA2rp_bound=r ** rp * c["B1"] ** (rp / (p - 1)) * MSb)


# ------------------------------------------------------------- quadratic A_p (lower bound by ascent)
def quadA_lb(v, w, p, iters=400, seed=0, init=None):
    """max over b_Q >= 0 of ||sum b_Q Y_Q^2 1_Q||_{L^r(v)} / ||sum b_Q 1_Q||_{L^r(w)} ( = [w,v]^2 at the sup),
    over all dyadic Q of levels 0..n. L-BFGS on log-ratio with b = exp(theta)."""
    from scipy.optimize import minimize
    r = p / 2
    Y = avgs(w)
    n = len(Y) - 1
    N = 2 ** n
    sizes = [2 ** l for l in range(n + 1)]
    offs = np.cumsum([0] + sizes)

    def unpack(t):
        return [t[offs[l]:offs[l + 1]] for l in range(n + 1)]

    def stack(c):
        out = np.zeros(N)
        for l in range(n + 1):
            out += up(c[l], n, l)
        return out

    def f(theta):
        b = [np.exp(x) for x in unpack(theta)]
        Lf = stack([b[l] * Y[l] ** 2 for l in range(n + 1)])
        Rf = stack(b)
        nl = np.sum(Lf ** r * v) / N
        nr = np.sum(Rf ** r * w) / N
        val = (np.log(nl) - np.log(nr)) / r
        gl = Lf ** (r - 1) * v
        gr = Rf ** (r - 1) * w
        g = []
        for l in range(n + 1):
            bl = blocks(gl, n, l) * Y[l] ** 2 / nl - blocks(gr, n, l) / nr
            g.append(bl * b[l])
        return -val, -np.concatenate(g)

    rng = np.random.default_rng(seed)
    best = -np.inf
    starts = []
    if init is not None:
        starts.append(init)
    starts.append(np.concatenate([np.log(np.maximum(Y[l], 1e-300) ** -2) * 0 + 0.0 for l in range(n + 1)]))
    starts.append(rng.standard_normal(offs[-1]))
    starts.append(np.concatenate([np.log((avgs(v)[l] * Y[l]) ** (p / (p - 2) - 1) + 1e-300) for l in range(n + 1)]))
    for t0 in starts:
        res = minimize(f, t0, jac=True, method="L-BFGS-B", options=dict(maxiter=iters))
        best = max(best, -res.fun)
    return float(np.exp(best))  # = ratio, a lower bound for [w,v]_{p,p}^2


# ------------------------------------------------------------- random weights
def cascade(n, s, rng, cmax=0.98):
    u = np.ones(1)
    for l in range(n):
        t = np.clip(np.tanh(s * rng.standard_normal(2 ** l)), -cmax, cmax)
        new = np.empty(2 ** (l + 1))
        new[0::2] = u * (1 + t)
        new[1::2] = u * (1 - t)
        u = new
    return u
