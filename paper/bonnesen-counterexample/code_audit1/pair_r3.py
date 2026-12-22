# Curated by Paata Ivanisvili
"""Independent numerical construction of a pair K_1, K_2 in R^3 (d = 3, m = 1/2) with the same functions M and P (paper audit 1).
K_1: H_1 = 1 + sum_j h_j y^{2j+1}, j = 1..4, with double precision numbers h_j (exact by definition), from the family (6.7) of the paper with
Delta(w) = w (w-1)^2 (w-b); mu and lambda are solved numerically such that T(y0) = y0, T'(y0) = 1.
K_2: p^2(+-y) = p_1^2(+-y) +- zeta(y), zeta piecewise polynomial (Chebyshev coefficients in double-double arithmetic) on graded panels in [y0,1].
Residuals are computed in double-double arithmetic (about 31 digits), the Jacobian (formula of Lemma 3.3) in double precision."""
import numpy as np, math, sys, pickle, time
import mpmath as mp
mp.mp.dps = 40
# ---------------------------------------------------------------- double-double arrays
class DD:
    __slots__ = ('h', 'l'); __array_priority__ = 1000
    def __init__(s, h, l=None): s.h = np.asarray(h, float); s.l = np.zeros_like(s.h) if l is None else np.asarray(l, float)
    @staticmethod
    def ts(a, b): s = a + b; bb = s - a; return s, (a - (s - bb)) + (b - bb)
    @staticmethod
    def qs(a, b): s = a + b; return s, b - (s - a)
    @staticmethod
    def tp(a, b):
        p = a * b; t = 134217729.0 * a; ah = t - (t - a); al = a - ah; t = 134217729.0 * b; bh = t - (t - b); bl = b - bh
        return p, ((ah * bh - p) + ah * bl + al * bh) + al * bl
    def __neg__(s): return DD(-s.h, -s.l)
    def __add__(s, o):
        o = o if isinstance(o, DD) else DD(o); a, e = DD.ts(s.h, o.h); c, f = DD.ts(s.l, o.l); e = e + c; a, e = DD.qs(a, e); e = e + f; return DD(*DD.qs(a, e))
    __radd__ = __add__
    def __sub__(s, o): return s + (-o if isinstance(o, DD) else DD(-np.asarray(o, float)))
    def __rsub__(s, o): return (-s) + o
    def __mul__(s, o):
        o = o if isinstance(o, DD) else DD(o); p, e = DD.tp(s.h, o.h); e = e + (s.h * o.l + s.l * o.h); return DD(*DD.qs(p, e))
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = o if isinstance(o, DD) else DD(o); q = s.h / o.h; r = s - o * q; q2 = r.h / o.h; r = r - o * q2; q3 = r.h / o.h; a, e = DD.qs(q, q2); return DD(a, e) + q3
    def __rtruediv__(s, o): return DD(np.broadcast_to(np.asarray(o, float), s.h.shape)) / s
    def __getitem__(s, k): return DD(s.h[k], s.l[k])
    def sum(s, axis):
        h = np.moveaxis(s.h, axis, 0); l = np.moveaxis(s.l, axis, 0); r = DD(h[0], l[0])
        for i in range(1, h.shape[0]): r = r + DD(h[i], l[i])
        return r
def sq(v):
    if not isinstance(v, DD): return np.sqrt(np.maximum(v, 0))
    s = np.sqrt(np.maximum(v.h, 0)); r = v - DD(s) * s; return DD(*DD.qs(s, np.where(s > 0, r.h / (2 * np.where(s > 0, s, 1)), 0)))
def todd(lst): h = np.array([float(v) for v in lst]); return DD(h, np.array([float(v - mp.mpf(float(v))) for v in lst]))
hi = lambda v: v.h if isinstance(v, DD) else v
def clip1(v):            # panels of length zero (beyond the end of the section) give xi outside [-1,1]; their weight is 0
    if not isinstance(v, DD): return np.clip(v, -1, 1)
    bad = np.abs(v.h) > 1; return DD(np.where(bad, np.sign(v.h), v.h), np.where(bad, 0.0, v.l))
