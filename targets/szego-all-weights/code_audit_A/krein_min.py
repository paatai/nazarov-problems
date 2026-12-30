# Curated by Paata Ivanisvili
# Minimizer sigma_s computed in Krein's variable: xi_P = (1/pi) arg(P+B) on R, B = A sqrt(x^2-4) (upper side),
# P = -Phi' + (free polynomial of degree < d). The d free coefficients are found by Newton's method from the d
# moment conditions chi_j(xi_P) = chi_j(s), j<d.  This does not use the roots of rho_s (route of the constructor).
import numpy as np
import numpy.polynomial.polynomial as Pl
from lib_audit import *

GX, GW = np.polynomial.legendre.leggauss(14)

def graded_nodes(breaks, J=46):
    xs, ws = [], []
    for a, b in zip(breaks[:-1], breaks[1:]):
        h = (b - a) / 2
        if h <= 1e-15:
            continue
        e = h * 2.0 ** (-np.arange(0, J + 1))
        for i in range(J):
            lo, hi = e[i + 1], e[i]
            t = (hi - lo) / 2 * GX + (hi + lo) / 2
            w = (hi - lo) / 2 * GW
            xs += [a + t, b - t]; ws += [w, w]
        lo, hi = 0.0, e[J]
        t = (hi - lo) / 2 * GX + (hi + lo) / 2
        w = (hi - lo) / 2 * GW
        xs += [a + t, b - t]; ws += [w, w]
    return np.concatenate(xs), np.concatenate(ws)

class Sol:
    pass

