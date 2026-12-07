"""Constants of the copied list (b_p), of (LT_p), and lower bounds for [w,v]_{p,p} and for the
uniform norm N, for dyadic step weights v, w on [0,1) at depth n (arrays of length 2^n).

Conventions (NOTE.md section 2):
  X_I = <v>_I, Y_I = <w>_I, Delta_I u = <u>_{I-} - <u>_{I+}, p_I = Delta_I v / X_I, q_I = Delta_I w / Y_I.
  B1 = max_I X_I Y_I^{p-1}
  B2 = max_J int_J (sum_{I in J} |Delta_I w|^2 1_I)^{p/2} v / w(J)
  B3 = max_J int_J (sum_{I in J} |Delta_I v|^2 1_I)^{p'/2} w / v(J)
  B4 = max_J int_J (sum_{I in J} |p_I q_I| Y_I 1_I)^{p} v / w(J)
  B5 = max_J int_J (sum_{I in J} |p_I q_I| X_I 1_I)^{p'} w / v(J)
  LT = max_J int_J (sum_{I in J} |Delta_I w|^2 X_I/Y_I 1_I)^{p/(p-2)} w / v(J)
Only intervals inside [0,1) are used (I subseteq J subseteq [0,1)); every J of level < n is tested.
"""
import numpy as np


def averages(u):
    n = int(np.log2(len(u)))
    A = [None] * (n + 1)
    A[n] = np.asarray(u, dtype=float)
    for l in range(n - 1, -1, -1):
        A[l] = 0.5 * (A[l + 1][0::2] + A[l + 1][1::2])
    return A


def jumps(A):
    n = len(A) - 1
    return [A[l + 1][0::2] - A[l + 1][1::2] for l in range(n)]


def testing_const(a, s, mu, nu_avg):
    """a[l]: array (2^l,) of nonnegative coefficients for intervals at level l (l < n).
    Returns max over J (level < n) of int_J (sum_{I subseteq J} a_I 1_I)^s dmu / nu(J),
    and the argmax (level, index). mu: leaf values (density, leaf length 2^-n).
    nu_avg[l]: averages of nu at level l."""
    n = len(a)
    N = 2 ** n
    T = np.zeros(N)
    best, arg = 0.0, None
    for l in range(n - 1, -1, -1):
        T = T + np.repeat(a[l], 2 ** (n - l))
        vals = (T ** s * mu).reshape(2 ** l, -1).sum(axis=1) / N
        ratio = vals / (nu_avg[l] * 2.0 ** (-l))
        i = int(np.argmax(ratio))
        if ratio[i] > best:
            best, arg = ratio[i], (l, i)
    return best, arg


def testing_max(lam, s, mu, nu_avg):
    """lam[l]: arrays (2^l,) for levels l = 0..n (including leaves).
    max over R (level < n) of int_R (max_{x in Q subseteq R} lam_Q)^s dmu / nu(R)."""
    n = len(lam) - 1
    N = 2 ** n
    T = np.array(lam[n], dtype=float)
    best = 0.0
    for l in range(n - 1, -1, -1):
        T = np.maximum(T, np.repeat(lam[l], 2 ** (n - l)))
        vals = (T ** s * mu).reshape(2 ** l, -1).sum(axis=1) / N
        ratio = vals / (nu_avg[l] * 2.0 ** (-l))
        best = max(best, float(np.max(ratio)))
    return best


def all_consts(v, w, p, which=("B1", "B2", "B3", "B4", "B5", "LT", "MT")):
    pp = p / (p - 1)
    X = averages(v)
    Y = averages(w)
    n = len(X) - 1
    dX = jumps(X)
    dY = jumps(Y)
    out = {}
    if "B1" in which:
        out["B1"] = max(float(np.max(X[l] * Y[l] ** (p - 1))) for l in range(n + 1))
    if "B2" in which:
        out["B2"] = testing_const([d ** 2 for d in dY], p / 2, v, Y)[0]
    if "B3" in which:
        out["B3"] = testing_const([d ** 2 for d in dX], pp / 2, w, X)[0]
    pq = [np.abs(dX[l] * dY[l]) / (X[l] * Y[l]) for l in range(n)]
    if "B4" in which:
        out["B4"] = testing_const([pq[l] * Y[l] for l in range(n)], p, v, Y)[0]
    if "B5" in which:
        out["B5"] = testing_const([pq[l] * X[l] for l in range(n)], pp, w, X)[0]
    if "LT" in which and p > 2:
        out["LT"] = testing_const([dY[l] ** 2 * X[l] / Y[l] for l in range(n)], p / (p - 2), w, X)[0]
    if "MT" in which and p > 2:
        out["MT"] = testing_max([X[l] * Y[l] for l in range(n + 1)], p / (p - 2), w, X)
    return out


def normalized(c, p):
    """Scale-invariant versions (invariant under v->s v, w->t w): divide by the right power of B1."""
    b1 = c["B1"]
    pp = p / (p - 1)
    res = {"B1": 1.0}
    if "B2" in c:
        res["B2"] = c["B2"] / b1
    if "B3" in c:
        res["B3"] = c["B3"] / b1 ** (pp - 1)
    if "B4" in c:
        res["B4"] = c["B4"] / b1
    if "B5" in c:
        res["B5"] = c["B5"] / b1 ** (pp - 1)
    if "LT" in c:
        res["LT"] = c["LT"] / b1 ** (2.0 / (p - 2))
    if "MT" in c:
        res["MT"] = c["MT"] / b1 ** (2.0 / (p - 2))
    return res