# ---------------------------------------------------------------- nodes
def gauss(n):
    x0, _ = np.polynomial.legendre.leggauss(n); X, W = [], []
    for g in x0:
        z = mp.mpf(float(g))
        for _ in range(4):
            p0, p1 = mp.mpf(1), z
            for k in range(2, n + 1): p0, p1 = p1, ((2 * k - 1) * z * p1 - (k - 1) * p0) / k
            dp = n * (z * p1 - p0) / (z * z - 1); z -= p1 / dp
        p0, p1 = mp.mpf(1), z
        for k in range(2, n + 1): p0, p1 = p1, ((2 * k - 1) * z * p1 - (k - 1) * p0) / k
        dp = n * (z * p1 - p0) / (z * z - 1); X.append(z); W.append(2 / ((1 - z * z) * dp * dp))
    return todd(X), todd(W)
class Setup:
    def __init__(S, y0, edges, n, nq):
        S.y0, S.e, S.n, S.nq = y0, np.array(edges, float), n, nq; S.K = len(edges) - 1
        S.gx, S.gw = gauss(nq); cx = [mp.cos(mp.pi * (2 * i + 1) / (2 * n)) for i in range(n)]; S.cx = todd(cx)
        S.F = [[(mp.mpf(2) / n if j else mp.mpf(1) / n) * mp.cos(mp.pi * j * (2 * i + 1) / (2 * n)) for i in range(n)] for j in range(n)]   # values -> coefficients
        S.Fd = DD(np.array([[float(v) for v in r] for r in S.F]), np.array([[float(v - mp.mpf(float(v))) for v in r] for r in S.F]))
        S.mid = (S.e[1:] + S.e[:-1]) / 2; S.hw = (S.e[1:] - S.e[:-1]) / 2       # edges are chosen such that these are exact
        S.nodes = DD(S.mid[:, None]) + DD(S.hw[:, None]) * DD(S.cx.h[None, :], S.cx.l[None, :])       # (K,n)
def coef(S, v):          # values (K,n) -> Chebyshev coefficients (K,n)
    r = None
    for i in range(S.n): t = DD(S.Fd.h[None, :, i], S.Fd.l[None, :, i]) * DD(v.h[:, i, None], v.l[:, i, None]); r = t if r is None else r + t
    return r
def integ(S, c):         # coefficients of the antiderivative on each panel, continuous, 0 at the left end of the first panel
    n = S.n; h = np.zeros((S.K, n + 1)); l = np.zeros((S.K, n + 1))
    for j in range(1, n + 1):
        a = DD(c.h[:, j - 1], c.l[:, j - 1]) * (2.0 if j == 1 else 1.0)
        if j + 1 < n: a = a - DD(c.h[:, j + 1], c.l[:, j + 1])
        a = a * DD(S.hw) / (2.0 * j); h[:, j], l[:, j] = a.h, a.l
    left = DD(np.zeros(S.K)); right = DD(np.zeros(S.K))
    for j in range(1, n + 1): left = left + DD(h[:, j], l[:, j]) * (-1.0) ** j; right = right + DD(h[:, j], l[:, j])
    acc = DD(np.zeros(1))
    for k in range(S.K): c0 = acc - left[k:k + 1]; h[k, 0], l[k, 0] = c0.h[0], c0.l[0]; acc = c0 + right[k:k + 1]
    return DD(h, l)
def deriv(S, c):
    n = S.n; h = np.zeros((S.K, n)); l = np.zeros((S.K, n)); b2 = DD(np.zeros(S.K)); b1 = DD(np.zeros(S.K))
    for j in range(n - 1, 0, -1): b0 = b2 + DD(c.h[:, j], c.l[:, j]) * (2.0 * j); t = b0 * (0.5 if j == 1 else 1.0) / DD(S.hw); h[:, j - 1], l[:, j - 1] = t.h, t.l; b2, b1 = b1, b0
    return DD(h, l)
