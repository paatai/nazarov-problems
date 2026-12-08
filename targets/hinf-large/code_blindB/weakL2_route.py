"""What the route sketched in the task file (weak-L^2 tails + functional with phi''(r) = (1+r^2/s^2)^(-alpha)) gives, done directly.

Evidence/bookkeeping only (the verdicts do not depend on it). For such Phi:
  M = s*c_alpha,  c_alpha = int_0^inf (1+u^2)^(-alpha) du = (sqrt(pi)/2) Gamma(alpha-1/2)/Gamma(alpha),
  weak-L^2 tail (Remark 2.1(a) of the md file, general Phi):  m{|g|>t} <= Cw M^2 / (t phi'(t))^2,
      Cw = (2c-1+e^{-2c})/(1-e^{-c})^2  (c>0 free; Cw -> 2 as c -> 0),
  Bregman with tau = nu_psi:  B >= t^2 b^2 / (2W),  W = int (1+V^2/s^2)^alpha dm,
  W <= 2 A - 1 with A = sup int (1+|g|^2/s^2)^alpha (using V = max(|g|,|g'|)),  or  W <= 1 + 2 s^{-2alpha} sup int |g|^{2alpha}
      (using V^2 = |g|^2+|g'|^2 and subadditivity),
  A <= 1 + int_0^inf min(1, Cw M^2/(t phi'(t))^2) d[(1+t^2/s^2)^alpha],
  K = M * W.
"""
import os
import numpy as np
from scipy import integrate, optimize, special


def c_alpha(al):
    return np.sqrt(np.pi) / 2 * special.gamma(al - 0.5) / special.gamma(al)


def dphi(t, s, al):
    # phi'(t) = int_0^t (1+u^2/s^2)^(-alpha) du = s * int_0^{t/s} (1+x^2)^(-alpha) dx  (hypergeometric form)
    x = t / s
    return s * x * special.hyp2f1(0.5, al, 1.5, -x * x)


def phi(t, s, al):
    return integrate.quad(lambda u: dphi(u, s, al), 0, t, limit=200)[0]


def K_route(al, s, Cw=2.0, variant='max', use_I=False):
    M = s * c_alpha(al)
    if use_I:
        # also m{|g|>t} <= I(g)/phi(t) <= 1/(2 phi(t))   (paper, Lemma 4.2(b): I(g) <= ||f||^2/2 <= 1/2)
        tail = lambda t: min(1.0, Cw * M ** 2 / (t * dphi(t, s, al)) ** 2, 1 / (2 * phi(t, s, al)))
    else:
        tail = lambda t: min(1.0, Cw * M ** 2 / (t * dphi(t, s, al)) ** 2)
    if variant == 'max':
        dens = lambda t: tail(t) * (2 * al * t / s ** 2) * (1 + t * t / s ** 2) ** (al - 1)
        A = 1 + integrate.quad(dens, 0, np.inf, limit=400)[0]
        W = 2 * A - 1
    else:
        dens = lambda t: tail(t) * 2 * al * t ** (2 * al - 1)
        E = integrate.quad(dens, 0, np.inf, limit=400)[0]
        W = 1 + 2 * s ** (-2 * al) * E
    return M * W


def main():
    if os.environ.get('USE_I'):
        best = None
        for al in np.linspace(0.6, 0.95, 15):
            res = optimize.minimize_scalar(lambda ls: K_route(al, np.exp(ls), use_I=True), bounds=(-3, 3), method='bounded')
            print('with I-bound: alpha=%.3f best s=%.4f K=%.4f' % (al, np.exp(res.x), res.fun))
            if best is None or res.fun < best[0]:
                best = (res.fun, al, np.exp(res.x))
        print('==> with I-bound, variant max: best K = %.4f at alpha=%.3f, s=%.4f' % best)
        return
    for variant in ['max', 'subadd']:
        best = None
        for al in np.linspace(0.55, 0.95, 17):
            res = optimize.minimize_scalar(lambda ls: K_route(al, np.exp(ls), variant=variant), bounds=(-3, 3), method='bounded')
            if best is None or res.fun < best[0]:
                best = (res.fun, al, np.exp(res.x))
            print('variant=%-6s alpha=%.3f  best s=%.4f  K=%.4f' % (variant, al, np.exp(res.x), res.fun))
        print('==> variant %s: best K = %.4f at alpha=%.3f, s=%.4f' % (variant, *best))
    # the same direct route with c = 1 instead of c -> 0
    Cw1 = (2 - 1 + np.exp(-2)) / (1 - np.exp(-1)) ** 2
    print('Cw(c=1) =', Cw1)
    for al in [0.75]:
        res = optimize.minimize_scalar(lambda ls: K_route(al, np.exp(ls), Cw=Cw1), bounds=(-3, 3), method='bounded')
        print('c=1, alpha=0.75: best s=%.4f K=%.4f' % (np.exp(res.x), res.fun))


if __name__ == '__main__':
    main()
