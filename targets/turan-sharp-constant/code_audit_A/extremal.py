# Curated by Paata Ivanisvili
# Common routines of the audit (python-flint, ball arithmetic).
# K(lam, R) = sup |p(R)|^2 / int_{-1}^{1} |p|^2,  p(t) = sum c_j exp(i lam_j t),  lam_j complex, distinct.
# If A_{kj} = int exp(i lam_j t) conj(exp(i lam_k t)) dt = 2 sinc(lam_j - conj(lam_k)) and v_j = exp(i lam_j R), then
#    K = v^T A^{-1} conj(v).
# The columns are normalised by exp(-Im lam_j) (the maximum of |exp(i lam_j t)| on [-1,1] is then 1); this does not change K.
from flint import arb, acb, acb_mat, ctx


def to_acb(z):
    if isinstance(z, acb):
        return z
    if isinstance(z, arb):
        return acb(z)
    z = complex(z)
    return acb(arb(z.real), arb(z.imag))


def gram(lam):
    n = len(lam)
    lc = [z.conjugate() for z in lam]
    s = [(-z.imag).exp() for z in lam]
    rows = []
    for k in range(n):
        rows.append([2 * (lam[j] - lc[k]).sinc() * s[j] * s[k] for j in range(n)])
    return acb_mat(rows), s


def K(lam, R):
    """arb enclosure of the extremal value for exact lam and exact R"""
    lam = [to_acb(z) for z in lam]
    R = R if isinstance(R, arb) else arb(R)
    n = len(lam)
    A, s = gram(lam)
    v = [(acb(0, 1) * lam[j] * R).exp() * s[j] for j in range(n)]
    b = acb_mat([[z.conjugate()] for z in v])
    x = A.solve(b)              # raises ZeroDivisionError if the ball matrix is not certified invertible
    t = acb(0)
    for j in range(n):
        t += v[j] * x[j, 0]
    return t.real


def K_certified(lam, R, start=192, maxprec=200000, tol='1e-9'):
    """doubles the precision until the relative radius is < tol; returns an arb"""
    prec = start
    while prec <= maxprec:
        ctx.prec = prec
        try:
            val = K(lam, R)
            if val.is_finite() and val > 0:
                rel = arb(val.rad()) / arb(val.mid())
                if rel < arb(tol):
                    return val
        except ZeroDivisionError:
            pass
        prec *= 2
    raise RuntimeError("precision limit reached")


def Kpoly(n, R):
    """the same extremal value for polynomials of degree <= n-1 (all lam_j coincide): sum_{k<n} (k+1/2) P_k(R)^2"""
    R = R if isinstance(R, arb) else arb(R)
    p0, p1 = arb(1), R
    s = arb(0)
    for k in range(n):
        s += (arb(2 * k + 1) / 2) * p0 * p0
        p0, p1 = p1, ((2 * k + 3) * R * p1 - (k + 1) * p0) / (k + 2)
    return s


def E(R):
    """arcosh R"""
    R = R if isinstance(R, arb) else arb(R)
    return (R + (R * R - 1).sqrt()).log()


def dist2(lam, a):
    """dist(e^{iat}, span{e^{i lam_j t}})^2 in L^2(-1,1), a real"""
    lam = [to_acb(z) for z in lam]
    a = to_acb(a)
    n = len(lam)
    A, s = gram(lam)
    b = [2 * (a - lam[k].conjugate()).sinc() * s[k] for k in range(n)]
    x = A.solve(acb_mat([[z] for z in b]))
    t = 2 * (a - a.conjugate()).sinc()
    for k in range(n):
        t -= b[k].conjugate() * x[k, 0]
    return t.real


def dist2_certified(lam, a, start=192, maxprec=200000, tol='1e-9'):
    prec = start
    while prec <= maxprec:
        ctx.prec = prec
        try:
            val = dist2(lam, a)
            if val.is_finite() and val > 0:
                rel = arb(val.rad()) / arb(val.mid())
                if rel < arb(tol):
                    return val
        except ZeroDivisionError:
            pass
        prec *= 2
    raise RuntimeError("precision limit reached")