def clen(S, c, xi, dd=True):       # xi: (..., K, nq); c: (K, m)
    m = c.h.shape[1]; g = (lambda j: DD(c.h[:, j][:, None], c.l[:, j][:, None])) if dd else (lambda j: c.h[:, j][:, None]); b1 = b2 = 0.0 * xi
    for j in range(m - 1, 0, -1): b1, b2 = xi * b1 * 2.0 - b2 + g(j), b1
    return xi * b1 - b2 + g(0)
# ---------------------------------------------------------------- the bodies
class Body:
    def __init__(B, S, h, zc=None, oneside=False):
        B.S, B.h = S, np.array(h, float); B.zero = zc is None
        if zc is not None:
            B.z = zc; B.dz = deriv(S, zc); y = S.nodes; ze = clen(S, zc, DD(np.broadcast_to(S.cx.h, (S.K, S.n)), np.broadcast_to(S.cx.l, (S.K, S.n))))
            pp, pm = B.p1(y), B.p1(-y); dp = sq(pp * pp + ze) - pp; dm = sq(pm * pm - ze) - pm
            if oneside: dm = dm * 0.0
            B.one = oneside; B.Wp = integ(S, coef(S, dp / (y * y))); B.Wm = integ(S, coef(S, dm / (y * y)))
    def poly(B, y, c, k0):        # sum_j c_j y^{k0+2(j-1)}, j=1..4
        y2 = y * y; r = y2 * 0.0
        for cj in c[::-1]: r = r * y2 + float(cj) if not isinstance(y, DD) else r * y2 + DD(np.asarray(cj.h if isinstance(cj, DD) else cj), np.asarray(cj.l if isinstance(cj, DD) else 0.0))
        for _ in range(k0): r = r * y
        return r
    J = np.arange(1, 5)
    def cf(B, k): return [DD(np.array(v)) * float(w) for v, w in zip(B.h, k)]
    def p1(B, y): return B.poly(y, B.c_(y, -2.0 * B.J), 3) + 1.0
    def dp1(B, y): return B.poly(y, B.c_(y, -2.0 * B.J * (2 * B.J + 1)), 2)
    def c_(B, y, k): return B.cf(k) if isinstance(y, DD) else list(B.h * k)
    def X1(B, y): return y + B.poly(y, B.c_(y, 1.0 + 0 * B.J), 4) + (1.0 - y * y) * B.poly(y, B.c_(y, 2.0 * B.J + 1), 2)
    def H1(B, y): return 1.0 + B.poly(y, B.c_(y, 1.0 + 0 * B.J), 3)
    def pXq(B, y, sgn, inner, dd):
        """p, X, q at the points sgn*y, y>=0; inner: number of leading segments inside [0,y0]; y has shape (N, inner+K, nq)"""
        S = B.S; Y = y if sgn > 0 else -y; p1 = B.p1(Y); d1 = B.dp1(Y); X = B.X1(Y)          # d1 = p_1'(Y)
        if B.zero: return p1, X, p1 + d1 * 0.0 - (1.0 - y * y) * B.dd1(Y)
        xi = clip1((y[:, inner:] - S.mid[:, None]) / S.hw[:, None]); z = clen(S, B.z, xi, dd); dz = clen(S, B.dz, xi, dd); W = clen(S, B.Wp if sgn > 0 else B.Wm, xi, dd)
        yo = y[:, inner:]; po = p1[:, inner:]; 
        if sgn < 0 and B.one: z = z * 0.0; dz = dz * 0.0
        pn = sq(po * po + z * float(sgn)); dp = pn - po; Xo = X[:, inner:] - (W + (1.0 - yo * yo) * dp / yo) * float(sgn)
        dpn = (po * d1[:, inner:] * float(sgn) + dz * (0.5 * sgn)) / pn          # d/dy of p(sgn*y)
        qn = pn - (1.0 - yo * yo) * dpn / yo
        q1 = p1 - (1.0 - y * y) * B.dd1(Y)
        def join(a, b):
            if isinstance(a, DD): return DD(np.concatenate([a.h[:, :inner], b.h], 1), np.concatenate([a.l[:, :inner], b.l], 1))
            return np.concatenate([a[:, :inner], b], 1)
        return join(p1, pn), join(X, Xo), join(q1, qn)
    def dd1(B, y): return B.poly(y, B.c_(y, -2.0 * B.J * (2 * B.J + 1)), 1)          # p_1'(y)/y
