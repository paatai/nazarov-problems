"""R2 checks.

(1) symbolic: rho/Phi - d/dt(rho_t/Phi) = rho(rho^2+2rho_t^2-rho rho_tt)/Phi^3, and in scaled variables
    k = (1+2p^2-q)/(1+p^2)^{3/2},  d_psi k = (p p'(1-2p^2+3q) - 2 r (1+p^2))/(1+p^2)^{5/2}
    (d_psi p = p', d_psi p' = -p, d_psi q = 2r).
(2) sup of (k-1)^2 + (d_psi k)^2 over p^2+p'^2 <= e^2, q^2+r^2 <= e^2 (e = 0.1), numerically; rigorous bounds.
(3) identity per_{rho1} - per_{rho2} = I(W h) on random smooth even bodies.
(4) stability inequality ||h||_{L2} <= C ||per1-per2||_{H^{1/2}} on random pairs satisfying the hypotheses.
"""
import numpy as np
import sympy as sp
from numpy.polynomial.legendre import leggauss
from scipy.special import sph_harm_y

# ---------------- (1)
t = sp.symbols('t')
R = sp.Function('R')(t)
Phi = sp.sqrt(R ** 2 + sp.diff(R, t) ** 2)
lhs = R / Phi - sp.diff(sp.diff(R, t) / Phi, t)
rhs = R * (R ** 2 + 2 * sp.diff(R, t) ** 2 - R * sp.diff(R, t, 2)) / Phi ** 3
print("(1) curvature identity residual:", sp.simplify(lhs - rhs))
p, pp, q, r = sp.symbols('p pp q r', real=True)
k = (1 + 2 * p ** 2 - q) / (1 + p ** 2) ** sp.Rational(3, 2)
dk = sp.diff(k, p) * pp + sp.diff(k, q) * 2 * r
claim = (p * pp * (1 - 2 * p ** 2 + 3 * q) - 2 * r * (1 + p ** 2)) / (1 + p ** 2) ** sp.Rational(5, 2)
print("    d_psi k formula residual:", sp.simplify(dk - claim))

# ---------------- (2)
e = 0.1
kf = sp.lambdify((p, q), k, 'numpy')
dkf = sp.lambdify((p, pp, q, r), claim, 'numpy')
best = 0.0; arg = None; bk = 0.0; bd = 0.0
for a1 in np.linspace(0, 1, 101):          # |g| = a1*e
    for b1 in np.linspace(0, 2 * np.pi, 361):   # direction of g relative to tau
        P, PP = a1 * e * np.cos(b1), a1 * e * np.sin(b1)
        for a2 in (1.0,):                      # extremes on the boundary |(q,r)| = e (objective convex in (q,r))
            c = np.linspace(0, 2 * np.pi, 721)
            Q, Rr = a2 * e * np.cos(c), a2 * e * np.sin(c)
            val = (kf(P, Q) - 1) ** 2 + dkf(P, PP, Q, Rr) ** 2
            i = np.argmax(val)
            if val[i] > best:
                best, arg = val[i], (P, PP, Q[i], Rr[i])
            bk = max(bk, np.max(np.abs(kf(P, Q) - 1)))
            bd = max(bd, np.max(np.abs(dkf(P, PP, Q, Rr))))
print("(2) e=0.1: sup (k-1)^2+(dk)^2 ~ %.6f (delta ~ %.6f) at p,p',q,r=%s" % (best, np.sqrt(best), np.round(arg, 4)))
print("    sup|k-1| ~ %.6f ; sup|d_psi k| ~ %.6f" % (bk, bd))
crude = 0.04 + 0.000008 + 0.00528 + 0.0000676
print("    rigorous crude bound delta^2 <= %.5f (delta <= %.4f); |k-1| <= 0.1049; |d_psi k| <= 0.2066" % (crude, np.sqrt(crude)))
K = 1.102967; c0 = 2 / np.pi
print("    closing (l2 form, sharp K): K*delta^2 = %.4f < c0 = %.4f" % (K * crude, c0))
print("    closing with claimed C_X (sum form): C_X*(0.1049+0.2066) = %.4f < 2 pi sqrt(c0) = %.4f" %
      (14.572547 * (0.1049 + 0.2066), 2 * np.pi * np.sqrt(c0)))