def evalP(W, Pc, nchi=None):
    """returns everything needed: chi_0..chi_{nchi-1} (default d+2), Jacobian (d x d), S, D."""
    d = W.d
    nchi = d + 2 if nchi is None else nchi
    rP = Pl.polyroots(Pc)
    br = {-2.0, 2.0, 0.0}
    for z in W.zeros:
        br.add(float(z))
    for z in rP:
        if abs(z.imag) < 0.7 and -2 < z.real < 2:
            br.add(float(z.real))
    br = sorted(br)
    x, w = graded_nodes(br)
    sq = np.sqrt((2 - x) * (2 + x))
    Av = W.Aval(x)
    im = Av * sq
    re = Pl.polyval(x, Pc)
    xi = np.arctan2(im, re) / np.pi
    f = (x > 0) - xi
    chi = np.array([np.sum(w * f * x ** j) for j in range(nchi)])
    den = re ** 2 + im ** 2
    ker = im / den / np.pi
    mom = np.array([np.sum(w * ker * x ** j) for j in range(2 * d - 1)]) if d else np.zeros(0)
    # entropy part S = int log( sin(pi xi_0)/sin(pi xi) ) dnu, sin(pi xi)=im/sqrt(den), sin(pi xi_0)=sq/2
    ok = im > 0
    S = np.sum((w * im)[ok] * (np.log(sq[ok] / 2) - np.log(im[ok]) + 0.5 * np.log(den[ok]))) / (2 * np.pi)
    U = np.sum(w * (f * re - im / (2 * np.pi) * np.log(np.maximum(den, 1e-300))))
    # outside
    D = 0.0
    intervals = []
    poly = Pl.polysub(Pl.polymul(Pc, Pc), Pl.polymul(Pl.polymul(W.A, W.A), [-4.0, 0, 1.0]))
    # leading coefficients cancel (P~-Phi', B~Phi')
    rt = Pl.polyroots(np.trim_zeros(np.where(np.abs(poly) < 1e-13 * np.max(np.abs(poly)), 0, poly), 'b'))
    dP = Pl.polyder(Pc); dA = Pl.polyder(W.A) if d else np.zeros(1)
    d2P = Pl.polyder(dP) if len(dP) > 1 else np.zeros(1)
    def hfun(y, side):           # y=side*x>2 ; returns P+B
        xx = side * y
        return Pl.polyval(xx, Pc) + side * W.Aval(xx) * np.sqrt((y - 2) * (y + 2))
    def hder(y, side):           # d/dx (P+B)
        xx = side * y
        r = np.sqrt((y - 2) * (y + 2))
        return Pl.polyval(xx, dP) + side * (Pl.polyval(xx, dA) * r + W.Aval(xx) * xx / r)
    for side in (1, -1):
        cand = [side * r.real for r in rt if abs(r.imag) < 0.2 * abs(side * r.real - 2) + 1e-9 and side * r.real > 2 + 1e-14]
        grid = set()
        for c in cand:
            dist = c - 2
            for fct in (1e-3, 0.5, 0.9, 0.99, 0.999, 1.0, 1.001, 1.01, 1.1, 1.5, 3.0):
                grid.add(2 + dist * fct)
            # extremum of h near c by bisection on h' (in y)
            lo, hi = 2 + dist * 0.6, 2 + dist * 1.6
            flo, fhi = side * hder(lo, side), side * hder(hi, side)
            if flo * fhi < 0:
                for _ in range(100):
                    mid = (lo + hi) / 2
                    if flo * side * hder(mid, side) <= 0:
                        hi = mid
                    else:
                        lo = mid
                grid.add((lo + hi) / 2)
        grid = sorted(grid | {2 + 1e-13, 50.0} | {2 + 10.0 ** e for e in np.linspace(-10, 1.5, 47)})
        vals = [1.0 if side * hfun(y, side) > 0 else -1.0 for y in grid]     # sign; >0 on the right means m>0 there (Delta=1); left: m<0 (Delta=1)
        pts = [2.0]
        for y0, y1, v0, v1 in zip(grid[:-1], grid[1:], vals[:-1], vals[1:]):
            if v0 * v1 < 0:
                lo, hi = y0, y1
                for _ in range(200):
                    mid = (lo + hi) / 2
                    if mid == lo or mid == hi:
                        break
                    if v0 * side * hfun(mid, side) <= 0:
                        hi = mid
                    else:
                        lo = mid
                pts.append((lo + hi) / 2)
        pts.append(50.0)
        for a, b in zip(pts[:-1], pts[1:]):
            if b - a < 1e-15:
                continue
            m = (a + b) / 2
            if side * hfun(m, side) <= 0:
                continue
            if side == 1:
                intervals.append((a, b))
                chi += np.array([(b ** (j + 1) - a ** (j + 1)) / (j + 1) for j in range(nchi)])
                D += FA(W, b) - FA(W, a)
            else:
                lo, hi = -b, -a
                intervals.append((lo, hi))
                chi -= np.array([(hi ** (j + 1) - lo ** (j + 1)) / (j + 1) for j in range(nchi)])
                D += FA(W, lo) - FA(W, hi)
    # delta contributions to the Jacobian
    ends = set()
    for a, b in intervals:
        for e in (a, b):
            if abs(e) > 2 + 1e-15 and abs(e) < 49:
                ends.add(e)
    for e in ends:
        r = np.sqrt(e * e - 4); sg = np.sign(e)
        der = Pl.polyval(e, dP) + sg * (Pl.polyval(e, dA) * r + W.Aval(e) * e / r)
        if d:
            mom = mom + np.array([e ** j for j in range(2 * d - 1)]) / abs(der)
    Jac = np.array([[mom[i + j] for i in range(d)] for j in range(d)]) if d else np.zeros((0, 0))
    out = Sol()
    # outside part of U: int (1_{x>0}-xi_P)(P+B)dx over the intervals with Delta=1
    PI = Pl.polyint(Pc)
    for a, b in intervals:
        sg = 1.0 if a >= 2 - 1e-12 else -1.0
        intP = Pl.polyval(b, PI) - Pl.polyval(a, PI)
        intB = (FA(W, b) - FA(W, a)) if sg > 0 else -(FA(W, a) - FA(W, b))
        U += sg * (intP + intB)
    out.U = U
    out.chi, out.Jac, out.S, out.D, out.intervals, out.P = chi, Jac, S, D, intervals, Pc
    return out