def ends(B, x, tau, sgn, dd, it=9):
    """root y>0 of N(x,tau,sgn*y)=0; double precision, then two Newton steps in double-double"""
    S = B.S; y = np.sqrt(x).copy()
    def N_(y, dd):
        k = np.clip(np.searchsorted(S.e, hi(y), side='right') - 1, -1, S.K - 1)
        r = B.point(y, sgn, k, dd); p, X, q = r; xx = x if not dd else DD(x); 
        return xx * (1.0 - y * y) * p * p - (1.0 - xx) * (tau - X) * (tau - X), hi(p), hi(X), hi(q)
    for _ in range(it):
        N, p, X, q = N_(y, False); dN = -2 * x * sgn * y * p * q + 2 * (1 - x) * (tau - X) * q; y = np.clip(y - N / (dN * sgn), 0.1, 1.0)
    if not dd: return y
    y = DD(y)
    for _ in range(2):
        N, p, X, q = N_(y, True); dN = -2 * x * sgn * y.h * p * q + 2 * (1 - x) * (tau - X) * q; y = y - DD(N.h / (dN * sgn)) if _ == 0 else y - N / DD(dN * sgn)
    return DD(np.where(x == 1, 1.0, y.h), np.where(x == 1, 0.0, y.l))
def point(B, y, sgn, k, dd):
    """p, X, q at single points sgn*y with panel numbers k (k=-1: inside [0,y0])"""
    S = B.S; Y = y if sgn > 0 else -y; p1 = B.p1(Y); X = B.X1(Y); d1 = B.dp1(Y); q1 = p1 - (1.0 - y * y) * B.dd1(Y)
    if B.zero or (sgn < 0 and B.one): return p1, X, q1
    kk = np.maximum(k, 0); xi = (y - S.mid[kk]) / S.hw[kk]; out = []
    for c in (B.z, B.dz, B.Wp if sgn > 0 else B.Wm):
        m = c.h.shape[1]; b1 = b2 = 0.0 * xi
        for j in range(m - 1, 0, -1): b1, b2 = xi * b1 * 2.0 - b2 + (DD(c.h[kk, j], c.l[kk, j]) if dd else c.h[kk, j]), b1
        out.append(xi * b1 - b2 + (DD(c.h[kk, 0], c.l[kk, 0]) if dd else c.h[kk, 0]))
    msk = (k >= 0).astype(float); z, dz, W = [o * msk for o in out]; pn = sq(p1 * p1 + z * float(sgn)); dp = pn - p1
    Xn = X - (W + (1.0 - y * y) * dp / y) * float(sgn); dpn = (p1 * d1 * float(sgn) + dz * (0.5 * sgn)) / pn; return pn, Xn, pn - (1.0 - y * y) * dpn / y
Body.point = point
def grid(B, x, tau, sgn, dd):
    """quadrature points y (N,seg,nq), factor 2 t dt weights, N(x,tau,sgn y), p, q, X; substitution y = y_end - t^2"""
    S = B.S; ye = ends(B, x, tau, sgn, dd); eds = np.concatenate([[0.0, S.y0 / 2, S.y0] if S.e[0] == S.y0 else [0.0, S.y0 / 2, S.e[0]], S.e[1:]]); inner = 2; N = len(x)
    yy = DD(ye.h[:, None], ye.l[:, None]) if dd else ye[:, None]; w = yy - np.broadcast_to(eds, (N, len(eds)))
    w = DD(np.where(w.h > 0, w.h, 0), np.where(w.h > 0, w.l, 0)) if dd else np.maximum(w, 0); r = sq(w); a, b = r[:, 1:], r[:, :-1]          # t from a to b
    gx = DD(S.gx.h[None, None], S.gx.l[None, None]) if dd else S.gx.h[None, None]; gw = DD(S.gw.h[None, None], S.gw.l[None, None]) if dd else S.gw.h[None, None]
    ex = lambda v: DD(v.h[:, :, None], v.l[:, :, None]) if dd else v[:, :, None]
    m, h = ex((a + b) * 0.5), ex((b - a) * 0.5); t = m + h * gx; y = (DD(ye.h[:, None, None], ye.l[:, None, None]) if dd else ye[:, None, None]) - t * t
    p, X, q = B.pXq(y, sgn, inner, dd); xx = DD(x[:, None, None]) if dd else x[:, None, None]; ta = tau[:, None, None]
    NN = xx * (1.0 - y * y) * p * p - (1.0 - xx) * (ta - X) * (ta - X); lb = t * t * 0.1          # N = (y_end-y) Q with Q > 0.1: removes rounding errors at the end
    NN = DD(np.where(NN.h > lb.h, NN.h, lb.h), np.where(NN.h > lb.h, NN.l, lb.l)) if dd else np.maximum(NN, lb); return ye, y, t * h * gw * 2.0, t, NN, p, X, q