Cst = 1 / (2 * np.pi * (np.sqrt(c0) - np.sqrt(K) * np.sqrt(crude)))
print("    stability constant C = 1/(2 pi (sqrt(c0) - sqrt(K) delta)) = %.5f" % Cst)
# largest e for which the argument closes with sharp K (numerical sup of delta(e))
def delta2(e):
    m = 0.0
    for a1 in np.linspace(0, 1, 41):
        for b1 in np.linspace(0, 2 * np.pi, 121):
            P, PP = a1 * e * np.cos(b1), a1 * e * np.sin(b1)
            c = np.linspace(0, 2 * np.pi, 361)
            Q, Rr = e * np.cos(c), e * np.sin(c)
            m = max(m, np.max((kf(P, Q) - 1) ** 2 + dkf(P, PP, Q, Rr) ** 2))
    return m
lo, hi = 0.1, 0.6
for _ in range(25):
    mid = (lo + hi) / 2
    if K * delta2(mid) < c0: lo = mid
    else: hi = mid
print("    [numerical] argument closes (sharp K, pointwise sup) for e up to ~ %.4f" % lo)

# ---------------- (3),(4)
rng = np.random.default_rng(7)

def make_body(scale, deg_terms=6):
    # rho(x) = 1 + scale * sum c_i * (a_i.x)^{2n_i} - mean  (even, smooth)
    A = rng.normal(size=(deg_terms, 3)); A /= np.linalg.norm(A, axis=1)[:, None]
    N = rng.integers(1, 3, size=deg_terms)  # powers 2 or 4
    C = rng.normal(size=deg_terms)
    def f(x):  # x: (...,3)
        s = 0
        for a, n, c in zip(A, N, C):
            s = s + c * (x @ a) ** (2 * n)
        return s
    def grad(x):
        s = 0
        for a, n, c in zip(A, N, C):
            s = s + (c * 2 * n * (x @ a) ** (2 * n - 1))[..., None] * a
        return s
    def hess(x):
        s = 0
        for a, n, c in zip(A, N, C):
            s = s + (c * 2 * n * (2 * n - 1) * (x @ a) ** (2 * n - 2))[..., None, None] * np.outer(a, a)
        return s
    return f, grad, hess, scale

def body_funcs(base, f, grad, hess, scale):
    rho = lambda x: base + scale * f(x)
    drho = lambda x: scale * grad(x)
    d2rho = lambda x: scale * hess(x)
    return rho, drho, d2rho

def sphere_grid(nl=48, na=96):
    x, w = leggauss(nl)
    th = np.arccos(x); ph = 2 * np.pi * np.arange(na) / na
    TH, PH = np.meshgrid(th, ph, indexing='ij')
    X = np.stack([np.sin(TH) * np.cos(PH), np.sin(TH) * np.sin(PH), np.cos(TH)], -1)
    W = (w[:, None] / 2 / na) * np.ones_like(PH)
    return X, W, TH, PH

def hyp_norms(rho, drho, d2rho, X):
    v = rho(X); G = drho(X); H = d2rho(X)
    gn = G - (np.sum(G * X, -1))[..., None] * X
    gnorm = np.linalg.norm(gn, axis=-1)
    # tangent frame
    a = np.where(np.abs(X[..., 0:1]) < 0.9, np.array([1.0, 0, 0]), np.array([0, 1.0, 0]))
    e1 = np.cross(a, X); e1 /= np.linalg.norm(e1, axis=-1)[..., None]
    e2 = np.cross(X, e1)
    radial = np.sum(G * X, -1)
    h11 = np.einsum('...i,...ij,...j', e1, H, e1) - radial
    h22 = np.einsum('...i,...ij,...j', e2, H, e2) - radial
    h12 = np.einsum('...i,...ij,...j', e1, H, e2)
    opn = np.abs((h11 + h22) / 2) + np.sqrt(((h11 - h22) / 2) ** 2 + h12 ** 2)
    return v.min(), gnorm.max(), opn.max()

def frame_for(u):
    a = np.array([1.0, 0, 0]) if abs(u[0]) < 0.9 else np.array([0, 1.0, 0])
    th = np.cross(a, u); th /= np.linalg.norm(th); ta = np.cross(u, th)
    return th, ta

NT = 256
tt = 2 * np.pi * np.arange(NT) / NT