def coeffs_from_moments(c):
    """(q_0,p_1,q_1,...,) from c_0..c_{2K}: Cholesky of the Hankel matrix (K+1)x(K+1)"""
    K = (len(c) - 1) // 2
    H = np.array([[c[i + j] for j in range(K + 1)] for i in range(K + 1)])
    L = np.linalg.cholesky(H).T   # H = L^T L, L upper
    p = [L[i + 1, i + 1] / L[i, i] for i in range(K)]
    q = []
    for i in range(K):
        q.append(L[i, i + 1] / L[i, i] - (L[i - 1, i] / L[i - 1, i - 1] if i > 0 else 0.0))
    return np.array(q), np.array(p)

def minimizer(W, q, p, tol=1e-13, P0=None):
    """q=(q_0..q_{k-1}), p=(p_1..p_k). returns Sol with .Psi=(q_k,p_{k+1}), .V, .g"""
    d = W.d
    chi_s = chi_from_moments(moments_from_coeffs(q, p, d))[:d] if d else np.zeros(0)
    best = None
    starts = [P0] if P0 is not None else []
    size = max(1e-6, np.max(np.abs(np.concatenate([np.atleast_1d(q), np.atleast_1d(p) - 1.0]))) if d else 1.0)
    for f0 in (1.0, 3.0, 0.3, 10.0, 0.1):
        for sgn in (1, -1):
            Pfree = -np.concatenate([[0.0], W.A])
            if d:
                Pfree[0] += sgn * f0 * size ** 2
            starts.append(Pfree)
    for Pstart in starts:
        Pc = Pstart.copy()
        out = evalP(W, Pc)
        res = out.chi[:d] - chi_s
        obj = out.U - np.dot(Pc[:d], chi_s)
        for it in range(300):
            nr = np.max(np.abs(res)) if d else 0.0
            if nr < tol:
                break
            step = np.linalg.solve(out.Jac + 1e-15 * np.trace(out.Jac) * np.eye(d), -res)
            slope = float(np.dot(step, res))
            lam = 1.0
            ok = False
            while lam > 1e-12:
                Pn = Pc.copy(); Pn[:d] += lam * step
                on = evalP(W, Pn)
                rn = on.chi[:d] - chi_s
                on_obj = on.U - np.dot(Pn[:d], chi_s)
                if on_obj <= obj + 1e-4 * lam * slope or np.max(np.abs(rn)) < 0.5 * nr:
                    ok = True
                    break
                lam /= 2
            if not ok:
                break
            Pc, out, res, obj = Pn, on, rn, on_obj
        val = np.max(np.abs(res)) if d else 0.0
        if best is None or val < best[0]:
            best = (val, out, res)
        if val < 1e-9:
            break
    out, res = best[1], best[2]
    out.res = np.max(np.abs(res)) if d else 0.0
    c = moments_from_chi(out.chi)
    qq, pp = coeffs_from_moments(c)
    out.coef = (qq, pp)
    out.Psi = np.array([qq[W.k], pp[W.k]])
    n = d + 2
    chi0 = chi_from_moments(catalan_moments(n)[:n + 1])
    ell = float(np.dot(W.dPhi, chi0 - out.chi))
    out.V = out.S - 0.5 * ell - 0.5 * out.D
    out.g = out.D
    return out

if __name__ == '__main__':
    # sanity: explicit case A=x^2,q=0: Psi=(0,1/p) for p>=1, (0,sqrt(2-p^2)) for p<=1
    W = Weight([0, 0])
    for p in (0.8, 0.95, 1.0, 1.05, 1.2):
        o = minimizer(W, [0.0], [p])
        print(p, o.Psi, 1 / p if p >= 1 else np.sqrt(2 - p * p), 'res', o.res, 'V', o.V, 'g', o.g)