def Dval(B, x, tau, dd=False):
    D = 0.0
    for sgn in (1, -1):
        ye, y, w, t, NN, p, X, q = grid(B, x, tau, sgn, dd); ok = hi(w) > 0
        if dd: N1 = DD(np.where(ok, NN.h, 1.0), np.where(ok, NN.l, 0.0)); v = (w * (tau[:, None, None] - X) * q / sq(N1)).sum(2).sum(1)
        else: v = (w * (tau[:, None, None] - X) * q / np.sqrt(np.where(ok, np.maximum(NN, 1e-300), 1.0))).sum(axis=(1, 2))
        D = v if isinstance(D, float) else D + v
    return D
def section(B, x, dd=True):
    """tau_H(x) (double precision) and max_tau S_H(x,tau) = S(x,tau) + (1-x) D^2/(x dD/dtau) + O((error of tau)^3)"""
    x = np.asarray(x, float); tau = np.zeros_like(x); D0 = Dval(B, x, tau); h = 1e-3; slope = (Dval(B, x, tau + h) - D0) / h; tau = -D0 / slope
    for it in range(4):
        D = Dval(B, x, tau); dt = -D / slope; Dn = Dval(B, x, tau + dt) if it == 0 else None
        if it == 0: big = np.abs(dt) > 1e-7; slope = np.where(big, (Dn - D) / np.where(big, dt, 1.0), slope)
        tau = tau + dt
    if not dd: s = sum((lambda g: (g[2] * sq(g[4]) * g[7]).sum(axis=(1, 2)))(grid(B, x, tau, sgn, False)) for sgn in (1, -1)); return tau, 2 * s / x
    s = None
    for sgn in (1, -1): ye, y, w, t, NN, p, X, q = grid(B, x, tau, sgn, True); v = (w * sq(NN) * q).sum(2).sum(1); s = v if s is None else s + v
    D = Dval(B, x, tau, True).h; return tau, s * 2.0 / DD(x) + (1 - x) * D * D / (x * slope)
def jac(B, x, tau, Bz):
    """rows: derivative of S(x_i, tau_i) with respect to the values of zeta at the nodes (Lemma 3.3; double precision)"""
    S = B.S; n, K = S.n, S.K; y = S.nodes.h; Jm = np.zeros((len(x), K * n)); F = S.Fd.h
    for sgn in (1, -1):
        if Bz.zero: pn = B.p1(sgn * y)
        else: kk = np.repeat(np.arange(K), n); pn = Bz.point(y.ravel(), sgn, kk, False)[0].reshape(K, n)
        g = 1 / (2 * pn * y * y)                                          # w(y) = int_{y0}^y eta g dt ; G(sgn y) = -sgn y w(y)
        # antiderivative matrices on a panel (coefficients), values at 1
        A = np.zeros((n + 1, n))
        for j in range(1, n + 1):
            A[j, j - 1] += (2.0 if j == 1 else 1.0) / (2 * j)
            if j + 1 < n: A[j, j + 1] -= 1.0 / (2 * j)
        A[0] = -((-1.0) ** np.arange(1, n + 1)) @ A[1:]; AF = A @ F; tot = AF.sum(axis=0)          # tot: integral over the panel / hw
        ye, yq, w, t, NN, p, X, q = grid(Bz, x, tau, sgn, False); wt = 2 * w * p * q / np.sqrt(np.maximum(NN, 1e-300)) * (-sgn) * yq; wt = wt[:, 2:]          # 2 m kappa x^0 = 2
        xi = clip1((yq[:, 2:] - S.mid[:, None]) / S.hw[:, None]); Tm = np.zeros((len(x), K, n + 1)); T0 = np.ones_like(xi); T1 = xi.copy(); Tm[:, :, 0] = wt.sum(2); Tm[:, :, 1] = (wt * T1).sum(2)
        for j in range(2, n + 1): T0, T1 = T1, 2 * xi * T1 - T0; Tm[:, :, j] = (wt * T1).sum(2)
        for k in range(K):
            blk = (Tm[:, k] @ AF) * S.hw[k]
            blk = blk + Tm[:, k + 1:, 0].sum(1)[:, None] * tot[None] * S.hw[k]
            Jm[:, k * n:(k + 1) * n] += blk * g[k][None]
    return Jm

