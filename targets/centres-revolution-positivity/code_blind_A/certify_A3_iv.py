# Curated by Paata Ivanisvili
"""Independent re-verification of the boxes of certify_A3.py in interval arithmetic (mpmath.iv, 60 bits).
Boxes are regenerated with the same splitting rule; every accepted box is re-checked:  D_low >= 3/2  or  L_low > 0,
with all quantities computed by outward-rounded intervals and the exact rational corners of the boxes."""
import numpy as np, time
from mpmath import iv, mpf
iv.prec = 60
src = open('certify_A3.py').read().replace('\nmain()\n', '\n'); ns = {}; exec(compile(src, 'c', 'exec'), ns)
lower, LAM, Q, g = ns['lower'], ns['LAM'], ns['Q'], ns['g']
PI = iv.pi
def giv(b):
    # upper bound for g on the interval b (g is decreasing): evaluate at the lower end
    lo = iv.mpf(b.a)
    if lo.a >= 1: return iv.mpf(0)
    t = iv.sqrt(1 / lo - 1)
    return iv.atan(t) - iv.sqrt(lo * (1 - lo))
# iv.atan may be missing: build it from the monotone function atan with outward rounding
if not hasattr(iv, 'atan'):
    import mpmath
    def _atan(x):
        with mpmath.workprec(90):
            a = mpmath.atan(mpf(x.a)); b = mpmath.atan(mpf(x.b)); e = mpf(2) ** -55
            return iv.mpf([a - e, b + e])
    iv.atan = _atan
def check(b, lam):
    M1, M2, x1, x2, m1, m2, s1, s2 = [iv.mpf(float(v)) for v in b]
    r1 = iv.sqrt(1 + s1 ** 2); z = iv.mpf(0); one = iv.mpf(1)
    u = s1 - M2
    cand = [one, M1, (1 - x2) * r1, x1 * r1] + ([iv.sqrt(1 + u ** 2)] if u.a > 0 else [])
    D = max(c.a for c in cand)
    if D >= 1.5: return True
    T = (1 + m2) * M2; c = 4 * PI / (3 * T)
    big = float(b[3]) > 1 / 3
    y2 = (1 - x2) / 2 if big else x2
    f = []; ys = []
    for q in Q:
        y = y2 * iv.mpf(float(q)); ys.append(y)
        v = c * (y - iv.mpf(3) / 2 * y * y) + iv.mpf(float(lam))
        f.append(giv(v) if v.a > 0 else PI / 2)
    tr = z
    for i in range(len(f) - 1): tr += (f[i] + f[i + 1]) / 2 * (ys[i + 1] - ys[i])
    if big: tr += (x2 - y2) * f[-1]
    I = iv.mpf(float(lam)) * M2 + 2 * tr
    if x2.a > 0:
        J = 2 * x2 * iv.atan(M2 / (2 * x2)); I = J if J.b < I.b else I
    else: I = z
    L = 2 * PI / 3 * m1 ** 2 / (1 + m1) + (1 - m2) * (iv.atan(s2 + M1) - iv.atan(s2)) - I + PI / 3 * (iv.mpf(D) - 1)
    return L.a > 0
def best_lam(C):
    M2, x2, m2 = C[:, 1], C[:, 3], C[:, 5]; T = (1 + m2) * M2; x = x2; y2 = np.where(x > 1 / 3, (1 - x) / 2, x); c = 4 * np.pi / (3 * T)
    y = y2[:, None] * Q[None]; by = c[:, None] * (y - 1.5 * y * y); dy = np.diff(y, axis=1); v = []
    for lam in LAM:
        f = g(np.minimum(1.0, by + lam)); v.append(lam * M2 + 2 * ((0.5 * (f[:, 1:] + f[:, :-1]) * dy).sum(1) + (x - y2) * f[:, -1]))
    return np.array(LAM)[np.argmin(v, 0)]
e = [np.linspace(.3, 1.5, 13), np.linspace(0, 1, 11), np.linspace(0, 1, 11), np.linspace(0, 2 * np.sqrt(2) + 1e-9, 15)]
lo = np.stack(np.meshgrid(*[a[:-1] for a in e], indexing='ij'), -1).reshape(-1, 4); hi = np.stack(np.meshgrid(*[a[1:] for a in e], indexing='ij'), -1).reshape(-1, 4)
B = np.empty((len(lo), 8)); B[:, ::2] = lo; B[:, 1::2] = hi; wt = np.array([.5, 1.7, 1.3, .8]); n = 0; t0 = time.time(); fail = 0
while len(B):
    B[:, 3] = np.minimum(B[:, 3], B[:, 5]); B[:, 4] = np.maximum(B[:, 4], B[:, 2]); B = B[(B[:, 2] <= B[:, 3]) & (B[:, 4] <= B[:, 5])]
    L, D = lower(B); ok = (L > 1e-6) | (D >= 1.5 + 1e-9); G = B[ok]; lam = best_lam(G)
    for b, l in zip(G, lam):
        n += 1
        if not check(b, l): fail += 1; print('FAIL', b, l)
    nb = B[~ok]
    if not len(nb): break
    w = (nb[:, 1::2] - nb[:, ::2]) * wt; j = w.argmax(1); i = np.arange(len(nb)); mid = .5 * (nb[i, 2 * j] + nb[i, 2 * j + 1]); a = nb.copy(); c = nb.copy(); a[i, 2 * j + 1] = mid; c[i, 2 * j] = mid
    B = np.concatenate([a, c])
print('interval check: accepted boxes', n, 'failures', fail, 'time %.0f s' % (time.time() - t0))
