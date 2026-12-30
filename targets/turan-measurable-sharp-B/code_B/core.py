# Curated by Paata Ivanisvili
# L2 extremal problem for exponential sums on a finite union of intervals.
#   K_{Lambda,E}(x,x) = sup |p(x)|^2 / int_E |p|^2 ,  p in span{ e^{i lam_j t} },  E = union of [a_i,b_i]
# Value, gradient in lambda, gradient in the endpoints, extremal function.  High precision with python-flint.
import numpy as np
from flint import acb, arb, acb_mat, ctx

ONE = acb(1)
II = acb(0, 1)


def w0(d, ivs):
    """int_E e^{i d t} dt and int_E i t e^{i d t} dt for d != 0 (arb), ivs list of (arb a, arb b)"""
    s = acb(0)
    s1 = acb(0)
    for a, b in ivs:
        ea = acb(0, d * a).exp()
        eb = acb(0, d * b).exp()
        q = (eb - ea) / (II * d)
        s += q
        # int_a^b i t e^{idt} dt = [t e^{idt}/d]_a^b - (1/d) int e^{idt} dt
        s1 += (b * eb - a * ea) / d - q / d
    return s, s1


def extremal(lam, ivs, x=0.0, prec=300, grad=True):
    """returns dict with logK, grad_lam, grad_end (list of (dK/da, dK/db)/K), coefficients y (extremal function normalised to int_E |p|^2 = 1)"""
    ctx.prec = prec
    n = len(lam)
    L = [arb(float(v)) if not isinstance(v, arb) else v for v in lam]
    X = arb(float(x)) if not isinstance(x, arb) else x
    iv = [((arb(float(a)) if not isinstance(a, arb) else a) - X, (arb(float(b)) if not isinstance(b, arb) else b) - X) for a, b in ivs]
    W = acb_mat(n, n)
    D = [[None] * n for _ in range(n)]
    tot = arb(0)
    m1 = arb(0)
    for a, b in iv:
        tot += b - a
        m1 += (b * b - a * a) / 2
    for j in range(n):
        W[j, j] = acb(tot)
        D[j][j] = acb(0, m1)
        for k in range(j + 1, n):
            s, s1 = w0(L[k] - L[j], iv)
            W[j, k] = s
            W[k, j] = s.conjugate()
            D[j][k] = s1
            D[k][j] = s1.conjugate() * (1)  # value at -(d): conj( int i t e^{idt} )*(-1)... handled below
    # int_E i t e^{-i d t} dt = - conj( int_E i t e^{i d t} dt )
    for j in range(n):
        for k in range(j):
            D[j][k] = -(D[k][j].conjugate())
    rhs = acb_mat(n, 1, [ONE] * n)
    y = W.solve(rhs)
    K = acb(0)
    for j in range(n):
        K += y[j, 0]
    Kr = K.real
    out = dict(K=Kr, logK=float(Kr.mid().log()) if Kr > 0 else float('nan'), rad=float(Kr.rad()) / max(1e-300, abs(float(Kr.mid()))) if False else None)
    yl = [y[j, 0] for j in range(n)]
    out['y'] = yl
    out['L'] = L
    out['X'] = X
    if grad:
        g = np.zeros(n)
        for k in range(n):
            s = acb(0)
            for j in range(n):
                s += yl[j].conjugate() * D[j][k]
            g[k] = float((-2 * (yl[k] * s).real / Kr).mid())
        out['grad'] = g
        ge = []
        for a, b in iv:
            fa = feval(yl, L, a)
            fb = feval(yl, L, b)
            ge.append((float(((fa.abs_upper() ** 2) / Kr).mid()), -float(((fb.abs_upper() ** 2) / Kr).mid())))
        out['grad_end'] = ge
    return out


def feval(yl, L, t):
    """f(t) = sum y_k e^{i lam_k t} at the shifted argument t (arb)"""
    s = acb(0)
    for yk, lk in zip(yl, L):
        s += yk * acb(0, lk * t).exp()
    return s


def u_values(out, ts):
    """(1/2) log( |f(t)|^2 / K ) on a grid of (unshifted) points: log|p| for p normalised in L2(E)"""
    r = []
    for t in ts:
        v = feval(out['y'], out['L'], arb(float(t)) - out['X'])
        a2 = (v.real * v.real + v.imag * v.imag) / out['K']
        m = a2.mid()
        r.append(0.5 * float(m.log().mid()) if m > 0 else -1e9)
    return np.array(r)


def logK_poly(n, ivs, x=0.0, prec=400):
    """polynomials of degree n-1: Gram matrix of monomials (scaled)"""
    ctx.prec = prec
    X = arb(float(x))
    iv = [(arb(float(a)) - X, arb(float(b)) - X) for a, b in ivs]
    from flint import arb_mat
    G = arb_mat(n, n)
    mom = []
    for k in range(2 * n - 1):
        s = arb(0)
        for a, b in iv:
            s += (b ** (k + 1) - a ** (k + 1)) / (k + 1)
        mom.append(s)
    for i in range(n):
        for j in range(n):
            G[i, j] = mom[i + j]
    rhs = arb_mat(n, 1, [arb(1)] + [arb(0)] * (n - 1))
    y = G.solve(rhs)
    return float(y[0, 0].mid().log())


def progression(n, h):
    return [2 * np.pi * k / h for k in range(n)]


if __name__ == '__main__':
    import time
    rng = np.random.default_rng(0)
    for n in (8, 16, 24):
        lam = np.sort(rng.uniform(0, n, size=n))
        ivs = [(1.0, 1.5), (2.0, 2.5)]
        t = time.time()
        o = extremal(lam, ivs, 0.0, prec=300)
        t1 = time.time() - t
        # finite-difference check of the gradient
        k = 3
        e = 1e-6
        lp = lam.copy(); lp[k] += e
        lm = lam.copy(); lm[k] -= e
        fd = (extremal(lp, ivs, 0.0, 300, False)['logK'] - extremal(lm, ivs, 0.0, 300, False)['logK']) / (2 * e)
        e = 1e-6
        fb = (extremal(lam, [(1.0, 1.5 + e), (2.0, 2.5)], 0.0, 300, False)['logK'] - extremal(lam, [(1.0, 1.5 - e), (2.0, 2.5)], 0.0, 300, False)['logK']) / (2 * e)
        print(n, 'time %.3f' % t1, 'logK', o['logK'], 'grad', o['grad'][k], 'fd', fd, 'end', o['grad_end'][0][1], fb)
    print('poly', logK_poly(10, [(1.0, 1.5), (2.0, 2.5)]), extremal([1e-3 * k for k in range(10)], [(1.0, 1.5), (2.0, 2.5)], 0.0, 600, False)['logK'])