# ---------------------------------------------------------------- the first body
GAM = [1 / 2, 3 / 8, 5 / 16, 35 / 128]
def h_coef(eps, y0, b, mu, lam):
    De = [-b, 1 + 2 * b, -(2 + b), 1.0]; A = [-(De[j] / (1 - GAM[j])) / (y0 * y0 * (1 + mu)) ** (j + 1) for j in range(4)]; A[0] -= lam
    return np.array([eps * A[j] / (2 * j + 3) for j in range(4)])
def ypm(B, x): tau, _ = section(B, x, False); return tau, ends(B, x, tau, 1, False), ends(B, x, tau, -1, False)
def x_of_z(B, z, it=9):
    z = np.asarray(z, float); x = z ** 2; sl = 1 / (2 * z); f = ypm(B, x)[2] - z
    for _ in range(it):
        x1 = np.clip(x - f / sl, 0.02, 1.0); f1 = ypm(B, x1)[2] - z; d = x1 - x; big = np.abs(d) > 1e-7; sl = np.where(big, (f1 - f) / np.where(big, d, 1.0), sl); x, f = x1, f1
        if np.max(np.abs(f)) < 5e-16: break
    return x
def first_body(S, eps, b, verbose=True):
    y0 = S.y0; mu = lam = 0.0
    def F(mu, lam):
        B = Body(S, h_coef(eps, y0, b, mu, lam)); x0 = x_of_z(B, np.array([y0]))[0]; d = 2e-3; xs = x0 + d * np.array([-2, -1, 0, 1, 2.0]); _, yp, ym = ypm(B, xs); g = yp - ym
        return np.array([g[2], (g[0] - 8 * g[1] + 8 * g[3] - g[4]) / (12 * d)]) / eps, B
    for it in range(8):
        f, B = F(mu, lam); d = 1e-4; f1, _ = F(mu + d, lam); f2, _ = F(mu, lam + d); Jm = np.array([(f1 - f) / d, (f2 - f) / d]).T; st = np.linalg.solve(Jm, -f); mu += st[0]; lam += st[1]
        if verbose: print("  double zero, iteration", it, f, mu, lam, flush=True)
        if np.max(np.abs(st)) < 1e-11: break
    return Body(S, h_coef(eps, y0, b, mu, lam)), mu, lam
def norm_row(S):
    """ (I^{3/2} zeta)(1) as a linear functional of the nodal values """
    F = S.Fd.h; n = S.n; row = np.zeros((S.K, n)); gx, gw = S.gx.h, S.gw.h
    for k in range(S.K):
        a, b = math.sqrt(1 - S.e[k + 1]), math.sqrt(1 - S.e[k]); s = (a + b) / 2 + (b - a) / 2 * gx; t = 1 - s * s; xi = np.clip((t - S.mid[k]) / S.hw[k], -1, 1); w = gw * (b - a) / 2 * 2 * s * s
        T = np.array([np.cos(j * np.arccos(xi)) for j in range(n)]); row[k] = (T @ w) @ F
    return row.ravel() / math.gamma(1.5)
