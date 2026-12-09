"""R4 numerics (n = 2, Knothe map mu_C -> mu, C = {x2 >= h(x1)}).

(A) Fixed-time estimate  mu(T_t(C)) >= M_kappa(s,1;1-t,t) = ((1-t)s^k + t)^(1/k).  T_t = (1-t)id + tT maps the vertical
    segment {x1} x [h(x1), top(x1)) onto the vertical segment at y1 = (1-t)x1 + tT1(x1) between (1-t)h(x1) + t bot(T1 x1) and
    (1-t)top(x1) + t top(T1 x1), so mu(T_t(C)) is computed from T1 alone (no Jacobian formula used).
(B) Pointwise Jacobian estimate for the triangular map at fixed t:
    p(T_t x) ((1-t) + t T1')((1-t) + t d2T2) >= M_kappa(p(x), p(x)/s; 1-t, t),  x in C  (T1', d2T2 from the 1D push-forwards).
(C) An example satisfying (a), (b) of R4 (checked numerically), and its conclusion mu{lambda > 1-delta} <= 1 - phi(s).
"""
import numpy as np

rng = np.random.default_rng(7)


def M(a, b, th, k):
    if k == 0:
        return a ** th * b ** (1 - th)
    if np.isinf(k):
        return np.maximum(a, b)
    return (th * a ** k + (1 - th) * b ** k) ** (1 / k)


def domain(name):
    if name == 'disk':
        return (-1.0, 1.0), (lambda x: -np.sqrt(np.maximum(1 - x * x, 0))), (lambda x: np.sqrt(np.maximum(1 - x * x, 0)))
    if name == 'square':
        return (0.0, 1.0), (lambda x: 0 * x), (lambda x: 0 * x + 1)
    if name == 'roof':
        return (0.0, 1.0), (lambda x: 0 * x), (lambda x: 1 - np.abs(x - 0.5))
    raise ValueError


def density(kap, rng):
    """kappa-concave density on R^2 restricted to a convex set: p^gam concave (kap in (0,1/2)), log-concave, p^gam convex."""
    c = rng.uniform(-0.5, 0.5, 2)
    A = rng.uniform(0.2, 2.0)
    v = rng.normal(0, 1.0, 2)
    if kap == 0.5:
        return lambda x1, x2: np.ones_like(x1 + x2)
    if kap == 0:
        return lambda x1, x2: np.exp(-A * ((x1 - c[0]) ** 2 + (x2 - c[1]) ** 2) - v[0] * x1 - v[1] * x2)
    gam = kap / (1 - 2 * kap)
    if kap > 0:      # concave g, shifted so that g >= 0.2 on the bounding box [-1,1]^2 of all test domains
        g0 = lambda x1, x2: 1 - A * ((x1 - c[0]) ** 2 + (x2 - c[1]) ** 2) + 0.3 * (v[0] * x1 + v[1] * x2)
        gg = np.linspace(-1, 1, 201)
        G1, G2 = np.meshgrid(gg, gg)
        sh = max(0.0, 0.2 - g0(G1, G2).min())
        return lambda x1, x2: (g0(x1, x2) + sh) ** (1 / gam)
    return lambda x1, x2: (1 + A * ((x1 - c[0]) ** 2 + (x2 - c[1]) ** 2) + 0.3 * np.abs(v[0] * x1 + v[1] * x2)) ** (1 / gam)