def per_and_IWh(rho1, d1, h1, rho2, d2, h2, u, ns=8):
    th, ta = frame_for(u)
    gam = np.cos(tt)[:, None] * th + np.sin(tt)[:, None] * ta
    dgam = -np.sin(tt)[:, None] * th + np.cos(tt)[:, None] * ta
    out = []
    vals = {}
    for name, (rr, dd, hh) in (('1', (rho1, d1, h1)), ('2', (rho2, d2, h2))):
        R = rr(gam); Rt = np.sum(dd(gam) * dgam, -1)
        Rtt = np.einsum('ti,tij,tj->t', dgam, hh(gam), dgam) - np.sum(dd(gam) * gam, -1)
        vals[name] = (R, Rt, Rtt)
        out.append(2 * np.pi / NT * np.sum(np.sqrt(R ** 2 + Rt ** 2)))
    (R1, R1t, R1tt), (R2, R2t, R2tt) = vals['1'], vals['2']
    h = R1 - R2
    sg, sw = leggauss(ns); sg = (sg + 1) / 2; sw = sw / 2
    W = 0; Wpsi_dummy = 0
    for s, ws in zip(sg, sw):
        Rs = (1 - s) * R2 + s * R1; Rst = (1 - s) * R2t + s * R1t; Rstt = (1 - s) * R2tt + s * R1tt
        W = W + ws * Rs * (Rs ** 2 + 2 * Rst ** 2 - Rs * Rstt) / (Rs ** 2 + Rst ** 2) ** 1.5
    IWh = 2 * np.pi / NT * np.sum(W * h)
    return out[0] - out[1], IWh

X, WQ, TH, PH = sphere_grid()
print("(3) identity per1-per2 = I(W h):")
f1 = make_body(1.0); f2 = make_body(1.0)
rho1, d1, h1 = body_funcs(1.0, f1[0], f1[1], f1[2], 0.02)
rho2, d2, h2 = body_funcs(1.1, f2[0], f2[1], f2[2], 0.03)
errs = []
for _ in range(20):
    u = rng.normal(size=3); u /= np.linalg.norm(u)
    a, b = per_and_IWh(rho1, d1, h1, rho2, d2, h2, u)
    errs.append(abs(a - b))
print("    max |per1-per2 - I(Wh)| over 20 random u: %.3e" % max(errs))

print("(4) stability test: ratio ||h||_L2 / ||per1-per2||_{H^1/2} (must be <= C = %.4f)" % Cst)
LMAXSH = 24
def h12_norm(vals):
    tot = 0.0
    for l in range(0, LMAXSH + 1):
        s = 0.0
        for m in range(-l, l + 1):
            Y = sph_harm_y(l, m, TH, PH)
            c = np.sum(WQ * vals * np.conj(Y)) * np.sqrt(4 * np.pi)
            s += abs(c) ** 2
        tot += np.sqrt(1 + l * (l + 1)) * s
    return np.sqrt(tot)

Ugrid = X.reshape(-1, 3)
worst = 0.0
for trial in range(6):
    fa = make_body(1.0); fb = make_body(1.0)
    # choose scales so hypotheses hold (checked on grid with margin)
    base_a, base_b = 1.0, 1.0 + 0.02 * rng.normal()
    for sc in (0.05, 0.02, 0.01, 0.005, 0.002, 0.001):
        ra = body_funcs(base_a, fa[0], fa[1], fa[2], sc)
        rb = body_funcs(base_b, fb[0], fb[1], fb[2], sc * rng.uniform(0.3, 1.0))
        ma, ga, Ha = hyp_norms(*ra, X); mb, gb, Hb = hyp_norms(*rb, X)
        m = min(ma, mb)
        if max(ga, gb, Ha, Hb) <= 0.08 * m:
            break
    dper = np.array([per_and_IWh(*ra, *rb, u)[0] for u in Ugrid]).reshape(X.shape[:-1])
    hvals = ra[0](X) - rb[0](X)
    hl2 = np.sqrt(np.sum(WQ * hvals ** 2))
    n12 = h12_norm(dper)
    ratio = hl2 / n12
    worst = max(worst, ratio)
    print("    trial %d: scale=%.3g max(|grad|,|Hess|)/m=%.4f ||h||=%.4e ||dper||_H1/2=%.4e ratio=%.4f" %
          (trial, sc, max(ga, gb, Ha, Hb) / m, hl2, n12, ratio))
print("    worst ratio %.4f vs proven C %.4f (linearized ideal near ball: 1/(2 pi sqrt(c0)) = %.4f)" %
      (worst, Cst, 1 / (2 * np.pi * np.sqrt(c0))))
