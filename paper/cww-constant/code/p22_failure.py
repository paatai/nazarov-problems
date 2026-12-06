"""p = 22: U(x) = W((1-2^-22) x) is NOT a supersolution (certified), and the failure of upper_verify.py in the first
strip is an artefact of the small-tau test (Section 5.8 of the paper).
(1) At explicit decimal points (y, tau), D(y, tau) = W(m) - [W(a) + W(b)]/2 of Lemma 5.2, with m = y/sqrt(1+eps tau^2),
    a = X(y,-tau), b = X(y,tau), is evaluated in ball arithmetic (200 bits).  The script certifies 1 < a, m, b < x_v
    and that each of a, m, b lies inside one cell of W_*, so W = W_* is explicit there and (N7) is not used.  D < 0
    means that U violates the Bellman inequality at the triple (a/lam, m/lam, b/lam).  The points lie in the four
    strips of the p = 22 run that exhaust the box budget; D for p = 21 is printed for comparison.
(2) The verifier is rerun on the first strip for p = 22 (106 bits, as in upper_verify.py).  Every failed box is checked
    to lie in the strip with tau <= tau0', where tau0' is certified for the condition of Lemma 5.5 with its right side
    halved; this condition gives h > 0, hence D >= 0, for 0 < tau <= tau0' (Section 5.8).
usage: python3 p22_failure.py rf2f.npz"""
import sys, numpy as np
from flint import arb, ctx
import upper_verify as UV

cert = sys.argv[1]
X, V = UV.prepare_W(cert)
assert len(X) == 3035
W22 = UV.Wfun(X, V, 14, 22)
edges = np.linspace(1.0, W22.xstar, 193)
edges[0] = 1.0; edges[-1] = W22.xstar
print('PL nodes:', len(X), ' xv =', W22.xv, ' p = 22: lam = 1 - 2^-22')

# ---------- (1) certified violations of the Bellman inequality ----------
ctx.prec = 200
SQ2 = arb(2).sqrt(); SQPI2 = (arb.pi() / 2).sqrt()


def Phi(z):
    return SQPI2 * (z / SQ2).erfc()


T = [Phi(arb(float(x))) for x in X]


def Wstar(z):
    """W(z) = W_*(z) for a ball z certified to lie inside one cell [x_k, x_{k+1}], 1 <= x_k < x_{k+1} <= x_v"""
    k = int(np.searchsorted(X, float(z.mid()), side='right')) - 1
    assert 0 <= k < len(X) - 1 and z > arb(float(X[k])) and z < arb(float(X[k + 1])), 'ball not inside one cell'
    s = (arb(float(V[k + 1])) - arb(float(V[k]))) / (T[k + 1] - T[k])
    return arb(float(V[k])) + s * (Phi(z) - T[k])


def D(y, tau, p):
    lam = 1 - arb(2) ** -p
    eps = 1 / (lam * lam) - 1
    m = y / (1 + eps * tau * tau).sqrt()
    s = (1 - tau * tau).sqrt()
    a, b = (y - tau) / s, (y + tau) / s
    assert a > 1 and m > 1 and b < arb(float(X[-1]))
    return Wstar(m) - (Wstar(a) + Wstar(b)) / 2, m, a, b


points = [('1.1306860061', '0.0468089860'), ('1.0415914648', '0.0424947705'),
          ('1.1075964258', '0.0228123908'), ('1.1544115234', '0.0240350508')]
for ys, ts in points:
    y, tau = arb(ys), arb(ts)
    d22, m, a, b = D(y, tau, 22)
    d21 = D(y, tau, 21)[0]
    i = int(np.searchsorted(edges, float(ys))) - 1
    print('(y,tau) = (%s, %s) in strip %d = [%.6f, %.6f]:  a = %.10f  m = %.10f  b = %.10f'
          % (ys, ts, i + 1, edges[i], edges[i + 1], float(a.mid()), float(m.mid()), float(b.mid())))
    print('    p = 22: D = %s,  upper endpoint %.6e,  certified D < 0: %s;   p = 21: D = %s'
          % (d22.str(8), float(d22.upper()), bool(d22 < 0), d21.str(8)))
    assert d22 < 0
print('U = W((1-2^-22) x) is NOT a supersolution (rigorous, without (N7))')

# ---------- (2) the failed boxes of the first strip ----------
ctx.prec = 106


def sharp_ok(th, ylo, yhi, eps):
    """certified: eps (1+eps th^2)^(-3/2) > (1/2) th^2 (1-th^2)^(-5/2) max(0, cosh(q_h) - ylo^2/3), q_h = yhi th/(1-th^2)"""
    th = arb(th)
    qh = arb(yhi) * th / (1 - th * th)
    ub = float((qh.cosh() - arb(ylo) ** 2 / 3).upper())
    assert np.isfinite(ub)
    first = eps / (1 + eps * th * th) ** 1.5
    sec = th * th / (1 - th * th) ** 2.5 * arb(max(0.0, UV.up(ub)))
    return (first - sec / 2) > 0


def tau0_sharp(ylo, yhi, eps, grid=2 ** -30):
    """largest multiple of grid (found by doubling and bisection, as in lemma_tau0) satisfying sharp_ok"""
    assert sharp_ok(grid, ylo, yhi, eps)
    k = 1
    while sharp_ok(2 * k * grid, ylo, yhi, eps) and 2 * k * grid < 0.5:
        k *= 2
    lo_k, hi_k = k, 2 * k
    while hi_k - lo_k > 1:
        mid = (lo_k + hi_k) // 2
        if sharp_ok(mid * grid, ylo, yhi, eps):
            lo_k = mid
        else:
            hi_k = mid
    return lo_k * grid


y0, y1 = float(edges[0]), float(edges[1])
r = W22.verify_strip(y0, y1)
F = np.array(r['fails'])
ts = tau0_sharp(y0, y1, W22.eps)
assert sharp_ok(ts, y0, y1, W22.eps)
nstr = sum(1 for f in r['fails'] if W22.ranges(*f)[2] < 1.0 < W22.ranges(*f)[3])
print('first strip [%.6f, %.6f], p = 22: tau0 = %.8f (Lemma 5.5), boxes = %d, failed boxes = %d, depth = %d'
      % (y0, y1, r['tau0'], r['nbox'], len(F), r['maxdepth']))
print('    failed boxes: y in [%.8f, %.8f], tau in [%.8f, %.8f]; a-range contains 1 in %d of them'
      % (F[:, 0].min(), F[:, 1].max(), F[:, 2].min(), F[:, 3].max(), nstr))
print("    tau0' = %.8f certified for the condition of Lemma 5.5 with its right side halved" % ts)
ok = bool(np.all(F[:, 0] >= y0) and np.all(F[:, 1] <= y1) and np.all(F[:, 3] <= ts))
print("    every failed box lies in the strip with tau <= tau0', so h > 0 and D >= 0 on it:", ok)
assert ok