# ---------------------------------------------------------------- Haar machinery for norms
def haar_coeffs(F):
    """Return list over levels l<n of Delta_I F (difference of child averages), F leaf values."""
    return jumps(averages(F))


def apply_family(F, sigma):
    """T_sigma F restricted to I subseteq [0,1): sum_I sigma_I (F,h_I) h_I.
    (F,h_I)h_I = (1/2) Delta_I F (1_{I-} - 1_{I+})."""
    D = haar_coeffs(F)
    n = len(D)
    N = 2 ** n
    out = np.zeros(N)
    for l in range(n):
        c = 0.5 * sigma[l] * D[l]
        half = 2 ** (n - l - 1)
        pattern = np.concatenate([np.ones(half), -np.ones(half)])
        out += np.repeat(c, 2 ** (n - l)) * np.tile(pattern, 2 ** l)
    return out


def uniform_norm_lb(v, w, p, iters=200, restarts=5, seed=0, f0=None):
    """Lower bound for N = sup_sigma ||T_sigma(. w)||_{L^p(w)->L^p(v)} restricted to I subseteq [0,1),
    by alternating maximization of B(f,g)=sum_I |(fw,h_I)||(gv,h_I)| over f, g, sigma."""
    rng = np.random.default_rng(seed)
    n = int(np.log2(len(v)))
    N = 2 ** n
    pp = p / (p - 1)
    best = 0.0
    bestf = None
    for r in range(restarts):
        if r == 0 and f0 is not None:
            f = np.array(f0, dtype=float)
        else:
            f = rng.random(N) + (0.0 if r % 2 else 1.0)
        f /= (np.sum(np.abs(f) ** p * w) / N) ** (1 / p)
        val_old = -1
        for it in range(iters):
            Df = haar_coeffs(f * w)
            # optimal sigma for given f is chosen jointly with g: g maximizes ||T_sigma(fw)||_{L^p(v)}
            # alternate: sigma from (f,g); g from (f,sigma); f from (g,sigma)
            if it == 0:
                sigma = [np.ones_like(d) for d in Df]
            G = apply_family(f * w, sigma)
            nG = (np.sum(np.abs(G) ** p * v) / N) ** (1 / p)
            g = np.abs(G) ** (p - 1) * np.sign(G)
            g /= (np.sum(np.abs(g) ** pp * v) / N) ** (1 / pp) + 1e-300
            Dg = haar_coeffs(g * v)
            sigma = [np.sign(Df[l] * Dg[l]) + (Df[l] * Dg[l] == 0) for l in range(n)]
            H = apply_family(g * v, sigma)
            nH = (np.sum(np.abs(H) ** pp * w) / N) ** (1 / pp)
            f = np.abs(H) ** (pp - 1) * np.sign(H)
            f /= (np.sum(np.abs(f) ** p * w) / N) ** (1 / p) + 1e-300
            val = max(nG, nH)
            if abs(val - val_old) < 1e-12 * max(1, val):
                break
            val_old = val
        if val > best:
            best, bestf = val, f.copy()
    return best, bestf


def quadA_chain_lb(v, w, p, chain_levels=None):
    """Lower bound for [w,v]_{p,p} using sequences a_Q supported on ALL dyadic intervals, optimized by
    a simple nonlinear power iteration in the dual variables (sequence a_Q >= 0).
    LHS(a) = || (sum_Q a_Q^2 Y_Q^2 1_Q)^{1/2} ||_{L^p(v)}, RHS(a) = || (sum a_Q^2 1_Q)^{1/2} ||_{L^p(w)}."""
    X = averages(v)
    Y = averages(w)
    n = len(X) - 1
    N = 2 ** n

    def stack(c):  # c[l] arrays -> leaf values of sum_Q c_Q 1_Q
        out = np.zeros(N)
        for l in range(n + 1):
            out += np.repeat(c[l], 2 ** (n - l))
        return out

    def blocksum(f):  # leaf values -> integrals over each Q at each level
        res = [None] * (n + 1)
        res[n] = f / N
        for l in range(n - 1, -1, -1):
            res[l] = res[l + 1][0::2] + res[l + 1][1::2]
        return res

    rng = np.random.default_rng(1)
    best = 0.0
    for trial in range(4):
        a = [np.abs(1.0 / Y[l]) * (rng.random(2 ** l) if trial else 1.0) for l in range(n + 1)]
        for it in range(300):
            A2 = [a[l] ** 2 for l in range(n + 1)]
            L = stack([A2[l] * Y[l] ** 2 for l in range(n + 1)])
            R = stack(A2)
            lhs = (np.sum(L ** (p / 2) * v) / N) ** (1 / p)
            rhs = (np.sum(R ** (p / 2) * w) / N) ** (1 / p)
            ratio = lhs / rhs
            # gradient of log ratio wrt a_Q^2 : d/dA2_Q
            gL = blocksum(L ** (p / 2 - 1) * v)  # int_Q L^{p/2-1} v
            gR = blocksum(R ** (p / 2 - 1) * w)
            num = [Y[l] ** 2 * gL[l] / (lhs ** p) for l in range(n + 1)]
            den = [gR[l] / (rhs ** p) for l in range(n + 1)]
            # multiplicative update A2 <- A2 * (num/den)^{1/2}
            a = [a[l] * (np.maximum(num[l], 1e-300) / np.maximum(den[l], 1e-300)) ** 0.25 for l in range(n + 1)]
            if ratio > best:
                best = ratio
    return best
