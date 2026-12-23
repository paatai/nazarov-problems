# Curated by Paata Ivanisvili
"""N118 part 3, blind reconstruction A3: numerical tests (evidence only).
A  formula (3.2) at k = n/m: int_S (T_k f)^m = (2 pi)^n int_S f (F*...*F) for n = 2, m = 3, 4; the convolution F*F is computed by direct quadrature in the plane
B  chain (3.5): Q(f)/Q(1) <= (l/l_1)^(2k) <= 1 for |f|_p = 1, n = 2, m = 5..8
C  Lemma 1: |R_k(s w^(1-k/n)) - R_k'(s w^(1-k'/n))|/|k-k'| is bounded uniformly in w, s
D  claim C2: R(T(f)) >= R(f), f real, with changes of sign
E  claim C1: R_k(f) <= 1 for k near n/m, m = 4, 6
F  Theorem 5 on the circle: R_k(f) <= exp(-c dist^2) for all f, also far from the functions f_E; m = 4, 6 with changes of sign, m = 3, 5 with T_k f >= 0"""
import numpy as np
from scipy.optimize import minimize
from scipy.special import gammaln, eval_gegenbauer, roots_gegenbauer
rng = np.random.default_rng(1183)


def mu(n, k, J): j = np.arange(J); return (-1.) ** j * 2 ** k * np.pi ** (n / 2) * np.exp(gammaln(j + k / 2) - gammaln(j + (n - k) / 2))