class Knothe:
    def __init__(self, I, bot, top, p, h, n1=3001, n2=1500):
        e = 1e-4 * (I[1] - I[0])
        self.x1 = np.linspace(I[0] + e, I[1] - e, n1)
        self.bot, self.top, self.p, self.h = bot, top, p, h
        self.n2 = n2
        x1 = self.x1
        self.m = self.vint(x1, bot(x1), top(x1))
        self.mC = self.vint(x1, h(x1), top(x1))
        cm = np.concatenate([[0], np.cumsum((self.m[1:] + self.m[:-1]) / 2 * np.diff(x1))])
        cmC = np.concatenate([[0], np.cumsum((self.mC[1:] + self.mC[:-1]) / 2 * np.diff(x1))])
        self.Z = cm[-1]
        self.s = cmC[-1] / cm[-1]
        self.Fm, self.FmC = cm / cm[-1], cmC / cmC[-1]
        self.T1 = np.interp(self.FmC, self.Fm, x1)

    def vint(self, y1, lo, hi):
        """int_lo^hi p(y1, u) du, vectorized over y1 (trapezoid with n2 nodes per fibre)."""
        u = np.linspace(0, 1, self.n2)[None, :]
        Y = lo[:, None] + (hi - lo)[:, None] * u
        P = self.p(np.broadcast_to(y1[:, None], Y.shape), Y)
        return (hi - lo) * np.trapezoid(P, u[0], axis=1)

    def mu_Tt(self, t):
        x1, T1 = self.x1, self.T1
        y1 = (1 - t) * x1 + t * T1
        lo = (1 - t) * self.h(x1) + t * self.bot(T1)
        hi = (1 - t) * self.top(x1) + t * self.top(T1)
        val = self.vint(y1, lo, hi)
        return np.trapezoid(val, y1) / self.Z

    def pointwise(self, t, npts, rng):
        """min over random x in C of  p(T_t x) J_t(x) / M_k(p(x), p(x)/s; 1-t, t)  (returns array of ratios)."""
        x1g, T1g = self.x1, self.T1
        idx = rng.integers(len(x1g) // 20, len(x1g) - len(x1g) // 20, npts)
        out = []
        for i in idx:
            a = x1g[i]
            ya = T1g[i]
            mC, mT = self.mC[i], np.interp(ya, x1g, self.m)
            T1p = mC / (self.s * mT)                      # density of mu_C-marginal / density of mu-marginal at T1
            hb, tb = self.h(np.array([a]))[0], self.top(np.array([a]))[0]
            x2 = hb + rng.uniform(0.02, 0.98) * (tb - hb)
            # conditional CDFs
            uu = np.linspace(hb, tb, 4001)
            pc = self.p(np.full_like(uu, a), uu)
            Gc = np.concatenate([[0], np.cumsum((pc[1:] + pc[:-1]) / 2 * np.diff(uu))]); Gc /= Gc[-1]
            bT, tT = self.bot(np.array([ya]))[0], self.top(np.array([ya]))[0]
            vv = np.linspace(bT, tT, 4001)
            pt = self.p(np.full_like(vv, ya), vv)
            G = np.concatenate([[0], np.cumsum((pt[1:] + pt[:-1]) / 2 * np.diff(vv))]); G /= G[-1]
            T2 = np.interp(np.interp(x2, uu, Gc), G, vv)
            px = self.p(np.array([a]), np.array([x2]))[0]
            pT = self.p(np.array([ya]), np.array([T2]))[0]
            d2T2 = (px / np.trapezoid(pc, uu)) / (pT / np.trapezoid(pt, vv))
            yt = ((1 - t) * a + t * ya, (1 - t) * x2 + t * T2)
            pTt = self.p(np.array([yt[0]]), np.array([yt[1]]))[0]
            J = ((1 - t) + t * T1p) * ((1 - t) + t * d2T2)
            out.append(pTt * J / M(px, px / self.s, 1 - t, self.kap))
        return np.array(out)


if __name__ == '__main__':
    print("(A) integrated fixed-time estimate and (B) pointwise Jacobian estimate")
    print("    kappa domain  s  min_t [mu(T_t C) / M_k(s,1;1-t,t)]  min pointwise ratio (B)")
    worstA, worstB = np.inf, np.inf
    for kap in [0.5, 0.3, 0.1, 0.0, -0.3, -1.0]:
        for dom in ['disk', 'square', 'roof']:
            for rep in range(3):
                I, bot, top = domain(dom)
                p = density(kap, rng)
                th = rng.uniform(-0.6, 0.6, 3)
                h = lambda x, th=th, bot=bot, top=top: bot(x) + (top(x) - bot(x)) * (0.5 + 0.35 * np.sin(th[0] + 3 * th[1] * x) * np.cos(th[2] * x))
                K = Knothe(I, bot, top, p, h)
                K.kap = kap
                ts = np.linspace(0.05, 0.95, 10)
                rA = min(K.mu_Tt(t) / M(K.s, 1.0, 1 - t, kap) for t in ts)
                rB = min(K.pointwise(t, 12, rng).min() for t in [0.2, 0.5, 0.8])
                worstA, worstB = min(worstA, rA), min(worstB, rB)
                print(f"    {kap:5} {dom:6} s={K.s:.3f}  A: {rA:.5f}   B: {rB:.5f}")
    print(f"worst (A) ratio = {worstA:.5f} (must be >= 1 up to quadrature error); worst (B) ratio = {worstB:.5f}")

    print("(C) example for R4: square, p = exp(-k x2) (kappa = 0), h(x1) = 0.5 + 0.15 (x1 - 0.5)")
    kk = 2.5
    I, bot, top = domain('square')
    p = lambda x1, x2: np.exp(-kk * x2) + 0 * x1
    h = lambda x: 0.5 + 0.15 * (x - 0.5)
    K = Knothe(I, bot, top, p, h)
    x1, T1 = K.x1, K.T1
    dT1 = np.gradient(T1, x1)
    lam = np.linspace(0, 1, 401)
    X1, L = np.meshgrid(x1, lam, indexing='ij')
    hx, hp = h(x1), np.gradient(h(x1), x1)
    # Phi(x1,lam) = ((1-lam)x1 + lam T1, (1-lam) h(x1));  det DPhi
    det = ((1 - L) + L * dT1[:, None]) * (-(1 - L) * 0 - hx[:, None]) * 1.0
    det = ((1 - L) + L * dT1[:, None]) * (-hx[:, None]) - (T1 - x1)[:, None] * ((1 - L) * hp[:, None])
    Phi2 = (1 - L) * hx[:, None]
    rho = p(X1, Phi2) * np.abs(det)
    mono = np.min(np.diff(rho, axis=1))
    print(f"    det DPhi sign: min {det.min():.3e}, max {det.max():.3e} (constant sign => local diffeomorphism)")
    print(f"    (b): min over x1 of increments of rho in lambda = {mono:.3e} (>= 0 => nondecreasing)")
    # (a) monotonicity of lambda along verticals: on a vertical y1 = const, Phi1(x1,lam) = y1 defines x1(lam); check Phi2 decreasing in lam
    ok = True
    for y1 in np.linspace(0.02, 0.98, 49):
        x1l = np.array([np.interp(y1, (1 - l) * x1 + l * T1, x1) for l in lam])
        y2 = (1 - lam) * h(x1l)
        ok &= bool(np.all(np.diff(y2) < 0))
    print(f"    (a): x2 strictly decreasing in lambda along sampled verticals: {ok}")
    for dl in [0.2, 0.5, 0.8]:
        mask = L > 1 - dl
        dA = np.trapezoid(np.trapezoid(rho * mask, lam, axis=1), x1) / K.Z
        bound = 1 - K.s ** dl
        print(f"    delta={dl}: s={K.s:.4f}  mu(lambda > 1-delta) = {dA:.5f}  <=  1-phi(s) = {bound:.5f} : {dA <= bound + 1e-6}")
