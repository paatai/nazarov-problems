# Curated by Paata Ivanisvili
"""The weight omega of Section 7, Step 1: direct Monte Carlo of the definition against the interval formula, and the properties
(omega1)-(omega4), (7.4) on a grid (evidence only)."""
import numpy as np
rng = np.random.default_rng(4)
for (y, X, s, t0, h) in ((-1, 60, 0.0, 20.0, 3.0), (10, 100, 5.0, 33.0, 4.0), (0, 400, 2.0, 122.0, 9.0)):
    tau = t0 - s
    qp = (X - y + h)/(tau - h)

    def om(x, r):
        lo = np.maximum(np.maximum(0, r - t0 + h), r - s - (x - y + h)/qp)
        hi = np.minimum(np.minimum(h, r - s), r - s - (x - y)/qp)
        return np.maximum(hi - lo, 0)/h**2

    # definition: averages of a test function along the segments
    test = lambda x, r: np.sin(.13*x)*np.cos(.21*r) + 1.5
    n = 400000
    th, et = rng.random(n)*h, rng.random(n)*h
    lam = rng.random(n)
    r = s + et + lam*(tau - h)
    x = y - h + th + qp*(r - s - et)
    mc = (tau - h)*test(x, r)
    dx, dr = .02, .02
    xs = np.arange(y - 7*h, X + 7*h, dx) + dx/2
    rs = np.arange(s, t0, dr) + dr/2
    W = np.array([om(xs, rr) for rr in rs])
    dbl = (W*test(xs[None, :], rs[:, None])).sum()*dx*dr
    theta = W.sum(1)*dx
    p = y + qp*(rs - s)
    supp = max(((xs[None, :] - p[:, None])*(W > 0)).max(), (((p[:, None] - xs[None, :])*(W > 0)).max())/h)
    lip_x, lip_r = np.abs(np.diff(W, axis=1)).max()/dx, np.abs(np.diff(W, axis=0)).max()/dr
    ks = np.arange(-1, X)
    hat = np.array([(W*np.maximum(0, 1 - np.abs(xs - k))[None, :]).sum(1)*dx for k in ks])
    bar = np.array([(W*((xs > k - 1) & (xs < k))[None, :]).sum(1)*dx for k in ks])
    print('q\'=%.3f  integral %.3f vs Monte Carlo %.3f +- %.3f | h max omega=%.4f  max theta=%.4f  int theta=%.4f (tau-h=%.1f)  max int dr=%.4f (1/q\'=%.4f)' % (
        qp, dbl, mc.mean(), mc.std()/n**.5, h*W.max(), theta.max(), theta.sum()*dr, tau - h, (W.sum(0)*dr).max(), 1/qp))
    print('   h^2 Lip_x=%.3f h^2 Lip_r=%.3f (<=2) | h^2 max|hat_k-hat_(k-1)|=%.3f (<=2)  h^2 max|bar_k-hat_k|=%.3f (<=4)  support within p-%.2fh..p' % (
        h*h*lip_x, h*h*lip_r, h*h*np.abs(np.diff(hat, axis=0)).max(), h*h*np.abs(bar - hat).max(), supp))