class Circle:                                             # even functions on S^1, N points of [0, pi)
    n = 2
    def __init__(s, N=4096): s.N = N; s.th = np.arange(N) * np.pi / N
    def T(s, f, k): return np.fft.irfft(np.fft.rfft(f) * mu(2, k, s.N // 2 + 1), s.N)
    def mean(s, g): return g.mean()
    def spike(s, wd): return np.exp(-(np.sin(s.th - rng.uniform(0, np.pi)) / wd) ** 2)
    def smooth(s): return sum(rng.normal() * np.cos(2 * m * s.th) + rng.normal() * np.sin(2 * m * s.th) for m in range(1, 6))


class Zonal:                                              # zonal even functions on S^(n-1), Gauss nodes in t = <x,e>
    def __init__(s, n, M=800, J=300):
        s.n = n; a = (n - 2) / 2; s.t, w = roots_gegenbauer(M, a); s.w = w / w.sum()
        s.P = np.array([eval_gegenbauer(2 * j, a, s.t) / eval_gegenbauer(2 * j, a, 1.) for j in range(J)]); s.nn = s.P ** 2 @ s.w; s.J = J
    def T(s, f, k): return (mu(s.n, k, s.J) * ((s.P * f) @ s.w) / s.nn) @ s.P
    def mean(s, g): return s.w @ g
    def spike(s, wd): return np.exp(-((np.abs(s.t) - rng.uniform(0, 1)) / wd) ** 2)
    def smooth(s): return rng.normal(size=5) @ s.P[1:6]


def nm(X, f, r): return X.mean(np.abs(f) ** r) ** (1 / r)
def Lam(X, f, k): return X.T(f, k) / mu(X.n, k, 1)[0]
def R(X, f, k): return nm(X, Lam(X, f, k), X.n / k) / nm(X, f, X.n / (X.n - k))
def weight(X, wmin):                                      # random density w > 0 with mean 1: smooth part times/plus spikes and dents
    w = np.exp(10 ** rng.uniform(-2, .3) * X.smooth())
    for _ in range(rng.integers(0, 4)):
        sp = X.spike(10 ** rng.uniform(np.log10(wmin), -.3)); w = w + 10 ** rng.uniform(-1, 2.5) * sp if rng.integers(2) else w * (1 - .95 * sp)
    return w / X.mean(w)


def conv2(f, k, phi, M=120):                              # (F*F)(z), z = e(phi), n = 2, F(y) = |y|^(k-2) f(arg y); half plane |y| < |z-y| by symmetry
    x, wx = np.polynomial.legendre.leggauss(M); tot = 0.
    g = lambda x: (3 * x - x ** 3) / 2
    dg = lambda x: 1.5 * (1 - x ** 2)
    al = np.pi / 2 * g(g(x)); wal = np.pi / 2 * dg(g(x)) * dg(x) * wx
    for shift, fin in ((0, True), (np.pi, False)):
        A = al + shift; vm = (1 / (2 * np.cos(al))) ** k if fin else np.full(M, np.inf); tm = vm / (1 + vm) if fin else np.ones(M)
        tau = tm[:, None] * (g(x) + 1) / 2; v = tau / (1 - tau); r = v ** (1 / k); wt = wal[:, None] * tm[:, None] / 2 * dg(x) * wx / (1 - tau) ** 2 / k
        zx = np.cos(phi) - r * np.cos(A + phi)[:, None]; zy = np.sin(phi) - r * np.sin(A + phi)[:, None]
        tot += np.sum(wt * f(A + phi)[:, None] * (zx ** 2 + zy ** 2) ** ((k - 2) / 2) * f(np.arctan2(zy, zx)))
    return 2 * tot


C = Circle()
print('A. formula at k = n/m, n = 2')
fs = {'1': lambda a: 1 + 0 * a, 'ellipse': lambda a: (1 + .6 * np.cos(2 * a)) ** (-.75), 'exp': lambda a: np.exp(.6 * np.cos(2 * a) + .4 * np.sin(4 * a)), 'signs': lambda a: .3 + np.cos(2 * a) - .5 * np.sin(6 * a)}
for m in (3, 4):
    k = 2 / m
    for name, f in fs.items():
        ph = np.arange(40) * np.pi / 40; FF = np.array([conv2(f, k, p) for p in ph]); rhs = (2 * np.pi) ** 2 * np.mean(FF ** 2 if m == 4 else f(ph) * FF); lhs = np.mean(C.T(f(C.th), k) ** m); print('   m=%d f=%-8s int (T_k f)^m = %.8f, convolution form = %.8f' % (m, name, lhs, rhs))
print('B. chain (3.5), n = 2, |f|_p = 1')
for m in (5, 6, 7, 8):
    k = 2 / m; mx = [0, 0]; bad = 0
    H = lambda f: C.T(C.T(f, k) ** (m - 2), 2 * k) / (2 * np.pi) ** 2
    l1 = np.sqrt(np.mean(H(np.ones(C.N)) ** (m / 2)))
    for _ in range(600):
        w = weight(C, .02); f = w ** (1 - k / 2); q = np.mean(Lam(C, f, k) ** m); h = H(f); l = np.sqrt(np.mean(np.maximum(h, 0) ** (m / 2))); b = (l / l1) ** (2 * k); bad += (q > b * (1 + 1e-10)) or (b > 1 + 1e-10); mx = [max(mx[0], q / b), max(mx[1], b)]
    print('   m=%d: 600 functions, violations %d, max Q/Q(1)/(l/l_1)^2k = %.10f, max (l/l_1)^2k = %.10f' % (m, bad, *mx))
print('C. Lipschitz constant in k, uniform in w and in the signs')
for X, I in ((C, (.3, .7)), (Zonal(4), (.6, 1.4)), (Zonal(6), (1, 2)), (Zonal(8), (1.5, 2.5))):
    L = 0; ks = np.linspace(*I, 9)
    for _ in range(400):
        w = weight(X, .01 if X is C else .03); s = np.sign(X.smooth() + rng.uniform(-3, 3)) if rng.integers(2) else 1.; r = np.array([R(X, s * w ** (1 - k / X.n), k) for k in ks]); L = max(L, np.abs(np.diff(r) / np.diff(ks)).max())
    print('   n=%d k in [%.1f, %.1f]: max difference quotient %.4f over 400 pairs (w, s)' % (X.n, *I, L))
print('D. C2: R(T(f)) >= R(f)')
for X in (C, Zonal(3), Zonal(5), Zonal(8), Zonal(11)):
    mn = 9; gain = 0; T = 500
    for _ in range(T):
        k = X.n * rng.uniform(.06, .48); f = weight(X, .03) ** (1 - k / X.n) - rng.uniform(0, 1.5) * rng.integers(2) + rng.integers(2) * X.smooth(); g = Lam(X, f, k); h = np.abs(g) ** (X.n / k - 2) * g; h /= np.abs(h).max(); a, b = R(X, f, k), R(X, h, k); mn = min(mn, b - a); gain = max(gain, b - a)
    print('   n=%2d: %d functions, min R(T f) - R(f) = %.2e, max = %.4f' % (X.n, T, mn, gain))
print('E. C1: max of R_k over random bodies, k near n/m')
for n in (4, 5, 6, 8, 12):
    X = Zonal(n)
    for m in (4, 6):
        mx = 0
        for _ in range(500): k = n / m + rng.uniform(-.1, .1); mx = max(mx, R(X, weight(X, .03) ** (1 - k / n), k))
        print('   n=%2d m=%d (k near %.3f): max R = %.10f' % (n, m, n / m, mx))
print('F. Theorem 5, n = 2: dist is bounded from above by minimization over a f_E, so the quotient is a lower bound for -log R/dist^2')
C2 = Circle(1024); th = C2.th
def dist(f, k):
    p = 2 / (2 - k); f = f / nm(C2, f, p); best = 1.
    for c0 in ((0, 0), (.8, 0), (-.4, .69), (-.4, -.69)):
        for sg in (1, -1):
            r = minimize(lambda v: nm(C2, f - v[0] * (1 + np.tanh(np.hypot(v[1], v[2])) * np.cos(2 * th - np.arctan2(v[2], v[1]))) ** (-(2 - k) / 2), p), (sg * .7, *c0), method='Nelder-Mead', options=dict(xatol=1e-5, fatol=1e-9, maxiter=400)); best = min(best, r.fun)
    return best
for m in (4, 6, 3, 5):
    lo = 9; mx = 0; cnt = 0; far = 0; neg = 0
    while cnt < 120:
        k = 2 / m + rng.uniform(-.02, .02); f = weight(C2, .05) ** (1 - k / 2)
        if m % 2 == 0 and rng.integers(2): f = f - rng.uniform(.2, 1.5) + rng.integers(2) * C2.smooth()
        if m % 2:
            f = f + rng.uniform(-.5, 0) * C2.spike(.3) * f.max(); f = f - rng.uniform(0, 1) * f.min(); u = Lam(C2, f, k)
            if u.min() < 0: continue
        r, d = R(C2, f, k), dist(f, k); cnt += 1; mx = max(mx, r); far = max(far, d); neg += f.min() < 0
        if d > 1e-3: lo = min(lo, -np.log(r) / d ** 2)
    print('   m=%d (k near %.3f): 120 functions (%d with changes of sign), max R = %.8f, max dist = %.3f, min -log R/dist^2 >= %.4f' % (m, 2 / m, neg, mx, far, lo))
